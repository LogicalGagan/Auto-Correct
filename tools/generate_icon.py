from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


def build_icon(size: int) -> Image.Image:
    outer_color = "#3FA9F5"
    inner_color = "#D9F1FF"
    image = Image.new("RGBA", (size, size), (255, 255, 255, 0))
    draw = ImageDraw.Draw(image)

    margin = max(4, size // 10)
    inner_margin = margin + max(4, size // 12)
    draw.ellipse((margin, margin, size - margin, size - margin), fill=outer_color)
    draw.ellipse(
        (inner_margin, inner_margin, size - inner_margin, size - inner_margin),
        fill=inner_color,
    )

    try:
        font = ImageFont.truetype("arialbd.ttf", max(18, size // 2))
    except OSError:
        font = ImageFont.load_default()

    draw.text((size * 0.38, size * 0.18), "A", fill=outer_color, font=font, anchor="mm")
    draw.line(
        (
            size * 0.30,
            size * 0.65,
            size * 0.42,
            size * 0.78,
            size * 0.68,
            size * 0.44,
        ),
        fill=outer_color,
        width=max(2, size // 16),
        joint="curve",
    )
    return image


def main() -> None:
    root = Path(__file__).resolve().parents[1]
    assets_dir = root / "assets"
    assets_dir.mkdir(parents=True, exist_ok=True)

    base = build_icon(256)
    png_path = assets_dir / "app-icon.png"
    ico_path = assets_dir / "app-icon.ico"

    base.save(png_path)
    base.save(ico_path, sizes=[(16, 16), (24, 24), (32, 32), (48, 48), (64, 64), (128, 128), (256, 256)])

    print(f"Generated {png_path}")
    print(f"Generated {ico_path}")


if __name__ == "__main__":
    main()
