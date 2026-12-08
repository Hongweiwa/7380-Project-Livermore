"""Causal features at the close. Never interpolate, backfill or bridge bad bars."""

from pathlib import Path
import numpy as np
import pandas as pd

OHLCV = ["Open", "High", "Low", "Close", "Volume"]


def clean(frame: pd.DataFrame, expected=None) -> pd.DataFrame:
    if frame.empty or not frame.columns.is_unique or set(OHLCV) - set(frame):
        raise ValueError("Missing OHLCV fields or empty data")
    f = frame[OHLCV].astype(float).copy()
    f.index = pd.DatetimeIndex(f.index).tz_localize(None).normalize()
    if f.index.hasnans or not f.index.is_unique or not f.index.is_monotonic_increasing:
        raise ValueError("Sessions must be distinct and chronological")
    if expected is not None and not f.index.equals(pd.DatetimeIndex(expected)):
        raise ValueError("Missing or unexpected session against supplied calendar")
    if (
        not np.isfinite(f).all().all()
        or (f.iloc[:, :4] <= 0).any().any()
        or (f.Volume <= 0).any()
        or (f.High < f[["Open", "Close", "Low"]].max(axis=1)).any()
        or (f.Low > f[["Open", "Close"]].min(axis=1)).any()
    ):
        raise ValueError("Missing or invalid OHLCV observation")
    return f


def download(symbol: str, start: str, end: str) -> pd.DataFrame:
    import yfinance as yf

    raw = yf.download(
        symbol,
        start=start,
        end=end,
        auto_adjust=True,
        actions=False,
        progress=False,
        threads=False,
        keepna=True,
    )
    if isinstance(raw.columns, pd.MultiIndex):
        raw = raw.xs(symbol, level="Ticker", axis=1)
    return clean(raw)


def wilder(series: pd.Series, n: int = 14) -> pd.Series:
    """Seed with the first full arithmetic mean, then apply Wilder smoothing."""
    s = series.dropna().copy()
    if len(s) < n:
        return pd.Series(np.nan, index=series.index)
    s.iloc[n - 1] = s.iloc[:n].mean()
    return s.iloc[n - 1 :].ewm(alpha=1 / n, adjust=False).mean().reindex(series.index)


def features(frame: pd.DataFrame) -> pd.DataFrame:
    f = clean(frame)
    c, v = f.Close, f.Volume
    x = pd.DataFrame(
        dict(close=c, ret=c.pct_change(fill_method=None), log_return=np.log(c).diff(), volume=v)
    )
    x["relative_volume"] = v / v.shift().rolling(20).mean().replace(0, np.nan)
    for n in (20, 50, 200):
        x[f"ma{n}"] = c.rolling(n).mean()
        x[f"distance{n}"] = c / x[f"ma{n}"] - 1
    x["breakout"] = c / c.shift().rolling(20).max() - 1
    up, down = wilder(c.diff().clip(lower=0)), wilder(-c.diff().clip(upper=0))
    x["rsi"] = (100 * up / (up + down)).mask((up + down) == 0, 50.0).clip(0, 100)
    ema = lambda n: c.ewm(span=n, adjust=False, min_periods=n).mean()
    x["macd"] = ema(12) - ema(26)
    x["macd_signal"] = x.macd.ewm(span=9, adjust=False, min_periods=9).mean()
    x["macd_rel"] = x.macd / c
    x["macd_hist_rel"] = (x.macd - x.macd_signal) / c
    tr = pd.concat([f.High - f.Low, (f.High - c.shift()).abs(), (f.Low - c.shift()).abs()], axis=1)
    x["atr"] = wilder(tr.max(axis=1))
    x["atr_rel"] = x.atr / c
    x["volatility"] = x.log_return.rolling(20).std() * np.sqrt(252)
    x["momentum"] = c / c.shift(20) - 1
    return x


def snapshot(symbol: str, start: str, end: str, directory: Path) -> pd.DataFrame:
    path = directory / f"{symbol}_{start}_{end}.csv"
    if not path.exists():
        directory.mkdir(parents=True, exist_ok=True)
        download(symbol, start, end).to_csv(path, index_label="Date")
    return clean(
        pd.read_csv(path, index_col="Date", parse_dates=True, float_precision="round_trip")
    )
