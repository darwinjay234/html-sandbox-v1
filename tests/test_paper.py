import pytest

from signals.paper import (close_position, entry_notional, equity_php, fill_price, intrabar_exit, open_long,
                           open_position, unrealized_php, update_trailing)

COSTS = {"spread_bps": 1, "slippage_bps": 2}


def position(cfg, raw_open=100.0, atr=1.0, cash=500.0, fx=50.0, **paper):
    return open_long(cash, raw_open, fx, atr, ts=1000, decision_ts=960, symbol="SPY", trade_id="SPY-1", score=8,
                     costs=COSTS, risk=cfg["risk"], paper={**cfg["paper"], **paper}, flatten_at=10_000,
                     window_close=20_000)


def short(cfg, raw_open=100.0, atr=1.0, cash=500.0, fx=50.0, **paper):
    return open_position("SHORT", cash, raw_open, fx, atr, ts=1000, decision_ts=960, symbol="SPY", trade_id="SPY-A1",
                         score=8, costs=COSTS, risk=cfg["risk"], paper={**cfg["paper"], **paper}, flatten_at=10_000,
                         window_close=20_000, account="active", threshold=6, regime_on=False)


def bar(o, h, l, c, ts=1060):
    return {"ts": ts, "open": o, "high": h, "low": l, "close": c, "volume": 1.0}


def test_fill_costs():
    assert fill_price(100.0, "BUY", 2, 1) == pytest.approx(100.025)
    assert fill_price(100.0, "SELL", 2, 1) == pytest.approx(99.975)


def test_php_fee_and_qty_solve(cfg):
    pos = position(cfg)
    assert pos["entry_fill"] == pytest.approx(100.025)
    assert pos["entry_fee"] == pytest.approx(25.0)
    assert pos["qty"] * pos["entry_fill"] * 50 + pos["entry_fee"] == pytest.approx(500.0)
    # Percentage fee above the minimum: N + N * rate = cash.
    assert entry_notional(500.0, {"fee_rate": 0.01, "min_fee_php": 1}) == pytest.approx(500 / 1.01)
    pct = position(cfg, fee_rate=0.01, min_fee_php=1)
    assert pct["notional_php"] + pct["entry_fee"] == pytest.approx(500.0)
    assert pct["entry_fee"] == pytest.approx(pct["notional_php"] * 0.01)


def test_insufficient_cash(cfg):
    assert position(cfg, cash=25.0) is None
    assert position(cfg, cash=10.0) is None


def test_risk_stop_and_target(cfg):
    pos = position(cfg, atr=1.0)
    assert pos["risk_per_unit"] == pytest.approx(1.5)
    assert pos["stop0"] == pytest.approx(100.025 - 1.5)
    assert pos["tp"] == pytest.approx(100.025 + 3.0)
    tiny = position(cfg, atr=0.001)                   # 10 bp floor
    assert tiny["risk_per_unit"] == pytest.approx(100.025 * 0.001)
    no_tp = open_long(500, 100, 50, 1, 1000, 960, symbol="SPY", trade_id="x", score=8, costs=COSTS,
                      risk={**cfg["risk"], "take_profit_r": None}, paper=cfg["paper"], flatten_at=0, window_close=0)
    assert no_tp["tp"] is None


def test_stop_gap_fills_at_open(cfg):
    pos = position(cfg)
    assert intrabar_exit(pos, bar(97.0, 97.5, 96.0, 97.0)) == (97.0, "STOP")
    assert intrabar_exit(pos, bar(99.0, 99.5, 98.0, 99.0)) == (pytest.approx(pos["stop"]), "STOP")


def test_take_profit_and_stop_wins_ties(cfg):
    pos = position(cfg)
    assert intrabar_exit(pos, bar(101.0, 104.0, 100.5, 103.0)) == (pytest.approx(pos["tp"]), "TP")
    assert intrabar_exit(pos, bar(100.0, 104.0, 98.0, 100.0))[1] == "STOP"
    assert intrabar_exit(pos, bar(100.0, 100.5, 99.5, 100.0)) is None


def test_breakeven_then_trail(cfg):
    pos = position(cfg, atr=1.0)                      # fill 100.025, risk 1.5, trail 2 x ATR
    pos = update_trailing(pos, bar(100.0, 101.0, 99.8, 100.9), cfg["risk"])
    assert not pos["breakeven"] and pos["stop"] == pytest.approx(pos["stop0"])
    pos = update_trailing(pos, bar(101.0, 101.6, 100.9, 101.5), cfg["risk"])   # HH >= fill + 1R
    assert pos["breakeven"] and pos["stop"] == pytest.approx(100.025)
    pos = update_trailing(pos, bar(101.5, 102.6, 101.4, 102.5), cfg["risk"])
    assert pos["stop"] == pytest.approx(102.6 - 2.0)
    pos = update_trailing(pos, bar(102.0, 102.2, 101.0, 101.2), cfg["risk"])   # never lowered
    assert pos["stop"] == pytest.approx(100.6)
    assert intrabar_exit(pos, bar(101.0, 101.0, 100.5, 100.6)) == (pytest.approx(100.6), "TRAIL")


def test_close_position_r_and_net_r(cfg):
    pos = position(cfg, atr=1.0)
    record, cash_back = close_position(pos, 103.0, ts_exit := 1000 + 30 * 60, "TP", COSTS, cfg["paper"])
    exit_fill = 103.0 * (1 - 0.00025)
    gross = pos["qty"] * (exit_fill - pos["entry_fill"]) * 50
    assert record.exit_fill == pytest.approx(exit_fill)
    assert record.gross_pnl_php == pytest.approx(gross)
    assert record.fees_php == pytest.approx(50.0)
    assert record.net_pnl_php == pytest.approx(gross - 50.0)
    assert record.r_multiple == pytest.approx((exit_fill - pos["entry_fill"]) / 1.5)
    assert record.net_r == pytest.approx((gross - 50) / (pos["qty"] * 1.5 * 50))
    assert record.minutes_held == 30 and record.exit_ts == ts_exit
    assert cash_back == pytest.approx(pos["qty"] * exit_fill * 50 - 25.0)
    assert record.mfe_r == pytest.approx((103.0 - pos["entry_fill"]) / 1.5)


def test_short_open_fill_stop_and_target(cfg):
    pos = short(cfg, atr=1.0)
    assert pos["side"] == "SHORT" and pos["entry_fill"] == pytest.approx(99.975)          # sold below raw
    assert pos["stop0"] == pos["stop"] == pytest.approx(99.975 + 1.5)
    assert pos["tp"] == pytest.approx(99.975 - 3.0)
    assert pos["entry_fee"] == pytest.approx(25.0) and pos["notional_php"] == pytest.approx(475.0)


def test_zero_min_fee_uses_all_cash(cfg):
    pos = short(cfg, min_fee_php=0)
    assert pos["notional_php"] == 500.0 and pos["entry_fee"] == 0.0
    record, cash_back = close_position(pos, 100.0, 2000, "TIME", COSTS, {**cfg["paper"], "min_fee_php": 0})
    assert record.fees_php == 0.0 and record.net_pnl_php == record.gross_pnl_php
    assert cash_back == pytest.approx(500.0 + record.gross_pnl_php)


def test_short_intrabar_exit(cfg):
    pos = short(cfg)                                     # stop 101.475, tp 96.975
    assert intrabar_exit(pos, bar(100.0, 101.6, 99.5, 101.0)) == (pytest.approx(pos["stop"]), "STOP")
    assert intrabar_exit(pos, bar(102.0, 102.5, 101.8, 102.0)) == (102.0, "STOP")      # gap up: fill at open
    assert intrabar_exit(pos, bar(98.0, 98.5, 96.5, 97.0)) == (pytest.approx(pos["tp"]), "TP")
    assert intrabar_exit(pos, bar(100.0, 102.0, 96.0, 100.0))[1] == "STOP"            # stop wins the tie
    assert intrabar_exit(pos, bar(100.0, 100.5, 99.5, 100.0)) is None


def test_short_breakeven_then_trail(cfg):
    pos = short(cfg, atr=1.0)                            # fill 99.975, risk 1.5, trail 2 x ATR
    pos = update_trailing(pos, bar(99.5, 99.6, 99.0, 99.2), cfg["risk"])
    assert not pos["breakeven"] and pos["stop"] == pytest.approx(pos["stop0"])
    pos = update_trailing(pos, bar(99.0, 99.1, 98.4, 98.5), cfg["risk"])               # LL <= fill - 1R
    assert pos["breakeven"] and pos["stop"] == pytest.approx(99.975)
    pos = update_trailing(pos, bar(98.0, 98.1, 97.4, 97.5), cfg["risk"])
    assert pos["stop"] == pytest.approx(97.4 + 2.0)
    pos = update_trailing(pos, bar(98.0, 99.0, 97.9, 98.8), cfg["risk"])               # never raised
    assert pos["stop"] == pytest.approx(99.4)
    assert intrabar_exit(pos, bar(99.0, 99.5, 98.9, 99.4)) == (pytest.approx(99.4), "TRAIL")


def test_close_short_position(cfg):
    pos = short(cfg, atr=1.0)
    pos = update_trailing(pos, bar(99.5, 100.5, 98.0, 98.5), cfg["risk"])
    record, cash_back = close_position(pos, 97.0, 1000 + 30 * 60, "TP", COSTS, cfg["paper"])
    exit_fill = 97.0 * (1 + 0.00025)                    # bought back above raw
    gross = pos["qty"] * (pos["entry_fill"] - exit_fill) * 50
    assert record.side == "SHORT" and record.account == "active" and record.entry_threshold == 6
    assert record.regime_on is False
    assert record.exit_fill == pytest.approx(exit_fill) and record.gross_pnl_php == pytest.approx(gross)
    assert record.net_pnl_php == pytest.approx(gross - 50.0)
    assert record.r_multiple == pytest.approx((pos["entry_fill"] - exit_fill) / 1.5)
    assert record.net_r == pytest.approx((gross - 50) / (pos["qty"] * 1.5 * 50))
    assert record.mfe_r == pytest.approx((pos["entry_fill"] - 97.0) / 1.5)            # low 97.0 at the exit
    assert record.mae_r == pytest.approx((pos["entry_fill"] - 100.5) / 1.5)
    assert cash_back == pytest.approx(475.0 + gross - 25.0)


def test_long_cash_and_equity_match_old_formulas(cfg):
    pos = position(cfg)
    _, cash_back = close_position(pos, 103.0, 2000, "TP", COSTS, cfg["paper"])
    exit_fill = 103.0 * (1 - 0.00025)
    assert cash_back == pytest.approx(pos["qty"] * exit_fill * 50 - 25.0, rel=1e-12)
    assert equity_php(0.0, pos, 102.0) == pytest.approx(pos["qty"] * 102.0 * 50, rel=1e-12)
    assert equity_php(123.0, None, 102.0) == 123.0
    sh = short(cfg)
    assert unrealized_php(sh, 99.0) == pytest.approx(sh["qty"] * (sh["entry_fill"] - 99.0) * 50)
    assert equity_php(0.0, sh, 99.0) == pytest.approx(475.0 + unrealized_php(sh, 99.0))


def test_legacy_position_without_side_is_long(cfg):
    legacy = {key: value for key, value in position(cfg).items() if key not in ("side", "notional_php", "account")}
    assert intrabar_exit(legacy, bar(97.0, 97.5, 96.0, 97.0)) == (97.0, "STOP")
    record, cash_back = close_position(legacy, 103.0, 2000, "TP", COSTS, cfg["paper"])
    assert record.side == "LONG" and record.account == "careful"
    assert cash_back == pytest.approx(legacy["qty"] * 103.0 * (1 - 0.00025) * 50 - 25.0)
    assert equity_php(0.0, legacy, 100.0) == pytest.approx(legacy["qty"] * 100.0 * 50)
