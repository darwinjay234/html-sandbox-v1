"""Bar merging and resampling on integer epoch timestamps (bucket = ts - (ts - offset) % size)."""

from __future__ import annotations

import pandas as pd

from signals.sources import BAR_COLUMNS, empty_bars


def merge_bars(old: pd.DataFrame, new: pd.DataFrame) -> pd.DataFrame:
    """Union of two bar frames; a re-fetched bar replaces the older copy."""
    if old is None or old.empty:
        return new.reset_index(drop=True) if new is not None else empty_bars()
    if new is None or new.empty:
        return old
    merged = pd.concat([old, new], ignore_index=True).drop_duplicates("ts", keep="last")
    return merged.sort_values("ts").reset_index(drop=True)


def resample(bars: pd.DataFrame, minutes: int, offset_min: int = 0) -> pd.DataFrame:
    """OHLCV buckets [T, T+size) aligned to epoch + offset; ts = bucket start. Completeness is the caller's job."""
    if bars.empty:
        return empty_bars()
    size, offset = minutes * 60, offset_min * 60
    bucket = bars["ts"] - (bars["ts"] - offset) % size
    grouped = bars.groupby(bucket.rename("bucket"), sort=True)
    out = pd.DataFrame({
        "open": grouped["open"].first(),
        "high": grouped["high"].max(),
        "low": grouped["low"].min(),
        "close": grouped["close"].last(),
        "volume": grouped["volume"].sum(),
    })
    out.insert(0, "ts", out.index.to_numpy(dtype="int64"))
    return out[BAR_COLUMNS].reset_index(drop=True)


def completed_5m_buckets(bars_1m: pd.DataFrame, data_time: int) -> pd.DataFrame:
    """5m bars whose bucket end T+5m <= data_time."""
    five = resample(bars_1m, 5)
    return five.loc[five["ts"] + 300 <= data_time].reset_index(drop=True)
