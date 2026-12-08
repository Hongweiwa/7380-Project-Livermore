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
close-to-peak return, including starting wealth. This single-strategy interface
assumes full investment, zero cash yield and no fees, taxes or slippage. For
matched first-open execution and costs across five portfolios use hybrid_strategy.
"""
import argparse
import json

import numpy as np
import pandas as pd


def download_prices(symbol, start, end, history_days=400):
    import yfinance as yf

    # Allow for nontrading days before the first requested 200-session average.
    history_start = start - pd.Timedelta(days=history_days)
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


def request_dates(symbol, start_date, end_date):
    symbol = symbol.strip().upper()
    if not symbol or any(c.isspace() or c == "," for c in symbol):
        raise ValueError("Provide one stock symbol")
    start, end = (pd.Timestamp(d).tz_localize(None).normalize() for d in (start_date, end_date))
    if not start < end:
        raise ValueError("Start date must precede the exclusive end date")
    return symbol, start, end


def indicators(prices):
    """Both averages include the decision close. Breakout ranges end one day earlier."""
    frame = prices.copy()
    close = frame["Close"]
    frame["50MA"] = close.rolling(50).mean()
    frame["200MA"] = close.rolling(200).mean()
    prior = close.shift(1).rolling(20)
    frame["20High"] = prior.max()
    frame["20Low"] = prior.min()

    frame["entry"] = ((close > frame["20High"]) & (close > frame["50MA"])
                      & (close > frame["200MA"]))
    frame["exit"] = close < frame["20Low"]
    return frame


def notebook_reproduction(prices: pd.DataFrame) -> pd.DataFrame:
    """Reproduce the assignment plot for audit only. It uses same-close information."""
    f = indicators(prices)
    position = f.entry.astype(int) - f.exit.astype(int)
    daily = f.Close.pct_change(fill_method=None)
    return pd.DataFrame({"Position": position, "Buy-and-Hold Return": daily,
                         "Strategy Return": daily*position,
                         "Buy-and-Hold Cumulative": daily.cumsum(),
                         "Strategy Cumulative": (daily*position).cumsum()})


def positions(enter, exit_long):
    """An exit always wins. Neutral observations carry the previous target."""
    target = pd.Series(np.nan, index=enter.index)
    target.loc[enter] = 1
    target.loc[exit_long] = 0
    return target.ffill().fillna(0).astype(int)


def open_returns(opening, close, previous_close, position, cost_bps=0):
    """Start in cash. Apply a one-way wealth haircut only on a change at the open."""
    if not np.isfinite(cost_bps) or not 0 <= cost_bps < 10000:
        raise ValueError("cost_bps must be in [0, 10000)")
    previous = position.shift(1, fill_value=0)
    trade = position - previous
    overnight = (opening / previous_close).where(previous == 1, 1.0)
    intraday = (close / opening).where(position == 1, 1.0)
    net = overnight * (1 - trade.abs() * cost_bps / 10000) * intraday
    return trade, net - 1


def performance(returns):
    """Decimal returns, signed drawdown and annualized daily Sharpe at zero cash rate."""
    wealth = (1 + returns).cumprod()
    drawdown = wealth / wealth.cummax().clip(lower=1.0) - 1
    volatility = returns.std(ddof=1)
    sharpe = float(np.sqrt(252) * returns.mean() / volatility) if volatility > 0 else None
    return wealth - 1, drawdown, dict(cumulative_return=float(wealth.iloc[-1] - 1),
                                     maximum_drawdown=float(drawdown.min()), sharpe_ratio=sharpe)


def run_backtest(symbol, start_date, end_date, prices=None):
    """Return decimal summary metrics and a daily DataFrame. Pass prices for offline use."""
    symbol, start, end = request_dates(symbol, start_date, end_date)
    if prices is None:
        prices = download_prices(symbol, start, end)
    frame = trading_days(prices, end)
    frame = indicators(frame)
    daily = frame.loc[start:].copy()
    if daily.empty:
        raise ValueError("No trading sessions in the requested date range")
    close = daily["Close"]
    target = positions(daily.pop("entry"), daily.pop("exit"))
    position = target.shift(1, fill_value=0)
    daily["Signal"] = target - position
    daily["Position"] = position
    daily["Trade"], daily["strategy_return"] = open_returns(
        daily["Open"], close, close.shift(1), position)
    daily["buy_and_hold_return"] = close.pct_change(fill_method=None).fillna(0.0)

    result = {"symbol": symbol, "daily": daily}
    for name in ("strategy", "buy_and_hold"):
        cumulative, drawdown, metrics = performance(daily[f"{name}_return"])
        daily[f"{name}_cumulative_return"] = cumulative
        daily[f"{name}_drawdown"] = drawdown
        result[f"{name}_return"] = metrics["cumulative_return"]
        result[f"{name}_max_drawdown"] = metrics["maximum_drawdown"]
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
