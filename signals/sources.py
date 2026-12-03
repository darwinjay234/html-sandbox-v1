"""Bar sources. Bars are DataFrames [ts, open, high, low, close, volume]; ts = bar start in UTC epoch seconds."""

from __future__ import annotations

import logging
import os
import time
from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Mapping, Protocol

import numpy as np
import pandas as pd
import requests

LOGGER = logging.getLogger(__name__)
BAR_COLUMNS = ["ts", "open", "high", "low", "close", "volume"]
PRICES = ["open", "high", "low", "close"]
GAP_BARS = 60               # primary bars kept per symbol to measure the price gap to the backup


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


class TwelveDataSource:
    """Twelve Data REST (key sent as a header, never in URLs). One attempt per call: no retries."""

    name = "twelvedata"

    def __init__(self, td_cfg: dict, api_key: str, data_cfg: dict, session=None, clock=time.time) -> None:
        self.base_url = td_cfg["base_url"].rstrip("/")
        self.api_key, self.key_env = api_key, td_cfg["api_key_env"]
        self.warmup_days = int(td_cfg["warmup_days"])
        self.headers = {"User-Agent": data_cfg["user_agent"], "Authorization": f"apikey {api_key}"}
        self.timeout = float(data_cfg["timeout_s"])
        self.session = session or requests.Session()
        self.clock = clock
        self.last_status: int | None = None
        self.calls = 0              # requests answered this run (each costs credits)

    def _scrub(self, text: str) -> str:
        return text.replace(self.api_key, "***") if self.api_key else text

    def _get(self, path: str, params: dict) -> dict:
        """GET base_url + path; returns the JSON body. Raises FetchError (key scrubbed from the message)."""
        if not self.api_key:
            raise FetchError(f"{self.key_env} is not set")
        try:
            response = self.session.get(self.base_url + path, params=params, headers=self.headers,
                                        timeout=self.timeout)
        except requests.RequestException as exc:
            raise FetchError(self._scrub(f"Twelve Data {path}: {exc}")) from None
        self.last_status = response.status_code
        self.calls += 1
        try:
            body = response.json()
        except ValueError:
            raise FetchError(f"Twelve Data {path}: invalid JSON (HTTP {response.status_code})") from None
        if response.status_code != 200 or not isinstance(body, dict) or body.get("status") == "error":
            code, message = (body.get("code", ""), body.get("message", "")) if isinstance(body, dict) else ("", "")
            raise FetchError(self._scrub(f"Twelve Data {path}: HTTP {response.status_code} {code} {message}"))
        return body

    def fetch_1m(self, symbol: str, start: int | None, end: int | None = None) -> BarBatch:
        """Closed 1m bars from `start` (epoch s); start=None = warm-up from UTC midnight warmup_days ago."""
        if start is None:   # a fixed start per UTC day, so restarts seed the indicators identically
            start = (int(self.clock()) // 86400 - self.warmup_days) * 86400
        params = {"symbol": symbol, "interval": "1min", "timezone": "UTC", "outputsize": 5000,
                  "start_date": _utc_text(start)}
        if end is not None:
            params["end_date"] = _utc_text(end)
        values = self._get("/time_series", params).get("values") or []
        if not values:
            raise FetchError(f"Twelve Data {symbol}: no bars")
        try:
            ts = [int(datetime.strptime(v["datetime"], "%Y-%m-%d %H:%M:%S").replace(tzinfo=timezone.utc).timestamp())
                  for v in values]
        except (KeyError, TypeError, ValueError) as exc:
            raise FetchError(f"Twelve Data {symbol}: bad bar time ({exc})") from exc
        quote = {column: [v.get(column) for v in values] for column in PRICES + ["volume"]}
        # The API gives no trade time: the newest bar counts as finished one minute after it starts (if by now).
        data_time = min(int(self.clock()), max(ts) + 60)
        bars = closed_1m_bars(ts, quote, data_time)
        bars = bars.loc[bars["ts"] >= int(start)].reset_index(drop=True)
        return BarBatch(bars, data_time, self.name)

    def fetch_daily(self, symbol: str, range_: str) -> pd.DataFrame:
        raise FetchError("Twelve Data: daily bars not used")

    def daily_usage(self) -> tuple[int, int]:
        """(credits used today, daily limit); probe only, costs 1 credit."""
        body = self._get("/api_usage", {})
        return int(body.get("daily_usage", 0)), int(body.get("plan_daily_limit", 0))


def _utc_text(epoch: int) -> str:
    return datetime.fromtimestamp(int(epoch), tz=timezone.utc).strftime("%Y-%m-%dT%H:%M:%S")


def price_gap(primary: pd.DataFrame, backup: pd.DataFrame, min_overlap: int, max_gap_pct: float) -> float:
    """Median (primary close - backup close) over shared minutes; FetchError if too few or too big."""
    both = primary[["ts", "close"]].merge(backup[["ts", "close"]], on="ts", suffixes=("_p", "_b"))
    if len(both) < min_overlap:
        raise FetchError(f"only {len(both)} shared minutes to match prices (need {min_overlap})")
    gap = float((both["close_p"] - both["close_b"]).median())
    if abs(gap) > float(both["close_p"].median()) * max_gap_pct / 100:
        raise FetchError(f"price gap {gap:+.2f} is over {max_gap_pct:g}% (wrong symbol?)")
    return gap


class FallbackSource:
    """Primary source first; if a 1m poll fails, one backup call with prices shifted by the measured gap.

    The backup needs primary bars from this run (to measure the gap) and is never used for warm-up. When the
    primary answers again, it re-downloads the backup minutes so its own bars replace them.
    """

    def __init__(self, primary, backup, symbols: dict[str, str], min_overlap: int, max_gap_pct: float,
                 max_backup_calls: int | None = None) -> None:
        self.name = primary.name
        self.primary, self.backup = primary, backup
        self.symbols = symbols                      # primary symbol -> backup symbol
        self.min_overlap, self.max_gap_pct = min_overlap, max_gap_pct
        self.max_backup_calls = max_backup_calls    # stop backup calls once the backup made this many requests
        self.recent: dict[str, pd.DataFrame] = {}   # last GAP_BARS primary bars per symbol
        self.offset: dict[str, float] = {}          # symbol -> price gap while on the backup

    @property
    def last_status(self):
        return self.primary.last_status

    def fetch_1m(self, symbol: str, start: int | None, end: int | None = None) -> BarBatch:
        recent = self.recent.get(symbol)
        first = start
        if start is not None and symbol in self.offset:     # back from the backup: re-download those minutes
            first = min(start, int(recent["ts"].iloc[-1]) - 60)
        try:
            batch = self.primary.fetch_1m(symbol, first, end)
        except Exception as exc:  # noqa: BLE001 - like the engine: any failure means "try the backup"
            return self._from_backup(symbol, start, end, exc)
        if not batch.bars.empty:
            both = batch.bars if recent is None else pd.concat([recent, batch.bars])
            self.recent[symbol] = (both.drop_duplicates("ts", keep="last").sort_values("ts")
                                   .tail(GAP_BARS).reset_index(drop=True))
            self.offset.pop(symbol, None)
        return batch

    def _from_backup(self, symbol: str, start: int | None, end: int | None, error: Exception) -> BarBatch:
        backup_symbol, recent = self.symbols.get(symbol), self.recent.get(symbol)
        if start is None or backup_symbol is None or recent is None:
            raise error                                      # warm-up / no backup / no primary bars yet
        try:
            calls = getattr(self.backup, "calls", 0)
            if self.max_backup_calls is not None and calls >= self.max_backup_calls:
                raise FetchError(f"backup paused ({calls} {self.backup.name} requests this run)")
            offset = self.offset.get(symbol)
            first = start if offset is not None else min(start, int(recent["ts"].iloc[0]))
            batch = self.backup.fetch_1m(backup_symbol, first, end)
            if offset is None:
                offset = price_gap(recent, batch.bars, self.min_overlap, self.max_gap_pct)
            bars = batch.bars.loc[batch.bars["ts"] > int(recent["ts"].iloc[-1])].copy()   # never overwrite primary bars
            bars[PRICES] = bars[PRICES] + offset
            if not (recent["volume"] > 0).any():         # primary has no volume: keep VWAP/rvol on the same basis
                bars["volume"] = 0.0
        except Exception as exc:  # noqa: BLE001
            raise FetchError(f"{error}; backup {self.backup.name}: {exc}") from exc
        if symbol not in self.offset:
            LOGGER.warning("%s: %s failed (%s); using %s %s %+.2f", symbol, self.primary.name, error,
                           self.backup.name, backup_symbol, offset)
        self.offset[symbol] = offset
        return BarBatch(bars.reset_index(drop=True), batch.data_time, self.backup.name)

    def fetch_daily(self, symbol: str, range_: str) -> pd.DataFrame:
        """Primary daily bars, else the backup symbol's (no price shift: only the regime uses them)."""
        try:
            return self.primary.fetch_daily(symbol, range_)
        except Exception as exc:  # noqa: BLE001
            if symbol not in self.symbols:
                raise
            try:
                return self.backup.fetch_daily(self.symbols[symbol], range_)
            except Exception as backup_exc:  # noqa: BLE001
                raise FetchError(f"{exc}; backup {self.backup.name}: {backup_exc}") from backup_exc


def get_sources(cfg: dict, env: Mapping[str, str] | None = None) -> tuple[BarSource, dict[str, BarSource]]:
    """(default source, {symbol: its own source}) for the engine.

    Default: Yahoo, with the Twelve Data backup when data.twelvedata + data.backup are set and the key is.
    An instrument with `source: twelvedata` (XAU) gets Twelve Data first and Yahoo as its backup. One Twelve Data
    client is shared, so its request counter covers every use.
    """
    data = cfg["data"]
    if data["source"] != "yahoo":
        raise ValueError(f"Unknown data source: {data['source']}")
    yahoo = YahooSource(data)
    td_cfg, backup = data.get("twelvedata"), data.get("backup")
    if not td_cfg:
        return yahoo, {}
    key = ((env if env is not None else os.environ).get(td_cfg["api_key_env"]) or "").strip()
    td = TwelveDataSource(td_cfg, key, data)    # without a key every request fails with a clear "not set" error
    gap = (backup["min_overlap_bars"], backup["max_gap_pct"]) if backup else (1, 0.0)

    def pairs(primary: str, other: str) -> dict:
        """{primary symbol: backup symbol} of the instruments whose source is `primary` (none without data.backup)."""
        out = {}
        for inst in cfg["instruments"].values():
            symbols = inst["source_symbols"]
            if backup and inst.get("source", data["source"]) == primary and other in symbols:
                out[symbols[primary]] = symbols[other]
        return out

    own = {symbol: FallbackSource(td, yahoo, pairs("twelvedata", "yahoo"), *gap)
           for symbol, inst in cfg["instruments"].items() if inst.get("source") == "twelvedata"}
    if not key:
        LOGGER.warning("Twelve Data off: %s not set (no backup; no data for %s)", td_cfg["api_key_env"],
                       ", ".join(own) or "no instrument")
    if not key or not backup:
        return yahoo, own
    return FallbackSource(yahoo, td, pairs("yahoo", "twelvedata"), *gap, backup["max_twelvedata_calls"]), own
