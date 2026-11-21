#!/usr/bin/env python3
"""Generate 6 high-CTR 1280x720 thumbnails for Class 7 Maths Chapter 1: Large Numbers Around Us."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

OUT = Path("/Users/jhadekartik/.gemini/antigravity/brain/3d6c1e72-f86c-4340-a0e6-7e61ccc88d4a")

THUMBS = [
    (1, "40m vs 450m!", "1 LAKH & 3D HEIGHTS", "100 YEARS RICE • +1 LADDER • WATERFALL", "#38bdf8", "#fbbf24"),
    (2, "10L = 1 MILLION!", "INDIAN vs AMERICAN", "STICK DEBATE • 3-2-2-2 COMMAS • PYQs", "#4ade80", "#38bdf8"),
    (3, "MIN CLICKS TRICK!", "LAND OF TENS", "3D CALCULATORS • CHITTI & SIPPY", "#a855f7", "#fde047"),
    (4, "ROUNDING TRAP!", "NEAREST NEIGHBOURS", "5 CRORE PUZZLE • 20 INDIAN CITIES", "#f59e0b", "#4ade80"),
    (5, "5-SEC MULTIPLY!", "PRODUCT PATTERNS", "×5 / ×25 / ×125 • DIGIT BOUNDS", "#38bdf8", "#4ade80"),
    (6, "1,80,000 COINS!", "WONDER Qs & PUZZLES", "STATUE OF UNITY • TOOTHPICK DIGITS", "#fbbf24", "#38bdf8"),
]


def load_font(size, bold=True):
    for p in [
        "/System/Library/Fonts/Supplemental/Arial Bold.ttf" if bold else "/System/Library/Fonts/Supplemental/Arial.ttf",
        "/System/Library/Fonts/Helvetica.ttc",
    ]:
        if Path(p).exists():
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def make_thumb(part, hook, topic, sub, c1, c2):
    W, H = 1280, 720
    img = Image.new("RGB", (W, H), (5, 8, 16))
    d = ImageDraw.Draw(img)

    f_badge = load_font(30, True)
    f_hook = load_font(56, True)
    f_topic = load_font(62, True)
    f_sub = load_font(30, True)
    f_part = load_font(38, True)
    f_wm = load_font(22, True)

    # Top Class + Chapter pill
    d.rounded_rectangle([54, 46, 560, 108], radius=14, fill=c1)
    d.text((78, 60), "CLASS 7 MATHS • CHAPTER 1", font=f_badge, fill=(4, 7, 13))

    # Full Chapter Name
    d.text((56, 128), "LARGE NUMBERS AROUND US", font=load_font(36, True), fill=(251, 191, 36))

    # Bold Curiosity Hook
    d.text((56, 200), hook, font=f_hook, fill=c2)

    # Topic
    d.text((56, 285), topic, font=f_topic, fill=(248, 250, 252))
    d.text((56, 372), sub, font=f_sub, fill=(148, 163, 184))

    # 3D-style visual icon on right
    d.rounded_rectangle([880, 180, 1210, 500], radius=24, outline=c1, width=5, fill=(10, 18, 34))
    d.text((925, 250), f"PART {part}", font=load_font(68, True), fill=c2)
    d.text((925, 345), "NCERT", font=load_font(46, True), fill=(248, 250, 252))
    d.text((925, 410), "100% SOLVED", font=load_font(34, True), fill=c1)

    # Bottom Part badge
    d.rounded_rectangle([54, 560, 320, 640], radius=16, fill=(251, 191, 36))
    d.text((92, 578), f"PART {part} / 6", font=f_part, fill=(4, 7, 13))

    d.text((1120, 670), "jhadekartik", font=f_wm, fill=(148, 163, 184))

    out_path = OUT / f"ch7_1_part{part}_thumb.jpg"
    img.save(out_path, quality=94)
    print(f"Saved {out_path}")


if __name__ == "__main__":
    for row in THUMBS:
        make_thumb(*row)