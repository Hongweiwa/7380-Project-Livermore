"""Long-only, fractional-share ledger. The overlays are modern experiments.

Close decisions fill at the next adjusted open. A protective sell stop is live
immediately after entry. Later trailing levels use only completed session highs.
Gaps below the active stop fill at the open. A touch inside the daily range uses
the stop under continuous trading, or the low in the adverse-fill sensitivity.
Only one protective order exists (the highest applicable floor). Costs are cash
charges against traded notional. No reentry on an exit bar or forced terminal sale.
"""

import numpy as np
import pandas as pd
from .experiment_config import Risk, IDS


def allocation(strategy: str, rnn: float, lstm: float, weighted: float, risk: Risk) -> tuple:
    if strategy not in IDS:
        raise ValueError("Unknown strategy")
    votes = int(rnn > 0) + int(lstm > 0)
    gate = {
        "S03": rnn > 0,
        "S04": lstm > 0,
        "S05": votes == 2,
        "S06": weighted > 0,
        "S08": weighted > 0,
    }.get(strategy, True)
    if not gate:
        return (
            0.0,
            {
                "S03": "rnn_nonpositive",
                "S04": "lstm_nonpositive",
                "S05": "no_unanimity" if votes else "both_nonpositive",
                "S06": "ensemble_nonpositive",
                "S08": "ensemble_nonpositive",
            }[strategy],
        )
    size = risk.sizes[votes] if strategy in ("S07", "S08") else 1.0
    return entry_budget(risk, size)


def entry_budget(risk: Risk, size: float) -> tuple:
    weight = min(risk.exposure, 1 - risk.reserve) * size
    return weight, "" if weight else "zero_allocation"


def stop_level(entry: float, peak: float, atr: float, risk: Risk) -> tuple:
    levels = [(0.0, "")]
    if risk.fixed is not None:
        levels.append((entry * (1 - risk.fixed), "fixed"))
    if risk.atr is not None:
        levels.append((entry - risk.atr * atr, "atr"))
    if risk.trailing is not None:
        levels.append((peak * (1 - risk.trailing), "trailing"))
    return max(levels, key=lambda p: p[0])


def simulate(
    frame: pd.DataFrame, strategy: str, risk: Risk, capital: float, adverse_fill: bool = False
) -> pd.DataFrame:
    """Rows contain prior-close features/forecasts and current execution OHLC."""
    if frame.empty or not frame.index.is_monotonic_increasing or not frame.index.is_unique:
        raise ValueError("Require ordered, unique trading sessions")
    if strategy not in IDS or not 0 < capital < np.inf:
        raise ValueError("Invalid strategy or capital")
    required = ["Open", "High", "Low", "Close", "atr", "entry", "exit"]
    # The benchmark and breakout rule are independent of neural forecasts.
    baseline = strategy in ("S01", "S02")
    if not baseline:
        required.extend(["rnn", "lstm", "weighted"])
    if not np.isfinite(frame[required].to_numpy(float)).all() or frame[required].isna().any().any():
        raise ValueError("Invalid decision or bar")
    protected = strategy == "S08"
    rate = (risk.fee_bps + risk.slippage_bps) / 10000
    cash = prior = highwater = float(capital)
    shares = basis = entry = peak = atr = 0.0
    halted = False
    rows = []
    for i, row in enumerate(frame.itertuples()):
        opening = row.Open
        starting_shares = shares
        opening_value = cash + shares * opening
        breakout = i == 0 if strategy == "S01" else bool(row.entry)
        exit_rule = strategy != "S01" and bool(row.exit)
        candidate = breakout and not shares and not exit_rule
        reject = reason = ""
        buy = sell = turnover = weight = level = 0.0
        pnl = trade_return = np.nan
        entered = exited = False
        if shares and (halted or exit_rule):
            sell = opening
            reason = "drawdown" if halted else "livermore"
        elif candidate:
            if halted:
                reject = "drawdown_halt"
            elif baseline:
                weight, reject = entry_budget(risk, 1.0)
            else:
                weight, reject = allocation(strategy, row.rnn, row.lstm, row.weighted, risk)
            if weight:
                buy = entry = peak = opening
                atr = row.atr
                basis = cash * weight
                turnover = basis / (1 + rate)
                shares = turnover / buy
                cash -= basis
                entered = True
        open_order = int(entered) - int(bool(sell))
        if protected and shares:
            level, kind = stop_level(entry, peak, atr, risk)
            if not sell and level > 0 and row.Low <= level:
                gap = opening <= level
                sell = opening if gap else row.Low if adverse_fill else level
                reason = kind + ("_gap" if gap else "_touch")
        if sell:
            proceeds = shares * sell
            turnover += proceeds
            cash += proceeds * (1 - rate)
            pnl = proceeds * (1 - rate) - basis
            trade_return = pnl / basis
            shares = 0.0
            exited = True
        if shares:
            peak = max(peak, row.High)
        wealth = cash + shares * row.Close
        highwater = max(highwater, wealth)
        dd = wealth / highwater - 1
        if protected and risk.drawdown is not None and dd <= -risk.drawdown:
            halted = True  # first possible liquidation is the following open
        rows.append(
            dict(
                date=row.Index,
                open_signal=open_order,
                entered=entered,
                exited=exited,
                entry_signal=bool(candidate),
                rejection=reject,
                exit_reason=reason,
                entry_price=buy or np.nan,
                exit_price=sell or np.nan,
                stop=level or np.nan,
                allocation=weight,
                shares=shares,
                cash=cash,
                equity=wealth,
                drawdown=dd,
                daily_return=wealth / prior - 1,
                cumulative_return=wealth / capital - 1,
                exposed=bool(starting_shares or entered),
                close_weight=shares * row.Close / wealth,
                turnover=turnover / opening_value,
                fees=turnover * risk.fee_bps / 10000,
                slippage=turnover * risk.slippage_bps / 10000,
                trade_pnl=pnl,
                trade_return=trade_return,
                halted=halted,
            )
        )
        prior = wealth
    return pd.DataFrame(rows).set_index("date")
