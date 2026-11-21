#!/usr/bin/env python3
"""Generate 5 distinct 1280x720 thumbnails for Class 8 Maths (Part-II) Chapter 7: Area."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

OUT_DIR = Path("/Users/jhadekartik/.gemini/antigravity/brain/3d6c1e72-f86c-4340-a0e6-7e61ccc88d4a")
FONT_BOLD = "/System/Library/Fonts/Supplemental/Arial Bold.ttf"
FONT_REG = "/System/Library/Fonts/Supplemental/Arial.ttf"

PARTS = [
    (1, "RECTANGLES & PATHS", "UNIT SQUARES & CROSSPATHS", "#38bdf8"),
    (2, "TRIANGLES & MIRROR", "1/2 x b x h & SULBA-SUTRAS", "#10b981"),
    (3, "POLYGONS & ||GRAMS", "DISSECTION: b x h PROOF", "#a855f7"),
    (4, "RHOMBUS & TRAPEZIUM", "1/2 d1 d2  &  1/2 h(a+b)", "#f59e0b"),
    (5, "REAL-LIFE UNITS", "A4, in^2, ACRES & SUMMARY", "#fbbf24"),
]


def make_thumb(part_no: int, title: str, hook: str, c1: str):
    W, H = 1280, 720
    img = Image.new("RGB", (W, H), "#050814")
    drw = ImageDraw.Draw(img)

    f_badge = ImageFont.truetype(FONT_BOLD, 28)
    f_chap = ImageFont.truetype(FONT_BOLD, 34)
    f_title = ImageFont.truetype(FONT_BOLD, 60)
    f_hook = ImageFont.truetype(FONT_BOLD, 34)
    f_part = ImageFont.truetype(FONT_BOLD, 34)

    drw.rounded_rectangle([54, 48, 560, 102], radius=12, fill=c1)
    drw.text((76, 59), "CLASS 8 MATHS • CHAPTER 7", font=f_badge, fill="#04070d")
    drw.text((56, 130), "AREA", font=f_chap, fill="#fbbf24")
    drw.text((56, 225), title, font=f_title, fill="#ffffff")
    drw.text((56, 325), hook, font=f_hook, fill=c1)
    drw.rounded_rectangle([56, 560, 320, 635], radius=14, fill="#fbbf24")
    drw.text((88, 578), f"PART {part_no} / 5", font=f_part, fill="#04070d")

    # Right-side geometric parallelogram/trapezium/rhombus art
    pts = [(850, 220), (1120, 220), (1040, 480), (770, 480)]
    drw.polygon(pts, outline=c1, width=6)
    drw.line([(850, 220), (850, 480)], fill="#fbbf24", width=4)

    drw.text((1120, 675), "jhadekartik", font=ImageFont.truetype(FONT_REG, 22), fill="#64748b")
    out = OUT_DIR / f"ch7_part{part_no}_thumb.jpg"
    img.save(out, quality=92)
    print(f"Saved {out}")


if __name__ == "__main__":
    for p in PARTS:
        make_thumb(*p)
