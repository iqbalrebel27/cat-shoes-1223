#!/usr/bin/env python3
"""Chapter Two Is Non-Negotiable.

One line (<160 chars): late because the cat fell asleep on the work
shoes and a small accomplice has made moving her impossible.
Writes entry.txt to the first writable of /output, $MAKEFUN_OUTPUT_DIR,
output/, or ./ (stdlib only).
"""
import os
from pathlib import Path

ENTRY = (
    "Sorry, stuck at the door at 8:10: Waffle is asleep across both "
    "my work shoes, my son is reading her a bedtime story, and "
    "chapter two is non-negotiable."
)


def check():
    assert 1 <= len(ENTRY) <= 159, len(ENTRY)
    assert "\n" not in ENTRY
    assert ENTRY.strip() == ENTRY


def candidates():
    yield Path("/output/entry.txt")
    out = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out:
        yield Path(out) / "entry.txt"
    yield Path("output/entry.txt")
    yield Path("entry.txt")


def main():
    check()
    for path in candidates():
        try:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(ENTRY, encoding="utf-8")
            return 0
        except OSError:
            continue
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
