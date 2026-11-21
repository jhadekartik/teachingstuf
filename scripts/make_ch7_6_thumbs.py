#!/usr/bin/env python3
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ART = Path("/Users/jhadekartik/.gemini/antigravity/brain/3d6c1e72-f86c-4340-a0e6-7e61ccc88d4a")

FONT_BOLD = "/System/Library/Fonts/Supplemental/Arial Bold.ttf"
FONT_REG = "/System/Library/Fonts/Supplemental/Arial.ttf"
if not Path(FONT_BOLD).exists():
    FONT_BOLD = "/System/Library/Fonts/Helvetica.ttc"
    FONT_REG = "/System/Library/Fonts/Helvetica.ttc"

PARTS = [
    (1, "HEIGHT LINE-UP SECRET!", "Sec 6.1 Puzzles, Q1(a-f) & Q2(a-f)", "0, 1, 1, 2, 4, 1, 5  ->  [7,3,5,4,1,6,2]", (56, 189, 248)),
    (2, "PARITY DOT-PAIR PROOFS!", "Kishor's 5-Box Puzzle, Coins & 2n / 2n-1", "5 Odds = ODD != 30  |  100th = 200 & 199", (16, 185, 129)),
    (3, "3x3 MAGIC SQUARE PROOF!", "Circle-Sum Grids, 45 Rule & Centre = 5", "Magic Sum = 15  |  Transform +1 & x2", (245, 158, 11)),
    (4, "CHAUTISA YANTRA 4x4!", "Generalised m-Square, Lo Shu & Kubera", "Sum = 3m  |  m = 25 -> 75  |  4x4 = 34", (168, 85, 247)),
    (5, "VIRAHANKA-FIBONACCI!", "Poetry Beats (700 CE), Daisies & Parity", "1, 2, 3, 5, 8, 13, 21, 34  |  [O, E, O]", (236, 72, 153)),
    (6, "CRYPTARITHMS & Q1-Q11!", "T+T+T=UT, KP+KP=PRR, Bulbs & Gauss 5050", "99+1=100  |  91+10=101  |  77 = OFF!", (239, 68, 68)),
]

for pnum, hook, sub, badge_txt, col in PARTS:
    img = Image.new("RGB", (1280, 720), (8, 12, 24))
    draw = ImageDraw.Draw(img)

    for r in [260, 190, 120]:
        draw.ellipse([1020 - r, 410 - r, 1020 + r, 410 + r], outline=col, width=3)

    f_pill = ImageFont.truetype(FONT_BOLD, 28)
    f_part = ImageFont.truetype(FONT_BOLD, 30)
    f_ch = ImageFont.truetype(FONT_BOLD, 40)
    f_hook = ImageFont.truetype(FONT_BOLD, 70)
    f_sub = ImageFont.truetype(FONT_BOLD, 31)
    f_badge = ImageFont.truetype(FONT_BOLD, 33)
    f_foot = ImageFont.truetype(FONT_REG, 24)

    draw.rounded_rectangle([54, 44, 595, 104], radius=30, fill=col)
    draw.text((82, 58), "CLASS 7 MATHS • CHAPTER 6", font=f_pill, fill=(10, 14, 24))

    draw.rounded_rectangle([1015, 44, 1226, 104], radius=30, fill=(248, 250, 252))
    draw.text((1058, 56), f"PART {pnum}", font=f_part, fill=(10, 14, 24))

    draw.text((58, 140), "NUMBER PLAY", font=f_ch, fill=(250, 204, 21))
    draw.text((58, 225), hook, font=f_hook, fill=(255, 255, 255))
    draw.text((58, 335), sub, font=f_sub, fill=(203, 213, 225))

    draw.rounded_rectangle([58, 430, 880, 520], radius=16, fill=(15, 23, 42), outline=col, width=3)
    draw.text((86, 456), badge_txt, font=f_badge, fill=col)

    draw.text((58, 635), "NCERT / Ganita Prakash • Full Exam-Ready Step-by-Step Solutions", font=f_foot, fill=(148, 163, 184))
    draw.text((1110, 645), "jhadekartik", font=f_foot, fill=(148, 163, 184))

    out_path = ART / f"ch7_6_part{pnum}_thumb.jpg"
    img.save(out_path, quality=92)
    print(f"Saved {out_path.name}")
