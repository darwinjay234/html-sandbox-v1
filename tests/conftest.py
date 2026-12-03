"""Shared fixtures: config, Yahoo payload loaders, and fake source / clock / notifier / news (no network)."""

from __future__ import annotations

import copy
import json
from datetime import date
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

from signals.config import load_config
from signals.sessions import et_date, et_epoch
from signals.sources import BarBatch, closed_1m_bars

FIXTURES = Path(__file__).parent / "fixtures"
BASE_CFG = load_config("config.yaml")


def chart(name: str) -> dict:
    return json.loads((FIXTURES / name).read_text(encoding="utf-8"))["chart"]["result"][0]


def fixture_bars(name: str) -> pd.DataFrame:
    """Closed 1m bars of a recorded payload (applies the closed-bar rule with the payload's data time)."""
    result = chart(name)
    return closed_1m_bars(result["timestamp"], result["indicators"]["quote"][0], result["meta"]["regularMarketTime"])


def et(day: str, hhmm: str) -> int:
    return et_epoch(date.fromisoformat(day), hhmm)


def rising_daily(end_day: str, n: int = 300, start: float = 400.0, step: float = 1.0) -> pd.DataFrame:
    """Synthetic completed daily bars (14:30 UTC stamps) ending the day before end_day; regime ends ON."""
    days = pd.bdate_range(end=pd.Timestamp(end_day) - pd.Timedelta(days=1), periods=n)
    ts = np.array([int(pd.Timestamp(d.date().isoformat() + " 14:30", tz="UTC").timestamp()) for d in days])
    close = start + step * np.arange(n)
    return pd.DataFrame({"ts": ts, "open": close, "high": close + 1, "low": close - 1, "close": close,
                         "volume": 1e6})


@pytest.fixture
def cfg():
    return copy.deepcopy(BASE_CFG)


class FakeClock:
    def __init__(self, t: float) -> None:
        self.t = float(t)

    def __call__(self) -> float:
        return self.t


class FakeNotifier:
    def __init__(self) -> None:
        self.alerts: list[str] = []
        self.logs: list[str] = []

    def alert(self, text: str) -> bool:
        self.alerts.append(text)
        return True

    def log(self, text: str) -> bool:
        self.logs.append(text)
        return True


class FakeSource:
    """Serves recorded 1m bars as if live: data_time = clock - lag, only bars closed by then."""

    name = "yahoo"

    def __init__(self, bars: dict[str, pd.DataFrame], daily: dict[str, pd.DataFrame], clock: FakeClock,
                 lag_s: float = 2, fx: float = 58.0) -> None:
        self.all_bars, self.daily, self.clock, self.lag_s, self.fx = bars, daily, clock, lag_s, fx
        self.fail: set[str] = set()
        self.calls: list[tuple] = []

    def fetch_1m(self, symbol: str, start: int | None, end: int | None = None) -> BarBatch:
        self.calls.append((symbol, start))
        if symbol in self.fail:
            raise RuntimeError(f"simulated outage for {symbol}")
        data_time = int(self.clock() - self.lag_s)
        bars = self.all_bars[symbol]
        # Like Yahoo range=5d: whole days, so the history start does not depend on the minute of the call.
        lo = et_epoch(et_date(data_time - 5 * 86400), "00:00") if start is None else start
        rows = bars.loc[(bars["ts"] >= lo) & (bars["ts"] <= data_time)]
        quote = {column: rows[column].tolist() for column in ["open", "high", "low", "close", "volume"]}
        return BarBatch(closed_1m_bars(rows["ts"].tolist(), quote, data_time), data_time, self.name)

    def fetch_daily(self, symbol: str, range_: str) -> pd.DataFrame:
        if symbol in ("PHP=X",):
            return pd.DataFrame({"ts": [int(self.clock()) - 86400], "open": [self.fx], "high": [self.fx],
                                 "low": [self.fx], "close": [self.fx], "volume": [0.0]})
        return self.daily[symbol]


class FakeBackup(FakeSource):
    """Twelve Data stand-in for FallbackSource tests."""

    name = "twelvedata"


class FakeVenue:
    """Coins.ph stand-in: book = last GC=F fixture close at/before the clock x fx x (1 + basis), +- half spread."""

    name, label = "coins_ph", "Coins.ph"

    def __init__(self, bars: pd.DataFrame, clock: FakeClock, fx: float = 58.0, basis: float = -0.009,
                 spread_bps: float = 20.0) -> None:
        self.bars, self.clock, self.fx, self.basis, self.spread_bps = bars, clock, fx, basis, spread_bps
        self.fail = False
        self.calls = 0
        self.last_status = 200

    def book(self, symbol: str) -> tuple[float, float]:
        self.calls += 1
        if self.fail:
            raise RuntimeError("simulated Coins.ph outage")
        close = float(self.bars.loc[self.bars["ts"] <= self.clock(), "close"].iloc[-1])
        mid = close * self.fx * (1 + self.basis)
        half = mid * self.spread_bps / 2e4
        return mid - half, mid + half


class FakeNews:
    """ForexFactory stand-in: week() returns the given calendar rows (or raises if fail is set)."""

    label = "ForexFactory"

    def __init__(self, rows: list[dict]) -> None:
        self.rows = rows
        self.fail = False
        self.last_status = 200

    def week(self) -> list[dict]:
        if self.fail:
            raise RuntimeError("simulated ForexFactory outage")
        return self.rows
