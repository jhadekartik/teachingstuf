#!/usr/bin/env python3
"""Generate 6 distinct 1280x720 thumbnails for Class 8 Maths (Part-II) Chapter 5."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

OUT_DIR = Path("/Users/jhadekartik/.gemini/antigravity/brain/3d6c1e72-f86c-4340-a0e6-7e61ccc88d4a")

FONT_BOLD = "/System/Library/Fonts/Supplemental/Arial Bold.ttf"
FONT_REG = "/System/Library/Fonts/Supplemental/Arial.ttf"

PARTS = [
    (1, "THE BALANCING ACT", "MEAN = LHS = RHS", "#38bdf8", "#0284c7"),
    (2, "SHIFT, SCALE & FREQ", "MEAN & MEDIAN RULES", "#10b981", "#059669"),
    (3, "SPREADSHEETS & Q1-Q6", "=SUM & =AVERAGE", "#a855f7", "#7e22ce"),
    (4, "LINE GRAPHS & Q7-Q11", "TRENDS OVER TIME", "#f59e0b", "#d97706"),
    (5, "INFOGRAPHICS & STRIPS", "WHEAT VS RICE & SLEEP", "#ec4899", "#be185d"),
    (6, "FINAL Qs & GAME OF HEX", "SUMMARY & 11x11 HEX", "#fbbf24", "#b45309"),
]


def make_thumb(part_no: int, title: str, hook: str, c1: str, c2: str):
    W, H = 1280, 720
    img = Image.new("RGB", (W, H), "#050814")
    drw = ImageDraw.Draw(img)

    # Subtle glowing radial accent on right
    for r in range(340, 20, -20):
        alpha = int(28 * (1 - r / 340))
        drw.ellipse([700 - r, 360 - r, 700 + r, 360 + r], outline=c1, width=2)

    f_badge = ImageFont.truetype(FONT_BOLD, 28)
    f_chap = ImageFont.truetype(FONT_BOLD, 34)
    f_title = ImageFont.truetype(FONT_BOLD, 62)
    f_hook = ImageFont.truetype(FONT_BOLD, 40)
    f_part = ImageFont.truetype(FONT_BOLD, 34)

    # Top pill
    drw.rounded_rectangle([54, 48, 560, 102], radius=12, fill=c1)
    drw.text((76, 59), "CLASS 8 MATHS • CHAPTER 5", font=f_badge, fill="#04070d")

    # Chapter name
    drw.text((56, 130), "TALES BY DOTS AND LINES", font=f_chap, fill="#fbbf24")

    # Main headline
    drw.text((56, 225), title, font=f_title, fill="#ffffff")
    drw.text((56, 325), hook, font=f_hook, fill=c1)

    # Part pill
    drw.rounded_rectangle([56, 560, 320, 635], radius=14, fill="#fbbf24")
    drw.text((88, 578), f"PART {part_no} / 6", font=f_part, fill="#04070d")

    # Right-side 3D decorative dot-plot / line-graph art
    pts = [(790, 470), (880, 350), (970, 410), (1060, 240), (1160, 180)]
    drw.line(pts, fill=c1, width=8)
    for px, py in pts:
        drw.ellipse([px - 16, py - 16, px + 16, py + 16], fill="#fbbf24", outline="#ffffff", width=3)

    drw.text((1120, 675), "jhadekartik", font=ImageFont.truetype(FONT_REG, 22), fill="#64748b")

    out = OUT_DIR / f"ch5_part{part_no}_thumb.jpg"
    img.save(out, quality=92)
    print(f"Saved {out}")


if __name__ == "__main__":
    for p in PARTS:
        make_thumb(*p)
