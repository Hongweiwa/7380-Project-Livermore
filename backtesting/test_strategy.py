"""Run offline with unittest. Set TEST_AAPL=1 to include the Yahoo integration check."""
import importlib.util
import json
import os
import tempfile
from unittest.mock import patch
import unittest

import numpy as np
import pandas as pd

if __package__:
    from . import forecasting as fc, hybrid_strategy as hybrid
    from .strategy import run_backtest
else:
    import forecasting as fc, hybrid_strategy as hybrid
    from strategy import run_backtest


def bars(closes, opens=None):
    return pd.DataFrame(
        {"Open": closes if opens is None else opens, "Close": closes},
        index=pd.bdate_range("2020-01-01", periods=len(closes)),
    )


def simulate(prices, start=0):
    return run_backtest("TEST", prices.index[start], prices.index[-1] + pd.Timedelta(days=1), prices)


def check_ledger(test, result):
    """Independently value cash and shares after each next-open transaction."""
    daily = result["daily"]
    cash, shares, pending = 1.0, 0.0, 0
    values = []
    for row in daily.itertuples():
        test.assertEqual(row.Trade, pending)
        if pending == 1:
            test.assertEqual(shares, 0)
            shares, cash = cash / row.Open, 0
        elif pending == -1:
            test.assertGreater(shares, 0)
            cash, shares = shares * row.Open, 0
        test.assertEqual(row.Position, int(shares > 0))
        values.append(cash + shares * row.Close)
        pending = row.Signal
    benchmark = daily["Close"].to_numpy() / daily["Close"].iloc[0]
    for name, wealth in (("strategy", np.array(values)), ("buy_and_hold", benchmark)):
        np.testing.assert_allclose(daily[name + "_cumulative_return"] + 1, wealth)
        test.assertAlmostEqual(result[name + "_return"], wealth[-1] - 1)
        expected = (wealth / np.maximum.accumulate(wealth) - 1).min()
        test.assertAlmostEqual(result[name + "_max_drawdown"], expected)


class StrategyTests(unittest.TestCase):
    def setUp(self):
        self.prices = bars(
            [100] * 200 + [110, 132, 121, 99, 70, 140, 165],
            [100] * 200 + [100, 120, 125, 120, 90, 80, 150],
        )

    def test_fills_holding_reentry_and_compounding(self):
        result = simulate(self.prices, 199)
        daily = result["daily"]
        self.assertEqual(daily.Signal.tolist(), [0, 1, 0, 0, -1, 0, 1, 0])
        self.assertEqual(daily.Trade.tolist(), [0, 0, 1, 0, 0, -1, 0, 1])
        self.assertEqual(daily.Position.tolist(), [0, 0, 1, 1, 1, 0, 0, 1])
        np.testing.assert_allclose(daily.strategy_return,
                                   [0, 0, .1, 121/132-1, 99/121-1, 90/99-1, 0, .1])
        self.assertAlmostEqual(result["strategy_return"], -.175)
        self.assertAlmostEqual(result["strategy_max_drawdown"], .75/1.1-1)
        self.assertAlmostEqual(result["buy_and_hold_return"], .65)
        self.assertAlmostEqual(result["buy_and_hold_max_drawdown"], 70/132-1)
        check_ledger(self, result)

    def test_prefix_invariance_and_unfilled_final_signal(self):
        full = simulate(self.prices, 199)["daily"]
        for stop in range(200, len(self.prices)):
            short = simulate(self.prices.iloc[:stop], 199)["daily"]
            pd.testing.assert_frame_equal(short, full.iloc[:len(short)])
        self.assertEqual(full.Signal.iloc[1], 1)
        self.assertEqual(full.Position.iloc[1], 0)

    def test_exact_warmup_and_strict_breakouts(self):
        daily = simulate(bars(list(range(1, 201)) + [200, 181, 180]))["daily"]
        self.assertEqual(daily.Signal.iloc[:199].abs().sum(), 0)
        self.assertEqual(daily.Signal.iloc[199], 1)
        self.assertEqual(daily["20High"].iloc[199], 199)
        self.assertEqual(daily["50MA"].iloc[199], 175.5)
        self.assertEqual(daily["200MA"].iloc[199], 100.5)
        # Equality with the previous low must hold the long position.
        tied = simulate(bars([100]*200 + [110, 100, 99]))["daily"]
        self.assertEqual(tied.Signal.tail(3).tolist(), [1, 0, -1])
        high = simulate(bars([90]*180 + [100]*21))["daily"]
        self.assertEqual(high.Signal.iloc[-1], 0)

    def test_each_average_can_block_entry(self):
        for history in ([200]*150 + [90]*50, [50]*150 + [200]*30 + [90]*20):
            row = simulate(bars(history + [100]), 200)["daily"].iloc[0]
            self.assertGreater(row.Close, row["20High"])
            self.assertNotEqual(row.Close > row["50MA"], row.Close > row["200MA"])
            self.assertEqual(row.Signal, 0)

    def test_window_starts_flat_and_end_is_exclusive(self):
        p = self.prices
        result = run_backtest("test", p.index[202], p.index[205], p.iloc[::-1])
        self.assertEqual(result["symbol"], "TEST")
        self.assertEqual(result["daily"].index.tolist(), p.index[202:205].tolist())
        self.assertEqual(result["daily"].Position.tolist(), [0, 0, 0])
        self.assertEqual(result["strategy_max_drawdown"], 0)

    def test_bad_inputs(self):
        for bad in (bars([0]), bars([np.nan]), bars([np.inf]),
                    self.prices.drop(columns="Open"), pd.concat([self.prices]*2)):
            with self.assertRaises(ValueError):
                simulate(bad)
        for symbol, start, end in [("", "2020", "2021"), ("A", "2021", "2020"),
                                   ("A", "2030", "2031")]:
            with self.assertRaises(ValueError):
                run_backtest(symbol, start, end, self.prices)

    @unittest.skipUnless(os.getenv("TEST_AAPL") == "1", "Optional live AAPL test")
    def test_aapl(self):
        result = run_backtest("AAPL", "2019-01-01", "2025-06-30")
        daily = result["daily"]
        self.assertGreater(len(daily), 1500)
        self.assertGreater(daily.Trade.abs().sum(), 0)
        check_ledger(self, result)
        print(len(daily), "sessions,", (daily.Trade == 1).sum(), "entries,",
              (daily.Trade == -1).sum(), "exits")
        print({k: v for k, v in result.items() if k != "daily"})


class HybridTests(unittest.TestCase):
    def setUp(self):
        # The final history close breaks out. The next break below 100 forces an
        # exit even if both models predict a rebound. Later breakouts allow reentry.
        self.p = bars([100]*199 + [110, 105, 90, 115, 120, 119],
                      [100]*200 + [120, 101, 80, 130, 125])
        previous = self.p.Close.shift().iloc[200:]
        self.pred = pd.DataFrame(dict(naive=previous, rnn=[111, 80, 95, 115, 125],
                                      lstm=[109, 80, 95, 118, 125]))

    def test_decision_alignment_confirmation_and_independent_exit(self):
        result = hybrid.compare(self.p, self.pred)
        self.assertEqual(result["decision_dates"][0], self.p.index[199].date().isoformat())
        self.assertEqual(result["entry_condition"], [True, False, False, True, True])
        self.assertEqual(result["exit_condition"], [False, False, True, False, False])
        s = result["strategies"]
        self.assertEqual(s["buy_and_hold"]["signals"], [1, 0, 0, 0, 0])
        self.assertEqual(s["livermore"]["signals"], [1, 0, -1, 1, 0])
        self.assertEqual(s["livermore_rnn"]["signals"], [1, 0, -1, 0, 1])
        self.assertEqual(s["livermore_lstm"]["signals"], [0, 0, 0, 1, 0])
        self.assertEqual(s["livermore_rnn_lstm"]["signals"], [0, 0, 0, 0, 1])
        both = self.pred.assign(lstm=self.pred.rnn)
        s = hybrid.compare(self.p, both)["strategies"]
        for name in ("livermore_rnn", "livermore_lstm", "livermore_rnn_lstm"):
            self.assertEqual(s[name]["position"], [1, 1, 0, 0, 1])

    def test_all_portfolios_match_independent_cost_ledger(self):
        result = hybrid.compare(self.p, self.pred, cost_bps=10)
        json.dumps(result, allow_nan=False)
        for s in result["strategies"].values():
            cash, shares, wealth = 1., 0., []
            for order, row in zip(s["signals"], self.p.iloc[200:].itertuples(), strict=True):
                if order == 1:
                    shares, cash = cash * .999 / row.Open, 0.
                elif order == -1:
                    cash, shares = shares * row.Open * .999, 0.
                wealth.append(cash + shares * row.Close)
            np.testing.assert_allclose(np.array(s["cumulative_returns"])+1, wealth)
            self.assertAlmostEqual(s["cumulative_return"], wealth[-1]-1)
            peak = np.maximum.accumulate([1., *wealth])[1:]
            self.assertAlmostEqual(s["maximum_drawdown"], np.min(wealth/peak-1))
            daily = np.diff([1., *wealth]) / np.array([1., *wealth[:-1]])
            self.assertAlmostEqual(s["sharpe_ratio"], daily.mean()/daily.std(ddof=1)*np.sqrt(252))

    def test_flat_and_naive_benchmark(self):
        p = bars([100]*203)
        pred = pd.DataFrame(100., index=p.index[-3:], columns=["naive", "rnn", "lstm"])
        result = hybrid.compare(p, pred)
        self.assertIsNone(result["strategies"]["livermore"]["sharpe_ratio"])
        self.assertEqual(result["forecast_metrics"]["naive"], dict(rmse=0., directional_accuracy=None, directional_coverage=0.))
        metrics = hybrid.compare(self.p, self.pred)["forecast_metrics"]
        self.assertIsNone(metrics["naive"]["directional_accuracy"])
        self.assertAlmostEqual(metrics["naive"]["rmse"], np.sqrt((25+225+625+25+1)/5))
        self.assertAlmostEqual(metrics["rnn"]["directional_accuracy"], 2/4)

    def test_causal_windows_and_invalid_inputs(self):
        x, y = fc.windows(np.arange(7), 3)
        np.testing.assert_array_equal(x[:, :, 0], [[0,1,2],[1,2,3],[2,3,4],[3,4,5]])
        np.testing.assert_array_equal(y, [3,4,5,6])
        for pred in (self.pred.iloc[:-1], self.pred.assign(naive=0), self.pred.assign(lstm=np.nan)):
            with self.assertRaises(ValueError):
                hybrid.compare(self.p, pred)
        for fee in (-1, 10000, np.nan):
            with self.assertRaises(ValueError):
                hybrid.compare(self.p, self.pred, fee)
        with self.assertRaises(ValueError):
            hybrid.run_backtest("X", self.p.index[199], "2022", self.p)
        with self.assertRaises(ValueError):
            fc.split_bounds(200, .95)

    @unittest.skipUnless(importlib.util.find_spec("tensorflow") and importlib.util.find_spec("sklearn"),
                         "TensorFlow and scikit-learn required")
    def test_tensorflow_split_scaler_cache_and_future_invariance(self):
        p = bars(np.linspace(50., 100., 259))
        p.iloc[200:250] += 80  # Validation extrema must not affect scaling.
        with tempfile.TemporaryDirectory() as cache:
            def run(frame):
                return hybrid.run_backtest("TEST", p.index[250], "2022", frame,
                                           epochs=2, seed=23, cache_dir=cache)
            first = run(p)
            json.dumps(first, allow_nan=False)
            splits = first["training"]
            self.assertLess(splits["train"][1], splits["validation"][0])
            self.assertLess(splits["validation"][1], splits["test"][0])
            changed = p.copy()
            changed.iloc[254:] *= 2
            with patch.object(fc, "build_model", side_effect=AssertionError("cache miss")):
                second = run(changed)
                shorter = run(p.iloc[:255])
            with tempfile.TemporaryDirectory() as fresh:
                repeat = hybrid.run_backtest("TEST", p.index[250], "2022", p,
                                             epochs=2, seed=23, cache_dir=fresh)
            for name, cfg in fc.CONFIG.items():
                np.testing.assert_allclose(first["predictions"][name], repeat["predictions"][name],
                                           rtol=1e-6, atol=1e-6)
                meta = splits["models"][name]
                self.assertFalse(meta["cache_hit"])
                self.assertTrue(second["training"]["models"][name]["cache_hit"])
                self.assertEqual(meta["training_targets"], 200-cfg["window"])
                self.assertEqual(meta["validation_targets"], 50)
                self.assertAlmostEqual(meta["scaler"]["scale"], 1/(p.Close.iloc[199]-50))
                np.testing.assert_allclose(first["predictions"][name][:5], second["predictions"][name][:5])
                np.testing.assert_allclose(first["predictions"][name][:5], shorter["predictions"][name], rtol=1e-6)
            for name, s in first["strategies"].items():
                self.assertEqual(s["signals"][:5], second["strategies"][name]["signals"][:5])
            # A revised validation price changes the key even when training is unchanged.
            a = p.Close.iloc[:250].copy()
            b = a.copy()
            b.iloc[-1] += 1
            self.assertNotEqual(fc.cache_key(a, {}), fc.cache_key(b, {}))

    @unittest.skipUnless(os.getenv("TEST_AAPL") == "1", "Optional live AAPL hybrid check")
    def test_hybrid_aapl(self):
        with tempfile.TemporaryDirectory() as cache:
            result = hybrid.run_backtest("AAPL", "2024-06-01", "2024-10-01",
                                         epochs=3, cost_bps=5, cache_dir=cache)
            json.dumps(result, allow_nan=False)
            self.assertEqual(len(result["strategies"]), 5)
            self.assertGreater(len(result["dates"]), 70)
            for s in result["strategies"].values():
                self.assertEqual(len(s["signals"]), len(result["dates"]))
            self.assertEqual(set(result["forecast_metrics"]), {"naive", "rnn", "lstm"})


if __name__ == "__main__":
    unittest.main()
