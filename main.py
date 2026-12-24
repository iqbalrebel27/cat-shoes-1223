#!/usr/bin/env python3
"""The New Manager Rejected My Request.

One line (<160 chars): late because the cat sat on the shoes, the
daughter promoted her to manager, and the request to leave was
already rejected. Writes entry.txt to the first writable of
/output, $MAKEFUN_OUTPUT_DIR, output/, or ./ (stdlib only).
"""
import os
from pathlib import Path

ENTRY = (
    "Boss, bad news: Mochi sat on my shoes at 8:05, my daughter "
    "declared her the new manager, and she's already rejected my "
    "request to leave."
)


def check():
    # Gate: one line, 1-159 chars, no wrapping quotes or padding.
    assert 1 <= len(ENTRY) <= 159, len(ENTRY)
    assert "\n" not in ENTRY
    assert ENTRY.strip() == ENTRY
    assert not ENTRY.startswith('"')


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
