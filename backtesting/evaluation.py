"""Walk-forward experiment runner. Run from the repository with python -m backtesting.evaluation."""

import argparse
from dataclasses import asdict, replace
import hashlib
import importlib.metadata
import json
from pathlib import Path
import platform

import numpy as np
import pandas as pd

from .experiment_config import Experiment, Risk
from .features import clean, features, snapshot
from .metrics import forecast_scores, portfolio
from .models import CACHE, run_fold
from .risk_management import simulate
from .strategy import indicators

ROOT = Path(__file__).resolve().parents[1] / "experiments"


def records(frame: pd.DataFrame) -> list:
    return json.loads(frame.to_json(orient="records", date_format="iso", double_precision=15))


def timing(
    bars: pd.DataFrame, x: pd.DataFrame, predictions: pd.DataFrame, horizon: int
) -> pd.DataFrame:
    """Independent shifts for decisions, next-open executions and future scoring targets."""
    idx = predictions.index
    if not idx.equals(bars.loc[idx[0] : idx[-1]].index):
        raise ValueError("Forecast gap or overlapping evaluation folds")
    f = bars.loc[idx].copy()
    prior = indicators(bars).shift(1).loc[idx]
    for col in ["50MA", "200MA", "20High", "20Low", "entry", "exit"]:
        f[col] = prior[col]
    f["atr"] = x.atr.shift().loc[idx]
    if f.isna().any().any():
        raise ValueError("Insufficient indicator warm-up")
    f["base"] = prior.Close
    dates = bars.index.to_series()
    f["decision"] = dates.shift(1).loc[idx]
    # Never score a horizon extending beyond the requested end.
    f["target"] = f.index.to_series().shift(1 - horizon)
    f["actual_price"] = f.Close.shift(1 - horizon)
    f["actual_return"] = f.actual_price / f.base - 1
    return f.join(predictions)


def period_table(log: pd.DataFrame, market: pd.DataFrame, frequency: str) -> list:
    """Slice a continuous ledger. Positions and cash carry across boundaries."""
    rows = []
    for period, part in log.groupby(log.index.to_period(frequency)):
        base = market.loc[part.index]
        start = part.equity.iloc[0] / (1 + part.daily_return.iloc[0])
        buy = float(np.prod(1 + base.daily_return) - 1)
        local = part.copy()
        local["drawdown"] = local.equity / local.equity.cummax().clip(lower=start) - 1
        metrics = portfolio(local, start, buy)
        rows.append(
            dict(
                period=str(period),
                sessions=len(part),
                benchmark=buy,
                regime="rising" if buy > 0.05 else "falling" if buy < -0.05 else "sideways",
                **metrics,
            )
        )
    return rows


def simulate_set(f: pd.DataFrame, cfg: Experiment, risk: Risk) -> tuple:
    logs = {s: simulate(f, s, risk, cfg.capital) for s in dict.fromkeys(("S01", *cfg.strategies))}
    bench = logs["S01"].equity.iloc[-1] / cfg.capital - 1
    return logs, {s: portfolio(v, cfg.capital, bench) for s, v in logs.items()}


def score_forecasts(f: pd.DataFrame, names: list, horizon: int) -> tuple:
    scored = f.dropna(subset=["actual_return"])
    if scored.empty:
        raise ValueError("Test period is shorter than the forecast horizon")
    scores, series = [], []
    for name in [*names, "previous", "zero", "up"]:
        classification = name == "up"
        p = (
            np.ones(len(f))
            if classification
            else np.zeros(len(f)) if name in ("previous", "zero") else f[name].to_numpy()
        )
        v = pd.DataFrame(
            dict(
                execution=f.index,
                decision=f.decision,
                target=f.target,
                model=name,
                base=f.base,
                actual_price=f.actual_price,
                actual_return=f.actual_return,
                direction=np.sign(p).astype(int),
            ),
            index=f.index,
        )
        if not classification:
            v["predicted_return"] = p
            v["predicted_price"] = f.base * (1 + p)
            v["return_residual"] = p - f.actual_return
            v["price_residual"] = v.predicted_price - f.actual_price
        series.append(v)
        valid = f.actual_return.notna().to_numpy()
        scores.append(
            dict(
                model=name,
                **forecast_scores(
                    scored.base, scored.actual_return, p[valid], classification, horizon
                ),
            )
        )
    return scores, pd.concat(series, ignore_index=True)


def evaluate(prices: pd.DataFrame, cfg: Experiment, *, cache: Path = CACHE, expected=None) -> dict:
    """JSON-ready result. Inputs must include warm-up history before cfg.train."""
    bars = clean(prices, expected)
    bars = bars.loc[bars.index < pd.Timestamp(cfg.end)]
    if bars.empty or (pd.Timestamp(cfg.end) - bars.index[-1]).days > 7:
        raise ValueError("No data near requested end")
    if bars.index[0] > pd.Timestamp(cfg.train) + pd.Timedelta(days=7):
        raise ValueError("Input starts after the requested training interval begins")
    x = features(bars)
    predictions, folds = [], []
    for dates in cfg.folds():
        pred, meta = run_fold(x, cfg, dates, cache)
        predictions.append(pred)
        folds.append(meta)
    pred = pd.concat(predictions)
    f = timing(bars, x, pred, cfg.horizon)
    scores, series = score_forecasts(f, list(pred.columns), cfg.horizon)
    logs, metrics = simulate_set(f, cfg, cfg.risk)
    yearly, quarterly, ledgers = [], [], []
    for name, log in logs.items():
        for dest, freq in ((yearly, "Y"), (quarterly, "Q")):
            dest.extend(dict(strategy=name, **row) for row in period_table(log, logs["S01"], freq))
        ledgers.append(log.assign(strategy=name, date=log.index))
    sensitivities = []
    for cost in cfg.costs:
        # Apply the same total cash charge to every fill. Preserve the base fee/slip mix.
        total = cfg.risk.fee_bps + cfg.risk.slippage_bps
        fee = cost * cfg.risk.fee_bps / total if total else cost
        risk = replace(cfg.risk, fee_bps=fee, slippage_bps=cost - fee)
        _, summary = simulate_set(f, cfg, risk)
        sensitivities.extend(dict(cost_bps=cost, strategy=s, **m) for s, m in summary.items())
    controls = {}
    bench = metrics["S01"]["total_return"]

    def control(name, frame, strategy, risk=cfg.risk, adverse=False):
        log = simulate(frame, strategy, risk, cfg.capital, adverse)
        controls[name] = portfolio(log, cfg.capital, bench)

    if "S06" in logs:
        control("equal_weight", f.assign(weighted=f.equal), "S06")
    if "S08" in logs:
        control(
            "sizing_without_stops",
            f,
            "S08",
            replace(cfg.risk, fixed=None, atr=None, trailing=None, drawdown=None),
        )
        control("adverse_intraday_fill", f, "S08", adverse=True)
    if {"rnn_original", "lstm_original"} <= set(f):
        original = f.assign(rnn=f.rnn_original, lstm=f.lstm_original)
        for s in ("S03", "S04", "S05"):
            if s in logs:
                control("original_" + s, original, s)
    diagnostics = []
    breakout = f.entry.astype(bool)
    for name in pred:
        p = f.loc[breakout, name]
        diagnostics.append(
            dict(
                model=name,
                breakouts=len(p),
                bullish=int((p > 0).sum()),
                nonpositive=int((p <= 0).sum()),
                mean=float(p.mean()) if len(p) else None,
                minimum=float(p.min()) if len(p) else None,
                maximum=float(p.max()) if len(p) else None,
            )
        )
    result = dict(
        config=asdict(cfg),
        folds=folds,
        sessions=len(f),
        strategies=metrics,
        controls=controls,
        forecast_metrics=scores,
        breakouts=diagnostics,
        annual=yearly,
        quarterly=quarterly,
        cost_sensitivity=sensitivities,
        market=records(f.assign(date=f.index)),
        forecasts=records(series),
        ledger=records(pd.concat(ledgers, ignore_index=True)),
    )
    json.dumps(result, allow_nan=False)
    return result


def save(result: dict, directory: Path) -> None:
    directory.mkdir(parents=True, exist_ok=True)
    for name in (
        "strategies",
        "controls",
        "forecast_metrics",
        "breakouts",
        "annual",
        "quarterly",
        "cost_sensitivity",
        "market",
        "forecasts",
        "ledger",
    ):
        rows = result[name]
        if isinstance(rows, dict):
            rows = [dict(strategy=k, **v) for k, v in rows.items()]
        flat = [
            {k: json.dumps(v, sort_keys=True) if isinstance(v, dict) else v for k, v in row.items()}
            for row in rows
        ]
        pd.DataFrame(flat).to_csv(directory / (name + ".csv"), index=False)
    history = []
    for fold in result["folds"]:
        for name, m in fold["models"].items():
            for i, loss in enumerate(m["history"]["loss"]):
                history.append(
                    dict(
                        fold=fold["dates"][2],
                        model=name,
                        epoch=i + 1,
                        loss=loss,
                        validation_loss=m["history"]["val_loss"][i],
                        learning_rate=m["history"].get(
                            "learning_rate",
                            [m["settings"]["model"]["learning_rate"]] * len(m["history"]["loss"]),
                        )[i],
                        best=i + 1 == m["best_epoch"],
                        selected=name in fold["chosen"].values(),
                        validation_return_rmse=m["validation_return_rmse"],
                    )
                )
    pd.DataFrame(history).to_csv(directory / "training.csv", index=False)
    (directory / "result.json").write_text(
        json.dumps(result, allow_nan=False, separators=(",", ":"))
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", type=Path, default=ROOT / "configurations/panel.json")
    parser.add_argument("--symbols", nargs="+")
    parser.add_argument("--prices", type=Path, help="One local adjusted OHLCV CSV with Date column")
    parser.add_argument("--calendar", type=Path, help="CSV of expected sessions with Date column")
    parser.add_argument("--snapshot-start", default=None)
    parser.add_argument("--snapshot-end", default=None)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--cache", type=Path, default=CACHE)
    args = parser.parse_args()
    template = Experiment.read(json.loads(args.config.read_text()))
    symbols = args.symbols or [template.symbol]
    if args.prices and len(symbols) != 1:
        parser.error("A local price file represents one symbol")
    for symbol in symbols:
        cfg = replace(template, symbol=symbol.upper())
        start = args.snapshot_start or str(
            (pd.Timestamp(cfg.train) - pd.Timedelta(days=450)).date()
        )
        end = args.snapshot_end or cfg.end
        source = args.prices or ROOT / "inputs" / f"{cfg.symbol}_{start}_{end}.csv"
        prices = (
            pd.read_csv(source, index_col="Date", parse_dates=True, float_precision="round_trip")
            if args.prices
            else snapshot(cfg.symbol, start, end, ROOT / "inputs")
        )
        expected = None
        if args.calendar:
            dates = pd.DatetimeIndex(pd.read_csv(args.calendar).Date)
            expected = dates[(dates >= start) & (dates < end)]
        result = evaluate(prices, cfg, cache=args.cache, expected=expected)
        result["provenance"] = dict(
            input=source.name,
            sha256=hashlib.sha256(source.read_bytes()).hexdigest(),
            calendar=args.calendar.name if args.calendar else None,
            python=platform.python_version(),
            packages={
                n: importlib.metadata.version(n)
                for n in ("tensorflow", "keras", "numpy", "pandas", "yfinance")
            },
        )
        dest = (args.output or ROOT / "results" / args.config.stem) / cfg.symbol
        save(result, dest)
        print(cfg.symbol, len(result["folds"]), result["sessions"], dest, flush=True)


if __name__ == "__main__":
    main()
