"""Load and validate config.yaml; every engine parameter comes from here."""

from __future__ import annotations

import re
from pathlib import Path

import yaml

from signals.sources import GAP_BARS

PROJECT_ROOT = Path(__file__).resolve().parent.parent

REQUIRED = {
    "data": ["source", "hosts", "user_agent", "timeout_s", "retry_delays_s", "warmup_1m_range", "daily_range",
             "poll_overlap_min", "fx_symbol", "stale_alert_every_min"],
    "instruments": [],
    "regime": ["sma_period", "band_pct"],
    "indicators": ["ema_fast", "ema_slow", "rsi_period", "macd_fast", "macd_slow", "macd_signal", "atr_period",
                   "atr_gap_reset_min", "rvol_sessions", "rvol_min_sessions", "h1_ema", "opening_range_min"],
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
    "news": ["feed_url", "country", "impacts", "before_min", "after_min", "fallback_file"],
}
INSTRUMENT_KEYS = ["source_symbols", "calendar", "window", "h1_offset_min", "costs", "max_data_lag_min"]
WINDOW_KEYS = ["start", "end", "entry_delay_min", "entry_cutoff_min", "flatten_min"]
WEIGHT_KEYS = ["ema_trend", "above_vwap", "macd_hist_pos", "macd_hist_rising", "rsi_zone", "fresh_trigger",
               "rvol", "h1_trend"]
LEVEL_KEYS = ["sessions", "pivot_bars", "cluster_atr", "min_touches", "min_separation_atr", "per_side"]
CHANNEL_KEYS = ["bars", "min_bars", "stdev_mult"]
TIME_RE = re.compile(r"^\d{2}:\d{2}$")
ACCOUNT_RE = re.compile(r"^[a-z][a-z0-9_]*$")
ACCOUNT_KEYS = {"label", "id_tag", "symbols", "execution", "strategy", "risk", "paper"}
EXECUTION_KEYS = {"venue", "symbol", "instrument", "fallback_spread_bps"}
VENUES = {"coins_ph"}
SOURCES = {"yahoo", "twelvedata"}
SIDES = {"LONG", "SHORT"}
# Account-only strategy settings; these defaults are the Careful rules (long only, regime gated) without the
# news blackout (config.yaml turns it on per account).
STRATEGY_EXTRAS = {"sides": ["LONG"], "regime_gate": True, "range_break_gate": False, "entry_score_schedule": None,
                   "max_losses_per_day": None, "time_stop_min": None, "news_blackout": False}
OVERRIDE_KEYS = {"strategy": set(REQUIRED["strategy"]) | set(STRATEGY_EXTRAS), "risk": set(REQUIRED["risk"]),
                 "paper": set(REQUIRED["paper"]) | {"min_fee_scenario_php"}}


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


def resolve_accounts(cfg: dict) -> dict:
    """{name: {name, label, id_tag, symbols, execution, strategy, risk, paper}}: overrides on the top-level sections.

    symbols keeps instrument order and drops listed symbols that are not instruments (an account can end up with
    none, e.g. a SPY-only config, and is then inactive).
    """
    raw = cfg.get("accounts") or {"careful": {}}
    accounts = {}
    for name, spec in raw.items():
        spec = spec or {}
        accounts[name] = {
            "name": name, "label": str(spec.get("label", name.capitalize())), "id_tag": str(spec.get("id_tag") or ""),
            "symbols": [s for s in cfg["instruments"] if s in (spec.get("symbols") or cfg["instruments"])],
            "execution": spec.get("execution"),
            "strategy": {**STRATEGY_EXTRAS, **cfg["strategy"], **(spec.get("strategy") or {})},
            "risk": {**cfg["risk"], **(spec.get("risk") or {})},
            "paper": {**cfg["paper"], **(spec.get("paper") or {})},
        }
    return accounts


def _check_accounts(raw, instruments: dict) -> None:
    """Names, allowed keys, symbols and unique trade id tags of the `accounts` section."""
    if not isinstance(raw, dict) or not raw:
        raise ValueError("config accounts must be a non-empty mapping")
    tags = []
    for name, spec in raw.items():
        spec = spec or {}
        if not isinstance(name, str) or not ACCOUNT_RE.match(name):
            raise ValueError(f"config accounts: name {name!r} must match {ACCOUNT_RE.pattern}")
        if not isinstance(spec, dict) or set(spec) - ACCOUNT_KEYS:
            raise ValueError(f"config accounts.{name}: allowed keys are {', '.join(sorted(ACCOUNT_KEYS))}")
        for section, allowed in OVERRIDE_KEYS.items():
            override = spec.get(section) or {}
            unknown = set(override) - allowed if isinstance(override, dict) else {"(not a mapping)"}
            if unknown:
                raise ValueError(f"config accounts.{name}.{section} has unknown keys: {', '.join(sorted(unknown))}")
        if "symbols" in spec:
            symbols = spec["symbols"]
            if (not isinstance(symbols, list) or not symbols or len(set(symbols)) != len(symbols)
                    or not set(symbols) <= set(instruments)):
                raise ValueError(f"config accounts.{name}.symbols must be a non-empty list of unique instruments")
        tags.append(str(spec.get("id_tag") or ""))
    if len(set(tags)) != len(tags):
        raise ValueError("config accounts: id_tag must be unique per account")


def _check_strategy(strat: dict, where: str) -> None:
    total = sum(strat["weights"].values())
    if not 0 <= strat["sell_score"] < strat["buy_score"] <= total:
        raise ValueError(f"config {where}.strategy: need 0 <= sell_score < buy_score <= total weight")
    if len(strat["rsi_zone"]) != 2 or len(strat["atr_bps_range"]) != 2:
        raise ValueError(f"config {where}.strategy.rsi_zone and atr_bps_range must be [low, high]")
    sides = strat["sides"]
    if not isinstance(sides, list) or not sides or not set(sides) <= SIDES or len(set(sides)) != len(sides):
        raise ValueError(f"config {where}.strategy.sides must be a non-empty list of LONG / SHORT")
    schedule = strat["entry_score_schedule"]
    if schedule is not None:
        tiers = [tuple(tier) for tier in schedule] if isinstance(schedule, list) else []
        minutes = [tier[0] for tier in tiers if len(tier) == 2]
        if (not tiers or len(minutes) != len(tiers) or minutes != sorted(minutes) or min(minutes) < 0
                or not all(strat["sell_score"] < score <= total for _, score in tiers)):
            raise ValueError(f"config {where}.strategy.entry_score_schedule must be [[minutes, score], ...] sorted "
                             "by minutes >= 0 with sell_score < score <= total weight")
    if strat["max_losses_per_day"] is not None and not (isinstance(strat["max_losses_per_day"], int)
                                                        and strat["max_losses_per_day"] >= 1):
        raise ValueError(f"config {where}.strategy.max_losses_per_day must be null or >= 1")
    if strat["time_stop_min"] is not None:
        _positive(strat["time_stop_min"], f"{where}.strategy.time_stop_min")
    if not isinstance(strat["news_blackout"], bool):
        raise ValueError(f"config {where}.strategy.news_blackout must be true or false")


def _check_execution(account: dict, where: str) -> None:
    """execution: null, or a venue that prices one of a long-only account's symbols (spot: no shorting)."""
    execution = account["execution"]
    if execution is None:
        return
    if not isinstance(execution, dict) or set(execution) != EXECUTION_KEYS:
        raise ValueError(f"config {where}.execution needs exactly: {', '.join(sorted(EXECUTION_KEYS))}")
    if execution["venue"] not in VENUES:
        raise ValueError(f"config {where}.execution.venue must be one of: {', '.join(sorted(VENUES))}")
    if not isinstance(execution["symbol"], str) or not execution["symbol"]:
        raise ValueError(f"config {where}.execution.symbol must be a non-empty string")
    spread = execution["fallback_spread_bps"]
    if not isinstance(spread, (int, float)) or spread < 0:
        raise ValueError(f"config {where}.execution.fallback_spread_bps must be a number >= 0")
    # Zero symbols means the instruments were narrowed (e.g. SPY only): the account is simply inactive.
    if account["symbols"] and execution["instrument"] not in account["symbols"]:
        raise ValueError(f"config {where}.execution.instrument must be one of the account's symbols")
    if account["strategy"]["sides"] != ["LONG"]:
        raise ValueError(f"config {where}.execution: spot execution is long only (sides: [LONG])")


def _check_risk(risk: dict, where: str) -> None:
    for key in ("atr_mult", "breakeven_r", "trail_atr_mult"):
        _positive(risk[key], f"{where}.risk.{key}")
    if risk["take_profit_r"] is not None:
        _positive(risk["take_profit_r"], f"{where}.risk.take_profit_r")


def _check_paper(paper: dict, where: str) -> None:
    _positive(paper["starting_equity_php_per_symbol"], f"{where}.paper.starting_equity_php_per_symbol")
    if paper["fee_rate"] < 0 or paper["min_fee_php"] < 0 or paper.get("min_fee_scenario_php", 0) < 0:
        raise ValueError(f"config {where}.paper fees must be >= 0")


def _check_backup(data: dict) -> None:
    """Optional data.twelvedata (api_key_env, base_url, warmup_days) and data.backup (needs twelvedata)."""
    td, backup = data.get("twelvedata"), data.get("backup")
    if td is not None:
        if not isinstance(td, dict):
            raise ValueError("config data.twelvedata must be a mapping")
        _require(td, ["api_key_env", "base_url", "warmup_days"], "data.twelvedata")
        if not isinstance(td["api_key_env"], str) or not td["api_key_env"]:
            raise ValueError("config data.twelvedata.api_key_env must be a non-empty string")
        days = td["warmup_days"]
        if not isinstance(days, int) or days < 1 or days * 1440 > 5000:
            raise ValueError("config data.twelvedata.warmup_days must be an integer 1..3 (max 5000 bars per request)")
    if backup is None:
        return
    if not isinstance(backup, dict) or td is None:
        raise ValueError("config data.backup must be a mapping and needs data.twelvedata")
    _require(backup, ["min_overlap_bars", "max_gap_pct", "max_twelvedata_calls"], "data.backup")
    overlap = backup["min_overlap_bars"]
    if not isinstance(overlap, int) or not 1 <= overlap <= GAP_BARS:
        raise ValueError(f"config data.backup.min_overlap_bars must be an integer 1..{GAP_BARS}")
    _positive(backup["max_gap_pct"], "data.backup.max_gap_pct")
    calls = backup["max_twelvedata_calls"]
    if not isinstance(calls, int) or calls < 1:
        raise ValueError("config data.backup.max_twelvedata_calls must be a positive integer")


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
        sources = inst["source_symbols"]
        if not isinstance(sources, dict) or not set(sources) <= SOURCES or len(sources) > 2:
            raise ValueError(f"config instruments.{symbol}.source_symbols: at most 2 of {', '.join(sorted(SOURCES))}")
        if source not in sources:
            raise ValueError(f"config instruments.{symbol}.source_symbols has no '{source}' symbol")
        own = inst.get("source", source)
        if own not in sources:
            raise ValueError(f"config instruments.{symbol}.source must be one of its source_symbols")
        if own == "twelvedata" and not cfg["data"].get("twelvedata"):
            raise ValueError(f"config instruments.{symbol}.source twelvedata needs data.twelvedata")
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

    _check_backup(cfg["data"])

    ind = cfg["indicators"]
    for key in REQUIRED["indicators"]:
        _positive(ind[key], f"indicators.{key}")
    if ind["ema_fast"] >= ind["ema_slow"] or ind["macd_fast"] >= ind["macd_slow"]:
        raise ValueError("config indicators: fast periods must be shorter than slow periods")
    if ind["rvol_min_sessions"] > ind["rvol_sessions"]:
        raise ValueError("config indicators.rvol_min_sessions must not exceed rvol_sessions")
    _positive(cfg["regime"]["sma_period"], "regime.sma_period")

    _require(cfg["strategy"]["weights"], WEIGHT_KEYS, "strategy.weights")
    _check_accounts(cfg.get("accounts") or {"careful": {}}, cfg["instruments"])

    for account in resolve_accounts(cfg).values():
        where = f"accounts.{account['name']}"
        _check_strategy(account["strategy"], where)
        _check_risk(account["risk"], where)
        _check_paper(account["paper"], where)
        _check_execution(account, where)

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

    news = cfg["news"]
    for key in ("before_min", "after_min"):
        if not isinstance(news[key], (int, float)) or news[key] < 0:
            raise ValueError(f"config news.{key} must be a number >= 0")
    if not isinstance(news["impacts"], list) or not news["impacts"]:
        raise ValueError("config news.impacts must be a non-empty list (e.g. [High])")
