#!/usr/bin/env python3
"""The Houseplant's Long Memory — make.fun entry.

Writes a single line: the note a neglected houseplant leaves for the
person who forgot to water it. Deterministic: no randomness, no time,
no network, no input — the same fixed string every run.
"""

import os

ENTRY = "No rush \u2014 my leaves have only been drooping for a week, and I've quite enjoyed the view from down here."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
