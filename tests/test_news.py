"""News windows: ForexFactory feed parsing, the feed -> saved copy -> fallback list order, and the client."""

import json
from datetime import date, datetime

import exchange_calendars
import pandas as pd
import pytest
import requests
import yaml

from signals.config import PROJECT_ROOT, resolve_accounts
from signals.news import (ForexFactoryFeed, get_news_feed, load_news, news_windows, parse_feed, today_text,
                          week_start)
from signals.sessions import ET, active_blackout, load_blackouts
from signals.sources import FetchError
from signals.store import Store
from tests.conftest import BASE_CFG, FakeNews, et
from tests.test_sources import FakeResponse, FakeSession

NEWS = BASE_CFG["news"]
SUNDAY = date(2026, 11, 29)                                # week of the NFP on Friday 2026-12-04
ROWS = [
    {"title": "Non-Farm Employment Change", "country": "USD", "date": "2026-12-04T08:30:00-05:00",
     "impact": "High", "forecast": "", "previous": ""},
    {"title": "Employment Change", "country": "CAD", "date": "2026-12-04T08:30:00-05:00", "impact": "High"},
    {"title": "ISM Services PMI", "country": "USD", "date": "2026-12-04T10:00:00-05:00", "impact": "Medium"},
]


class HtmlResponse:
    status_code = 200

    def json(self):
        raise ValueError("Expecting value")


def test_parse_feed_keeps_usd_high_only():
    events = parse_feed(ROWS, SUNDAY, NEWS)
    assert events == [{"name": "Non-Farm Employment Change", "at": et("2026-12-04", "08:30")}]
    windows = news_windows(events, NEWS["before_min"], NEWS["after_min"])
    assert windows == [{"name": "Non-Farm Employment Change", "start": et("2026-12-04", "08:15"),
                        "end": et("2026-12-04", "09:00")}]
    assert active_blackout(windows, et("2026-12-04", "08:15")) == "Non-Farm Employment Change"
    assert active_blackout(windows, et("2026-12-04", "09:00")) is None          # end is exclusive


def test_summer_offset_parses_to_eastern_time():
    rows = [{"title": "NFP", "country": "USD", "date": "2026-05-08T08:30:00-04:00", "impact": "High"}]
    [event] = parse_feed(rows, week_start(date(2026, 5, 8)), NEWS)
    assert datetime.fromtimestamp(event["at"], ET).strftime("%Y-%m-%d %H:%M") == "2026-05-08 08:30"


def test_week_start_is_sunday():
    assert week_start(date(2026, 12, 2)) == SUNDAY and week_start(SUNDAY) == SUNDAY
    assert week_start(date(2026, 12, 5)) == SUNDAY


@pytest.mark.parametrize("rows", [
    [dict(ROWS[0], date="2026-11-27T08:30:00-05:00")],                     # last week's feed (not rolled over)
    [{key: value for key, value in ROWS[0].items() if key != "impact"}],   # missing key
    ["<html>"],                                                             # not an event
    {"title": "x"},                                                         # a dict, not a list of events
    [],
])
def test_bad_feed_raises(rows):
    with pytest.raises(FetchError):
        parse_feed(rows, SUNDAY, NEWS)


def test_load_news_from_feed_saves_a_copy(tmp_path):
    store = Store(tmp_path)
    windows, source = load_news(FakeNews(ROWS), store, date(2026, 12, 2), NEWS)
    assert source == "feed" and [w["name"] for w in windows] == ["Non-Farm Employment Change"]
    assert json.loads((tmp_path / "news" / "ff_2026-11-29.json").read_text(encoding="utf-8")) == ROWS


def test_load_news_uses_saved_copy_then_fallback(tmp_path):
    store = Store(tmp_path)
    store.write_json("news/ff_2026-11-29.json", ROWS)
    feed = FakeNews(ROWS)
    feed.fail = True
    windows, source = load_news(feed, store, date(2026, 12, 3), NEWS)
    assert source.startswith("saved copy (") and "outage" in source and len(windows) == 1

    fallback = tmp_path / "fallback.yaml"
    fallback.write_text('blackouts:\n  - {name: "NFP", at_et: "2026-12-04 08:30"}\n', encoding="utf-8")
    cfg = dict(NEWS, fallback_file=str(fallback))
    windows, source = load_news(feed, Store(tmp_path / "empty"), date(2026, 12, 3), cfg)
    assert source.startswith("fallback list (")
    assert windows == [{"name": "NFP", "start": et("2026-12-04", "08:15"), "end": et("2026-12-04", "09:00")}]


def test_load_news_without_feed(tmp_path):
    assert load_news(None, Store(tmp_path), date(2026, 12, 2), NEWS) == ([], None)
    assert not (tmp_path / "news").exists()


def test_today_text_groups_same_window():
    rows = ROWS + [{"title": "Unemployment Rate", "country": "USD", "date": "2026-12-04T08:30:00-05:00",
                    "impact": "High"}]
    windows = news_windows(parse_feed(rows, SUNDAY, NEWS), 15, 30)
    assert today_text(windows, date(2026, 12, 4)) == "08:15-09:00 Non-Farm Employment Change / Unemployment Rate"
    assert today_text(windows, date(2026, 12, 3)) == "none"


def feed(responses):
    session = FakeSession(responses)
    return ForexFactoryFeed(BASE_CFG["data"], NEWS["feed_url"], session=session, sleep=lambda s: None), session


def test_feed_client_retries_429_then_succeeds():
    client, session = feed([FakeResponse(429), FakeResponse(200, ROWS)])
    assert client.week() == ROWS and client.last_status == 200 and len(session.calls) == 2
    assert session.calls[0]["url"] == NEWS["feed_url"]
    assert session.calls[0]["headers"]["User-Agent"] == BASE_CFG["data"]["user_agent"]


@pytest.mark.parametrize("responses", [
    [HtmlResponse()],
    [FakeResponse(403)],
    [FakeResponse(200, {"error": "x"})],
    [requests.ConnectionError("down")] * 3,
])
def test_feed_client_errors_raise_fetch_error(responses):
    client, _ = feed(responses)
    with pytest.raises(FetchError):
        client.week()


def test_get_news_feed_only_when_an_account_uses_it(cfg):
    assert isinstance(get_news_feed(resolve_accounts(cfg), cfg), ForexFactoryFeed)
    for spec in cfg["accounts"].values():
        spec.setdefault("strategy", {})["news_blackout"] = False
    assert get_news_feed(resolve_accounts(cfg), cfg) is None


def test_shipped_fallback_list_is_valid():
    entries = yaml.safe_load((PROJECT_ROOT / NEWS["fallback_file"]).read_text(encoding="utf-8"))["blackouts"]
    windows = load_blackouts(NEWS["fallback_file"], NEWS["before_min"], NEWS["after_min"])
    assert entries and len(windows) == len(entries)
    xnys = exchange_calendars.get_calendar("XNYS", end="2028-12-31")     # the default ends one year from today
    for entry in entries:
        assert set(entry) == {"name", "at_et"}
        day, hhmm = entry["at_et"].split(" ")
        assert xnys.is_session(pd.Timestamp(day)), entry
        assert hhmm in ("08:30", "14:00", "14:30"), entry
