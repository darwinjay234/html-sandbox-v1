"""Discord delivery (alerts webhook + monthly bot log channel) and plain-text message formatting."""

from __future__ import annotations

import logging
import os
from datetime import datetime, timezone

import requests

from signals.sessions import fmt_et

LOGGER = logging.getLogger(__name__)
DISCORD_API_BASE = "https://discord.com/api/v10"
MAX_CHARS = 2000
DISCLAIMER = "Paper only, not financial advice."


def truncate(text: str, limit: int = MAX_CHARS) -> str:
    return text if len(text) <= limit else text[: limit - 3] + "..."


def _configured(value: str | None) -> bool:
    return bool(value) and "placeholder" not in value


def job_url() -> str:
    server, repo, run = (os.environ.get(key) for key in ("GITHUB_SERVER_URL", "GITHUB_REPOSITORY", "GITHUB_RUN_ID"))
    return f"{server}/{repo}/actions/runs/{run}" if server and repo and run else ""


class Notifier:
    """alert() posts to ALERT_WEBHOOK_URL; log() posts to #<prefix>-YYYY-MM under LOG_CATEGORY_ID (bot token)."""

    def __init__(self, webhook_url=None, bot_token=None, guild_id=None, category_id=None, prefix="signals",
                 max_chars=MAX_CHARS, http=requests) -> None:
        self.webhook_url, self.bot_token = webhook_url, bot_token
        self.guild_id, self.category_id = guild_id, category_id
        self.prefix, self.max_chars, self.http = prefix, max_chars, http
        self._channels: dict[str, str] = {}

    @classmethod
    def from_env(cls, notify_cfg: dict) -> Notifier:
        return cls(os.environ.get("ALERT_WEBHOOK_URL"), os.environ.get("DISCORD_BOT_TOKEN"),
                   os.environ.get("DISCORD_GUILD_ID"), os.environ.get("LOG_CATEGORY_ID"),
                   notify_cfg["log_channel_prefix"], notify_cfg["max_chars"])

    def _bot_headers(self) -> dict:
        return {"Authorization": f"Bot {self.bot_token}", "Content-Type": "application/json"}

    def _is_bot_configured(self) -> bool:
        return all(_configured(value) for value in (self.bot_token, self.guild_id, self.category_id))

    def alert(self, text: str) -> bool:
        """Post to the alerts webhook; skipped when the URL is unset or a placeholder."""
        text = truncate(text, self.max_chars)
        if not _configured(self.webhook_url):
            LOGGER.info("[Discord] Webhook not configured; alert would be:\n%s", text)
            return False
        try:
            response = self.http.post(self.webhook_url, json={"content": text}, timeout=10)
            response.raise_for_status()
            return True
        except requests.RequestException as exc:
            LOGGER.error("[Discord] Failed to deliver alert: %s", exc)
            return False

    def get_or_create_monthly_log_channel(self) -> str | None:
        """Find or create the #<prefix>-YYYY-MM text channel under the log category."""
        if not self._is_bot_configured():
            return None
        name = datetime.now(timezone.utc).strftime(f"{self.prefix}-%Y-%m")
        if name in self._channels:
            return self._channels[name]
        url = f"{DISCORD_API_BASE}/guilds/{self.guild_id}/channels"
        try:
            response = self.http.get(url, headers=self._bot_headers(), timeout=10)
            response.raise_for_status()
            channel = next((ch for ch in response.json() if ch.get("name") == name), None)
            if channel is None:
                payload = {"name": name, "type": 0, "parent_id": self.category_id,
                           "topic": f"SPY/gold paper signal logs for {name[-7:]}", "position": 0}
                response = self.http.post(url, headers=self._bot_headers(), json=payload, timeout=10)
                if not response.ok:
                    LOGGER.error("[Discord] Failed to create #%s: HTTP %s %s. Check LOG_CATEGORY_ID, the bot's "
                                 "Manage Channels permission and DISCORD_GUILD_ID.", name, response.status_code,
                                 response.text)
                    return None
                channel = response.json()
        except (requests.RequestException, ValueError) as exc:
            LOGGER.error("[Discord] Log channel lookup failed: %s", exc)
            return None
        self._channels[name] = channel["id"]
        return channel["id"]

    def post_to_channel(self, channel_id: str, content: str) -> bool:
        try:
            response = self.http.post(f"{DISCORD_API_BASE}/channels/{channel_id}/messages",
                                      headers=self._bot_headers(), json={"content": content}, timeout=10)
            response.raise_for_status()
            return True
        except requests.RequestException as exc:
            LOGGER.error("[Discord] Failed to post to channel %s: %s", channel_id, exc)
            return False

    def log(self, text: str) -> bool:
        """Post to the monthly log channel; skipped when the bot is not configured."""
        text = truncate(text, self.max_chars)
        channel = self.get_or_create_monthly_log_channel()
        if channel is None:
            LOGGER.info("[Discord] Bot log skipped; message would be:\n%s", text)
            return False
        return self.post_to_channel(channel, text)


def _money(value: float) -> str:
    return f"PHP {value:,.2f}"


def _pct(value: float) -> str:
    return f"{value:+.2f}%" if value == value else "n/a"


def _parts_text(parts: dict, weights: dict) -> str:
    return ", ".join(f"{name} {points}/{weights[name]}" for name, points in parts.items())


def regime_line(features: dict) -> str:
    state = "ON" if features["regime_on"] else "OFF"
    return (f"Regime {state}: daily close {features['regime_close']:,.2f} vs SMA200 {features['sma200']:,.2f} "
            f"({_pct(features['pct_vs_sma'])})")


def format_buy(symbol: str, pos: dict, features: dict, decision: dict, *, weights: dict, lag_s: float,
               lag_note: str, entries_today: int, max_entries: int, atr_mult: float) -> str:
    fill, stop, tp = pos["entry_fill"], pos["stop0"], pos["tp"]
    lag = f"data lag {lag_s:.0f}s" + (f" ({lag_note})" if lag_note else "")
    target = f"{tp:,.2f}" if tp is not None else "none"
    return "\n".join([
        f"**BUY (paper) {symbol}** - 5m bar {fmt_et(features['bar_ts'])} ET, {lag}",
        f"Fill {fill:,.2f} | Stop {stop:,.2f} ({atr_mult:g}x ATR) | Target {target} | "
        f"Risk {pos['risk_per_unit'] / fill * 100:.2f}%",
        f"Score {decision['score']}/10: {_parts_text(decision['parts'], weights)}",
        regime_line(features),
        f"Qty {pos['qty']:.6f} | FX {pos['fx_rate']:.3f} | Fee {_money(pos['entry_fee'])} | "
        f"Entries today {entries_today}/{max_entries}",
        DISCLAIMER,
    ])


def format_sell(trade, equity_php: float, stats: dict) -> str:
    cost = trade.qty * trade.entry_fill * trade.fx_rate
    return "\n".join([
        f"**SELL (paper) {trade.symbol}** - {trade.exit_reason} at {fmt_et(trade.exit_ts)} ET",
        f"Fill {trade.exit_fill:,.2f} (entry {trade.entry_fill:,.2f}) | held {trade.minutes_held:.0f} min",
        f"P/L gross {_money(trade.gross_pnl_php)} ({_pct(trade.gross_pnl_php / cost * 100)}) | "
        f"net {_money(trade.net_pnl_php)} ({_pct(trade.net_pnl_php / cost * 100)}) | fees {_money(trade.fees_php)}",
        f"R {trade.r_multiple:+.2f} (net {trade.net_r:+.2f}) | MFE {trade.mfe_r:+.2f}R | MAE {trade.mae_r:+.2f}R",
        f"Ledger equity {_money(equity_php)} | {trade.symbol} trades {stats['n']}, win rate "
        f"{stats['win_rate']:.0%}, expectancy net {_money(stats['expectancy_php'])}",
        DISCLAIMER,
    ])


def format_stale(symbol: str, error: str, now: float) -> str:
    return (f"**STALE {symbol}** at {fmt_et(now)} ET - no new entries until data returns "
            f"(exits are applied on arrival). {error}")


def format_error(message: str) -> str:
    url = job_url()
    return f"**ERROR** signal engine: {message}" + (f"\nJob: {url}" if url else "")


def format_session_start(info: dict) -> str:
    lines = [f"**Session start {info['date']}** ({info['day_type']}) | FX USD/PHP {info['fx']}"]
    for symbol, row in info["symbols"].items():
        lines.append(f"{symbol}: window {row['window']} ET, entries {row['entries']}, flatten {row['flatten']} | "
                     f"{row['regime']}")
    lines.append(f"Blackouts today: {info['blackouts'] or 'none'}")
    return "\n".join(lines)


def format_digest(info: dict) -> str:
    lines = [f"**Digest {info['time']} ET**"]
    for symbol, row in info["symbols"].items():
        lines.append(f"{symbol}: last {row['close']} score {row['score']} {row['bias']} | {row['position']} | "
                     f"equity {_money(row['equity'])} | lag {row['lag']} | {row['status']}")
    return "\n".join(lines)


def format_session_end(info: dict) -> str:
    lines = [f"**Session end {info['date']}** - decisions {info['decisions']}, buys {info['buys']}, "
             f"sells {info['sells']}, fetch errors {info['fetch_errors']}"]
    for symbol, row in info["symbols"].items():
        lines.append(f"{symbol}: equity {_money(row['equity'])} | trades today {row['trades']} | "
                     f"net today {_money(row['net'])} | {row['position']}")
    lines.append(DISCLAIMER)
    return "\n".join(lines)
