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
    (1, "MULTIPLIER -> MULTIPLICAND!", "Sec 8.1 Tortoise, Flow Method & Ex Q1-Q5", "2/5 x 3 = 6/5  |  Milk, Canal, Oil & Moon (pp. 173-177)", (56, 189, 248)),
    (2, "UNIT-SQUARE GRID MAGIC!", "Fig. 8.1 & Fig. 8.2 Hatching + Brahmagupta", "3/4 x 2/5 = 3/10  |  5/4 x 3/2 = 15/8 (pp. 177-182)", (16, 185, 129)),
    (3, "APAVARTANA CANCELLING!", "Water Tank, Somu's Land, Saplings & Scaling", "Cancel FIRST!  |  Product Size & Order (pp. 182-186)", (245, 158, 11)),
    (4, "RECIPROCAL FLIP & LILAVATI!", "Sec 8.2 Division, Shulbasutra & Shaded Area", "a/b ÷ c/d = a/b x d/c  |  3/32 Puzzle (pp. 186-195)", (168, 85, 247)),
    (5, "ALL 10 DIVISION PROBLEMS!", "p. 196 Q1(1-10) & Lace, Ribbon, Flour Q2(a-c)", "3 2/3 ÷ 1 3/8 = 2 2/3  |  8 ÷ 1/4 = 32 (p. 196)", (236, 72, 153)),
    (6, "ANT COLONY & 8 QUEENS!", "Patiganita, Telescoping 1/n & Chess Puzzle", "29/32 Mango  |  (1-1/2)...(1-1/n) = 1/n (pp. 197-199)", (239, 68, 68)),
]

for pnum, hook, sub, badge_txt, col in PARTS:
    img = Image.new("RGB", (1280, 720), (8, 12, 24))
    draw = ImageDraw.Draw(img)

    # 5x4 glowing unit-square grid motif on right (Fig. 8.1 homage!)
    gx, gy, cs = 925, 250, 58
    for r in range(5):
        for c in range(4):
            fill = (250, 204, 21) if (r < 2 and c >= 1) else (col if (r < 2 and c < 1) else (15, 23, 42))
            draw.rectangle([gx + c * cs, gy + r * cs, gx + (c + 1) * cs - 2, gy + (r + 1) * cs - 2], fill=fill, outline=(248, 250, 252), width=2)

    f_pill = ImageFont.truetype(FONT_BOLD, 28)
    f_part = ImageFont.truetype(FONT_BOLD, 30)
    f_ch = ImageFont.truetype(FONT_BOLD, 38)
    f_hook = ImageFont.truetype(FONT_BOLD, 60)
    f_sub = ImageFont.truetype(FONT_BOLD, 29)
    f_badge = ImageFont.truetype(FONT_BOLD, 27)
    f_foot = ImageFont.truetype(FONT_REG, 24)

    draw.rounded_rectangle([54, 44, 595, 104], radius=30, fill=col)
    draw.text((82, 58), "CLASS 7 MATHS • CHAPTER 8", font=f_pill, fill=(10, 14, 24))

    draw.rounded_rectangle([1015, 44, 1226, 104], radius=30, fill=(248, 250, 252))
    draw.text((1058, 56), f"PART {pnum}", font=f_part, fill=(10, 14, 24))

    draw.text((58, 140), "WORKING WITH FRACTIONS", font=f_ch, fill=(250, 204, 21))
    draw.text((58, 225), hook, font=f_hook, fill=(255, 255, 255))
    draw.text((58, 330), sub, font=f_sub, fill=(203, 213, 225))

    draw.rounded_rectangle([58, 430, 865, 520], radius=16, fill=(15, 23, 42), outline=col, width=3)
    draw.text((82, 460), badge_txt, font=f_badge, fill=col)

    draw.text((58, 635), "NCERT / Ganita Prakash • Full Exam-Ready Step-by-Step Solutions", font=f_foot, fill=(148, 163, 184))
    draw.text((1110, 645), "jhadekartik", font=f_foot, fill=(148, 163, 184))

    out_path = ART / f"ch7_8_part{pnum}_thumb.jpg"
    img.save(out_path, quality=92)
    print(f"Saved {out_path.name}")
