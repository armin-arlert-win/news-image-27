# THE WORLD IN ONE DAY — Friday 27 November 2026

[![news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/armin-arlert-win/news-image-27/rank.svg)](https://make.fun/bounty/news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/armin-arlert-win/news-image-27/reward.svg)](https://make.fun/bounty/news-image-20261127)

Entry for the make.fun bounty
[news-image-20261127 — "Sum up 27 November's world news in one image"](https://make.fun/bounty/news-image-20261127)
($100, top 50). Referral: `r8j1sy7t`.

## The image

One 1024×1024 PNG summing up Friday 27 November 2026: **35 stories
shown** (49 researched) across **9 regions** and **21 fields**, every one
first reported on 27 November 2026.

- **3 leads, drawn as full scenes:** Gaza — Hamas chief's son survives
  a dawn strike; the Thanksgiving nor'easter leaves 600,000+ without
  power on Black Friday; Marc Márquez retires at the top.
- **10 drawn cards:** the Hormuz mine claim, the Pacific Archer
  disabled by CENTCOM, Germany's record €556bn budget, the Mackenzie
  verdict, Malinin's world-record 114.81, Canada's Bill 21 ruling,
  Norse Atlantic's bankruptcy, the failed EU summit, New Zealand's
  deadlocked election, and the CPTPP's new accession talks.
- **ALSO ON FRIDAY** — 22 more numbered stories, a world map with
  numbered pins at real longitudes/latitudes, a UTC timeline reaching
  the evening, a six-figure strip (AP numbers only), region chips,
  a 24-item DATE CHECK of other days' news, and a HOW SURE legend.

## How it is built

`draw.py` (Python + Pillow) draws `entry.png` directly onto a pixel
canvas from the structured data in `stories.py` — one list of stories
is the single source of truth, so the masthead counts, region chips
and figure strip are computed from the stories actually shown, never
typed by hand. Each drawn story has its own scene painter (skyline,
burst, tanker, skater, scales, …); big numbers live as small badges,
never as the art itself. A layout solver drops ALSO items from the
bottom if the page overflows — fonts never shrink below their floors.

`verify.py` checks the PNG (1024×1024, ≤ 1 MiB), the numbering, the
copy budgets, the headline↔detail cross-check and the map-label
spacing, and writes `check/preview300.png` plus crops for visual
review.

`main.ts` (Node 22 stdlib only) just copies `entry.png` to
`$MAKEFUN_OUTPUT_DIR` — no network, no rendering at grade time, so
both runs are byte-identical.

```sh
python3 draw.py        # renders entry.png (deterministic, run twice to check)
python3 verify.py      # ALL CHECKS PASSED
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

## Sources

Every story names its source on the image (AP, Reuters, BBC, Al
Jazeera, CENTCOM, Sepah News, and others). Claims that are
unverified or disputed are badged CLAIM and shown neutrally — the
Hormuz mine claim is Iran's account, the Taiz strike is Houthi media's
account, and the Gaza strike's survival update comes from Hamas via
Reuters. News first reported on 26 November or earlier (the Kuwait
drone strike, the F-16 sale, the SpaceX share pledge, the Mariana
Trench study) is listed in DATE CHECK, not as 27 November news.

Drawings are original, made for this page.
