"""Build the raster favicons from assets/favicon.svg (Figma node 4434:120).

The SVG is a 218x218 circle (rect rx=109) with the "N&W" lettering already
outlined, so no font is needed. macOS Quick Look (`qlmanage`) renders it at
high resolution, but not at the requested size: it draws the icon smaller in
the top-left corner of a white canvas. So we also render a square-cornered
copy, whose cream background fills the whole icon, use its extent to crop
both renders, then mask the circle with Pillow and scale down to each size.

Usage (from the repo root, macOS with Pillow installed):
    python3 tools/make_favicon.py
"""
import re
import subprocess
import tempfile
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw

ROOT = Path(__file__).resolve().parent.parent
SVG = ROOT / "assets" / "favicon.svg"
RENDER = 1744  # 8x the 218px frame


def render(svg_text: str, workdir: Path, name: str) -> Image.Image:
    src = workdir / f"{name}.svg"
    src.write_text(svg_text)
    subprocess.run(
        ["qlmanage", "-t", "-s", str(RENDER), "-o", str(workdir), str(src)],
        check=True,
        capture_output=True,
    )
    return Image.open(workdir / f"{name}.svg.png").convert("RGBA")


def main() -> None:
    svg = SVG.read_text()
    # iOS fills transparency with black and rounds corners itself, so the
    # home-screen icon uses a square background (same colour, rx removed).
    square_svg = re.sub(r'rx="109"', 'rx="0"', svg, count=1)

    with tempfile.TemporaryDirectory() as tmp:
        workdir = Path(tmp)
        round_img = render(svg, workdir, "round")
        square_img = render(square_svg, workdir, "square")

    white = Image.new("RGB", square_img.size, (255, 255, 255))
    drawn = ImageChops.difference(square_img.convert("RGB"), white).convert("L")
    box = drawn.point(lambda v: 255 if v > 3 else 0).getbbox()
    if box is None:
        raise SystemExit("Quick Look produced an empty render")
    round_img = round_img.crop(box)
    square_img = square_img.crop(box)

    mask = Image.new("L", round_img.size, 0)
    ImageDraw.Draw(mask).ellipse([0, 0, round_img.width - 1, round_img.height - 1], fill=255)
    round_img.putalpha(mask)

    def resized(img: Image.Image, px: int) -> Image.Image:
        return img.resize((px, px), Image.LANCZOS)

    resized(round_img, 192).save(ROOT / "assets" / "favicon-192.png")
    resized(round_img, 48).save(
        ROOT / "favicon.ico", sizes=[(16, 16), (32, 32), (48, 48)]
    )
    resized(square_img, 180).save(ROOT / "assets" / "apple-touch-icon.png")


if __name__ == "__main__":
    main()
