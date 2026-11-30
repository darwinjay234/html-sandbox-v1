from run_session import run_session
from tests.conftest import FakeClock, FakeNotifier, et


class FakeEngine:
    def __init__(self, clock) -> None:
        self.clock, self.minutes, self.warmed, self.finished = clock, [], False, None
        self.notifier = FakeNotifier()

    def warm_up(self):
        self.warmed = True

    def on_minute(self, now):
        self.minutes.append(now)

    def finish(self, status="ok"):
        self.finished = status


def drive(cfg, start: float, max_runtime_min=None):
    clock = FakeClock(start)
    engine = FakeEngine(clock)

    def sleep(seconds):
        clock.t += seconds
    code = run_session(cfg, engine, clock=clock, sleep=sleep, max_runtime_min=max_runtime_min)
    return code, engine


def test_non_trading_day_exits_without_work(cfg):
    code, engine = drive(cfg, et("2026-11-26", "09:00"))
    assert code == 0 and not engine.warmed


def test_too_early_exits(cfg):
    code, engine = drive(cfg, et("2026-11-30", "07:10"))      # first window (gold) opens 08:20
    assert code == 0 and not engine.warmed


def test_loop_ticks_each_minute_plus_offset_until_deadline(cfg):
    start = et("2026-11-30", "08:10") + 17
    code, engine = drive(cfg, start, max_runtime_min=5)
    assert code == 0 and engine.warmed and engine.finished == "ok"
    assert engine.minutes == [et("2026-11-30", hhmm) + 3 for hhmm in ("08:11", "08:12", "08:13", "08:14", "08:15")]


def test_deadline_is_last_window_close_plus_tail(cfg):
    code, engine = drive(cfg, et("2026-11-27", "12:50"))       # early close: gold 13:00 + 15 lag + 2 tail
    assert engine.minutes[-1] == et("2026-11-27", "13:16") + 3
