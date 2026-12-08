"""Local CSYE 7380 research workspace."""

from pathlib import Path
import streamlit as st
from research_ui.data import Problem

ROOT = Path(__file__).resolve().parent


def main():
    st.set_page_config(page_title="Livermore Research Lab", page_icon="📈", layout="wide")
    st.html("<style>" + (ROOT / "research_ui/style.css").read_text() + "</style>")
    st.logo(str(ROOT / "research_ui/wordmark.svg"), size="large")
    page = st.navigation(
        [
            st.Page(
                "research_ui/overview.py",
                title="Project Overview",
                icon=":material/space_dashboard:",
                default=True,
            ),
            st.Page(
                "research_ui/chat.py", title="AI Chatbot", icon=":material/forum:", url_path="chat"
            ),
            st.Page(
                "research_ui/backtest.py",
                title="Trading Strategy and Backtesting",
                icon=":material/candlestick_chart:",
                url_path="backtest",
            ),
            st.Page(
                "research_ui/models.py",
                title="RNN and LSTM Model Analysis",
                icon=":material/query_stats:",
                url_path="models",
            ),
            st.Page(
                "research_ui/research.py",
                title="Research and Evaluation",
                icon=":material/science:",
                url_path="research",
            ),
        ]
    )
    with st.sidebar:
        st.markdown("**CSYE 7380**  \nQuantitative trading research")
        st.caption(
            "Local classroom demonstration. Historical simulations use adjusted prices. No orders are sent."
        )
    try:
        page.run()
    except Problem as exc:
        st.warning(str(exc))
    except Exception:
        # Never display library exception bodies, environment values or request URLs.
        st.error(
            "This view could not load. Check the local dependencies and study files. Other pages remain available."
        )


if __name__ == "__main__":
    main()
