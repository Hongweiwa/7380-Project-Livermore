"""Top-K semantic retrieval with optional exact category filtering."""
import argparse
import json
import sys
from contextlib import closing
from pathlib import Path

from qdrant_client import models

if not __package__:
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from rag_pipeline.embeddings.generate_embeddings import embed
from rag_pipeline.vector_store.ingest_qdrant import COLLECTION, check_collection, connect, point_id

QUESTIONS = {
    "Personal Life": "How did Livermore's early work with quotations shape the way he earned his living?",
    "Strategy Development": "How did Livermore use the market response to a small purchase to decide whether to build a position?",
    "Timing": "What made waiting for Bethlehem Steel to approach a particular price worth the delay?",
    "Risk Management": "Why could a trader with a sound market forecast still exhaust the cash needed to hold a position?",
    "Adaptability": "Why did switching from bucket shops to exchange execution force Livermore to change his method?",
    "Psychology": "How did another trader's persuasive cotton argument weaken Livermore's confidence in his own evidence?",
}


def query(client, vector, top_k, category):
    # Keep navigation blocks in storage for provenance. Only evidence enters retrieval.
    must = [models.FieldCondition(key="category", match=models.MatchValue(value=category))] if category else []
    condition = models.Filter(must=must, must_not=[
        models.FieldCondition(key="retrieval_excluded", match=models.MatchValue(value=True))
    ])
    limit = top_k
    while True:
        hits = client.query_points(COLLECTION, query=vector, query_filter=condition,
                                   limit=limit, with_payload=True, with_vectors=False).points
        results = {}
        for hit in hits:
            payload = hit.payload
            if point_id(payload["chunk_id"]) != hit.id or (category and payload["category"] != category):
                raise RuntimeError("Search returned an inconsistent point ID or category")
            # Keep the highest-ranked matching source, even if its equivalent has a different topic.
            key = payload.get("duplicate_of") or payload["chunk_id"]
            results.setdefault(key, {"point_id": hit.id, "score": hit.score, "payload": payload})
            if len(results) == top_k:
                break
        if len(results) == top_k or len(hits) < limit:
            return list(results.values())
        limit *= 2


def search(question, top_k=5, category=None):
    if not question.strip() or top_k < 1:
        raise ValueError("Provide a question and positive top_k")
    with closing(connect()) as client:
        check_collection(client)
        return query(client, embed([question])[0], top_k, category)


def check_retrieval(top_k):
    with closing(connect()) as client:
        check_collection(client)
        if not client.count(COLLECTION, exact=True).count:
            raise RuntimeError("Collection is empty. Complete ingestion first.")
        vectors = embed(list(QUESTIONS.values()))
        results = []
        for (category, question), vector in zip(QUESTIONS.items(), vectors, strict=True):
            for scope in (None, category):
                hits = query(client, vector, top_k, scope)
                if not hits:
                    raise RuntimeError(f"No results for {category}")
                results.append(dict(question=question, category_filter=scope, hits=[
                    dict(score=h["score"], chunk_id=h["payload"]["chunk_id"],
                         heading=h["payload"]["heading"], category=h["payload"]["category"])
                    for h in hits
                ]))
        return results


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("question", nargs="?")
    parser.add_argument("--top-k", type=int, default=5)
    parser.add_argument("--category")
    parser.add_argument("--check", action="store_true", help="Run six filtered and unfiltered retrieval checks")
    args = parser.parse_args()
    if args.top_k < 1 or bool(args.question) == args.check or (args.check and args.category):
        parser.error("Use a question or --check, with a positive --top-k. --category applies to a question.")
    try:
        result = check_retrieval(args.top_k) if args.check else search(args.question, args.top_k, args.category)
        print(json.dumps(result, ensure_ascii=False, indent=2))
    except Exception as exc:
        raise SystemExit(f"Search failed: {exc}") from None
