"""Load and validate config.yaml; every engine parameter comes from here."""

from __future__ import annotations

import re
from pathlib import Path

import yaml

PROJECT_ROOT = Path(__file__).resolve().parent.parent

REQUIRED = {
    "data": ["source", "hosts", "user_agent", "timeout_s", "retry_delays_s", "warmup_1m_range", "daily_range",
             "poll_overlap_min", "fx_symbol", "stale_alert_every_min"],
    "instruments": [],
    "regime": ["sma_period", "band_pct"],
    "indicators": ["ema_fast", "ema_slow", "rsi_period", "macd_fast", "macd_slow", "macd_signal", "atr_period",
                   "atr_gap_reset_min", "rvol_sessions", "rvol_min_sessions", "h1_ema"],
    "strategy": ["weights", "buy_score", "sell_score", "bullish_score", "rsi_zone", "rsi_max_entry",
                 "fresh_lookback_bars", "rvol_min", "atr_bps_range", "data_jump_pct", "data_jump_window_min",
                 "max_entries_per_day", "cooldown_min", "cooldown_after_stop_min"],
    "risk": ["atr_mult", "min_risk_bps", "take_profit_r", "breakeven_r", "trail_atr_mult"],
    "paper": ["starting_equity_php_per_symbol", "fee_rate", "min_fee_php", "fill_timeout_min"],
    "schedule": ["timezone", "trading_calendar", "prestart_min", "poll_lead_min", "poll_tail_min",
                 "max_runtime_min", "loop_offset_s", "checkpoint_every_min", "event_blackouts_file"],
    "notify": ["digest_every_min", "log_channel_prefix", "max_chars"],
    "storage": ["data_dir"],
    "dashboard": ["levels", "channel"],
}
INSTRUMENT_KEYS = ["source_symbols", "calendar", "window", "h1_offset_min", "costs", "max_data_lag_min"]
WINDOW_KEYS = ["start", "end", "entry_delay_min", "entry_cutoff_min", "flatten_min"]
WEIGHT_KEYS = ["ema_trend", "above_vwap", "macd_hist_pos", "macd_hist_rising", "rsi_zone", "fresh_trigger",
               "rvol", "h1_trend"]
LEVEL_KEYS = ["sessions", "pivot_bars", "cluster_atr", "min_touches", "min_separation_atr", "per_side"]
CHANNEL_KEYS = ["bars", "min_bars", "stdev_mult"]
TIME_RE = re.compile(r"^\d{2}:\d{2}$")


def load_config(path: str | Path = "config.yaml") -> dict:
    """Read a YAML config (relative paths resolve from the project root) and validate it."""
    target = Path(path)
    target = target if target.is_absolute() else PROJECT_ROOT / target
    cfg = yaml.safe_load(target.read_text(encoding="utf-8"))
    validate_config(cfg)
    return cfg


def _require(section: dict, keys: list[str], where: str) -> None:
    missing = [key for key in keys if key not in section]
    if missing:
        raise ValueError(f"config {where} is missing: {', '.join(missing)}")


def _positive(value, where: str) -> None:
    if not isinstance(value, (int, float)) or value <= 0:
        raise ValueError(f"config {where} must be a positive number (got {value!r})")


def validate_config(cfg: dict) -> None:
    """Raise ValueError on a missing or out-of-range setting."""
    if not isinstance(cfg, dict):
        raise ValueError("config must be a mapping")
    for section, keys in REQUIRED.items():
        if not isinstance(cfg.get(section), dict):
            raise ValueError(f"config section '{section}' is missing")
        _require(cfg[section], keys, section)

    source = cfg["data"]["source"]
    if not cfg["instruments"]:
        raise ValueError("config instruments must list at least one symbol")
    for symbol, inst in cfg["instruments"].items():
        _require(inst, INSTRUMENT_KEYS, f"instruments.{symbol}")
        _require(inst["window"], WINDOW_KEYS, f"instruments.{symbol}.window")
        if source not in inst["source_symbols"]:
            raise ValueError(f"config instruments.{symbol}.source_symbols has no '{source}' symbol")
        for key in ("start", "end"):
            value = str(inst["window"][key])
            if value != "session" and not TIME_RE.match(value):
                raise ValueError(f"config instruments.{symbol}.window.{key} must be 'session' or HH:MM")
        _positive(inst["max_data_lag_min"], f"instruments.{symbol}.max_data_lag_min")
        for key in ("spread_bps", "slippage_bps"):
            if inst["costs"].get(key, -1) < 0:
                raise ValueError(f"config instruments.{symbol}.costs.{key} must be >= 0")
        if not 0 <= inst["h1_offset_min"] < 60:
            raise ValueError(f"config instruments.{symbol}.h1_offset_min must be 0..59")

    ind = cfg["indicators"]
    for key in REQUIRED["indicators"]:
        _positive(ind[key], f"indicators.{key}")
    if ind["ema_fast"] >= ind["ema_slow"] or ind["macd_fast"] >= ind["macd_slow"]:
        raise ValueError("config indicators: fast periods must be shorter than slow periods")
    if ind["rvol_min_sessions"] > ind["rvol_sessions"]:
        raise ValueError("config indicators.rvol_min_sessions must not exceed rvol_sessions")
    _positive(cfg["regime"]["sma_period"], "regime.sma_period")

    strat = cfg["strategy"]
    _require(strat["weights"], WEIGHT_KEYS, "strategy.weights")
    if not 0 <= strat["sell_score"] < strat["buy_score"] <= sum(strat["weights"].values()):
        raise ValueError("config strategy: need 0 <= sell_score < buy_score <= total weight")
    if len(strat["rsi_zone"]) != 2 or len(strat["atr_bps_range"]) != 2:
        raise ValueError("config strategy.rsi_zone and atr_bps_range must be [low, high]")

    risk = cfg["risk"]
    for key in ("atr_mult", "breakeven_r", "trail_atr_mult"):
        _positive(risk[key], f"risk.{key}")
    if risk["take_profit_r"] is not None:
        _positive(risk["take_profit_r"], "risk.take_profit_r")

    paper = cfg["paper"]
    _positive(paper["starting_equity_php_per_symbol"], "paper.starting_equity_php_per_symbol")
    if paper["fee_rate"] < 0 or paper["min_fee_php"] < 0:
        raise ValueError("config paper fees must be >= 0")
    _positive(cfg["schedule"]["max_runtime_min"], "schedule.max_runtime_min")
    if cfg["notify"]["max_chars"] > 2000:
        raise ValueError("config notify.max_chars must be <= 2000 (Discord limit)")

    dash = cfg["dashboard"]
    for name, keys in (("levels", LEVEL_KEYS), ("channel", CHANNEL_KEYS)):
        if not isinstance(dash[name], dict):
            raise ValueError(f"config dashboard.{name} must be a mapping")
        _require(dash[name], keys, f"dashboard.{name}")
        for key in keys:
            _positive(dash[name][key], f"dashboard.{name}.{key}")
    if dash["levels"]["min_touches"] < 1:
        raise ValueError("config dashboard.levels.min_touches must be >= 1")
