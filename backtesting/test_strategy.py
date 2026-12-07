"""Run offline with unittest. Set TEST_AAPL=1 to include the Yahoo integration check."""
import os
import unittest

import numpy as np
import pandas as pd

if __package__:
    from .strategy import run_backtest
else:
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


if __name__ == "__main__":
    unittest.main()
