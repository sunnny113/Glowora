from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont


ROOT = Path(__file__).resolve().parent.parent
BRAND_DIR = ROOT / "brand"
PUBLIC_DIR = ROOT / "frontend" / "public" / "brand"


def load_font(path: str, size: int) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    try:
        return ImageFont.truetype(path, size)
    except OSError:
        return ImageFont.load_default()


def gradient_square(size: int) -> Image.Image:
    image = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(image)
    for index in range(size // 2, 0, -1):
        ratio = index / (size / 2)
        red = int(255 - (255 - 198) * (1 - ratio))
        green = int(231 - (231 - 139) * (1 - ratio))
        blue = int(239 - (239 - 123) * (1 - ratio))
        alpha = int(165 + 70 * ratio)
        bbox = (size / 2 - index, size / 2 - index, size / 2 + index, size / 2 + index)
        draw.rounded_rectangle(bbox, radius=index * 0.64, fill=(red, green, blue, alpha))
    return image


def draw_icon(size: int) -> Image.Image:
    icon = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    shadow = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    shadow_draw = ImageDraw.Draw(shadow)
    shadow_draw.rounded_rectangle((24, 24, size - 24, size - 24), radius=46, fill=(198, 139, 123, 68))
    shadow = shadow.filter(ImageFilter.GaussianBlur(14))
    icon.alpha_composite(shadow, (0, 10))
    icon.alpha_composite(gradient_square(size), (0, 0))

    draw = ImageDraw.Draw(icon)
    draw.arc((57, 60, 131, 134), start=205, end=40, fill=(255, 250, 252, 255), width=11)
    draw.line((116, 85, 89, 85), fill=(111, 77, 87, 255), width=10)
    draw.rounded_rectangle((80, 85, 101, 102), radius=8, outline=(111, 77, 87, 255), width=10)
    draw.line((89, 102, 101, 102), fill=(111, 77, 87, 255), width=10)
    draw.polygon(
        [(116, 50), (119, 59), (128, 62), (119, 65), (116, 74), (113, 65), (105, 62), (113, 59)],
        fill=(255, 248, 251, 255),
    )
    draw.polygon(
        [(137, 81), (139, 86), (144, 88), (139, 90), (137, 95), (135, 90), (130, 88), (135, 86)],
        fill=(255, 244, 248, 255),
    )
    return icon


def generate_logo_png() -> None:
    width, height = 1640, 520
    image = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    icon = draw_icon(188)
    image.alpha_composite(icon, (44, 92))

    draw = ImageDraw.Draw(image)
    display_font = load_font("C:/Windows/Fonts/georgiab.ttf", 116)
    sans_font = load_font("C:/Windows/Fonts/arialbd.ttf", 28)
    badge_font = load_font("C:/Windows/Fonts/arialbd.ttf", 34)
    body_font = load_font("C:/Windows/Fonts/arial.ttf", 30)

    draw.text((258, 104), "Glowora", fill="#5A4155", font=display_font)
    draw.rounded_rectangle((804, 112, 985, 162), radius=25, fill="#FFF3F6")
    draw.text((840, 121), "LUXE", fill="#C68B7B", font=badge_font)
    draw.text((262, 236), "GLOW BETTER, SPEND SMARTER", fill="#C68B7B", font=sans_font)
    draw.polygon(
        [(862, 228), (866, 239), (877, 243), (866, 247), (862, 258), (858, 247), (847, 243), (858, 239)],
        fill="#C68B7B",
    )
    draw.line((262, 286, 930, 286), fill="#F0CBD3", width=3)
    draw.text(
        (262, 314),
        "Premium beauty deals in skincare, cosmetics, and haircare for India",
        fill="#7C6676",
        font=body_font,
    )

    BRAND_DIR.mkdir(parents=True, exist_ok=True)
    PUBLIC_DIR.mkdir(parents=True, exist_ok=True)
    image.save(BRAND_DIR / "logo.png")
    image.save(PUBLIC_DIR / "logo.png")


def generate_favicon() -> None:
    icon = draw_icon(188)
    icon.save(BRAND_DIR / "favicon.ico", sizes=[(64, 64), (32, 32), (16, 16)])
    icon.save(PUBLIC_DIR / "favicon.ico", sizes=[(64, 64), (32, 32), (16, 16)])


def copy_svgs() -> None:
    PUBLIC_DIR.mkdir(parents=True, exist_ok=True)
    for filename in ("logo.svg", "favicon.svg"):
        target = PUBLIC_DIR / filename
        target.write_text((BRAND_DIR / filename).read_text(encoding="utf-8"), encoding="utf-8")


def main() -> None:
    generate_logo_png()
    generate_favicon()
    copy_svgs()


if __name__ == "__main__":
    main()
