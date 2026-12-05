[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/torriypii-cpu/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/torriypii-cpu/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

# Saturday 5 December 2026 — the day in one picture

Entry for the make.fun competition **news-image-20261205**,
"Sum up 5 December's world news in one image"
(https://make.fun/c/news-image-20261205).

`entry.png` (1024×1024) is a newspaper front page for the day: six
pictured stories and an "Also today" strip. The panel pictures were
generated in this session and the page was composed with Pillow by
`draw.py`. Every story was checked against a report first published on
5 December 2026; stories that turned out to belong to another day (the
Sarov nuclear-centre blast of 3–4 December, the Papua riot toll
announced on 4 December, and a Bundestag military-service vote that
aggregators re-dated from 5 December 2025) were left out.

| # | Story | Source |
|---|-------|--------|
| 1 | US Supreme Court refuses to halt the firing-squad execution of Fort Hood gunman Nidal Hasan; the Army's first military execution in 65 years is set for today | AP, 5 Dec 2026 01:03 UTC |
| 2 | A US F-16 crashes over the Strait of Hormuz; a drone boat helps rescue the pilot | AP, 5 Dec 2026 00:11 UTC |
| 3 | Fighting continues in South Kivu a day after Congo and Rwanda sign new deals in Washington; M23 rebels retake Luberika | Reuters, 5 Dec 2026 |
| 4 | Nvidia CEO Jensen Huang said he did not know or could not recall more than 200 times in a private interview | AP, 5 Dec 2026 00:31 UTC |
| 5 | Flu surges across the United States, fuelled by holiday shopping and gatherings | AP, 5 Dec 2026 |
| 6 | A judge allows Trump to close the Kennedy Center, but not to demolish it right away | AP, 5 Dec 2026 |

## Running it

The only program is `main.py`, plain Python 3 standard library, no
network. It copies `entry.png` beside it to the directory
`MAKEFUN_OUTPUT_DIR` names (`/output` by default), checks the PNG is
inside the size limits, confirms the copy is complete, and prints its
size and sha256:

    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
