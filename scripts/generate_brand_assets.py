"""Generate the brand images of the integration.

Home Assistant >= 2025.6 looks for the brand assets of a custom integration in
the ``brand`` folder of the integration.  Run this script from the repository
root to regenerate the images:

    python scripts/generate_brand_assets.py

The images are composed from the official Shelly artwork that is vendored in
``scripts/assets`` (the mark and the wordmark of the Shelly integration that
Home Assistant ships) plus the product line of this integration.

``Shelly`` is a trademark of Allterco Robotics.  The artwork is used here only
to identify the hardware this integration talks to.
"""

from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

REPO_ROOT = Path(__file__).resolve().parent.parent
ASSET_DIR = Path(__file__).resolve().parent / "assets"
BRAND_DIR = REPO_ROOT / "custom_components" / "shelly_pro_3em_modbus" / "brand"

#: Deep navy background, dark enough to work in both Home Assistant themes.
BACKGROUND = (16, 24, 38, 255)
#: The blue of the official Shelly mark.
BLUE = (82, 165, 219, 255)
WHITE = (255, 255, 255, 255)

ICON_SIZE = 256
ICON_SCALES = (1, 2)
LOGO_SIZE = (512, 192)

PRODUCT = "3EM Pro Modbus"

#: Fonts that look close to the Home Assistant type face, best match first.
FONT_CANDIDATES = (
    "C:/Windows/Fonts/segoeuib.ttf",  # Segoe UI Bold
    "C:/Windows/Fonts/seguisb.ttf",  # Segoe UI Semibold
    "/System/Library/Fonts/Helvetica.ttc",
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    "DejaVuSans-Bold.ttf",
)


def _font(size: int, *, bold: bool = True) -> ImageFont.FreeTypeFont:
    """Load the first font of the platform that is available."""
    candidates = FONT_CANDIDATES if bold else FONT_CANDIDATES[1:]
    for candidate in candidates:
        try:
            return ImageFont.truetype(candidate, size)
        except OSError:
            continue
    raise SystemExit(f"no usable font found, tried: {', '.join(FONT_CANDIDATES)}")


def _load(name: str, colour: tuple[int, int, int, int]) -> Image.Image:
    """Load a vendored asset, crop it to its content and paint it in one colour."""
    image = Image.open(ASSET_DIR / name).convert("RGBA")
    bbox = image.getbbox()
    if bbox:
        image = image.crop(bbox)
    painted = Image.new("RGBA", image.size, colour)
    painted.putalpha(image.getchannel("A"))
    return painted


def _fit(image: Image.Image, width: int | None = None, height: int | None = None) -> Image.Image:
    """Scale an image to the given width or height, keeping the aspect ratio."""
    scale = (width / image.width) if width is not None else (height / image.height)
    size = (max(1, round(image.width * scale)), max(1, round(image.height * scale)))
    return image.resize(size, Image.LANCZOS)


def _text_width(text: str, font: ImageFont.FreeTypeFont, tracking: float = 0.0) -> float:
    """Width of a string including the extra space between the glyphs."""
    if not text:
        return 0.0
    return sum(font.getlength(char) for char in text) + tracking * (len(text) - 1)


def _draw_tracked(
    draw: ImageDraw.ImageDraw,
    text: str,
    font: ImageFont.FreeTypeFont,
    fill: tuple[int, int, int, int],
    *,
    x: float = 0.0,
    center_y: float,
    tracking: float = 0.0,
    center_x: float | None = None,
) -> None:
    """Draw vertically centred text, left aligned at ``x`` or centred on ``center_x``."""
    cursor = (center_x - _text_width(text, font, tracking) / 2) if center_x is not None else x
    for char in text:
        draw.text((cursor, center_y), char, font=font, fill=fill, anchor="lm")
        cursor += font.getlength(char) + tracking


def _paste_center(base: Image.Image, image: Image.Image, cx: float, cy: float) -> None:
    """Composite an image around a centre point."""
    base.alpha_composite(image, (round(cx - image.width / 2), round(cy - image.height / 2)))


def draw_icon(size: int) -> Image.Image:
    """Square icon: the Shelly mark above the product line of the integration."""
    mark = _load("shelly-mark.png", BLUE)
    image = Image.new("RGBA", (size, size), BACKGROUND)
    draw = ImageDraw.Draw(image)

    _paste_center(image, _fit(mark, width=round(size * 0.50)), size / 2, size * 0.405)
    _draw_tracked(
        draw,
        PRODUCT.upper(),
        _font(round(size * 0.072)),
        WHITE,
        center_y=size * 0.795,
        tracking=size * 0.0095,
        center_x=size / 2,
    )
    return image


def draw_logo(width: int, height: int) -> Image.Image:
    """Wide logo: the Shelly mark next to the wordmark and the product line."""
    mark = _load("shelly-mark.png", BLUE)
    wordmark = _load("shelly-wordmark.png", BLUE)
    image = Image.new("RGBA", (width, height), BACKGROUND)

    pad = round(height * 0.15)
    mark = _fit(mark, height=round(height * 0.62))
    wordmark = _fit(wordmark, height=round(height * 0.26))
    font = _font(round(height * 0.15), bold=False)
    tracking = height * 0.018
    line = _text_width(PRODUCT, font, tracking)

    # Centre the whole lockup, the two text lines left aligned with each other.
    gap = round(height * 0.16)
    left = (width - (mark.width + gap + max(wordmark.width, line))) / 2
    _paste_center(image, mark, left + mark.width / 2, height / 2)

    left += mark.width + gap
    text_gap = round(height * 0.06)
    top = (height - (wordmark.height + text_gap + font.size)) / 2

    image.alpha_composite(wordmark, (round(left), round(top)))
    _draw_tracked(
        ImageDraw.Draw(image),
        PRODUCT,
        font,
        WHITE,
        x=left,
        center_y=top + wordmark.height + text_gap + font.size / 2,
        tracking=tracking,
    )
    return image


def main() -> None:
    """Write the brand images."""
    BRAND_DIR.mkdir(parents=True, exist_ok=True)

    # The icon is drawn in a higher resolution and scaled down, which keeps the
    # edges of the mark and of the text smooth at every shipped size.
    master = draw_icon(1024)
    for scale in ICON_SCALES:
        name = "icon.png" if scale == 1 else f"icon@{scale}x.png"
        master.resize((ICON_SIZE * scale, ICON_SIZE * scale), Image.LANCZOS).save(BRAND_DIR / name)
        print(f"wrote {BRAND_DIR / name}")

    logo = draw_logo(LOGO_SIZE[0] * 2, LOGO_SIZE[1] * 2)
    for scale in (1, 2):
        name = "logo.png" if scale == 1 else f"logo@{scale}x.png"
        logo.resize((LOGO_SIZE[0] * scale, LOGO_SIZE[1] * scale), Image.LANCZOS).save(
            BRAND_DIR / name
        )
        print(f"wrote {BRAND_DIR / name}")


if __name__ == "__main__":
    main()
