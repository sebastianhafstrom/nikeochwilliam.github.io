"""Render the N&W favicon from the Figma spec (node 4434:120).

Spec: 218x218 frame, fully rounded (circle), fill #F8F4EF; text "N&W" in
Brittany Signature 48px, line-height 102.6px, colour #5C7382, centred.
Usage (from the repo root, needs Pillow):
    python3 tools/make_favicon.py assets/fonts/BrittanySignature.ttf .
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

FRAME = 218
FONT_SIZE = 48
LINE_HEIGHT = 102.6
BG = (0xF8, 0xF4, 0xEF, 255)
FG = (0x5C, 0x73, 0x82, 255)
SCALE = 8  # supersample, then downscale


def render(font_path: str, square_background: bool) -> Image.Image:
    size = FRAME * SCALE
    img = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    if square_background:
        draw.rectangle([0, 0, size, size], fill=BG)
    else:
        draw.ellipse([0, 0, size - 1, size - 1], fill=BG)

    font = ImageFont.truetype(font_path, FONT_SIZE * SCALE)
    ascent, descent = font.getmetrics()
    text = "N&W"
    advance = font.getlength(text)
    # Figma centres the font's ascent+descent box inside the line-height box,
    # and the line box is centred in the frame by the auto-layout.
    line_h = LINE_HEIGHT * SCALE
    line_top = (size - line_h) / 2
    baseline = line_top + (line_h - (ascent + descent)) / 2 + ascent
    x = (size - advance) / 2
    draw.text((x, baseline), text, font=font, fill=FG, anchor="ls")
    return img


def main() -> None:
    font_path, root = sys.argv[1], Path(sys.argv[2])
    round_icon = render(font_path, square_background=False)
    square_icon = render(font_path, square_background=True)

    def resized(img: Image.Image, px: int) -> Image.Image:
        return img.resize((px, px), Image.LANCZOS)

    resized(round_icon, 192).save(root / "assets" / "favicon-192.png")
    resized(round_icon, 48).save(
        root / "favicon.ico", sizes=[(16, 16), (32, 32), (48, 48)]
    )
    # iOS fills transparent pixels with black and rounds the corners itself,
    # so the home-screen icon uses the square background.
    resized(square_icon, 180).save(root / "assets" / "apple-touch-icon.png")


if __name__ == "__main__":
    main()
