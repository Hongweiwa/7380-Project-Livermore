"""Run directly for an interactive session, or pass a question and --category."""
import argparse
import json
import os
import re
import sys
from decimal import Decimal
from pathlib import Path

from openai import OpenAI, OpenAIError

if not __package__:
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from rag_pipeline.chatbot.prompts import Response, SYSTEM
from rag_pipeline.vector_store.search import search

CATEGORIES = ("Personal Life", "Strategy Development", "Timing", "Risk Management",
              "Adaptability", "Psychology")
INSUFFICIENT = "The retrieved passages do not provide enough evidence to answer that question."
UNRELATED = "I can answer questions about Jesse Livermore and the trading experiences in Lefèvre’s account."
MODEL = os.getenv("OPENAI_CHAT_MODEL") or "gpt-4.1-mini"


class ChatError(Exception):
    """A message safe to display without request details or credentials."""


def citation(payload):
    if payload.get("managed_by") == "incremental-v1":
        references = []
        for source in payload["sources"]:
            label = f"{source['source_file']}, {source['locator']}"
            if not source["locator"] or source["citation"] != label or source["source_file"] not in payload["source_files"]:
                raise ValueError("Invalid document citation")
            if label not in references:
                references.append(label)
        if not references:
            raise ValueError("Missing document citation")
        return " | ".join(references)
    book, = payload["source_books"]
    references = []
    for source in payload["sources"]:
        chapter = source["chapter"]
        first, last = source["printed_page_start"], source["printed_page_end"]
        if (source["source_file"] not in payload["source_files"] or
                not re.fullmatch(r"[IVXLCDM]+", chapter) or not 0 < first <= last):
            raise ValueError("Invalid source")
        pages = f"p. {first}" if first == last else f"pp. {first}–{last}"
        label = f"Chapter {chapter}, {pages}"
        if label != source["citation"] or label not in payload["citation_line"]:
            raise ValueError("Inconsistent source")
        references.append(label)
    if not references or not all(book.get(k) for k in ("author", "title", "edition")):
        raise ValueError("Missing citation")
    return f"{book['author']}, {book['title']} ({book['edition']}). " + ". ".join(references) + "."


def sentences(passage):
    # Preserve qualifications in the notes while removing Markdown emphasis.
    text = " ".join(passage.get("answer_text", passage["text"]).replace("**Interpretation.** ", "Interpretation. ").split())
    return re.split(r"(?<!Mr\.)(?<!Mrs\.)(?<!Dr\.)(?<!St\.)(?<!Interpretation\.)(?<=[.!?])\s+(?=[A-Z0-9“])", text)


def format_answer(response, passages):
    if response is None or response.status == "insufficient":
        return INSUFFICIENT
    if response.status == "unrelated":
        return UNRELATED
    if response.unsupported_premise.strip():
        return INSUFFICIENT
    if not 1 <= len(response.selections) <= 3:
        return INSUFFICIENT
    paragraphs, sources, used = [], [], set()
    for selection in response.selections:
        if not 1 <= selection.passage <= len(passages):
            return INSUFFICIENT
        passage = passages[selection.passage - 1]
        try:
            lines = sentences(passage)
            reference = citation(passage)
        except (KeyError, TypeError, ValueError):
            return INSUFFICIENT
        if not 1 <= selection.first <= selection.last <= len(lines):
            return INSUFFICIENT
        positions = {(selection.passage, i) for i in range(selection.first, selection.last + 1)}
        if positions & used:
            return INSUFFICIENT
        used.update(positions)
        start = selection.first - 1
        # Keep the antecedent when the selected opening depends on earlier sentences.
        while start and (selection.passage, start) not in used and re.search(r"\b(he|him|his|she|her|that reasoning|this|these|those)\b", lines[start], re.I):
            if "Livermore" in lines[start]:
                break
            start -= 1
        used.update((selection.passage, i) for i in range(start + 1, selection.first))
        text = " ".join(lines[start:selection.last])
        if not text or re.search(r"\blivingstone?\b", text, re.I):
            return INSUFFICIENT
        if reference not in sources:
            sources.append(reference)
        paragraphs.append(f"{text} [{sources.index(reference) + 1}]")
    attribution = "From the research notes on Jesse Livermore in Edwin Lefèvre’s fictionalized account"
    if any(passages[s.passage - 1].get("managed_by") == "incremental-v1" for s in response.selections):
        attribution = "From the cited sources on Jesse Livermore"
    references = "\n".join(f"[{i}] {source}" for i, source in enumerate(sources, 1))
    return "\n\n".join([attribution, *paragraphs, references])


def price_levels(text):
    """Normalize explicit prices, including round levels written in words."""
    units = "one two three four five six seven eight nine".split()
    def hundreds(match):
        unit = match.group(1) or "one"
        return str(100 * (units.index(unit) + 1))

    text = re.sub(r"(?<=\d),(?=\d{3}\b)", "", text.lower())
    text = re.sub(r"\b(?:(" + "|".join(units) + r")[ -])?hundred\b", hundreds, text)
    return text


def unsupported_price(question, passages):
    levels = re.findall(
        r"(?:\$\s*|\b(?:price of|priced at|trading at)\s+)(\d+(?:\.\d+)?)"
        r"|\b(\d+(?:\.\d+)?)(?=[ -](?:mark|level|dollars?)\b)",
        price_levels(question),
    )
    if not levels:
        return False
    available = {Decimal(n) for p in passages
                 for n in re.findall(r"\b\d+(?:\.\d+)?\b", price_levels(p.get("answer_text", p["text"])))}
    return any(Decimal(a or b) not in available for a, b in levels)


def generate(question, passages):
    if not passages or any(not p.get("text") for p in passages):
        return None
    if unsupported_price(question, passages):
        return None
    context = [{"passage": i, "heading": p["heading"],
                "sentences": dict(enumerate(sentences(p), 1))}
               for i, p in enumerate(passages, 1)]
    try:
        with OpenAI(timeout=45, max_retries=1) as client:
            result = client.chat.completions.parse(
                model=MODEL, response_format=Response,
                messages=[
                    {"role": "system", "content": SYSTEM},
                    {"role": "user", "content": json.dumps(
                        {"question": question, "passages": context}, ensure_ascii=False)},
                ],
            )
        return result.choices[0].message.parsed
    except OpenAIError as exc:
        status = getattr(exc, "status_code", None)
        raise ChatError(f"OpenAI chat request failed ({status or type(exc).__name__}). Check model, access and connectivity.") from None
    except (ValueError, IndexError, AttributeError):
        raise ChatError("The chat response could not be validated.") from None


def answer(question, category=None):
    question = question.strip()
    if not question:
        return INSUFFICIENT
    if category is not None and category not in CATEGORIES:
        raise ChatError("Unknown category. Choose one of " + ", ".join(CATEGORIES))
    try:
        hits = search(question, top_k=5, category=category)
        passages = [hit["payload"] for hit in hits]
    except Exception as exc:
        raise ChatError(f"Retrieval failed ({type(exc).__name__}). Check Qdrant and embedding access.") from None
    return format_answer(generate(question, passages), passages)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("question", nargs="?")
    parser.add_argument("--category", choices=CATEGORIES)
    args = parser.parse_args()
    if args.question is not None:
        try:
            print(answer(args.question, args.category))
        except ChatError as exc:
            raise SystemExit(str(exc)) from None
        return
    category = args.category
    print("Ask a question. Use /category NAME, /all or /quit.")
    print("Categories: " + ", ".join(CATEGORIES))
    while True:
        try:
            question = input(f"[{category or 'All'}] > ").strip()
            if question in ("/quit", "/exit"):
                break
            if question == "/all":
                category = None
            elif question.startswith("/category"):
                choice = question.removeprefix("/category").strip().casefold()
                match = next((c for c in CATEGORIES if c.casefold() == choice), None)
                if match:
                    category = match
                else:
                    print("Choose one of " + ", ".join(CATEGORIES))
            elif question:
                print(answer(question, category))
        except ChatError as exc:
            print(exc, file=sys.stderr)
        except (EOFError, KeyboardInterrupt):
            break


if __name__ == "__main__":
    main()
