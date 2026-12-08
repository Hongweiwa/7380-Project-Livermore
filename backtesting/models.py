"""Causal supervised windows, checkpointed Keras fits and validation-only selection."""

from dataclasses import asdict
import hashlib
import json
import os
from pathlib import Path
import tempfile
import numpy as np
import pandas as pd
from .experiment_config import Model, Experiment
from .forecasting import DEFAULT_CACHE

CACHE = DEFAULT_CACHE.parent / "research"


def design(x: pd.DataFrame, m: Model, dates: tuple, horizon: int) -> dict:
    """Index by execution day e. Inputs end at e-1 and labels are at e+h-1."""
    a, b, c, d = [x.index.searchsorted(pd.Timestamp(t)) for t in dates]
    w = m.window
    # Purge observations whose target crosses the next partition.
    train = np.arange(a + w, b - horizon + 1)
    val = np.arange(b, c - horizon + 1)
    test = np.arange(c, d)
    if min(len(train), len(val), len(test)) < 1:
        raise ValueError(f"Empty partition or insufficient history for {m.name}")
    if set(m.features) - set(x.columns):
        raise ValueError("Unknown input feature")
    values = x[list(m.features)].to_numpy(float)
    close = x.close.to_numpy(float)
    if not np.isfinite(values[a : d - 1]).all():
        raise ValueError("Missing input or insufficient indicator warm-up before training")
    target = np.full(len(x), np.nan)
    target[1 : len(x) - horizon + 1] = close[horizon:]
    base = np.roll(close, 1)
    if m.target == "return":
        target = target / base - 1
    # The notebook scales the close input and output together. Enhanced transforms
    # use separate training feature and target moments, including no validation values.
    if m.notebook:
        loc = values[a:b].min(axis=0)
        scale = values[a:b].max(axis=0) - loc
        scale[scale == 0] = 1
        center, spread = float(loc[0]), float(scale[0])
    else:
        raw = values[a : train[-1]]
        loc, scale = raw.mean(axis=0), raw.std(axis=0)
        scale[scale == 0] = 1
        center, spread = float(target[train].mean()), float(target[train].std()) or 1.0
    scaler = dict(location=loc.tolist(), scale=scale.tolist(), center=center, spread=spread)
    seq = np.lib.stride_tricks.sliding_window_view((values - loc) / scale, w, axis=0).transpose(
        0, 2, 1
    )
    data = dict(scaler=scaler)
    for name, ids in (("train", train), ("validation", val), ("test", test)):
        data[name] = dict(x=seq[ids - w].astype("float32"), base=base[ids], dates=x.index[ids])
        if name != "test":
            data[name]["y"] = ((target[ids] - center) / spread).astype("float32")
            data[name]["actual"] = close[ids + horizon - 1] / base[ids] - 1
            data[name]["last_target"] = x.index[ids[-1] + horizon - 1].date().isoformat()
    return data


def key_for(data: dict, settings: dict) -> str:
    h = hashlib.sha256(json.dumps([settings, data["scaler"]], sort_keys=True).encode())
    for part in ("train", "validation"):
        group = data[part]
        h.update(group["dates"].strftime("%Y%m%d").str.cat().encode())
        h.update(group["last_target"].encode())
        for field in ("x", "y", "actual", "base"):
            h.update(np.ascontiguousarray(group[field]).tobytes())
    return h.hexdigest()


def network(tf, m: Model):
    k = tf.keras
    model = k.Sequential([k.Input(shape=(m.window, len(m.features)))])
    cell = k.layers.SimpleRNN if m.family == "rnn" else k.layers.LSTM
    for i in range(m.layers):
        model.add(cell(m.units, activation=m.activation, return_sequences=i < m.layers - 1))
        if m.dropout:
            model.add(k.layers.Dropout(m.dropout))
    model.add(k.layers.Dense(1, activation="linear"))
    model.compile(optimizer=k.optimizers.Adam(learning_rate=m.learning_rate), loss="mse")
    return model


def infer(model, group: dict, scaler: dict, target: str) -> np.ndarray:
    x = group["x"]
    out = np.concatenate(
        [model(x[i : i + 256], training=False).numpy().ravel() for i in range(0, len(x), 256)]
    ).astype(float)
    out = out * scaler["spread"] + scaler["center"]
    result = out / group["base"] - 1 if target == "price" else out
    if not np.isfinite(result).all():
        raise ValueError("Non-finite prediction")
    return result


def fit(data: dict, m: Model, cfg: Experiment, cache: Path = CACHE):
    import tensorflow as tf

    k = tf.keras
    k.backend.clear_session()
    tf.config.experimental.enable_op_determinism()
    k.utils.set_random_seed(cfg.seed)
    settings = dict(
        version=1,
        symbol=cfg.symbol,
        model=asdict(m),
        seed=cfg.seed,
        horizon=cfg.horizon,
        tf=tf.__version__,
        keras=k.__version__,
    )
    key = key_for(data, settings)
    folder = Path(cache) / key
    hit = folder.is_dir()
    if not hit:
        folder.parent.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryDirectory(dir=folder.parent) as tmp:
            stage = Path(tmp) / "run"
            stage.mkdir()
            model = network(tf, m)
            callbacks = [
                k.callbacks.ModelCheckpoint(
                    str(stage / "best.keras"), monitor="val_loss", save_best_only=True
                ),
                k.callbacks.EarlyStopping(monitor="val_loss", patience=m.patience),
            ]
            if not m.notebook:
                callbacks.append(
                    k.callbacks.ReduceLROnPlateau(
                        monitor="val_loss",
                        factor=0.5,
                        patience=max(1, m.patience // 2),
                        min_delta=0,
                    )
                )
            train, val = data["train"], data["validation"]
            hist = model.fit(
                train["x"],
                train["y"],
                shuffle=False,
                epochs=m.epochs,
                batch_size=m.batch,
                validation_data=(val["x"], val["y"]),
                callbacks=callbacks,
                verbose=0,
            ).history
            meta = dict(
                settings=settings,
                key=key,
                history=hist,
                scaler=data["scaler"],
                best_epoch=int(np.argmin(hist["val_loss"])) + 1,
                checksum=hashlib.sha256((stage / "best.keras").read_bytes()).hexdigest(),
            )
            (stage / "meta.json").write_text(json.dumps(meta, allow_nan=False))
            try:
                os.rename(stage, folder)
            except OSError:
                if not folder.is_dir():
                    raise
    meta = json.loads((folder / "meta.json").read_text())
    if (
        meta["key"] != key
        or meta["scaler"] != data["scaler"]
        or hashlib.sha256((folder / "best.keras").read_bytes()).hexdigest() != meta["checksum"]
    ):
        raise ValueError(f"Invalid model cache {folder}")
    model = k.models.load_model(folder / "best.keras", compile=False)
    val = data["validation"]
    pred = infer(model, val, meta["scaler"], m.target)
    error = float(np.sqrt(np.mean((pred - val["actual"]) ** 2)))
    for name in ("train", "validation"):
        g = data[name]
        meta[name] = dict(
            n=len(g["dates"]),
            first_execution=str(g["dates"][0].date()),
            last_execution=str(g["dates"][-1].date()),
            last_target=g["last_target"],
        )
    return model, dict(meta, validation_return_rmse=error, cache_hit=hit)


def select(models: tuple, scores: dict) -> tuple:
    chosen = {
        f: min(
            (m.name for m in models if m.family == f and m.eligible), key=lambda n: (scores[n], n)
        )
        for f in ("rnn", "lstm")
    }
    inverse = {f: 1 / max(scores[n], 1e-12) for f, n in chosen.items()}
    return chosen, {f: v / sum(inverse.values()) for f, v in inverse.items()}


def run_fold(x: pd.DataFrame, cfg: Experiment, dates: tuple, cache: Path = CACHE) -> tuple:
    """Freeze model choice and weights before any test prediction is evaluated."""
    info, fitted, tests = {}, {}, {}
    for m in cfg.models:
        data = design(x, m, dates, cfg.horizon)
        fitted[m.name], info[m.name] = fit(data, m, cfg, cache)
        tests[m.name] = data["test"]
    chosen, weights = select(cfg.models, {n: v["validation_return_rmse"] for n, v in info.items()})
    out = pd.DataFrame(index=tests[chosen["rnn"]]["dates"])
    for m in cfg.models:
        out[m.name] = infer(fitted[m.name], tests[m.name], info[m.name]["scaler"], m.target)
    for family, name in chosen.items():
        out[family] = out[name]
    out["weighted"] = sum(out[f] * v for f, v in weights.items())
    out["equal"] = (out.rnn + out.lstm) / 2
    return out, dict(dates=dates, chosen=chosen, weights=weights, models=info)
