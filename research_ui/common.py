"""Shared presentation conventions for research pages."""

from html import escape
import pandas as pd
import streamlit as st

NAVY, TEAL, SLATE, RED, GOLD = "#173956", "#008579", "#607891", "#BA4559", "#AF691C"
COLORS = [SLATE, NAVY, "#367DB2", GOLD, "#8465A3", TEAL, "#558948", RED]
STRATEGIES = {
    "S01": "Buy and hold",
    "S02": "Livermore breakout",
    "S03": "RNN confirmation",
    "S04": "LSTM confirmation",
    "S05": "Dual confirmation",
    "S06": "Weighted ensemble",
    "S07": "Dynamic sizing",
    "S08": "Ensemble with risk controls",
}
BENCHMARK = "S01"
MODELS = {
    "previous": "Previous close",
    "rnn": "RNN",
    "lstm": "LSTM",
    "weighted": "Weighted ensemble",
    "equal": "Equal weights",
    "up": "Always up",
    "rnn_original": "Original RNN",
    "lstm_original": "Original LSTM",
}


def strategy_label(key):
    return f"{key} · {STRATEGIES.get(key,key)}"


def fmt(n, spec=".2f", prefix=""):
    return "—" if n is None or pd.isna(n) else prefix + format(n, spec)


def pct(n):
    return fmt(n, ".2%")


def money(n):
    return fmt(n, ",.2f")


def header(kicker, title, subtitle):
    st.html(f'<div class="eyebrow">{escape(kicker)}</div>')
    st.title(title)
    st.caption(subtitle)


def badge(label, detail=""):
    st.html(f'<div class="source"><span>{escape(label)}</span> {escape(detail)}</div>')


def cards(items):
    for col, (name, value) in zip(st.columns(len(items)), items):
        col.metric(name, value, border=True)


def show_chart(fig, *, key, axis_format=None, height=340, dates=True):
    fig.update_layout(
        template="plotly_white",
        height=height,
        margin=dict(l=8, r=16, t=15, b=10),
        hovermode="x unified",
        font=dict(family="Arial, sans-serif", color=NAVY, size=12),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        hoverlabel=dict(bgcolor="white", font_color=NAVY),
        legend=dict(orientation="h", y=1.02, yanchor="bottom", x=0),
        colorway=COLORS,
    )
    fig.update_xaxes(showgrid=False, hoverformat="%b %d, %Y" if dates else None)
    fig.update_yaxes(
        tickformat=axis_format, gridcolor="#E0E8EE", zerolinecolor="#A3B3C0", fixedrange=True
    )
    st.plotly_chart(fig, key=key, theme=None, config={"displaylogo": False, "scrollZoom": False})


def comparison(summary):
    if summary.empty:
        st.info("No portfolio metrics are available for this run.")
        return
    fields = {
        "strategy": "Strategy",
        "total_return": "Net return",
        "annualized_return": "Annualized",
        "maximum_drawdown": "Max drawdown",
        "sharpe": "Sharpe",
        "market_exposure": "Exposure",
        "completed_trades": "Closed trades",
        "transaction_costs": "Costs",
    }
    df = summary.reindex(columns=fields).copy()
    df["strategy"] = df.strategy.map(strategy_label)
    cols = {}
    for k, label in fields.items():
        if k in ("total_return", "annualized_return", "maximum_drawdown", "market_exposure"):
            df[k] = pd.to_numeric(df[k], errors="coerce") * 100
            cols[k] = st.column_config.NumberColumn(label, format="%.2f%%")
        elif k in ("sharpe", "transaction_costs"):
            cols[k] = st.column_config.NumberColumn(label, format="%.2f")
        else:
            cols[k] = label
    st.dataframe(df, hide_index=True, column_config=cols, width="stretch")
