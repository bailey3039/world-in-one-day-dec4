#!/usr/bin/env python3
"""Render THE WORLD IN ONE DAY — Friday 4 December 2026.

Books-first design: see news-dec4-books.md and news-dec4-design.md.
Content lives in news.json only. This script is deterministic: no network,
no randomness, no timestamps. Same news.json -> same entry.png bytes.
Run:  python3 build.py   (writes entry.png next to this file)
"""
import json
import textwrap
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
FONT_DIR = Path("/usr/share/fonts/truetype/dejavu")
W = H = 1024
PAPER = (248, 244, 233)
INK = (20, 20, 20)
GREY = (102, 102, 102)
LIGHT = (210, 204, 188)
RED = (180, 35, 24)
BLACK = (10, 10, 10)

REGION_COLORS = {
    "ASIA": (47, 107, 79),
    "EUROPE": (29, 78, 137),
    "AMERICAS": (138, 90, 0),
    "AFRICA": (122, 59, 46),
    "MIDDLE EAST": (91, 74, 138),
    "OCEANIA": (14, 124, 123),
    "GLOBAL": (85, 85, 85),
}
REGION_ORDER = ["ASIA", "EUROPE", "AMERICAS", "AFRICA", "MIDDLE EAST", "OCEANIA", "GLOBAL"]


def font(name, size):
    return ImageFont.truetype(str(FONT_DIR / name), size)


F_TITLE = font("DejaVuSans-Bold.ttf", 44)
F_DATE = font("DejaVuSans.ttf", 16)
F_LEAD_TAG = font("DejaVuSans-Bold.ttf", 10)
F_LEAD_HEAD = font("DejaVuSans-Bold.ttf", 15)
F_LEAD_DECK = font("DejaVuSans.ttf", 12)
F_TAG = font("DejaVuSans-Bold.ttf", 9)
F_HEAD = font("DejaVuSans-Bold.ttf", 13)
F_SUM = font("DejaVuSans.ttf", 11)
F_SRC = font("DejaVuSans.ttf", 9)
F_FOOT = font("DejaVuSans.ttf", 10)
F_FOOT_B = font("DejaVuSans-Bold.ttf", 10)


def wrap(text, fnt, width_px):
    """Greedy wrap by pixel width; returns list of lines."""
    words, lines, cur = text.split(), [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if fnt.getlength(trial) <= width_px:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def trunc(text, fnt, width_px):
    if fnt.getlength(text) <= width_px:
        return text
    while text and fnt.getlength(text + "...") > width_px:
        text = text[:-1]
    return text + "..."


def main():
    data = json.loads((HERE / "news.json").read_text(encoding="utf-8"))
    stories = data["stories"]
    leads = data["leads"]

    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # --- Masthead (Harrower: flag) ---
    d.rectangle([0, 0, W, 96], fill=BLACK)
    d.text((W / 2, 14), data["title"], font=F_TITLE, fill=(248, 244, 233), anchor="ma")
    d.text((W / 2, 66), data["date_line"], font=F_DATE, fill=(200, 190, 170), anchor="ma")
    d.rectangle([0, 96, W, 100], fill=RED)

    # --- Lead row: 3 modular cards, lead 1 double width ---
    lead_boxes = [(16, 104, 496, 148), (528, 104, 232, 148), (776, 104, 232, 148)]
    for (x, y, w, h), lead in zip(lead_boxes, leads):
        d.rectangle([x, y, x + w, y + h], outline=INK, width=2)
        d.rectangle([x, y, x + w, y + 22], fill=INK)
        tag = f"LEAD {lead['n']}  ·  {lead['region']}  ·  {lead['date']}"
        d.text((x + 8, y + 5), tag, font=F_LEAD_TAG, fill=(248, 244, 233))
        lines = wrap(lead["headline"], F_LEAD_HEAD, w - 16)[:2]
        yy = y + 30
        for ln in lines:
            d.text((x + 8, yy), ln, font=F_LEAD_HEAD, fill=INK)
            yy += 18
        deck = wrap(lead["deck"], F_LEAD_DECK, w - 16)[:3]
        for ln in deck:
            d.text((x + 8, yy), ln, font=F_LEAD_DECK, fill=(60, 60, 60))
            yy += 15
        d.text((x + 8, y + h - 16), lead["source"], font=F_SRC, fill=GREY)

    # --- Region bar: true chart, bar length proportional to count (Minard/Tufte) ---
    counts = {r: sum(1 for s in stories if s["region"] == r) for r in REGION_ORDER}
    maxc = max(counts.values())
    d.text((16, 264), "REGIONS", font=F_TAG, fill=INK)
    seg_w = (1008 - 100) / 7
    for i, r in enumerate(REGION_ORDER):
        x = 100 + i * seg_w
        col = REGION_COLORS[r]
        d.text((x, 264), f"{r} {counts[r]}", font=F_TAG, fill=col)
        bar_w = max(6, int(110 * counts[r] / maxc))
        d.rectangle([x, 280, x + bar_w, 288], fill=col)

    d.line([(16, 298), (1008, 298)], fill=INK, width=2)

    # --- Story grid: small multiples, 3 columns ---
    cols = [stories[0:11], stories[11:22], stories[22:32]]
    col_x = [16, 352, 688]
    row_h = 636 / 11
    for ci, col_stories in enumerate(cols):
        x = col_x[ci]
        for ri, s in enumerate(col_stories):
            y = 304 + ri * row_h
            col = REGION_COLORS[s["region"]]
            d.text((x, y), f"{s['n']:02d} · {s['region']} · {s['date']}", font=F_TAG, fill=col)
            d.text((x + 288, y), s["source"], font=F_SRC, fill=GREY, anchor="ra")
            head_lines = wrap(s["headline"], F_HEAD, 320)[:2]
            yy = y + 13
            for ln in head_lines:
                d.text((x, yy), ln, font=F_HEAD, fill=INK)
                yy += 16
            d.text((x, yy), trunc(s["summary"], F_SUM, 320), font=F_SUM, fill=(60, 60, 60))
            if ri < len(col_stories) - 1:
                d.line([(x, y + row_h - 6), (x + 320, y + row_h - 6)], fill=LIGHT, width=1)

    # --- Footer: markets + date check + sources ---
    d.line([(16, 942), (1008, 942)], fill=INK, width=2)
    d.text((16, 950), data["markets"], font=F_FOOT_B, fill=INK)
    check_lines = wrap(data["date_check"], F_FOOT, 992)
    yy = 970
    for ln in check_lines[:2]:
        d.text((16, yy), ln, font=F_FOOT, fill=(60, 60, 60))
        yy += 13
    d.text((16, 1000), data["sources_line"], font=F_SRC, fill=GREY)

    out = HERE / "entry.png"
    img.save(out, format="PNG")
    print(f"wrote {out} {out.stat().st_size} bytes")


if __name__ == "__main__":
    main()
