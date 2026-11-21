#!/usr/bin/env python3
"""Generate 3 distinct 1280x720 thumbnails for Class 8 Maths (Part-II) Chapter 6."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

OUT_DIR = Path("/Users/jhadekartik/.gemini/antigravity/brain/3d6c1e72-f86c-4340-a0e6-7e61ccc88d4a")
FONT_BOLD = "/System/Library/Fonts/Supplemental/Arial Bold.ttf"
FONT_REG = "/System/Library/Fonts/Supplemental/Arial.ttf"

PARTS = [
    (1, "TRICKS & PYRAMIDS", "100M + 165 + D  &  a + 2b + c", "#38bdf8"),
    (2, "GRIDS & DIVISIBILITY", "CALENDAR MAGIC & 9, 11, 37", "#10b981"),
    (3, "WORD MODELS & GENIE", "PONDS, DOSA CART & SUMMARY", "#fbbf24"),
]


def make_thumb(part_no: int, title: str, hook: str, c1: str):
    W, H = 1280, 720
    img = Image.new("RGB", (W, H), "#050814")
    drw = ImageDraw.Draw(img)

    f_badge = ImageFont.truetype(FONT_BOLD, 28)
    f_chap = ImageFont.truetype(FONT_BOLD, 34)
    f_title = ImageFont.truetype(FONT_BOLD, 62)
    f_hook = ImageFont.truetype(FONT_BOLD, 34)
    f_part = ImageFont.truetype(FONT_BOLD, 34)

    drw.rounded_rectangle([54, 48, 560, 102], radius=12, fill=c1)
    drw.text((76, 59), "CLASS 8 MATHS • CHAPTER 6", font=f_badge, fill="#04070d")
    drw.text((56, 130), "ALGEBRA PLAY", font=f_chap, fill="#fbbf24")
    drw.text((56, 225), title, font=f_title, fill="#ffffff")
    drw.text((56, 325), hook, font=f_hook, fill=c1)
    drw.rounded_rectangle([56, 560, 320, 635], radius=14, fill="#fbbf24")
    drw.text((88, 578), f"PART {part_no} / 3", font=f_part, fill="#04070d")

    # Right-side Number Pyramid decoration
    rows = [(1, ["10"]), (2, ["4", "6"]), (3, ["1", "3", "3"])]
    for ri, (cnt, vals) in enumerate(rows):
        y = 190 + ri * 95
        sx = 1000 - (cnt * 95) // 2
        for ci, v in enumerate(vals):
            x = sx + ci * 95
            drw.rectangle([x, y, x + 90, y + 85], fill="#0f172a", outline=c1, width=4)
            drw.text((x + 32, y + 24), v, font=ImageFont.truetype(FONT_BOLD, 34), fill="#fbbf24")

    drw.text((1120, 675), "jhadekartik", font=ImageFont.truetype(FONT_REG, 22), fill="#64748b")
    out = OUT_DIR / f"ch6_part{part_no}_thumb.jpg"
    img.save(out, quality=92)
    print(f"Saved {out}")


if __name__ == "__main__":
    for p in PARTS:
        make_thumb(*p)
