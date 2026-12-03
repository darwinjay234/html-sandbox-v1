"""Precompute the JSON the GitHub Pages dashboard (docs/) renders: dashboard/manifest.json + one bundle per day.

Python does all the math (support/resistance, trend channel, stats, status); the page only draws it.
Files: dashboard/manifest.json and dashboard/days/<SAFE_SYM>/<YYYY-MM-DD>.json, all *_ts fields epoch seconds.
Schema 2 adds paper accounts: the manifest status is per symbol and account, signal/trade rows carry account and side.
"""

from __future__ import annotations

import argparse
import json
import logging
import math
import sys
import time
from datetime import timedelta
from pathlib import Path

import numpy as np
import pandas as pd

from signals.bars import resample
from signals.config import load_config, resolve_accounts
from signals.indicators import atr_wilder
from signals.paper import equity_php, notional_of, side_of, unrealized_php
from signals.report import prepare_trades, summary_frame
from signals.sessions import ET, et_date
from signals.store import TS_COLUMNS, Store, from_iso, iso, safe_symbol
from signals.strategy import lowest_entry_score
from signals.venue import basis_frame

LOGGER = logging.getLogger(__name__)
SCHEMA = 2
RECENT_TRADES = 20
RECENT_RUNS = 5
SIGNAL_FIELDS = ["decision_ts", "bar_ts", "account", "side", "close", "score", "score_long", "score_short",
                 "threshold", "bias", "action", "failed_gates", "regime_on"]
DAY_BLOCKS = {"in_entry_window", "entries_today", "losses_today", "insufficient_cash"}
LAST_SIGNAL_FIELDS = ["decision_ts", "close", "regime_on", "sma200", "pct_vs_sma", "side", "score", "score_long",
                      "score_short", "threshold", "bias", "action", "failed_gates", "data_lag_s"]
POSITION_FIELDS = ["trade_id", "side", "entry_ts", "entry_fill", "qty", "notional_php", "stop", "stop0", "tp",
                   "breakeven", "fx_rate", "venue"]


def clean(value):
    """JSON-safe copy: numpy -> Python, NaN -> None, +-inf -> "inf"/"-inf", floats rounded to 6 dp."""
    if isinstance(value, dict):
        return {str(key): clean(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [clean(item) for item in value]
    if isinstance(value, np.generic):
        return clean(value.item())
    if isinstance(value, float):
        if math.isnan(value):
            return None
        if math.isinf(value):
            return "inf" if value > 0 else "-inf"
        return round(value, 6)
    return value


def _et_day(ts: pd.Series) -> pd.Series:
    """ET calendar date (YYYY-MM-DD text) of epoch-second timestamps."""
    return pd.to_datetime(ts.astype("int64"), unit="s", utc=True).dt.tz_convert(ET).dt.strftime("%Y-%m-%d")


# ----- support / resistance -----------------------------------------------------------------------------
def find_pivots(bars_5m: pd.DataFrame, n: int) -> list[dict]:
    """Swing highs/lows: a bar higher (lower) than the n bars before and at least as high (low) as the n after."""
    high, low, ts = (bars_5m[column].to_numpy() for column in ("high", "low", "ts"))
    pivots = []
    for i in range(n, len(bars_5m) - n):
        if high[i] > high[i - n:i].max() and high[i] >= high[i + 1:i + n + 1].max():
            pivots.append({"ts": int(ts[i]), "price": float(high[i]), "type": "H"})
        if low[i] < low[i - n:i].min() and low[i] <= low[i + 1:i + n + 1].min():
            pivots.append({"ts": int(ts[i]), "price": float(low[i]), "type": "L"})
    return pivots


def cluster_pivots(pivots: list[dict], tol: float) -> list[dict]:
    """Group pivots by price: walking up in price, a pivot more than tol above its cluster's lowest starts a new one."""
    groups: list[list[dict]] = []
    for pivot in sorted(pivots, key=lambda p: p["price"]):
        if groups and pivot["price"] - groups[-1][0]["price"] <= tol:
            groups[-1].append(pivot)
        else:
            groups.append([pivot])
    clusters = []
    for group in groups:
        prices = [p["price"] for p in group]
        clusters.append({"price": float(np.mean(prices)), "lo": min(prices), "hi": max(prices),
                         "touches": len(group), "highs": sum(p["type"] == "H" for p in group),
                         "lows": sum(p["type"] == "L" for p in group), "last_ts": max(p["ts"] for p in group)})
    return clusters


def select_levels(clusters: list[dict], ref_close: float, atr: float, min_touches: int,
                  min_separation_atr: float, per_side: int) -> list[dict]:
    """Strongest well-separated clusters, then the nearest per_side above (R) and at/below (S) ref_close."""
    strong = sorted((c for c in clusters if c["touches"] >= min_touches),
                    key=lambda c: (-c["touches"], -c["last_ts"]))
    kept: list[dict] = []
    for cluster in strong:
        if all(abs(cluster["price"] - other["price"]) >= min_separation_atr * atr for other in kept):
            kept.append(cluster)
    above = sorted((c for c in kept if c["price"] > ref_close), key=lambda c: c["price"])[:per_side]
    below = sorted((c for c in kept if c["price"] <= ref_close), key=lambda c: -c["price"])[:per_side]
    items = [dict(c, kind="R") for c in above] + [dict(c, kind="S") for c in below]
    return sorted(items, key=lambda c: -c["price"])


def compute_levels(bars_1m: pd.DataFrame, lv: dict, ind: dict) -> dict:
    """S/R levels from 5m pivots of the given 1m bars; ATR and reference close from the last 5m bar."""
    if bars_1m.empty:
        return {"atr": None, "ref_close": None, "items": []}
    five = resample(bars_1m.sort_values("ts").drop_duplicates("ts").reset_index(drop=True), 5)
    atr = float(atr_wilder(five, ind["atr_period"], ind["atr_gap_reset_min"]).iloc[-1])
    ref = float(five["close"].iloc[-1])
    if not atr > 0:  # NaN (too few bars) or zero
        return {"atr": None, "ref_close": ref, "items": []}
    clusters = cluster_pivots(find_pivots(five, lv["pivot_bars"]), lv["cluster_atr"] * atr)
    items = select_levels(clusters, ref, atr, lv["min_touches"], lv["min_separation_atr"], lv["per_side"])
    return {"atr": atr, "ref_close": ref, "items": items}


# ----- trend channel ------------------------------------------------------------------------------------
def compute_channel(day_1m: pd.DataFrame, ch: dict) -> dict | None:
    """Least-squares line through the last `bars` 5m closes, +- stdev_mult x residual sigma.

    direction is "flat" when the fitted move over the window (slope x (n - 1)) is smaller than one sigma,
    otherwise "up" or "down" by the sign of the slope.
    """
    five = resample(day_1m.sort_values("ts"), 5).tail(ch["bars"])
    n = len(five)
    if n < max(ch["min_bars"], 2):
        return None
    y = five["close"].to_numpy(dtype=float)
    x = np.arange(n, dtype=float)
    slope, intercept = np.polyfit(x, y, 1)
    resid = y - (intercept + slope * x)
    sigma = float(resid.std(ddof=0))
    ss_tot = float(((y - y.mean()) ** 2).sum())
    r2 = 1 - float((resid ** 2).sum()) / ss_tot if ss_tot > 0 else 0.0
    width = ch["stdev_mult"] * sigma
    m0, m1 = float(intercept), float(intercept + slope * (n - 1))
    move = slope * (n - 1)
    direction = "flat" if abs(move) < sigma else ("up" if move > 0 else "down")
    return {"t1": int(five["ts"].iloc[0]), "t2": int(five["ts"].iloc[-1]), "mid": [m0, m1],
            "upper": [m0 + width, m1 + width], "lower": [m0 - width, m1 - width], "slope_per_bar": float(slope),
            "sigma": sigma, "r2": r2, "bars": n, "direction": direction}


# ----- logs -> rows -------------------------------------------------------------------------------------
def day_signals(signals: pd.DataFrame, symbol: str, day: str, min_scores: dict[str, int]) -> tuple[dict, list[dict]]:
    """Engine-logged VWAP/EMA series for the day (by bar time) and the notable signal rows, newest first.

    Notable: any order (action != HOLD) or a HOLD that scored at least the account's lowest entry score and
    was not blocked for the rest of the day (DAY_BLOCKS).
    """
    indicators = {"t": [], "vwap": [], "ema_fast": [], "ema_slow": []}
    if signals.empty:
        return indicators, []
    rows = signals.loc[signals["symbol"] == symbol].copy()
    if rows.empty:
        return indicators, []
    rows["bar_ts"] = rows["bar_ts"].map(from_iso)
    rows["decision_ts"] = rows["decision_ts"].map(from_iso)
    rows = rows.loc[_et_day(rows["bar_ts"]) == day].sort_values("bar_ts", kind="stable")
    # Every account logs the same features for a bar, so one row per bar is enough for the lines.
    bars = rows.drop_duplicates("bar_ts")
    indicators = {"t": bars["bar_ts"].tolist(), "vwap": bars["vwap"].tolist(),
                  "ema_fast": bars["ema9"].tolist(), "ema_slow": bars["ema21"].tolist()}
    min_score = rows["account"].map(min_scores).fillna(min(min_scores.values(), default=0))
    # A HOLD blocked for the rest of the day (window over, daily limits hit, no cash) is not a near miss.
    failed = rows["failed_gates"].fillna("").astype(str).str.split(";")
    day_blocked = failed.map(lambda gates: bool(DAY_BLOCKS.intersection(gates)))
    notable = rows.loc[(rows["action"] != "HOLD") | ((rows["score"] >= min_score) & ~day_blocked)]
    notable = notable.reindex(columns=SIGNAL_FIELDS)
    return indicators, notable.iloc[::-1].to_dict("records")


def trade_rows(trades: pd.DataFrame) -> list[dict]:
    """Closed trades as dicts with epoch timestamps (tp None when there was no target)."""
    rows = []
    for row in trades.to_dict("records"):
        row.update({key: from_iso(row[key]) for key in TS_COLUMNS if isinstance(row[key], str) and row[key]})
        if isinstance(row["tp"], float) and math.isnan(row["tp"]):
            row["tp"] = None
        rows.append(row)
    return rows


def _signal_months(store: Store) -> list[str]:
    return sorted(path.stem for path in (store.root / "logs" / "signals").glob("*.csv"))


def _load_runs(store: Store) -> list[dict]:
    path = store.root / "logs" / "runs.csv"
    if not path.exists():
        return []
    rows = pd.read_csv(path).tail(RECENT_RUNS).iloc[::-1].to_dict("records")
    for row in rows:
        for key in ("started", "ended"):
            text = row.get(f"{key}_utc")
            row[f"{key}_ts"] = from_iso(text) if isinstance(text, str) and text else None
    return rows


# ----- files --------------------------------------------------------------------------------------------
def build_day(store: Store, cfg: dict, symbol: str, day: str, session_days: list[str], signals: pd.DataFrame,
              trades: list[dict], now: float) -> dict:
    """Day bundle: levels (from session_days), channel, engine indicators, signals and trades for one day."""
    dash = cfg["dashboard"]
    day_bars = store.load_day_bars(symbol, day)
    history = pd.concat([store.load_day_bars(symbol, d) for d in session_days], ignore_index=True)
    levels = compute_levels(history, dash["levels"], cfg["indicators"])
    levels["sessions"] = session_days
    min_scores = {name: lowest_entry_score(acc["strategy"]) for name, acc in resolve_accounts(cfg).items()}
    indicators, table = day_signals(signals, symbol, day, min_scores)
    day_trades = [t for t in trades if t["symbol"] == symbol
                  and day in (et_date(t["entry_ts"]).isoformat(), et_date(t["exit_ts"]).isoformat())]
    return {"schema": SCHEMA, "symbol": symbol, "date": day, "generated_utc": iso(now),
            "asof_ts": int(day_bars["ts"].max()) if not day_bars.empty else None,
            "levels": levels, "channel": compute_channel(day_bars, dash["channel"]), "indicators": indicators,
            "signals": table, "trades": day_trades, "params": {"levels": dash["levels"], "channel": dash["channel"]}}


def _status(st: dict, last_close: float | None, signals: pd.DataFrame) -> dict:
    """One account's ledger on one symbol and its last decision; equity uses the last archived close."""
    pos, position = st["position"], None
    last = last_close if last_close is not None or pos is None else pos["entry_fill"]
    if pos is not None:
        position = {key: pos.get(key) for key in POSITION_FIELDS}
        position.update(side=side_of(pos), notional_php=notional_of(pos), unrealized_php=unrealized_php(pos, last))
    equity = equity_php(st["cash_php"], pos, last)
    last_signal = None
    if not signals.empty:
        last_signal = {key: signals.iloc[-1].get(key) for key in LAST_SIGNAL_FIELDS}
        last_signal["decision_ts"] = from_iso(last_signal["decision_ts"])
    return {"day": st["day"], "cash_php": st["cash_php"], "equity_php": equity, "entries_today": st["entries_today"],
            "losses_today": st.get("losses_today", 0), "position": position, "last_signal": last_signal}


def _accounts_info(accounts: dict) -> list[dict]:
    """What the page needs to label and explain each account."""
    out = []
    for name, acc in accounts.items():
        strat = acc["strategy"]
        schedule = strat["entry_score_schedule"]
        execution = acc["execution"]
        venue = ({"venue": execution["venue"], "name": "Coins.ph", "symbol": execution["symbol"],
                  "instrument": execution["instrument"]} if execution else None)
        out.append({"name": name, "label": acc["label"], "tag": acc["id_tag"], "sides": strat["sides"],
                    "regime_gate": strat["regime_gate"],
                    "entry_scores": [score for _, score in schedule] if schedule else [strat["buy_score"]],
                    "max_entries_per_day": strat["max_entries_per_day"],
                    "max_losses_per_day": strat["max_losses_per_day"], "min_fee_php": acc["paper"]["min_fee_php"],
                    "symbols": acc["symbols"], "fee_rate": acc["paper"]["fee_rate"],
                    "start_php": acc["paper"]["starting_equity_php_per_symbol"], "venue": venue})
    return out


def _venue_info(store: Store, venue_symbol: str, symbol: str) -> dict | None:
    """Last venue quote of the newest quote day, with that day's median basis vs the symbol's bars."""
    days = store.quote_days(venue_symbol)
    if not days:
        return None
    quotes = basis_frame(store.load_quotes(venue_symbol, days[-1]), store.load_day_bars(symbol, days[-1]))
    if quotes.empty:
        return None
    last = quotes.iloc[-1]
    return {"ts": int(last["ts"]), **{key: float(last[key]) for key in ("bid", "ask", "spread_bps", "usd", "fx_rate")},
            "basis_bps": float(quotes["basis_bps"].median())}


def build_manifest(store: Store, cfg: dict, now: float) -> dict:
    symbols = list(cfg["instruments"])
    accounts = resolve_accounts(cfg)
    starts = {name: float(acc["paper"]["starting_equity_php_per_symbol"]) for name, acc in accounts.items()}
    symbols_of = {name: acc["symbols"] for name, acc in accounts.items()}
    min_fee = float(cfg["paper"].get("min_fee_scenario_php", 0))
    state = store.load_state(symbols, starts, symbols_of)
    signals = store.load_signals(months=_signal_months(store)[-2:])  # enough for each symbol's last decision
    trades = store.load_trades()
    stats = summary_frame(prepare_trades(trades, min_fee), symbols, starts, symbols_of)
    recent = trade_rows(trades)
    recent = sorted(recent, key=lambda t: t["exit_ts"], reverse=True)[:RECENT_TRADES]
    out_symbols = {}
    for symbol in symbols:
        dates = store.archived_days(symbol)
        bars = store.load_day_bars(symbol, dates[-1]) if dates else pd.DataFrame()
        last_close = float(bars["close"].iloc[-1]) if not bars.empty else None
        status = {}
        for name in [name for name, acc in accounts.items() if symbol in acc["symbols"]]:
            own = signals.loc[(signals["symbol"] == symbol) & (signals["account"] == name)]
            status[name] = _status(state["accounts"][name][symbol], last_close, own)
        out_symbols[symbol] = {"dir": safe_symbol(symbol), "dates": dates,
                               "lag_note": cfg["instruments"][symbol].get("lag_note", ""), "last_close": last_close,
                               "asof_ts": int(bars["ts"].iloc[-1]) if not bars.empty else None, "status": status}
        for acc in accounts.values():
            if acc["execution"] and symbol == acc["execution"]["instrument"] and symbol in acc["symbols"]:
                try:
                    out_symbols[symbol]["venue"] = _venue_info(store, acc["execution"]["symbol"], symbol)
                except Exception as exc:  # noqa: BLE001 - a bad quote file must not break the manifest
                    LOGGER.warning("Venue info failed: %s", exc)
                    out_symbols[symbol]["venue"] = None
    ind = cfg["indicators"]
    return {"schema": SCHEMA, "generated_utc": iso(now), "generated_ts": int(now),
            "checkpoint_every_min": cfg["schedule"]["checkpoint_every_min"],
            "starting_equity_php_per_symbol": float(cfg["paper"]["starting_equity_php_per_symbol"]),
            "fx_rate": state.get("fx_rate"), "accounts": _accounts_info(accounts), "min_fee_scenario_php": min_fee,
            "labels": {"ema_fast": ind["ema_fast"], "ema_slow": ind["ema_slow"],
                       "buy_score": cfg["strategy"]["buy_score"]},
            "symbols": out_symbols, "stats": stats.to_dict("records"), "recent_trades": recent,
            "runs": _load_runs(store)}


def _old_schema(store: Store) -> bool:
    """True if the existing manifest was written by an older dashboard schema (then every day is rebuilt)."""
    path = store.root / "dashboard" / "manifest.json"
    if not path.exists():
        return False
    try:
        return json.loads(path.read_text(encoding="utf-8")).get("schema", 0) < SCHEMA
    except ValueError:
        return True


def write_dashboard(store: Store, cfg: dict, now: float, rebuild: bool = False) -> list[Path]:
    """Write the latest day bundle per symbol (all of them with rebuild, plus any missing ones), then the manifest.

    An older manifest schema forces a rebuild, so a format change needs no manual step.
    """
    rebuild = rebuild or _old_schema(store)
    sessions = cfg["dashboard"]["levels"]["sessions"]
    trades = trade_rows(store.load_trades())
    month_cache: dict[str, pd.DataFrame] = {}
    written = []
    for symbol in cfg["instruments"]:
        dates = store.archived_days(symbol)
        for i, day in enumerate(dates):
            relative = f"dashboard/days/{safe_symbol(symbol)}/{day}.json"
            if not (rebuild or i == len(dates) - 1 or not (store.root / relative).exists()):
                continue
            # The UTC month of a decision can be the next month for late ET evenings, so load both.
            months = sorted({day[:7], (pd.Timestamp(day) + timedelta(days=1)).strftime("%Y-%m")})
            for month in months:
                if month not in month_cache:
                    month_cache[month] = store.load_signals(months=[month])
            signals = pd.concat([month_cache[m] for m in months], ignore_index=True)
            bundle = build_day(store, cfg, symbol, day, dates[max(0, i - sessions + 1):i + 1], signals, trades, now)
            written.append(store.write_json(relative, clean(bundle)))
    written.append(store.write_json("dashboard/manifest.json", clean(build_manifest(store, cfg, now))))
    return written


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Write the dashboard JSON (dashboard/ in the data directory).")
    parser.add_argument("--data-dir", default="_data")
    parser.add_argument("--config", default="config.yaml")
    parser.add_argument("--rebuild", action="store_true", help="rewrite every day bundle, not just the latest")
    args = parser.parse_args(argv)
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    written = write_dashboard(Store(args.data_dir), load_config(args.config), time.time(), rebuild=args.rebuild)
    LOGGER.info("Dashboard: wrote %d files under %s/dashboard", len(written), args.data_dir)
    return 0


if __name__ == "__main__":
    sys.exit(main())
