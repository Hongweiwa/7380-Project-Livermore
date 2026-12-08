"""Controlled chronological research checks. No market connection required."""

from dataclasses import replace
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import numpy as np
import pandas as pd

from .experiment_config import Experiment, Model, Risk
from .features import features, clean
from .models import design, key_for, select
from .evaluation import evaluate, timing
from .strategy import notebook_reproduction


def series(n=500):
    p = 100 + np.arange(n) * 0.1
    return pd.DataFrame(
        dict(Open=p, High=p + 1, Low=p - 1, Close=p, Volume=100.0),
        index=pd.bdate_range("2018-01-01", periods=n),
    )


class ForecastTests(unittest.TestCase):
    def setUp(self):
        self.f = series()
        self.dates = tuple(str(self.f.index[i].date()) for i in (220, 350, 400, 480))
        self.m = Model("mini", "rnn", features=("close", "ret"), window=8, epochs=2, units=4)
        self.cfg = Experiment(
            "TEST", *self.dates, models=(self.m, replace(self.m, name="other", family="lstm"))
        )

    def test_indicators_and_prefix(self):
        x = features(self.f)
        self.assertTrue(x.ma200.iloc[:199].isna().all())
        self.assertAlmostEqual(x.ma200.iloc[199], 109.95)
        self.assertEqual(x.rsi.iloc[20], 100.0)
        self.assertAlmostEqual(x.atr.iloc[20], 2.0)
        self.assertEqual(x.relative_volume.iloc[20], 1.0)
        self.assertAlmostEqual(x.breakout.iloc[20], 102 / 101.9 - 1)
        self.assertAlmostEqual(x.log_return.iloc[1], np.log(100.1 / 100))
        self.assertAlmostEqual(x.momentum.iloc[20], 0.02)
        self.assertAlmostEqual(x.macd.iloc[-1], 0.7, places=6)
        pd.testing.assert_frame_equal(features(self.f.iloc[:300]), x.iloc[:300])
        self.assertTrue(notebook_reproduction(self.f).Position.iloc[199] == 1)

    def test_bad_data_and_configuration(self):
        for bad in (
            self.f.iloc[::-1],
            self.f.assign(Volume=-1),
            self.f.assign(Volume=0),
            self.f.assign(Open=np.nan),
            self.f.assign(High=1),
            self.f.drop(columns="Low"),
            pd.concat([self.f, self.f]),
        ):
            with self.assertRaises(ValueError):
                clean(bad)
        with self.assertRaises(ValueError):
            clean(self.f.drop(self.f.index[25]), self.f.index)
        for changes in (dict(horizon=0), dict(validation=self.dates[2]), dict(strategies=("S09",))):
            with self.assertRaises(ValueError):
                replace(self.cfg, **changes)
        with self.assertRaises(ValueError):
            Risk(drawdown=1.0)
        with self.assertRaises(ValueError):
            replace(self.m, dropout=1.0)
        with self.assertRaises(ValueError):
            design(
                features(self.f),
                replace(self.m, features=("ma200",)),
                ("2018-01-01", *self.dates[1:]),
                1,
            )

    def test_purge_alignment_scalers_and_cache_identity(self):
        x = features(self.f)
        d = design(x, self.m, self.dates, 3)
        self.assertEqual(d["train"]["last_target"], str(x.index[349].date()))
        self.assertEqual(d["validation"]["last_target"], str(x.index[399].date()))
        self.assertEqual(d["validation"]["dates"][-1], x.index[397])
        self.assertAlmostEqual(d["scaler"]["location"][0], x.close.iloc[220:347].mean())
        self.assertAlmostEqual(d["test"]["base"][0], x.close.iloc[399])
        actual = x.close.iloc[402] / x.close.iloc[399] - 1
        f = timing(self.f.iloc[:480], x, pd.DataFrame(index=x.index[400:480]), 3)
        self.assertAlmostEqual(f.actual_return.iloc[0], actual)
        self.assertEqual(f.target.iloc[0], x.index[402])
        self.assertEqual(f.actual_return.isna().sum(), 2)
        changed = x.copy()
        changed.iloc[400:] *= 3
        newer = design(changed, self.m, self.dates, 3)
        np.testing.assert_array_equal(newer["test"]["x"][0], d["test"]["x"][0])
        self.assertEqual(key_for(newer, {}), key_for(d, {}))
        self.assertNotEqual(key_for(d, {"seed": 1}), key_for(d, {"seed": 2}))
        changed.iloc[350:400] *= 2
        newer = design(changed, self.m, self.dates, 3)
        self.assertEqual(newer["scaler"], d["scaler"])
        self.assertNotEqual(key_for(newer, {}), key_for(d, {}))

    def test_selection_uses_only_eligible_validation_scores(self):
        ms = (
            *self.cfg.models,
            replace(self.m, name="extra"),
            replace(self.m, name="control", eligible=False),
        )
        choice, w = select(ms, dict(mini=0.04, extra=0.01, other=0.03, control=0.001))
        self.assertEqual(choice, dict(rnn="extra", lstm="other"))
        self.assertAlmostEqual(w["rnn"], 0.75)
        self.assertAlmostEqual(w["lstm"], 0.25)

    def test_walk_forward_and_cache(self):
        cfg = replace(
            self.cfg,
            step_months=2,
            validation_months=2,
            horizon=2,
            models=tuple(replace(m, layers=2) for m in self.cfg.models),
        )
        with tempfile.TemporaryDirectory() as folder:
            first = evaluate(self.f, cfg, cache=Path(folder))
            self.assertEqual(len(first["strategies"]), 8)
            self.assertGreater(len(first["folds"]), 1)
            self.assertEqual(first["sessions"], 80)
            self.assertEqual(first["strategies"]["S01"]["entries"], 1)
            for fold in first["folds"]:
                for m in fold["models"].values():
                    self.assertLess(m["validation"]["last_target"], fold["dates"][2])
                    self.assertFalse(m["cache_hit"])
            edited = self.f.copy()
            edited.iloc[465:, 0:4] *= 1.2
            with patch(
                "backtesting.models.network", side_effect=AssertionError("unexpected refit")
            ):
                second = evaluate(edited, cfg, cache=Path(folder))
            for a, b in zip(first["market"][:66], second["market"][:66]):
                self.assertEqual(a["weighted"], b["weighted"])
            json.dumps(second, allow_nan=False)
            artifact = next(Path(folder).glob("*/best.keras"))
            artifact.write_bytes(b"corrupt")
            with self.assertRaisesRegex(ValueError, "Invalid model cache"):
                evaluate(self.f, cfg, cache=Path(folder))
