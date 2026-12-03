"""Entry point: one looping paper-trading session per US trading day (or a single pass / data probe)."""

from __future__ import annotations

import argparse
import logging
import sys
import time

from signals import notify
from signals.config import load_config, resolve_accounts
from signals.engine import Engine
from signals.news import get_news_feed, parse_feed, week_start
from signals.sessions import day_windows, et_date, fmt_et, is_trading_day
from signals.sources import fetch_fx, get_sources, price_gap
from signals.store import Store
from signals.venue import get_venue

LOGGER = logging.getLogger("run_session")


def session_deadline(cfg: dict, windows: dict, start: float, max_runtime_min: float) -> float:
    """min(start + max runtime, last window close + max lag + tail)."""
    sched = cfg["schedule"]
    end = max(window.close + (cfg["instruments"][symbol]["max_data_lag_min"] + sched["poll_tail_min"]) * 60
              for symbol, window in windows.items())
    return min(start + max_runtime_min * 60, end)


def run_session(cfg: dict, engine: Engine, clock=time.time, sleep=time.sleep,
                max_runtime_min: float | None = None) -> int:
    """Loop on_minute at each minute + offset until the deadline; skip non-trading days and too-early starts."""
    now = clock()
    today = et_date(now)
    if not is_trading_day(today, cfg):
        LOGGER.info("%s is not an XNYS session day; nothing to do.", today)
        return 0
    windows = day_windows(today, cfg)
    earliest = min(window.open for window in windows.values())
    if now < earliest - cfg["schedule"]["prestart_min"] * 60:
        LOGGER.info("Too early: first window opens %s ET; exiting.", fmt_et(earliest))
        return 0
    deadline = session_deadline(cfg, windows, now, max_runtime_min or cfg["schedule"]["max_runtime_min"])
    if now >= deadline:
        LOGGER.info("Today's windows are over; exiting.")
        return 0
    offset = cfg["schedule"]["loop_offset_s"]
    engine.warm_up()
    status = "ok"
    try:
        while True:
            next_tick = (int(clock()) // 60 + 1) * 60 + offset
            if next_tick > deadline:
                break
            sleep(max(0.0, next_tick - clock()))
            try:
                engine.on_minute(clock())
            except Exception as exc:  # noqa: BLE001 - keep the session alive, report the error
                LOGGER.exception("on_minute failed")
                if status == "ok":  # alert once per session; a repeating bug would otherwise post every minute
                    engine.notifier.alert(notify.format_error(f"on_minute: {exc}"))
                status = "errors"
    finally:
        engine.finish(status)
    return 0


def probe(cfg: dict, source, notifier, clock=time.time, venue=None, news=None, sources=None) -> int:
    """Fetch each symbol + FX (+ each venue book, + the news feed) once; print/post HTTP status, bar counts and lag.

    No trading.
    """
    now = clock()
    lines = [f"**Probe {fmt_et(now, '%Y-%m-%d %H:%M')} ET** (source {source.name})"]
    sources = sources or {}
    primary_bars = {}
    for symbol, inst in cfg["instruments"].items():
        src = sources.get(symbol, source)
        try:
            batch = src.fetch_1m(inst["source_symbols"][src.name], int(now) - 3600)
            primary_bars[symbol] = batch.bars
            lines.append(f"{symbol} ({src.name}): HTTP {getattr(src, 'last_status', '?')}, {len(batch.bars)} closed "
                         f"1m bars in the last hour, lag {now - batch.data_time:.0f}s "
                         f"(data time {fmt_et(batch.data_time)} ET)")
        except Exception as exc:  # noqa: BLE001
            lines.append(f"{symbol} ({src.name}): FAILED ({exc}) last HTTP {getattr(src, 'last_status', '?')}")
    td = None
    for src in dict.fromkeys([source, *sources.values()]):     # each wrapper once
        backup = getattr(src, "backup", None)
        if backup is None:
            continue
        own = [symbol for symbol in cfg["instruments"] if sources.get(symbol, source) is src]
        lines += probe_backup(cfg, src, own, primary_bars, now)
        td = next((part for part in (src.primary, backup) if hasattr(part, "daily_usage")), td)
    if td is not None and td.api_key:
        try:
            used, limit = td.daily_usage()
            lines.append(f"Twelve Data credits today: {used}/{limit}")
        except Exception as exc:  # noqa: BLE001
            lines.append(f"Twelve Data credits: FAILED ({exc})")
    elif cfg["data"].get("twelvedata"):
        lines.append(f"Twelve Data: off ({cfg['data']['twelvedata']['api_key_env']} not set)")
    try:
        lines.append(f"FX {cfg['data']['fx_symbol']}: {fetch_fx(source, cfg['data']['fx_symbol']):.4f}")
    except Exception as exc:  # noqa: BLE001
        lines.append(f"FX {cfg['data']['fx_symbol']}: FAILED ({exc})")
    if venue is not None:
        venue_symbols = dict.fromkeys(acc["execution"]["symbol"] for acc in resolve_accounts(cfg).values()
                                      if acc["execution"])
        for symbol in venue_symbols:
            try:
                bid, ask = venue.book(symbol)
                spread = (ask - bid) / ((ask + bid) / 2) * 1e4
                lines.append(f"{venue.label} {symbol}: HTTP {venue.last_status}, bid PHP {bid:,.1f} ask PHP {ask:,.1f} "
                             f"(spread {spread:.1f} bp)")
            except Exception as exc:  # noqa: BLE001
                lines.append(f"{venue.label} {symbol}: FAILED ({exc}) last HTTP {venue.last_status}")
    if news is not None:
        try:
            rows = news.week()
            events = parse_feed(rows, week_start(et_date(now)), cfg["news"])
            lines.append(f"News feed: HTTP {news.last_status}, {len(rows)} events this week, {len(events)} "
                         f"{cfg['news']['country']} {'/'.join(cfg['news']['impacts'])}")
        except Exception as exc:  # noqa: BLE001
            lines.append(f"News feed: FAILED ({exc}) last HTTP {news.last_status}")
    text = "\n".join(lines)
    print(text)
    notifier.log(text)
    return 0


def probe_backup(cfg: dict, source, symbols: list[str], primary_bars: dict, now: float) -> list[str]:
    """One backup fetch per symbol of this source that has a backup symbol, with its price gap vs the primary."""
    lines, backup = [], source.backup
    for symbol in symbols:
        backup_symbol = cfg["instruments"][symbol]["source_symbols"].get(backup.name)
        if backup_symbol is None:
            continue
        try:
            batch = backup.fetch_1m(backup_symbol, int(now) - 3600)
            gap = (f"{price_gap(primary_bars[symbol], batch.bars, 1, 100):+.2f}" if symbol in primary_bars
                   else "n/a")
            lines.append(f"{symbol} backup {backup_symbol}: HTTP {backup.last_status}, {len(batch.bars)} closed 1m "
                         f"bars in the last hour, lag {now - batch.data_time:.0f}s, gap vs {source.name} {gap}")
        except Exception as exc:  # noqa: BLE001
            lines.append(f"{symbol} backup {backup_symbol}: FAILED ({exc}) last HTTP {backup.last_status}")
    return lines


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="SPY / gold paper signal session.")
    parser.add_argument("--mode", choices=["session", "once", "probe"], default="session")
    parser.add_argument("--data-dir", default=None)
    parser.add_argument("--max-runtime-min", type=float, default=None)
    parser.add_argument("--config", default="config.yaml")
    args = parser.parse_args(argv)
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(name)s: %(message)s")

    cfg = load_config(args.config)
    source, sources = get_sources(cfg)
    notifier = notify.Notifier.from_env(cfg["notify"])
    venue = get_venue(resolve_accounts(cfg), cfg["data"])
    news = get_news_feed(resolve_accounts(cfg), cfg)
    if args.mode == "probe":
        return probe(cfg, source, notifier, venue=venue, news=news, sources=sources)
    store = Store(args.data_dir or cfg["storage"]["data_dir"])
    engine = Engine(cfg, source, store, notifier, announce=args.mode == "session", mode=args.mode, venue=venue,
                    news=news, sources=sources)
    try:
        if args.mode == "once":
            engine.warm_up()
            engine.on_minute()
            engine.finish()
            return 0
        return run_session(cfg, engine, max_runtime_min=args.max_runtime_min)
    except Exception as exc:  # noqa: BLE001
        LOGGER.exception("Session failed")
        notifier.alert(notify.format_error(str(exc)))
        return 1


if __name__ == "__main__":
    sys.exit(main())
