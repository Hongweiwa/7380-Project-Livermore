"""Long-only backtest of the rules in JesseLivermore_Assignment.ipynb.

Dates follow the notebook's Yahoo convention: start inclusive, end exclusive.
Use adjusted daily Open and Close on the same basis. Earlier sessions warm up
the indicators only. Start flat and measure both portfolios from the first
in-range close. A short history delays entry until 200 closes are available.

The notebook's breakout compares today's close with the preceding 20 closes.
Both moving averages include today's close. Unlike the notebook's same-day
return calculation, a decision at the close can trade only at the next open.
A sell exits to cash. Hold between trades and ignore repeated entry/exit
conditions. Signal is the close decision (+1 buy, -1 exit, 0 no order).
Trade is the next-open fill and Position is exposure after that fill (0 or 1).
An order on the final close stays unfilled. Open holdings are marked to market.

Compound daily wealth from 1.0 and report maximum drawdown as the most negative
close-to-peak return, including starting wealth. Assume full investment, zero
cash yield, no fees, taxes or slippage. Adjusted prices include distributions.
"""
import argparse
import json

import numpy as np
import pandas as pd


def download_prices(symbol, start, end):
    import yfinance as yf

    # Allow for nontrading days before the first requested 200-session average.
    history_start = start - pd.Timedelta(days=400)
    prices = yf.download(symbol, start=history_start, end=end, auto_adjust=True,
                         progress=False, threads=False)
    if prices.empty:
        raise ValueError(f"No prices returned for {symbol}")
    if isinstance(prices.columns, pd.MultiIndex):
        prices = prices.xs(symbol, axis=1, level="Ticker")
    return prices


def trading_days(prices, end):
    if not {"Open", "Close"}.issubset(prices.columns) or not prices.columns.is_unique:
        raise ValueError("Supply one adjusted Open and Close per trading session")
    frame = prices[["Open", "Close"]].copy()
    dates = pd.DatetimeIndex(frame.index)
    frame.index = dates.tz_localize(None).normalize()
    if frame.index.hasnans:
        raise ValueError("Invalid trading date")
    frame = frame.loc[frame.index < end].sort_index().astype(float)
    if not frame.index.is_unique:
        raise ValueError("Duplicate trading session")
    if not np.isfinite(frame.to_numpy()).all() or (frame <= 0).any().any():
        raise ValueError("Open and Close must be finite positive prices")
    return frame


def run_backtest(symbol, start_date, end_date, prices=None):
    """Return decimal summary metrics and a daily DataFrame. Pass prices for offline use."""
    symbol = symbol.strip().upper()
    if not symbol or any(c.isspace() or c == "," for c in symbol):
        raise ValueError("Provide one stock symbol")
    start, end = (pd.Timestamp(d).tz_localize(None).normalize() for d in (start_date, end_date))
    if not start < end:
        raise ValueError("Start date must precede the exclusive end date")
    if prices is None:
        prices = download_prices(symbol, start, end)
    frame = trading_days(prices, end)
    close = frame["Close"]
    frame["50MA"] = close.rolling(50).mean()
    frame["200MA"] = close.rolling(200).mean()
    prior = close.shift(1).rolling(20)
    frame["20High"] = prior.max()
    frame["20Low"] = prior.min()

    daily = frame.loc[start:].copy()
    if daily.empty:
        raise ValueError("No trading sessions in the requested date range")
    close = daily["Close"]
    opening = daily["Open"]
    enter = (close > daily["20High"]) & (close > daily["50MA"]) & (close > daily["200MA"])
    exit_long = close < daily["20Low"]
    target = pd.Series(np.nan, index=daily.index)
    target.loc[enter] = 1
    target.loc[exit_long] = 0
    target = target.ffill().fillna(0).astype(int)
    position = target.shift(1, fill_value=0)
    previous = position.shift(1, fill_value=0)
    daily["Signal"] = target - position
    daily["Trade"] = position - previous
    daily["Position"] = position

    # The old position earns the overnight gap, the new one the intraday move.
    overnight = (opening / close.shift(1)).where(previous == 1, 1.0)
    intraday = (close / opening).where(position == 1, 1.0)
    daily["strategy_return"] = overnight * intraday - 1
    daily["buy_and_hold_return"] = close.pct_change(fill_method=None).fillna(0.0)

    result = {"symbol": symbol, "daily": daily}
    for name in ("strategy", "buy_and_hold"):
        wealth = (1 + daily[f"{name}_return"]).cumprod()
        drawdown = wealth / wealth.cummax().clip(lower=1.0) - 1
        daily[f"{name}_cumulative_return"] = wealth - 1
        daily[f"{name}_drawdown"] = drawdown
        result[f"{name}_return"] = float(wealth.iloc[-1] - 1)
        result[f"{name}_max_drawdown"] = float(drawdown.min())
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Backtest one symbol from start (inclusive) to end (exclusive).")
    parser.add_argument("symbol")
    parser.add_argument("start_date")
    parser.add_argument("end_date")
    parser.add_argument("--daily", action="store_true", help="Include daily signals, trades and returns")
    args = parser.parse_args()
    try:
        result = run_backtest(args.symbol, args.start_date, args.end_date)
    except (ValueError, OSError, ImportError) as error:
        parser.error(str(error))
    daily = result.pop("daily")
    result["sessions"] = len(daily)
    if args.daily:
        result["daily"] = json.loads(daily.rename_axis("date").reset_index().to_json(
            orient="records", date_format="iso", double_precision=15))
    print(json.dumps(result, indent=2, allow_nan=False))
