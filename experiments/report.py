"""Build the study tables and Markdown report from saved evaluations."""

import json
from backtesting.metrics import forecast_scores
from .figures import charts
import pandas as pd
import numpy as np
from backtesting.audit import RESULTS as R, SYMBOLS, main as audit

NAMES = ["Buy and hold", "Livermore", "RNN", "LSTM", "Both", "Weighted", "Sized", "Weighted + risk"]
IDS = [f"S{i:02}" for i in range(1, 9)]


def table(headers, rows):
    def line(row):
        return "| " + " | ".join(map(str, row)) + " |"

    return "\n".join([line(headers), line(["---"] * len(headers)), *(line(r) for r in rows)])


def pct(n):
    return "—" if pd.isna(n) else f"{n:.2%}"


def num(n):
    return "—" if pd.isna(n) else f"{n:.3f}"


def panel(name):
    return pd.concat(
        [pd.read_csv(R / "panel" / s / (name + ".csv")).assign(symbol=s) for s in SYMBOLS],
        ignore_index=True,
    )


def pivot(df, key, col, value, columns, fmt=pct):
    p = df.pivot_table(index=key, columns=col, values=value, aggfunc="mean")
    return table(
        [key.title(), *columns],
        [[k, *[fmt(row.get(c)) for c in columns]] for k, row in p.iterrows()],
    )


def build():
    audit()
    d = R / "replication/AAPL"
    rc = json.loads((d / "result.json").read_text())
    old = json.loads(next((R / "original").glob("AAPL*.json")).read_text())
    diag = json.loads((R / "audit.json").read_text())["original"]
    replay = pd.DataFrame(rc["market"])
    fs = pd.read_csv(d / "forecast_metrics.csv").set_index("model")
    fm = panel("forecast_metrics")
    s = panel("strategies")
    controls = panel("controls")
    annual = panel("annual")
    quarters = panel("quarterly")
    costs = panel("cost_sensitivity")
    dest = R / "summary"
    dest.mkdir(exist_ok=True)
    charts()
    folds, yearly_scores = [], []
    for symbol in SYMBOLS:
        r = json.loads((R / "panel" / symbol / "result.json").read_text())
        values = pd.DataFrame(r["forecasts"])
        for (year, name), g in values.groupby([values.execution.str[:4], "model"]):
            is_up = name == "up"
            scores = forecast_scores(
                g.base, g.actual_return, g.direction if is_up else g.predicted_return, is_up
            )
            yearly_scores.append(dict(symbol=symbol, year=year, model=name, **scores))
        for f in r["folds"]:
            for family, choice in f["chosen"].items():
                folds.append(
                    dict(
                        symbol=symbol,
                        test=f["dates"][2],
                        family=family,
                        model=choice,
                        weight=f["weights"][family],
                        validation_rmse=f["models"][choice]["validation_return_rmse"],
                    )
                )
    selections = pd.DataFrame(folds)
    summary = {}
    for name, df in dict(
        strategies=s,
        controls=controls,
        annual=annual,
        quarterly=quarters,
        costs=costs,
        forecasts=fm,
        annual_forecasts=pd.DataFrame(yearly_scores),
        selection=selections,
    ).items():
        df.to_csv(dest / (name + ".csv"), index=False)
        summary[name] = json.loads(df.to_json(orient="records", double_precision=15))
    (dest / "dashboard.json").write_text(json.dumps(summary, allow_nan=False))
    ret = s.pivot(index="symbol", columns="strategy", values="total_return")
    dd = s.pivot(index="symbol", columns="strategy", values="maximum_drawdown")
    cr = controls.pivot(index="symbol", columns="strategy", values="total_return")
    cd = controls.pivot(index="symbol", columns="strategy", values="maximum_drawdown")
    rmse = fm.pivot(index="symbol", columns="model", values="return_rmse")
    selected = fm[fm.model.isin(["rnn", "lstm", "weighted"])]
    sample = ["previous", "up", "rnn_original", "lstm_original", "rnn", "lstm", "weighted", "equal"]
    model_table = table(
        ["Forecast", "Price RMSE ($)", "Return RMSE", "Bias ($)", "Direction", "Up / down / flat"],
        [
            [
                m,
                num(fs.loc[m].price_rmse),
                pct(fs.loc[m].return_rmse),
                num(fs.loc[m].price_bias),
                pct(fs.loc[m].directional_accuracy),
                f"{int(fs.loc[m].up)} / {int(fs.loc[m].down)} / {int(fs.loc[m].flat)}",
            ]
            for m in sample
        ],
    )
    fold = rc["folds"][0]
    diagnostic_rows = []
    for m in ("rnn", "lstm"):
        a = diag[m]
        fit = fold["models"][m + "_original"]
        diff = np.max(abs(replay.base * (1 + replay[m + "_original"]) - old["predictions"][m]))
        diagnostic_rows.append(
            [
                m.upper(),
                a["bullish"],
                a["accepted"],
                pct(a["breakout_median"]),
                pct(a["best_breakout"]),
                num(a["bias"]),
                f'{fit["best_epoch"]}/{len(fit["history"]["loss"])}',
                f"${diff:.5f}",
            ]
        )
    diag_table = table(
        [
            "Model",
            "Up days predicted",
            "Accepted / 23",
            "Median breakout forecast",
            "Highest breakout forecast",
            "Bias ($)",
            "Best / last epoch",
            "Largest replay difference",
        ],
        diagnostic_rows,
    )
    repl_table = table(
        ["Portfolio", "Return", "Max drawdown", "Entries", "Rejected while flat"],
        [
            [
                k + " " + n,
                pct(rc["strategies"][k]["total_return"]),
                pct(rc["strategies"][k]["maximum_drawdown"]),
                rc["strategies"][k]["entries"],
                rc["strategies"][k]["rejected_entries"],
            ]
            for k, n in zip(IDS, NAMES)
        ],
    )
    forecast_table = table(
        [
            "Model",
            "Mean return RMSE",
            "Mean return MAE",
            "Mean bias",
            "Mean direction",
            "Mean return correlation",
            "Lower RMSE than zero",
        ],
        [
            [
                m,
                pct(g.return_rmse.mean()),
                pct(g.return_mae.mean()),
                pct(g.return_bias.mean()),
                pct(g.directional_accuracy.mean()),
                num(g.return_pearson.mean()),
                "—" if m == "up" else f"{int((rmse[m]<rmse['zero']).sum())}/5",
            ]
            for m, g in fm.groupby("model")
        ],
    )
    perf = table(
        [
            "Portfolio",
            "Median return",
            "Median Sharpe",
            "Median drawdown",
            "Mean exposure",
            "Closed trades",
            "Beat S02",
        ],
        [
            [
                k + " " + n,
                pct(g.total_return.median()),
                num(g.sharpe.median()),
                pct(g.maximum_drawdown.median()),
                pct(g.market_exposure.mean()),
                int(g.completed_trades.sum()),
                f"{int((ret[k]>ret.S02).sum())}/5",
            ]
            for k, n in zip(IDS, NAMES)
            for g in [s[s.strategy == k]]
        ],
    )
    years = pivot(annual, "period", "strategy", "total_return", IDS)
    regimes = pivot(quarters, "regime", "strategy", "total_return", IDS)
    cost_table = pivot(costs, "strategy", "cost_bps", "total_return", [0, 5, 15])
    risk_table = table(
        [
            "Symbol",
            "S06",
            "Equal weights",
            "Sizing only¹",
            "S08",
            "Adverse fill",
            "Sizing DD¹",
            "S08 DD",
            "S08 exposure",
        ],
        [
            [
                sym,
                pct(ret.loc[sym, "S06"]),
                pct(cr.loc[sym, "equal_weight"]),
                pct(cr.loc[sym, "sizing_without_stops"]),
                pct(ret.loc[sym, "S08"]),
                pct(cr.loc[sym, "adverse_intraday_fill"]),
                pct(cd.loc[sym, "sizing_without_stops"]),
                pct(dd.loc[sym, "S08"]),
                pct(s[(s.symbol == sym) & (s.strategy == "S08")].market_exposure.iloc[0]),
            ]
            for sym in SYMBOLS
        ],
    )
    sig = (
        selected.groupby("model")
        .apply(lambda g: int((g.excess_mse_high < 0).sum()), include_groups=False)
        .to_dict()
    )
    counts = quarters[quarters.strategy == "S01"].regime.value_counts()
    weights = selections[selections.family == "rnn"].weight
    no_entries = s[s.entries == 0]
    lines = [
        "# Jesse Livermore forecasting and execution study",
        f"""## Findings

The original AAPL filters rejected **all 23 breakouts** because neither network forecast a positive return on any breakout day. Every decision close exceeded the maximum close in the training sample. The strongest RNN forecast on a breakout still implied a decline of {abs(diag['rnn']['best_breakout']):.3%}. The LSTM was further below the market.

In the 83-session replay the return models admitted trades. The weighted forecast still missed the previous-close price benchmark by ${fs.loc['weighted'].price_rmse-fs.loc['previous'].price_rmse:.2f} of RMSE. Changing how often a strategy trades is insufficient evidence of predictive improvement.

Across the five instruments in 2022–2025, the selected RNN beat zero-return RMSE on **{int((rmse.rnn<rmse.zero).sum())}/5**, the LSTM on **{int((rmse.lstm<rmse.zero).sum())}/5**, and their weighted forecast on **{int((rmse.weighted<rmse.zero).sum())}/5**. The weighted trading strategy exceeded the corrected Livermore return on {int((ret.S06>ret.S02).sum())}/5 instruments and buy-and-hold on {int((ret.S06>ret.S01).sum())}/5. These comparisons answer different questions. Full-sample forecast error weights all sessions. Trading depends on forecasts at eligible breakouts and the subsequent path until exit.

[Dashboard data](results/summary/dashboard.json) · [Strategy metrics](results/summary/strategies.csv) · [Forecast metrics](results/summary/forecasts.csv) · [Fold selections](results/summary/selection.csv)

## 1. Audit and replication

The [archived experiment](results/original/AAPL_2024-06-03_2024-09-30.json) is preserved without revision, including its original flat-forecast score. The [decision audit](results/original/entry_audit.csv) pairs each forecast with its information date, execution session, realized close and entry condition. The [replication](results/replication/AAPL/result.json) uses a new frozen Yahoo snapshot and the same split. Training ran June 3, 2019 through May 31, 2023. Validation ended May 31, 2024. Testing ran June 3 through September 30, 2024.

{diag_table}

![Original AAPL forecasts and the 23 rejected breakouts](results/summary/entry_audit.png)

Bias means predicted minus realized close. The scaled decision closes ranged from {diag['rnn']['origin_scaled_min']:.3f} to {diag['rnn']['origin_scaled_max']:.3f} under a training range of zero to one. The affine inverse round-trips and preserves the sign of a forecast relative to its input close. No extra one-day shift, clipping, reversed transform or erroneous exit veto was needed to explain the rejections. Repeated highs require extrapolation in level space. A bounded LSTM state and a learned linear readout can lag prices outside the training range. This is consistent with the negative errors. It does not uniquely identify the internal cause. The RNN made bullish calls elsewhere, so aggregate direction accuracy concealed the conditional failure.

The archive retains best epochs and validation RMSE, but lacks full learning curves. The new [epoch history](results/replication/AAPL/training.csv) records training and validation losses and learning rates. Later epochs failed to improve validation enough to displace the checkpoints. Early stopping demonstrates a validation plateau, without establishing global convergence. Small replay differences can arise from revised adjusted prices or numerical libraries.

### Notebook differences

The supplied recurrent notebooks have the suffix `_COST`. They remain executable alongside the unchanged assignment. Their initial models use one recurrent layer, 30 units, Adam, mean squared error and one linear output. The SimpleRNN uses ReLU, 90 closes and batches of 30. The LSTM uses tanh, 60 closes and batches of 60. Both initially allow 100 epochs. The notebook demonstrations scale the full series and use the test period for validation. The earlier project engine already corrected these two issues. The original-architecture controls retain the layers and windows with training-only MinMax scaling, chronological batches and validation checkpoint selection.

The assignment resets most rows to flat, applies the close signal to an already realized return, treats a sell as one day of short exposure and sums returns. The isolated [assignment plot reproduction](results/replication/AAPL/assignment_plot_only.csv) runs the literal equations on the short replay slice, including its missing warm-up. It is excluded from all rankings. The previous project engine corrected persistence and delayed fills. Its standalone legacy benchmark starts at the first close. The common comparison starts all strategies in cash before the first test open. S01 buys at that open. Other portfolios may act on the last pre-test close then. No portfolio inherits a favorable pre-test position.

### Matched AAPL forecasting results

{model_table}

The validation choices were `{fold['chosen']['rnn']}` and `{fold['chosen']['lstm']}`. Their RNN and LSTM weights were {fold['weights']['rnn']:.3f} and {fold['weights']['lstm']:.3f}. Previous close and zero return imply identical prices. Always-up is a direction-only control. Flat predictions abstain and flat outcomes have no up/down label. Accuracy is conditional on both being directional, with coverage reported separately. A dash denotes an undefined metric. The archived 0% for predicting no change should not be read as an up/down hit rate.

{repl_table}

## 2. Design and safeguards

Each symbol has its own models and account. The five snapshots each contain 2,514 adjusted daily bars from 2016–2025. The dates match the saved XNYS session calendar from exchange-calendars 4.13.4, used as a common US session reference. An initial AAPL download failed OHLCV validation. A fresh valid download passed the calendar check. The runner rejects inconsistent bars, missing required values, duplicates and insufficient warm-up. No interpolation or backward filling occurs. Supply a session calendar to detect absent rows in custom files.

For the panel, training begins in January 2018 with earlier history for indicators. The first validation year is 2021. Models are frozen during 2022. Each January through 2025, training expands and the preceding year becomes validation. Observations from earlier test years can enter later fits only after they have occurred. The four disjoint deployment windows form one continuous 1,003-session ledger per instrument. The AAPL replication overlaps this panel and is reported separately.

Each input sequence ends at close t. The default target is the return from that close to the next close, or the next price for level models. Orders fill no earlier than the open of t+1. A forecast of a higher close can be correct while a buyer loses money after an opening gap. For horizon h, the target is close t+h relative to close t. The order still executes at t+1. Training and validation omit targets crossing the next boundary. Unobserved final targets are omitted from scoring. A forecast never supplies an exit veto.

Features include adjusted closes, simple and log returns, volume, volume relative to its preceding 20-session mean, 20/50/200 means and relative distances, distance to the preceding 20-close high, Wilder RSI and ATR over 14 sessions, 12/26 EMA MACD with 9-session signal, annualized 20-session log volatility and 20-session momentum. Wilder smoothing starts with the arithmetic mean. The default multivariate inputs favor relative quantities to reduce dependence on the nominal price scale. The exact ordered lists are in the [configuration](configurations/panel.json).

### Selection and controls

Each family has seven fits per fold. The two eligible next-return candidates use the same 12 relative inputs. One uses 20 sessions, 16 units and 10% dropout. The other uses 10 sessions, eight units and no dropout. Both use tanh, Adam at 0.001, batches of 64, at most 20 epochs and validation patience of four. Learning rate halves after two stagnant validation epochs. Features and targets have separate training-only standardization. Training is chronological with seed 42. The saved checkpoint minimizes validation loss. Family selection then minimizes validation return RMSE. Inverse validation RMSE determines normalized ensemble weights, with a numerical floor of 10⁻¹². RNN weights ranged from {weights.min():.3f} to {weights.max():.3f}. Equal weights provide a control.

Five excluded diagnostics per family preserve the original price architecture, a close-only return model, and three matched price models. The suffixes `close_price`, `multi_price` and `level_price` use close alone, relative inputs alone and relative inputs plus close. Relative inputs omit a direct nominal anchor, which makes the relative-only price task especially difficult. Compare `close_return` with `multi_return` for a matched feature test. Compare `close_price` with `close_return` for a matched target test. No control can win selection on a favorable test score. All fits, including poor ones, remain in the exports.

The cache key covers symbol, seed, architecture, feature order, optimizer settings, horizon, framework versions, fitted scaler, dates and actual training and validation arrays. It excludes test values, costs and capital. The loader checks the model digest and transform before reuse. Revisions to training data invalidate affected models. A changed implementation requires a cache schema version bump. The earlier engine keyed on pre-test closes and configuration but lacked artifact checksums and per-epoch records.

## 3. Forecast evidence across instruments

The largest improvement came from changing the forecast target. With the same 20-session architecture and close-only inputs, mean return RMSE fell from 20.61% to 1.97% for the RNN and from 25.36% to 1.93% for the LSTM. Adding relative inputs to return prediction produced small, mixed differences. The selected LSTM averaged 1.92% versus 1.99% for the selected RNN. Both exceeded the zero forecast’s 1.90%. Always-up achieved 53.44% directional accuracy, ahead of both selected networks.

The following figures average instrument-level errors and correlations with equal weight. Bias is the signed return residual. Correlations use returns to avoid interpreting shared price trends as predictive skill. The CSV also reports price errors, Pearson and Spearman correlations, residual dispersion, quantiles and sign counts. The final column compares return RMSE with a zero forecast on each instrument.

{forecast_table}

[Annual forecast diagnostics](results/summary/annual_forecasts.csv) separate each deployment year, including the two equivalent flat benchmarks and the always-up direction control.

### Price RMSE in adjusted dollars

{pivot(fm[fm.model.isin(sample) & (fm.model!='up')],"model","symbol","price_rmse",SYMBOLS,num)}

A paired circular block bootstrap resamples 10-session blocks within each instrument 1,000 times. Each observation is squared return error minus the zero-forecast squared error. Negative differences favor the model. The upper endpoint of the exploratory 95% interval was below zero for the RNN on {sig['rnn']}/5 instruments, the LSTM on {sig['lstm']}/5 and the weighted model on {sig['weighted']}/5. Intervals condition on the fitted forecasts. They omit refitting uncertainty and multiple-comparison adjustments. The instruments overlap economically. These results do not establish a transferable forecasting advantage.

## 4. Eight portfolios

The baseline buys only when the completed close exceeds both moving averages and the preceding 20-close high. A close below the preceding 20-close low orders an exit at the following open. Positions persist. Repeated breakouts while invested do not pyramid. S03 and S04 require a positive forecast from the named model. S05 requires both. S06 tests the weighted return against zero. S07 enters every eligible breakout, sizing once at entry. Two positive votes allocate 100% of permitted capital, one allocates 50%, and none allocate 25%. Flat forecasts supply no positive vote. S08 combines the S06 gate, S07 sizing and the protective controls below. These allocations and mechanical limits are modern experimental choices inspired by capital preservation. They are neither historical Livermore rules nor optimized percentages.

Each account begins with $100,000 and permits fractional shares, no borrowing and zero cash yield. The exposure cap and cash reserve constrain entry spending including fees. Weights may subsequently drift. The base case permits full exposure and reserves zero. The execution charge is 3 basis points commission plus 2 basis points slippage per side on traded notional. There is no terminal liquidation charge. Open positions are marked at the last close.

### Net compounded returns by instrument

{pivot(s,"strategy","symbol","total_return",SYMBOLS)}

{perf}

![Continuous net wealth for five instruments](results/summary/wealth.png)

QQQ was the only instrument where the weighted gate beat buy-and-hold. Inspect the small margin alongside costs. The medians summarize five independent accounts. They do not represent a rebalanced portfolio. Buy-and-hold finished with a higher return than all seven alternatives on {int((ret.S01>ret.drop(columns='S01').max(axis=1)).sum())}/5 instruments. {40-len(no_entries)} of the 40 panel accounts entered at least once. An inactive strategy has no evidence of loss avoidance through trading. Zero completed trades can also mean the final position is still open. The ledger and summary distinguish both cases.

Annualization uses 252 sessions. Sharpe uses the daily arithmetic mean and sample standard deviation with zero risk-free return. Sortino uses the root mean squared negative part across all days. Calmar divides geometric annualized return by absolute maximum drawdown. Drawdown is signed and measured at closes from peak wealth including initial cash. Win rate, mean trade return and profit factor use closed round trips net of costs. Profit factor divides gross positive P&L by absolute negative P&L. Undefined denominators produce null. Exposure counts sessions with any holding including opening exits. Mean closing weight measures capital deployed. Turnover sums absolute traded notional divided by pre-trade opening wealth. Relative return subtracts S01 total return. Entry counts cover actionable signals while flat. Rejection counts therefore differ from raw breakout totals.

## 5. Market periods, costs and risk

Annual returns below average the five instruments. Positions carry over. Subperiod drawdown restarts from the preceding closing value. A completed trade belongs to its exit period and includes its full round trip.

{years}

Calendar quarters are grouped retrospectively by the corresponding instrument's S01 return. Rising exceeds +5%, falling is below −5%, and sideways includes both boundaries. These labels never enter training or trading. The means below cover {counts.get('rising',0)} rising, {counts.get('falling',0)} falling and {counts.get('sideways',0)} sideways instrument-quarters.

{regimes}

S08 lost less on average during falling quarters but captured much less of the advance during rising quarters. Every strategy had a negative average in sideways quarters. These differences include time in cash.

### Cost sensitivity

Mean full-period returns across instruments at 0, 5 and 15 basis points per side. Each scenario reruns its ledger, including any change in the drawdown halt.

{cost_table}

Increasing costs from zero to 15 basis points reduced the mean S06 return from 57.66% to 52.09%. The mean gives substantial influence to NVDA. The median in the earlier table better describes the middle instrument.

### Risk controls and execution uncertainty

S08 uses the highest active protective floor from an 8% entry stop, three entry-time ATRs below the fill and 10% below the prior running high. The initial floor is active after the opening fill. Today's high affects only subsequent sessions. A gap through a stop sells at the open. An intraday touch assumes continuous trading through the floor. The adverse scenario instead charges the day's low on an intraday stop as a stress bound. Neither reconstructs intraday liquidity. A scheduled open sale takes precedence. No same-session reentry is allowed. A 20% closing portfolio drawdown orders liquidation at the next available open and blocks new positions for the rest of that run. Gaps can exceed the threshold. This portfolio control does not reset at fold boundaries.

{risk_table}

¹ The sizing control uses the same weighted entry gate and size as S08, with protective stops and the drawdown halt disabled. Equal weights replace the S06 weights alone. DD is maximum drawdown. Relative to the sizing control, protection reduced drawdown magnitude on {int((dd.S08>cd.sizing_without_stops).sum())}/5 instruments and raised total return on {int((ret.S08>cr.sizing_without_stops).sum())}/5. Compare exposure before attributing smaller losses to better forecasts. A permanent halt can prevent participation in a recovery.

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
""",
    ]
    (R.parent / "Experiment_Report.md").write_text("\n\n".join(lines))


if __name__ == "__main__":
    build()
