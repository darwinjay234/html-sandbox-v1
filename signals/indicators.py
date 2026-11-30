"""Indicator math on plain pandas Series/DataFrames; warm-up values are NaN."""

from __future__ import annotations

import numpy as np
import pandas as pd

from signals.sessions import ET


def sma(series: pd.Series, period: int) -> pd.Series:
    return series.astype(float).rolling(window=period, min_periods=period).mean()


def ema(series: pd.Series, span: int) -> pd.Series:
    return series.astype(float).ewm(span=span, adjust=False, min_periods=span).mean()


def rsi_wilder(close: pd.Series, period: int = 14) -> pd.Series:
    """Wilder RSI; 100 when there are only gains, 50 when flat."""
    delta = close.astype(float).diff()
    avg_gain = delta.clip(lower=0).ewm(alpha=1 / period, adjust=False, min_periods=period).mean()
    avg_loss = (-delta.clip(upper=0)).ewm(alpha=1 / period, adjust=False, min_periods=period).mean()
    rsi = 100 - 100 / (1 + avg_gain / avg_loss.mask(avg_loss == 0))
    rsi = rsi.mask((avg_loss == 0) & (avg_gain > 0), 100.0)
    return rsi.mask((avg_loss == 0) & (avg_gain == 0), 50.0)


def macd(close: pd.Series, fast: int = 12, slow: int = 26, signal: int = 9) -> pd.DataFrame:
    line = ema(close, fast) - ema(close, slow)
    sig = line.ewm(span=signal, adjust=False, min_periods=signal).mean()
    return pd.DataFrame({"macd": line, "signal": sig, "hist": line - sig})


def atr_wilder(bars: pd.DataFrame, period: int = 14, gap_reset_min: float = 30) -> pd.Series:
    """Wilder ATR; true range is high - low on the first bar and after a gap > gap_reset_min (session breaks)."""
    high, low, close = (bars[column].astype(float) for column in ("high", "low", "close"))
    prev_close = close.shift(1)
    true_range = pd.concat([high - low, (high - prev_close).abs(), (low - prev_close).abs()], axis=1).max(axis=1)
    gap = bars["ts"].diff() > gap_reset_min * 60
    true_range = true_range.where(~gap & prev_close.notna(), high - low)
    return true_range.ewm(alpha=1 / period, adjust=False, min_periods=period).mean()


def session_vwap(bars_1m: pd.DataFrame, anchor: int, end: int) -> float:
    """VWAP of 1m bars with anchor <= ts < end; typical price (H+L+C)/3; mean TP if volume sums to 0."""
    rows = bars_1m.loc[(bars_1m["ts"] >= anchor) & (bars_1m["ts"] < end)]
    if rows.empty:
        return float("nan")
    tp = (rows["high"] + rows["low"] + rows["close"]) / 3
    volume = rows["volume"].sum()
    return float((tp * rows["volume"]).sum() / volume) if volume > 0 else float(tp.mean())


def et_day_and_minute(ts: pd.Series) -> tuple[np.ndarray, np.ndarray]:
    """ET calendar date and minute-of-day for epoch-second timestamps (labels only, no alignment math)."""
    local = pd.to_datetime(ts.to_numpy(dtype="int64"), unit="s", utc=True).tz_convert(ET)
    return np.asarray(local.date), np.asarray(local.hour * 60 + local.minute)


def rvol_tod(bars_5m: pd.DataFrame, bar_ts: int, sessions: int = 5, min_sessions: int = 3) -> float:
    """5m volume at bar_ts / mean 5m volume at the same ET time of day over the previous `sessions` days."""
    days, minutes = et_day_and_minute(bars_5m["ts"])
    current = bars_5m["ts"].to_numpy() == bar_ts
    if not current.any():
        return float("nan")
    day, minute = days[current][0], minutes[current][0]
    prior = (minutes == minute) & (days < day)
    history = bars_5m.loc[prior, "volume"].tail(sessions)
    if len(history) < min_sessions or history.mean() <= 0:
        return float("nan")
    return float(bars_5m.loc[current, "volume"].iloc[0] / history.mean())
