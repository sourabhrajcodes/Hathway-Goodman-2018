"""Fetch the pinned upstream reference repository under ``reference/`` (read-only oracle).

Clones ``ReScience-Archives/Hathway-Goodman-2018`` if absent, checks out the pinned
commit, and verifies HEAD. Refuses to touch an existing checkout with local changes.
"""
from __future__ import annotations

import subprocess
from pathlib import Path

UPSTREAM_URL = "https://github.com/ReScience-Archives/Hathway-Goodman-2018.git"
PINNED_COMMIT = "b97268d7880b05a1ef67900b60e537f356f5194e"
REFERENCE_DIR = Path(__file__).resolve().parent.parent / "reference" / "Hathway-Goodman-2018"


def _git(*args: str, cwd: Path | None = None) -> str:
    proc = subprocess.run(
        ["git", *args], cwd=cwd, capture_output=True, text=True, check=True
    )
    return proc.stdout.strip()


def fetch_reference(dest: Path = REFERENCE_DIR) -> Path:
    """Ensure ``dest`` is a clean checkout at ``PINNED_COMMIT`` and return it."""
    if dest.exists():
        if not (dest / ".git").exists():
            raise RuntimeError(f"{dest} exists but is not a git checkout; refusing to touch it")
        dirty = _git("status", "--porcelain", cwd=dest)
        if dirty:
            raise RuntimeError(f"{dest} has local changes; refusing to modify it:\n{dirty}")
        if _git("rev-parse", "HEAD", cwd=dest) != PINNED_COMMIT:
            _git("checkout", "--detach", PINNED_COMMIT, cwd=dest)
    else:
        dest.parent.mkdir(parents=True, exist_ok=True)
        _git("clone", UPSTREAM_URL, str(dest))
        _git("checkout", "--detach", PINNED_COMMIT, cwd=dest)

    head = _git("rev-parse", "HEAD", cwd=dest)
    if head != PINNED_COMMIT:
        raise RuntimeError(f"HEAD {head} does not match pinned commit {PINNED_COMMIT}")
    return dest


def main() -> int:
    dest = fetch_reference()
    print(f"{dest}\n{_git('rev-parse', 'HEAD', cwd=dest)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
