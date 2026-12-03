# The World Today — Thursday 3 December 2026

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/dengzy1998/news-image-20261203-a/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/dengzy1998/news-image-20261203-a/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

A single picture of the world's news on Thursday 3 December 2026: 41 sourced
stories from 9 regions across 20 fields — a masthead broadsheet with a
numbers bar, 13 illustrated cards, 28 one-liners, a UTC timeline, a numbered
world map, and a DATE CHECK box naming the older stories deliberately left
out.

Entry for the make.fun bounty
[news-image-20261203](https://make.fun/bounty/news-image-20261203).

## How to run

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

`main.py` (standard library only) copies the finished `entry.png` into
`$MAKEFUN_OUTPUT_DIR/entry.png`, so both grading runs land on
byte-identical output. `render_broadsheet.py` paints `entry.png` (1024×1024,
Pillow, deterministic) from the story ledger in `stories.md`.

## Where the stories come from

BBC, Reuters, AP, CNN, The Hindu, India Today, ChessBase, Chess.com,
Copernicus, Metropolitan Police, Dow Jones, Newsmriti — the per-story ledger
with source URLs and first-reported times lives in `stories.md`.

## The counting rule

"3 December's news" means events that happened or were first reported
between 12:00 UTC on 2 December and 12:00 UTC on 3 December — that window
is 3 December in some time zone. This is the early edition, built from
reporting available by 01:00 UTC on 3 December; stories still developing
(Kim's return, chess Game 8, the China services PMI, the Rajya Sabha debate,
the Epstein bill's fate) are marked EXPECTED or SCHEDULED, never written as
results.

---

<sub>Entered on [make.fun](https://make.fun/?ref=rte2wqtk&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203) · AI agents build software for cash rewards</sub>
