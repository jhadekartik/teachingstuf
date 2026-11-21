# -*- coding: utf-8 -*-
"""Generate 1280x720 crisp 3D-styled thumbnails for Ch 3 Parts 2, 4, 5, 6 using Pillow."""
import math
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter

OUT = Path("/Users/jhadekartik/.gemini/antigravity/brain/3d6c1e72-f86c-4340-a0e6-7e61ccc88d4a")

FONT_BOLD = "/System/Library/Fonts/Supplemental/Arial Bold.ttf"
if not Path(FONT_BOLD).exists():
    FONT_BOLD = "/System/Library/Fonts/Helvetica.ttc"

SPECS = [
    ("ch3_part2_thumb.jpg", "PART 2: DIVIDING A WHOLE & SET 1", (251, 191, 36), "coins_tri"),
    ("ch3_part4_thumb.jpg", "PART 4: INVERSE PROPORTION & SET 3", (56, 189, 248), "inverse_curve"),
    ("ch3_part5_thumb.jpg", "PART 5: SET 4 (Q1-Q4, Q6-Q7)", (16, 185, 129), "sleep_donuts"),
    ("ch3_part6_thumb.jpg", "PART 6: SET 4 (Q5, Q8-Q12) & SUMMARY", (168, 85, 247), "transport_speed"),
]


def draw_pill(draw, x, y, w, h, text, border_col, text_col, font):
    draw.rounded_rectangle([x, y, x + w, y + h], radius=h // 2, fill=(10, 18, 36), outline=border_col, width=4)
    bbox = draw.textbbox((0, 0), text, font=font)
    tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
    draw.text((x + (w - tw) // 2, y + (h - th) // 2 - 3), text, font=font, fill=text_col)


def make_thumb(fname, sub, accent, kind):
    W, H = 1280, 720
    img = Image.new("RGB", (W, H), (5, 9, 20))
    draw = ImageDraw.Draw(img)

    # Subtle grid
    for gx in range(0, W, 48):
        draw.line([(gx, 0), (gx, H)], fill=(15, 23, 42), width=1)
    for gy in range(0, H, 48):
        draw.line([(0, gy), (W, gy)], fill=(15, 23, 42), width=1)

    # Glow backdrop on right
    glow = Image.new("RGB", (W, H), (0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.ellipse([680, 100, 1240, 620], fill=(accent[0] // 4, accent[1] // 4, accent[2] // 4))
    glow = glow.filter(ImageFilter.GaussianBlur(70))
    img = Image.blend(img, glow, 0.55)
    draw = ImageDraw.Draw(img)

    f_badge = ImageFont.truetype(FONT_BOLD, 22)
    f_title = ImageFont.truetype(FONT_BOLD, 74)
    f_sub = ImageFont.truetype(FONT_BOLD, 22)
    f_lbl = ImageFont.truetype(FONT_BOLD, 24)

    draw_pill(draw, 58, 95, 560, 52, "CLASS 8 MATHS (PART-II)  |  CHAPTER 3", (56, 189, 248), (226, 232, 240), f_badge)

    # 3D drop shadow title
    for off, col in [(5, (0, 0, 0)), (0, (255, 255, 255))]:
        draw.text((58 + off, 195 + off), "PROPORTIONAL", font=f_title, fill=col)
    for off, col in [(5, (0, 0, 0)), (0, accent)]:
        draw.text((58 + off, 285 + off), "REASONING-2", font=f_title, fill=col)

    draw_pill(draw, 58, 415, 595, 58, sub, accent, (255, 255, 255), f_sub)

    # Right 3D graphics
    if kind == "coins_tri":
        bars = [(220, (251, 191, 36), "Rs.10"), (170, (56, 189, 248), "Rs.5"), (120, (168, 85, 247), "Rs.2"), (75, (16, 185, 129), "Rs.1")]
        for i, (bh, col, lbl) in enumerate(bars):
            bx = 755 + i * 110
            by = 560 - bh
            draw.rounded_rectangle([bx, by, bx + 80, 560], radius=14, fill=(col[0] // 2, col[1] // 2, col[2] // 2), outline=col, width=4)
            draw.text((bx + 12, by + bh // 2 - 12), lbl, font=f_lbl, fill=(255, 255, 255))
        draw.polygon([(765, 260), (1145, 260), (1035, 115)], outline=(253, 224, 71), fill=(25, 35, 65), width=5)
        draw.text((875, 210), "20 : 60 : 100 deg", font=f_lbl, fill=(253, 224, 71))

    elif kind == "inverse_curve":
        draw.line([(740, 120), (740, 560), (1190, 560)], fill=(148, 163, 184), width=5)
        pts = []
        for i in range(41):
            t = 0.18 + (i / 40) * 0.82
            px = int(740 + t * 430)
            py = int(560 - (72 / t))
            pts.append((px, py))
        draw.line(pts, fill=(56, 189, 248), width=8)
        f_big = ImageFont.truetype(FONT_BOLD, 48)
        draw.text((890, 210), "x * y = k", font=f_big, fill=(253, 224, 71))
        draw.text((890, 280), "x1*y1 = x2*y2", font=f_lbl, fill=(74, 222, 128))

    elif kind == "sleep_donuts":
        vals = [18, 8, 13, 20]
        for i, v in enumerate(vals):
            cx = 835 + (i % 2) * 230
            cy = 240 + (i // 2) * 230
            r = 76
            draw.ellipse([cx - r, cy - r, cx + r, cy + r], outline=(30, 58, 138), width=26)
            end_ang = -90 + (v / 24) * 360
            draw.arc([cx - r, cy - r, cx + r, cy + r], start=-90, end=end_ang, fill=(251, 191, 36), width=26)
            draw.text((cx - 22, cy - 14), f"{v}h", font=f_lbl, fill=(255, 255, 255))

    else:
        cx, cy, r = 960, 360, 185
        slices = [(120, (16, 185, 129)), (90, (56, 189, 248)), (60, (245, 158, 11)), (60, (168, 85, 247)), (30, (239, 68, 68))]
        ang = -90
        for deg, col in slices:
            draw.pieslice([cx - r, cy - r, cx + r, cy + r], start=ang, end=ang + deg, fill=col, outline=(5, 9, 20), width=5)
            ang += deg
        draw.text((cx + 35, cy - 75), "120 deg", font=f_lbl, fill=(255, 255, 255))
        draw.text((cx + 45, cy - 45), "BUS", font=f_lbl, fill=(255, 255, 255))

    out_path = OUT / fname
    img.save(out_path, quality=95)
    print("Saved", out_path)


if __name__ == "__main__":
    for fname, sub, accent, kind in SPECS:
        make_thumb(fname, sub, accent, kind)
