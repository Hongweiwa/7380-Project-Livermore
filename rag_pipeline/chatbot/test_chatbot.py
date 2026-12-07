"""Run directly for eight live checks."""
import re
import sys
from pathlib import Path

if not __package__:
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from rag_pipeline.chatbot import rag_chatbot as bot
from rag_pipeline.chatbot.prompts import Selection, Response
from rag_pipeline.embeddings.generate_embeddings import embed

CASES = {
    "Personal Life": "What did Livermore do about his old creditors once he could afford repayment?",
    "Strategy Development": "What lesson did Livermore take from Partridge's reluctance to sell in a bull market?",
    "Timing": "How did Anaconda's behavior near $300 affect Livermore's decision to stay in the trade?",
    "Risk Management": "Why was selling profitable wheat to support losing cotton a risk management mistake?",
    "Adaptability": "How did intervention in the coffee market upset Livermore's expectations?",
    "Psychology": "How does Livermore think fear and hope can lead traders to mishandle both gains and losses?",
    None: "What ingredients do I need to bake a lemon tart?",
}


def test_rejections():
    selection = Selection(passage=2, first=1, last=1)
    response = Response(unsupported_premise="", status="answered", selections=[selection])
    passage = {"text": "A sentence without source metadata."}
    assert bot.format_answer(response, [passage]) == bot.INSUFFICIENT
    selection.passage = 1
    assert bot.format_answer(response, [passage]) == bot.INSUFFICIENT
    assert bot.format_answer(Response(unsupported_premise="", status="insufficient", selections=[]), []) == bot.INSUFFICIENT
    assert bot.answer("") == bot.INSUFFICIENT


def verify(output, passages):
    assert output not in (bot.INSUFFICIENT, bot.UNRELATED)
    _, *paragraphs, references = output.split("\n\n")
    assert paragraphs
    for paragraph in paragraphs:
        text, marker = paragraph.rsplit(" ", 1)
        assert re.fullmatch(r"\[\d+\]", marker)
        line = next(s for s in references.splitlines() if s.startswith(marker + " "))
        matches = []
        for passage in passages:
            source = " ".join(passage["text"].replace("**", "").split())
            book = passage["source_books"][0]
            if text in source and all(book[k] in line for k in ("author", "title", "edition")):
                if all(s["citation"] in line for s in passage["sources"]):
                    matches.append(passage["chunk_id"])
        assert matches, "Answer or citation absent from retrieved passages"


def run():
    test_rejections()
    assert set(CASES) == set(bot.CATEGORIES) | {None}
    unsupported = "How did Anaconda's behavior around the hundred mark affect Livermore's decision to stay in the trade?"
    # Batch only missing question embeddings. The search function uses the same cache.
    embed([*CASES.values(), unsupported])
    failures = []
    for category, question in [*CASES.items(), ("Timing", unsupported)]:
        try:
            hits = bot.search(question, top_k=5, category=category)
            passages = [h["payload"] for h in hits]
            assert len(passages) == 5
            assert all(not category or p["category"] == category for p in passages)
            response = bot.generate(question, passages)
            output = bot.format_answer(response, passages)
            print(category, output, flush=True)
            if category is None:
                assert output == bot.UNRELATED
            elif question == unsupported:
                assert output == bot.INSUFFICIENT
            else:
                verify(output, passages)
        except Exception as exc:
            failures.append((category, str(exc) if isinstance(exc, bot.ChatError) else type(exc).__name__))
    if failures:
        raise SystemExit(f"Failed checks: {failures}")
    print("Eight live checks passed.")


if __name__ == "__main__":
    try:
        run()
    except Exception as exc:
        raise SystemExit(f"Checks failed ({type(exc).__name__})") from None
