"""Compare five long-only portfolios on identical out-of-sample sessions.

Run python -m backtesting.hybrid_strategy AAPL 2025-01-01 2025-04-01 --cost-bps 5
Dates are start-inclusive and end-exclusive. Each row pairs a decision made after
the previous close with its execution at today's adjusted open and valuation at
today's adjusted close. Forecasts predict today's close. The combined strategy
requires both forecasts to exceed the previous close. No forecast blocks an exit.
"""
import argparse
import json

import numpy as np
import pandas as pd

if __package__:
    from . import forecasting as fc, strategy as st
else:
    import forecasting as fc
    import strategy as st


def compare(prices, predictions, cost_bps=0.0):
    """Apply the same opening execution, fees and marking convention to all strategies."""
    if predictions.empty or not {"naive", "rnn", "lstm"}.issubset(predictions):
        raise ValueError("Expected naive, rnn and lstm forecasts for every test session")
    idx = predictions.index
    start = prices.index.get_loc(idx[0])
    if start < 200 or not idx.equals(prices.index[start:]):
        raise ValueError("Require 200 prior sessions and consecutive test targets")
    if not np.isfinite(predictions.to_numpy()).all():
        raise ValueError("Missing or non-finite forecast")
    today = prices.loc[idx]
    # The shift aligns yesterday's completed indicators with today's executable order.
    prior = st.indicators(prices).shift(1).loc[idx]
    previous = prior["Close"]
    if not np.array_equal(predictions["naive"], previous):
        raise ValueError("Naive prediction must equal the preceding session close")
    entry, exit_long = prior["entry"].astype(bool), prior["exit"].astype(bool)
    rnn = predictions["rnn"] > previous
    lstm = predictions["lstm"] > previous
    gates = {"livermore": True, "livermore_rnn": rnn, "livermore_lstm": lstm,
             "livermore_rnn_lstm": rnn & lstm}
    holdings = {"buy_and_hold": pd.Series(1, index=idx)}
    holdings.update({name: st.positions(entry & gate, exit_long) for name, gate in gates.items()})
    strategies = {}
    for name, position in holdings.items():
        orders, returns = st.open_returns(today["Open"], today["Close"], previous, position, cost_bps)
        cumulative, drawdown, summary = st.performance(returns)
        strategies[name] = dict(
            **summary, trades=int(orders.abs().sum()), signals=orders.tolist(),
            position=position.tolist(), daily_returns=returns.tolist(),
            cumulative_returns=cumulative.tolist(), drawdown=drawdown.tolist())
    metrics = {name: fc.forecast_metrics(today["Close"], previous, predictions[name])
               for name in ("naive", "rnn", "lstm")}
    return dict(
        dates=idx.strftime("%Y-%m-%d").tolist(),
        decision_dates=prices.index[start-1:-1].strftime("%Y-%m-%d").tolist(),
        prices=dict(open=today["Open"].tolist(), close=today["Close"].tolist()),
        predictions=predictions.to_dict(orient="list"), forecast_metrics=metrics,
        indicators={k: prior[k].tolist() for k in ("50MA", "200MA", "20High", "20Low")},
        entry_condition=entry.tolist(), exit_condition=exit_long.tolist(),
        strategies=strategies, cost_bps=float(cost_bps),
        conventions=dict(
            alignment="Forecast target, fill and return share each date. Indicators use decision_dates.",
            signals="Previous-close orders filled at the open: +1 buy, -1 exit, 0 hold. Buy-and-hold enters at the first open.",
            costs="One-way basis points of wealth per fill. Final holdings marked at the close without forced sale.",
            returns="Compounded decimal returns on adjusted prices. Cash earns zero.",
            sharpe="Daily sample standard deviation, annualized with sqrt(252), zero risk-free rate. Null if undefined.",
            drawdown="Signed loss from peak closing wealth, including initial capital.",
            direction="Up/down accuracy excludes flat predictions and flat outcomes. Coverage reports the scored fraction.",
            confirmation="Predicted close above prior close. Dual confirmation requires both models. Exits use only the prior 20-session low breakout."))


def run_backtest(symbol, start_date, end_date, prices=None, *, cost_bps=0.0, epochs=100,
                 validation_fraction=.2, seed=42, cache_dir=fc.DEFAULT_CACHE):
    """Return a JSON-ready comparison. Supply adjusted Open/Close history for offline runs."""
    symbol, start, end = st.request_dates(symbol, start_date, end_date)
    if not np.isfinite(cost_bps) or not 0 <= cost_bps < 10000:
        raise ValueError("cost_bps must be in [0, 10000)")
    if prices is None:
        prices = st.download_prices(symbol, start, end, history_days=1827)
    frame = st.trading_days(prices, end)
    if frame.loc[start:].empty:
        raise ValueError("No trading sessions in the requested date range")
    if frame.index.searchsorted(start) < 200:
        raise ValueError("Provide at least 200 sessions before the first test session")
    predictions, training = fc.forecast(frame["Close"], start, symbol, epochs=epochs,
                                        validation_fraction=validation_fraction,
                                        seed=seed, cache_dir=cache_dir)
    return dict(symbol=symbol, start=start.date().isoformat(), end_exclusive=end.date().isoformat(),
                training=training, **compare(frame, predictions, cost_bps))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("symbol")
    parser.add_argument("start_date")
    parser.add_argument("end_date")
    parser.add_argument("--cost-bps", type=float, default=0)
    parser.add_argument("--epochs", type=int, default=100)
    parser.add_argument("--validation-fraction", type=float, default=.2)
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--cache-dir", default=fc.DEFAULT_CACHE)
    args = parser.parse_args()
    try:
        print(json.dumps(run_backtest(**vars(args)), allow_nan=False))
    except (ImportError, OSError, ValueError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
