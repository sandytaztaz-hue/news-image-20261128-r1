# Breakout at Hormuz, Ballots in Taipei, and a Landslide in Victoria

[![make.fun · news-image-20261128](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/sandytaztaz-hue/news-image-20261128-r1/rank.svg)](https://make.fun/bounty/news-image-20261128/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/sandytaztaz-hue/news-image-20261128-r1/reward.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)

A single-page broadsheet that sums up the whole world's news from Saturday
28 November 2026: **43 stories across 7 regions**, drawn as a 1024x1024
newspaper page. Three heroes lead the page — Iran vowing to break the US
blockade of its ports, Taiwan voting as China sends 33 warplanes around the
island, and Labor losing Victoria after 12 years — followed by ten more
pictured stories, thirty one-line stories, a timeline, a day-in-numbers
sidebar, a world map with numbered pins, and a date check that names the
stories left out because they broke on an earlier day.

Every story on the page happened or was first reported on Saturday
28 November 2026 (UTC). Status pills mark each pictured story OFFICIAL,
REPORTED, ON RECORD, CLAIM or ONGOING, defined in the footer. All scenes are
drawn illustrations, not photographs. Stories that broke on Friday 27 or
Thursday 26 November are named in the DATE CHECK strip on the page, not
counted among the 43.

## Run it

```sh
python3 main.py
```

That copies `entry.png` into `output/entry.png` (or into
`$MAKEFUN_OUTPUT_DIR/entry.png` when that variable is set). `main.py` uses
only the Python standard library and only copies the image byte for byte.

## How the picture was made

`draw.py` renders `entry.png` with the Pillow library at build time; it is
not run by the grader. Re-run it to regenerate the broadsheet:

```sh
python3 draw.py
```

## Files

- `entry.png` — the finished 1024x1024 broadsheet
- `main.py` — the entry program (stdlib only, byte-copies `entry.png`)
- `draw.py` — the drawing program that renders the broadsheet
- `owner.json` — repository owner record
