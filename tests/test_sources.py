import json

import pytest
import requests

from signals.bars import merge_bars
from signals.sources import FetchError, YahooSource, closed_1m_bars, fetch_fx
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
