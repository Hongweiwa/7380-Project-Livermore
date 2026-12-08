"""Out-of-sample forecast comparisons and real checkpoint histories."""

import pandas as pd
import plotly.graph_objects as go
import streamlit as st

from research_ui.common import (
    header,
    badge,
    show_chart,
    comparison,
    MODELS,
    NAVY,
    TEAL,
    GOLD,
    SLATE,
    fmt,
    pct,
    cards,
)
from research_ui.data import select_study


def training(study):
    st.subheader("Training and validation")
    st.write(
        "Each fold fits on earlier sessions, selects a checkpoint on a later validation interval and freezes it for the test interval. The scaler sees only training observations. In a walk-forward run the next fold advances the cutoff. A prior test year can enter a later fit only after it ends."
    )
    if study.folds:
        options = {" to ".join(f["dates"][2:]) + " (end exclusive)": f for f in study.folds}
        fold = options[st.selectbox("Deployment fold", list(options))]
        train, val, test, _ = fold["dates"]
        st.caption(
            f"Training begins {train}   ·   Validation begins {val}   ·   Deployment begins {test}"
        )
        chosen = fold.get("chosen", {})
        weights = fold.get("weights", {})
        names = list(fold.get("models", {}))
        if not names:
            st.info("No saved model checkpoints for this fold.")
            return
        names = list(dict.fromkeys([n for n in chosen.values() if n in names] + names))
        name = st.selectbox(
            "Checkpoint history",
            names,
            format_func=lambda n: n.replace("_", " ")
            + (" · selected" if n in chosen.values() else ""),
        )
        meta = fold["models"][name]
        hist = pd.DataFrame(meta.get("history", {}))
        if "val_loss" in hist:
            hist = hist.rename(columns={"val_loss": "validation_loss"})
        hist["epoch"] = range(1, len(hist) + 1)
        best = meta.get("best_epoch")
        if weights:
            st.caption(
                "Ensemble weights   ·   "
                + "   ·   ".join(f"{k.upper()} {pct(v)}" for k, v in weights.items())
            )
        cards(
            [
                ("Best epoch", best or "—"),
                ("Epochs recorded", len(hist) or "—"),
                ("Validation return RMSE", pct(meta.get("validation_return_rmse"))),
            ]
        )
    elif not study.training.empty:
        data = study.training
        fold = st.selectbox("Deployment fold", list(data.fold.unique()))
        data = data[data.fold == fold]
        name = st.selectbox("Checkpoint history", list(data.model.unique()))
        hist = data[data.model == name]
        best = next(iter(hist.loc[hist.best == True, "epoch"]), None) if "best" in hist else None
    else:
        st.info("No training or validation history was saved for this study.")
        return
    if hist.empty or not {"epoch", "loss", "validation_loss"} <= set(hist):
        st.info("Epoch-level losses are unavailable for this checkpoint.")
        return
    fig = go.Figure()
    for key, label, color in [("loss", "Training", NAVY), ("validation_loss", "Validation", TEAL)]:
        fig.add_scatter(
            x=hist.epoch, y=hist[key], name=label, line_color=color, mode="lines+markers"
        )
    if best:
        fig.add_vline(x=best, line_dash="dot", line_color=GOLD)
    fig.update_xaxes(title="Epoch")
    fig.update_yaxes(title="Mean squared error · scaled target")
    show_chart(fig, key="training", dates=False)
    st.caption(
        "The dotted line marks the selected epoch when available. Scaled losses are comparable within this fit. Use out-of-sample errors to compare different targets."
    )


def predictions(study):
    f = study.market
    options = [k for k in MODELS if k != "up" and (k in f or (k == "previous" and "base" in f))]
    if not {"target", "base", "actual_price", "actual_return"} <= set(f) or not options:
        st.info("Aligned target dates and predictions are unavailable for this study.")
        return
    measure = st.radio("Forecast target", ["Adjusted close", "Return"], horizontal=True)
    models = st.multiselect(
        "Forecast series",
        options,
        default=[m for m in ("rnn", "lstm", "previous") if m in options],
        format_func=MODELS.get,
    )
    y = measure == "Return"
    dates = pd.to_datetime(f.target)
    fig = go.Figure()
    fig.add_scatter(
        x=dates,
        y=f.actual_return if y else f.actual_price,
        name="Actual",
        line=dict(color=NAVY, width=2.4),
    )
    for key in models:
        pred = f[key] if key != "previous" else f.base * 0
        fig.add_scatter(
            x=dates,
            y=pred if y else f.base * (1 + pred),
            name=MODELS[key],
            line=dict(
                width=1.6,
                color={"rnn": TEAL, "lstm": GOLD, "previous": SLATE}.get(key),
                dash="dot" if key == "previous" else "solid",
            ),
        )
    show_chart(fig, key="predictions", axis_format=".1%" if y else ",.2f", height=385)
    st.caption(
        "Points are aligned to the forecast target session. The previous-close benchmark predicts zero return. Zoom by dragging across the chart and double-click to reset."
    )
    if study.scores.empty or "model" not in study.scores:
        st.info("Forecast error metrics were not saved.")
        return
    st.subheader("Out-of-sample accuracy")
    rows = []
    for _, r in study.scores.iterrows():
        if r.model not in MODELS:
            continue
        rows.append(
            {
                "Forecast": MODELS[r.model],
                "Price MAE": fmt(r.get("price_mae"), ".3f"),
                "Price RMSE": fmt(r.get("price_rmse"), ".3f"),
                "Return RMSE": pct(r.get("return_rmse")),
                "Direction": pct(r.get("directional_accuracy")),
                "Coverage": pct(r.get("directional_coverage")),
            }
        )
    st.dataframe(pd.DataFrame(rows), hide_index=True, width="stretch")
    st.caption(
        "Lower MAE and RMSE indicate smaller errors. Direction excludes flat predictions and flat outcomes. Coverage is the fraction scored. A previous-close forecast always abstains. Always-up has no price forecast."
    )
    st.download_button(
        "Download forecast metrics",
        study.scores.to_csv(index=False),
        file_name=f"{study.symbol}_forecasts.csv",
    )


def main():
    header(
        "Forecasts  /  Validation",
        "RNN and LSTM Model Analysis",
        "Compare next-session predictions with realized prices, then check whether confirmation improved the trading outcome.",
    )
    study = select_study("models_study")
    if study is None:
        return
    new = study is st.session_state.get("latest")
    badge(
        "Session result" if new else "Archived study",
        f"{study.symbol}   ·   {study.span}   ·   {study.source}",
    )
    if not {"rnn", "lstm"}.intersection(study.market.columns):
        st.info(
            "This run has no neural forecasts. Choose an archived study or include an AI strategy in a new run."
        )
        return
    a, b, c = st.tabs(["Predictions", "Learning curves", "Trading impact"])
    with a:
        predictions(study)
    with b:
        training(study)
    with c:
        st.subheader("Confirmation versus the baseline")
        st.caption(
            "S01 holds the instrument. S02 follows the breakout rule. S03–S06 filter entries. S07 changes size and S08 adds protective exits. Forecast accuracy and portfolio performance measure different outcomes."
        )
        if {"strategy", "total_return"} <= set(study.summary):
            returns = study.summary.set_index("strategy").total_return
            if "S02" in returns:
                gains = returns.drop(["S01", "S02"], errors="ignore") - returns["S02"]
                if not gains.empty:
                    fig = go.Figure(
                        go.Bar(
                            x=gains.index,
                            y=gains,
                            marker_color=[TEAL if n >= 0 else SLATE for n in gains],
                            hovertemplate="%{y:+.2%}<extra></extra>",
                        )
                    )
                    fig.update_yaxes(title="Net return minus S02")
                    show_chart(fig, key="incremental", axis_format=".0%", dates=False, height=260)
                    st.caption(
                        "Each bar subtracts the S02 net return over the same sessions. A difference of 5% means five percentage points."
                    )
            else:
                st.info("Include S02 in the run for a comparison against the Livermore rule.")
        comparison(study.summary)


if __name__ == "__main__":
    main()
