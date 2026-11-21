"""
Generate 6 Distinct 16:9 Thumbnails for Class 7 Maths Chapter 3: A Peek Beyond the Point.
Mandatory Rules:
- Display CLASS 7 MATHS • CHAPTER 3 and Full Chapter Name "A PEEK BEYOND THE POINT"
- Distinct theme, color accent, Part number & curiosity/exam hook per thumbnail
- Saved into artifact directory: ch7_3_part{1..6}_thumb.jpg
"""

from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ART_DIR = Path("/Users/jhadekartik/.gemini/antigravity/brain/3d6c1e72-f86c-4340-a0e6-7e61ccc88d4a")

FONT_PATHS = [
    "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
    "/System/Library/Fonts/Helvetica.ttc",
    "/Library/Fonts/Arial.ttf",
]


def load_font(size):
    for p in FONT_PATHS:
        if Path(p).exists():
            try:
                return ImageFont.truetype(p, size)
            except Exception:
                pass
    return ImageFont.load_default()


THUMB_SPECS = [
    {
        "part": 1,
        "accent": (56, 189, 248),
        "bg2": (12, 34, 62),
        "hook": "1 cm = 10 TENTHS!",
        "topic": "Screws, 3D Rulers & Mixed Fractions",
        "math": "4 5/10 cm  =  45/10",
    },
    {
        "part": 2,
        "accent": (250, 204, 21),
        "bg2": (48, 32, 8),
        "hook": "3D HONEYBEE MATH!",
        "topic": "Honeybee, Hand Span & Hundredths",
        "math": "15 2/10 units  |  1/100",
    },
    {
        "part": 3,
        "accent": (16, 185, 129),
        "bg2": (6, 46, 36),
        "hook": "BASE-10 SECRET!",
        "topic": "Carry, Borrow & Place-Value Shifts",
        "math": "705 -> 70.5 -> 7.05",
    },
    {
        "part": 4,
        "accent": (244, 114, 182),
        "bg2": (52, 14, 42),
        "hook": "NEVER MISS A ZERO!",
        "topic": "mm-cm-m, g-kg & Rupee-Paise",
        "math": "254 g = 0.254 kg",
    },
    {
        "part": 5,
        "accent": (168, 85, 247),
        "bg2": (38, 16, 62),
        "hook": "6.456 vs 6.465?",
        "topic": "Number Lines, Zero Trap & Non-Decimals",
        "math": "4.5 hrs = 4:30!",
    },
    {
        "part": 6,
        "accent": (251, 146, 60),
        "bg2": (58, 22, 10),
        "hook": "Q1 TO Q16 SOLVED!",
        "topic": "Complete Final Exercise & Olympiad",
        "math": "9.476 + 1.025 = 10.501",
    },
]


def draw_thumb(spec):
    w, h = 1280, 720
    img = Image.new("RGB", (w, h), (6, 10, 18))
    draw = ImageDraw.Draw(img)

    # Smooth horizontal/diagonal dark gradient without flat borders
    bg2 = spec["bg2"]
    for y in range(h):
        f = y / h
        r = int(6 + (bg2[0] - 6) * f)
        g = int(10 + (bg2[1] - 10) * f)
        b = int(18 + (bg2[2] - 18) * f)
        draw.line([(0, y), (w, y)], fill=(r, g, b))

    ac = spec["accent"]
    # Decorative geometric math circles on right
    for rad, off in [(260, 0), (190, 1), (120, 2)]:
        cx, cy = 1030, 390
        c = tuple(max(12, int(v * (0.28 + 0.14 * off))) for v in ac)
        draw.ellipse([cx - rad, cy - rad, cx + rad, cy + rad], outline=c, width=6)

    f_hdr = load_font(34)
    f_ch = load_font(56)
    f_hook = load_font(74)
    f_top = load_font(40)
    f_math = load_font(48)
    f_part = load_font(42)

    # Top pill bar
    draw.rounded_rectangle([54, 46, 640, 114], radius=28, fill=ac)
    draw.text((84, 62), "CLASS 7 MATHS • CHAPTER 3", font=f_hdr, fill=(8, 12, 20))

    draw.rounded_rectangle([1010, 46, 1226, 114], radius=28, fill=(248, 250, 252))
    draw.text((1048, 59), f"PART {spec['part']}", font=f_part, fill=(15, 23, 42))

    # Full Chapter Name
    draw.text((58, 146), "A PEEK BEYOND THE POINT", font=f_ch, fill=(253, 224, 71))

    # Big Curiosity Hook
    draw.text((58, 245), spec["hook"], font=f_hook, fill=(255, 255, 255))

    # Part topic
    draw.text((58, 365), spec["topic"], font=f_top, fill=(203, 213, 225))

    # Highlight Formula
    draw.rounded_rectangle([56, 455, 835, 555], radius=18, fill=(15, 23, 42), outline=ac, width=4)
    draw.text((84, 478), spec["math"], font=f_math, fill=ac)

    # Subtle watermark
    draw.text((58, 635), "NCERT / Ganita Prakash • Full Exam-Ready Step-by-Step Solutions", font=load_font(26), fill=(148, 163, 184))
    draw.text((1110, 650), "jhadekartik", font=load_font(24), fill=(148, 163, 184))

    out = ART_DIR / f"ch7_3_part{spec['part']}_thumb.jpg"
    img.save(out, quality=94)
    print(f"Saved thumbnail: {out}")


def main():
    ART_DIR.mkdir(parents=True, exist_ok=True)
    for spec in THUMB_SPECS:
        draw_thumb(spec)


if __name__ == "__main__":
    main()
