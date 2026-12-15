"""Render an Emma's Attic Pinterest pin (1000x1500).
Usage: python3 make_pin.py <photo> <out.jpg> "<Title>" "<SUBTITLE>"
"""
import sys
from PIL import Image, ImageDraw, ImageFont, ImageOps

import os
F = os.environ.get("PIN_FONTS", "/tmp/pinfonts")
SERIF = f"{F}/fontsource-cormorant-garamond-5.3.1/files/cormorant-garamond-latin-500-normal.woff"
SERIF_I = f"{F}/fontsource-cormorant-garamond-5.3.1/files/cormorant-garamond-latin-500-italic.woff"
SANS = f"{F}/fontsource-jost-5.3.1/files/jost-latin-400-normal.woff"

W, H, PANEL = 1000, 1500, 380
CREAM, INK, SOFT = (244, 238, 228), (58, 50, 44), (120, 108, 98)


def spaced(draw, xy_center_y, text, font, fill, tracking):
    widths = [draw.textlength(c, font=font) for c in text]
    total = sum(widths) + tracking * (len(text) - 1)
    x = (W - total) / 2
    for c, w in zip(text, widths):
        draw.text((x, xy_center_y), c, font=font, fill=fill, anchor="lm")
        x += w + tracking


def fit(draw, text, path, size, maxw):
    while size > 30:
        f = ImageFont.truetype(path, size)
        if draw.textlength(text, font=f) <= maxw:
            return f
        size -= 2
    return ImageFont.truetype(path, size)


def main(photo, out, title, subtitle):
    img = ImageOps.exif_transpose(Image.open(photo)).convert("RGB")
    top = ImageOps.fit(img, (W, H - PANEL), Image.LANCZOS, centering=(0.5, 0.5))
    pin = Image.new("RGB", (W, H), CREAM)
    pin.paste(top, (0, 0))
    d = ImageDraw.Draw(pin)
    y0 = H - PANEL
    spaced(d, y0 + 62, subtitle.upper(), ImageFont.truetype(SANS, 22), SOFT, 5)
    tf = fit(d, title, SERIF, 70, W - 120)
    d.text((W / 2, y0 + 160), title, font=tf, fill=INK, anchor="mm")
    d.line([(W / 2 - 40, y0 + 240), (W / 2 + 40, y0 + 240)], fill=SOFT, width=2)
    d.text((W / 2, y0 + 300), "emmasatticstudio.com",
           font=ImageFont.truetype(SERIF_I, 40), fill=INK, anchor="mm")
    pin.save(out, "JPEG", quality=88)


if __name__ == "__main__":
    main(*sys.argv[1:5])
