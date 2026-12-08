"""Offline ingestion checks and opt-in tests of the same retrieval paths as Streamlit."""

from collections import Counter
import re
from rag_pipeline.chatbot.prompts import Claim, Evidence, Response
from contextlib import closing
import os
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from qdrant_client import QdrantClient, models

from rag_pipeline import ingest, passage_categories as labels
from rag_pipeline.chatbot import rag_chatbot as bot
from rag_pipeline.chatbot.test_chatbot import verify
from rag_pipeline.vector_store.search import query

CASES = {
    "Personal Life": [
        "How did Jesse Livermore repay his creditors after his comeback?",
        "Why was the 1915 comeback such a critical point in Livermore's career?",
    ],
    "Strategy Development": [
        "What role did pivotal points play in Livermore's trading system?",
        "How did the Livermore Market Key use related stocks to identify a trend?",
    ],
    "Timing": [
        "Why did Livermore wait for Bethlehem Steel to approach 100 before buying?",
        "When did Livermore consider it safe to add to a winning position?",
    ],
    "Risk Management": [
        "How did Livermore limit risk by testing a position with a small purchase?",
        "Why did Livermore consider averaging down a threat to trading capital?",
    ],
    "Adaptability": [
        "How did Livermore adapt after moving from bucket shops to the New York exchange?",
        "How did Livermore adjust his approach after government intervention in coffee?",
    ],
    "Psychology": [
        "How did Livermore describe the reversal of fear and hope in speculators?",
        "Why did Livermore regard the impulse to trade constantly as a weakness?",
    ],
}


class IncrementalLabels(unittest.TestCase):
    def test_markdown_maps_match_original_blocks(self):
        files = list(labels.MAPS.glob("Jesse*.md"))
        self.assertTrue(files)
        for path in files:
            original = ingest.ROOT.parent / "additional_knowledge" / path.name
            rows = labels.read_map(path, path.stat().st_mtime_ns)
            seen = set()
            lines = original.read_text().splitlines()
            for (category, text), sources in ingest.additions(
                [original], "Uncategorized", Counter()
            ).items():
                payload = ingest.payload_for(category, text, sources)
                if payload["retrieval_excluded"]:
                    self.assertNotIn("*Source:*", text)
                    continue
                key = payload["passage_id"]
                self.assertNotIn(key, seen)
                seen.add(key)
                first, last = map(int, re.findall(r"\d+", sources[0]["locator"]))
                self.assertEqual(text, "\n".join(lines[first - 1 : last]).strip())
                self.assertIn("*Source:* " + payload["source_reference"], text)
                self.assertIn(bot.document_reference(text), bot.citation(payload))
                self.assertIn(payload["category"], bot.CATEGORIES)
            self.assertEqual(seen, set(rows))

    def test_numeric_retry_still_rejects_unsupported_numbers(self):
        p = dict(
            managed_by="incremental-v1",
            text="He waited for confirmation.",
            source_files=["fixture.md"],
            sources=[
                dict(source_file="fixture.md", locator="line 1", citation="fixture.md, line 1")
            ],
        )
        invalid = Response(
            status="answered",
            unsupported_premise="",
            claims=[Claim(text="He waited for 100.", evidence=[Evidence(passage=1, sentence=1)])],
        )
        with patch.object(bot, "retrieve", return_value=[p]), patch.object(
            bot, "generate", return_value=invalid
        ) as generate:
            trace = [dict(category="Timing")]
            self.assertEqual(bot.answer("Why wait?", "Timing", trace=trace), bot.INSUFFICIENT)
            self.assertEqual(generate.call_count, 2)
            self.assertTrue(generate.call_args.kwargs["repair_numbers"])

    def test_relabel_and_repeat_without_embedding(self):
        with TemporaryDirectory() as tmp, closing(QdrantClient(":memory:")) as client:
            folder = Path(tmp)
            body = "### Q1. Fixture\n\n**A:** Fixture text.\n\n*Source:* Test reference"
            src = dict(
                source_id="additional_knowledge/fixture.md",
                source_file="fixture.md",
                part=1,
                heading="Q1. Fixture",
                locator="lines 1–5",
                citation="fixture.md, lines 1–5",
            )
            payload = ingest.payload_for("Timing", body, [src])
            payload["custom"] = "preserved"
            pid = ingest.point_id(payload["chunk_id"])
            client.create_collection(
                ingest.COLLECTION,
                vectors_config=models.VectorParams(size=2, distance=models.Distance.COSINE),
            )
            client.upsert(
                ingest.COLLECTION,
                points=[models.PointStruct(id=pid, vector=[1.0, 0.0], payload=payload)],
            )
            (folder / "fixture.md").write_text(
                f"| Q1 | Risk Management | Timing | yes | | {ingest.digest(body)} |\n"
            )
            with patch.object(labels, "MAPS", folder), patch.object(
                ingest, "embed", side_effect=AssertionError
            ):
                for changed in [1, 0]:
                    stats = Counter()
                    ingest.sync(
                        client,
                        [Path(src["source_id"])],
                        {("Timing", body): [src]},
                        stats,
                        preserve_existing=True,
                    )
                    self.assertEqual(stats["metadata_updated"], changed)
                with self.assertRaises(ValueError):
                    ingest.payload_for("Timing", body + " changed", [src])
                hits = query(client, [1.0, 0.0], 1, "Risk Management")
                self.assertEqual(hits[0]["point_id"], pid)
                self.assertEqual(hits[0]["payload"]["custom"], "preserved")
                self.assertEqual(hits[0]["payload"]["sources"], [src])
                self.assertEqual(query(client, [1.0, 0.0], 1, "Timing"), [])

    def test_filter_and_duplicate_backfill(self):
        with closing(QdrantClient(":memory:")) as client:
            client.create_collection(
                ingest.COLLECTION,
                vectors_config=models.VectorParams(size=2, distance=models.Distance.COSINE),
            )
            points = []
            for n in range(4):
                key = str(n)
                points.append(
                    models.PointStruct(
                        id=ingest.point_id(key),
                        vector=[1.0, n / 10],
                        payload=dict(
                            chunk_id=key,
                            category="Timing",
                            retrieval_excluded=n == 0,
                            duplicate_of="1" if n == 2 else None,
                        ),
                    )
                )
            client.upsert(ingest.COLLECTION, points=points)
            for scope in [None, "Timing"]:
                self.assertEqual(
                    [h["payload"]["chunk_id"] for h in query(client, [1.0, 0.0], 2, scope)],
                    ["1", "3"],
                )


@unittest.skipUnless(
    os.getenv("LIVE_LIVERMORE") == "1", "Uses live OpenAI and the configured collection"
)
class LiveRetrieval(unittest.TestCase):
    def test_topics(self):
        self.assertEqual(set(CASES), set(bot.CATEGORIES))
        for category, questions in CASES.items():
            covered = set()
            for question in questions:
                for scope in [None, category]:
                    with self.subTest(question=question, scope=scope):
                        trace = []
                        output = bot.answer(question, scope, trace=trace)
                        verify(output, trace, category)
                        passages = trace[0]["passages"]
                        self.assertEqual(len(passages), 5)
                        self.assertEqual(
                            len({p.get("duplicate_of") or p["chunk_id"] for p in passages}), 5
                        )
                        if any(
                            p.get("passage_id")
                            and p.get("source_reference")
                            and p["category"] == category
                            for p in passages
                        ):
                            covered.add(scope)
                        if scope:
                            self.assertTrue(all(p["category"] == scope for p in passages))
                        for p in passages:
                            self.assertTrue(bot.citation(p))
                            if p.get("source_reference"):
                                self.assertIn(p["source_reference"], p["text"])
            self.assertEqual(covered, {None, category})


if __name__ == "__main__":
    unittest.main()
