"""Interactive archived and newly simulated portfolios."""

from datetime import date
import pandas as pd
import plotly.graph_objects as go
import streamlit as st

from backtesting.experiment_config import Risk, IDS
from research_ui import data
from research_ui.common import (
    STRATEGIES,
    BENCHMARK,
    TEAL,
    SLATE,
    RED,
    strategy_label,
    header,
    badge,
    cards,
    pct,
    money,
    fmt,
    show_chart,
    comparison,
)


def portfolio_charts(ledger, selected, strategy):
    equity = go.Figure()
    if strategy != BENCHMARK:
        benchmark = ledger.loc[ledger["strategy"].eq(BENCHMARK)]
        equity.add_scatter(
            x=benchmark["date"],
            y=benchmark["equity"],
            name="Buy and hold",
            line=dict(color=SLATE, dash="dot"),
            hovertemplate="%{y:,.2f}",
        )
    equity.add_scatter(
        x=selected["date"],
        y=selected["equity"],
        name=STRATEGIES.get(strategy, strategy),
        line=dict(color=TEAL, width=2.5),
        hovertemplate="%{y:,.2f}",
    )

    drawdown = go.Figure(
        go.Scatter(
            x=selected["date"],
            y=selected["drawdown"],
            name="Drawdown",
            line=dict(color=RED),
            fill="tozeroy",
            fillcolor="rgba(209, 73, 91, 0.15)",
            hovertemplate="%{y:.2%}",
        )
    )
    equity_col, drawdown_col = st.columns([3, 2])
    with equity_col:
        st.subheader("Portfolio value", divider="gray")
        show_chart(equity, key="equity_chart", axis_format=",.0f")
    with drawdown_col:
        st.subheader(
            "Drawdown",
            divider="gray",
            help="Decline from the running portfolio peak across the full backtest.",
        )
        show_chart(drawdown, key="drawdown_chart", axis_format=".0%")


def trade_activity(market, selected, symbol):
    st.subheader(f"{symbol} price and trade fills")
    price = go.Figure(
        go.Scatter(
            x=market["date"],
            y=market["Close"],
            name="Adjusted close",
            line=dict(color=SLATE, width=1.5),
            hovertemplate="%{y:,.2f}",
        )
    )
    for flag, field, name, marker, color in (
        ("entered", "entry_price", "Buy", "triangle-up", TEAL),
        ("exited", "exit_price", "Sell", "triangle-down", RED),
    ):
        fills = selected.loc[selected[flag]]
        if not fills.empty:
            price.add_scatter(
                x=fills["date"],
                y=fills[field],
                name=name,
                mode="markers",
                marker=dict(symbol=marker, color=color, size=10),
                hovertemplate="%{y:,.2f}",
            )
    show_chart(price, key="price_chart", axis_format=",.0f")

    st.subheader("Trade history")
    fills = selected.loc[selected["entered"] | selected["exited"]].sort_values(
        "date", ascending=False
    )
    if fills.empty:
        st.info("No trade fills in the selected date range.")
        return

    st.download_button(
        "Download fills CSV",
        fills.to_csv(index=False),
        file_name=f"{symbol}_fills.csv",
        mime="text/csv",
    )
    st.dataframe(
        fills[
            [
                "date",
                "entered",
                "exited",
                "entry_price",
                "exit_price",
                "exit_reason",
                "fees",
                "slippage",
                "trade_pnl",
            ]
        ],
        hide_index=True,
        column_config={
            "date": st.column_config.DateColumn("Session", format="YYYY-MM-DD"),
            "entered": st.column_config.CheckboxColumn("Buy"),
            "exited": st.column_config.CheckboxColumn("Sell"),
            "entry_price": st.column_config.NumberColumn("Entry price", format="%.2f"),
            "exit_price": st.column_config.NumberColumn("Exit price", format="%.2f"),
            "exit_reason": "Exit reason",
            "fees": st.column_config.NumberColumn("Commission", format="%.2f"),
            "slippage": st.column_config.NumberColumn("Slippage", format="%.2f"),
            "trade_pnl": st.column_config.NumberColumn("Trade P&L", format="%.2f"),
        },
    )


def settings():
    with st.form("new_backtest"):
        st.subheader("Configure a simulation")
        a, b, c = st.columns(3)
        symbol = a.text_input("Stock ticker", "AAPL", max_chars=18)
        start = b.date_input(
            "Start date", date(2022, 1, 1), min_value=date(1970, 1, 1), max_value=date.today()
        )
        end = c.date_input(
            "End date · inclusive",
            date(2025, 12, 31),
            min_value=date(1970, 1, 1),
            max_value=date.today(),
        )
        strategies = st.multiselect(
            "Strategies", IDS, default=list(IDS), format_func=strategy_label
        )
        st.caption(
            "Buy and hold is always included. Amounts use the instrument’s quote currency without FX conversion. Every new portfolio begins in cash. Decisions use the previous close and execute at the next open."
        )
        a, b, c = st.columns(3)
        capital = a.number_input(
            "Initial capital (quote currency)",
            min_value=1.0,
            max_value=1e10,
            value=100000.0,
            step=1000.0,
        )
        fee = b.number_input("Commission (bps per side)", 0.0, 500.0, 3.0, step=1.0)
        slip = c.number_input("Slippage (bps per side)", 0.0, 500.0, 2.0, step=1.0)
        with st.expander("Exposure, position sizing and stops"):
            a, b = st.columns(2)
            exposure = a.slider("Maximum entry allocation (%)", 0, 100, 100)
            reserve = b.slider("Minimum cash at entry (%)", 0, 100, 0)
            st.caption(
                "The tighter limit applies to all portfolios, including the benchmark. Weights drift after entry."
            )
            sizes = [
                col.slider(name, 0, 100, n)
                for col, name, n in zip(
                    st.columns(3),
                    ("Neither positive (%)", "One positive (%)", "Both positive (%)"),
                    (25, 50, 100),
                )
            ]
            st.caption(
                "S07 and S08 apply these percentages to the available allocation. S08 also requires a positive weighted forecast."
            )
            a, b = st.columns(2)
            fixed = a.number_input("S08 fixed stop (%)", 0.0, 99.0, 8.0)
            trailing = b.number_input("S08 trailing stop (%)", 0.0, 99.0, 10.0)
            atr = a.number_input("S08 ATR multiple", 0.0, 100.0, 3.0, step=0.5)
            dd = b.number_input("S08 drawdown halt (%)", 0.0, 99.0, 20.0)
            st.caption(
                "Zero disables a stop or halt. A gap fills at the open. An intraday touch assumes trading through the active stop. Trailing levels use prior highs. The drawdown halt exits at the next open and blocks reentry. AI never vetoes a required exit."
            )
        fresh = "Compute from price history"
        source = st.selectbox("Neural forecast source", ["Automatic", *data.archives(), fresh])
        archive = None if source in ("Automatic", fresh) else source
        st.caption(
            "Automatic reuses matching panel forecasts first. Select a specific archive to reproduce it without fitting. Outside archive coverage, the engine uses local prices or Yahoo Finance and may train missing models. This can take several minutes. S01 and S02 alone skip forecasting."
        )
        submitted = st.form_submit_button("Run Backtest", type="primary", width="stretch")
    if submitted:
        study = None
        try:
            risk = Risk(
                exposure=exposure / 100,
                reserve=reserve / 100,
                sizes=tuple(v / 100 for v in sizes),
                fixed=fixed / 100 or None,
                trailing=trailing / 100 or None,
                atr=atr or None,
                drawdown=dd / 100 or None,
                fee_bps=fee,
                slippage_bps=slip,
            )
            with st.spinner(
                "Checking history, preparing forecasts and running the portfolio ledger…"
            ):
                study = data.run(
                    symbol,
                    start,
                    end,
                    capital,
                    risk,
                    strategies,
                    reuse=source != fresh,
                    prior=st.session_state.get("latest"),
                    archive=archive,
                )
            st.session_state.latest = study
            st.session_state.active_study = f"New run · {study.symbol}"
            st.session_state.pop("models_study", None)
            st.success(
                "Backtest complete. Results are available below and on the model analysis page."
            )
        except data.Problem as exc:
            st.error(str(exc))
        except Exception:
            st.error("The simulation failed. Check the date range, inputs and model dependencies.")
        if study is None and "latest" in st.session_state:
            st.warning("The last successful run is still displayed below.")
    return st.session_state.get("latest")


def display(study, new):
    badge(
        "New simulation" if new else "Archived study",
        f"{study.symbol}   ·   {study.span}   ·   {study.source}",
    )
    required = {
        "strategy",
        "date",
        "equity",
        "drawdown",
        "entered",
        "exited",
        "entry_price",
        "exit_price",
        "exit_reason",
        "fees",
        "slippage",
        "trade_pnl",
    }
    if (
        study.summary.empty
        or "strategy" not in study.summary
        or study.ledger.empty
        or not required <= set(study.ledger)
    ):
        st.info("Portfolio metrics or trade records are missing from this study.")
        return
    choices = [s for s in IDS if s in set(study.summary.strategy) & set(study.ledger.strategy)]
    if not choices:
        st.info("No matching strategy and ledger records.")
        return
    key = f"{new}_{study.symbol}_{study.span}"
    strategy = st.selectbox(
        "Portfolio",
        choices,
        index=choices.index("S02") if "S02" in choices else 0,
        format_func=strategy_label,
        key="portfolio_" + key,
    )
    stats = study.summary.set_index("strategy").loc[strategy]
    risk = study.config.get("risk", {})
    if {"fee_bps", "slippage_bps"} <= set(risk):
        st.caption(
            f"Starting capital {money(stats.get('initial_capital'))}   ·   {risk['fee_bps']:g} bps commission + {risk['slippage_bps']:g} bps slippage per fill   ·   Full-period metrics"
        )
    cards(
        [
            ("Final equity", money(stats.get("final_value"))),
            ("Net return", pct(stats.get("total_return"))),
            ("Max drawdown", pct(stats.get("maximum_drawdown"))),
            ("Sharpe ratio", fmt(stats.get("sharpe"))),
        ]
    )
    reason = stats.get("no_completed_trade_reason")
    if isinstance(reason, str) and reason:
        st.info(reason + ". Undefined ratios appear as a dash.")
    perf, trades, compare, details = st.tabs(
        ["Portfolio", "Trade activity", "Compare strategies", "Run details"]
    )
    with perf:
        dates = st.date_input(
            "Chart and trade window",
            value=(study.market.index.min().date(), study.market.index.max().date()),
            min_value=study.market.index.min().date(),
            max_value=study.market.index.max().date(),
            key="range_" + key,
        )
        st.caption(
            "The window filters charts and trade history. Portfolio values and drawdowns retain the full run’s starting point."
        )
    if dates and len(dates) == 2:
        a, b = map(pd.Timestamp, dates)
        ledger = study.ledger.loc[study.ledger.date.between(a, b)].sort_values("date")
        selected = ledger[ledger.strategy == strategy]
        if not selected.empty:
            with perf:
                portfolio_charts(ledger, selected, strategy)
                cards(
                    [
                        ("Closed trades", stats.get("completed_trades", "—")),
                        ("Market exposure", pct(stats.get("market_exposure"))),
                        ("Trading costs", money(stats.get("transaction_costs"))),
                        ("Win rate", pct(stats.get("win_rate"))),
                    ]
                )
            with trades:
                trade_activity(
                    study.market.loc[a:b].rename_axis("date").reset_index(), selected, study.symbol
                )
        else:
            with perf:
                st.info("Choose a window containing a trading session.")
            with trades:
                st.info("No sessions in the chart window.")
    else:
        with perf:
            st.info("Choose both dates to see the charts.")
        with trades:
            st.info("Complete the chart window on the Portfolio tab.")
    with compare:
        st.subheader("Full-period performance")
        comparison(study.summary)
        st.caption(
            "Returns compound after costs. A dash or blank indicates an undefined metric. Open positions are marked at the last close."
        )
        st.download_button(
            "Download performance CSV",
            study.summary.to_csv(index=False),
            file_name=f"{study.symbol}_performance.csv",
        )
    with details:
        st.write(
            "The Livermore rule buys above the 50- and 200-session moving averages and the preceding 20-close high. A close below the preceding 20-close low orders an exit at the next open. Neutral sessions retain the position."
        )
        if study.config:
            st.json(
                {k: v for k, v in study.config.items() if k not in ("models", "input_key")},
                expanded=False,
            )
        st.download_button(
            "Download daily ledger",
            study.ledger.to_csv(index=False),
            file_name=f"{study.symbol}_ledger.csv",
        )
        st.page_link(
            "research_ui/models.py",
            label="Inspect forecasts and validation",
            icon=":material/query_stats:",
        )


def main():
    header(
        "Simulation  /  Portfolio ledger",
        "Trading Strategy and Backtesting",
        "Explore a saved experiment or run a fresh portfolio with your own execution costs and risk limits.",
    )
    mode = st.segmented_control(
        "Workspace",
        ["Archived results", "New backtest"],
        default="Archived results",
        selection_mode="single",
        label_visibility="collapsed",
    )
    new = mode == "New backtest"
    if new:
        study = settings()
    else:
        paths = data.archives()
        if not paths:
            st.info("No archived results found. Choose New backtest to run the engine.")
            return
        label = st.selectbox("Archived study", list(paths), key="archive_picker")
        st.session_state.active_study = label
        study = data.load(paths[label])
    if study is not None:
        if new:
            st.session_state.active_study = f"New run · {study.symbol}"
        display(study, new)


if __name__ == "__main__":
    main()
