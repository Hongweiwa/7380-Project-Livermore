"""Frozen research specifications. All date intervals have exclusive upper bounds."""

from dataclasses import dataclass, field
import math
import re
import pandas as pd

RELATIVE = (
    "ret",
    "relative_volume",
    "distance20",
    "distance50",
    "distance200",
    "breakout",
    "rsi",
    "macd_rel",
    "macd_hist_rel",
    "atr_rel",
    "volatility",
    "momentum",
)
IDS = tuple(f"S{i:02d}" for i in range(1, 9))


@dataclass(frozen=True)
class Model:
    name: str
    family: str
    target: str = "return"
    features: tuple = RELATIVE
    window: int = 20
    units: int = 16
    layers: int = 1
    dropout: float = 0.1
    learning_rate: float = 0.001
    batch: int = 64
    epochs: int = 20
    patience: int = 4
    activation: str = "tanh"
    notebook: bool = False
    eligible: bool = True

    def __post_init__(self):
        object.__setattr__(self, "features", tuple(self.features))
        if (
            not re.fullmatch("[a-z][a-z0-9_]*", self.name)
            or self.family not in ("rnn", "lstm")
            or self.target not in ("price", "return")
            or not self.features
            or len(set(self.features)) != len(self.features)
            or self.activation not in ("relu", "tanh")
            or not 0 <= self.dropout < 1
            or not 0 < self.learning_rate <= 1
            or any(
                type(v) is not int or v < 1
                for v in (
                    self.window,
                    self.units,
                    self.layers,
                    self.batch,
                    self.epochs,
                    self.patience,
                )
            )
        ):
            raise ValueError("Invalid model configuration")
        if self.notebook and (self.features != ("close",) or self.target != "price"):
            raise ValueError("Notebook scaling requires univariate prices")


def candidates() -> tuple:
    from .forecasting import CONFIG

    models = []
    for f, base in CONFIG.items():
        models.extend(
            [
                Model(
                    f + "_original",
                    f,
                    "price",
                    ("close",),
                    **base,
                    epochs=100,
                    patience=5,
                    dropout=0,
                    notebook=True,
                    eligible=False,
                ),
                Model(f + "_close_return", f, features=("close",), eligible=False),
                Model(f + "_multi_price", f, "price", eligible=False),
                Model(
                    f + "_level_price", f, "price", features=("close",) + RELATIVE, eligible=False
                ),
                Model(f + "_close_price", f, "price", features=("close",), eligible=False),
                Model(f + "_multi_return", f),
                Model(f + "_short_return", f, window=10, units=8, dropout=0),
            ]
        )
    return tuple(models)


@dataclass(frozen=True)
class Risk:
    exposure: float = 1.0
    reserve: float = 0.0
    sizes: tuple = (0.25, 0.5, 1.0)
    fixed: float | None = 0.08
    atr: float | None = 3.0
    trailing: float | None = 0.10
    drawdown: float | None = 0.20
    fee_bps: float = 3.0
    slippage_bps: float = 2.0

    def __post_init__(self):
        object.__setattr__(self, "sizes", tuple(self.sizes))
        if (
            len(self.sizes) != 3
            or any(not 0 <= v <= 1 for v in (*self.sizes, self.reserve, self.exposure))
            or any(
                x is not None and not 0 < x < 1 for x in (self.fixed, self.trailing, self.drawdown)
            )
            or self.atr is not None
            and not 0 < self.atr < math.inf
            or min(self.fee_bps, self.slippage_bps) < 0
            or not 0 <= self.fee_bps + self.slippage_bps < 10000
        ):
            raise ValueError("Invalid risk settings")


@dataclass(frozen=True)
class Experiment:
    symbol: str
    train: str
    validation: str
    test: str
    end: str
    horizon: int = 1
    seed: int = 42
    capital: float = 100000.0
    strategies: tuple = IDS
    models: tuple = field(default_factory=candidates)
    risk: Risk = field(default_factory=Risk)
    step_months: int = 12
    validation_months: int = 12
    costs: tuple = (0.0, 5.0, 15.0)

    def __post_init__(self):
        dates = [pd.Timestamp(d) for d in (self.train, self.validation, self.test, self.end)]
        if (
            not re.fullmatch(r"[A-Z0-9.^=-]+", self.symbol)
            or not all(a < b for a, b in zip(dates, dates[1:]))
            or not 0 < self.capital < math.inf
            or type(self.seed) is not int
            or not 0 <= self.seed < 2**31
            or any(
                type(n) is not int or n < 1
                for n in (self.horizon, self.step_months, self.validation_months)
            )
            or not self.strategies
            or set(self.strategies) - set(IDS)
            or len(set(self.strategies)) != len(self.strategies)
            or any(not 0 <= c < 10000 for c in self.costs)
        ):
            raise ValueError("Invalid dates, symbol, strategies, capital, costs or horizon")
        names = [m.name for m in self.models]
        if (
            len(set(names)) != len(names)
            or set(names) & {"rnn", "lstm", "weighted", "equal", "previous", "zero", "up"}
            or any(
                not any(m.eligible and m.family == f for m in self.models) for f in ("rnn", "lstm")
            )
        ):
            raise ValueError("Supply unique candidates and an eligible model for each family")

    @classmethod
    def read(cls, data: dict):
        args = dict(data)
        if "models" in args:
            args["models"] = tuple(Model(**m) for m in args["models"])
        args["risk"] = Risk(**args.get("risk", {}))
        return cls(**args)

    def folds(self):
        start, end = pd.Timestamp(self.test), pd.Timestamp(self.end)
        while start < end:
            val = (
                pd.Timestamp(self.validation)
                if start == pd.Timestamp(self.test)
                else start - pd.DateOffset(months=self.validation_months)
            )
            stop = min(end, start + pd.DateOffset(months=self.step_months))
            if not pd.Timestamp(self.train) < val < start:
                raise ValueError("Invalid walk-forward validation period")
            yield tuple(d.date().isoformat() for d in (pd.Timestamp(self.train), val, start, stop))
            start = stop
