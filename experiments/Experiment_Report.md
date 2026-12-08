# Jesse Livermore forecasting and execution study

## Findings

The original AAPL filters rejected **all 23 breakouts** because neither network forecast a positive return on any breakout day. Every decision close exceeded the maximum close in the training sample. The strongest RNN forecast on a breakout still implied a decline of 0.067%. The LSTM was further below the market.

In the 83-session replay the return models admitted trades. The weighted forecast still missed the previous-close price benchmark by $0.12 of RMSE. Changing how often a strategy trades is insufficient evidence of predictive improvement.

Across the five instruments in 2022–2025, the selected RNN beat zero-return RMSE on **0/5**, the LSTM on **1/5**, and their weighted forecast on **0/5**. The weighted trading strategy exceeded the corrected Livermore return on 4/5 instruments and buy-and-hold on 1/5. These comparisons answer different questions. Full-sample forecast error weights all sessions. Trading depends on forecasts at eligible breakouts and the subsequent path until exit.

[Dashboard data](results/summary/dashboard.json) · [Strategy metrics](results/summary/strategies.csv) · [Forecast metrics](results/summary/forecasts.csv) · [Fold selections](results/summary/selection.csv)

## 1. Audit and replication

The [archived experiment](results/original/AAPL_2024-06-03_2024-09-30.json) is preserved without revision, including its original flat-forecast score. The [decision audit](results/original/entry_audit.csv) pairs each forecast with its information date, execution session, realized close and entry condition. The [replication](results/replication/AAPL/result.json) uses a new frozen Yahoo snapshot and the same split. Training ran June 3, 2019 through May 31, 2023. Validation ended May 31, 2024. Testing ran June 3 through September 30, 2024.

| Model | Up days predicted | Accepted / 23 | Median breakout forecast | Highest breakout forecast | Bias ($) | Best / last epoch | Largest replay difference |
| --- | --- | --- | --- | --- | --- | --- | --- |
| RNN | 34 | 0 | -0.61% | -0.07% | -0.734 | 8/13 | $0.00013 |
| LSTM | 2 | 0 | -7.20% | -3.67% | -11.265 | 10/15 | $0.00003 |

![Original AAPL forecasts and the 23 rejected breakouts](results/summary/entry_audit.png)

Bias means predicted minus realized close. The scaled decision closes ranged from 1.093 to 1.402 under a training range of zero to one. The affine inverse round-trips and preserves the sign of a forecast relative to its input close. No extra one-day shift, clipping, reversed transform or erroneous exit veto was needed to explain the rejections. Repeated highs require extrapolation in level space. A bounded LSTM state and a learned linear readout can lag prices outside the training range. This is consistent with the negative errors. It does not uniquely identify the internal cause. The RNN made bullish calls elsewhere, so aggregate direction accuracy concealed the conditional failure.

The archive retains best epochs and validation RMSE, but lacks full learning curves. The new [epoch history](results/replication/AAPL/training.csv) records training and validation losses and learning rates. Later epochs failed to improve validation enough to displace the checkpoints. Early stopping demonstrates a validation plateau, without establishing global convergence. Small replay differences can arise from revised adjusted prices or numerical libraries.

### Notebook differences

The supplied recurrent notebooks have the suffix `_COST`. They remain executable alongside the unchanged assignment. Their initial models use one recurrent layer, 30 units, Adam, mean squared error and one linear output. The SimpleRNN uses ReLU, 90 closes and batches of 30. The LSTM uses tanh, 60 closes and batches of 60. Both initially allow 100 epochs. The notebook demonstrations scale the full series and use the test period for validation. The earlier project engine already corrected these two issues. The original-architecture controls retain the layers and windows with training-only MinMax scaling, chronological batches and validation checkpoint selection.

The assignment resets most rows to flat, applies the close signal to an already realized return, treats a sell as one day of short exposure and sums returns. The isolated [assignment plot reproduction](results/replication/AAPL/assignment_plot_only.csv) runs the literal equations on the short replay slice, including its missing warm-up. It is excluded from all rankings. The previous project engine corrected persistence and delayed fills. Its standalone legacy benchmark starts at the first close. The common comparison starts all strategies in cash before the first test open. S01 buys at that open. Other portfolios may act on the last pre-test close then. No portfolio inherits a favorable pre-test position.

### Matched AAPL forecasting results

| Forecast | Price RMSE ($) | Return RMSE | Bias ($) | Direction | Up / down / flat |
| --- | --- | --- | --- | --- | --- |
| previous | 3.482 | 1.65% | -0.489 | — | 0 / 0 / 83 |
| up | — | — | — | 63.86% | 83 / 0 / 0 |
| rnn_original | 4.016 | 1.89% | -0.734 | 50.60% | 34 / 49 / 0 |
| lstm_original | 12.731 | 5.83% | -11.265 | 36.14% | 2 / 81 / 0 |
| rnn | 3.714 | 1.75% | -0.085 | 51.81% | 61 / 22 / 0 |
| lstm | 3.584 | 1.69% | -0.524 | 48.19% | 46 / 37 / 0 |
| weighted | 3.602 | 1.70% | -0.304 | 46.99% | 49 / 34 / 0 |
| equal | 3.602 | 1.70% | -0.305 | 46.99% | 49 / 34 / 0 |

The validation choices were `rnn_short_return` and `lstm_multi_return`. Their RNN and LSTM weights were 0.502 and 0.498. Previous close and zero return imply identical prices. Always-up is a direction-only control. Flat predictions abstain and flat outcomes have no up/down label. Accuracy is conditional on both being directional, with coverage reported separately. A dash denotes an undefined metric. The archived 0% for predicting no change should not be read as an up/down hit rate.

| Portfolio | Return | Max drawdown | Entries | Rejected while flat |
| --- | --- | --- | --- | --- |
| S01 Buy and hold | 20.87% | -11.75% | 1 | 0 |
| S02 Livermore | 0.62% | -16.56% | 2 | 0 |
| S03 RNN | 0.15% | -16.94% | 2 | 2 |
| S04 LSTM | 0.26% | -16.85% | 2 | 1 |
| S05 Both | 0.15% | -16.94% | 2 | 2 |
| S06 Weighted | 0.15% | -16.94% | 2 | 2 |
| S07 Sized | 4.18% | -13.60% | 2 | 0 |
| S08 Weighted + risk | -2.87% | -19.45% | 2 | 2 |

## 2. Design and safeguards

Each symbol has its own models and account. The five snapshots each contain 2,514 adjusted daily bars from 2016–2025. The dates match the saved XNYS session calendar from exchange-calendars 4.13.4, used as a common US session reference. An initial AAPL download failed OHLCV validation. A fresh valid download passed the calendar check. The runner rejects inconsistent bars, missing required values, duplicates and insufficient warm-up. No interpolation or backward filling occurs. Supply a session calendar to detect absent rows in custom files.

For the panel, training begins in January 2018 with earlier history for indicators. The first validation year is 2021. Models are frozen during 2022. Each January through 2025, training expands and the preceding year becomes validation. Observations from earlier test years can enter later fits only after they have occurred. The four disjoint deployment windows form one continuous 1,003-session ledger per instrument. The AAPL replication overlaps this panel and is reported separately.

Each input sequence ends at close t. The default target is the return from that close to the next close, or the next price for level models. Orders fill no earlier than the open of t+1. A forecast of a higher close can be correct while a buyer loses money after an opening gap. For horizon h, the target is close t+h relative to close t. The order still executes at t+1. Training and validation omit targets crossing the next boundary. Unobserved final targets are omitted from scoring. A forecast never supplies an exit veto.

Features include adjusted closes, simple and log returns, volume, volume relative to its preceding 20-session mean, 20/50/200 means and relative distances, distance to the preceding 20-close high, Wilder RSI and ATR over 14 sessions, 12/26 EMA MACD with 9-session signal, annualized 20-session log volatility and 20-session momentum. Wilder smoothing starts with the arithmetic mean. The default multivariate inputs favor relative quantities to reduce dependence on the nominal price scale. The exact ordered lists are in the [configuration](configurations/panel.json).

### Selection and controls

Each family has seven fits per fold. The two eligible next-return candidates use the same 12 relative inputs. One uses 20 sessions, 16 units and 10% dropout. The other uses 10 sessions, eight units and no dropout. Both use tanh, Adam at 0.001, batches of 64, at most 20 epochs and validation patience of four. Learning rate halves after two stagnant validation epochs. Features and targets have separate training-only standardization. Training is chronological with seed 42. The saved checkpoint minimizes validation loss. Family selection then minimizes validation return RMSE. Inverse validation RMSE determines normalized ensemble weights, with a numerical floor of 10⁻¹². RNN weights ranged from 0.484 to 0.499. Equal weights provide a control.

Five excluded diagnostics per family preserve the original price architecture, a close-only return model, and three matched price models. The suffixes `close_price`, `multi_price` and `level_price` use close alone, relative inputs alone and relative inputs plus close. Relative inputs omit a direct nominal anchor, which makes the relative-only price task especially difficult. Compare `close_return` with `multi_return` for a matched feature test. Compare `close_price` with `close_return` for a matched target test. No control can win selection on a favorable test score. All fits, including poor ones, remain in the exports.

The cache key covers symbol, seed, architecture, feature order, optimizer settings, horizon, framework versions, fitted scaler, dates and actual training and validation arrays. It excludes test values, costs and capital. The loader checks the model digest and transform before reuse. Revisions to training data invalidate affected models. A changed implementation requires a cache schema version bump. The earlier engine keyed on pre-test closes and configuration but lacked artifact checksums and per-epoch records.

## 3. Forecast evidence across instruments

The largest improvement came from changing the forecast target. With the same 20-session architecture and close-only inputs, mean return RMSE fell from 20.61% to 1.97% for the RNN and from 25.36% to 1.93% for the LSTM. Adding relative inputs to return prediction produced small, mixed differences. The selected LSTM averaged 1.92% versus 1.99% for the selected RNN. Both exceeded the zero forecast’s 1.90%. Always-up achieved 53.44% directional accuracy, ahead of both selected networks.

The following figures average instrument-level errors and correlations with equal weight. Bias is the signed return residual. Correlations use returns to avoid interpreting shared price trends as predictive skill. The CSV also reports price errors, Pearson and Spearman correlations, residual dispersion, quantiles and sign counts. The final column compares return RMSE with a zero forecast on each instrument.

| Model | Mean return RMSE | Mean return MAE | Mean bias | Mean direction | Mean return correlation | Lower RMSE than zero |
| --- | --- | --- | --- | --- | --- | --- |
| equal | 1.93% | 1.41% | 0.04% | 50.95% | 0.035 | 0/5 |
| lstm | 1.92% | 1.39% | 0.05% | 51.89% | 0.053 | 1/5 |
| lstm_close_price | 25.36% | 21.43% | -20.95% | 47.83% | 0.075 | 0/5 |
| lstm_close_return | 1.93% | 1.41% | -0.30% | 48.03% | 0.042 | 0/5 |
| lstm_level_price | 39.53% | 37.68% | -37.68% | 46.56% | 0.030 | 0/5 |
| lstm_multi_price | 53.91% | 53.19% | -53.19% | 46.56% | 0.049 | 0/5 |
| lstm_multi_return | 1.92% | 1.39% | 0.03% | 51.41% | 0.044 | 1/5 |
| lstm_original | 10.47% | 8.61% | -6.75% | 47.00% | 0.039 | 0/5 |
| lstm_short_return | 1.93% | 1.40% | 0.06% | 52.01% | 0.027 | 0/5 |
| previous | 1.90% | 1.37% | -0.09% | — | — | 0/5 |
| rnn | 1.99% | 1.45% | 0.02% | 49.51% | 0.015 | 0/5 |
| rnn_close_price | 20.61% | 17.28% | -16.98% | 47.40% | 0.074 | 0/5 |
| rnn_close_return | 1.97% | 1.43% | 0.24% | 52.98% | -0.023 | 0/5 |
| rnn_level_price | 28.16% | 25.03% | -24.73% | 47.01% | 0.028 | 0/5 |
| rnn_multi_price | 53.20% | 51.08% | -51.04% | 46.42% | 0.025 | 0/5 |
| rnn_multi_return | 1.98% | 1.45% | 0.03% | 50.25% | 0.028 | 0/5 |
| rnn_original | 2.34% | 1.81% | -0.44% | 48.01% | 0.020 | 0/5 |
| rnn_short_return | 1.98% | 1.44% | 0.12% | 50.05% | 0.027 | 0/5 |
| up | — | — | — | 53.44% | — | — |
| weighted | 1.93% | 1.41% | 0.04% | 50.99% | 0.035 | 0/5 |
| zero | 1.90% | 1.37% | -0.09% | — | — | 0/5 |

[Annual forecast diagnostics](results/summary/annual_forecasts.csv) separate each deployment year, including the two equivalent flat benchmarks and the always-up direction control.

### Price RMSE in adjusted dollars

| Model | AAPL | NVDA | MSFT | SPY | QQQ |
| --- | --- | --- | --- | --- | --- |
| equal | 3.314 | 2.867 | 5.738 | 5.216 | 5.830 |
| lstm | 3.307 | 2.853 | 5.667 | 5.179 | 5.754 |
| lstm_original | 9.212 | 43.053 | 19.338 | 26.879 | 32.984 |
| previous | 3.256 | 2.833 | 5.543 | 5.207 | 5.744 |
| rnn | 3.384 | 2.924 | 5.998 | 5.366 | 6.073 |
| rnn_original | 5.425 | 3.106 | 6.831 | 6.578 | 7.016 |
| weighted | 3.313 | 2.867 | 5.735 | 5.214 | 5.828 |

A paired circular block bootstrap resamples 10-session blocks within each instrument 1,000 times. Each observation is squared return error minus the zero-forecast squared error. Negative differences favor the model. The upper endpoint of the exploratory 95% interval was below zero for the RNN on 0/5 instruments, the LSTM on 0/5 and the weighted model on 0/5. Intervals condition on the fitted forecasts. They omit refitting uncertainty and multiple-comparison adjustments. The instruments overlap economically. These results do not establish a transferable forecasting advantage.

## 4. Eight portfolios

The baseline buys only when the completed close exceeds both moving averages and the preceding 20-close high. A close below the preceding 20-close low orders an exit at the following open. Positions persist. Repeated breakouts while invested do not pyramid. S03 and S04 require a positive forecast from the named model. S05 requires both. S06 tests the weighted return against zero. S07 enters every eligible breakout, sizing once at entry. Two positive votes allocate 100% of permitted capital, one allocates 50%, and none allocate 25%. Flat forecasts supply no positive vote. S08 combines the S06 gate, S07 sizing and the protective controls below. These allocations and mechanical limits are modern experimental choices inspired by capital preservation. They are neither historical Livermore rules nor optimized percentages.

Each account begins with $100,000 and permits fractional shares, no borrowing and zero cash yield. The exposure cap and cash reserve constrain entry spending including fees. Weights may subsequently drift. The base case permits full exposure and reserves zero. The execution charge is 3 basis points commission plus 2 basis points slippage per side on traded notional. There is no terminal liquidation charge. Open positions are marked at the last close.

### Net compounded returns by instrument

| Strategy | AAPL | NVDA | MSFT | SPY | QQQ |
| --- | --- | --- | --- | --- | --- |
| S01 | 56.01% | 526.42% | 48.97% | 51.28% | 57.79% |
| S02 | -2.11% | 139.57% | 31.74% | 23.74% | 49.50% |
| S03 | 9.35% | 191.09% | 35.22% | 23.15% | 60.57% |
| S04 | -13.42% | 314.29% | 29.26% | 26.34% | 57.03% |
| S05 | -0.77% | 224.86% | 14.03% | 25.74% | 58.27% |
| S06 | 1.35% | 164.89% | 32.52% | 22.04% | 58.10% |
| S07 | -10.40% | 102.14% | 18.22% | 19.70% | 34.81% |
| S08 | -13.39% | 30.18% | 23.60% | 21.70% | 45.31% |

| Portfolio | Median return | Median Sharpe | Median drawdown | Mean exposure | Closed trades | Beat S02 |
| --- | --- | --- | --- | --- | --- | --- |
| S01 Buy and hold | 56.01% | 0.602 | -34.83% | 100.00% | 0 | 5/5 |
| S02 Livermore | 31.74% | 0.616 | -19.21% | 54.44% | 63 | 0/5 |
| S03 RNN | 35.22% | 0.662 | -19.21% | 49.31% | 55 | 4/5 |
| S04 LSTM | 29.26% | 0.697 | -16.01% | 50.59% | 57 | 3/5 |
| S05 Both | 25.74% | 0.684 | -14.99% | 44.79% | 51 | 4/5 |
| S06 Weighted | 32.52% | 0.597 | -19.21% | 51.01% | 58 | 4/5 |
| S07 Sized | 19.70% | 0.591 | -16.89% | 54.44% | 63 | 0/5 |
| S08 Weighted + risk | 23.60% | 0.577 | -14.45% | 38.88% | 52 | 0/5 |

![Continuous net wealth for five instruments](results/summary/wealth.png)

QQQ was the only instrument where the weighted gate beat buy-and-hold. Inspect the small margin alongside costs. The medians summarize five independent accounts. They do not represent a rebalanced portfolio. Buy-and-hold finished with a higher return than all seven alternatives on 4/5 instruments. 40 of the 40 panel accounts entered at least once. An inactive strategy has no evidence of loss avoidance through trading. Zero completed trades can also mean the final position is still open. The ledger and summary distinguish both cases.

Annualization uses 252 sessions. Sharpe uses the daily arithmetic mean and sample standard deviation with zero risk-free return. Sortino uses the root mean squared negative part across all days. Calmar divides geometric annualized return by absolute maximum drawdown. Drawdown is signed and measured at closes from peak wealth including initial cash. Win rate, mean trade return and profit factor use closed round trips net of costs. Profit factor divides gross positive P&L by absolute negative P&L. Undefined denominators produce null. Exposure counts sessions with any holding including opening exits. Mean closing weight measures capital deployed. Turnover sums absolute traded notional divided by pre-trade opening wealth. Relative return subtracts S01 total return. Entry counts cover actionable signals while flat. Rejection counts therefore differ from raw breakout totals.

## 5. Market periods, costs and risk

Annual returns below average the five instruments. Positions carry over. Subperiod drawdown restarts from the preceding closing value. A completed trade belongs to its exit period and includes its full round trip.

| Period | S01 | S02 | S03 | S04 | S05 | S06 | S07 | S08 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 2022 | -31.32% | -16.97% | -9.61% | -7.97% | -5.35% | -9.75% | -9.55% | -4.82% |
| 2023 | 85.45% | 30.79% | 30.37% | 28.88% | 16.56% | 29.80% | 16.82% | 18.50% |
| 2024 | 53.07% | 28.19% | 23.59% | 35.56% | 31.26% | 26.02% | 22.03% | 4.64% |
| 2025 | 20.41% | 7.52% | 9.10% | 4.32% | 7.41% | 4.26% | 2.07% | 2.34% |

Calendar quarters are grouped retrospectively by the corresponding instrument's S01 return. Rising exceeds +5%, falling is below −5%, and sideways includes both boundaries. These labels never enter training or trading. The means below cover 38 rising, 20 falling and 22 sideways instrument-quarters.

| Regime | S01 | S02 | S03 | S04 | S05 | S06 | S07 | S08 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| falling | -13.72% | -5.66% | -3.69% | -4.44% | -2.76% | -5.04% | -3.24% | -1.88% |
| rising | 20.37% | 11.17% | 10.82% | 11.20% | 9.06% | 11.26% | 6.82% | 4.71% |
| sideways | -0.14% | -3.01% | -2.89% | -2.42% | -2.19% | -3.06% | -2.02% | -1.60% |

S08 lost less on average during falling quarters but captured much less of the advance during rising quarters. Every strategy had a negative average in sideways quarters. These differences include time in cash.

### Cost sensitivity

Mean full-period returns across instruments at 0, 5 and 15 basis points per side. Each scenario reruns its ledger, including any change in the drawdown halt.

| Strategy | 0 | 5 | 15 |
| --- | --- | --- | --- |
| S01 | 148.22% | 148.09% | 147.85% |
| S02 | 50.43% | 48.49% | 44.68% |
| S03 | 65.75% | 63.88% | 60.19% |
| S04 | 84.80% | 82.70% | 78.57% |
| S05 | 66.14% | 64.42% | 61.04% |
| S06 | 57.66% | 55.78% | 52.09% |
| S07 | 34.06% | 32.90% | 30.60% |
| S08 | 22.54% | 21.48% | 19.98% |

Increasing costs from zero to 15 basis points reduced the mean S06 return from 57.66% to 52.09%. The mean gives substantial influence to NVDA. The median in the earlier table better describes the middle instrument.

### Risk controls and execution uncertainty

S08 uses the highest active protective floor from an 8% entry stop, three entry-time ATRs below the fill and 10% below the prior running high. The initial floor is active after the opening fill. Today's high affects only subsequent sessions. A gap through a stop sells at the open. An intraday touch assumes continuous trading through the floor. The adverse scenario instead charges the day's low on an intraday stop as a stress bound. Neither reconstructs intraday liquidity. A scheduled open sale takes precedence. No same-session reentry is allowed. A 20% closing portfolio drawdown orders liquidation at the next available open and blocks new positions for the rest of that run. Gaps can exceed the threshold. This portfolio control does not reset at fold boundaries.

| Symbol | S06 | Equal weights | Sizing only¹ | S08 | Adverse fill | Sizing DD¹ | S08 DD | S08 exposure |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| AAPL | 1.35% | 1.35% | -4.76% | -13.39% | -14.26% | -20.29% | -20.81% | 30.71% |
| NVDA | 164.89% | 164.89% | 129.71% | 30.18% | 28.07% | -27.14% | -22.05% | 13.76% |
| MSFT | 32.52% | 32.52% | 24.86% | 23.60% | 23.08% | -11.23% | -11.61% | 39.28% |
| SPY | 22.04% | 22.04% | 16.60% | 21.70% | 19.30% | -16.89% | -14.45% | 58.23% |
| QQQ | 58.10% | 58.10% | 45.64% | 45.31% | 44.86% | -9.04% | -9.24% | 52.44% |

¹ The sizing control uses the same weighted entry gate and size as S08, with protective stops and the drawdown halt disabled. Equal weights replace the S06 weights alone. DD is maximum drawdown. Relative to the sizing control, protection reduced drawdown magnitude on 2/5 instruments and raised total return on 1/5. Compare exposure before attributing smaller losses to better forecasts. A permanent halt can prevent participation in a recovery.

Equal and validation-weighted forecasts produced identical portfolio returns to the displayed precision across all five instruments. There is no demonstrated trading benefit from the weighting rule here. The drawdown halt activated on December 4, 2023 for NVDA and October 1, 2024 for AAPL. It blocked 98 and 49 subsequent opportunities respectively. NVDA illustrates the cost of staying out. S08 returned 30.18% with 13.76% session exposure while the same sizing and gate without the protective overlay returned 129.71%.

## 6. Verification, limitations and reproduction

The [audit](results/audit.json) checks the frozen data hashes, session coverage, original rejection arithmetic, chronological target boundaries, validation selections, forecast errors, ledger wealth, drawdowns, entry gates, mandatory exits and fill ranges. All 24 automated tests passed, including two live AAPL integrations. The audit reconciled 294 model fits across 21 folds, including the overlapping replication. The [test record](results/verification/tests.txt) covers deterministic synthetic paths, a fresh seeded refit, cache invalidation and corruption, multi-session alignment, independent accounting, gap and same-day stops, and live Yahoo integrations. Notebook and RAG file digests were checked separately. Five offline chatbot checks passed. A [second run from cache](results/verification/cache_replay.json) reproduced all forecast and ledger values exactly.

The frozen snapshots contain retrospectively adjusted vendor histories. Later corporate actions and data revisions may affect earlier values. This study establishes chronological use of the supplied bars, without claiming point-in-time vendor reconstruction. The chosen securities survived the period and share US equity exposure. A single seed, overlapping windows, assumed fractional opening fills, constant costs, no taxes or market impact, and short validation histories limit generalization. Validation served both early stopping and model selection. The earlier AAPL window was already known and is a diagnostic replay. Reserve genuinely new data for any future tuning.

Run from the project root with the existing Anaconda environment. The saved snapshots and session calendar avoid another download. The [environment versions](results/verification/environment.json) complement the package versions and input hashes in each run. Cached checkpoints and scaler metadata live under `~/.cache/livermore/research`. A clean cache retrains the frozen specifications. Exact floating-point results may vary with hardware and libraries.

```bash
export PATH="/opt/anaconda3/bin:$PATH"
export TF_NUM_INTRAOP_THREADS=2 TF_NUM_INTEROP_THREADS=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
python -m backtesting.evaluation --config experiments/configurations/replication.json --snapshot-start 2016-01-01 --snapshot-end 2026-01-01 --calendar experiments/inputs/XNYS_sessions.csv
python -m backtesting.evaluation --symbols AAPL NVDA MSFT SPY QQQ --snapshot-start 2016-01-01 --snapshot-end 2026-01-01 --calendar experiments/inputs/XNYS_sessions.csv
TEST_AAPL=1 python -m unittest -v backtesting.test_strategy backtesting.test_forecasting backtesting.test_risk_management
python -m experiments.report
```

The report generator summarizes this fixed study. Its interpretations and historical comparisons refer to the supplied runs. Use the evaluation exports directly for new configurations.

Copy the panel JSON to change symbols, dates, strategy IDs, starting capital, model specifications, horizon, trading costs or risk limits. Use a distinct output directory for new studies. End dates are exclusive. A step spanning the test interval gives one fixed-origin evaluation. Shorter steps refit on expanding history with a rolling validation period. For custom inputs, supply `--prices` with Date and adjusted OHLCV, sufficient pre-training history and an appropriate calendar. The Python entry point `backtesting.evaluation.evaluate(prices, config)` returns JSON-compatible data. S01 is retained as a comparator.

Each instrument directory contains the complete result JSON plus separate market, forecast, training, strategy, ledger, cost, control and period CSVs. Forecast rows distinguish decision, execution and target dates. The ledger records opening orders, protective fills, rejected signals, cash, shares and net wealth. The original notebook arithmetic is isolated in `notebook_reproduction`. Replaying a legacy file does not overwrite the archived baseline.
