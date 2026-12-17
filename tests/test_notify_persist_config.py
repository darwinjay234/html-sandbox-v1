import copy
import subprocess

import pytest

from signals import persist
from signals.config import resolve_accounts, validate_config
from signals.notify import (Notifier, format_entry, format_error, format_exit, format_feed, format_session_start,
                            truncate)
from signals.paper import TradeRecord


class FakeHttp:
    def __init__(self) -> None:
        self.posts: list[dict] = []

    def post(self, url, json=None, headers=None, timeout=None):
        self.posts.append({"url": url, "json": json})

        class Ok:
            ok = True

            def raise_for_status(self):
                return None

            def json(self):
                return {"id": "1"}
        return Ok()

    def get(self, url, headers=None, timeout=None):
        raise AssertionError("not expected")


def test_messages_are_truncated_to_discord_limit():
    http = FakeHttp()
    notifier = Notifier(webhook_url="https://discord.com/api/webhooks/1/abc", http=http)
    assert notifier.alert("x" * 5000)
    assert len(http.posts[0]["json"]["content"]) == 2000
    assert truncate("short") == "short"


@pytest.mark.parametrize("url", [None, "", "https://discord.com/api/webhooks/placeholder-id/placeholder-token"])
def test_unset_or_placeholder_webhook_is_skipped(url):
    http = FakeHttp()
    assert Notifier(webhook_url=url, http=http).alert("hello") is False
    assert http.posts == []


def test_bot_log_skipped_without_credentials():
    http = FakeHttp()
    assert Notifier(bot_token="placeholder-bot-token", guild_id="1", category_id="2", http=http).log("x") is False
    assert http.posts == []


def test_buy_message_has_required_fields(cfg):
    pos = {"entry_fill": 700.0, "stop0": 697.0, "tp": 706.0, "risk_per_unit": 3.0, "qty": 0.0117, "fx_rate": 58.0,
           "entry_fee": 25.0}
    features = {"bar_ts": 1795640100, "regime_on": True, "regime_close": 690.0, "sma200": 600.0, "pct_vs_sma": 15.0}
    parts = dict.fromkeys(cfg["strategy"]["weights"], 1)
    text = format_entry("Careful", "GC=F", pos, features, {"score": 8, "parts": parts, "threshold": 7},
                        weights=cfg["strategy"]["weights"], lag_s=610, lag_note="≈10 min delayed", entries_today=1,
                        max_entries=2, atr_mult=1.5)
    assert text.startswith("**[CAREFUL] BUY (paper) GC=F**") and "(info only)" not in text
    for piece in ("BUY (paper) GC=F", "≈10 min delayed", "Fill 700.00", "Stop 697.00 (1.5x ATR)", "Target 706.00",
                  "Risk 0.43%", "Score 8/10", "SMA200", "Entries today 1/2", "Fee PHP 25.00",
                  "Paper only, not financial advice."):
        assert piece in text
    assert len(text) <= 2000


def test_short_and_cover_messages(cfg):
    pos = {"entry_fill": 700.0, "stop0": 703.0, "tp": 694.0, "risk_per_unit": 3.0, "qty": 0.0123, "fx_rate": 58.0,
           "entry_fee": 0.0}
    features = {"bar_ts": 1795640100, "regime_on": True, "regime_close": 690.0, "sma200": 600.0, "pct_vs_sma": 15.0,
                "or_low": 699.5, "or_high": 704.25}
    parts = dict.fromkeys(cfg["strategy"]["weights"], 1)
    decision = {"score": 7, "parts": parts, "side": "SHORT", "threshold": 7, "regime_gate": False}
    text = format_entry("Active", "GC=F", pos, features, decision, weights=cfg["strategy"]["weights"], lag_s=600,
                        lag_note="", entries_today=1, max_entries=2, atr_mult=1.5)
    assert text.startswith("**[ACTIVE] SHORT (paper) GC=F**")
    for piece in ("Score 7/10 SHORT (min 7)", "below_vwap 1/2", "macd_hist_neg", "fresh_cross_down",
                  "h1_below_ema", "Opening range 699.50-704.25", "(info only)", "Stop 703.00", "Target 694.00"):
        assert piece in text
    trade = TradeRecord(trade_id="GC=F-20261125-A1", symbol="GC=F", side="SHORT", entry_decision_ts=0, entry_ts=0,
                        entry_fill=700.0, qty=0.0123, fx_rate=58.0, stop0=703.0, tp=694.0, risk_per_unit=3.0,
                        exit_ts=1795640100, exit_fill=694.0, exit_reason="TP", gross_pnl_php=0.88, fees_php=0.0,
                        net_pnl_php=0.88, r_multiple=2.0, net_r=2.0, mfe_r=2.0, mae_r=-0.2, minutes_held=30,
                        entry_score=7, account="active")
    stats = {"n": 1, "win_rate": 1.0, "expectancy_php": 0.88}
    exit_text = format_exit("Active", trade, 500.88, stats, min_fee_scenario_php=25)
    assert exit_text.startswith("**[ACTIVE] COVER (paper) GC=F** - TP at")
    assert "With PHP 25/side min fee: net PHP -49.12" in exit_text and len(exit_text) <= 2000
    careful = format_exit("Careful", TradeRecord(**{**trade.__dict__, "side": "LONG", "fees_php": 50.0}), 450.0,
                          stats, min_fee_scenario_php=25)
    assert careful.startswith("**[CAREFUL] SELL (paper)") and "min fee" not in careful


def test_coins_venue_lines(cfg):
    pos = {"entry_fill": 2000.0, "stop0": 1994.0, "tp": 2012.0, "risk_per_unit": 6.0, "qty": 0.0043, "fx_rate": 58.0,
           "entry_fee": 0.75, "venue": {"entry_php": 114000.0, "mid": 113900.0, "raw": 1999.0, "qty": 0.004379,
                                        "src": "live"}}
    features = {"bar_ts": 1795640100, "regime_on": True, "regime_close": 690.0, "sma200": 600.0, "pct_vs_sma": 15.0}
    parts = dict.fromkeys(cfg["strategy"]["weights"], 1)
    text = format_entry("Coins.ph", "GC=F", pos, features, {"score": 7, "parts": parts, "threshold": 7},
                        weights=cfg["strategy"]["weights"], lag_s=600, lag_note="", entries_today=1, max_entries=2,
                        atr_mult=1.5)
    assert text.startswith("**[COINS.PH] BUY (paper) GC=F**")
    assert ("Coins.ph XAUT/PHP: buy 0.004379 XAUT at PHP 114,000.0 (ask, live) | stop ≈ PHP 113,658, "
            "target ≈ PHP 114,684") in text
    no_target = format_entry("Coins.ph", "GC=F", {**pos, "tp": None}, features, {"score": 7, "parts": parts},
                             weights=cfg["strategy"]["weights"], lag_s=600, lag_note="", entries_today=1,
                             max_entries=2, atr_mult=1.5)
    assert "target ≈ none" in no_target
    trade = TradeRecord(trade_id="GC=F-20261125-C1", symbol="GC=F", side="LONG", entry_decision_ts=0, entry_ts=0,
                        entry_fill=2000.0, qty=0.0043, fx_rate=58.0, stop0=1994.0, tp=2012.0, risk_per_unit=6.0,
                        exit_ts=1795640100, exit_fill=2010.0, exit_reason="TP", gross_pnl_php=1.0, fees_php=1.5,
                        net_pnl_php=-0.5, r_multiple=0.7, net_r=-0.3, mfe_r=2.0, mae_r=-0.2, minutes_held=30,
                        entry_score=7, account="coins", venue_entry_php=114000.0, venue_exit_php=114230.5,
                        venue_qty=0.004379, venue_src="live/model")
    exit_text = format_exit("Coins.ph", trade, 499.5, {"n": 1, "win_rate": 0.0, "expectancy_php": -0.5},
                            min_fee_scenario_php=25)
    assert "Coins.ph XAUT/PHP: sell at PHP 114,230.5 (bid) | bought at PHP 114,000.0 | prices live/model" in exit_text
    assert "min fee" not in exit_text


def test_error_message_links_job(monkeypatch):
    monkeypatch.setenv("GITHUB_SERVER_URL", "https://github.com")
    monkeypatch.setenv("GITHUB_REPOSITORY", "owner/repo")
    monkeypatch.setenv("GITHUB_RUN_ID", "42")
    assert "https://github.com/owner/repo/actions/runs/42" in format_error("boom")


def test_persist_is_noop_without_flag(monkeypatch, tmp_path):
    monkeypatch.delenv("PERSIST_GIT", raising=False)

    def forbidden(*args, **kwargs):
        raise AssertionError("git must not run")
    monkeypatch.setattr(subprocess, "run", forbidden)
    assert persist.git_checkpoint(str(tmp_path), "msg") is False
    assert persist.main(["--final", "--data-dir", str(tmp_path)]) == 0


def test_config_validation(cfg):
    validate_config(cfg)
    bad = dict(cfg, strategy=dict(cfg["strategy"], buy_score=2))
    with pytest.raises(ValueError):
        validate_config(bad)
    missing = {key: value for key, value in cfg.items() if key != "risk"}
    with pytest.raises(ValueError, match="risk"):
        validate_config(missing)
    window = dict(cfg["instruments"]["SPY"]["window"], start="9:30am")
    with pytest.raises(ValueError, match="window.start"):
        validate_config(dict(cfg, instruments={"SPY": dict(cfg["instruments"]["SPY"], window=window)}))
    with pytest.raises(ValueError, match="dashboard"):
        validate_config({key: value for key, value in cfg.items() if key != "dashboard"})
    levels = dict(cfg["dashboard"]["levels"], cluster_atr=-0.5)
    with pytest.raises(ValueError, match="cluster_atr"):
        validate_config(dict(cfg, dashboard=dict(cfg["dashboard"], levels=levels)))


def test_resolve_accounts_merges_overrides(cfg):
    accounts = resolve_accounts(cfg)
    assert list(accounts) == ["careful", "active", "coins", "bybit"]
    careful, active, coins = accounts["careful"], accounts["active"], accounts["coins"]
    assert careful["strategy"]["sides"] == ["LONG"] and careful["strategy"]["regime_gate"] is True
    assert careful["risk"] == cfg["risk"] and careful["id_tag"] == ""
    assert active["strategy"]["sides"] == ["LONG", "SHORT"] and active["strategy"]["buy_score"] == 7
    assert active["risk"]["min_risk_bps"] == 20 and active["risk"]["atr_mult"] == cfg["risk"]["atr_mult"]
    assert active["paper"]["min_fee_php"] == 0 and active["paper"]["fill_timeout_min"] == 3
    assert careful["symbols"] == active["symbols"] == ["SPY", "GC=F"] and careful["execution"] is None
    assert coins["symbols"] == ["SPY", "XAU"] and coins["id_tag"] == "C" and coins["label"] == "Coins.ph"
    assert coins["execution"] == {"venue": "coins_ph", "symbol": "XAUTPHP", "instrument": "XAU",
                                  "fallback_spread_bps": 20}
    assert coins["strategy"]["sides"] == ["LONG"] and coins["strategy"]["regime_gate"] is False
    assert coins["paper"]["fee_rate"] == 0.0015 and coins["paper"]["starting_equity_php_per_symbol"] == 500
    spy_only = dict(cfg, instruments={"SPY": cfg["instruments"]["SPY"]})
    assert resolve_accounts(spy_only)["coins"]["symbols"] == ["SPY"]     # simulated SPY, no venue instrument
    bybit = accounts["bybit"]
    assert bybit["symbols"] == ["XAU"] and bybit["id_tag"] == "B" and bybit["label"] == "Bybit"
    assert bybit["execution"] is None
    assert bybit["risk"]["min_risk_bps"] == 40 and bybit["risk"]["atr_mult"] == cfg["risk"]["atr_mult"]
    assert bybit["paper"]["fee_rate"] == 0.00055 and bybit["paper"]["min_fee_php"] == 0
    assert bybit["paper"]["starting_equity_php_per_symbol"] == 500
    # Bybit runs Coins.ph's rules, long and short: keep the two strategy blocks in sync
    without_sides = lambda acc: {k: v for k, v in acc["strategy"].items() if k != "sides"}
    assert without_sides(bybit) == without_sides(coins) and bybit["strategy"]["sides"] == ["LONG", "SHORT"]
    assert resolve_accounts(spy_only)["bybit"]["symbols"] == []
    assert "accounts" in cfg and "resolved" not in cfg                     # nothing stored back in cfg
    no_accounts = {key: value for key, value in cfg.items() if key != "accounts"}
    validate_config(no_accounts)
    assert list(resolve_accounts(no_accounts)) == ["careful"]


@pytest.mark.parametrize("change, match", [
    (lambda a: a["active"]["strategy"].update(sidez=["LONG"]), "unknown keys"),
    (lambda a: a["active"].update(colour="red"), "allowed keys"),
    (lambda a: a["active"].update(id_tag=""), "id_tag"),
    (lambda a: a["active"]["strategy"].update(sides=["UP"]), "sides"),
    (lambda a: a["active"]["strategy"].update(sides=[]), "sides"),
    (lambda a: a["active"]["strategy"].update(entry_score_schedule=[[120, 6], [0, 7]]), "schedule"),
    (lambda a: a["active"]["strategy"].update(entry_score_schedule=[[0, 3]]), "schedule"),
    (lambda a: a["active"]["strategy"].update(entry_score_schedule=[[-5, 7]]), "schedule"),
    (lambda a: a["active"]["strategy"].update(max_losses_per_day=0), "max_losses_per_day"),
    (lambda a: a["active"]["strategy"].update(time_stop_min=0), "time_stop_min"),
    (lambda a: a.update(Bad={}), "name"),
    (lambda a: a["active"]["risk"].update(atr_mult=-1), "atr_mult"),
    (lambda a: a["coins"].update(symbols=["GLD"]), "symbols"),
    (lambda a: a["careful"].update(symbols=["SPY", "SPY"]), "symbols"),
    (lambda a: a["coins"].update(symbols=[]), "symbols"),
    (lambda a: a["coins"]["execution"].update(venue="binance"), "venue"),
    (lambda a: a["coins"]["execution"].update(leverage=2), "execution"),
    (lambda a: a["coins"]["execution"].update(fallback_spread_bps=-1), "fallback_spread_bps"),
    (lambda a: a["coins"]["strategy"].update(sides=["LONG", "SHORT"]), "long only"),
    (lambda a: a["coins"].update(symbols=["SPY"]), "instrument"),
    (lambda a: a["coins"]["execution"].pop("instrument"), "execution"),
    (lambda a: a["active"]["strategy"].update(news_blackout="yes"), "news_blackout"),
    (lambda a: a["bybit"].update(id_tag="C"), "id_tag"),
])
def test_account_validation(cfg, change, match):
    bad = copy.deepcopy(cfg)
    change(bad["accounts"])
    with pytest.raises(ValueError, match=match):
        validate_config(bad)


def test_news_config_validation(cfg):
    with pytest.raises(ValueError, match="news"):
        validate_config({key: value for key, value in cfg.items() if key != "news"})
    for change, match in (({"before_min": -1}, "before_min"), ({"after_min": "30"}, "after_min"),
                          ({"impacts": []}, "impacts")):
        with pytest.raises(ValueError, match=match):
            validate_config(dict(cfg, news=dict(cfg["news"], **change)))
    accounts = resolve_accounts(cfg)
    assert [accounts[name]["strategy"]["news_blackout"] for name in accounts] == [True, False, True, True]


def test_session_start_news_line_only_with_a_source():
    info = {"date": "2026-12-04", "day_type": "regular", "fx": "58.000", "symbols": {}, "blackouts": "",
            "news": "08:15-09:00 Average Hourly Earnings m/m / Non-Farm Employment Change", "news_source": "feed",
            "news_accounts": "Careful, Coins.ph"}
    text = format_session_start(info)
    assert text.endswith("News today (feed): 08:15-09:00 Average Hourly Earnings m/m / Non-Farm Employment Change "
                         "| rule on: Careful, Coins.ph")
    assert "News today" not in format_session_start(dict(info, news_source=None))


def test_backup_config_validation(cfg):
    data = cfg["data"]
    assert data["backup"] == {"min_overlap_bars": 10, "max_gap_pct": 2.0, "max_twelvedata_calls": 450}
    no_td = {k: v for k, v in data.items() if k not in ("twelvedata", "backup")}
    with pytest.raises(ValueError, match="XAU.source twelvedata needs data.twelvedata"):
        validate_config(dict(cfg, data=no_td))
    validate_config(dict(cfg, data=no_td, instruments={k: v for k, v in cfg["instruments"].items() if k != "XAU"},
                         accounts={k: v for k, v in cfg["accounts"].items() if k not in ("coins", "bybit")}))
    backup = data["backup"]
    for change, match in (({"twelvedata": None}, "needs data.twelvedata"),
                          ({"twelvedata": {"base_url": "https://x", "warmup_days": 3}}, "api_key_env"),
                          ({"twelvedata": dict(data["twelvedata"], warmup_days=4)}, "warmup_days"),
                          ({"backup": dict(backup, min_overlap_bars=0)}, "min_overlap_bars"),
                          ({"backup": dict(backup, min_overlap_bars=61)}, "min_overlap_bars"),
                          ({"backup": dict(backup, max_gap_pct=0)}, "max_gap_pct"),
                          ({"backup": dict(backup, max_twelvedata_calls=0)}, "max_twelvedata_calls")):
        with pytest.raises(ValueError, match=match):
            validate_config(dict(cfg, data=dict(data, **change)))
    xau = dict(cfg["instruments"]["XAU"], source="polygon")
    with pytest.raises(ValueError, match="XAU.source"):
        validate_config(dict(cfg, instruments=dict(cfg["instruments"], XAU=xau)))
    spy = dict(cfg["instruments"]["SPY"], source_symbols={"yahoo": "SPY", "polygon": "SPY"})
    with pytest.raises(ValueError, match="source_symbols"):
        validate_config(dict(cfg, instruments=dict(cfg["instruments"], SPY=spy)))


def test_feed_switch_messages():
    now = 1795640100
    assert format_feed("GC=F", "twelvedata", "yahoo", now).startswith("**BACKUP GC=F** at ")
    assert "Yahoo failed; using Twelve Data bars" in format_feed("GC=F", "twelvedata", "yahoo", now)
    assert format_feed("GC=F", "yahoo", "yahoo", now).startswith("GC=F: back on Yahoo at ")
