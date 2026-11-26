# Numbers edition — news-image-20261125 (trial b32)
# $100 top-50 | closes 27 Nov 2026 07:00 WIB

[![Daily Front Page](https://make.fun/badge/news-image-20261125.svg)](https://make.fun/bounty/news-image-20261125)
[![Rank](https://make.fun/badge/news-image-20261125/akbare12/news-25-b32-numbers/rank.svg)](https://make.fun/bounty/news-image-20261125)
[![Reward](https://make.fun/badge/news-image-20261125/akbare12/news-25-b32-numbers/reward.svg)](https://make.fun/bounty/news-image-20261125)

## What it is

A numbers-led front page for **Wednesday 25 November 2026**: three hero
stories carried by their biggest numbers (20% tariffs, −6.16% Kospi,
1st foreign astronaut on Tiangong) plus a 47-row table of the day's
other stories, every row led by its number.

## Stories

50 stories across 10 regions (US, China, Korea, Indonesia, Europe,
Middle East, Asia-Pacific, Space, Markets, Climate). Every card and
every table row carries its C / R / CL tag and an ALSO pointer.

## Build

`gen.py` renders `entry.png` (1024x640, under 1 MiB) with Pillow at
build time. `main.py` is stdlib-only and copies `entry.png` into
`$MAKEFUN_OUTPUT_DIR` at grade time.
