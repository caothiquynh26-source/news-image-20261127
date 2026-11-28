# One day's world news — Friday 27 November 2026

[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/caothiquynh26-source/news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/caothiquynh26-source/news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

make.fun bounty: https://make.fun/bounty/news-image-20261127

![The world in one day — 27 November 2026](entry.png)

## What the image shows

A front page, "THE WORLD IN ONE DAY — FRIDAY 27 NOVEMBER 2026",
with eight stories from that day, each with its own drawn pictogram,
plus three more in the "ALSO TODAY" strip at the foot.

## The stories (all verified against reporting of 27 November 2026)

- **EU summit ends with no deal** — after a 12-hour night in Brussels,
  leaders leave without a 2028–34 budget and with the €45bn Ukraine loan
  still unsettled; 24 states back the loan, talks resume in December.
  Sources: Xinhua, Radio Liberty.
- **155 drones in one night** — Russia fires 155 drones at Ukraine, 83 of
  them jet-powered Shaheds; 110 are downed, strikes hit 27 sites and cut
  power in six regions. Sources: Kyiv Post, Ukrainian Air Force.
- **700,000 still in the dark** — Thanksgiving storms keep homes powerless
  into Friday across the US east coast; about 400 flights cancelled.
  Sources: PowerOutage.us, OneTurn.
- **One seat short of power** — New Zealand's final count leaves Luxon's
  coalition on 65 of 130 seats; the centrist Opportunity Party, with 7
  seats, holds the balance. Source: Reuters.
- **Norse Atlantic goes bust** — the budget carrier files for bankruptcy
  and grounds every flight, stranding travellers; fuel costs blamed.
  Source: Reuters.
- **Toll reaches 8 in Karachi** — a man is pulled alive from the rubble 54
  hours after a six-storey block collapsed; about 10 still missing.
  Sources: AP, AFP.
- **Trump rewrites the NATO line** — he softens a joint statement to name
  Ukraine too, says he asked Putin to pull back, and welcomes him to the
  G20 in Florida. Sources: The Independent, AFP.
- **Oil's first weekly gain in a month** — Brent settles at $95.44, up about
  3% on the week, as tanker attacks and strikes on Saudi refineries jolt
  supply. Source: Reuters.

Also today: Spain votes Sunday as conservatives lead; the US Army's first
Dark Eagle hypersonic battery is combat-ready; the UN warns hunger will
worsen in 16 hotspots.

## How to reproduce

```sh
python3 build_image.py   # regenerates entry.png (1024x1024, deterministic)
python3 main.py          # copies entry.png to /output/entry.png
```

`main.py` uses only the Python standard library, takes no network, and
writes the same bytes on every run. `build_image.py` draws the image with
Pillow and no other dependency.
