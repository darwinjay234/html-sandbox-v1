"""Bar sources. Bars are DataFrames [ts, open, high, low, close, volume]; ts = bar start in UTC epoch seconds."""

from __future__ import annotations

import logging
import time
from dataclasses import dataclass
from typing import Protocol

import numpy as np
import pandas as pd
import requests

LOGGER = logging.getLogger(__name__)
BAR_COLUMNS = ["ts", "open", "high", "low", "close", "volume"]
PRICES = ["open", "high", "low", "close"]


class FetchError(RuntimeError):
    """A source could not deliver data (network, HTTP status, schema)."""


@dataclass
class BarBatch:
    bars: pd.DataFrame          # closed bars only, sorted, unique ts
    data_time: int              # source's last trade time (Yahoo meta.regularMarketTime)
    source: str


class BarSource(Protocol):
    name: str

    def fetch_1m(self, symbol: str, start: int | None, end: int | None = None) -> BarBatch: ...

    def fetch_daily(self, symbol: str, range_: str) -> pd.DataFrame: ...


def empty_bars() -> pd.DataFrame:
    return pd.DataFrame({column: pd.Series(dtype="int64" if column == "ts" else "float64") for column in BAR_COLUMNS})


def _frame(raw_ts, quote: dict) -> pd.DataFrame:
    ts = np.asarray(raw_ts, dtype="int64")
    frame = pd.DataFrame({"ts": ts})
    for column in PRICES + ["volume"]:
        values = quote.get(column) or [None] * len(ts)
        frame[column] = pd.to_numeric(pd.Series(values, dtype="object"), errors="coerce").astype("float64")
    return frame


def closed_1m_bars(raw_ts, quote: dict, data_time: int) -> pd.DataFrame:
    """Keep minute-aligned bars that finished by data_time (ts + 60 <= data_time) with a price; NaN volume -> 0."""
    if len(raw_ts) == 0:
        return empty_bars()
    frame = _frame(raw_ts, quote)
    ts = frame["ts"].to_numpy()
    keep = (ts % 60 == 0) & (ts + 60 <= int(data_time)) & frame[PRICES].notna().all(axis=1).to_numpy()
    frame = frame.loc[keep]
    frame["volume"] = frame["volume"].fillna(0.0)
    frame = frame.drop_duplicates("ts", keep="last").sort_values("ts")
    return frame.reset_index(drop=True)


def daily_bars(raw_ts, quote: dict) -> pd.DataFrame:
    """Daily bars as returned (today's partial bar included; regime.daily_regime drops it)."""
    if len(raw_ts) == 0:
        return empty_bars()
    frame = _frame(raw_ts, quote)
    frame = frame.loc[frame["close"].notna()].copy()
    frame["volume"] = frame["volume"].fillna(0.0)
    return frame.drop_duplicates("ts", keep="last").sort_values("ts").reset_index(drop=True)


class YahooSource:
    """Yahoo chart v8 (unofficial, no key). Host failover query1 -> query2, retry 429/5xx after 1s and 3s."""

    name = "yahoo"

    def __init__(self, data_cfg: dict, session=None, sleep=time.sleep, clock=time.time) -> None:
        self.hosts = list(data_cfg["hosts"])
        self.headers = {"User-Agent": data_cfg["user_agent"]}
        self.timeout = float(data_cfg["timeout_s"])
        self.retry_delays = list(data_cfg["retry_delays_s"])
        self.warmup_range = data_cfg["warmup_1m_range"]
        self.session = session or requests.Session()
        self.sleep = sleep
        self.clock = clock
        self.last_status: int | None = None

    def _chart(self, symbol: str, params: dict) -> dict:
        """GET chart/{symbol}; returns chart.result[0]. Raises FetchError."""
        last_error = "no attempt"
        for delay in [0, *self.retry_delays]:
            if delay:
                LOGGER.warning("Yahoo %s: %s; retrying in %ss", symbol, last_error, delay)
                self.sleep(delay)
            for host in self.hosts:
                url = f"https://{host}/v8/finance/chart/{symbol}"
                try:
                    response = self.session.get(url, params=params, headers=self.headers, timeout=self.timeout)
                except requests.RequestException as exc:
                    last_error = f"{host}: {exc}"
                    continue
                self.last_status = response.status_code
                if response.status_code == 429 or response.status_code >= 500:
                    last_error = f"{host}: HTTP {response.status_code}"
                    continue
                return self._result(symbol, response)
        raise FetchError(f"Yahoo {symbol} failed after retries: {last_error}")

    @staticmethod
    def _result(symbol: str, response) -> dict:
        try:
            chart = response.json().get("chart") or {}
        except ValueError as exc:
            raise FetchError(f"Yahoo {symbol}: invalid JSON (HTTP {response.status_code})") from exc
        error = chart.get("error")
        if error:
            message = error.get("description") if isinstance(error, dict) else error
            raise FetchError(f"Yahoo {symbol}: HTTP {response.status_code} {message}")
        result = chart.get("result") or []
        if not result:
            raise FetchError(f"Yahoo {symbol}: no chart result (HTTP {response.status_code})")
        return result[0]

    @staticmethod
    def _quote(symbol: str, result: dict) -> tuple[list, dict]:
        try:
            return result.get("timestamp") or [], result["indicators"]["quote"][0]
        except (KeyError, IndexError, TypeError) as exc:
            raise FetchError(f"Yahoo {symbol}: chart schema changed ({exc})") from exc

    def fetch_1m(self, symbol: str, start: int | None, end: int | None = None) -> BarBatch:
        """Closed 1m bars from `start` (epoch s); start=None uses the warm-up range."""
        params = {"interval": "1m", "includePrePost": "false"}
        if start is None:
            params["range"] = self.warmup_range
        else:
            params["period1"] = str(int(start))
            params["period2"] = str(int(end if end is not None else self.clock() + 60))
        result = self._chart(symbol, params)
        raw_ts, quote = self._quote(symbol, result)
        data_time = (result.get("meta") or {}).get("regularMarketTime")
        if data_time is None:
            raise FetchError(f"Yahoo {symbol}: meta.regularMarketTime missing")
        bars = closed_1m_bars(raw_ts, quote, int(data_time))
        if start is not None and len(raw_ts):
            # Yahoo builds the first bar of a period1 window from partial data (volume 0 or tiny, open slightly off).
            bars = bars.loc[bars["ts"] != int(raw_ts[0])].reset_index(drop=True)
        return BarBatch(bars, int(data_time), self.name)

    def fetch_daily(self, symbol: str, range_: str) -> pd.DataFrame:
        result = self._chart(symbol, {"interval": "1d", "range": range_})
        return daily_bars(*self._quote(symbol, result))


def fetch_fx(source: BarSource, symbol: str = "PHP=X") -> float:
    """Latest daily close of the FX pair (PHP per USD)."""
    daily = source.fetch_daily(symbol, "5d")
    if daily.empty:
        raise FetchError(f"No FX data for {symbol}")
    rate = float(daily["close"].iloc[-1])
    if not rate > 0:
        raise FetchError(f"Invalid FX rate for {symbol}: {rate}")
    return rate


def get_source(name: str, cfg: dict) -> BarSource:
    if name == "yahoo":
        return YahooSource(cfg["data"])
    raise ValueError(f"Unknown data source: {name}")
