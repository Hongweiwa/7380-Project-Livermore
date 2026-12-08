# Jesse Livermore Trading Lab · CSYE 7380

A local Streamlit and Plotly application for exploring cited historical material, simulating eight trading rules and evaluating next-session forecasts. The application sends no orders.

## Run locally

From the directory containing `streamlit_app.py`, use Python 3.12 and a separate environment. The requirements include the existing research and RAG dependencies. The Streamlit and protobuf versions are constrained for TensorFlow 2.16.2 and NumPy 1.26.4. Avoid upgrading Streamlit or protobuf independently in this environment.

```sh
python3.12 -m venv "$HOME/.venvs/livermore-lab"
source "$HOME/.venvs/livermore-lab/bin/activate"
python -m pip install -r requirements-streamlit.txt
python -m streamlit run streamlit_app.py
```

For later launches, activate the environment and run the last command. Open the local URL printed by Streamlit, normally http://127.0.0.1:8501. If that port is occupied, append `--server.port 8574` or another free port. Stop the server with Ctrl+C.

The archived demonstration works without API credentials. For chat, keep the existing ignored `rag_pipeline/.env`. If setting up a new checkout, use `rag_pipeline/.env.example` as a template. Configure `OPENAI_API_KEY` and point the existing Qdrant client at the populated `livermore_knowledge` collection. Relative `QDRANT_PATH` and `EMBEDDING_CACHE` paths resolve under `rag_pipeline/`. Close other clients holding the local database lock. Restart after changing settings. Questions and retrieved evidence may be sent to OpenAI and incur charges. The UI never needs a key pasted into chat.

## Classroom walkthrough

1. **Project Overview** shows the archived panel. Switch instruments to compare cumulative returns after costs.
2. **AI Chatbot** offers six example topics, automatic routing and manual filtering. Selecting an example submits it. Expand Sources to inspect the original numbered references. Collection counts refresh every five minutes when available.
3. **Trading Strategy and Backtesting** opens archived results. Choose **New backtest**, leave the default AAPL dates and press **Run Backtest** for a reproducible demonstration. Change costs or sizing and rerun. The chart window changes the display only. Download fills, metrics or the daily ledger before closing the session. Only the latest new run is retained.
4. **RNN and LSTM Model Analysis** aligns predictions with their target sessions. Inspect price and return errors, recorded checkpoint histories and the difference in net return from S02. The previous-close benchmark predicts zero return and has no directional calls. Missing histories and undefined ratios remain unavailable.
5. **Research and Evaluation** compares the saved panel across instruments, market periods and execution costs. Quarterly regimes are retrospective. The full report and its linked figures live under `experiments/`.

## Interpretation and reproducibility

- S01 buys and holds. S02 uses the 50- and 200-session averages and prior 20-close breakout range. S03 and S04 require positive RNN or LSTM forecasts respectively. S05 requires both. S06 uses the validation-weighted forecast. S07 sizes by votes. S08 combines weighted confirmation, sizing and protective exits. These neural and risk overlays are research extensions.
- Every new run starts in cash, includes S01 and uses the same inclusive completed-session dates, costs and allocation limits across its portfolios. Costs are basis points per side. Amounts use the instrument's quote units without currency conversion. Signals formed at a close can first trade at the following open. Positions persist until an exit. S08 stops can fill intraday, with adverse gaps filled at the open. Daily equity compounds and marks open positions at the last close. Sharpe uses 252 sessions and zero risk-free return.
- Archived studies live in `experiments/results/{panel,replication}`. Keep each `result.json` for the complete configuration, split dates and forecast reuse. Individual CSV exports can supply partial views. Cross-instrument summaries live in `experiments/results/summary`. New runs leave those files unchanged.
- Automatic mode prefers verified panel forecasts when the entire interval is covered. Select **AAPL · Replication** explicitly to reproduce the overlapping June–September 2024 study. Choosing a specific archive prevents automatic fitting if coverage is missing. Replaying a subperiod starts a fresh account, so it can differ from cropping an archived curve.
- S01 and S02 alone need no neural models. Price runs use the frozen OHLCV snapshots and calendar in `experiments/inputs` when covered. Other requests need Yahoo Finance and sufficient positive-volume history, including at least 200 earlier sessions. Adjusted data may be revised. Provider availability and daily stop-fill assumptions limit interpretation.
- For new neural forecasts, the first fold uses three years for training and one for validation, with additional indicator warm-up. The training window expands annually. Scaling uses training observations only. Validation selects checkpoints, family candidates and ensemble weights before deployment. Only the four eligible candidates are needed for trading. Compatible fits are reused from `~/.cache/livermore/research`. Missing fits can take several minutes. Historical performance does not establish future profitability.

## Tests

Run from the project root with the same environment active. UI tests use bundled archives and mock chat responses. The engine tests include small TensorFlow fixtures.

```sh
python -m unittest -v test_streamlit backtesting.test_strategy backtesting.test_forecasting backtesting.test_risk_management
# Optional live AAPL checks
TEST_AAPL=1 python -m unittest -v backtesting.test_strategy
```
