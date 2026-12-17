import json

import numpy as np
import pandas as pd
import pytest

from signals import dashboard
from signals.dashboard import (_et_day, clean, cluster_pivots, compute_channel, compute_levels, day_signals,
                               find_pivots, select_levels, write_dashboard)
from signals.report import prepare_trades, summary_frame
from signals.store import Store
from tests.conftest import et, fixture_bars
from tests.test_report import active_trades, known_trades

DAY = "2026-11-25"
STARTS = {"careful": 500.0, "active": 500.0, "coins": 500.0, "bybit": 500.0}
SYMBOLS_OF = {"careful": ["SPY", "GC=F"], "active": ["SPY", "GC=F"], "coins": ["SPY", "XAU"], "bybit": ["XAU"]}


def strict(path):
    """json.loads that rejects NaN / Infinity, like a browser's JSON.parse."""
    def bad(token):
        raise ValueError(f"non-standard JSON token {token}")
    return json.loads(path.read_text(encoding="utf-8"), parse_constant=bad)


def bars_from_highs(highs, lows=None, start=1_000_000_200):
    highs = np.asarray(highs, dtype=float)
    lows = highs - 1 if lows is None else np.asarray(lows, dtype=float)
    return pd.DataFrame({"ts": start + 300 * np.arange(len(highs)), "open": lows, "high": highs, "low": lows,
                         "close": lows, "volume": 1.0})


def archived_store(tmp_path, symbol="SPY"):
    """Store with the 7 recorded SPY days archived, one file per ET date."""
    store = Store(tmp_path)
    bars = fixture_bars("spy_7d.json")
    for day, rows in bars.groupby(_et_day(bars["ts"])):
        store.archive_bars(symbol, day, rows)
    return store


def test_find_pivots_peak_trough_plateau_and_tail():
    five = bars_from_highs([1, 2, 5, 2, 1, 1, 1], lows=[0, 0, 0, 0, -3, 0, 0])
    pivots = find_pivots(five, 2)
    assert [(p["type"], p["price"]) for p in pivots] == [("H", 5.0), ("L", -3.0)]
    assert pivots[0]["ts"] == int(five["ts"].iloc[2])
    plateau = bars_from_highs([1, 2, 5, 5, 2, 1, 1])
    assert [p["ts"] for p in find_pivots(plateau, 2) if p["type"] == "H"] == [int(plateau["ts"].iloc[2])]
    tail = bars_from_highs([1, 2, 3, 4, 5, 9, 1])               # the peak is in the last n bars
    assert not [p for p in find_pivots(tail, 2) if p["type"] == "H"]


def test_cluster_pivots():
    pivots = [{"ts": 10 + i, "price": price, "type": kind}
              for i, (price, kind) in enumerate([(100.0, "H"), (100.2, "L"), (100.45, "H"), (101.5, "L")])]
    clusters = cluster_pivots(pivots, 0.5)
    assert len(clusters) == 2
    first = clusters[0]
    assert first["price"] == pytest.approx((100.0 + 100.2 + 100.45) / 3)
    assert (first["lo"], first["hi"], first["touches"], first["highs"], first["lows"], first["last_ts"]) == \
        (100.0, 100.45, 3, 2, 1, 12)
    assert clusters[1] == {"price": 101.5, "lo": 101.5, "hi": 101.5, "touches": 1, "highs": 0, "lows": 1,
                           "last_ts": 13}


def cluster(price, touches, last_ts=0):
    return {"price": price, "lo": price, "hi": price, "touches": touches, "highs": touches, "lows": 0,
            "last_ts": last_ts}


def test_select_levels_rules():
    clusters = [cluster(105, 1),                                         # below min_touches
                cluster(103, 3, 1), cluster(103.5, 2, 5),                # 103.5 too close to the stronger 103
                cluster(101.2, 2, 1), cluster(101.6, 2, 9),              # same touches: the newer 101.6 wins
                cluster(106, 2), cluster(108, 2),                        # 108 is beyond the 3 nearest
                cluster(99, 2), cluster(97, 2), cluster(95, 2), cluster(93, 2)]
    items = select_levels(clusters, ref_close=100.0, atr=1.0, min_touches=2, min_separation_atr=1.0, per_side=3)
    assert [(c["price"], c["kind"]) for c in items] == [(106, "R"), (103, "R"), (101.6, "R"),
                                                        (99, "S"), (97, "S"), (95, "S")]
    at_ref = select_levels([cluster(100.0, 2)], 100.0, 1.0, 2, 1.0, 3)
    assert at_ref[0]["kind"] == "S"


def test_compute_levels_on_fixture_days(tmp_path, cfg):
    store = archived_store(tmp_path)
    days = store.archived_days("SPY")[-5:]
    history = pd.concat([store.load_day_bars("SPY", d) for d in days], ignore_index=True)
    out = compute_levels(history, cfg["dashboard"]["levels"], cfg["indicators"])
    assert out["atr"] > 0 and out["items"]
    assert len(out["items"]) <= 2 * cfg["dashboard"]["levels"]["per_side"]
    prices = [item["price"] for item in out["items"]]
    assert prices == sorted(prices, reverse=True)
    for item in out["items"]:
        assert history["low"].min() <= item["price"] <= history["high"].max()
        assert (item["price"] > out["ref_close"]) == (item["kind"] == "R")
        assert item["touches"] >= cfg["dashboard"]["levels"]["min_touches"]
    empty = compute_levels(history.head(10), cfg["dashboard"]["levels"], cfg["indicators"])
    assert empty["atr"] is None and empty["items"] == []


def test_compute_channel_fits_a_falling_line():
    i = np.arange(36 * 5)
    close = 100 - 0.1 * (i // 5) + np.where((i // 5) % 2 == 0, 0.05, -0.05)
    day = pd.DataFrame({"ts": 1_000_000_200 + 60 * i, "open": close, "high": close, "low": close,
                        "close": close, "volume": 1.0})
    ch = compute_channel(day, {"bars": 36, "min_bars": 12, "stdev_mult": 2.0})
    assert ch["slope_per_bar"] == pytest.approx(-0.1, abs=1e-3)
    assert ch["direction"] == "down" and ch["r2"] > 0.99 and ch["bars"] == 36
    assert ch["upper"][0] - ch["mid"][0] == pytest.approx(2 * ch["sigma"])
    assert ch["mid"][1] - ch["lower"][1] == pytest.approx(2 * ch["sigma"])
    assert ch["t1"] == 1_000_000_200 and ch["t2"] == 1_000_000_200 + 35 * 300
    assert compute_channel(day.head(5 * 11), {"bars": 36, "min_bars": 12, "stdev_mult": 2.0}) is None


def test_clean_makes_strict_json():
    out = clean({"a": float("nan"), "b": float("inf"), "c": -np.inf, "d": np.float64(1.23456789),
                 "e": [np.int64(3), (np.bool_(True),)]})
    assert out == {"a": None, "b": "inf", "c": "-inf", "d": 1.234568, "e": [3, [True]]}
    json.dumps(out, allow_nan=False)


def test_day_signals_filters_symbol_day_and_rows(cfg):
    def row(symbol, bar, score, action, account="careful", side="LONG"):
        return {"decision_ts": pd.Timestamp(bar + 300, unit="s", tz="UTC").strftime("%Y-%m-%dT%H:%M:%SZ"),
                "bar_ts": pd.Timestamp(bar, unit="s", tz="UTC").strftime("%Y-%m-%dT%H:%M:%SZ"),
                "symbol": symbol, "close": 1.0, "score": score, "bias": "NEUTRAL", "action": action,
                "failed_gates": "", "regime_on": True, "vwap": 2.0, "ema9": 3.0, "ema21": 4.0, "account": account,
                "side": side, "score_long": score, "score_short": 0, "threshold": 7}
    t = et(DAY, "10:00")
    signals = pd.DataFrame([row("SPY", t, 8, "HOLD"), row("SPY", t, 6, "HOLD", "active", "SHORT"),
                            row("SPY", t + 300, 2, "HOLD"), row("SPY", t + 300, 6, "HOLD", "active"),
                            row("SPY", t + 600, 5, "BUY"), row("GC=F", t, 9, "BUY"),
                            row("SPY", et("2026-11-24", "10:00"), 9, "BUY"), row("SPY", t + 900, 6, "HOLD")])
    indicators, table = day_signals(signals, "SPY", DAY, {"careful": 7, "active": 6})
    assert indicators["t"] == [t, t + 300, t + 600, t + 900]             # one point per bar, not per account
    assert indicators["vwap"] == [2.0] * 4 and indicators["ema_fast"] == [3.0] * 4 and indicators["ema_slow"] == [4.0] * 4
    # newest first; careful HOLDs below 7 dropped, active HOLDs at 6 kept
    assert [(r["bar_ts"], r["account"]) for r in table] == [(t + 600, "careful"), (t + 300, "active"),
                                                            (t, "active"), (t, "careful")]
    assert table[0]["decision_ts"] == t + 900 and table[2]["side"] == "SHORT"
    assert day_signals(pd.DataFrame(), "SPY", DAY, {"careful": 7}) == \
        ({"t": [], "vwap": [], "ema_fast": [], "ema_slow": []}, [])

    # A high-scoring HOLD blocked for the rest of the day is not a near miss; one held back by a soft gate is.
    blocked = row("SPY", t, 8, "HOLD", "active", "SHORT") | {"failed_gates": "range_break;losses_today"}
    near = row("SPY", t + 300, 8, "HOLD", "active", "SHORT") | {"failed_gates": "range_break"}
    _, table = day_signals(pd.DataFrame([blocked, near]), "SPY", DAY, {"active": 6})
    assert [r["bar_ts"] for r in table] == [t + 300]


def test_status_equity_and_unrealized_with_open_position(tmp_path, cfg):
    store = Store(tmp_path)
    bars = pd.DataFrame({"ts": [et(DAY, "10:00"), et(DAY, "10:01")], "open": 100.0, "high": 101.0,
                         "low": 99.0, "close": [100.0, 102.0], "volume": 1.0})
    store.archive_bars("SPY", DAY, bars)
    state = store.load_state(list(cfg["instruments"]), STARTS)
    state["fx_rate"] = 50.0
    state["accounts"]["careful"]["SPY"].update(cash_php=0.0, day=DAY, position={       # legacy: no side/notional
        "trade_id": "SPY-1", "entry_ts": et(DAY, "10:00"), "entry_fill": 100.0, "qty": 0.1, "stop": 99.0,
        "stop0": 98.0, "tp": 104.0, "breakeven": False, "fx_rate": 50.0, "hh": 101.0})
    state["accounts"]["active"]["SPY"].update(cash_php=0.0, day=DAY, losses_today=1, position={
        "trade_id": "SPY-A1", "side": "SHORT", "entry_ts": et(DAY, "10:00"), "entry_fill": 100.0, "qty": 0.1,
        "notional_php": 500.0, "stop": 101.0, "stop0": 101.0, "tp": 96.0, "breakeven": False, "fx_rate": 50.0})
    store.save_state(state)
    spy = dashboard.build_manifest(store, cfg, et(DAY, "10:05"))["symbols"]["SPY"]
    assert spy["last_close"] == 102.0 and spy["asof_ts"] == et(DAY, "10:01")
    status = spy["status"]["careful"]
    assert status["equity_php"] == pytest.approx(0.1 * 102.0 * 50.0)
    assert status["position"]["unrealized_php"] == pytest.approx(0.1 * 2.0 * 50.0)
    assert status["position"]["side"] == "LONG" and status["position"]["notional_php"] == pytest.approx(500.0)
    assert "hh" not in status["position"] and status["position"]["stop0"] == 98.0
    assert status["last_signal"] is None
    short = spy["status"]["active"]
    assert short["position"]["unrealized_php"] == pytest.approx(-0.1 * 2.0 * 50.0)     # price rose: short loses
    assert short["equity_php"] == pytest.approx(500.0 - 10.0) and short["losses_today"] == 1


def test_write_dashboard_and_backfill(tmp_path, cfg):
    store = archived_store(tmp_path)
    known_trades(store)
    active_trades(store)
    now = et("2026-11-27", "13:05")
    written = write_dashboard(store, cfg, now)
    folder = tmp_path / "dashboard" / "days" / "SPY"
    assert len(list(folder.glob("*.json"))) == 7 and written[-1].name == "manifest.json"
    manifest = strict(tmp_path / "dashboard" / "manifest.json")
    spy = manifest["symbols"]["SPY"]
    assert spy["dir"] == "SPY" and spy["dates"] == sorted(spy["dates"]) and len(spy["dates"]) == 7
    assert manifest["symbols"]["GC=F"]["dir"] == "GC_F" and manifest["symbols"]["GC=F"]["dates"] == []
    expected = summary_frame(prepare_trades(store.load_trades(), 25.0), list(cfg["instruments"]), STARTS, SYMBOLS_OF)
    assert [row["n"] for row in manifest["stats"]] == expected["n"].tolist()
    assert [row["account"] for row in manifest["stats"]] == expected["account"].tolist()
    exits = [t["exit_ts"] for t in manifest["recent_trades"]]
    assert exits == sorted(exits, reverse=True) and all(isinstance(ts, int) for ts in exits)
    assert manifest["generated_ts"] == now and manifest["labels"]["buy_score"] == cfg["strategy"]["buy_score"]
    assert manifest["schema"] == 2 and manifest["min_fee_scenario_php"] == 25
    assert [(a["name"], a["label"], a["tag"], a["sides"]) for a in manifest["accounts"]] == \
        [("careful", "Careful", "", ["LONG"]), ("active", "Active", "A", ["LONG", "SHORT"]),
         ("coins", "Coins.ph", "C", ["LONG"]), ("bybit", "Bybit", "B", ["LONG", "SHORT"])]
    assert manifest["accounts"][1]["entry_scores"] == [7, 6] and manifest["accounts"][1]["max_losses_per_day"] == 1
    assert set(spy["status"]) == {"careful", "active", "coins"} and "venue" not in spy   # Coins.ph SPY: simulated
    assert set(manifest["symbols"]["GC=F"]["status"]) == {"careful", "active"} and "venue" not in spy
    assert set(manifest["symbols"]["XAU"]["status"]) == {"coins", "bybit"}
    assert manifest["symbols"]["XAU"]["venue"] is None                   # no quotes logged yet
    coins = manifest["accounts"][2]
    assert coins["symbols"] == ["SPY", "XAU"] and coins["fee_rate"] == 0.0015 and coins["start_php"] == 500
    assert coins["venue"] == {"venue": "coins_ph", "name": "Coins.ph", "symbol": "XAUTPHP", "instrument": "XAU"}
    assert manifest["accounts"][0]["venue"] is None
    bybit = manifest["accounts"][3]
    assert bybit["venue"] is None and bybit["fee_rate"] == 0.00055 and bybit["symbols"] == ["XAU"]
    assert {t["account"] for t in manifest["recent_trades"]} == {"careful", "active"}

    bundle = strict(folder / "2026-11-25.json")
    assert bundle["symbol"] == "SPY" and bundle["levels"]["sessions"][-1] == "2026-11-25"
    assert len(bundle["levels"]["sessions"]) == 5 and bundle["channel"]["bars"] == 36
    assert {t["trade_id"] for t in bundle["trades"]} == {"SPY-2", "SPY-20261125-A1", "SPY-20261125-A2"}
    sides = {t["trade_id"]: (t["account"], t["side"]) for t in bundle["trades"]}
    assert sides["SPY-20261125-A1"] == ("active", "SHORT") and sides["SPY-2"] == ("careful", "LONG")
    first = strict(folder / "2026-11-18.json")
    assert first["levels"]["sessions"] == ["2026-11-18"]

    # Second call: only the latest day is rewritten, plus a deleted (missing) file is backfilled.
    old = folder / "2026-11-20.json"
    old_text = old.read_text(encoding="utf-8")
    (folder / "2026-11-19.json").unlink()
    paths = write_dashboard(store, cfg, now + 900)
    names = sorted(path.name for path in paths)
    assert names == ["2026-11-19.json", "2026-11-27.json", "manifest.json"]
    assert old.read_text(encoding="utf-8") == old_text
    assert len(write_dashboard(store, cfg, now + 1800, rebuild=True)) == 8


def test_old_schema_manifest_triggers_full_rebuild(tmp_path, cfg):
    store = archived_store(tmp_path)
    now = et("2026-11-27", "13:05")
    write_dashboard(store, cfg, now)
    assert len(write_dashboard(store, cfg, now + 60)) == 2              # latest day + manifest
    manifest = tmp_path / "dashboard" / "manifest.json"
    manifest.write_text(json.dumps({"schema": 1}), encoding="utf-8")   # written by the previous version
    assert len(write_dashboard(store, cfg, now + 120)) == 8             # every day bundle + manifest
    assert strict(manifest)["schema"] == 2


def test_cli_rebuild(tmp_path):
    archived_store(tmp_path)
    assert dashboard.main(["--data-dir", str(tmp_path), "--rebuild"]) == 0
    assert (tmp_path / "dashboard" / "manifest.json").exists()


def test_manifest_venue_block_from_quotes(tmp_path, cfg):
    store = Store(tmp_path)
    t = et(DAY, "10:00")
    store.archive_bars("XAU", DAY, pd.DataFrame({"ts": [t, t + 60], "open": [2000.0, 2010.0], "high": 2010.0,
                                                "low": 2000.0, "close": 2005.0, "volume": 1.0}))
    for ts, usd in ((t + 3, 2000.0 * 0.99), (t + 63, 2010.0 * 0.995)):
        mid = usd * 58.0
        store.append_quote("XAUTPHP", DAY, {"ts": ts, "bid": mid - 100, "ask": mid + 100, "fx_rate": 58.0})
    venue = dashboard.build_manifest(store, cfg, t + 120)["symbols"]["XAU"]["venue"]
    assert venue["ts"] == t + 63 and venue["fx_rate"] == 58.0
    assert venue["bid"] == pytest.approx(2010.0 * 0.995 * 58 - 100) and venue["usd"] == pytest.approx(2010.0 * 0.995)
    assert venue["spread_bps"] == pytest.approx(200 / (2010.0 * 0.995 * 58) * 1e4)
    assert venue["basis_bps"] == pytest.approx(-75.0)                      # median of -100 and -50 bp
