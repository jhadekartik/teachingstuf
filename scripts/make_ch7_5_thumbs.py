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
    (1, "INTERSECTING LINES!", "Linear Pairs, VOA, 90° & Fig. 5.5", "a + b = 180°  |  a = c  (VOA)", (16, 185, 129)),
    (2, "LIVE PAPER FOLDING!", "Origami Creases, Notations & Dot Grid", "2^n + 1 Rule  |  >  >>  90°", (168, 85, 247)),
    (3, "TRANSVERSAL SECRETS!", "Corresponding F-Angles & Set Square", "8 Angles -> Max 4 Distinct!", (56, 189, 248)),
    (4, "Z & C ANGLE PROOFS!", "Alternate, Co-Interior & Examples 1-4", "Z = Equal  |  C = 180°", (245, 158, 11)),
    (5, "ALL 10 FIG 5.30 Qs!", "Q1(a) to Q1(j) Step-by-Step Solutions", "48° to 122° Full Exam Marks!", (236, 72, 153)),
    (6, "ZIG-ZAG 4-MARK PYQ!", "Q2-Q6, Algebraic PYQs & Illusions", "Angle NOP = 56° + 52° = 108°", (239, 68, 68)),
]

for pnum, hook, sub, badge_txt, col in PARTS:
    img = Image.new("RGB", (1280, 720), (8, 12, 24))
    draw = ImageDraw.Draw(img)

    # Subtle radial glow circles on right
    for r, alpha in [(260, 28), (190, 42), (120, 60)]:
        c = (col[0] // 3, col[1] // 3, col[2] // 3)
        draw.ellipse([1020 - r, 410 - r, 1020 + r, 410 + r], outline=col, width=3)

    # Top pill: CLASS 7 MATHS • CHAPTER 5
    f_pill = ImageFont.truetype(FONT_BOLD, 28)
    f_part = ImageFont.truetype(FONT_BOLD, 30)
    f_ch = ImageFont.truetype(FONT_BOLD, 38)
    f_hook = ImageFont.truetype(FONT_BOLD, 74)
    f_sub = ImageFont.truetype(FONT_BOLD, 32)
    f_badge = ImageFont.truetype(FONT_BOLD, 36)
    f_foot = ImageFont.truetype(FONT_REG, 24)

    draw.rounded_rectangle([54, 44, 595, 104], radius=30, fill=col)
    draw.text((82, 58), "CLASS 7 MATHS • CHAPTER 5", font=f_pill, fill=(10, 14, 24))

    draw.rounded_rectangle([1015, 44, 1226, 104], radius=30, fill=(248, 250, 252))
    draw.text((1058, 56), f"PART {pnum}", font=f_part, fill=(10, 14, 24))

    # Chapter Title
    draw.text((58, 140), "PARALLEL AND INTERSECTING LINES", font=f_ch, fill=(250, 204, 21))

    # Main Curiosity Hook
    draw.text((58, 225), hook, font=f_hook, fill=(255, 255, 255))

    # Subtitle
    draw.text((58, 335), sub, font=f_sub, fill=(203, 213, 225))

    # Formula / Key Hook Box
    draw.rounded_rectangle([58, 430, 860, 520], radius=16, fill=(15, 23, 42), outline=col, width=3)
    draw.text((86, 454), badge_txt, font=f_badge, fill=col)

    # Footer + watermark
    draw.text((58, 635), "NCERT / Ganita Prakash • Full Exam-Ready Step-by-Step Solutions", font=f_foot, fill=(148, 163, 184))
    draw.text((1110, 645), "jhadekartik", font=f_foot, fill=(148, 163, 184))

    out_path = ART / f"ch7_5_part{pnum}_thumb.jpg"
    img.save(out_path, quality=92)
    print(f"Saved {out_path.name}")
