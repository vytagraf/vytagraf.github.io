#!/usr/bin/env python3
"""Generate assets/og-card.png — the 1200x630 social-share card for vytagraf.dev.

Run with uv (no global install needed):

    uv run --with pillow python scripts/build_og_card.py

Uses a system serif (Georgia, with Times fallback). Swap in the Fraunces /
EB Garamond TTFs later if you want the card to match the live web fonts exactly.
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

W, H = 1200, 630
PARCHMENT = (244, 236, 216)
INK = (51, 39, 27)
MUTED = (94, 77, 58)
RUST = (154, 59, 27)

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets" / "og-card.png"

SERIF_BOLD = [
    "/System/Library/Fonts/Supplemental/Georgia Bold.ttf",
    "/Library/Fonts/Georgia Bold.ttf",
    "/System/Library/Fonts/Supplemental/Times New Roman Bold.ttf",
]
SERIF_ITALIC = [
    "/System/Library/Fonts/Supplemental/Georgia Italic.ttf",
    "/Library/Fonts/Georgia Italic.ttf",
    "/System/Library/Fonts/Supplemental/Times New Roman Italic.ttf",
]
SERIF_REGULAR = [
    "/System/Library/Fonts/Supplemental/Georgia.ttf",
    "/Library/Fonts/Georgia.ttf",
    "/System/Library/Fonts/Supplemental/Times New Roman.ttf",
]


def load(candidates, size):
    for path in candidates:
        if Path(path).exists():
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def draw_centered(draw, text, font, y, fill):
    box = draw.textbbox((0, 0), text, font=font)
    x = (W - (box[2] - box[0])) // 2 - box[0]
    draw.text((x, y), text, font=font, fill=fill)


def main():
    img = Image.new("RGB", (W, H), PARCHMENT)
    draw = ImageDraw.Draw(img)

    draw_centered(draw, "Vytagraf", load(SERIF_BOLD, 150), 195, INK)

    rule_w = 150
    draw.rectangle([(W - rule_w) // 2, 372, (W + rule_w) // 2, 376], fill=RUST)

    draw_centered(
        draw,
        "The index of meaning over your distributed life.",
        load(SERIF_ITALIC, 46),
        408,
        MUTED,
    )
    draw_centered(draw, "vytagraf.dev", load(SERIF_REGULAR, 30), 540, RUST)

    OUT.parent.mkdir(parents=True, exist_ok=True)
    img.save(OUT, "PNG")
    print(f"Wrote {OUT} ({W}x{H})")


if __name__ == "__main__":
    main()
