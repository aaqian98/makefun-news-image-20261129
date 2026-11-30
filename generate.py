#!/usr/bin/env python3
"""Generate one image summarising 29 Nov 2026 world news, gate-compliant.

make.fun bounty: news-image-20261129 — "Sum up 29 November's world news
in one image" ($100 USDC, entries close 2026-12-01 00:00 UTC).

Pure Pillow, no network, no extra packages. Run:
    python3 generate.py
Output: output/entry.png (1024 x 1024, under 1 MiB)
News data lives in news.json; full source URLs in SOURCES.md.
The sandbox entrypoint is main.ts, which copies entry.png to /output/entry.png.
"""
import json
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent
W, H = 1024, 1024
BG = (13, 20, 36)
CARD = (255, 255, 255)
INK = (17, 24, 39)
MUTED = (90, 100, 120)
ACCENT = (217, 119, 6)


def font(name, size):
    p = f"/usr/share/fonts/truetype/dejavu/{name}"
    return ImageFont.truetype(p, size) if Path(p).exists() else ImageFont.load_default()


F_TITLE = font("DejaVuSans-Bold.ttf", 40)
F_DATE = font("DejaVuSans.ttf", 28)
F_TAG = font("DejaVuSans-Bold.ttf", 20)
F_HEAD = font("DejaVuSans-Bold.ttf", 27)
F_BODY = font("DejaVuSans.ttf", 20)
F_SRC = font("DejaVuSans.ttf", 17)
F_FOOT = font("DejaVuSans.ttf", 15)


def wrap(draw, text, fnt, width):
    lines, cur = [], ""
    for w in text.split():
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
    d.text((32, 24), data["title"], font=F_TITLE, fill=(255, 255, 255))
    d.text((32, 72), data["date"], font=F_DATE, fill=(253, 230, 138))
    d.rectangle([32, 116, 992, 120], fill=ACCENT)
    x0s, y0s = [32, 524], [132, 408, 684]
    cw, ch = 468, 260
    for i, item in enumerate(data["items"][:6]):
        x, y = x0s[i % 2], y0s[i // 2]
        d.rounded_rectangle([x, y, x + cw, y + ch], radius=14, fill=CARD)
        d.rectangle([x, y, x + cw, y + 8], fill=ACCENT)
        d.text((x + 18, y + 20), f"{i+1:02d}  ·  {item['tag']}", font=F_TAG, fill=ACCENT)
        yy = y + 52
        for line in wrap(d, item["headline"], F_HEAD, cw - 36)[:2]:
            d.text((x + 18, yy), line, font=F_HEAD, fill=INK)
            yy += 33
        yy += 6
        for line in wrap(d, item["body"], F_BODY, cw - 36)[:3]:
            d.text((x + 18, yy), line, font=F_BODY, fill=(55, 65, 81))
            yy += 26
        d.text((x + 18, y + ch - 28), item["source"], font=F_SRC, fill=MUTED)
    d.text((32, 962), data["footer"], font=F_FOOT, fill=(148, 163, 184))
    out = ROOT / "output" / "entry.png"
    out.parent.mkdir(parents=True, exist_ok=True)
    img.save(out)
    print(f"saved {out}  {img.size}  {out.stat().st_size} bytes")


if __name__ == "__main__":
    main()
