"""Embed chunk text and cache each completed OpenAI batch on disk."""
import hashlib
import json
import math
import os
import sqlite3
from contextlib import closing
from pathlib import Path

from dotenv import load_dotenv
from openai import OpenAI, OpenAIError

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "processed_data"
load_dotenv(ROOT / ".env")
load_dotenv(ROOT.parent / ".env")
MODEL = "text-embedding-3-small"
DIMENSIONS = 1536
BATCH = 64


def read_chunks():
    with (DATA / "chunks.jsonl").open(encoding="utf-8") as stream:
        rows = [json.loads(line) for line in stream if line.strip()]
    ids = set()
    for row in rows:
        key = row["chunk_id"]
        if not key or key in ids or not row["text"].strip() or not row["sources"] or not row["category"]:
            raise ValueError(f"Invalid or duplicate chunk {key}")
        ids.add(key)
    if not rows:
        raise ValueError("Empty chunk file")
    return rows


def validate(vector):
    if len(vector) != DIMENSIONS or not all(map(math.isfinite, vector)) or not any(vector):
        raise ValueError("Expected a nonzero, finite 1536-dimensional vector")
    return vector


def request(batch):
    if not os.getenv("OPENAI_API_KEY"):
        raise RuntimeError("Missing OPENAI_API_KEY. Set it in the environment or rag_pipeline/.env.")
    try:
        with OpenAI() as client:
            response = client.embeddings.create(model=MODEL, dimensions=DIMENSIONS, input=batch)
    except OpenAIError as exc:
        raise RuntimeError(f"OpenAI {type(exc).__name__}, status {getattr(exc, 'status_code', None)}") from None
    ordered = sorted(response.data, key=lambda item: item.index)
    if response.model != MODEL or [item.index for item in ordered] != list(range(len(batch))):
        raise ValueError("Unexpected embedding model or response indices")
    return [validate(item.embedding) for item in ordered]


def embed(texts):
    """Return vectors in input order, including repeated or previously cached texts."""
    keys = [hashlib.sha256(f"{MODEL}\0{DIMENSIONS}\0{text}".encode()).hexdigest() for text in texts]
    unique = dict(zip(keys, texts))
    cache = ROOT / (os.getenv("EMBEDDING_CACHE") or "processed_data/embeddings.sqlite3")
    cache.parent.mkdir(parents=True, exist_ok=True)
    vectors = {}
    with closing(sqlite3.connect(cache, timeout=180)) as db:
        db.execute("CREATE TABLE IF NOT EXISTS embeddings (key TEXT PRIMARY KEY, vector TEXT NOT NULL)")
        items = list(unique)
        for offset in range(0, len(items), BATCH):
            group = items[offset:offset + BATCH]
            # Recheck under a write lock so concurrent runs cannot bill the same batch twice.
            with db:
                db.execute("BEGIN IMMEDIATE")
                placeholders = ",".join("?" for _ in group)
                for key, raw in db.execute(f"SELECT key, vector FROM embeddings WHERE key IN ({placeholders})", group):
                    vectors[key] = validate(json.loads(raw))
                missing = [key for key in group if key not in vectors]
                if missing:
                    generated = request([unique[key] for key in missing])
                    for key, vector in zip(missing, generated, strict=True):
                        db.execute("INSERT INTO embeddings VALUES (?, ?)", (key, json.dumps(vector)))
                        vectors[key] = vector
    return [vectors[key] for key in keys]


if __name__ == "__main__":
    try:
        vectors = embed([row["text"] for row in read_chunks()])
        print(f"Cached {len(vectors)} vectors, {MODEL}, {DIMENSIONS} dimensions")
    except (RuntimeError, ValueError, OSError, sqlite3.Error) as exc:
        raise SystemExit(str(exc)) from None
