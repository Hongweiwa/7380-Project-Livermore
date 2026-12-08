"""All returns are decimals. Undefined ratios are None (JSON null)."""

import numpy as np
import pandas as pd


def ratio(a: float, b: float):
    return float(a / b) if np.isfinite(b) and b > 0 else None


def portfolio(log: pd.DataFrame, initial: float, benchmark: float) -> dict:
    r = log.daily_return.to_numpy()
    wealth = float(log.equity.iloc[-1])
    total = wealth / initial - 1
    annual = (wealth / initial) ** (252 / len(r)) - 1
    vol = float(np.std(r, ddof=1) * np.sqrt(252)) if len(r) > 1 else None
    downside = np.sqrt(np.mean(np.minimum(r, 0) ** 2) * 252)
    dd = float(log.drawdown.min())
    pnl = log.trade_pnl.dropna()
    rejects = {str(k): int(v) for k, v in log.rejection[log.rejection != ""].value_counts().items()}
    exits = {
        str(k): int(v) for k, v in log.exit_reason[log.exit_reason != ""].value_counts().items()
    }
    no_trade = None
    if not len(pnl):
        if log.entered.any():
            no_trade = "Open position at end"
        elif log.exposed.any():
            no_trade = "Carried exposure without a completed sale"
        elif rejects:
            no_trade = "All opportunities rejected: " + ", ".join(
                f"{k} ({v})" for k, v in rejects.items()
            )
        else:
            no_trade = "No qualifying entry"
    return dict(
        initial_capital=initial,
        final_value=wealth,
        total_return=total,
        annualized_return=annual,
        annualized_volatility=vol,
        sharpe=ratio(r.mean() * 252, vol or 0),
        sortino=ratio(r.mean() * 252, downside),
        maximum_drawdown=dd,
        calmar=ratio(annual, -dd),
        win_rate=float((pnl > 0).mean()) if len(pnl) else None,
        profit_factor=ratio(pnl[pnl > 0].sum(), -pnl[pnl < 0].sum()),
        average_trade_return=float(log.trade_return.mean()) if len(pnl) else None,
        completed_trades=len(pnl),
        entries=int(log.entered.sum()),
        entry_signals=int(log.entry_signal.sum()),
        rejected_entries=sum(rejects.values()),
        rejections=rejects,
        exits=exits,
        market_exposure=float(log.exposed.mean()),
        average_close_weight=float(log.close_weight.mean()),
        turnover=float(log.turnover.sum()),
        fees=float(log.fees.sum()),
        slippage=float(log.slippage.sum()),
        transaction_costs=float((log.fees + log.slippage).sum()),
        benchmark_relative_return=total - benchmark,
        open_at_end=bool(log.shares.iloc[-1]),
        no_completed_trade_reason=no_trade,
    )


def correlation(a, b, ranked=False):
    if len(a) < 2 or np.ptp(a) == 0 or np.ptp(b) == 0:
        return None
    if ranked:
        a, b = pd.Series(a).rank(), pd.Series(b).rank()
    return float(np.corrcoef(a, b)[0, 1])


def paired_interval(actual, predicted, block=10):
    """Exploratory circular block bootstrap of mean squared return loss minus zero."""
    diff = (predicted - actual) ** 2 - actual**2
    if len(diff) < 2 * block:
        return [None, None]
    rng = np.random.default_rng(42)
    starts = rng.integers(0, len(diff), (1000, int(np.ceil(len(diff) / block))))
    ids = ((starts[:, :, None] + np.arange(block)) % len(diff)).reshape(1000, -1)[:, : len(diff)]
    return np.quantile(diff[ids].mean(axis=1), [0.025, 0.975]).tolist()


def forecast_scores(base, actual, predicted, classification=False, horizon=1) -> dict:
    """Price and return errors are forecast minus actual. Ties are abstentions."""
    b, y, p = (np.asarray(s, dtype=float) for s in (base, actual, predicted))
    if not len(y) or not np.isfinite([b, y, p]).all() or np.any(b <= 0):
        raise ValueError("Invalid evaluation sample")
    active = (p != 0) & (y != 0)
    result = dict(
        n=len(y),
        up=int(sum(p > 0)),
        down=int(sum(p < 0)),
        flat=int(sum(p == 0)),
        actual_up=int(sum(y > 0)),
        actual_down=int(sum(y < 0)),
        actual_flat=int(sum(y == 0)),
        directional_coverage=float(active.mean()),
        directional_accuracy=(
            float((np.sign(y[active]) == np.sign(p[active])).mean()) if active.any() else None
        ),
    )
    if classification:
        return result
    err = p - y
    price_err = b * err
    mse = np.mean(err**2)
    lo, hi = paired_interval(y, p, max(10, horizon))
    result.update(
        price_rmse=float(np.sqrt(np.mean(price_err**2))),
        price_mae=float(abs(price_err).mean()),
        price_bias=float(price_err.mean()),
        return_rmse=float(np.sqrt(mse)),
        return_mae=float(abs(err).mean()),
        return_bias=float(err.mean()),
        return_pearson=correlation(y, p),
        return_spearman=correlation(y, p, True),
        price_pearson=correlation(b * (1 + y), b * (1 + p)),
        price_spearman=correlation(b * (1 + y), b * (1 + p), True),
        residual_sd=float(err.std(ddof=1)) if len(y) > 1 else None,
        residual_p05=float(np.quantile(err, 0.05)),
        residual_median=float(np.median(err)),
        residual_p95=float(np.quantile(err, 0.95)),
        excess_mse=float(mse - np.mean(y * y)),
        excess_mse_low=lo,
        excess_mse_high=hi,
    )
    return result
