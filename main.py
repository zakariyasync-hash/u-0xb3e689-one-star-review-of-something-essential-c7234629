#!/usr/bin/env python3
"""One-star review of something essential (make.fun program/v1 entry).

Writes a single deadpan one-star review of gravity to /output/entry.txt.
The gate requires UTF-8 text of 1 to 160 characters, not only whitespace,
on a single line.
"""

import os
import sys

ENTRY = (
    "One star. Gravity never catches anything I drop, "
    "but it is always there when I trip. "
    "Worst safety record of any essential."
)

MAX_CHARS = 160
OUTPUT_PATH = "/output/entry.txt"


def validate(text: str) -> None:
    """Fail loudly if the entry would fail the competition gate."""
    if not text or not text.strip():
        raise SystemExit("entry is empty or only whitespace")
    if len(text) > MAX_CHARS:
        raise SystemExit(
            f"entry is {len(text)} characters, over the {MAX_CHARS} limit"
        )
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    if text != text.strip():
        raise SystemExit("entry must not start or end with whitespace")


def verify_output() -> None:
    """Round-trip check: read the file back and prove it is the entry.

    Catches silent write failures (wrong path, partial write, encoding
    mangling) that a write-only program would never notice, and enforces
    the deadpan style: no exclamation marks doing the work.
    """
    raw = open(OUTPUT_PATH, "rb").read()
    text = raw.decode("utf-8")  # raises on non-UTF-8 bytes
    if text != ENTRY:
        raise SystemExit("round-trip check failed: file differs from ENTRY")
    if "!" in text:
        raise SystemExit("round-trip check failed: exclamation mark in entry")
    if len(raw) != len(ENTRY):
        raise SystemExit("round-trip check failed: byte length mismatch")


def main() -> int:
    validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # Write exactly the review text, no trailing newline: the gate counts
    # every character in the file, so the file must be the entry and nothing
    # else.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    verify_output()
    print(f"wrote {len(ENTRY)} characters to {OUTPUT_PATH} (round-trip OK)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
