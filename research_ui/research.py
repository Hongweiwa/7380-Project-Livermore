"""Study-level evidence from the archived panel, independent of session simulations."""

import json
import pandas as pd
import plotly.graph_objects as go
import streamlit as st
from research_ui import data
from research_ui.common import (
    header,
    badge,
    cards,
    show_chart,
    pct,
    TEAL,
    NAVY,
    SLATE,
    RED,
    MODELS,
    strategy_label,
)


@st.cache_data(show_spinner=False)
def read_panel(root, stamp):
    try:
        raw = json.loads((root / "summary/dashboard.json").read_text())
    except (OSError, ValueError):
        raw = {}
    tables = {}
    for key in ("strategies", "forecasts", "quarterly", "costs"):
        df = pd.DataFrame(raw.get(key, []))
        if df.empty:
            try:
                df = pd.read_csv(root / "summary" / (key + ".csv"))
            except (OSError, ValueError):
                pass
        tables[key] = df
    return tables


def main():
    header(
        "Evidence  /  Cross-instrument study",
        "Research and Evaluation",
        "Compare the archived walk-forward experiments. New session runs stay separate from these research results.",
    )
    root = data.RESULTS
    paths = [
        root / "summary" / f
        for f in ("dashboard.json", "strategies.csv", "forecasts.csv", "quarterly.csv", "costs.csv")
    ]
    tables = read_panel(root, tuple(data.stamp(p) for p in paths))
    s = tables["strategies"]
    if s.empty:
        st.info(
            "The panel summary is missing. Restore experiments/results/summary to compare instruments."
        )
        return
    periods = tables["quarterly"].get("period", pd.Series(dtype=str)).dropna()
    span = f"{periods.min()} – {periods.max()}   ·   " if len(periods) else ""
    badge(
        "Archived panel", span + "Independent single-instrument portfolios · net of trading costs"
    )
    try:
        protocol = json.loads((root.parent / "configurations/panel.json").read_text())
        risk = protocol["risk"]
        assumptions = (
            f"Panel configuration   ·   {protocol['capital']:,.0f} initial capital per instrument"
            f"   ·   {risk['fee_bps']:g} bps commission and {risk['slippage_bps']:g} bps slippage per side"
        )
    except (OSError, ValueError, KeyError, TypeError):
        assumptions = "Panel configuration unavailable. Inspect the individual archived runs for execution costs."
    st.caption(assumptions)
    returns = s.pivot(index="symbol", columns="strategy", values="total_return")
    paired = returns.reindex(columns=["S01", "S02", "S06"]).dropna()

    def wins(base):
        return f"{(paired.S06>paired[base]).sum()} / {len(paired)}" if len(paired) else "—"

    cards(
        [
            ("Instruments", len(returns)),
            ("Strategies", len(returns.columns)),
            ("S06 beat Livermore", wins("S02")),
            ("S06 beat buy and hold", wins("S01")),
        ]
    )
    a, b, c, d = st.tabs(
        ["Portfolio comparison", "Market periods", "Trading costs", "Predictive value"]
    )
    with a:
        label = st.selectbox(
            "Comparison metric", ["Net return", "Max drawdown", "Sharpe ratio", "Market exposure"]
        )
        field = {
            "Net return": "total_return",
            "Max drawdown": "maximum_drawdown",
            "Sharpe ratio": "sharpe",
            "Market exposure": "market_exposure",
        }[label]
        matrix = s.pivot(index="strategy", columns="symbol", values=field)
        pattern = ".2f" if field == "sharpe" else ".1%"
        fig = go.Figure(
            go.Heatmap(
                z=matrix.values,
                x=matrix.columns.tolist(),
                y=[strategy_label(i) for i in matrix.index],
                colorscale=[[0, "#f8e4de"], [0.35, "#f1f6f8"], [1, "#66c5ae"]],
                showscale=False,
                xgap=3,
                ygap=3,
                texttemplate="%{z:" + pattern + "}",
                textfont=dict(color=NAVY),
                hovertemplate="%{y} · %{x}<br>%{z:" + pattern + "}<extra></extra>",
            )
        )
        fig.update_yaxes(autorange="reversed", automargin=True, tickfont=dict(size=12))
        fig.update_xaxes(automargin=True, side="top")
        fig.update_layout(
            height=390,
            margin=dict(l=12, r=6, t=35, b=10),
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
        )
        st.plotly_chart(fig, theme=None, config={"displaylogo": False})
        st.caption(
            "Each cell represents one independent account over the full study. Color spans the selected metric’s observed range. Drawdown is signed."
        )
        st.download_button(
            "Download panel metrics", s.to_csv(index=False), file_name="panel_strategies.csv"
        )
    with b:
        q = tables["quarterly"]
        if q.empty:
            st.info("Quarterly results are unavailable.")
        else:
            fig = go.Figure()
            for group, color in [("rising", TEAL), ("sideways", SLATE), ("falling", RED)]:
                g = q[q.regime == group].groupby("strategy").total_return.mean()
                fig.add_bar(
                    x=g.index, y=g, name=group.title(), marker_color=color, hovertemplate="%{y:.2%}"
                )
            st.subheader("Mean quarterly return by market direction")
            show_chart(fig, key="regimes", axis_format=".0%", dates=False)
            st.caption(
                "The instrument’s quarterly buy-and-hold return defines rising above +5%, falling below −5% and sideways in between. These retrospective labels never enter trading decisions."
            )
    with c:
        costs = tables["costs"]
        if costs.empty:
            st.info("Cost sensitivity results are unavailable.")
        else:
            st.subheader("Mean net return at different execution costs")
            fig = go.Figure()
            for cost, rows in costs.groupby("cost_bps"):
                g = rows.groupby("strategy").total_return.mean()
                fig.add_bar(x=g.index, y=g, name=f"{cost:g} bps", hovertemplate="%{y:.2%}")
            show_chart(fig, key="costs", axis_format=".0%", dates=False)
            st.caption(
                "Costs apply to each side of a trade. These are arithmetic means of full-period returns across instruments. A large move in one stock can dominate the mean."
            )
    with d:
        scores = tables["forecasts"]
        if scores.empty:
            st.info("Forecast comparisons are unavailable.")
        else:
            v = scores[scores.model.isin(["previous", "rnn", "lstm", "weighted", "equal"])].pivot(
                index="symbol", columns="model", values="return_rmse"
            )
            st.subheader("Return RMSE by instrument")
            st.dataframe(v.rename(columns=MODELS).map(pct), width="stretch")
            st.caption(
                "Lower is better. Previous close forecasts zero return. Returns on a trade also depend on entry selection, execution prices and holding time."
            )
    st.subheader("How to interpret the study")
    st.write(
        "The models use chronological training, validation and out-of-sample periods. Selection and ensemble weights use validation errors. The modern sizing and stop settings are experimental. The instruments overlap economically, and adjusted histories can be revised. Results do not establish future profitability."
    )
    report = root.parent / "Experiment_Report.md"
    if report.is_file():
        st.download_button(
            "Download experiment report · Markdown", report.read_bytes(), file_name=report.name
        )
    else:
        st.caption("The full Markdown report is unavailable.")


if __name__ == "__main__":
    main()
