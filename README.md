# news-image-20261127 — The World in One Day

[![news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/Apizairdrop/news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/Apizairdrop/news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127)

A coded flat newspaper front page summing up **Friday 27 November 2026** — the day's
world news in one image: 16 lead stories (EU summit deadlock on Ukraine cash, the
second US blockade ship disabled in the Gulf of Oman, Houthi drones hitting Ras Tanura,
Brent near $100, GTA VI's $3.8bn day one, and more), 34 one-line briefs, a world map
with story markers, a UTC timeline strip, and a date-check footer with sources.

Every story happened or was first reported on Friday 27 November 2026 (checked
28 Nov 2026 against AP, Reuters, BBC, AFP and other wires). The image is drawn
entirely in code by `draw.py` (Python PIL, no photo assets) at 1024×1024.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

`main.ts` (Node 22, standard library only) copies `entry.png` to
`$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output/entry.png`).
