"""State v1 -> v2 migration and CSV header upgrades, on real files from the data branch / golden run."""

import copy
import csv
import json
import shutil

import pandas as pd

from signals.paper import TRADE_COLUMNS, TradeRecord
from signals.store import QUOTE_COLUMNS, SIGNAL_COLUMNS, Store, migrate_state
from tests.conftest import FIXTURES

CASH = {"careful": 500.0, "active": 500.0}
SYMBOLS = ["SPY", "GC=F"]


def header(path) -> list[str]:
    with path.open(newline="", encoding="utf-8") as handle:
        return next(csv.reader(handle))


def test_migrate_real_v1_state_is_pure_and_idempotent():
    raw = json.loads((FIXTURES / "state_v1.json").read_text(encoding="utf-8"))   # data branch state.json
    before = copy.deepcopy(raw)
    state = migrate_state(raw, SYMBOLS, CASH)
    assert raw == before                                                         # input untouched
    assert state["version"] == 2 and "symbols" not in state and state["fx_rate"] == raw["fx_rate"]
    assert state["cursors"]["SPY"] == {"last_ts": raw["symbols"]["SPY"]["last_ts"],
                                       "last_decision": raw["symbols"]["SPY"]["last_decision"]}
    careful = state["accounts"]["careful"]["SPY"]
    assert "last_ts" not in careful and careful["day"] == "2026-11-30" and careful["losses_today"] == 0
    assert careful["cash_php"] == raw["symbols"]["SPY"]["cash_php"]
    assert state["accounts"]["active"]["GC=F"] == {"cash_php": 500.0, "position": None, "pending": None, "day": None,
                                                   "entries_today": 0, "losses_today": 0, "cooldown_until": None,
                                                   "trade_seq": 0}
    assert migrate_state(state, SYMBOLS, CASH) == state


def test_load_state_without_file_and_with_new_symbol(tmp_path):
    store = Store(tmp_path)
    state = store.load_state(["SPY"], {"careful": 500.0})
    assert state["cursors"] == {"SPY": {"last_ts": None, "last_decision": None}}
    store.save_state(state)
    again = store.load_state(["SPY", "GC=F"], CASH)
    assert set(again["accounts"]) == {"careful", "active"} and set(again["accounts"]["careful"]) == {"SPY", "GC=F"}


def test_old_signal_log_is_upgraded_once_then_appended(tmp_path):
    store = Store(tmp_path)
    path = tmp_path / "logs" / "signals" / "2026-11.csv"
    path.parent.mkdir(parents=True)
    shutil.copy(FIXTURES / "careful_golden_signals.csv", path)                   # 23-column v1 log
    assert len(header(path)) == 23
    old = pd.read_csv(path, dtype=str, keep_default_na=False)
    store.append_signal({"decision_ts": "2026-11-26T15:00:00Z", "bar_ts": "2026-11-26T14:55:00Z", "symbol": "SPY",
                         "score": 7, "account": "active", "side": "SHORT", "score_short": 7, "action": "SHORT"})
    assert header(path) == SIGNAL_COLUMNS and len(SIGNAL_COLUMNS) == 34
    text = pd.read_csv(path, dtype=str, keep_default_na=False)
    assert text[old.columns].iloc[:-1].equals(old)                               # old values kept as written
    rows = store.load_signals()
    assert len(rows) == len(old) + 1
    assert set(rows["account"].iloc[:-1]) == {"careful"} and set(rows["side"].iloc[:-1]) == {"LONG"}
    assert rows.iloc[-1]["account"] == "active" and rows.iloc[-1]["action"] == "SHORT"


def test_legacy_trades_csv(tmp_path):
    store = Store(tmp_path)
    path = tmp_path / "logs" / "trades.csv"
    path.parent.mkdir(parents=True)
    shutil.copy(FIXTURES / "careful_golden_trades.csv", path)                    # 23-column v1 trades
    legacy = store.load_trades()
    assert list(legacy["account"]) == ["careful", "careful"] and list(legacy["side"]) == ["LONG", "LONG"]
    record = TradeRecord(**{**legacy.iloc[0][TRADE_COLUMNS[:23]].to_dict(), "trade_id": "SPY-20261125-A1",
                            "side": "SHORT", "entry_decision_ts": 0, "entry_ts": 0, "exit_ts": 60,
                            "account": "active", "entry_threshold": 6, "regime_on": False})
    store.append_trade(record)
    assert header(path) == TRADE_COLUMNS
    trades = store.load_trades()
    assert list(trades["account"]) == ["careful", "careful", "active"]
    assert trades["trade_id"].tolist()[:2] == legacy["trade_id"].tolist()


def test_quotes_round_trip(tmp_path):
    store = Store(tmp_path)
    assert store.load_quotes("XAUTPHP").empty and store.quote_days("XAUTPHP") == []
    store.append_quote("XAUTPHP", "2026-11-25", {"ts": 100, "bid": 1.0, "ask": 2.0, "fx_rate": 58.0})
    store.append_quote("XAUTPHP", "2026-11-25", {"ts": 160, "bid": 1.5, "ask": 2.5, "fx_rate": 58.0})
    store.append_quote("XAUTPHP", "2026-11-26", {"ts": 900, "bid": 3.0, "ask": 4.0, "fx_rate": None})
    assert (tmp_path / "logs" / "quotes" / "XAUTPHP" / "2026-11-25.csv").exists()
    assert store.quote_days("XAUTPHP") == ["2026-11-25", "2026-11-26"]
    day = store.load_quotes("XAUTPHP", "2026-11-25")
    assert list(day.columns) == QUOTE_COLUMNS and day["ts"].tolist() == [100, 160] and day["ask"].tolist() == [2.0, 2.5]
    assert len(store.load_quotes("XAUTPHP")) == 3 and store.load_quotes("XAUTPHP", "2026-11-27").empty


def test_migrate_state_symbols_of_creates_only_listed_ledgers():
    cash = {**CASH, "coins": 500.0}
    state = migrate_state({}, SYMBOLS, cash, {"careful": SYMBOLS, "active": SYMBOLS, "coins": ["GC=F"]})
    assert set(state["accounts"]["coins"]) == {"GC=F"} and set(state["accounts"]["careful"]) == set(SYMBOLS)
    spy_only = migrate_state({}, ["SPY"], cash, {"careful": ["SPY"], "active": ["SPY"], "coins": []})
    assert set(spy_only["accounts"]) == {"careful", "active"}                   # no symbols, no ledgers
