import pandas as pd
import pytest

from signals.paper import TradeRecord
from signals.report import (build_report, prepare_trades, running_stats, signal_quality, summary_frame, trade_stats,
                            write_report)
from signals.store import Store
from tests.conftest import et

GROSS = [10.0, -5.0, 20.0, -5.0]
NET = [5.0, -10.0, 15.0, -10.0]
R = [1.0, -0.5, 2.0, -0.5]
NET_R = [0.5, -1.0, 1.5, -1.0]
EXITS = [("2026-11-24", "10:30"), ("2026-11-24", "11:30"), ("2026-11-25", "10:30"), ("2026-11-25", "14:30")]


def known_trades(store: Store) -> None:
    for i, ((day, hhmm), gross, net, r, net_r) in enumerate(zip(EXITS, GROSS, NET, R, NET_R)):
        exit_ts = et(day, hhmm)
        store.append_trade(TradeRecord(
            trade_id=f"SPY-{i}", symbol="SPY" if i < 3 else "GC=F", side="LONG", entry_decision_ts=exit_ts - 1800,
            entry_ts=exit_ts - 1800, entry_fill=100.0, qty=0.1, fx_rate=50.0, stop0=99.0, tp=102.0,
            risk_per_unit=1.0, exit_ts=exit_ts, exit_fill=100.0 + r, exit_reason="TP" if r > 0 else "STOP",
            gross_pnl_php=gross, fees_php=gross - net, net_pnl_php=net, r_multiple=r, net_r=net_r, mfe_r=2.0,
            mae_r=-0.5, minutes_held=30.0, entry_score=8 if r > 0 else 7))


def active_trades(store: Store) -> None:
    """Two fee-free Active trades: a winning SHORT (regime ON, so not aligned) and a losing LONG."""
    for i, (side, gross, r, regime) in enumerate([("SHORT", 8.0, 1.6, True), ("LONG", -2.0, -0.4, True)]):
        exit_ts = et("2026-11-25", "11:00") + 3600 * i
        store.append_trade(TradeRecord(
            trade_id=f"SPY-20261125-A{i + 1}", symbol="SPY", side=side, entry_decision_ts=exit_ts - 1800,
            entry_ts=exit_ts - 1800, entry_fill=100.0, qty=0.1, fx_rate=50.0, stop0=101.0, tp=98.0,
            risk_per_unit=1.0, exit_ts=exit_ts, exit_fill=100.0, exit_reason="TP" if gross > 0 else "TIME",
            gross_pnl_php=gross, fees_php=0.0, net_pnl_php=gross, r_multiple=r, net_r=r, mfe_r=2.0, mae_r=-0.5,
            minutes_held=30.0, entry_score=7, account="active", entry_threshold=6 + i, regime_on=regime))


def test_trade_stats_gross_and_net():
    days = pd.Series([d for d, _ in EXITS])
    gross = trade_stats(pd.Series(GROSS), pd.Series(R), days, 1000.0)
    assert gross["n"] == 4 and gross["win_rate"] == 0.5
    assert gross["avg_win_php"] == 15.0 and gross["avg_loss_php"] == -5.0
    assert gross["expectancy_php"] == 5.0 and gross["expectancy_r"] == 0.5
    assert gross["profit_factor"] == 3.0
    assert gross["max_dd_php"] == 5.0 and gross["max_dd_r"] == 0.5
    assert gross["pct_positive_days"] == 1.0
    assert gross["ci_flag"] == "insufficient sample"
    se = pd.Series(R).std(ddof=1) / 2
    assert gross["ci95_low_r"] == pytest.approx(0.5 - 1.96 * se)
    assert pd.isna(gross["sharpe"])                       # fewer than 20 days
    net = trade_stats(pd.Series(NET), pd.Series(NET_R), days, 1000.0)
    assert net["win_rate"] == 0.5 and net["expectancy_php"] == 0.0 and net["profit_factor"] == 1.0
    assert net["max_dd_php"] == 10.0 and net["max_dd_r"] == 1.0
    assert net["pct_positive_days"] == 0.5


def test_significance_flags():
    days = pd.Series(range(40))
    strong = trade_stats(pd.Series([1.0, 2.0] * 20), pd.Series([1.0, 2.0] * 20), days, 1000.0)
    assert strong["ci_flag"] == "significant"
    noise = trade_stats(pd.Series([1.0, -1.0] * 20), pd.Series([1.0, -1.0] * 20), days, 1000.0)
    assert noise["ci_flag"] == "not significant" and noise["sharpe"] == pytest.approx(0.0)


def test_report_files_from_known_trades(tmp_path, cfg):
    store = Store(tmp_path)
    known_trades(store)
    assert running_stats(store.load_trades(), "SPY") == {"n": 3, "win_rate": pytest.approx(2 / 3),
                                                        "expectancy_php": pytest.approx(10 / 3)}
    write_report(store, cfg)
    text = (tmp_path / "reports" / "latest.md").read_text(encoding="utf-8")
    assert "| expectancy_php | 5.000 | 0.000 |" in text
    assert "### Careful: by exit reason" in text and "### Careful: by entry score" in text
    assert "insufficient sample" in text
    summary = pd.read_csv(tmp_path / "reports" / "summary.csv")
    assert set(summary["scope"]) == {"all", "SPY", "GC=F"}
    assert set(summary["account"]) == {"careful", "active", "coins", "bybit"}
    assert summary[summary["account"] == "coins"]["scope"].unique().tolist() == ["all"]   # no trades yet
    assert summary[summary["account"] == "bybit"]["scope"].unique().tolist() == ["all"]
    careful = summary[summary["account"] == "careful"]
    row = careful[(careful["scope"] == "all") & (careful["basis"] == "net")].iloc[0]
    assert row["n"] == 4 and row["total_php"] == pytest.approx(0.0)


def test_signal_quality_forward_returns(tmp_path, cfg):
    store = Store(tmp_path)
    day, start = "2026-11-25", et("2026-11-25", "10:00")
    bars = pd.DataFrame({"ts": [start + 60 * i for i in range(120)], "open": 100.0, "high": 100.0, "low": 100.0,
                         "close": [100.0 + 0.01 * i for i in range(120)], "volume": 1.0})
    store.archive_bars("SPY", day, bars)
    store.append_signal({"decision_ts": "2026-11-25T15:05:00Z", "bar_ts": "2026-11-25T15:00:00Z", "symbol": "SPY",
                         "score": 8, "failed_gates": "fresh", "action": "HOLD"})
    text, _ = build_report(store, cfg)
    # Decision 10:05 ET: base close at 10:04 = 100.04, +15m close at 10:19 = 100.19 -> ~15 bps.
    line = next(row for row in text.splitlines() if row.startswith("| S>=7 but gate failed"))
    assert "| 1 | 14.994 |" in line
    assert "| 2026-11-25 | SPY | 1.190 | 0.000 | 0.000 | 0.000 |" in text  # buy & hold 100.00 -> 101.19 (Coins.ph SPY simulated)
    assert "| day | symbol | buy&hold % | Careful net PHP | Active net PHP | Coins.ph net PHP |" in text


def test_min_fee_scenario_and_regime_alignment(tmp_path):
    store = Store(tmp_path)
    active_trades(store)
    trades = prepare_trades(store.load_trades(), 25.0)
    assert trades["net_with_min_fee_php"].tolist() == [8.0 - 50.0, -2.0 - 50.0]
    assert trades["net_with_min_fee_r"].tolist() == pytest.approx([-42.0 / 5.0, -52.0 / 5.0])
    assert trades["regime_aligned"].tolist() == [False, True]


def test_comparison_and_active_breakdowns(tmp_path, cfg):
    store = Store(tmp_path)
    known_trades(store)
    active_trades(store)
    text, summary = build_report(store, cfg)
    lines = text.splitlines()
    assert "## Careful vs Active vs Coins.ph vs Bybit (all symbols)" in text
    # Coins.ph and Bybit pay a fee rate, so they get no "net with min fee" column.
    assert "| metric | Careful net | Active net | Active net with min fee | Coins.ph net | Bybit net |" in lines
    assert next(line for line in lines if line.startswith("| N |")) == "| N | 4 | 2 | 2 | 0 | 0 |"
    assert next(line for line in lines if line.startswith("| total PHP |")) == \
        "| total PHP | 0.000 | 6.000 | -94.000 | n/a | n/a |"
    assert "Coins.ph XAU: live order-book prices when the alert fires" in text
    assert "Coins.ph other symbols (SPY) are simulated: instrument spread/slippage + fee 0.15%/side." in text
    assert "Bybit (XAU): model fills (instrument spread/slippage) + fee 0.055%/side." in text
    for title in ("## Active: by side", "## Active: by entry threshold", "## Active: by regime alignment"):
        assert title in text
    assert "| SHORT | 1 | 1.000 | 1.600 | 8.000 | -42.000 |" in lines
    assert "## Careful: by side" not in text
    active = summary[(summary["account"] == "active") & (summary["scope"] == "all")].set_index("basis")
    assert active.loc["net_with_min_fee", "total_php"] == pytest.approx(-94.0)


def test_signal_quality_signs_shorts():
    rows = pd.DataFrame({"score": [8, 8], "side": ["LONG", "SHORT"], "failed_gates": ["", ""],
                         "action": ["BUY", "SHORT"], "fwd_15m_bps": [10.0, -10.0], "fwd_30m_bps": [5.0, 5.0],
                         "fwd_60m_bps": [0.0, 0.0]})
    table = signal_quality(rows, 7)
    assert table[2] == ["7-10", 2, 10.0, 0.0, 0.0]      # the short's -10 bps move is a +10 bps gain


def test_venue_section_counts_legs_spread_and_basis(tmp_path, cfg):
    store = Store(tmp_path)
    t = et("2026-11-25", "10:00")
    store.archive_bars("XAU", "2026-11-25", pd.DataFrame({"ts": [t, t + 60], "open": [2000.0, 2010.0], "high": 2010.0,
                                                          "low": 2000.0, "close": 2005.0, "volume": 1.0}))
    for ts, mid in ((t + 3, 2000.0 * 58 * 0.99), (t + 63, 2010.0 * 58 * 0.99)):
        store.append_quote("XAUTPHP", "2026-11-25", {"ts": ts, "bid": mid * 0.999, "ask": mid * 1.001, "fx_rate": 58.0})
    for i, src in enumerate(["live/live", "live/model"]):
        exit_ts = t + 1800 * (i + 1)
        store.append_trade(TradeRecord(
            trade_id=f"XAU-20261125-C{i + 1}", symbol="XAU", side="LONG", entry_decision_ts=exit_ts - 900,
            entry_ts=exit_ts - 900, entry_fill=2000.0, qty=0.004, fx_rate=58.0, stop0=1994.0, tp=2012.0,
            risk_per_unit=6.0, exit_ts=exit_ts, exit_fill=2000.0, exit_reason="TIME", gross_pnl_php=-1.0, fees_php=1.5,
            net_pnl_php=-2.5, r_multiple=-0.1, net_r=-0.3, mfe_r=0.2, mae_r=-0.5, minutes_held=15.0, entry_score=7,
            account="coins", venue_entry_php=114000.0, venue_exit_php=113900.0, venue_qty=0.0044, venue_src=src))
    text, _ = build_report(store, cfg)
    lines = text.splitlines()
    assert "## Coins.ph: execution (XAUTPHP)" in text
    for row in ("| trades | 2 |", "| legs live / model | 3 / 1 |", "| fee per side | 0.15% |",
                "| mean fees per trade (PHP) | 1.500 |", "| quotes logged | 2 |", "| median spread (bp) | 20.000 |",
                "| median Coins.ph ÷ USD/PHP vs XAU (bp) | -100.000 |"):
        assert row in lines, row


def test_summary_counts_only_the_accounts_current_symbols():
    trades = prepare_trades(pd.DataFrame([
        {"trade_id": "GC=F-20261202-C1", "symbol": "GC=F", "account": "coins", "side": "LONG", "entry_ts":
         "2026-12-02T15:00:00Z", "exit_ts": "2026-12-02T15:30:00Z", "gross_pnl_php": 5.0, "net_pnl_php": 4.0,
         "r_multiple": 0.5, "net_r": 0.4, "qty": 0.004, "risk_per_unit": 6.0, "fx_rate": 58.0}]), 25.0)
    summary = summary_frame(trades, ["SPY", "GC=F", "XAU"], {"coins": 500.0}, {"coins": ["SPY", "XAU"]})
    assert summary[(summary["scope"] == "all") & (summary["basis"] == "net")]["n"].tolist() == [0]
