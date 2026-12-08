"""Fixed-origin, one-session-ahead forecasts from the two COST notebooks.

Only pre-backtest observations enter fitting or epoch selection. Each test window
ends at the preceding close and can include earlier realized test observations.
The frozen networks never consume a test target during training or validation.
"""
import hashlib
import json
import os
import tempfile
from pathlib import Path

import numpy as np
import pandas as pd

CONFIG = {
    "rnn": dict(window=90, units=30, activation="relu", batch=30),
    "lstm": dict(window=60, units=30, activation="tanh", batch=60),
}
DEFAULT_CACHE = Path.home() / ".cache" / "livermore" / "forecasts"


def windows(values, window):
    """Row i predicts values[i + window] from the preceding window observations."""
    seq = np.lib.stride_tricks.sliding_window_view(np.asarray(values, dtype=float), window + 1)
    return seq[:, :-1, None], seq[:, -1]


def split_bounds(n_history, validation_fraction):
    if not 0 < validation_fraction < 1:
        raise ValueError("validation_fraction must be between zero and one")
    cut = int(n_history * (1 - validation_fraction))
    if cut <= max(c["window"] for c in CONFIG.values()) or cut >= n_history:
        raise ValueError("Insufficient pre-test data for training and validation")
    return cut


def build_model(tf, name):
    cfg = CONFIG[name]
    layer = tf.keras.layers.SimpleRNN if name == "rnn" else tf.keras.layers.LSTM
    model = tf.keras.Sequential([
        tf.keras.Input(shape=(cfg["window"], 1)),
        layer(cfg["units"], activation=cfg["activation"]),
        tf.keras.layers.Dense(1, activation="linear"),
    ])
    model.compile(loss="mean_squared_error", optimizer="adam")
    return model


def cache_key(history, settings):
    # Include validation observations (they select weights), never the test horizon.
    h = hashlib.sha256(json.dumps(settings, sort_keys=True).encode())
    h.update(history.index.strftime("%Y-%m-%d").str.cat(sep=",").encode())
    h.update(history.to_numpy(dtype="<f8").tobytes())
    return h.hexdigest()


def scaled_windows(close, window, scaler):
    return windows(close.to_numpy() * scaler["scale"] + scaler["offset"], window)


def fit_or_load(tf, name, history, cut, settings, cache_dir):
    from sklearn.preprocessing import MinMaxScaler

    cfg = CONFIG[name]
    key = cache_key(history, dict(settings, architecture=cfg, name=name, cut=cut,
                                  tensorflow=tf.__version__, version=1))
    root = Path(cache_dir).expanduser()
    folder = root / key
    if folder.is_dir():
        meta = json.loads((folder / "metadata.json").read_text())
        return tf.keras.models.load_model(folder / "model.keras", compile=False), meta, True

    tf.keras.utils.set_random_seed(settings["seed"])
    fitted = MinMaxScaler().fit(history.iloc[:cut].to_numpy().reshape(-1, 1))
    # These two affine parameters fully specify the univariate transform and inverse.
    scaler = dict(scale=float(fitted.scale_[0]), offset=float(fitted.min_[0]))
    x, y = scaled_windows(history, cfg["window"], scaler)
    stop = cut - cfg["window"]
    model = build_model(tf, name)
    early = tf.keras.callbacks.EarlyStopping(monitor="val_loss", patience=5,
                                             restore_best_weights=True)
    run = model.fit(x[:stop], y[:stop], validation_data=(x[stop:], y[stop:]),
                    epochs=settings["epochs"], batch_size=cfg["batch"], shuffle=False,
                    callbacks=[early], verbose=0)
    losses = np.asarray(run.history["val_loss"])
    if not np.isfinite(losses).all():
        raise ValueError(f"{name} training produced non-finite validation loss")
    meta = dict(cache_key=key, scaler=scaler, architecture=cfg, training_targets=stop,
                validation_targets=len(y)-stop, epochs_run=len(losses),
                best_epoch=int(losses.argmin()+1),
                validation_rmse=float(np.sqrt(losses.min()) / scaler["scale"]))
    root.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=root) as tmp:
        stage = Path(tmp) / "artifact"
        stage.mkdir()
        model.save(stage / "model.keras")
        (stage / "metadata.json").write_text(json.dumps(meta, allow_nan=False))
        try:
            os.rename(stage, folder)
        except OSError:
            if not folder.is_dir():
                raise
    return model, meta, False


def forecast(close, start, symbol, *, epochs=100, validation_fraction=.2, seed=42,
             cache_dir=DEFAULT_CACHE):
    """Return predictions indexed by target session, plus split and cache provenance."""
    if not isinstance(epochs, int) or epochs < 1:
        raise ValueError("epochs must be a positive integer")
    history = close.loc[close.index < start]
    n = len(history)
    cut = split_bounds(n, validation_fraction)
    if n == len(close):
        raise ValueError("No out-of-sample sessions")
    import tensorflow as tf

    tf.config.experimental.enable_op_determinism()
    settings = dict(symbol=symbol, epochs=epochs, seed=seed)
    dates = close.index.strftime("%Y-%m-%d")
    info = dict(train=[dates[0], dates[cut-1]], validation=[dates[cut], dates[n-1]],
                test=[dates[n], dates[-1]], seed=seed, max_epochs=epochs, models={})
    predicted = pd.DataFrame({"naive": close.shift().iloc[n:]})
    for name, cfg in CONFIG.items():
        model, meta, cached = fit_or_load(tf, name, history, cut, settings, cache_dir)
        scaler = meta["scaler"]
        w = cfg["window"]
        x, _ = scaled_windows(close.iloc[n-w:], w, scaler)
        values = np.concatenate([model(x[i:i+256], training=False).numpy().reshape(-1)
                                 for i in range(0, len(x), 256)]).astype(float)
        predicted[name] = (values - scaler["offset"]) / scaler["scale"]
        info["models"][name] = dict(meta, cache_hit=cached)
    if not np.isfinite(predicted.to_numpy()).all():
        raise ValueError("Non-finite forecast")
    return predicted, info


def forecast_metrics(actual, previous, prediction):
    """Flat forecasts abstain. A flat realized move has no up/down label."""
    actual, previous, prediction = map(np.asarray, (actual, previous, prediction))
    error = prediction - actual
    valid = (prediction != previous) & (actual != previous)
    correct = np.sign(prediction - previous) == np.sign(actual - previous)
    return dict(rmse=float(np.sqrt(np.mean(error**2))),
                directional_accuracy=float(correct[valid].mean()) if valid.any() else None,
                directional_coverage=float(valid.mean()))
