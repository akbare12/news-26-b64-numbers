# The World in One Page — 26 November 2026

[![make.fun · news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/akbare12/news-26-b64-numbers/rank.svg)](https://make.fun/bounty/news-image-20261126/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/akbare12/news-26-b64-numbers/reward.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)

One image summing up the world's news of **Thursday, 26 November 2026**:
50 stories on a single page — 3 heroes, 10 cards, 37 also — plus a
12-pin world map, a timeline strip, and a date check that names what
was deliberately left out because it happened on another day.

## Layout (V62)

- Masthead: "THE WORLD IN ONE PAGE" · 50 STORIES · Thursday, 26 November 2026
- Date check (2 rows): everything here happened or was first reported
  on 26 Nov 2026; COP31, Shenzhou-24, the Cairo tanker blast, the
  Cartagena hostages and the Huawei verdict are listed as left out.
- Also first: 37 more stories in 3 columns, each tagged
  [C] confirmed, [R] reported, or [CL] claim / 25 Nov event.
- Middle: 10 story cards on the left (2×5), a tall 12-pin world map
  on the right with a pin index underneath. Pins sit at their real
  lon/lat positions (equirectangular projection, lon −125…155,
  lat 78…−58); every label clears every dot by ≥ 9 px. Cologne's dot
  is nudged ~8 px east with a leader line to its true spot so it
  clears London's dot (true Cologne sits 10.6 px from London at
  this scale).
- Bottom: 3 heroes as vertical columns — Macy's 100th Thanksgiving
  Parade postponed by the storm, the IRGC tanker-mine claim off
  Khasab, and the Trump-tariff market rebound — each with art, a
  headline, a deck, a "WHY IT MATTERS" line and a stat bar.
- Timeline strip, then a footer with the tag legend and sources.

## How it is built

- `gen.py` renders `entry.png` (1024×1024) with Pillow at build time.
  It asserts the story count (3 + 10 + 37 = 50), the tag rules, a
  duplicate-word scan across all rendered text, pin geometry
  (lon/lat projection, dots ≥ 18 px apart, labels clear of dots),
  and that every string fits its column by real font metrics.
- `main.py` is standard-library only: it copies the bundled
  `entry.png` to `$MAKEFUN_OUTPUT_DIR/entry.png` and verifies the
  copy byte-for-byte (SHA-256). The grader runs stdlib-only, so no
  Pillow import is allowed there.

## Verification

- `entry.png`: 1024×1024 px, 172945 bytes (limit 1048576 bytes)
- SHA-256: `c99bdc95d580cc73e1baf5bb2e06d9c9bfcecc7e96638857cf88f6a4ffad87dd`
- Stories: 3 heroes + 10 cards + 37 also = 50
- Pins: 12, each mapped to a story shown on the page
- Stdlib-venv simulation: exit 0, output SHA-256 matches the bundled
  file exactly (venv without Pillow, different cwd, empty out dir,
  read-only repo copy)

## License

MIT — see `LICENSE`.
