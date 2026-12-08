"""Presentation only. The existing chatbot owns routing, retrieval, synthesis and references."""

from collections import Counter
from html import escape
from contextlib import closing
import os
import re

import streamlit as st
from research_ui.common import header

EXAMPLES = {
    "Personal Life": "How did Jesse Livermore begin his trading career?",
    "Strategy Development": "How did Livermore use pivotal points in his trading strategy?",
    "Timing": "Why did Livermore emphasize waiting for market confirmation?",
    "Risk Management": "How did Livermore manage positions during significant losses?",
    "Adaptability": "How did Livermore adapt to changing market conditions?",
    "Psychology": "How did Livermore deal with fear and greed?",
}


@st.cache_data(ttl=300, show_spinner=False)
def knowledge_counts():
    from rag_pipeline.vector_store.ingest_qdrant import connect, COLLECTION, check_collection, ROOT

    if not os.getenv("QDRANT_URL"):
        path = ROOT / (os.getenv("QDRANT_PATH") or "processed_data/qdrant")
        if not (path / "meta.json").is_file():
            return None
    counts = Counter()
    with closing(connect()) as client:
        check_collection(client)
        offset = None
        while True:
            rows, offset = client.scroll(
                COLLECTION, limit=512, offset=offset, with_payload=["category"], with_vectors=False
            )
            counts.update((r.payload or {}).get("category") or "Uncategorized" for r in rows)
            if offset is None:
                return dict(counts)


def safe_text(text):
    for key in ("OPENAI_API_KEY", "QDRANT_API_KEY"):
        secret = os.getenv(key, "").strip()
        if secret:
            text = text.replace(secret, "[redacted]")
    return re.sub(r"sk-[\w-]{12,}", "[redacted]", text)


def split_answer(text):
    body, sep, refs = text.rpartition("\n\n")
    lines = refs.splitlines()
    if sep and lines and all(re.match(r"^\[\d+\] .+", s) for s in lines):
        return body, lines
    return text, []


def render_message(message):
    with st.chat_message(message["role"]):
        text = safe_text(message["text"])
        if message.get("error"):
            st.error(text)
        elif message["role"] == "user":
            st.text(text)
        else:
            body, refs = split_answer(text)
            # Plain text keeps financial amounts, Markdown links and citation numbers literal.
            for paragraph in body.split("\n\n"):
                st.html("<p>" + escape(paragraph) + "</p>")
            if refs:
                with st.expander(f"Sources ({len(refs)})"):
                    for line in refs:
                        st.text(line)
            if message.get("route"):
                st.caption(message["route"])


def main():
    header(
        "Library  /  Source-based answers",
        "AI Chatbot",
        "Ask about Jesse Livermore’s life and trading methods. Open the numbered sources beneath an answer to check its evidence.",
    )
    try:
        from rag_pipeline.chatbot.rag_chatbot import CATEGORIES, ChatError, answer
    except Exception:
        st.warning(
            "The chat dependencies are unavailable. Install requirements-streamlit.txt and restart."
        )
        return
    messages = st.session_state.setdefault("messages", [])
    configured = bool(os.getenv("OPENAI_API_KEY", "").strip())
    left, right = st.columns([3, 1])
    category = left.selectbox(
        "Search category",
        ("Automatic", *CATEGORIES),
        help="Automatic routing can use global evidence. A manual selection restricts retrieval.",
    )
    with right:
        st.write("")
        if st.button("Clear chat", disabled=not messages, width="stretch"):
            messages.clear()
            st.rerun()
    if not configured:
        st.warning(
            "Chat is offline. Configure OPENAI_API_KEY in rag_pipeline/.env and restart Streamlit. The research pages work independently."
        )
    try:
        with st.spinner("Reading collection statistics…"):
            counts = knowledge_counts()
    except Exception:
        counts = None
    if counts is None:
        st.caption(
            "Knowledge counts unavailable. Check the Qdrant path or connection and close other local clients."
        )
    else:
        with st.expander(
            f"Knowledge base   ·   {sum(counts.values()):,} indexed passages   ·   {len(counts)} categories"
        ):
            for i, (name, n) in enumerate(sorted(counts.items())):
                st.caption(f"{name}   ·   {n:,}")
                st.progress(n / max(1, sum(counts.values())))
            st.caption("Counts come from the active collection and refresh every five minutes.")
    example = None
    with st.expander("Example questions", expanded=not messages):
        cols = st.columns(2)
        for i, (name, question) in enumerate(EXAMPLES.items()):
            if category != "Automatic" and category != name:
                continue
            with cols[i % 2]:
                st.caption(name)
                if st.button(
                    question, key="example_" + str(i), width="stretch", disabled=not configured
                ):
                    example = question
        st.caption("Select an example to send it. Choose Automatic to see all six topics.")
    for message in messages:
        render_message(message)
    submitted = st.chat_input(
        "Ask about a decision, trading rule or historical example", disabled=not configured
    )
    question = (submitted or example or "").strip()
    if not question:
        return
    messages.append(dict(role="user", text=safe_text(question)))
    render_message(messages[-1])
    with st.spinner("Retrieving evidence and composing an answer…"):
        try:
            trace = []
            text = answer(question, None if category == "Automatic" else category, trace=trace)
            route = ""
            if trace and trace[-1].get("passages"):
                route = "Search   ·   " + (trace[0].get("category") or "All categories")
                if len(trace) > 1:
                    route += "   ·   Global fallback"
            messages.append(dict(role="assistant", text=safe_text(text), route=route))
        except ChatError as exc:
            # Map internal errors to known safe messages. Never echo arbitrary exception details.
            detail = (
                "Check Qdrant availability and embedding access."
                if str(exc).startswith("Retrieval")
                else "Check OpenAI access, model configuration and connectivity."
            )
            messages.append(dict(role="assistant", text="Unable to answer. " + detail, error=True))
        except Exception:
            messages.append(
                dict(
                    role="assistant",
                    text="Chat is unavailable. Check the local configuration and try again.",
                    error=True,
                )
            )
    st.rerun()


if __name__ == "__main__":
    main()
