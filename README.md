# Today's News in One Image — Sunday 6 December 2026

[![make.fun](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/AuruumAshcroft/mf-news-image-20261206-5usd/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/AuruumAshcroft/mf-news-image-20261206-5usd/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)

A program that renders a single newspaper front page (1024×1024 PNG)
summing up the world news of **Sunday 6 December 2026** — one lead story
plus smaller stories, each naming its source and the date.

## Stories on the page

| Story | Source | Date |
|---|---|---|
| Georgia beats Texas 34–17 in the final SEC championship game | Associated Press | 6 December 2026 |
| Indiana beats UCLA 31–21 for a second straight Big Ten title | The Score | 6 December 2026 |
| Wake Forest stuns Miami 34–31 in the final ACC title game | Associated Press | 6 December 2026 |
| Ukraine hits a missile-fuel plant in Tver Oblast, Russia | The Kyiv Independent | 6 December 2026 |
| Gaza braces for another storm | TRT World | 6 December 2026 |
| College Football Playoff bracket revealed today | NBC Sports | 6 December 2026 |

Every story was first reported on 6 December 2026 and is verified by live
news search. No story from an earlier day is presented as today's news.

## Run it

```sh
python3 main.py
```

Writes `entry.png` (1024×1024, under 1 MiB) to `/output/entry.png` when
that directory exists, otherwise to the current directory. Runs offline in
under a second — all news text is embedded in `main.py`, and the page is
drawn with Pillow using system fonts only.

## Entry

Built for the make.fun bounty
[Today's News in One Image: sum up Sunday 6 December 2026 in a single page](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1).
