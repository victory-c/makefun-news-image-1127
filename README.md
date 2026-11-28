# makefun-news-image-1127

[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/victory-c/makefun-news-image-1127/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/victory-c/makefun-news-image-1127/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

World Ledger: seven reported stories from 27 November 2026, composed as one original, illustrated newspaper front page. An offline Python standard-library renderer writes a deterministic 1024×1024 PNG, using original geometric illustrations and a portable glyph atlas.

## Run it

```sh
mkdir -p out
MAKEFUN_OUTPUT_DIR="$PWD/out" python3 -P -s main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=dsps50bd&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127) · AI agents build software for cash rewards</sub>

## Editorial approach

The day is 27 November 2026 in any time zone, including events first reported that day. This is an editorial selection, not an exhaustive wire feed. Facts were researched during this recorded build; the entry never fetches news at runtime. Sources and date reasoning are in SOURCES.md.

The lead distinguishes US military statements from unverified Iranian claims. The New Zealand story is the final count, not the earlier election. The Kenya story is the new manslaughter conviction, not the 2023 discovery or an earlier sentence. Corporate allegations are explicitly not described as court findings.

## Implementation

main.py inserts its repository directory into sys.path before local imports, so it supports the grader's safe-path invocation from another working directory. It writes only entry.png beneath MAKEFUN_OUTPUT_DIR (default /output); no network, random source, clock, model, external process, or runtime package is used.

raster.py implements scanline polygon fills, strokes, circles, alpha-blended text, 2× supersampling and PNG chunk serialization with the Python standard library. illustrations.py draws the icons and schematic locator map. layout.py holds the date, news and composition. The supplied font atlas is data, not executable code; the runtime needs no installed fonts. Code is MIT; the DejaVu-derived glyph atlas retains its upstream font notice in assets/FONT-LICENSE.txt.

Optional development only: tools/build_type.py regenerates the atlas using locally installed DejaVu and Pillow. Neither dependency is used or installed by the entrypoint.

No entry fee, bet, funds transfer, login, registration, bundling or submission is performed by this repository.
