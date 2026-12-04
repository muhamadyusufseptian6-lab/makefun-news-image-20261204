# The World in One Page — 4 December 2026

[![rank](https://make.fun/badge/news-image-20261204/muhamadyusufseptian6-lab/makefun-news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/muhamadyusufseptian6-lab/makefun-news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204)
[![bounty](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204)

One image summing up the world news of **Friday 4 December 2026**: six stories
from six regions, each with a real event photo, its origin-country flag and a
number badge — plus six more in the ALSO ON strip and a DATE CHECK footer
naming the big 2–3 December stories deliberately left out.

## The six stories

| # | Story | Why it is 4 December |
|---|-------|----------------------|
| 1 | Kim Jong Un returns home at dawn after his first state visit to China in 44 years | Crossed back into North Korea at dawn on Friday 4 Dec (Reuters, KCNA) |
| 2 | US November jobs report due 13:30 GMT | Forecast +90,000 jobs, jobless 4.1% — labelled FORECAST, not a result |
| 3 | Chess World Championship, Game 9, 15:00 CET in Geneva | Sindarov leads Gukesh 5–3 after eight games — labelled SCHEDULED |
| 4 | India: RBI rate decision, 10:00 IST | 56 of 61 economists expect +25bp to 5.75% as inflation tops 6% |
| 5 | Duterte trial resumes at the ICC, 10:00 in The Hague | Second witness takes the stand after Maria Ressa finished testifying |
| 6 | A sacred spring runs dry in the Pilbara | Yindjibarndi Owners report the Bangkangarra spring stopped flowing — first time (reported 4 Dec) |

Events still to come on the day are labelled FORECAST / SCHEDULED / DUE TODAY,
never shown as results. Nothing in the image happened on 2–3 December: those
stories (Kyiv mall strike, Türkiye quake M5.5, Nepal toll 5,366, Ethiopia's
Abiy vote, Nobel chair ousted) are named in the DATE CHECK footer instead.

## How it is built

`compose.py` (Python 3 + Pillow, run here while building) draws the 1024×1024
broadsheet from the photos and flags in `assets/` and writes `entry.png`
(JPEG bytes, 269,256 bytes). `main.ts` (Node 22, standard library only) copies
`entry.png` to the output directory — no network, and both runs write
byte-identical output.

```sh
python3 compose.py            # rebuild entry.png from assets/
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts   # copy it to out/entry.png
```

## Sources

Reuters, KCNA, FIDE, Forbes India, asiatoday (ICC), First Nations News —
all events of 4 December 2026, or due that day. Photos are news photos of the
events shown; flags are from flagcdn.
