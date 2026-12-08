"""Read reviewed Markdown labels without changing the source text used for embeddings."""

import re
from functools import lru_cache
from pathlib import Path

CATEGORIES = (
    "Personal Life",
    "Strategy Development",
    "Timing",
    "Risk Management",
    "Adaptability",
    "Psychology",
)
MAPS = Path(__file__).with_name("classifications")


@lru_cache(maxsize=16)
def read_map(path, version):
    labels = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.startswith("| Q"):
            continue
        key, primary, secondary, review, duplicate, digest = (
            value.strip() for value in line.strip("|").split("|")[:6]
        )
        if (
            not re.fullmatch(r"Q[1-9]\d*", key)
            or key in labels
            or primary not in CATEGORIES
            or secondary
            and (secondary not in CATEGORIES or secondary == primary)
            or review not in {"yes", "no"}
            or not re.fullmatch(r"[0-9a-f]{64}", digest)
            or duplicate
            and not re.fullmatch(r"[\w.-]+", duplicate)
        ):
            raise ValueError(f"Invalid classification in {path.name} for {key}")
        labels[key] = (digest, primary, secondary, review == "yes", duplicate)
    if not labels:
        raise ValueError(f"Empty classification map in {path.name}")
    return labels


def annotate(payload):
    """The document category remains the stable identity namespace for legacy point IDs."""
    maps = [
        MAPS / Path(s["source_id"]).name
        for s in payload["sources"]
        if Path(s["source_id"]).parent == Path("additional_knowledge")
    ]
    maps = [p for p in maps if p.is_file()]
    if not maps:
        return
    if len(payload["sources"]) != 1:
        raise ValueError("Resolve shared-source classifications before importing this passage")
    path = maps[0]
    labels = read_map(path, path.stat().st_mtime_ns)
    heading = payload["sources"][0]["heading"]
    match = re.match(r"^(Q\d+)\. ", heading)
    payload["document_category"] = payload["category"]
    if not match:
        # Only the known front matter and section dividers are non-evidence.
        if not re.match(r"^(?:Jesse Livermore — |[1-5]\. |Theme index$|Part \d+ · )", heading):
            raise ValueError(f"Unclassified heading in {path.name}: {heading}")
        payload["retrieval_excluded"] = True
        return
    key = match[1]
    if key not in labels or labels[key][0] != payload["content_sha256"]:
        raise ValueError(f"Review the new or changed {path.name} {key} in {MAPS} before importing")
    _, primary, secondary, review, duplicate = labels[key]
    ref = re.search(r"(?m)^\*Source:\*[ \t]*(\S[^\n]*)", payload["text"])
    if not ref:
        raise ValueError(f"Missing source in {path.name} {key}")
    payload.update(
        category=primary,
        secondary_categories=[secondary] if secondary else [],
        category_review_required=review,
        passage_id=key,
        source_reference=ref[1].strip(),
        duplicate_of=duplicate,
        retrieval_excluded=False,
    )
