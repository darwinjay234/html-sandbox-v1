"""Trading days, per-symbol intraday windows (exchange_calendars + America/New_York), and event blackouts."""

from __future__ import annotations

import logging
from dataclasses import dataclass
from datetime import date, datetime, time, timedelta
from functools import lru_cache
from pathlib import Path
from zoneinfo import ZoneInfo

import pandas as pd
import yaml

LOGGER = logging.getLogger(__name__)
PROJECT_ROOT = Path(__file__).resolve().parent.parent
ET = ZoneInfo("America/New_York")


@dataclass(frozen=True)
class Window:
    """All times are epoch seconds UTC."""
    open: int
    close: int
    entry_start: int
    entry_end: int
    flatten_at: int
    vwap_anchor: int


@lru_cache(maxsize=None)
def get_calendar(name: str):
    import exchange_calendars

    return exchange_calendars.get_calendar(name)


def et_date(epoch: float) -> date:
    return datetime.fromtimestamp(epoch, ET).date()


def et_epoch(day: date, hhmm: str) -> int:
    return int(datetime.combine(day, time.fromisoformat(hhmm), tzinfo=ET).timestamp())


def fmt_et(epoch: float | None, fmt: str = "%H:%M") -> str:
    return "" if epoch is None else datetime.fromtimestamp(epoch, ET).strftime(fmt)


def session_bounds(calendar_name: str, day: date) -> tuple[int, int] | None:
    calendar = get_calendar(calendar_name)
    label = pd.Timestamp(day)
    if not calendar.is_session(label):
        return None
    row = calendar.schedule.loc[label]
    return int(row["open"].timestamp()), int(row["close"].timestamp())


def is_trading_day(day: date, cfg: dict) -> bool:
    return session_bounds(cfg["schedule"]["trading_calendar"], day) is not None


def day_windows(day: date, cfg: dict) -> dict[str, Window]:
    """Windows for `day` (ET date); empty on non-trading days. Fixed HH:MM bounds are clipped to the session."""
    if not is_trading_day(day, cfg):
        return {}
    windows = {}
    for symbol, inst in cfg["instruments"].items():
        session = session_bounds(inst["calendar"], day)
        if session is None:
            continue
        spec = inst["window"]
        start = session[0] if spec["start"] == "session" else max(session[0], et_epoch(day, str(spec["start"])))
        end = session[1] if spec["end"] == "session" else min(session[1], et_epoch(day, str(spec["end"])))
        if end <= start:
            continue
        windows[symbol] = Window(open=start, close=end,
                                 entry_start=start + 60 * int(spec["entry_delay_min"]),
                                 entry_end=end - 60 * int(spec["entry_cutoff_min"]),
                                 flatten_at=end - 60 * int(spec["flatten_min"]),
                                 vwap_anchor=start)
    return windows


def load_blackouts(path: str | Path, before_min: float = 0, after_min: float = 0) -> list[dict]:
    """Parse a blackout list into [{name, start, end}] (epoch s); missing/malformed -> [] with a warning.

    before_min / after_min are the defaults for entries that do not set their own.
    """
    target = Path(path)
    target = target if target.is_absolute() else PROJECT_ROOT / target
    try:
        raw = yaml.safe_load(target.read_text(encoding="utf-8")) or {}
        entries = (raw.get("blackouts") or []) if isinstance(raw, dict) else None
        if not isinstance(entries, list):
            raise ValueError("expected a 'blackouts' list")
        windows = []
        for entry in entries:
            name = str(entry["name"])
            if entry.get("all_day"):
                begin = datetime.combine(date.fromisoformat(str(entry["date_et"])), time(0), tzinfo=ET)
                windows.append({"name": name, "start": int(begin.timestamp()),
                                "end": int((begin + timedelta(days=1)).timestamp())})
            else:
                at = datetime.fromisoformat(str(entry["at_et"])).replace(tzinfo=ET)
                before = timedelta(minutes=float(entry.get("before_min", before_min)))
                after = timedelta(minutes=float(entry.get("after_min", after_min)))
                windows.append({"name": name, "start": int((at - before).timestamp()),
                                "end": int((at + after).timestamp())})
        return windows
    except FileNotFoundError:
        LOGGER.warning("Event blackout file %s is missing; no blackouts applied.", target)
    except (OSError, yaml.YAMLError, KeyError, TypeError, ValueError, AttributeError) as exc:
        LOGGER.warning("Event blackout file %s is malformed (%s); no blackouts applied.", target, exc)
    return []


def active_blackout(blackouts: list[dict], now: float) -> str | None:
    """Name of the blackout covering `now` (epoch s), else None."""
    return next((item["name"] for item in blackouts if item["start"] <= now < item["end"]), None)
