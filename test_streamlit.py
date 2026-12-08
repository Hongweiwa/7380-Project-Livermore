"""Local Streamlit regression tests. No network, credentials or model training required."""

from pathlib import Path
from tempfile import TemporaryDirectory
from shutil import copyfile
from unittest import TestCase, main
from unittest.mock import patch
import os

import numpy as np
import pandas as pd
from streamlit.testing.v1 import AppTest

from research_ui import data
from research_ui.chat import EXAMPLES
from rag_pipeline.chatbot import rag_chatbot

APP = str(Path(__file__).with_name("streamlit_app.py").resolve())
PANEL = data.RESULTS / "panel" / "AAPL"


def page(name=None):
    app = AppTest.from_file(APP, default_timeout=35).run()
    return app.switch_page(f"research_ui/{name}.py").run() if name else app


class Interface(TestCase):
    def healthy(self, app):
        self.assertFalse(len(app.exception))
        self.assertFalse(len(app.error), [e.value for e in app.error])

    def test_navigation_and_archived_charts(self):
        for name, n in [(None, 1), ("backtest", 3), ("models", 3), ("research", 3)]:
            with self.subTest(page=name):
                app = page(name)
                self.healthy(app)
                self.assertEqual(len(app.get("plotly_chart")), n)
                if name == "models":
                    table = app.dataframe[0].value.set_index("Forecast")
                    self.assertTrue({"Previous close", "RNN", "LSTM"} <= set(table.index))
                    self.assertEqual(table.loc["Previous close", "Direction"], "—")
                    app.radio[0].set_value("Return").run()
                    self.healthy(app)

    @patch.object(data, "fresh_inputs", side_effect=AssertionError("Unexpected fit or download"))
    def test_button_replays_every_archived_portfolio(self, fresh):
        app = page("backtest")
        app.segmented_control[0].set_value("New backtest").run()
        app.button[0].click().run()
        self.healthy(app)
        fresh.assert_not_called()
        study = app.session_state.latest
        original = data.load(PANEL)
        self.assertEqual(set(study.summary.strategy), set(data.IDS))
        self.assertTrue((pd.to_datetime(study.market.decision) < study.market.index).all())
        for s in data.IDS:

            def series(df):
                return df[df.strategy == s].set_index("date").sort_index().equity

            expected, actual = series(original.ledger), series(study.ledger)
            self.assertTrue(expected.index.equals(actual.index))
            np.testing.assert_allclose(actual, expected, rtol=1e-10)
        app.number_input[0].set_value(50000.0).run()
        app.button[0].click().run()
        self.healthy(app)
        np.testing.assert_allclose(app.session_state.latest.ledger.equity, study.ledger.equity / 2)
        app.switch_page("research_ui/models.py").run()
        self.healthy(app)
        self.assertEqual(app.selectbox[0].value, "New run · AAPL")

    def test_invalid_form(self):
        app = page("backtest")
        app.segmented_control[0].set_value("New backtest").run()
        app.text_input[0].set_value("../bad")
        app.button[0].click().run()
        self.assertIn("ticker", app.error[0].value)
        self.assertFalse(len(app.exception))

    def test_partial_exports_do_not_invent_learning_curves(self):
        with TemporaryDirectory() as tmp, patch.object(data, "RESULTS", Path(tmp)):
            folder = Path(tmp) / "panel" / "AAPL"
            folder.mkdir(parents=True)
            for name in ("market.csv", "ledger.csv", "strategies.csv", "forecast_metrics.csv"):
                copyfile(PANEL / name, folder / name)
            app = page("models")
            self.healthy(app)
            self.assertTrue(any("No training or validation history" in m.value for m in app.info))
            self.assertEqual(len(app.get("plotly_chart")), 2)
            copyfile(PANEL / "training.csv", folder / "training.csv")
            app = page("models")
            self.healthy(app)
            self.assertEqual(len(app.get("plotly_chart")), 3)
            self.healthy(page("backtest"))

    def test_missing_archives(self):
        with TemporaryDirectory() as tmp, patch.object(data, "RESULTS", Path(tmp)):
            for name in (None, "backtest", "models", "research"):
                app = page(name)
                self.healthy(app)
                self.assertGreater(len(app.info), 0)

    @patch.dict(os.environ, OPENAI_API_KEY="mock-private-token")
    @patch.object(rag_chatbot, "answer")
    def test_chat_examples_manual_citations_clear_and_redaction(self, answer):
        answer.return_value = "Fixture claim [1]\n\n[1] Fixture citation"
        app = page("chat")
        self.healthy(app)
        self.assertEqual(
            {b.label for b in app.button if b.key and b.key.startswith("example_")},
            set(EXAMPLES.values()),
        )
        app.selectbox[0].select("Timing").run()
        next(b for b in app.button if b.label == EXAMPLES["Timing"]).click().run()
        self.healthy(app)
        self.assertEqual(answer.call_args.args, (EXAMPLES["Timing"], "Timing"))
        self.assertIn("Sources (1)", [e.label for e in app.expander])
        self.assertIn("[1] Fixture citation", [v.value for v in app.text])
        app.button[0].click().run()
        self.assertEqual(len(app.chat_message), 0)
        answer.side_effect = RuntimeError("mock-private-token")
        app.chat_input[0].set_value("Try again").run()
        self.assertEqual(len(app.error), 1)
        self.assertNotIn("mock-private-token", app.error[0].value)

    @patch.dict(os.environ, OPENAI_API_KEY="")
    def test_chat_offline(self):
        app = page("chat")
        self.healthy(app)
        self.assertTrue(app.chat_input[0].disabled)
        self.assertTrue(any("offline" in e.value for e in app.warning))

    def setUp(self):
        # Never open the user's live database during UI tests.
        mock = patch.dict(os.environ, QDRANT_URL="", QDRANT_PATH="/missing/livermore-test-index")
        mock.start()
        self.addCleanup(mock.stop)


class Simulation(TestCase):
    def test_baselines_without_forecasts_and_configurable_cost(self):
        with patch.object(data.models, "run_fold", side_effect=AssertionError), patch.object(
            data, "yahoo", side_effect=AssertionError
        ):
            run = data.run(
                " aapl ",
                "2023-01-01",
                "2023-03-31",
                10000,
                data.Risk(exposure=0.4, fee_bps=10, slippage_bps=0),
                ["S02"],
            )
        self.assertEqual(set(run.summary.strategy), {"S01", "S02"})
        self.assertTrue(run.scores.empty)
        self.assertNotIn("rnn", run.market)
        self.assertAlmostEqual(run.ledger.iloc[0].fees, 4000 * 0.001 / 1.001)
        self.assertTrue((run.market.decision < run.market.index).all())

    def test_explicit_replication_uses_its_own_forecasts(self):
        label = "AAPL · Replication"
        original = data.load(data.archives()[label])
        with patch.object(data, "fresh_inputs", side_effect=AssertionError):
            result = data.run(
                "AAPL",
                "2024-06-01",
                "2024-09-30",
                original.config["capital"],
                data.Risk(),
                data.IDS,
                archive=label,
            )
            order = ["strategy", "date"]
            np.testing.assert_allclose(
                result.ledger.sort_values(order).equity,
                original.ledger.sort_values(order).equity,
                rtol=1e-10,
            )
            with self.assertRaisesRegex(data.Problem, "archive"):
                data.run(
                    "AAPL", "2022-01-01", "2024-09-30", 10000, data.Risk(), data.IDS, archive=label
                )

    def test_unavailable_prices_models_dates_and_warmup(self):
        def run(start="2022-01-01"):
            return data.run("AAPL", start, "2022-02-01", 10000, data.Risk(), ["S08"], reuse=False)

        with self.assertRaisesRegex(data.Problem, "ordered"):
            run("2023-01-01")
        with patch.object(data, "prices", side_effect=OSError), self.assertRaisesRegex(
            data.Problem, "prices"
        ):
            run()
        short = data.load(PANEL).market.iloc[:20]
        with patch.object(data, "prices", return_value=(short, "fixture")), self.assertRaisesRegex(
            data.Problem, "200 complete"
        ):
            run()
        with patch.object(data.models, "run_fold", side_effect=ImportError), self.assertRaisesRegex(
            data.Problem, "TensorFlow"
        ):
            run()

    def test_reject_future_validation_and_missing_sessions(self):
        start, end = map(pd.Timestamp, ["2022-01-01", "2022-03-31"])
        with patch.object(data, "archives", return_value={"panel": PANEL}):
            for damage in ("future", "gap"):
                study = data.load(PANEL)
                if damage == "future":
                    next(iter(study.folds[0]["models"].values()))["validation"][
                        "last_target"
                    ] = "2022-01-04"
                else:
                    study.market = study.market.drop(study.market.index[3])
                with patch.object(data, "load", return_value=study):
                    self.assertIsNone(data.archived_inputs("AAPL", start, end))


if __name__ == "__main__":
    main()
