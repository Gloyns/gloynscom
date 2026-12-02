#!/usr/bin/env python3
"""
Turn a photo into gloyns. blog artwork: the photo rebuilt from rows of
uppercase text on deep purple, each letter coloured by how light the photo is
at that spot (the style of the "AI Search & The Future of Publishing" image).

Usage:
  python3 scripts/bitart.py PHOTO "TEXT TO REPEAT" OUTPUT_NAME

Writes:
  images/blog/OUTPUT_NAME.webp        1600x900, for the post header and og:image
  images/cards/OUTPUT_NAME.webp       800x450, for the homepage and blog cards

Then set in the post's front matter:
  image: '/images/blog/OUTPUT_NAME.webp'
  card_image: '/images/cards/OUTPUT_NAME.webp'
"""
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageOps, ImageFilter

W, H = 1600, 900
CELL_W, CELL_H = 12, 17          # one letter per cell
FONT_SIZE = 15
BG = (52, 10, 104)               # deep purple

# Letter colour by brightness, dark to light
STOPS = [
    (0.00, (60, 16, 112)),       # almost the background
    (0.35, (105, 34, 140)),      # dim purple
    (0.52, (205, 35, 62)),       # red
    (0.76, (246, 98, 62)),       # orange-red
    (0.93, (255, 255, 255)),     # white highlights
]

ROOT = Path(__file__).resolve().parent.parent


def colour_for(v):
    for (p0, c0), (p1, c1) in zip(STOPS, STOPS[1:]):
        if v <= p1:
            t = (v - p0) / (p1 - p0)
            return tuple(round(a + (b - a) * t) for a, b in zip(c0, c1))
    return STOPS[-1][1]


def load_font():
    for path in ["/System/Library/Fonts/Menlo.ttc", "/System/Library/Fonts/SFNSMono.ttf"]:
        try:
            return ImageFont.truetype(path, FONT_SIZE, index=1)  # Menlo Bold
        except (OSError, IndexError):
            try:
                return ImageFont.truetype(path, FONT_SIZE)
            except OSError:
                continue
    return ImageFont.load_default()


def render(photo, text):
    src = Image.open(photo).convert("L")
    src = ImageOps.fit(src, (W, H), Image.LANCZOS, centering=(0.5, 0.4))
    src = ImageOps.equalize(ImageOps.autocontrast(src, cutoff=1)).filter(ImageFilter.GaussianBlur(1.5))
    cols, rows = W // CELL_W, H // CELL_H
    small = src.resize((cols, rows), Image.LANCZOS)

    letters = "".join(ch for ch in text.upper() if ch.isalnum() or ch in " '.,!?")
    letters = letters.replace("  ", " ") + " "

    out = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(out)
    font = load_font()
    x0 = (W - cols * CELL_W) // 2
    y0 = (H - rows * CELL_H) // 2
    i = 0
    for r in range(rows):
        for c in range(cols):
            ch = letters[i % len(letters)]
            i += 1
            if ch == " ":
                continue
            v = small.getpixel((c, r)) / 255
            d.text((x0 + c * CELL_W, y0 + r * CELL_H), ch, font=font, fill=colour_for(v))
    return out


def main():
    if len(sys.argv) != 4:
        print(__doc__)
        sys.exit(1)
    photo, text, name = sys.argv[1], sys.argv[2], sys.argv[3]
    art = render(photo, text)
    (ROOT / "images/blog").mkdir(parents=True, exist_ok=True)
    (ROOT / "images/cards").mkdir(parents=True, exist_ok=True)
    art.save(ROOT / f"images/blog/{name}.webp", "WEBP", quality=82)
    art.resize((800, 450), Image.LANCZOS).save(ROOT / f"images/cards/{name}.webp", "WEBP", quality=82)
    print(f"images/blog/{name}.webp\nimages/cards/{name}.webp")


if __name__ == "__main__":
    main()
