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


def gradient_circle(size: int) -> Image.Image:
    image = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(image)
    for index in range(size // 2, 0, -1):
        ratio = index / (size / 2)
        red = int(255 - (255 - 198) * (1 - ratio))
        green = int(227 - (227 - 139) * (1 - ratio))
        blue = int(235 - (235 - 123) * (1 - ratio))
        alpha = int(165 + 70 * ratio)
        bbox = (size / 2 - index, size / 2 - index, size / 2 + index, size / 2 + index)
        draw.rounded_rectangle(bbox, radius=index * 0.64, fill=(red, green, blue, alpha))
    return image


def draw_icon(size: int) -> Image.Image:
    icon = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    shadow = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    shadow_draw = ImageDraw.Draw(shadow)
    shadow_draw.rounded_rectangle(
        (22, 22, size - 22, size - 22),
        radius=44,
        fill=(198, 139, 123, 70),
    )
    shadow = shadow.filter(ImageFilter.GaussianBlur(14))
    icon.alpha_composite(shadow, (0, 10))
    icon.alpha_composite(gradient_circle(size), (0, 0))

    draw = ImageDraw.Draw(icon)
    draw.arc((55, 58, 128, 131), start=205, end=40, fill=(255, 250, 252, 255), width=11)
    draw.line((111, 84, 87, 84), fill=(113, 76, 88, 255), width=10)
    draw.rounded_rectangle((78, 84, 98, 100), radius=8, outline=(113, 76, 88, 255), width=10)
    draw.line((87, 100, 98, 100), fill=(113, 76, 88, 255), width=10)
    draw.polygon(
        [(114, 48), (117, 56), (125, 59), (117, 62), (114, 70), (111, 62), (103, 59), (111, 56)],
        fill=(255, 248, 251, 255),
    )
    draw.polygon(
        [(134, 78), (136, 83), (141, 85), (136, 87), (134, 92), (133, 87), (128, 85), (133, 83)],
        fill=(255, 244, 248, 255),
    )
    return icon


def generate_logo_png() -> None:
    width, height = 1400, 480
    image = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    icon = draw_icon(180)
    image.alpha_composite(icon, (42, 80))

    draw = ImageDraw.Draw(image)
    display_font = load_font("C:/Windows/Fonts/georgiab.ttf", 116)
    sans_font = load_font("C:/Windows/Fonts/arialbd.ttf", 28)
    body_font = load_font("C:/Windows/Fonts/arial.ttf", 30)

    draw.text((255, 95), "Glowora", fill="#5A4155", font=display_font)
    draw.text((260, 230), "GLOW BETTER, SPEND SMARTER", fill="#C68B7B", font=sans_font)
    draw.line((260, 276, 810, 276), fill="#F2C7D0", width=3)
    draw.text(
        (260, 300),
        "Premium beauty deals in skincare, cosmetics, and haircare",
        fill="#7C6676",
        font=body_font,
    )

    BRAND_DIR.mkdir(parents=True, exist_ok=True)
    PUBLIC_DIR.mkdir(parents=True, exist_ok=True)
    image.save(BRAND_DIR / "logo.png")
    image.save(PUBLIC_DIR / "logo.png")


def generate_favicon() -> None:
    icon = draw_icon(180)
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
