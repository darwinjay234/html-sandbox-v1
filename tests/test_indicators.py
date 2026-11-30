import math

import numpy as np
import pandas as pd
import pytest

from signals.indicators import atr_wilder, ema, macd, rsi_wilder, rvol_tod, session_vwap, sma
from tests.conftest import et


def test_ema_hand_values():
    out = ema(pd.Series([1.0, 2, 3, 4, 5]), 3)       # alpha = 0.5, seeded with the first value
    assert math.isnan(out[0]) and math.isnan(out[1])
    assert out[2:].tolist() == pytest.approx([2.25, 3.125, 4.0625])
    assert sma(pd.Series([1.0, 2, 3, 4]), 2).tolist()[1:] == [1.5, 2.5, 3.5]


def test_rsi_edges():
    assert rsi_wilder(pd.Series(np.arange(1.0, 30.0)), 14).iloc[-1] == 100.0
    assert rsi_wilder(pd.Series([5.0] * 30), 14).iloc[-1] == 50.0
    assert rsi_wilder(pd.Series(np.arange(30.0, 1.0, -1)), 14).iloc[-1] == pytest.approx(0.0)
    assert rsi_wilder(pd.Series(np.arange(1.0, 30.0)), 14)[:14].isna().all()


def test_macd_histogram_is_line_minus_signal():
    close = pd.Series(100 + np.sin(np.arange(80) / 5) * 3)
    out = macd(close, 12, 26, 9)
    valid = out.dropna()
    assert len(valid) == 80 - 25 - 8
    assert (valid["hist"] - (valid["macd"] - valid["signal"])).abs().max() < 1e-12
    flat = macd(pd.Series([50.0] * 60)).dropna()
    assert flat["hist"].abs().max() < 1e-12


def test_atr_true_range_resets_after_gap():
    bars = pd.DataFrame({"ts": [0, 60, 60 + 31 * 60], "high": [10.0, 11.0, 21.0], "low": [9.0, 10.0, 20.0],
                         "close": [9.5, 10.5, 20.5]})
    atr = atr_wilder(bars, period=1, gap_reset_min=30)  # alpha = 1 -> ATR equals true range
    assert atr.tolist() == [1.0, 1.5, 1.0]               # bar 2: |11 - 9.5| = 1.5; bar 3 gap -> H - L only
    no_gap = atr_wilder(bars.assign(ts=[0, 60, 120]), period=1)
    assert no_gap.iloc[-1] == pytest.approx(21.0 - 10.5)


def test_session_vwap_resets_at_anchor_and_handles_zero_volume():
    bars = pd.DataFrame({"ts": [0, 60, 120, 180], "high": [50.0, 11, 13, 12], "low": [50.0, 9, 11, 12],
                         "close": [50.0, 10, 12, 12], "volume": [1000.0, 1, 3, 0]})
    assert session_vwap(bars, anchor=60, end=240) == pytest.approx((10 * 1 + 12 * 3) / 4)
    zero = bars.assign(volume=0.0)
    assert session_vwap(zero, anchor=60, end=240) == pytest.approx((10 + 12 + 12) / 3)
    assert math.isnan(session_vwap(bars, anchor=600, end=900))


def five_minute_history(volumes: list[float]) -> pd.DataFrame:
    days = ["2026-11-18", "2026-11-19", "2026-11-20", "2026-11-23", "2026-11-24", "2026-11-25"][-len(volumes):]
    rows = []
    for day, volume in zip(days, volumes):
        rows.append({"ts": et(day, "10:00"), "volume": volume})
        rows.append({"ts": et(day, "10:05"), "volume": 999.0})
    return pd.DataFrame(rows)


def test_rvol_time_of_day():
    bars = five_minute_history([100, 100, 200, 100, 100, 300])
    assert rvol_tod(bars, et("2026-11-25", "10:00"), sessions=5) == pytest.approx(300 / 120)


def test_rvol_is_nan_with_fewer_than_three_prior_sessions():
    bars = five_minute_history([100, 100, 300])
    assert math.isnan(rvol_tod(bars, et("2026-11-25", "10:00"), sessions=5, min_sessions=3))
