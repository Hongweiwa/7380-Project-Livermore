"""Recreate the report charts from the saved numerical results."""

from pathlib import Path
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter
import matplotlib.dates as mdates
import pandas as pd

ROOT = Path(__file__).resolve().parent / "results"
COLORS = ["#17365d", "#69737d", "#147f78", "#c27314", "#8757a5"]


def style(ax):
    ax.grid(axis="y", color="#e2e6ea", lw=0.7)
    ax.spines[["top", "right", "left"]].set_visible(False)
    ax.spines["bottom"].set_color("#aeb9c3")
    ax.tick_params(length=0, pad=6, labelsize=9)
    ax.set_axisbelow(True)


def charts():
    folder = ROOT / "summary"
    folder.mkdir(exist_ok=True)
    data = pd.read_csv(ROOT / "original/entry_audit.csv", parse_dates=["execution"])
    dates = data.execution
    fig, (a, b) = plt.subplots(
        2,
        1,
        figsize=(10, 6),
        sharex=True,
        layout="constrained",
        gridspec_kw={"height_ratios": [1.5, 1]},
    )
    fig.suptitle(
        "AAPL   /   Why the original entry filters stayed in cash", fontsize=16, weight="bold"
    )
    for col, label, color in [
        ("actual", "Actual close", COLORS[0]),
        ("rnn_forecast", "RNN", COLORS[2]),
        ("lstm_forecast", "LSTM", COLORS[3]),
    ]:
        a.plot(dates, data[col], label=label, color=color, lw=1.8)
    a.legend(ncol=3, frameon=False, loc="upper left")
    a.set_ylabel("Adjusted USD")
    b.axhline(0, color=COLORS[0], lw=1.1)
    mask = data.breakout
    for col, color, marker in [("rnn_return", COLORS[2], "o"), ("lstm_return", COLORS[3], "^")]:
        b.scatter(dates[mask], data.loc[mask, col], color=color, marker=marker, s=28)
    b.yaxis.set_major_formatter(PercentFormatter(1, decimals=0))
    b.set_ylabel("Predicted return")
    b.set_title(
        "Only breakout sessions are marked. Entry required a forecast above zero.",
        loc="left",
        fontsize=10,
    )
    b.xaxis.set_major_formatter(mdates.DateFormatter("%b %d"))
    b.set_xlabel("Target trading session in 2024")
    for ax in (a, b):
        style(ax)
    fig.savefig(folder / "entry_audit.png", dpi=160)
    plt.close(fig)

    fig, axes = plt.subplots(3, 2, figsize=(11, 9), layout="constrained")
    fig.suptitle("Net growth of $100 by instrument   /   2022–2025", fontsize=16, weight="bold")
    labels = [
        "S01   Buy and hold",
        "S02   Livermore",
        "S06   Weighted ensemble",
        "S08   Weighted with risk limits",
    ]
    for ax, symbol in zip(axes.flat, ["AAPL", "NVDA", "MSFT", "SPY", "QQQ"]):
        x = pd.read_csv(ROOT / "panel" / symbol / "ledger.csv", parse_dates=["date"])
        for label, color in zip(labels, COLORS):
            g = x[x.strategy == label[:3]]
            ax.plot(g.date, g.equity / 1000, label=label, color=color, lw=1.45)
        ax.axhline(100, lw=0.7, color="#778899", ls=":")
        ax.xaxis.set_major_locator(mdates.YearLocator())
        ax.xaxis.set_major_formatter(mdates.DateFormatter("%Y"))
        ax.set_title(symbol, loc="left", weight="bold")
        style(ax)
    key = axes[-1, -1]
    key.axis("off")
    key.legend(
        *axes[0, 0].get_legend_handles_labels(), loc="upper left", frameon=False, fontsize=12
    )
    key.text(
        0.02,
        0.22,
        "Each panel has its own vertical scale.\nThe dotted line marks starting wealth.\nFlat segments can reflect time in cash.",
        transform=key.transAxes,
        fontsize=10,
    )
    fig.savefig(folder / "wealth.png", dpi=160)
    plt.close(fig)
