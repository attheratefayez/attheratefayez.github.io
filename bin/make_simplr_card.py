#!/usr/bin/env python3
"""Draw the simplr project thumbnail: assets/img/simplr/card.png.

Run from the repo root:  python3 bin/make_simplr_card.py
Needs Pillow (pip install pillow) and the DejaVu fonts.
The card is 4:3 to match the project card frame in _sass/_base.scss.
"""
from PIL import Image, ImageDraw, ImageFont

FONT_DIR = "/usr/share/fonts/TTF"  # DejaVu location on Arch; Ubuntu uses /usr/share/fonts/truetype/dejavu
OUT = "assets/img/simplr/card.png"
W, H = 1200, 900


def font(name, size):
    return ImageFont.truetype(f"{FONT_DIR}/{name}.ttf", size)


im = Image.new("RGB", (W, H), (30, 32, 40))
d = ImageDraw.Draw(im)

# Terminal window with the three window buttons
d.rounded_rectangle((60, 60, W - 60, H - 60), 18, fill=(40, 43, 54))
for i, colour in enumerate([(255, 95, 86), (255, 189, 46), (39, 201, 63)]):
    d.ellipse((92 + i * 34, 92, 112 + i * 34, 112), fill=colour)


def centre(y, text, f, fill):
    d.text((W / 2, y), text, font=f, fill=fill, anchor="mm")


centre(330, "simplr", font("DejaVuSansMono-Bold", 120), (230, 232, 240))
centre(470, "$ cmake --build build 2>&1 | simplr", font("DejaVuSansMono", 40), (120, 220, 140))
centre(590, "Explains C++ build errors in plain English", font("DejaVuSans", 38), (170, 175, 190))
centre(645, "using a local LLM.", font("DejaVuSans", 38), (170, 175, 190))

im.save(OUT, optimize=True)
print(f"wrote {OUT} ({W}x{H})")
