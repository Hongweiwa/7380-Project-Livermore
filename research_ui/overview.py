import plotly.graph_objects as go
import streamlit as st
from research_ui.common import NAVY, SLATE, TEAL, GOLD, cards, show_chart, STRATEGIES
from research_ui.data import archives, load, Problem


def main():
    st.html(
        """<div class="hero"><small>CSYE 7380 &nbsp; / &nbsp; Quantitative finance</small>
    <div class="headline">Jesse Livermore Trading Lab</div>
    <p>Trace a trading idea to the books, test it against market history, and measure what neural forecasts add to Livermore’s breakout rules.</p></div>"""
    )
    studies = archives()
    panels = {p.name: p for p in studies.values() if p.parent.name == "panel"}
    if panels:
        left, right = st.columns([3, 1])
        left.subheader("The historical experiment")
        symbol = right.selectbox("Archived instrument", list(panels), label_visibility="collapsed")
        try:
            result = load(panels[symbol])
            st.caption(f"{symbol}   ·   {result.span}   ·   Archived walk-forward study")
            cards(
                [
                    ("Panel instruments", len(panels)),
                    ("Strategies", len(result.summary)),
                    ("Test sessions", f"{len(result.market):,}"),
                    ("Deployment folds", len(result.folds) or "—"),
                ]
            )
            if {"strategy", "date", "cumulative_return"} <= set(result.ledger):
                with st.container(border=True):
                    st.subheader("Cumulative net return")
                    fig = go.Figure()
                    for name, color in zip(("S01", "S02", "S06", "S08"), (SLATE, NAVY, TEAL, GOLD)):
                        q = result.ledger[result.ledger.strategy == name].sort_values("date")
                        if not q.empty:
                            fig.add_scatter(
                                x=q.date,
                                y=q.cumulative_return,
                                name=STRATEGIES[name],
                                line=dict(
                                    color=color, width=2, dash="dot" if name == "S01" else "solid"
                                ),
                                hovertemplate="%{y:.2%}",
                            )
                    show_chart(fig, key="overview_curve", axis_format=".0%", height=315)
                    st.caption(
                        "Four portfolios on the same dates, after costs. Select Backtesting to inspect the full ledger."
                    )
            else:
                st.info("The archived portfolio ledger is unavailable.")
        except Problem as exc:
            st.warning(str(exc))
    else:
        st.info("No panel archives found. You can still run a new experiment or ask the chatbot.")
    links = [
        (
            "research_ui/chat.py",
            "Explore the books",
            "Ask a question and inspect the cited passages.",
        ),
        (
            "research_ui/backtest.py",
            "Test a strategy",
            "Compare entries, drawdowns and net returns.",
        ),
        (
            "research_ui/models.py",
            "Inspect forecasts",
            "Check prediction errors and validation losses.",
        ),
        (
            "research_ui/research.py",
            "Evaluate evidence",
            "Compare instruments, market periods and costs.",
        ),
    ]
    for col, (page, title, description) in zip(st.columns(4), links):
        with col.container(border=True):
            st.page_link(page, label=title, icon=":material/arrow_forward:")
            st.caption(description)


if __name__ == "__main__":
    main()
