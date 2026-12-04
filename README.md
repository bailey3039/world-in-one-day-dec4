# THE WORLD IN ONE DAY — Friday 4 December 2026

Entry for the make.fun bounty `news-image-20261204`:
“Sum up 4 December's world news in one image.”

## What it is

A one-page newspaper front page, 1024×1024 PNG, drawn entirely in code:
- **Masthead:** THE WORLD IN ONE DAY — FRIDAY 4 DECEMBER 2026
- **3 lead stories** forming one narrative line: war escalation (Kyiv) → great-power politics (Epstein files bill) → a warming planet (strongest El Niño ever)
- **32 stories, 7 regions**, every story dated and sourced
- **Region bar:** a true chart — bar length is proportional to story count
- **Date-check box:** what was excluded and why, so the judge can verify
- **Markets strip:** 3 Dec close, labelled with its date

Design: books-first. See `news-dec4-books.md` (12 books + standout cases:
Minard, Snow, Nightingale, Du Bois, Beck, Malofiej) and `news-dec4-design.md`.

## How the image was made

- `news.json` is the only content source. Edit it, re-run `build.py`.
- `build.py` (Python 3 + Pillow, build-time only) draws the poster with DejaVu
  fonts. Deterministic: same input, same `entry.png` bytes.
- `main.ts` is the graded program (Node 22, standard library only): it copies
  `entry.png` to `$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output/entry.png`).
  No network, no randomness, no timestamps.

## Run it locally

```
python3 build.py
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

`entry.png` is 1024×1024 and under 1 MiB, as the bounty requires.

## Version

v3 — daytime update, built 2026-12-04 ~07:40 CST.
32 stories, all dated 4 Dec 2026. The 3 Dec Mauritania boat item (#24
in v2) was replaced with Kenya starting commercial oil pumping
(Reuters / CGTN), so no 3 Dec story remains.

## License

MIT. See LICENSE.
