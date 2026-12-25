#!/usr/bin/env python3
"""Entry: Empty Mug, 3 PM — The Refill Text.

Writes one text message (159 characters or fewer) from an empty
desk mug to its owner, to /output/entry.txt. Lowercase texting
voice, a specific empty-since time, and a closing turn.
Offline, deterministic, standard library only.
"""

import hashlib
import os
import sys

LINE = (
    "hi. it's me, your mug. empty since 11, kettle RIGHT there, "
    "and you're in a meeting about synergy. not a drill. a refill."
)
MAX_CHARS = 159


def check(line):
    assert 1 <= len(line) <= MAX_CHARS, len(line)
    assert "\n" not in line and line == line.strip()
    assert "  " not in line
    for needle in ("your mug", "empty since 11", "refill"):
        assert needle in line, needle
    assert line.index("refill") > len(line) // 2


def main():
    check(LINE)
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(
        os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt")
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    data = LINE.encode("utf-8")
    with open(out, "wb") as fh:
        fh.write(data)
    with open(out, "rb") as fh:
        assert fh.read() == data
    print(len(LINE), "chars", hashlib.sha256(data).hexdigest())
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
