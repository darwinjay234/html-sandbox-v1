import json
from datetime import datetime, timezone

import pandas as pd
import pytest
import requests

from signals.bars import merge_bars
from signals.sources import (BarBatch, FallbackSource, FetchError, TwelveDataSource, YahooSource, closed_1m_bars,
                             fetch_fx, get_sources, price_gap)
from tests.conftest import BASE_CFG, FIXTURES, chart, et, fixture_bars


class FakeResponse:
    def __init__(self, status: int, payload: dict | None = None) -> None:
        self.status_code, self.payload = status, payload or {}

    def json(self):
        return self.payload


class FakeSession:
    def __init__(self, responses: list) -> None:
        self.responses, self.calls = list(responses), []

    def get(self, url, params=None, headers=None, timeout=None):
        self.calls.append({"url": url, "params": params, "headers": headers, "timeout": timeout})
        item = self.responses.pop(0)
        if isinstance(item, Exception):
            raise item
        return item


def payload(name: str) -> dict:
    return json.loads((FIXTURES / name).read_text(encoding="utf-8"))


def source(responses):
    sleeps = []
    session = FakeSession(responses)
    return YahooSource(BASE_CFG["data"], session=session, sleep=sleeps.append, clock=lambda: 1_800_000_000), \
        session, sleeps


def test_partial_non_aligned_row_and_in_progress_bar_are_dropped():
    result = chart("chart_GC_F.json")
    data_time = result["meta"]["regularMarketTime"]
    assert result["timestamp"][-1] % 60 != 0          # live partial row stamped at the last trade
    bars = fixture_bars("chart_GC_F.json")
    assert (bars["ts"] % 60 == 0).all()
    assert (bars["ts"] + 60 <= data_time).all()
    # The bar that started at 02:10 ET is still in progress at data_time 02:10:35.
    assert bars["ts"].iloc[-1] == result["timestamp"][-3]
    assert bars["ts"].is_monotonic_increasing and bars["ts"].is_unique


def test_close_stamped_zero_length_bar_and_nan_rows_are_dropped():
    result = chart("chart_SPY.json")
    close_bar = result["timestamp"][-1]
    assert close_bar == result["meta"]["regularMarketTime"] == et("2026-11-27", "13:00")
    bars = fixture_bars("chart_SPY.json")
    assert close_bar not in set(bars["ts"])
    assert bars["close"].notna().all()
    assert bars["ts"].iloc[-1] == et("2026-11-27", "12:45")    # 12:46-12:59 have no prices in this payload


def test_nan_volume_becomes_zero_and_missing_close_is_dropped():
    ts = [600, 660, 720]
    quote = {"open": [1.0, 2.0, 3.0], "high": [1.0, 2.0, 3.0], "low": [1.0, 2.0, 3.0],
             "close": [1.0, None, 3.0], "volume": [None, 5, 7]}
    bars = closed_1m_bars(ts, quote, data_time=780)
    assert bars["ts"].tolist() == [600, 720]
    assert bars["volume"].tolist() == [0.0, 7.0]


def test_429_retry_and_host_failover():
    ok = FakeResponse(200, payload("chart_SPY.json"))
    yahoo, session, sleeps = source([FakeResponse(429), FakeResponse(503), ok])
    batch = yahoo.fetch_1m("SPY", start=1_799_990_000)
    hosts = [call["url"].split("/")[2] for call in session.calls]
    assert hosts == ["query1.finance.yahoo.com", "query2.finance.yahoo.com", "query1.finance.yahoo.com"]
    assert sleeps == [1]
    assert session.calls[0]["headers"]["User-Agent"] == "research-client/1.0"
    assert session.calls[0]["timeout"] == 10
    assert session.calls[0]["params"]["period1"] == "1799990000"
    assert batch.data_time == et("2026-11-27", "13:00") and len(batch.bars) == 195    # first period1 bar dropped


def test_network_error_fails_over_and_exhausted_retries_raise():
    yahoo, session, sleeps = source([requests.ConnectionError("down"), FakeResponse(200, payload("chart_SPY.json"))])
    assert yahoo.fetch_1m("SPY", None).source == "yahoo"
    assert session.calls[-1]["params"]["range"] == "7d"
    yahoo, session, sleeps = source([FakeResponse(500)] * 6)
    with pytest.raises(FetchError):
        yahoo.fetch_1m("SPY", None)
    assert sleeps == [1, 3] and len(session.calls) == 6


def test_client_error_is_not_retried():
    error = {"chart": {"result": None,
                       "error": {"code": "Unprocessable Entity", "description": "1m data not available"}}}
    yahoo, session, sleeps = source([FakeResponse(422, error)])
    with pytest.raises(FetchError, match="1m data not available"):
        yahoo.fetch_1m("SPY", None)
    assert sleeps == [] and len(session.calls) == 1


def test_fetch_fx_uses_last_daily_close():
    fx = {"chart": {"result": [{"meta": {"regularMarketTime": 100},
                                "timestamp": [0, 86400],
                                "indicators": {"quote": [{"open": [57, 58], "high": [57, 58], "low": [57, 58],
                                                          "close": [57.5, 58.25], "volume": [0, 0]}]}}]}}
    yahoo, _, _ = source([FakeResponse(200, fx)])
    assert fetch_fx(yahoo, "PHP=X") == 58.25


def minute_payload(ts: list, volumes: list) -> dict:
    """Chart payload of 1m bars at `ts`; data time is one minute after the last bar so all are closed."""
    close = [100.0 + i for i in range(len(ts))]
    quote = {"open": close, "high": close, "low": close, "close": close, "volume": volumes}
    return {"chart": {"result": [{"meta": {"regularMarketTime": ts[-1] + 60}, "timestamp": ts,
                                  "indicators": {"quote": [quote]}}]}}


def test_period1_fetch_drops_partial_first_bar():
    ts = [600, 660, 720]
    yahoo, _, _ = source([FakeResponse(200, minute_payload(ts, [0, 5, 7]))])
    bars = yahoo.fetch_1m("SPY", start=600).bars
    assert bars["ts"].tolist() == [660, 720]
    assert bars["volume"].tolist() == [5.0, 7.0]


def test_warmup_fetch_keeps_first_bar():
    ts = [600, 660, 720]
    yahoo, _, _ = source([FakeResponse(200, minute_payload(ts, [3, 5, 7]))])
    assert yahoo.fetch_1m("SPY", start=None).bars["ts"].tolist() == ts


def test_overlapping_polls_keep_stored_volume():
    yahoo, _, _ = source([FakeResponse(200, minute_payload([600, 660, 720], [3, 5, 7])),
                          FakeResponse(200, minute_payload([660, 720, 780], [0, 7, 9]))])
    stored = yahoo.fetch_1m("SPY", start=None).bars
    stored = merge_bars(stored, yahoo.fetch_1m("SPY", start=660).bars)
    assert stored["ts"].tolist() == [600, 660, 720, 780]
    assert stored["volume"].tolist() == [3.0, 5.0, 7.0, 9.0]


# ----- Twelve Data backup ---------------------------------------------------------------------------------
TD_CFG = BASE_CFG["data"]["twelvedata"]


def td_source(responses, now=1_800_000_000):
    session = FakeSession(responses)
    return TwelveDataSource(TD_CFG, "KEY123", BASE_CFG["data"], session=session, clock=lambda: now), session


def td_values(ts: list, volume: bool = True) -> list:
    """Twelve Data style rows: newest first, strings, "YYYY-MM-DD HH:MM:SS" UTC."""
    rows = []
    for i, t in enumerate(ts):
        price = str(100.0 + i)
        row = {"datetime": datetime.fromtimestamp(t, tz=timezone.utc).strftime("%Y-%m-%d %H:%M:%S"),
               "open": price, "high": price, "low": price, "close": price}
        if volume:
            row["volume"] = "10"
        rows.append(row)
    return rows[::-1]


def test_twelvedata_parses_newest_first_strings():
    now = 1_800_000_000 - 1_800_000_000 % 60 + 30          # 30 s into the minute
    ts = [now - 30 - 180, now - 30 - 120, now - 30 - 60, now - 30]   # the last one is still forming
    td, session = td_source([FakeResponse(200, {"status": "ok", "values": td_values(ts, volume=False)})], now)
    batch = td.fetch_1m("XAU/USD", ts[0])
    assert batch.source == "twelvedata" and batch.data_time == now
    assert batch.bars["ts"].tolist() == ts[:3]
    assert batch.bars["close"].tolist() == [100.0, 101.0, 102.0] and (batch.bars["volume"] == 0.0).all()
    call = session.calls[0]
    assert call["url"] == "https://api.twelvedata.com/time_series"
    assert call["params"]["interval"] == "1min" and call["params"]["timezone"] == "UTC"
    assert call["params"]["start_date"] == datetime.fromtimestamp(ts[0], tz=timezone.utc).strftime("%Y-%m-%dT%H:%M:%S")
    assert "KEY123" not in json.dumps(call["params"]) and call["headers"]["Authorization"] == "apikey KEY123"
    assert td.calls == 1


@pytest.mark.parametrize("response", [
    FakeResponse(200, {"status": "error", "code": 429, "message": "out of credits for KEY123"}),
    FakeResponse(401, {"status": "error", "code": 401, "message": "bad key KEY123"}),
])
def test_twelvedata_errors_raise_once_without_the_key(response):
    td, session = td_source([response])
    with pytest.raises(FetchError) as info:
        td.fetch_1m("SPY", 1_799_990_000)
    assert "KEY123" not in str(info.value) and str(response.payload["code"]) in str(info.value)
    assert len(session.calls) == 1


def test_twelvedata_warm_up_starts_at_utc_midnight_three_days_ago():
    now = 1_800_000_000
    midnight = now - now % 86400
    td, session = td_source([FakeResponse(200, {"values": td_values([midnight - 60])})], now)
    td.fetch_1m("XAU/USD", None)
    expected = datetime.fromtimestamp(midnight - 3 * 86400, tz=timezone.utc).strftime("%Y-%m-%dT%H:%M:%S")
    assert session.calls[0]["params"]["start_date"] == expected


def test_twelvedata_daily_and_missing_key_send_nothing():
    td, session = td_source([])
    with pytest.raises(FetchError):
        td.fetch_daily("SPY", "2y")
    keyless = TwelveDataSource(TD_CFG, "", BASE_CFG["data"], session=session)
    with pytest.raises(FetchError, match="TWELVEDATA_API_KEY is not set"):
        keyless.fetch_1m("XAU/USD", 1_799_990_000)
    assert session.calls == []


def frame(ts: list, close: list) -> pd.DataFrame:
    return pd.DataFrame({"ts": ts, "open": close, "high": close, "low": close, "close": close,
                         "volume": [1.0] * len(ts)})


def test_price_gap_median_and_limits():
    ts = list(range(0, 600, 60))
    primary = frame(ts, [2026.0 + i for i in range(10)])
    backup = frame(ts, [2000.0 + i for i in range(10)])
    backup.loc[3, "close"] = 1900.0                       # one outlier minute is ignored by the median
    assert price_gap(primary, backup, 10, 2.0) == pytest.approx(26.0)
    with pytest.raises(FetchError, match="shared minutes"):
        price_gap(primary, backup.iloc[:5], 10, 2.0)
    with pytest.raises(FetchError, match="over"):
        price_gap(primary, backup, 10, 1.0)


class ScriptedSource:
    """Returns the given bars from `start`, or raises while `fail` is set."""

    def __init__(self, name: str, bars: pd.DataFrame) -> None:
        self.name, self.bars, self.fail, self.calls, self.last_status = name, bars, False, [], 200

    def fetch_1m(self, symbol, start, end=None):
        self.calls.append((symbol, start))
        if self.fail:
            raise FetchError(f"{self.name} down")
        rows = self.bars if start is None else self.bars.loc[self.bars["ts"] >= start]
        return BarBatch(rows.reset_index(drop=True), int(rows["ts"].iloc[-1]) + 60, self.name)

    def fetch_daily(self, symbol, range_):
        return self.bars


def test_fallback_source_switches_and_repairs():
    ts = list(range(60_000, 60_000 + 40 * 60, 60))
    yahoo = ScriptedSource("yahoo", frame(ts[:30], [500.0 + i for i in range(30)]))
    td = ScriptedSource("twelvedata", frame(ts, [499.5 + i for i in range(40)]))
    source = FallbackSource(yahoo, td, {"SPY": "SPY"}, min_overlap=10, max_gap_pct=2.0)
    with pytest.raises(FetchError):                       # no primary bars yet: no backup
        yahoo.fail = True
        source.fetch_1m("SPY", ts[0])
    yahoo.fail = False
    source.fetch_1m("SPY", None)
    assert source.recent["SPY"]["ts"].tolist() == ts[:30]
    yahoo.fail = True
    with pytest.raises(FetchError):                       # warm-up never uses the backup
        source.fetch_1m("SPY", None)
    batch = source.fetch_1m("SPY", ts[20])
    assert batch.source == "twelvedata" and td.calls[-1] == ("SPY", ts[0])   # gap measured on all 30 bars
    assert batch.bars["ts"].tolist() == ts[30:] and batch.bars["close"].iloc[0] == pytest.approx(530.0)
    assert source.offset["SPY"] == pytest.approx(0.5)
    source.offset["SPY"] = 0.75                           # a second failure reuses the stored gap
    assert source.fetch_1m("SPY", ts[25]).bars["close"].iloc[0] == pytest.approx(530.25)
    assert td.calls[-1] == ("SPY", ts[25])
    yahoo.fail = False
    assert source.fetch_1m("SPY", ts[35]).source == "yahoo"
    assert yahoo.calls[-1] == ("SPY", ts[29] - 60) and "SPY" not in source.offset
    assert source.fetch_daily("SPY", "2y") is yahoo.bars


def test_fallback_source_refuses_a_wrong_symbol():
    ts = list(range(60_000, 60_000 + 20 * 60, 60))
    yahoo = ScriptedSource("yahoo", frame(ts, [2000.0] * 20))
    td = ScriptedSource("twelvedata", frame(ts, [100.0] * 20))
    source = FallbackSource(yahoo, td, {"GC=F": "XAU/USD"}, min_overlap=10, max_gap_pct=2.0)
    source.fetch_1m("GC=F", None)
    yahoo.fail = True
    with pytest.raises(FetchError, match="yahoo down; backup twelvedata: price gap"):
        source.fetch_1m("GC=F", ts[10])
    assert "GC=F" not in source.offset


def test_reverse_fallback_shifts_down_and_drops_futures_volume():
    ts = list(range(60_000, 60_000 + 40 * 60, 60))
    td = ScriptedSource("twelvedata", frame(ts[:30], [2000.0 + i for i in range(30)]))
    td.bars["volume"] = 0.0                               # spot gold has no volume
    yahoo = ScriptedSource("yahoo", frame(ts, [2026.0 + i for i in range(40)]))
    source = FallbackSource(td, yahoo, {"XAU/USD": "GC=F"}, min_overlap=10, max_gap_pct=2.0)
    source.fetch_1m("XAU/USD", ts[0])
    td.fail = True
    batch = source.fetch_1m("XAU/USD", ts[20])
    assert source.offset["XAU/USD"] == pytest.approx(-26.0) and batch.source == "yahoo"
    assert batch.bars["close"].iloc[0] == pytest.approx(2030.0) and (batch.bars["volume"] == 0.0).all()


def test_fallback_daily_uses_the_backup_symbol():
    td = TwelveDataSource(TD_CFG, "KEY", BASE_CFG["data"], session=FakeSession([]))
    yahoo = ScriptedSource("yahoo", frame([0], [2000.0]))
    source = FallbackSource(td, yahoo, {"XAU/USD": "GC=F"}, 10, 2.0)
    assert source.fetch_daily("XAU/USD", "2y") is yahoo.bars
    with pytest.raises(FetchError):
        source.fetch_daily("PHP=X", "5d")                 # no backup symbol: the primary's error


def test_call_cap_blocks_backup_calls_only():
    ts = list(range(60_000, 60_000 + 20 * 60, 60))
    yahoo = ScriptedSource("yahoo", frame(ts, [500.0] * 20))
    td = TwelveDataSource(TD_CFG, "KEY", BASE_CFG["data"], session=FakeSession([]))
    td.calls = 3                                          # Twelve Data requests made this run
    source = FallbackSource(yahoo, td, {"SPY": "SPY"}, 10, 2.0, max_backup_calls=3)
    source.fetch_1m("SPY", None)
    yahoo.fail = True
    with pytest.raises(FetchError, match="backup paused"):
        source.fetch_1m("SPY", ts[10])
    assert "SPY" not in source.offset


def test_get_sources_with_and_without_a_key():
    default, own = get_sources(BASE_CFG, env={})
    assert isinstance(default, YahooSource) and list(own) == ["XAU"]
    with pytest.raises(FetchError, match="TWELVEDATA_API_KEY is not set"):
        own["XAU"].fetch_1m("XAU/USD", None)              # XAU never falls back to futures bars at warm-up
    default, own = get_sources(BASE_CFG, env={"TWELVEDATA_API_KEY": " KEY "})
    assert isinstance(default, FallbackSource) and default.name == "yahoo" and default.max_backup_calls == 450
    assert default.symbols == {"SPY": "SPY", "GC=F": "XAU/USD"}
    assert default.backup.headers["Authorization"] == "apikey KEY"
    xau = own["XAU"]
    assert xau.name == "twelvedata" and xau.symbols == {"XAU/USD": "GC=F"} and xau.primary is default.backup
    assert xau.backup is default.primary and xau.max_backup_calls is None
