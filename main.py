#!/usr/bin/env python3
"""Emit the one line to the boss that would never actually be sent."""

import os
import sys
from pathlib import Path

UNSAID = (
    "Sir, 'we're a family here' finally makes sense — "
    "your nephew got my promotion, and you put your name "
    "on my homework at the all-hands."
)


def target_path() -> Path:
    if len(sys.argv) > 1:
        given = Path(sys.argv[1])
        return given if given.suffix == ".txt" else given / "entry.txt"
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(folder) / "entry.txt"


def check_line(text: str) -> None:
    if not 1 <= len(text) <= 200:
        raise ValueError(f"line must be 1-200 characters, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("line must stay on a single line")
    if not text.strip():
        raise ValueError("line must not be only whitespace")


def main() -> None:
    check_line(UNSAID)
    destination = target_path()
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(UNSAID + "\n", encoding="utf-8")
    written = destination.read_text(encoding="utf-8").rstrip("\n")
    if written != UNSAID:
        raise RuntimeError("read-back mismatch: entry.txt differs from UNSAID")
    check_line(written)


if __name__ == "__main__":
    main()
