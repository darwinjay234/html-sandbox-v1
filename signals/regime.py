"""Daily SMA200 trend switch with a hysteresis band (ported from project miranda)."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import date
from math import isfinite

import pandas as pd

from signals.indicators import et_day_and_minute, sma


@dataclass(frozen=True)
class Regime:
    on: bool
    close: float
    sma: float
    pct: float          # close vs SMA in percent


def trend_switch_states(closes: pd.Series, sma_values: pd.Series, band_pct: float) -> list[bool]:
    """Per-bar switch state: ON above SMA*(1+band), OFF below SMA*(1-band), else keep; starts OFF."""
    band = band_pct / 100
    state = False
    states = []
    for close, average in zip(closes.to_numpy(dtype=float), sma_values.to_numpy(dtype=float)):
        if isfinite(close) and isfinite(average):
            if close > average * (1 + band):
                state = True
            elif close < average * (1 - band):
                state = False
        states.append(state)
    return states


def daily_regime(daily: pd.DataFrame, today_et: date, period: int = 200, band_pct: float = 2.0) -> Regime:
    """Regime after the last completed daily bar (bars dated today or later in New York are dropped)."""
    off = Regime(False, float("nan"), float("nan"), float("nan"))
    if daily is None or daily.empty:
        return off
    days, _ = et_day_and_minute(daily["ts"])
    done = daily.loc[days < today_et]
    if done.empty:
        return off
    closes = done["close"].astype(float).reset_index(drop=True)
    averages = sma(closes, period)
    on = trend_switch_states(closes, averages, band_pct)[-1]
    close, average = float(closes.iloc[-1]), float(averages.iloc[-1])
    pct = (close / average - 1) * 100 if isfinite(average) and average > 0 else float("nan")
    return Regime(on, close, average, pct)
