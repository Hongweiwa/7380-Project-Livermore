"""Incrementally index explicit files. Re-run upsert on the same path after edits.

python rag_pipeline/ingest.py upsert notes.md book.pdf --category Timing
python rag_pipeline/ingest.py upsert questions.csv --exclude private/
python rag_pipeline/ingest.py list
python rag_pipeline/ingest.py remove notes.md

Paths identify sources, even after deletion. For a rename, add the new path then
remove the old one. Use one writer per collection. Mark evaluation data by path,
CSV split/flag, or --exclude. Only submit approved knowledge files.
"""
import argparse
import csv
import hashlib
import io
import json
import re
import sys
from collections import Counter, defaultdict
from contextlib import closing
from pathlib import Path

from pypdf import PdfReader
from qdrant_client import models

if not __package__:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from rag_pipeline.embeddings.generate_embeddings import BATCH, ROOT, embed
from rag_pipeline.passage_categories import CATEGORIES, annotate
from rag_pipeline.preprocessing.chunk_documents import LIMIT, count, ranges
from rag_pipeline.vector_store.ingest_qdrant import (
    COLLECTION, check_collection, connect, point_id, verify_batch,
)

OWNER = "incremental-v1"
HELD = re.compile(r"(?:^|[^a-z0-9])(?:tests?|testing|held[-_ ]?out|hold[-_ ]?out|"
                  r"eval(?:uation)?|validation|dev|val|benchmark)(?:data(?:set)?|set|questions|answers)?(?:$|[^a-z0-9])", re.I)
SPLITS = {"split", "dataset_split", "partition", "subset", "set", "usage", "purpose", "data_split", "split_type"}
FLAGS = {"is_test", "test", "held_out", "heldout", "is_held_out", "holdout",
         "is_holdout", "is_heldout", "is_test_set", "is_validation", "is_eval", "evaluation"}


def digest(text):
    return hashlib.sha256(text.encode()).hexdigest()


def source_key(path):
    path = path.resolve()
    return str(path.relative_to(ROOT.parent)) if path.is_relative_to(ROOT.parent) else str(path)


def excluded_row(row):
    for key in SPLITS.intersection(row):
        if row[key].casefold() not in {"train", "training", "knowledge", "ingest", "rag"}:
            return True
    for key in FLAGS.intersection(row):
        if row[key].casefold() not in {"0", "false", "no", "n", ""}:
            return True
    return any(HELD.search(row.get(k, "")) for k in ("dataset", "source_file", "filename", "source", "label", "labels", "category"))


def csv_units(path, category, stats):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.reader(stream, strict=True)
        headers = [re.sub(r"[\s-]+", "_", key.strip().lower()) for key in next(reader, [])]
        if len(set(headers)) != len(headers) or not ({"question", "questions"} & set(headers)
                                                    and {"answer", "answers"} & set(headers)):
            raise ValueError(f"{path.name} needs unique question(s) and answer(s) columns")
        for number, values in enumerate(reader, 1):
            if not values:
                continue
            if len(values) != len(headers):
                raise ValueError(f"Invalid CSV record {number}")
            row = dict(zip(headers, (value.strip() for value in values)))
            if excluded_row(row):
                stats["excluded_rows"] += 1
                continue
            question = row.get("question") or row.get("questions")
            answer = row.get("answer") or row.get("answers")
            if not question or not answer:
                raise ValueError(f"Missing question or answer in record {number}")
            label = row.get("category") or row.get("labels") or row.get("label") or category
            fields = {k: v for k, v in row.items() if v and k in {
                "question_id", "citation", "reference", "source", "source_file", "book",
                "author", "edition", "chapter", "page", "pages", "pdf_page"}}
            yield answer, label, dict(locator=f"CSV record {number}", question=question, fields=fields)


def category_words(value):
    return " ".join(re.findall(r"[a-z0-9]+", value.casefold()))


def named_categories(value):
    words = " " + category_words(value) + " "
    return {c for c in CATEGORIES if " " + c.casefold() + " " in words}


def markdown_category(path, text, override):
    """Read document declarations before considering the title and filename."""
    if override and override.casefold() != "uncategorized":
        return next((c for c in CATEGORIES if c.casefold() == category_words(override)), override)

    declared, titles = set(), []
    heading = re.search(r"^#\s+(.+)$", text, re.M)
    if heading:
        titles.append(heading[1])
    # Limit inference to document metadata. Body discussions can mention other topics.
    header = re.split(r"^#{2,6}[ \t]+", text, maxsplit=1, flags=re.M)[0]
    for raw in header.splitlines():
        line = raw.strip().strip("- \t").replace("*", "").replace("`", "")
        field = re.fullmatch(r"([\w -]+?)\s*[:·=]\s*(.+)", line)
        if not field:
            continue
        key, value = category_words(field[1]), field[2]
        if key in {"category", "knowledge category", "label", "labels", "target category"}:
            matches = named_categories(value)
            if not matches:
                raise ValueError(f"Unrecognized category in {path.name}. Specify --category.")
            declared.update(matches)
        elif key == "title":
            titles.append(value)
    inferred = named_categories(path.stem)
    for title in titles:
        inferred.update(named_categories(title))
    choices = declared or inferred
    if len(choices) != 1:
        raise ValueError(f"Missing or ambiguous category in {path.name}. Specify --category.")
    return next(iter(choices))


def units(path, category, stats):
    suffix = path.suffix.lower()
    if suffix == ".csv":
        yield from csv_units(path, category, stats)
    elif suffix == ".pdf":
        for number, page in enumerate(PdfReader(io.BytesIO(path.read_bytes())).pages, 1):
            text = page.extract_text().strip()
            if text:
                yield text, category, dict(locator=f"PDF page {number}", pdf_page=number)
            else:
                stats["pages_without_text"] += 1
    elif suffix in {".md", ".markdown", ".txt"}:
        text = path.read_text(encoding="utf-8-sig")
        if suffix != ".txt":
            category = markdown_category(path, text, category)
        # Keep headings with their sections and preserve paragraph boundaries.
        pattern = r"^#{1,6}[ \t]+(.+)$" if suffix != ".txt" else r"(?!)"
        headings = list(re.finditer(pattern, text, re.M))
        starts = [0] + [m.start() for m in headings if m.start()]
        titles = {m.start(): m[1].strip() for m in headings}
        line = 1
        for start, end in zip(starts, starts[1:] + [len(text)]):
            block = text[start:end]
            if block.strip():
                first = line + block[:len(block)-len(block.lstrip())].count("\n")
                last = first + block.strip().count("\n")
                yield block.strip(), category, dict(locator=f"lines {first}–{last}", heading=titles.get(start, ""))
            line += block.count("\n")
    else:
        raise ValueError(f"Unsupported file type: {suffix}")


def additions(paths, category, stats):
    incoming = defaultdict(list)
    for path in paths:
        found = False
        before = stats["excluded_rows"]
        for body, label, location in units(path, category, stats):
            found = True
            question = location.get("question")
            for part, (start, end) in enumerate(ranges(body), 1):
                excerpt = body[start:end]
                text = f"Question: {question}\nAnswer: {excerpt}" if question else excerpt
                if count(text) > LIMIT:
                    raise ValueError(f"Question and answer chunk exceeds {LIMIT} tokens in {path.name}")
                source = dict(source_id=source_key(path), source_file=path.name,
                              part=part, start_char=start, end_char=end, **location)
                source["citation"] = f"{path.name}, {location['locator']}"
                incoming[label, text].append(source)
        if not found and stats["excluded_rows"] == before:
            raise ValueError(f"No readable text in {path.name}. Use remove to withdraw a source.")
    return incoming


def inventory(client):
    offset = None
    while True:
        records, offset = client.scroll(
            COLLECTION, limit=128, offset=offset, with_vectors=False,
            with_payload=True,
        )
        yield from records
        if offset is None:
            return


def content_id(category, text):
    return "incremental_" + digest(json.dumps([category, text], ensure_ascii=False))


def payload_for(category, text, sources):
    sources.sort(key=lambda s: (s["source_id"], s["locator"], s["part"]))
    key = content_id(category, text)
    first = sources[0]
    heading = first.get("question") or first.get("heading") or first["source_file"]
    payload = dict(managed_by=OWNER, chunk_id=key, category=category, text=text,
                   content_sha256=digest(text), token_count=count(text), heading=heading,
                   source_files=sorted({s["source_file"] for s in sources}), sources=sources,
                   citation_line=" | ".join(s["citation"] for s in sources))
    if first.get("question"):
        payload["answer_text"] = text[len("Question: " + first["question"] + "\nAnswer: "):]
    annotate(payload)
    return payload


def batches(items):
    for start in range(0, len(items), BATCH):
        yield items[start:start + BATCH]


def sync(client, paths, incoming, stats, *, preserve_existing=False):
    replacing = {source_key(path) for path in paths}
    existing, protected, vector_ids = {}, set(), {}
    for record in inventory(client):
        p = record.payload
        if not p.get("text"):
            continue
        key = (p.get("document_category", p.get("category")), p["text"])
        vector_ids[p["text"]] = record.id
        if p.get("managed_by") != OWNER:
            protected.add(key)
            continue
        if record.id != point_id(p["chunk_id"]):
            raise ValueError("Unexpected managed point ID")
        existing[key] = record
        retained = [s for s in p["sources"] if s["source_id"] not in replacing]
        if len(retained) != len(p["sources"]) or key in incoming:
            incoming[key].extend(retained)

    additions_by_id, updates, patches, stale = {}, {}, {}, []
    for key, sources in incoming.items():
        old = existing.get(key)
        if key in protected:
            stats["existing_duplicates"] += len(sources)
            continue
        if not sources:
            if old:
                stale.append(old.id)
            continue
        payload = payload_for(*key, sources)
        pid = point_id(payload["chunk_id"])
        if old:
            # A payload-only correction retains the original Uncategorized point ID.
            # Keep that identity on subsequent imports, including citation updates.
            if old.id != pid:
                if old.payload["chunk_id"] != content_id("Uncategorized", key[1]):
                    raise ValueError("Managed content hash mismatch")
                payload["chunk_id"] = old.payload["chunk_id"]
                pid = old.id
            # Keep custom fields and all legacy IDs across passage-level relabeling.
            payload = {**old.payload, **payload}
            if old.payload == payload:
                stats["unchanged"] += 1
            else:
                updates[pid] = payload
                patches[pid] = {k: v for k, v in payload.items()
                                if k not in old.payload or old.payload[k] != v}
        else:
            additions_by_id[pid] = payload
        stats["shared_references"] += len(sources) - 1

    if preserve_existing and stale:
        raise ValueError("Import would retire existing points. No changes were written.")
    # Verify new points before retiring old ones. A retry reconciles partial writes.
    for ids in batches(list(additions_by_id)):
        if client.retrieve(COLLECTION, ids=ids, with_payload=False, with_vectors=False):
            raise ValueError("Point ID collision. Retry after checking concurrent writers.")
        texts = list(dict.fromkeys(additions_by_id[i]["text"] for i in ids))
        prior = {vector_ids[t]: t for t in texts if t in vector_ids}
        vectors = {}
        if prior:
            for record in client.retrieve(COLLECTION, ids=list(prior), with_vectors=True, with_payload=False):
                vectors[prior[record.id]] = record.vector
        missing = [t for t in texts if t not in vectors]
        if missing:
            vectors.update(zip(missing, embed(missing), strict=True))
        points = [models.PointStruct(id=i, payload=additions_by_id[i],
                                     vector=vectors[additions_by_id[i]["text"]]) for i in ids]
        client.upsert(COLLECTION, points=points, wait=True)
        verify_batch(client, points)
    for pid, changes in patches.items():
        client.set_payload(COLLECTION, payload=changes, points=[pid], wait=True)
    for ids in batches(list(updates)):
        stored = client.retrieve(COLLECTION, ids=ids, with_payload=True)
        if {r.id: r.payload for r in stored} != {i: updates[i] for i in ids}:
            raise RuntimeError("Source metadata verification failed")
    for ids in batches(stale):
        client.delete(COLLECTION, points_selector=models.PointIdsList(points=ids), wait=True)
        if client.retrieve(COLLECTION, ids=ids, with_payload=False):
            raise RuntimeError("Removal verification failed")
    stats.update(added=len(additions_by_id), metadata_updated=len(updates), removed=len(stale),
                 total=client.count(COLLECTION, exact=True).count)


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    commands = parser.add_subparsers(dest="action", required=True)
    add = commands.add_parser("upsert", aliases=["add", "update"])
    add.add_argument("files", type=Path, nargs="+")
    add.add_argument("--category", default="Uncategorized", help="Override Markdown category detection, label PDF/TXT, or fill missing CSV categories")
    add.add_argument("--preserve-existing", action="store_true",
                     help="Abort before writing if any existing point would be retired")
    add.add_argument("--exclude", type=Path, action="append", default=[], help="Skip a file or directory")
    commands.add_parser("remove").add_argument("files", type=Path, nargs="+")
    commands.add_parser("list")
    args = parser.parse_args()
    stats = Counter()
    with closing(connect()) as client:
        check_collection(client)
        if args.action == "list":
            counts = Counter()
            for r in inventory(client):
                if r.payload.get("managed_by") == OWNER:
                    counts.update({k: 1 for k in {s["source_id"] for s in r.payload["sources"]}})
            print(json.dumps(dict(sorted(counts.items())), indent=2))
            return
        paths = list(dict.fromkeys(args.files))
        if args.action == "remove":
            incoming = defaultdict(list)
        else:
            allowed = [p for p in paths if not HELD.search(str(p.absolute())) and not HELD.search(str(p.resolve()))
                       and not any(p.resolve().is_relative_to(x.resolve()) for x in args.exclude)]
            stats["excluded_files"] = len(paths) - len(allowed)
            paths = list(dict.fromkeys(p.resolve() for p in allowed))
            incoming = additions(paths, args.category.strip() or "Uncategorized", stats)
        sync(client, paths, incoming, stats, preserve_existing=getattr(args, "preserve_existing", False))
    print(json.dumps(stats, sort_keys=True))


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        raise SystemExit(f"Ingestion failed ({type(exc).__name__}): {exc}") from None
