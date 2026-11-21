#!/usr/bin/env python3
"""Generate Real 3D Diagram Thumbnails (Section 19) for Class 7 Maths Part-II Ch 7 (Parts 1-6)."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT = Path(__file__).resolve().parent.parent
ARTIFACTS = Path("/Users/jhadekartik/.gemini/antigravity/brain/3d6c1e72-f86c-4340-a0e6-7e61ccc88d4a")

FONT_BOLD = "/System/Library/Fonts/Supplemental/Arial Bold.ttf"
FONT_REG = "/System/Library/Fonts/Supplemental/Arial.ttf"

THUMB_SPECS = [
    (1, 2, "BALANCE &\nMOBILES", "Fig. 7.1 to 7.8\nCrack Any Scale!", (56, 189, 248)),
    (2, 5, "LINEAR\nEQUATIONS", "LHS = RHS\nSacks & Matchsticks", (251, 191, 36)),
    (3, 5, "WORD\nPROBLEMS", "Transposition\nShortcut Trick!", (52, 211, 153)),
    (4, 3, "MIND THE\nMISTAKE!", "9 Classic Traps\n& How to Fix Them", (248, 113, 113)),
    (5, 1, "ANCIENT\nBIJAGANITA", "Brahmagupta &\nFunction Machines", (168, 85, 247)),
    (6, 19, "MASTER\nCH 7 + PYQ", "Maze, Magic Trick\n& 100% Exam Prep!", (34, 211, 238)),
]


def make_thumb(pnum: int, slide_idx: int, big_title: str, hook: str, accent):
    slug = f"maths7_p2_ch7_part{pnum}_16x9"
    stills = sorted((ROOT / "video_code_projects" / "Class 7" / slug / "stills").glob("still_*.png"))
    still_path = stills[min(slide_idx, len(stills) - 1)]

    src = Image.open(still_path).convert("RGB")
    sw, sh = src.size
    # Crop right diagram panel (removing top header bar & bottom caption)
    crop = src.crop((int(sw * 0.58), int(sh * 0.14), int(sw * 0.99), int(sh * 0.93)))
    crop = crop.resize((680, 590), Image.Resampling.LANCZOS)

    canvas = Image.new("RGB", (1280, 720), (0, 0, 0))
    glow = Image.new("RGB", (1280, 720), (0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.ellipse((620, 90, 1240, 650), fill=(accent[0] // 5, accent[1] // 5, accent[2] // 5))
    glow = glow.filter(ImageFilter.GaussianBlur(70))
    canvas = Image.blend(canvas, glow, 0.75)

    canvas.paste(crop, (585, 68))

    draw = ImageDraw.Draw(canvas)
    f_top = ImageFont.truetype(FONT_BOLD, 28)
    f_ch = ImageFont.truetype(FONT_BOLD, 24)
    f_big = ImageFont.truetype(FONT_BOLD, 82)
    f_hook = ImageFont.truetype(FONT_BOLD, 34)
    f_part = ImageFont.truetype(FONT_BOLD, 34)

    draw.text((54, 48), "CLASS 7 MATHS • CHAPTER 7", font=f_top, fill=accent)
    draw.text((54, 88), "FINDING THE UNKNOWN (NCERT)", font=f_ch, fill=(248, 250, 252))

    y = 175
    for line in big_title.split("\n"):
        draw.text((54, y), line, font=f_big, fill=(255, 255, 255))
        y += 94

    y += 22
    for line in hook.split("\n"):
        draw.text((54, y), line, font=f_hook, fill=(251, 191, 36))
        y += 46

    # Clean Part pill at bottom-left
    draw.rounded_rectangle((54, 595, 250, 662), radius=14, fill=accent)
    draw.text((90, 610), f"PART {pnum}", font=f_part, fill=(0, 0, 0))

    out_path = ARTIFACTS / f"ch7_p2_7_part{pnum}_thumb.jpg"
    canvas.save(out_path, quality=95)
    print(f"[THUMB SAVED] {out_path}")


if __name__ == "__main__":
    for spec in THUMB_SPECS:
        make_thumb(*spec)
