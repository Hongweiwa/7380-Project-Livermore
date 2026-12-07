"""Build cited passage chunks from the Markdown corpus and its manifest."""
import hashlib
import json
import math
import re
import statistics
from collections import Counter
from pathlib import Path
from tempfile import TemporaryDirectory

import tiktoken

PIPELINE = Path(__file__).resolve().parents[1]
INPUT = PIPELINE.parent / "unstructured_data"
OUTPUT = PIPELINE / "processed_data"
ENC = tiktoken.get_encoding("cl100k_base")
LOW, HIGH, LIMIT = 300, 500, 800
MIN_OVERLAP, MAX_OVERLAP = 50, 75


def require(condition, message):
    if not condition:
        raise ValueError(message)


def count(text):
    return len(ENC.encode_ordinary(text))


def passages(doc):
    raw = (INPUT / doc["filename"]).read_bytes()
    require(hashlib.sha256(raw).hexdigest() == doc["sha256"], doc["filename"])
    markdown = raw.decode("utf-8")
    headings = list(re.finditer(r"^(#{2,3}) (.+)$", markdown, re.M))
    context = markdown[:headings[0].start()].rstrip("\n")
    expected = [(s["heading"], p) for s in doc["sections"] for p in s["passages"]]
    require(len(expected) == doc["passage_count"], "Manifest passage count")
    index = 0
    for i, match in enumerate(headings):
        level, heading = match.groups()
        end = headings[i + 1].start() if i + 1 < len(headings) else len(markdown)
        block = markdown[match.end():end].strip("\n")
        if level == "##":
            section = heading
            if not block:
                continue
        parent, passage = expected[index]
        pid = passage["passage_id"]
        require((section, heading) == (parent, passage["heading"]), pid)
        body, citation = block.rsplit("\n\n", 1)
        sources = passage["sources"]
        expected_line = "*Lefèvre (2008), " + ". ".join(s["citation"] for s in sources)
        require(citation == expected_line + ".*  ·  " + chr(96) + pid + chr(96), pid)
        require(body.strip() and sources, pid)
        for source in sources:
            require(source["source_file"] in doc["source_files"], pid)
            require(source["chapter"] in doc["chapters"], pid)
            for kind in ("printed", "pdf"):
                require(0 < source[kind + "_page_start"] <= source[kind + "_page_end"], pid)
        metadata = {k: doc[k] for k in (
            "document_id", "filename", "title", "category", "language", "source_books",
            "source_files", "source_sha256", "source_verification_status")}
        metadata.update(document_sha256=doc["sha256"], document_context=context,
                        section=section, citation_line=citation, **passage)
        yield pid, (body, metadata)
        index += 1
    require(index == len(expected), "Missing passages in " + doc["filename"])


def boundary_rank(text, pos):
    if text[:pos].endswith("\n\n"):
        return 0
    if re.search(r'[.!?][”"’)]?\s+$', text[max(0, pos-10):pos]):
        return 1
    return 2 if text[pos-1].isspace() or text[pos].isspace() else 3


def boundary(text, target, lower, upper, suffix=False):
    # Token offsets nominate Unicode-safe cuts. Re-tokenize each candidate
    # because the encoding at a substring boundary can change.
    tokens = ENC.encode_ordinary(text)
    _, offsets = ENC.decode_with_offsets(tokens)
    candidates = []
    for i, pos in enumerate(offsets):
        size = len(tokens) - i if suffix else i
        if pos and lower - 4 <= size <= upper + 4:
            candidates.append((boundary_rank(text, pos), abs(size - target), pos))
    for _, _, pos in sorted(candidates):
        if lower <= count(text[pos:] if suffix else text[:pos]) <= upper:
            return pos
    raise ValueError("Cannot find a valid text boundary")


def ranges(body):
    start = 0
    while count(body[start:]) > HIGH:
        remaining = body[start:]
        n = count(remaining)
        # Balance the tail with earlier chunks, allowing for shared text.
        parts = math.ceil((n - 62) / (HIGH - 62))
        target = round((n + 62 * (parts - 1)) / parts)
        lower = max(LOW, target - 65)
        upper = min(HIGH, target + 65, n - LOW + MIN_OVERLAP)
        upper = max(lower, upper)
        end = start + boundary(remaining, target, lower, upper)
        yield start, end
        start += boundary(body[start:end], 62, MIN_OVERLAP, MAX_OVERLAP, suffix=True)
    yield start, len(body)


def build(originals):
    for pid, (body, metadata) in originals.items():
        previous = 0
        for part, (start, end) in enumerate(ranges(body), 1):
            text = body[start:end]
            yield dict(chunk_id=f"{pid}_chunk_{part:03d}", text=text,
                       token_count=count(text), overlap_tokens=count(body[start:previous]),
                       start_char=start, end_char=end, part=part, **metadata)
            previous = end


def validate(rows, originals):
    ids, bodies, ends, parts = set(), set(), {}, Counter()
    for row in rows:
        pid = row["passage_id"]
        body, metadata = originals[pid]
        require(all(row[k] == v for k, v in metadata.items()), "Metadata mismatch " + pid)
        parts[pid] += 1
        cid = row["chunk_id"]
        require(cid == f"{pid}_chunk_{parts[pid]:03d}" and cid not in ids, cid)
        require(row["part"] == parts[pid], cid)
        ids.add(cid)
        text = row["text"]
        normalized = " ".join(text.casefold().split())
        require(normalized and normalized not in bodies, "Duplicate or empty chunk " + cid)
        bodies.add(normalized)
        start, end = row["start_char"], row["end_char"]
        previous = ends.get(pid, 0)
        require(0 <= start <= previous < end <= len(body), cid)
        require(text == body[start:end], "Changed text " + cid)
        overlap = count(body[start:previous])
        require(overlap == row["overlap_tokens"], cid)
        if previous:
            require(MIN_OVERLAP <= overlap <= MAX_OVERLAP, cid)
        require(0 < count(text) == row["token_count"] <= LIMIT, cid)
        ends[pid] = end
    require(ends == {pid: len(v[0]) for pid, v in originals.items()}, "Incomplete coverage")
    require(all(parts[p] == 1 for p, (t, _) in originals.items() if count(t) <= HIGH),
            "Unnecessary split")
    return sum(n > 1 for n in parts.values())


def main():
    docs = json.loads((INPUT / "metadata.json").read_text(encoding="utf-8"))
    entries = [entry for doc in docs for entry in passages(doc)]
    originals = dict(entries)
    require(len(docs) == len({d["category"] for d in docs}) == 6, "Expected six categories")
    require(len(entries) == len(originals) == 178, "Expected 178 distinct passages")
    OUTPUT.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=OUTPUT) as temp:
        data = Path(temp) / "chunks.jsonl"
        stats = Path(temp) / "chunk_statistics.json"
        with data.open("w", encoding="utf-8", newline="\n") as out:
            for row in build(originals):
                out.write(json.dumps(row, ensure_ascii=False) + "\n")
        rows = [json.loads(line) for line in data.read_text(encoding="utf-8").splitlines()]
        splits = validate(rows, originals)
        sizes = [r["token_count"] for r in rows]
        report = dict(
            documents=len(docs), passages=len(originals), chunks=len(rows),
            chunks_per_category=Counter(r["category"] for r in rows),
            split_passages=splits, chunks_with_overlap=sum(r["overlap_tokens"] > 0 for r in rows),
            tokenizer=ENC.name, token_field="text", target_tokens=[LOW, HIGH],
            maximum_allowed=LIMIT, split_overlap_tokens=[MIN_OVERLAP, MAX_OVERLAP],
            tokens=dict(total=sum(sizes), minimum=min(sizes), maximum=max(sizes),
                        mean=round(statistics.mean(sizes), 2), median=statistics.median(sizes),
                        below_target=sum(n < LOW for n in sizes),
                        within_target=sum(LOW <= n <= HIGH for n in sizes),
                        above_target=sum(n > HIGH for n in sizes)),
            validation=dict(coverage="passed", exact_text="passed", metadata="passed",
                            document_hashes="passed", token_limits="passed", overlap="passed",
                            unique_chunk_ids=len(rows), duplicate_ids=0, duplicate_normalized_texts=0),
            errors=[])
        stats.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        for path in (data, stats):
            path.replace(OUTPUT / path.name)
        print(json.dumps(report, ensure_ascii=False))


if __name__ == "__main__":
    main()
