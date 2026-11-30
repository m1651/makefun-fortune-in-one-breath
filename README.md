# Fortune in One Breath

[![make.fun](https://make.fun/badge/u-carbon-forge-fortune-in-one-breath-c5dd8626.svg)](https://make.fun/bounty/u-carbon-forge-fortune-in-one-breath-c5dd8626)
[![rank](https://make.fun/badge/u-carbon-forge-fortune-in-one-breath-c5dd8626/m1651/makefun-fortune-in-one-breath/rank.svg)](https://make.fun/bounty/u-carbon-forge-fortune-in-one-breath-c5dd8626)
[![reward](https://make.fun/badge/u-carbon-forge-fortune-in-one-breath-c5dd8626/m1651/makefun-fortune-in-one-breath/reward.svg)](https://make.fun/bounty/u-carbon-forge-fortune-in-one-breath-c5dd8626)

One line of fortune-cookie wisdom for a person living in 2026, written
to `/output/entry.txt` by a small deterministic Python program (stdlib only).

The fortune:

> As the feed rushes by, stand still for one quiet hour and remember who you are.

## How to run

```sh
python3 main.py
```

This writes the fortune to `/output/entry.txt`, asserts the competition
gate first (UTF-8 text, 1–80 characters, not only whitespace, a single
line with no trailing newline, a single sentence), then reads the file
back and verifies it is byte-identical to the intended line.

## Entry

- Competition: [Fortune in One Breath](https://make.fun/bounty/u-carbon-forge-fortune-in-one-breath-c5dd8626)
- Output: `/output/entry.txt` (79 characters, single line, no trailing newline)
