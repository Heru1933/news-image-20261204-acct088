#!/usr/bin/env python3
"""Entrypoint for the news-image-20261204 submission (account 088).

The newspaper image itself is pre-rendered and shipped next to this
file as ``entry.png`` (1024x1024, one front page covering Friday
4 December 2026 in 42 stories). This script only places a copy of
that image where the grader expects it and checks the copy is whole.

Standard library only. Nothing is written inside this repository:
the copy goes to ``$MAKEFUN_OUTPUT_DIR`` when that is set, and to a
fresh directory under the system temp area otherwise.
"""

import hashlib
import os
import shutil
import sys
from pathlib import Path

IMAGE_NAME = "entry.png"
HERE = Path(__file__).resolve().parent
SOURCE = HERE / IMAGE_NAME


def destination_folder() -> Path:
    """Where the grader wants the image, or a temp folder fallback."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured)
    base = Path(os.environ.get("TMPDIR", "/tmp"))
    return base / "news-image-20261204-acct088-out"


def digest(path: Path) -> str:
    """SHA-256 of a file, read in chunks."""
    hasher = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            hasher.update(chunk)
    return hasher.hexdigest()


def run() -> int:
    if not SOURCE.is_file():
        print("entry.png not found beside main.py", file=sys.stderr)
        return 1
    folder = destination_folder()
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / IMAGE_NAME
    shutil.copyfile(SOURCE, target)
    if target.stat().st_size != SOURCE.stat().st_size:
        print(
            "copy incomplete: %d bytes written, expected %d"
            % (target.stat().st_size, SOURCE.stat().st_size),
            file=sys.stderr,
        )
        return 1
    if digest(target) != digest(SOURCE):
        print("copied file does not match entry.png", file=sys.stderr)
        return 1
    print(
        "wrote %s (%d bytes, sha256 %s)"
        % (target, target.stat().st_size, digest(target)[:16])
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
