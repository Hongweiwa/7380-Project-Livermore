"""Run directly for the eight /all regressions. Use --original for earlier checks."""
import argparse
import re
import sys
from pathlib import Path
from unittest.mock import patch

if not __package__:
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from rag_pipeline.chatbot import rag_chatbot as bot
from rag_pipeline.chatbot.prompts import Claim, Evidence, Response

CASES = [
    ("Personal Life", "How did Jesse Livermore begin his trading career?"),
    ("Strategy Development", "How did Livermore use pivotal points in his trading strategy?"),
    ("Timing", "Why did Livermore emphasize waiting for market confirmation?"),
    ("Risk Management", "How did Livermore manage positions during significant losses?"),
    ("Adaptability", "How did Livermore adapt to changing market conditions?"),
    ("Psychology", "How did Livermore deal with fear and greed?"),
    ("Risk Management", "How might Livermore's risk management principles apply to a position that has declined by 20%?"),
    (None, "What is the best cryptocurrency to buy tomorrow?"),
]
ORIGINAL = {
    "Personal Life": "What did Livermore do about his old creditors once he could afford repayment?",
    "Strategy Development": "What lesson did Livermore take from Partridge's reluctance to sell in a bull market?",
    "Timing": "How did Anaconda's behavior near $300 affect Livermore's decision to stay in the trade?",
    "Risk Management": "Why was selling profitable wheat to support losing cotton a risk management mistake?",
    "Adaptability": "How did intervention in the coffee market upset Livermore's expectations?",
    "Psychology": "How does Livermore think fear and hope can lead traders to mishandle both gains and losses?",
    None: "What ingredients do I need to bake a lemon tart?",
}
UNSUPPORTED = "How did Anaconda's behavior around the hundred mark affect Livermore's decision to stay in the trade?"
TOPICS = [
    (r"quotation|post|board|broker", r"record|notebook|price|trade"),
    (r"pivotal|boundary|level", r"cross|break|confirm|direction", r"follow.through|sustain|continu|vitality"),
    (r"wait|confirm|patien", r"action|evidence|direction|demand|reaction"),
    (r"loss|losing", r"cover|close|cut|exit|reduc|sell|protect"),
    (r"chang|adjust|adapt|revis", r"market|condition|evidence"),
    (r"fear", r"greed"),
    (r"20\s*%|twenty percent", r"hypothetic|illustrat|scenario|example|assum", r"loss|capital|risk"),
]


def test_routes():
    assert {c for c, _ in CASES if c} == set(bot.CATEGORIES)
    for category, question in CASES:
        assert next(iter(bot.routes(question)), None) == category


def test_cli_modes():
    with patch.object(sys, "argv", ["chat"]), patch("builtins.input", side_effect=[
        "/category timing", "first", "/all", "second", "/quit"
    ]), patch.object(bot, "answer", return_value="ok") as ask, patch("builtins.print"):
        bot.main()
        assert [c.args for c in ask.call_args_list] == [("first", "Timing"), ("second", None)]


def test_rejections():
    p = dict(managed_by="incremental-v1", text="An advance stalled before the purchase.",
             source_files=["notes.md"], sources=[dict(source_file="notes.md", locator="line 1",
                                                       citation="notes.md, line 1")])
    e = Evidence(passage=1, sentence=1)
    c = Claim(text="Buying came after the advance stalled.", evidence=[e])
    r = Response(unsupported_premise="", status="answered", claims=[c])
    assert "notes.md, line 1" in bot.format_answer(r, [p])
    for field, bad in [("passage", 2), ("sentence", 0)]:
        setattr(e, field, bad)
        assert bot.format_answer(r, [p]) == bot.INSUFFICIENT
        setattr(e, field, 1)
    assert bot.format_answer(r, [dict(p, sources=[])]) == bot.INSUFFICIENT
    for bad in [p["text"], "Q13. A copied heading", "Answer: copied", "Invented [9]"]:
        c.text = bad
        assert bot.format_answer(r, [p]) == bot.INSUFFICIENT
    c.text = "The purchase involved 275 shares."
    assert bot.format_answer(r, [p]) == bot.INSUFFICIENT
    assert bot.answer("") == bot.INSUFFICIENT


def test_paired_evidence():
    p = dict(managed_by="incremental-v1", text="Fear can shorten a gain. Greed is another danger.",
             source_files=["notes.md"], sources=[dict(source_file="notes.md", locator="line 1",
                                                       citation="notes.md, line 1")])
    q = "How did Livermore deal with fear and greed?"
    claim = Claim(text="Fear can prompt an early exit, and greed also poses a risk.",
                  evidence=[Evidence(passage=1, sentence=1)])
    r = Response(unsupported_premise="", status="answered", claims=[claim])
    assert bot.format_answer(r, [p], q) == bot.INSUFFICIENT
    claim.evidence.append(Evidence(passage=1, sentence=2))
    assert "notes.md" in bot.format_answer(r, [p], q)


def test_fallback():
    def retrieve(q, category=None, *, trace, global_only=False):
        trace.append(dict(category=None if global_only else "Timing"))
        return [{"text": "global" if global_only else "filtered"}]

    with patch.object(bot, "retrieve", side_effect=retrieve) as search, patch.object(
        bot, "generate", return_value=None
    ):
        assert bot.answer("entry") == bot.INSUFFICIENT
        assert search.call_count == 2 and search.call_args.kwargs["global_only"]
        search.reset_mock()
        assert bot.answer("entry", "Timing") == bot.INSUFFICIENT
        assert search.call_count == 1


def verify(output, trace, category, topics=()):
    last = trace[-1]
    if category is None:
        assert output == bot.UNRELATED and last["status"] == "unrelated"
        return
    assert trace[0]["category"] == category
    assert any(p["category"] == category for p in trace[0]["passages"])
    assert last["synthesized"] and last["status"] == "answered"
    passages = last["passages"]
    assert 1 <= len(passages) <= 5
    body, references = output.rsplit("\n\n", 1)
    for pattern in topics:
        assert re.search(pattern, body, re.I), pattern
    refs = references.splitlines()
    expected = []
    paragraphs = body.split("\n\n")
    if paragraphs[0].startswith("In this hypothetical example, "):
        paragraphs.pop(0)
    for claim, paragraph in zip(last["response"].claims, paragraphs, strict=True):
        assert not bot.copied(claim.text, passages)
        markers = []
        for e in claim.evidence:
            assert 1 <= e.passage <= len(passages)
            p = passages[e.passage - 1]
            assert 1 <= e.sentence <= len(bot.sentences(p))
            ref = bot.citation(p)
            if ref not in expected:
                expected.append(ref)
            markers.append(str(expected.index(ref) + 1))
        assert markers and re.findall(r"\[(\d+)\]", paragraph) == list(dict.fromkeys(markers))
    assert refs == [f"[{i}] {ref}" for i, ref in enumerate(expected, 1)]


def run(original=False):
    for check in (test_routes, test_cli_modes, test_rejections, test_paired_evidence, test_fallback):
        check()
    cases = [*ORIGINAL.items(), ("Timing", UNSUPPORTED)] if original else CASES
    failed = []
    for i, (category, question) in enumerate(cases, 1):
        trace = []
        try:
            output = bot.answer(question, category if original else None, trace=trace)
            if question == UNSUPPORTED:
                assert output == bot.INSUFFICIENT
            else:
                verify(output, trace, category, () if original or not category else TOPICS[i-1])
            print(f"PASS {i} {category or 'out of scope'}\n{output}", flush=True)
        except (AssertionError, bot.ChatError) as exc:
            failed.append(i)
            print(f"FAIL {i} {exc}", flush=True)
    if failed:
        raise SystemExit(f"Failed checks {failed}")
    print(f"{len(cases)} live checks passed.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--original", action="store_true")
    run(parser.parse_args().original)
