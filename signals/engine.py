"""Session engine: poll closed 1m bars, decide on each closed 5m bar, simulate paper fills and exits.

Per symbol, new 1m bars become BAR events and newly completed in-window 5m buckets become DECIDE events at
T+5m; events run in time order (DECIDE before a BAR with the same timestamp). Live polling, warm-up and
restart backfill all use this one path, and state (last_ts / last_decision) makes it idempotent.
"""

from __future__ import annotations

import logging
import time

from signals import dashboard, notify, report
from signals.bars import completed_5m_buckets, merge_bars
from signals.paper import close_position, intrabar_exit, open_long, update_trailing
from signals.persist import git_checkpoint
from signals.regime import Regime, daily_regime
from signals.sessions import (active_blackout, day_windows, et_date, et_epoch, fmt_et, load_blackouts,
                              session_bounds)
from signals.sources import empty_bars, fetch_fx
from signals.store import iso
from signals.strategy import compute_features, decide

LOGGER = logging.getLogger(__name__)
KEEP_DAYS = 8
OFF = Regime(False, float("nan"), float("nan"), float("nan"))
PENDING_FEATURES = ["bar_ts", "regime_on", "regime_close", "sma200", "pct_vs_sma"]


def _round(value):
    return round(value, 6) if isinstance(value, float) else value


class Engine:
    def __init__(self, cfg: dict, source, store, notifier, clock=time.time, checkpoint=git_checkpoint,
                 announce: bool = True, mode: str = "session") -> None:
        self.cfg, self.source, self.store, self.notifier, self.clock = cfg, source, store, notifier, clock
        self.checkpoint, self.announce, self.mode = checkpoint, announce, mode
        self.symbols = list(cfg["instruments"])
        self.bars = {symbol: empty_bars() for symbol in self.symbols}
        self.data_time: dict[str, int | None] = dict.fromkeys(self.symbols)
        self.regimes = dict.fromkeys(self.symbols, OFF)
        self.stale = dict.fromkeys(self.symbols, False)
        self.last_stale_alert: dict[str, float | None] = dict.fromkeys(self.symbols)
        self.last_eval: dict[str, tuple | None] = dict.fromkeys(self.symbols)
        self.max_lag = dict.fromkeys(self.symbols, 0.0)
        self.trades_today: dict[str, list] = {symbol: [] for symbol in self.symbols}
        self.counts = {"decisions": 0, "buys": 0, "sells": 0, "fetch_errors": 0}
        self.state: dict = {}
        self.windows: dict = {}
        self.blackouts: list = []
        self.fx: float | None = None
        self.today = None
        self.keep_from = 0
        self.started = self.last_checkpoint = self.last_digest = None

    # ----- lifecycle -------------------------------------------------------------------------------------
    def warm_up(self) -> None:
        """Load state, FX, daily regimes and ~5 days of 1m bars, then replay anything missed since last run."""
        now = self.clock()
        self.started = self.last_checkpoint = self.last_digest = now
        self.today = et_date(now)
        # History starts at a fixed ET midnight so indicator seeding is identical across restarts.
        self.keep_from = et_epoch(self.today, "00:00") - KEEP_DAYS * 86400
        self.windows = day_windows(self.today, self.cfg)
        self.blackouts = load_blackouts(self.cfg["schedule"]["event_blackouts_file"])
        self.state = self.store.load_state(self.symbols, self.cfg["paper"]["starting_equity_php_per_symbol"])
        self.fx = self._fetch_fx()
        for symbol in self.symbols:
            st = self.state["symbols"][symbol]
            if st["day"] != self.today.isoformat():
                st.update(day=self.today.isoformat(), entries_today=0)
            try:
                daily = self.source.fetch_daily(self._source_symbol(symbol), self.cfg["data"]["daily_range"])
                self.regimes[symbol] = daily_regime(daily, self.today, self.cfg["regime"]["sma_period"],
                                                    self.cfg["regime"]["band_pct"])
            except Exception as exc:  # noqa: BLE001 - any source failure keeps the regime OFF (fail safe)
                self.counts["fetch_errors"] += 1
                LOGGER.error("%s daily fetch failed (%s); regime OFF.", symbol, exc)
            self._poll(symbol, now, warm=True)
        self.store.save_state(self.state)
        if self.announce:
            self.notifier.log(notify.format_session_start(self._session_info()))

    def on_minute(self, now: float | None = None) -> None:
        now = self.clock() if now is None else now
        for symbol in self.symbols:
            if self._polling(symbol, now):
                self._poll(symbol, now)
        if now - self.last_checkpoint >= self.cfg["schedule"]["checkpoint_every_min"] * 60:
            self._checkpoint("Periodic signal checkpoint")
        if self.announce and now - self.last_digest >= self.cfg["notify"]["digest_every_min"] * 60:
            self.last_digest = now
            self.notifier.log(notify.format_digest(self._digest_info(now)))

    def finish(self, status: str = "ok") -> None:
        """Persist state and bars, log the run, write the report, post the summary and checkpoint."""
        now = self.clock()
        self._archive()
        self.store.save_state(self.state)
        lags = ";".join(f"{symbol}:{self.max_lag[symbol]:.0f}" for symbol in self.symbols)
        self.store.append_run({"started_utc": iso(self.started), "ended_utc": iso(now), "mode": self.mode,
                               "fx_rate": self.fx, "max_lag_s": lags, "status": status, **self.counts})
        try:
            report.write_report(self.store, self.cfg)
        except Exception as exc:  # noqa: BLE001 - a report bug must not lose the session's data
            LOGGER.exception("Report failed: %s", exc)
        if self.announce:
            self.notifier.log(notify.format_session_end(self._end_info()))
        self._checkpoint("Signal session end")

    # ----- data ------------------------------------------------------------------------------------------
    def _source_symbol(self, symbol: str) -> str:
        return self.cfg["instruments"][symbol]["source_symbols"][self.source.name]

    def _fetch_fx(self) -> float | None:
        try:
            self.state["fx_rate"] = fetch_fx(self.source, self.cfg["data"]["fx_symbol"])
            LOGGER.info("USD/PHP rate %.4f", self.state["fx_rate"])
        except Exception as exc:  # noqa: BLE001
            self.counts["fetch_errors"] += 1
            LOGGER.error("FX fetch failed (%s); using last saved rate %s.", exc, self.state.get("fx_rate"))
        return self.state.get("fx_rate")

    def _polling(self, symbol: str, now: float) -> bool:
        window = self.windows.get(symbol)
        if window is None:
            return False
        sched, inst = self.cfg["schedule"], self.cfg["instruments"][symbol]
        tail = (inst["max_data_lag_min"] + sched["poll_tail_min"]) * 60
        return window.open - sched["poll_lead_min"] * 60 <= now <= window.close + tail

    def _poll(self, symbol: str, now: float, warm: bool = False) -> None:
        bars = self.bars[symbol]
        start = None if warm or bars.empty else int(bars["ts"].iloc[-1]) - self.cfg["data"]["poll_overlap_min"] * 60
        try:
            batch = self.source.fetch_1m(self._source_symbol(symbol), start)
        except Exception as exc:  # noqa: BLE001 - network/HTTP/schema errors all mean "stale"
            self.counts["fetch_errors"] += 1
            self._mark_stale(symbol, now, str(exc))
            return
        merged = merge_bars(bars, batch.bars)
        self.bars[symbol] = merged.loc[merged["ts"] >= self.keep_from].reset_index(drop=True)
        self.data_time[symbol] = max(self.data_time[symbol] or 0, batch.data_time)
        lag = now - self.data_time[symbol]
        window = self.windows.get(symbol)
        if window and window.open + 300 <= now <= window.close:
            self.max_lag[symbol] = max(self.max_lag[symbol], lag)
            limit = (self.cfg["instruments"][symbol]["max_data_lag_min"] + 2) * 60
            if lag > limit:
                self._mark_stale(symbol, now, f"data {lag / 60:.1f} min old")
            elif self.stale[symbol]:
                self.stale[symbol] = False
                LOGGER.info("%s data is fresh again.", symbol)
        self.process_new_bars(symbol)

    def _mark_stale(self, symbol: str, now: float, reason: str) -> None:
        self.stale[symbol] = True
        LOGGER.warning("%s STALE: %s", symbol, reason)
        last = self.last_stale_alert[symbol]
        if last is None or now - last >= self.cfg["data"]["stale_alert_every_min"] * 60:
            self.last_stale_alert[symbol] = now
            self.notifier.alert(notify.format_stale(symbol, reason, now))

    # ----- events ----------------------------------------------------------------------------------------
    def process_new_bars(self, symbol: str) -> None:
        """Run BAR and DECIDE events newer than the saved cursors, in time order."""
        st, bars, data_time = self.state["symbols"][symbol], self.bars[symbol], self.data_time[symbol]
        if bars.empty or data_time is None:
            return
        new = bars if st["last_ts"] is None else bars.loc[bars["ts"] > st["last_ts"]]
        events = [(int(row.ts), 1, row._asdict()) for row in new.itertuples(index=False)]
        window = self.windows.get(symbol)
        if window:
            buckets = completed_5m_buckets(bars.loc[bars["ts"] >= window.open], data_time)["ts"]
            last = st["last_decision"] if st["last_decision"] is not None else -1
            due = buckets[(buckets >= window.open) & (buckets + 300 <= window.close) & (buckets > last)]
            events += [(int(ts) + 300, 0, int(ts)) for ts in due]
        for _, kind, payload in sorted(events, key=lambda event: (event[0], event[1])):
            if kind == 0:
                self._decide(symbol, payload)
            else:
                self._on_bar(symbol, payload)
                st["last_ts"] = int(payload["ts"])
        if events:
            self.store.save_state(self.state)

    def _decide(self, symbol: str, bar_ts: int) -> None:
        st, inst, strat = self.state["symbols"][symbol], self.cfg["instruments"][symbol], self.cfg["strategy"]
        window, decision_ts = self.windows[symbol], bar_ts + 300
        st["last_decision"] = bar_ts
        features = compute_features(self.bars[symbol], decision_ts, window, inst, self.cfg, self.regimes[symbol])
        if features is None:
            return
        now = self.clock()
        pending = st["pending"]
        ctx = {"in_position": st["position"] is not None, "pending": pending is not None,
               "entries_today": st["entries_today"], "cooldown_until": st["cooldown_until"],
               "blackout": active_blackout(self.blackouts, decision_ts), "now": now, "window": window,
               "max_data_lag_min": inst["max_data_lag_min"], "cash_php": st["cash_php"],
               "min_fee_php": self.cfg["paper"]["min_fee_php"], "fx": self.fx}
        out = decide(features, ctx, strat)
        if out["action"] == "BUY":
            st["pending"] = {"side": "BUY", "decision_ts": decision_ts, "atr": features["atr"],
                             "lag_s": now - decision_ts, "score": out["score"], "parts": out["parts"],
                             "features": {key: features[key] for key in PENDING_FEATURES}}
        elif out["action"] == "SELL" and pending is None:
            st["pending"] = {"side": "SELL", "decision_ts": decision_ts, "reason": out["reason"]}
        self.counts["decisions"] += 1
        self.last_eval[symbol] = (features, out)
        row = {key: _round(value) for key, value in features.items()}
        row.update(decision_ts=iso(decision_ts), bar_ts=iso(bar_ts), symbol=symbol, data_lag_s=round(now - decision_ts),
                   score=out["score"], parts=";".join(f"{k}:{v}" for k, v in out["parts"].items()),
                   failed_gates=";".join(out["failed_gates"]), action=out["action"], bias=out["bias"],
                   source=self.source.name)
        self.store.append_signal(row)

    def _on_bar(self, symbol: str, bar: dict) -> None:
        st, ts = self.state["symbols"][symbol], int(bar["ts"])
        pending = st["pending"]
        if pending and ts >= pending["decision_ts"]:
            st["pending"] = None
            if pending["side"] == "BUY":
                timeout = self.cfg["paper"]["fill_timeout_min"] * 60
                if st["position"] is None and ts - pending["decision_ts"] <= timeout:
                    self._open(symbol, pending, bar)
                else:
                    LOGGER.info("%s pending BUY from %s cancelled (no bar within timeout).", symbol,
                                fmt_et(pending["decision_ts"]))
            elif st["position"] is not None:
                late = ts >= st["position"]["window_close"]
                self._close(symbol, bar["open"], ts, "EOD_LATE" if late else pending["reason"])
                return
        pos = st["position"]
        if pos is None:
            return
        if ts >= pos["flatten_at"]:
            self._close(symbol, bar["open"], ts, "EOD" if ts < pos["window_close"] else "EOD_LATE")
            return
        hit = intrabar_exit(pos, bar)
        if hit:
            self._close(symbol, hit[0], ts, hit[1])
        else:
            st["position"] = update_trailing(pos, bar, self.cfg["risk"])

    def _open(self, symbol: str, pending: dict, bar: dict) -> None:
        st, inst, window = self.state["symbols"][symbol], self.cfg["instruments"][symbol], self.windows.get(symbol)
        if window is None or self.fx is None:
            LOGGER.warning("%s BUY skipped: no window or FX rate.", symbol)
            return
        ts = int(bar["ts"])
        trade_id = f"{symbol}-{fmt_et(ts, '%Y%m%d')}-{st['trade_seq'] + 1}"
        pos = open_long(st["cash_php"], bar["open"], self.fx, pending["atr"], ts, pending["decision_ts"],
                        symbol=symbol, trade_id=trade_id, score=pending["score"], costs=inst["costs"],
                        risk=self.cfg["risk"], paper=self.cfg["paper"], flatten_at=window.flatten_at,
                        window_close=window.close)
        if pos is None:
            LOGGER.warning("%s BUY skipped: insufficient cash.", symbol)
            return
        st["trade_seq"] += 1
        st["cash_php"] -= pos["notional_php"] + pos["entry_fee"]
        st["position"] = pos
        st["entries_today"] += 1
        self.counts["buys"] += 1
        decision = {"score": pending["score"], "parts": pending["parts"]}
        self.notifier.alert(notify.format_buy(
            symbol, pos, pending["features"], decision, weights=self.cfg["strategy"]["weights"],
            lag_s=pending["lag_s"], lag_note=inst.get("lag_note", ""),
            entries_today=st["entries_today"], max_entries=self.cfg["strategy"]["max_entries_per_day"],
            atr_mult=self.cfg["risk"]["atr_mult"]))
        self._checkpoint(f"Paper BUY {symbol}")

    def _close(self, symbol: str, raw_exit: float, ts: int, reason: str) -> None:
        st, strat = self.state["symbols"][symbol], self.cfg["strategy"]
        record, cash_back = close_position(st["position"], raw_exit, ts, reason,
                                           self.cfg["instruments"][symbol]["costs"], self.cfg["paper"])
        st["cash_php"] += cash_back
        st["position"] = None
        st["pending"] = None
        cooldown = strat["cooldown_after_stop_min"] if reason == "STOP" else strat["cooldown_min"]
        st["cooldown_until"] = ts + cooldown * 60
        self.store.append_trade(record)
        self.counts["sells"] += 1
        self.trades_today[symbol].append(record)
        stats = report.running_stats(self.store.load_trades(), symbol)
        self.notifier.alert(notify.format_sell(record, st["cash_php"], stats))
        self._checkpoint(f"Paper SELL {symbol} {reason}")

    # ----- persistence and summaries -----------------------------------------------------------------------
    def _archive(self) -> None:
        for symbol, window in self.windows.items():
            bars = self.bars[symbol]
            rows = bars.loc[(bars["ts"] >= window.open) & (bars["ts"] < window.close)]
            self.store.archive_bars(symbol, self.today.isoformat(), rows)

    def _checkpoint(self, message: str) -> None:
        self._archive()
        self.store.save_state(self.state)
        try:
            dashboard.write_dashboard(self.store, self.cfg, self.clock())
        except Exception as exc:  # noqa: BLE001 - a dashboard bug must never block the data push
            LOGGER.exception("Dashboard update failed: %s", exc)
        self.checkpoint(str(self.store.root), message)
        self.last_checkpoint = self.clock()

    def equity(self, symbol: str) -> float:
        st = self.state["symbols"][symbol]
        pos, bars = st["position"], self.bars[symbol]
        if pos is None:
            return st["cash_php"]
        last = float(bars["close"].iloc[-1]) if not bars.empty else pos["entry_fill"]
        return st["cash_php"] + pos["qty"] * last * pos["fx_rate"]

    def _position_text(self, symbol: str) -> str:
        pos = self.state["symbols"][symbol]["position"]
        if pos is None:
            return "flat"
        return f"long {pos['qty']:.6f} @ {pos['entry_fill']:,.2f} stop {pos['stop']:,.2f}"

    def _session_info(self) -> dict:
        symbols = {}
        for symbol, window in self.windows.items():
            regime = self.regimes[symbol]
            symbols[symbol] = {
                "window": f"{fmt_et(window.open)}-{fmt_et(window.close)}",
                "entries": f"{fmt_et(window.entry_start)}-{fmt_et(window.entry_end)}",
                "flatten": fmt_et(window.flatten_at),
                "regime": notify.regime_line({"regime_on": regime.on, "regime_close": regime.close,
                                              "sma200": regime.sma, "pct_vs_sma": regime.pct}),
            }
        bounds = session_bounds(self.cfg["schedule"]["trading_calendar"], self.today)
        day_type = "early close" if bounds and fmt_et(bounds[1]) < "16:00" else "regular"
        day_start = et_epoch(self.today, "00:00")
        names = sorted({item["name"] for item in self.blackouts
                        if item["start"] < day_start + 86400 and item["end"] > day_start})
        return {"date": self.today.isoformat(), "day_type": day_type, "symbols": symbols,
                "fx": f"{self.fx:.3f}" if self.fx else "unavailable", "blackouts": ", ".join(names)}

    def _digest_info(self, now: float) -> dict:
        symbols = {}
        for symbol in self.symbols:
            features, out = self.last_eval[symbol] or ({}, {})
            data_time = self.data_time[symbol]
            symbols[symbol] = {
                "close": f"{features['close']:,.2f}" if features else "n/a",
                "score": out.get("score", "n/a"), "bias": out.get("bias", ""),
                "position": self._position_text(symbol), "equity": self.equity(symbol),
                "lag": f"{now - data_time:.0f}s" if data_time else "n/a",
                "status": "STALE" if self.stale[symbol] else "ok",
            }
        return {"time": fmt_et(now), "symbols": symbols}

    def _end_info(self) -> dict:
        symbols = {symbol: {"equity": self.equity(symbol), "trades": len(self.trades_today[symbol]),
                            "net": sum(t.net_pnl_php for t in self.trades_today[symbol]),
                            "position": self._position_text(symbol)} for symbol in self.symbols}
        return {"date": self.today.isoformat() if self.today else "", "symbols": symbols, **self.counts}
