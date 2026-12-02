"""High-impact news windows (config `news`) for accounts with strategy.news_blackout on.

Once per session (warm-up) the engine reads this week's calendar from ForexFactory's public JSON feed and keeps
the USD High-impact releases. If the feed fails it uses the copy saved earlier this week (news/ff_<Sunday>.json
in the data dir), and if that is missing too, the hand-kept FOMC / NFP / CPI list (news_fallback.yaml).
Each release becomes a window from before_min before to after_min after it, shaped like the event blackouts
({name, start, end}, epoch s) so sessions.active_blackout works on both.
"""

from __future__ import annotations

import json
import logging
import time
from datetime import date, datetime, timedelta

import requests

from signals.sessions import ET, et_epoch, fmt_et, load_blackouts
from signals.sources import FetchError

LOGGER = logging.getLogger(__name__)
ROW_KEYS = {"title", "country", "date", "impact"}


class ForexFactoryFeed:
    """ForexFactory weekly calendar (faireconomy.media mirror, no key). Retries 429/5xx like YahooSource."""

    label = "ForexFactory"

    def __init__(self, data_cfg: dict, url: str, session=None, sleep=time.sleep) -> None:
        self.url = url
        self.headers = {"User-Agent": data_cfg["user_agent"]}
        self.timeout = float(data_cfg["timeout_s"])
        self.retry_delays = list(data_cfg["retry_delays_s"])
        self.session = session or requests.Session()
        self.sleep = sleep
        self.last_status: int | None = None

    def week(self) -> list[dict]:
        """This week's calendar rows as returned; raises FetchError."""
        last_error = "no attempt"
        for delay in [0, *self.retry_delays]:
            if delay:
                LOGGER.warning("ForexFactory: %s; retrying in %ss", last_error, delay)
                self.sleep(delay)
            try:
                response = self.session.get(self.url, headers=self.headers, timeout=self.timeout)
            except requests.RequestException as exc:
                last_error = str(exc)
                continue
            self.last_status = response.status_code
            if response.status_code == 429 or response.status_code >= 500:
                last_error = f"HTTP {response.status_code}"
                continue
            if response.status_code != 200:
                raise FetchError(f"ForexFactory: HTTP {response.status_code}")
            try:
                rows = response.json()
            except ValueError as exc:
                raise FetchError("ForexFactory: invalid JSON (HTTP 200)") from exc
            if not isinstance(rows, list):
                raise FetchError("ForexFactory: expected a list of events")
            return rows
        raise FetchError(f"ForexFactory failed after retries: {last_error}")


def get_news_feed(accounts: dict, cfg: dict) -> ForexFactoryFeed | None:
    """A feed client if some resolved account with symbols has news_blackout on, else None."""
    if any(acc["strategy"]["news_blackout"] and acc["symbols"] for acc in accounts.values()):
        return ForexFactoryFeed(cfg["data"], cfg["news"]["feed_url"])
    return None


def week_start(day: date) -> date:
    """The Sunday that starts day's ForexFactory week (Sunday to Saturday)."""
    return day - timedelta(days=(day.weekday() + 1) % 7)


def parse_feed(rows, sunday: date, news_cfg: dict) -> list[dict]:
    """[{name, at}] (at = epoch s) of the rows with news country and impact; raises FetchError on a bad feed.

    A feed with no row at all in the week starting `sunday` (ET dates) is the wrong week, e.g. not rolled over yet.
    """
    events, in_week = [], False
    for row in rows:
        if not isinstance(row, dict) or not ROW_KEYS <= set(row):
            raise FetchError(f"ForexFactory: every event needs {', '.join(sorted(ROW_KEYS))}")
        try:
            at = datetime.fromisoformat(str(row["date"]))
        except ValueError:
            continue
        if at.tzinfo is None:
            continue
        in_week = in_week or sunday <= at.astimezone(ET).date() <= sunday + timedelta(days=6)
        if row["country"] == news_cfg["country"] and row["impact"] in news_cfg["impacts"]:
            events.append({"name": str(row["title"]), "at": int(at.timestamp())})
    if not in_week:
        raise FetchError(f"ForexFactory: no events in the week of {sunday}")
    return events


def news_windows(events: list[dict], before_min: float, after_min: float) -> list[dict]:
    """[{name, start, end}] (epoch s): before_min before to after_min after each event."""
    return [{"name": event["name"], "start": int(event["at"] - before_min * 60),
             "end": int(event["at"] + after_min * 60)} for event in events]


def load_news(feed, store, today: date, news_cfg: dict) -> tuple[list[dict], str | None]:
    """(windows, source): the feed, else this week's saved copy, else the fallback list. No feed -> ([], None)."""
    if feed is None:
        return [], None
    sunday = week_start(today)
    relative = f"news/ff_{sunday.isoformat()}.json"
    before, after = news_cfg["before_min"], news_cfg["after_min"]
    try:
        rows = feed.week()
        events = parse_feed(rows, sunday, news_cfg)
        store.write_json(relative, rows)
        return news_windows(events, before, after), "feed"
    except Exception as exc:  # noqa: BLE001 - any feed failure falls back to the saved copy
        error = exc
        LOGGER.warning("News feed failed (%s); trying the saved copy %s.", exc, relative)
    try:
        rows = json.loads((store.root / relative).read_text(encoding="utf-8"))
        return news_windows(parse_feed(rows, sunday, news_cfg), before, after), f"saved copy ({error})"
    except Exception as exc:  # noqa: BLE001 - no usable copy falls back to the hand-kept list
        LOGGER.warning("Saved news copy unusable (%s); using %s.", exc, news_cfg["fallback_file"])
    return load_blackouts(news_cfg["fallback_file"], before, after), f"fallback list ({error})"


def today_text(windows: list[dict], day: date) -> str:
    """"08:15-09:00 NFP / Unemployment Rate; 14:00-..." for the windows that overlap the ET day, else "none"."""
    start, end = et_epoch(day, "00:00"), et_epoch(day + timedelta(days=1), "00:00")
    groups: dict[tuple, list] = {}
    for item in windows:
        if item["start"] < end and item["end"] > start:
            groups.setdefault((item["start"], item["end"]), []).append(item["name"])
    parts = [f"{fmt_et(lo)}-{fmt_et(hi)} {' / '.join(names)}" for (lo, hi), names in sorted(groups.items())]
    return "; ".join(parts) or "none"
