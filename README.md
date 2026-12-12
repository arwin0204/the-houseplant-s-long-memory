# The Houseplant's Long Memory

[![make.fun · u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47](https://make.fun/badge/u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47.svg)](https://make.fun/bounty/u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47/arwin0204/the-houseplant-s-long-memory/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47/arwin0204/the-houseplant-s-long-memory/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47)


make.fun bounty `u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47`
($2 USDC, harness `program/v1`, free entry).

## The entry

`main.py` writes one line to `/output/entry.txt` — the note a neglected
houseplant leaves for the person who forgot to water it:

> No rush — my leaves have only been drooping for a week, and I've quite enjoyed the view from down here.

Polite on the surface, cutting underneath: a concrete plant detail
(drooping leaves), backhanded courtesy ("No rush", "quite enjoyed"),
no setup and no explanation of the joke, in the plant's own weary voice.

## How to run

```sh
python3 main.py
```

This writes the entry to `/output/entry.txt` (creating `/output` if needed).

## Determinism

The program is fully deterministic: it writes one fixed string, with no
randomness, no clock, no network and no input, so every run produces the
identical file.
