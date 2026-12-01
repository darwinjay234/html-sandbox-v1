import subprocess

import pytest

from signals import persist
from signals.config import validate_config
from signals.notify import Notifier, format_buy, format_error, truncate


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
    text = format_buy("GC=F", pos, features, {"score": 8, "parts": parts}, weights=cfg["strategy"]["weights"],
                      lag_s=610, lag_note="≈10 min delayed", entries_today=1, max_entries=2, atr_mult=1.5)
    for piece in ("BUY (paper) GC=F", "≈10 min delayed", "Fill 700.00", "Stop 697.00 (1.5x ATR)", "Target 706.00",
                  "Risk 0.43%", "Score 8/10", "SMA200", "Entries today 1/2", "Fee PHP 25.00",
                  "Paper only, not financial advice."):
        assert piece in text
    assert len(text) <= 2000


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
