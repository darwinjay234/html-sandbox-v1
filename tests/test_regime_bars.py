from datetime import date

import pandas as pd

from signals.bars import completed_5m_buckets, merge_bars, resample
from signals.regime import daily_regime, trend_switch_states
from tests.conftest import et


def test_trend_switch_hysteresis():
    closes = pd.Series([101.0, 103, 99, 97, 101, 103])
    states = trend_switch_states(closes, pd.Series([100.0] * 6), band_pct=2.0)
    assert states == [False, True, True, False, False, True]


def test_daily_regime_excludes_todays_partial_bar():
    days = pd.bdate_range("2026-11-02", "2026-11-27")
    ts = [int(pd.Timestamp(f"{d.date()} 14:30", tz="UTC").timestamp()) for d in days]
    close = [100.0 + 5 * i for i in range(len(days))]
    close[-1] = 1.0                                     # today's in-progress bar collapses
    daily = pd.DataFrame({"ts": ts, "close": close})
    regime = daily_regime(daily, date(2026, 11, 27), period=5, band_pct=2.0)
    assert regime.on is True
    assert regime.close == close[-2]
    assert regime.sma == sum(close[-6:-1]) / 5
    assert regime.pct > 0
    assert daily_regime(daily, date(2026, 11, 28), period=5).on is False   # including the collapse -> OFF


def one_minute(start: int, count: int) -> pd.DataFrame:
    rows = [{"ts": start + 60 * i, "open": 100 + i, "high": 101 + i, "low": 99 + i, "close": 100.5 + i,
             "volume": 10.0} for i in range(count)]
    return pd.DataFrame(rows)


def test_5m_alignment_and_aggregation():
    bars = one_minute(et("2026-11-25", "09:31"), 14)      # 09:31 .. 09:44
    five = resample(bars, 5)
    assert five["ts"].tolist() == [et("2026-11-25", t) for t in ("09:30", "09:35", "09:40")]
    first = five.iloc[0]
    assert (first.open, first.high, first.low, first.close, first.volume) == (100, 104, 99, 103.5, 40)


def test_5m_completeness_uses_data_time():
    bars = one_minute(et("2026-11-25", "09:30"), 15)
    last = et("2026-11-25", "09:40")
    assert completed_5m_buckets(bars, et("2026-11-25", "09:45") - 1)["ts"].max() < last
    assert completed_5m_buckets(bars, et("2026-11-25", "09:45"))["ts"].max() == last


def test_hourly_offset():
    bars = one_minute(et("2026-11-25", "09:30"), 61)      # 09:30 .. 10:30
    hourly = resample(bars, 60, offset_min=30)
    assert hourly["ts"].tolist() == [et("2026-11-25", "09:30"), et("2026-11-25", "10:30")]
    assert hourly["volume"].tolist() == [600, 10]
    gold = resample(one_minute(et("2026-11-25", "08:20"), 60), 60, offset_min=20)
    assert gold["ts"].tolist() == [et("2026-11-25", "08:20")]


def test_merge_bars_replaces_duplicates():
    old = one_minute(0, 3)
    new = one_minute(120, 2).assign(close=1.0)
    merged = merge_bars(old, new)
    assert merged["ts"].tolist() == [0, 60, 120, 180]
    assert merged["close"].tolist()[2:] == [1.0, 1.0]
