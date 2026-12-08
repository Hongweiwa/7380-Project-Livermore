"""Independent ledger checks with known prices, gaps and fill costs."""

import unittest
from dataclasses import replace
import numpy as np
import pandas as pd

from .experiment_config import Risk
from .risk_management import allocation, simulate
from .metrics import portfolio, forecast_scores

FREE = Risk(fixed=None, atr=None, trailing=None, drawdown=None, fee_bps=0, slippage_bps=0)


def bars():
    return pd.DataFrame(
        dict(
            Open=[100.0, 105.0, 80.0, 100.0],
            High=[110.0, 110.0, 105.0, 105.0],
            Low=[99.0, 96.0, 75.0, 95.0],
            Close=[105.0, 100.0, 100.0, 100.0],
            atr=2.0,
            entry=[True, False, False, True],
            exit=[False, False, True, False],
            rnn=0.01,
            lstm=0.02,
            weighted=0.015,
        ),
        index=pd.bdate_range("2024-01-02", periods=4),
    )


class RiskTests(unittest.TestCase):
    def test_gates_size_caps_and_exit_priority(self):
        for a, b, size in [(1, 1, 1), (0, 1, 0.5), (-1, -1, 0.25)]:
            self.assertEqual(allocation("S07", a, b, 0, FREE)[0], size)
        self.assertEqual(
            allocation("S07", 1, 0, 0, replace(FREE, reserve=0.2, exposure=0.9))[0], 0.4
        )
        self.assertEqual(allocation("S05", 1, 0, 0.1, FREE)[0], 0)
        self.assertEqual(allocation("S06", -1, 1, 0.1, FREE)[0], 1)
        self.assertEqual(allocation("S08", 1, -1, 0.1, FREE)[0], 0.5)
        self.assertEqual(allocation("S08", 1, 1, 0, FREE)[0], 0)
        for n in range(2, 9):
            q = simulate(bars(), f"S0{n}", FREE, 1000)
            self.assertEqual(q.open_signal.tolist(), [1, 0, -1, 1])
            self.assertEqual(q.equity.tolist(), [1050, 1000, 800, 800])
            self.assertEqual(q.exit_reason.iloc[2], "livermore")

    def test_gap_and_trailing_no_same_bar_high(self):
        f = bars()
        f["exit"] = False
        q = simulate(f, "S08", replace(FREE, fixed=0.08), 1000)
        self.assertEqual(q.exit_reason.iloc[2], "fixed_gap")
        self.assertEqual(q.exit_price.iloc[2], 80)
        q = simulate(f, "S08", replace(FREE, trailing=0.1), 1000)
        self.assertFalse(q.exited.iloc[0])
        self.assertEqual(q.exit_reason.iloc[1], "trailing_touch")
        self.assertEqual(q.exit_price.iloc[1], 99)
        worst = simulate(f, "S08", replace(FREE, trailing=0.1), 1000, True)
        self.assertEqual(worst.exit_price.iloc[1], 96)

    def test_atr_same_day_round_trip_and_tightest_stop(self):
        f = bars()
        f.iloc[0, f.columns.get_loc("Low")] = 90
        q = simulate(f, "S08", replace(FREE, fixed=0.08, atr=2, fee_bps=5, slippage_bps=5), 1000)
        self.assertEqual(q.exit_reason.iloc[0], "atr_touch")
        self.assertEqual(q.exit_price.iloc[0], 96)
        self.assertAlmostEqual(q.equity.iloc[0], 1000 / 1.001 * 0.96 * 0.999)
        self.assertTrue(q.entered.iloc[0] and q.exited.iloc[0])
        self.assertAlmostEqual(q.fees.iloc[0] + q.slippage.iloc[0], 1000 / 1.001 * 1.96 * 0.001)
        self.assertFalse(q.entered.iloc[1])

    def test_drawdown_delayed_halt_and_no_reentry(self):
        f = bars()
        f["exit"] = False
        q = simulate(f, "S08", replace(FREE, drawdown=0.04), 1000)
        self.assertEqual(q.halted.tolist(), [False, True, True, True])
        self.assertEqual(q.exit_reason.iloc[2], "drawdown")
        self.assertEqual(q.exit_price.iloc[2], 80)
        self.assertEqual(q.rejection.iloc[-1], "drawdown_halt")

    def test_metrics_costs_and_no_trade(self):
        f = bars()
        f["rnn"] = -1.0
        q = simulate(f, "S03", FREE, 1000)
        m = portfolio(q, 1000, 0.05)
        self.assertEqual(m["rejected_entries"], 2)
        self.assertEqual(m["market_exposure"], 0)
        for k in (
            "sharpe",
            "sortino",
            "calmar",
            "win_rate",
            "profit_factor",
            "average_trade_return",
        ):
            self.assertIsNone(m[k])
        self.assertIn("nonpositive", m["no_completed_trade_reason"])
        q = simulate(f, "S02", FREE, 1000)
        m = portfolio(q, 1000, 0.05)
        self.assertEqual(m["completed_trades"], 1)
        self.assertAlmostEqual(m["maximum_drawdown"], 800 / 1050 - 1)
        self.assertAlmostEqual(m["average_trade_return"], -0.2)
        self.assertEqual(m["profit_factor"], 0)
        self.assertAlmostEqual(m["benchmark_relative_return"], -0.25)
        self.assertAlmostEqual(m["turnover"], 3)
        self.assertAlmostEqual(m["annualized_return"], 0.8**63 - 1)
        r = np.array([0.05, 1000 / 1050 - 1, -0.2, 0])
        self.assertAlmostEqual(
            m["sortino"], r.mean() * np.sqrt(252) / np.sqrt(np.mean(np.minimum(r, 0) ** 2))
        )

    def test_zero_forecast_abstains_and_residual_sign(self):
        m = forecast_scores([100] * 3, [0.01, -0.02, 0], [0] * 3)
        self.assertIsNone(m["directional_accuracy"])
        self.assertIsNone(m["return_pearson"])
        self.assertAlmostEqual(m["price_bias"], 1 / 3)
        self.assertAlmostEqual(m["price_mae"], 1)
        m = forecast_scores([100] * 3, [0.01, -0.02, 0], [1] * 3, True)
        self.assertEqual(m["directional_accuracy"], 0.5)
        self.assertNotIn("price_rmse", m)
