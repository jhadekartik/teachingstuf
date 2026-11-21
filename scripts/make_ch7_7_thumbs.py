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
    (1, "COMPASS MAGIC TRIANGLES!", "Sec 7.1-7.2 Equilateral, SSS & Circle Webs", "4cm Circles -> 60°-60°-60° | Q1-Q2 (pp. 146-151)", (56, 189, 248)),
    (2, "TRIANGLE INEQUALITY!", "Why 3+4<8 Fails, Tent-Tree-Pole & Circles", "a + b > c  |  All Figure It Out Q1-Q2 (pp. 151-156)", (16, 185, 129)),
    (3, "3 CASES OF CIRCLES!", "Touch vs Gap vs Intersect & Third Side Rule", "|a - b| < x < a + b  |  p. 159-160 Q1-Q3", (245, 158, 11)),
    (4, "SAS, ASA & PARALLEL RULE!", "Construct with Protractor & Angle Feasibility", "A + B < 180°  |  All p. 161-163 Exercises", (168, 85, 247)),
    (5, "180° ANGLE SUM PROOF!", "Euclid's Parallel Line, Paper Folding & Exterior", "A + B + C = 180°  |  Ext = A + B (pp. 164-167)", (236, 72, 153)),
    (6, "ALTITUDES & 3D SPIDER BOX!", "Inside/Outside Altitudes, 6 Types & Puzzle", "Sliding Set Square | 3D Unfold Shortcut (pp. 167-172)", (239, 68, 68)),
]

for pnum, hook, sub, badge_txt, col in PARTS:
    img = Image.new("RGB", (1280, 720), (8, 12, 24))
    draw = ImageDraw.Draw(img)

    # Geometric intersecting-circles + triangle motif on the right
    cx1, cy1, r = 980, 410, 145
    cx2, cy2 = 1125, 410
    draw.ellipse([cx1 - r, cy1 - r, cx1 + r, cy1 + r], outline=col, width=4)
    draw.ellipse([cx2 - r, cy2 - r, cx2 + r, cy2 + r], outline=(250, 204, 21), width=4)
    draw.polygon([(cx1, cy1), (cx2, cy2), (1052, 284)], outline=(248, 250, 252), width=5)

    f_pill = ImageFont.truetype(FONT_BOLD, 28)
    f_part = ImageFont.truetype(FONT_BOLD, 30)
    f_ch = ImageFont.truetype(FONT_BOLD, 34)
    f_hook = ImageFont.truetype(FONT_BOLD, 62)
    f_sub = ImageFont.truetype(FONT_BOLD, 29)
    f_badge = ImageFont.truetype(FONT_BOLD, 28)
    f_foot = ImageFont.truetype(FONT_REG, 24)

    draw.rounded_rectangle([54, 44, 595, 104], radius=30, fill=col)
    draw.text((82, 58), "CLASS 7 MATHS • CHAPTER 7", font=f_pill, fill=(10, 14, 24))

    draw.rounded_rectangle([1015, 44, 1226, 104], radius=30, fill=(248, 250, 252))
    draw.text((1058, 56), f"PART {pnum}", font=f_part, fill=(10, 14, 24))

    draw.text((58, 140), "A TALE OF THREE INTERSECTING LINES", font=f_ch, fill=(250, 204, 21))
    draw.text((58, 225), hook, font=f_hook, fill=(255, 255, 255))
    draw.text((58, 330), sub, font=f_sub, fill=(203, 213, 225))

    draw.rounded_rectangle([58, 430, 860, 520], radius=16, fill=(15, 23, 42), outline=col, width=3)
    draw.text((82, 460), badge_txt, font=f_badge, fill=col)

    draw.text((58, 635), "NCERT / Ganita Prakash • Full Exam-Ready Step-by-Step Solutions", font=f_foot, fill=(148, 163, 184))
    draw.text((1110, 645), "jhadekartik", font=f_foot, fill=(148, 163, 184))

    out_path = ART / f"ch7_7_part{pnum}_thumb.jpg"
    img.save(out_path, quality=92)
    print(f"Saved {out_path.name}")
