#!/usr/bin/env python3
"""The Houseplant's Long Memory — make.fun entry.

Writes a single line: the note a neglected houseplant leaves for the
person who forgot to water it. Deterministic: no randomness, no time,
no network, no input — the same fixed string every run.
"""

import os

ENTRY = "No rush \u2014 my leaves have only been drooping for a week, and I've quite enjoyed the view from down here."

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")
MAX_ENTRY_CHARS = 160
REQUIRED_DETAIL = "leaves"


def validate_entry(entry: str) -> str:
    """Gate-check the houseplant's note before writing it.

    The note must be a single line, keep its concrete plant detail
    (the drooping leaves), and stay short enough to land as one
    weary aside. Returns the entry unchanged, byte for byte.
    """
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if REQUIRED_DETAIL not in entry:
        raise ValueError(f"entry must keep the {REQUIRED_DETAIL!r} detail")
    if len(entry) > MAX_ENTRY_CHARS:
        raise ValueError(f"entry is {len(entry)} chars, limit {MAX_ENTRY_CHARS}")
    return entry


def main() -> None:
    """Validate the fixed note, then write it unchanged."""
    entry = validate_entry(ENTRY)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(entry)


if __name__ == "__main__":
    main()
