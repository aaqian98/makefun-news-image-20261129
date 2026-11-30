#!/usr/bin/env python3
"""Generate one image summarising 29 Nov 2026 world news.

make.fun bounty: news-image-20261129 — "Sum up 29 November's world news
in one image" ($100 USDC, entries close 2026-12-01 00:00 UTC).

Pure Pillow, no network, no extra packages. Run:
    python3 generate.py
Output: output/news-2026-11-29.png (1600 x 2000)
News data lives in news.json; full source URLs in SOURCES.md.
"""
import json
import textwrap
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent
W, H = 1600, 2000
BG = (13, 20, 36)          # deep navy
CARD = (255, 255, 255)
INK = (17, 24, 39)
MUTED = (90, 100, 120)
ACCENT = (217, 119, 6)     # amber
LINE = (226, 232, 240)


def font(name, size):
    for p in (
        f"/usr/share/fonts/truetype/dejavu/{name}",
        f"/usr/share/fonts/truetype/liberation/{name}",
    ):
        if Path(p).exists():
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


F_TITLE = font("DejaVuSans-Bold.ttf", 64)
F_DATE = font("DejaVuSans.ttf", 34)
F_TAG = font("DejaVuSans-Bold.ttf", 26)
F_HEAD = font("DejaVuSans-Bold.ttf", 38)
F_BODY = font("DejaVuSans.ttf", 30)
F_SRC = font("DejaVuSans.ttf", 24)
F_FOOT = font("DejaVuSans.ttf", 24)


def wrap(draw, text, fnt, width):
    lines = []
    for para in text.split("\n"):
        lines += textwrap.wrap(para, width=52) if False else []
        # wrap by pixel width
        words, cur = para.split(), ""
        for w in words:
            trial = f"{cur} {w}".strip()
            if draw.textlength(trial, font=fnt) <= width:
                cur = trial
            else:
                if cur:
                    lines.append(cur)
                cur = w
        if cur:
            lines.append(cur)
    return lines


def main():
    data = json.loads((ROOT / "news.json").read_text(encoding="utf-8"))
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)

    # Header
    d.text((80, 64), data["title"], font=F_TITLE, fill=(255, 255, 255))
    d.text((80, 150), data["date"], font=F_DATE, fill=(253, 230, 138))
    d.rectangle([80, 210, 1520, 214], fill=ACCENT)

    # Cards: 2 columns x 3 rows
    x0, y0 = 80, 250
    cw, ch, gap = 700, 500, 40
    for i, item in enumerate(data["items"]):
        x = x0 + (i % 2) * (cw + gap)
        y = y0 + (i // 2) * (ch + gap)
        d.rounded_rectangle([x, y, x + cw, y + ch], radius=28, fill=CARD)
        d.rectangle([x, y, x + cw, y + 10], fill=ACCENT)
        d.text((x + 36, y + 30), f"{i+1:02d}  ·  {item['tag']}",
               font=F_TAG, fill=ACCENT)
        head_lines = wrap(d, item["headline"], F_HEAD, cw - 72)
        hy = y + 78
        for line in head_lines[:2]:
            d.text((x + 36, hy), line, font=F_HEAD, fill=INK)
            hy += 48
        body_lines = wrap(d, item["body"], F_BODY, cw - 72)
        by = hy + 14
        for line in body_lines[:5]:
            d.text((x + 36, by), line, font=F_BODY, fill=(55, 65, 81))
            by += 42
        d.text((x + 36, y + ch - 52), item["source"], font=F_SRC, fill=MUTED)

    # Footer
    d.text((80, 1880), data["footer"], font=F_FOOT, fill=(148, 163, 184))
    out = ROOT / "output" / "news-2026-11-29.png"
    out.parent.mkdir(parents=True, exist_ok=True)
    img.save(out)
    print(f"saved {out}  {img.size}  {out.stat().st_size} bytes")


if __name__ == "__main__":
    main()
