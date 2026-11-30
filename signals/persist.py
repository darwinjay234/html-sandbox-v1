"""Commit and push the data directory (the `data` branch checkout in CI). No-op unless PERSIST_GIT=1."""

from __future__ import annotations

import argparse
import logging
import os
import subprocess
import sys

LOGGER = logging.getLogger(__name__)
IDENTITY = ["-c", "user.name=github-actions[bot]",
            "-c", "user.email=41898282+github-actions[bot]@users.noreply.github.com"]


def _git(data_dir: str, *args: str) -> subprocess.CompletedProcess:
    return subprocess.run(["git", "-C", str(data_dir), *IDENTITY, *args], capture_output=True, text=True)


def git_checkpoint(data_dir: str, message: str) -> bool:
    """git add -A, commit if dirty, push (one retry after fetch + rebase). Returns True when pushed."""
    if os.environ.get("PERSIST_GIT") != "1":
        return False
    _git(data_dir, "add", "-A")
    if not _git(data_dir, "status", "--porcelain").stdout.strip():
        return False
    commit = _git(data_dir, "commit", "-q", "-m", message)
    if commit.returncode != 0:
        LOGGER.error("git commit failed: %s", commit.stderr.strip())
        return False
    if _git(data_dir, "push", "-q").returncode == 0:
        return True
    LOGGER.warning("git push failed; fetching and rebasing once.")
    _git(data_dir, "fetch", "-q")
    rebase = _git(data_dir, "rebase", "-q", "@{u}")
    if rebase.returncode != 0:
        _git(data_dir, "rebase", "--abort")
        LOGGER.error("git rebase failed: %s", rebase.stderr.strip())
        return False
    push = _git(data_dir, "push", "-q")
    if push.returncode != 0:
        LOGGER.error("git push failed after rebase: %s", push.stderr.strip())
    return push.returncode == 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Commit and push the signal data directory.")
    parser.add_argument("--data-dir", default="_data")
    parser.add_argument("--final", action="store_true", help="end-of-job checkpoint")
    args = parser.parse_args(argv)
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    message = "Final signal session checkpoint" if args.final else "Signal session checkpoint"
    pushed = git_checkpoint(args.data_dir, message)
    LOGGER.info("Checkpoint %s.", "pushed" if pushed else "skipped (nothing to push or PERSIST_GIT != 1)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
