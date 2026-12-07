"""Upsert the complete chunk payloads and verify them by deterministic ID."""
import json
import math
import os
import sys
import uuid
from contextlib import closing
from pathlib import Path

from qdrant_client import QdrantClient, models

if not __package__:
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from rag_pipeline.embeddings.generate_embeddings import BATCH, DIMENSIONS, ROOT, embed, read_chunks, validate

COLLECTION = os.getenv("QDRANT_COLLECTION") or "livermore_knowledge"


def connect():
    url = os.getenv("QDRANT_URL")
    if url:
        return QdrantClient(url=url, api_key=os.getenv("QDRANT_API_KEY") or None, timeout=60)
    path = ROOT / (os.getenv("QDRANT_PATH") or "processed_data/qdrant")
    return QdrantClient(path=str(path))


def check_collection(client, create=False):
    if not client.collection_exists(COLLECTION):
        if not create:
            raise RuntimeError(f"Missing collection {COLLECTION}. Run ingestion first.")
        try:
            client.create_collection(
                collection_name=COLLECTION,
                vectors_config=models.VectorParams(size=DIMENSIONS, distance=models.Distance.COSINE),
            )
        except Exception:
            if not client.collection_exists(COLLECTION):
                raise
    config = client.get_collection(COLLECTION).config.params.vectors
    if not isinstance(config, models.VectorParams) or config.size != DIMENSIONS or config.distance != models.Distance.COSINE:
        raise ValueError(f"{COLLECTION} requires one unnamed {DIMENSIONS}-dimensional cosine vector")


def point_id(chunk_id):
    return str(uuid.uuid5(uuid.NAMESPACE_URL, "urn:livermore:chunk:" + chunk_id))


def verify_batch(client, points):
    expected = {p.id: p for p in points}
    stored = client.retrieve(COLLECTION, ids=list(expected), with_payload=True, with_vectors=True)
    if {p.id for p in stored} != set(expected):
        raise RuntimeError("Qdrant point IDs differ from the input batch")
    for record in stored:
        point = expected[record.id]
        if record.payload != point.payload:
            raise RuntimeError(f"Payload mismatch for {record.id}")
        vector = validate(record.vector)
        similarity = sum(a * b for a, b in zip(vector, point.vector)) / (
            math.hypot(*vector) * math.hypot(*point.vector)
        )
        if similarity < 0.99999:
            raise RuntimeError(f"Vector mismatch for {record.id}")


def ingest():
    rows = read_chunks()
    if len({point_id(row["chunk_id"]) for row in rows}) != len(rows):
        raise ValueError("Duplicate point IDs")
    with closing(connect()) as client:
        check_collection(client, create=True)
        vectors = embed([row["text"] for row in rows])
        for start in range(0, len(rows), BATCH):
            points = [
                models.PointStruct(id=point_id(row["chunk_id"]), vector=vectors[i], payload=row)
                for i, row in enumerate(rows[start:start + BATCH], start)
            ]
            client.upsert(COLLECTION, points=points, wait=True)
            verify_batch(client, points)
        total = client.count(COLLECTION, exact=True).count
        return {"collection": COLLECTION, "verified_points": len(rows), "collection_points": total, "dimensions": DIMENSIONS, "distance": "cosine"}


if __name__ == "__main__":
    try:
        print(json.dumps(ingest()))
    except Exception as exc:
        raise SystemExit(f"Ingestion failed: {exc}") from None
