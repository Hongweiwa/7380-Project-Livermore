"""Verify exported research artifacts without fitting models or accessing the network."""

import hashlib
import json
from pathlib import Path
import numpy as np
import pandas as pd
from .evaluation import ROOT
from .features import clean
from .strategy import indicators, notebook_reproduction

RESULTS = ROOT / "results"
SYMBOLS = ("AAPL", "NVDA", "MSFT", "SPY", "QQQ")


def original_audit() -> dict:
    old = json.loads(next((RESULTS / "original").glob("AAPL*.json")).read_text())
    y = np.array(old["prices"]["close"])
    base = np.array(old["predictions"]["naive"])
    entry = np.array(old["entry_condition"])
    np.testing.assert_array_equal(base[1:], y[:-1])
    expected = np.logical_and.reduce(
        [base > old["indicators"][k] for k in ("20High", "50MA", "200MA")]
    )
    np.testing.assert_array_equal(entry, expected)
    out = {}
    audit = pd.DataFrame(
        dict(
            decision=old["decision_dates"],
            execution=old["dates"],
            previous=base,
            actual=y,
            breakout=entry,
        )
    )
    for name in ("rnn", "lstm"):
        pred = np.asarray(old["predictions"][name])
        r = pred / base - 1
        scale = old["training"]["models"][name]["scaler"]
        z = base * scale["scale"] + scale["offset"]
        scaled = pred * scale["scale"] + scale["offset"]
        np.testing.assert_allclose((scaled - scale["offset"]) / scale["scale"], pred)
        assert not (r[entry] > 0).any()
        assert not any(old["strategies"]["livermore_" + name]["signals"])
        assert np.isclose(np.sqrt(np.mean((pred - y) ** 2)), old["forecast_metrics"][name]["rmse"])
        audit[name + "_forecast"] = pred
        audit[name + "_return"] = r
        audit[name + "_error"] = pred - y
        audit[name + "_scaled_origin"] = z
        out[name] = dict(
            breakouts=int(entry.sum()),
            bullish=int((r > 0).sum()),
            accepted=int((r[entry] > 0).sum()),
            bias=float((pred - y).mean()),
            breakout_median=float(np.median(r[entry])),
            best_breakout=float(max(r[entry])),
            above_training_max=int((z > 1).sum()),
            origin_scaled_min=float(z.min()),
            origin_scaled_max=float(z.max()),
        )
    audit.to_csv(RESULTS / "original/entry_audit.csv", index=False)
    return out


def verify(path: Path) -> dict:
    r = json.loads(path.read_text())
    src = ROOT / "inputs" / r["provenance"]["input"]
    assert hashlib.sha256(src.read_bytes()).hexdigest() == r["provenance"]["sha256"]
    calendar = pd.DatetimeIndex(pd.read_csv(ROOT / "inputs/XNYS_sessions.csv").Date)
    raw = clean(
        pd.read_csv(src, index_col=0, parse_dates=True, float_precision="round_trip"), calendar
    )
    market = pd.DataFrame(r["market"])
    sessions = pd.DatetimeIndex(market.date)
    assert sessions.equals(
        calendar[(calendar >= r["config"]["test"]) & (calendar < r["config"]["end"])]
    )
    ref = indicators(raw).shift().loc[sessions]
    np.testing.assert_allclose(ref.Close, market.base)
    np.testing.assert_array_equal(ref.entry, market.entry)
    np.testing.assert_array_equal(ref.exit, market.exit)
    assert (pd.to_datetime(market.decision) < sessions).all()
    for fold in r["folds"]:
        assert abs(sum(fold["weights"].values()) - 1) < 1e-10
        for name, m in fold["models"].items():
            assert m["train"]["last_target"] < fold["dates"][1]
            assert m["validation"]["last_target"] < fold["dates"][2]
            assert np.argmin(m["history"]["val_loss"]) + 1 == m["best_epoch"]
        for family, chosen in fold["chosen"].items():
            errors = {
                k: v["validation_return_rmse"]
                for k, v in fold["models"].items()
                if v["settings"]["model"]["eligible"] and v["settings"]["model"]["family"] == family
            }
            assert errors[chosen] == min(errors.values())
    series = pd.DataFrame(r["forecasts"])
    for score in r["forecast_metrics"]:
        y = series[series.model == score["model"]]
        assert len(y) == len(market)
        if "price_rmse" in score:
            np.testing.assert_allclose(np.sqrt((y.price_residual**2).mean()), score["price_rmse"])
            np.testing.assert_allclose(
                (y.predicted_price - y.actual_price), y.price_residual, atol=1e-10
            )
    for name, log in pd.DataFrame(r["ledger"]).groupby("strategy"):
        summary = r["strategies"][name]
        assert len(log) == len(market)
        assert summary["entries"] + summary["rejected_entries"] == summary["entry_signals"]
        np.testing.assert_allclose(
            (1 + log.daily_return).cumprod(), log.equity / r["config"]["capital"]
        )
        np.testing.assert_allclose(
            log.cash.to_numpy() + log.shares.to_numpy() * market.Close, log.equity
        )
        np.testing.assert_allclose(log.drawdown.min(), summary["maximum_drawdown"])
        np.testing.assert_allclose(log.equity.iloc[-1], summary["final_value"])
        assert summary["completed_trades"] == log.exited.sum()
        entered = log.entered.to_numpy(bool)
        if name != "S01":
            assert market.entry[entered].all()
            held = log.shares.shift(fill_value=0).to_numpy() > 0
            assert log.exited.to_numpy()[held & market.exit.to_numpy(bool)].all()
        if name in ("S03", "S05"):
            assert (market.rnn[entered] > 0).all()
        if name in ("S04", "S05"):
            assert (market.lstm[entered] > 0).all()
        if name in ("S06", "S08"):
            assert (market.weighted[entered] > 0).all()
        np.testing.assert_allclose(log.entry_price.to_numpy()[entered], market.Open[entered])
        sold = log.exited.to_numpy(bool)
        fills = log.exit_price.to_numpy()[sold]
        assert ((fills >= market.Low[sold] - 1e-8) & (fills <= market.High[sold] + 1e-8)).all()
    if path.parent.parent.name == "replication":
        notebook_reproduction(raw.loc[sessions]).to_csv(path.parent / "assignment_plot_only.csv")
    return dict(
        symbol=r["config"]["symbol"],
        sessions=len(sessions),
        folds=len(r["folds"]),
        fits=sum(len(f["models"]) for f in r["folds"]),
        strategies=len(r["strategies"]),
    )


def main():
    paths = [RESULTS / "replication/AAPL/result.json"] + [
        RESULTS / "panel" / s / "result.json" for s in SYMBOLS
    ]
    data = dict(original=original_audit(), verified=[verify(p) for p in paths])
    (RESULTS / "audit.json").write_text(json.dumps(data, indent=2))
    print(json.dumps(data))


if __name__ == "__main__":
    main()
