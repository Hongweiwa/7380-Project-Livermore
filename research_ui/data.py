"""Read-only archive adapters and session-local reruns using the project ledger."""

from dataclasses import dataclass, field, asdict, replace
from pathlib import Path
from types import SimpleNamespace
import json
import re
import threading

import numpy as np
import pandas as pd
import streamlit as st

from backtesting import evaluation, features, models
from backtesting.experiment_config import Experiment, Risk, IDS
from backtesting.metrics import forecast_scores

ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT / "experiments" / "results"
INPUTS = ROOT / "experiments" / "inputs"
FIT_LOCK = threading.Lock()


class Problem(Exception):
    """Safe, actionable message for the interface."""


@dataclass
class Study:
    symbol: str
    source: str
    market: pd.DataFrame
    ledger: pd.DataFrame
    summary: pd.DataFrame
    scores: pd.DataFrame = field(default_factory=pd.DataFrame)
    folds: list = field(default_factory=list)
    config: dict = field(default_factory=dict)
    training: pd.DataFrame = field(default_factory=pd.DataFrame)

    @property
    def span(self):
        if self.market.empty:
            return "Dates unavailable"
        return f"{self.market.index.min():%d %b %Y} – {self.market.index.max():%d %b %Y}"


def archives():
    return {
        f"{p.name} · {group.title()}": p
        for group in ("panel", "replication")
        for p in sorted((RESULTS / group).glob("*"))
        if p.is_dir() and not p.name.startswith(".")
    }


def stamp(path):
    try:
        return path.stat().st_mtime_ns
    except OSError:
        return None


@st.cache_data(show_spinner=False, max_entries=12)
def read_archive(folder, version):
    def csv(name):
        path = folder / (name + ".csv")
        return pd.read_csv(path) if path.is_file() else pd.DataFrame()

    raw = {}
    if (folder / "result.json").is_file():
        try:
            raw = json.loads((folder / "result.json").read_text())
        except (OSError, ValueError):
            pass
    market = pd.DataFrame(raw.get("market", []))
    if market.empty:
        market = csv("market")
    if "date" not in market or "Close" not in market:
        raise Problem(
            "This study has no readable market series. Restore result.json or market.csv."
        )
    market.index = pd.to_datetime(market.pop("date"))
    if market.empty or not market.index.is_unique:
        raise Problem("The archived market dates are empty or duplicated.")
    log = pd.DataFrame(raw.get("ledger", []))
    if log.empty:
        log = csv("ledger")
    if not log.empty:
        log["date"] = pd.to_datetime(log.date)
    summary = pd.DataFrame([dict(strategy=k, **v) for k, v in raw.get("strategies", {}).items()])
    if summary.empty:
        summary = csv("strategies")
    if summary.empty and folder.parent.name == "panel":
        dashboard = folder.parent.parent / "summary/dashboard.json"
        if dashboard.is_file():
            summary = pd.DataFrame(json.loads(dashboard.read_text())["strategies"])
            summary = summary[summary.symbol == folder.name]
    scores = pd.DataFrame(raw.get("forecast_metrics", []))
    if scores.empty:
        scores = csv("forecast_metrics")
    training = csv("training") if not raw.get("folds") else pd.DataFrame()
    return Study(
        folder.name,
        folder.parent.name.title() + " archive",
        market.sort_index(),
        log,
        summary,
        scores,
        raw.get("folds", []),
        raw.get("config", {}),
        training,
    )


def load(folder):
    files = [folder.parent.parent / "summary/dashboard.json"] + [
        folder / n
        for n in (
            "result.json",
            "market.csv",
            "ledger.csv",
            "strategies.csv",
            "forecast_metrics.csv",
            "training.csv",
        )
    ]
    try:
        return read_archive(folder, tuple(map(stamp, files)))
    except (OSError, ValueError, TypeError, KeyError, AttributeError, IndexError) as exc:
        raise Problem(
            "This archive is incomplete or unreadable. Check its result JSON and CSV exports."
        ) from exc


def select_study(key):
    options = archives()
    latest = st.session_state.get("latest")
    if latest is not None:
        options = {f"New run · {latest.symbol}": None, **options}
    if not options:
        st.info("No saved studies are available. Run a backtest to create a session result.")
        return None
    default = st.session_state.get("active_study")
    names = list(options)
    selected = st.selectbox(
        "Study", names, index=names.index(default) if default in names else 0, key=key
    )
    st.session_state.active_study = selected
    return latest if options[selected] is None else load(options[selected])


def ticker(value):
    name = value.strip().upper()
    if not re.fullmatch(r"\^?[A-Z0-9][A-Z0-9.=-]{0,17}", name) or ".." in name:
        raise Problem("Enter one Yahoo Finance ticker, such as AAPL, BRK-B or SPY.")
    return name


def checked_market(market, start, end):
    part = market.loc[(market.index >= start) & (market.index <= end)].copy()
    if part.empty:
        raise Problem("No trading sessions fall inside these dates.")
    if (part.index[0] - start).days > 7 or (end - part.index[-1]).days > 7:
        raise Problem("Price history does not cover the requested dates.")
    return part


def archived_inputs(symbol, start, end, archive=None):
    # Reuse only complete chronological forecasts. Never extend, backfill or mix studies.
    for label, folder in archives().items():
        if (archive and label != archive) or folder.name != symbol:
            continue
        try:
            study = load(folder)
            cfg = study.config
            if not (
                cfg.get("symbol") == symbol
                and cfg.get("horizon") == 1
                and pd.Timestamp(cfg["test"]) <= start
                and end < pd.Timestamp(cfg["end"])
            ):
                continue
            f = checked_market(study.market, start, end)
            expected = pd.DatetimeIndex(pd.read_csv(INPUTS / "XNYS_sessions.csv").Date)
            if not f.index.equals(expected[(expected >= start) & (expected <= end)]):
                continue
            prior = expected.to_series().shift().reindex(f.index)
            if (
                not (pd.to_datetime(f.decision) == prior).all()
                or not (pd.to_datetime(f.target) == f.index).all()
            ):
                continue
            if not np.isfinite(f[["rnn", "lstm", "weighted", "base", "atr"]]).all().all():
                continue
            folds = []
            covered = pd.Series(False, index=f.index)
            for fold in study.folds:
                _, _, a, b = fold["dates"]
                mask = (f.index >= a) & (f.index < b)
                if not mask.any():
                    continue
                if (
                    covered.loc[mask].any()
                    or not fold["models"]
                    or any(
                        not (
                            pd.Timestamp(m["train"]["last_target"])
                            < pd.Timestamp(m["validation"]["first_execution"])
                            <= pd.Timestamp(m["validation"]["last_target"])
                            < pd.Timestamp(a)
                        )
                        for m in fold["models"].values()
                    )
                ):
                    raise ValueError("Invalid fold dates")
                covered.loc[mask] = True
                folds.append(fold)
            if covered.all():
                return f, folds, study.source + " forecasts"
        except (Problem, ValueError, KeyError, OSError, TypeError, AttributeError):
            continue
    return None


@st.cache_data(ttl=1800, max_entries=8, show_spinner=False)
def yahoo(symbol, first, stop):
    return features.download(symbol, first, stop)


def prices(symbol, first, stop):
    file = INPUTS / f"{symbol}_2016-01-01_2026-01-01.csv"
    if (
        file.is_file()
        and first >= pd.Timestamp("2016-01-01")
        and stop <= pd.Timestamp("2026-01-01")
    ):
        f = pd.read_csv(file, index_col="Date", parse_dates=True, float_precision="round_trip")
        dates = pd.DatetimeIndex(pd.read_csv(INPUTS / "XNYS_sessions.csv").Date)
        return features.clean(f, dates).loc[lambda t: t.index < stop], "Frozen OHLCV"
    return yahoo(symbol, str(first.date()), str(stop.date())), "Yahoo Finance"


def fresh_inputs(symbol, start, end, ai):
    stop = end + pd.Timedelta(days=1)
    # Fixed-origin decision dates are explicit. Annual folds expand from this start.
    train = start - pd.DateOffset(years=4)
    validation = start - pd.DateOffset(years=1)
    first = (train if ai else start) - pd.Timedelta(days=450)
    try:
        bars, source = prices(symbol, first, stop)
        bars = features.clean(bars)
        subset = checked_market(bars, start, end)
    except Problem:
        raise
    except Exception as exc:
        raise Problem(
            "No usable prices. Check the ticker, dates, local snapshots and Yahoo Finance connection."
        ) from exc
    if bars.index.searchsorted(start) < 200:
        raise Problem(
            "The breakout indicators require 200 complete sessions before the start date."
        )
    x = features.features(bars)
    if not ai:
        return (
            evaluation.timing(bars, x, pd.DataFrame(index=subset.index), 1),
            [],
            source + " · price rules only",
        )
    if bars.index.searchsorted(train) < 200:
        raise Problem(
            "Insufficient history for the four-year model split and indicator warm-up. Try a later start or S01 and S02 only."
        )
    cfg = Experiment(symbol, *[str(t.date()) for t in (train, validation, start, stop)])
    cfg = replace(cfg, models=tuple(m for m in cfg.models if m.eligible))
    predictions, folds = [], []
    try:
        with FIT_LOCK:
            for dates in cfg.folds():
                # A final weekend-only interval has no prediction to make.
                if not ((subset.index >= dates[2]) & (subset.index < dates[3])).any():
                    continue
                frame, meta = models.run_fold(x, cfg, dates)
                predictions.append(frame)
                folds.append(meta)
    except (ImportError, ModuleNotFoundError) as exc:
        raise Problem(
            "Forecasting requires TensorFlow and Keras. Use the project Anaconda environment or run S01 and S02 only."
        ) from exc
    except Exception as exc:
        raise Problem(
            "The model run could not finish. Check history length, TensorFlow compatibility and local cache access. Archived results remain available."
        ) from exc
    predictions = pd.concat(predictions)
    if not predictions.index.equals(subset.index):
        raise Problem("Predictions do not cover every requested session. Choose another period.")
    return evaluation.timing(bars, x, predictions, 1), folds, source + " · walk-forward models"


def scores_for(f):
    rows = []
    for name in ("previous", "rnn", "lstm", "weighted", "equal", "rnn_original", "lstm_original"):
        if name != "previous" and name not in f:
            continue
        prediction = np.zeros(len(f)) if name == "previous" else f[name]
        rows.append(dict(model=name, **forecast_scores(f.base, f.actual_return, prediction)))
    return pd.DataFrame(rows)


def run(
    symbol, start, end, capital, risk: Risk, strategies, reuse=True, prior=None, archive=None
) -> Study:
    symbol = ticker(symbol)
    start, end = pd.Timestamp(start), pd.Timestamp(end)
    if pd.isna(start) or pd.isna(end) or start > end or end >= pd.Timestamp.today().normalize():
        raise Problem(
            "Choose an ordered date range ending before today so only completed sessions are used."
        )
    if not strategies or set(strategies) - set(IDS) or not np.isfinite(capital) or capital <= 0:
        raise Problem("Choose at least one strategy and positive initial capital.")
    ai = bool(set(strategies) - {"S01", "S02"})
    inputs = None
    if (
        prior is not None
        and prior.symbol == symbol
        and prior.config.get("input_key") == [str(start), str(end), ai, reuse, archive]
    ):
        inputs = (prior.market, prior.folds, prior.source)
    if inputs is None and reuse and ai:
        inputs = archived_inputs(symbol, start, end, archive)
        if archive and inputs is None:
            raise Problem(
                "This archive does not contain verified forecasts for the entire ticker and date range. Check the study dates or choose Automatic."
            )
    if inputs is None:
        inputs = fresh_inputs(symbol, start, end, ai)
    f, folds, source = inputs
    config = dict(
        symbol=symbol,
        start=str(start.date()),
        end_inclusive=str(end.date()),
        capital=capital,
        risk=asdict(risk),
        strategies=list(dict.fromkeys(("S01", *strategies))),
        input_key=[str(start), str(end), ai, reuse, archive],
        horizon=1,
    )
    config["source"] = source
    config["deployment_folds"] = [
        dict(dates=f["dates"], selected=f.get("chosen"), weights=f.get("weights")) for f in folds
    ]
    # Only portfolio fields apply when reusing an existing study's forecasts.
    portfolio = SimpleNamespace(capital=capital, strategies=config["strategies"])
    logs, metrics = evaluation.simulate_set(f, portfolio, risk)
    stats = pd.DataFrame([dict(strategy=s, **values) for s, values in metrics.items()])
    ledger = pd.concat(
        [log.assign(strategy=s, date=log.index) for s, log in logs.items()], ignore_index=True
    )
    return Study(
        symbol, source, f, ledger, stats, scores_for(f) if ai else pd.DataFrame(), folds, config
    )
