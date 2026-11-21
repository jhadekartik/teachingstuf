# -*- coding: utf-8 -*-
"""Generate 1280x720 crisp 3D-styled thumbnails for Ch 4 Parts 1-6 using Pillow."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter

OUT = Path("/Users/jhadekartik/.gemini/antigravity/brain/3d6c1e72-f86c-4340-a0e6-7e61ccc88d4a")
FONT_BOLD = "/System/Library/Fonts/Supplemental/Arial Bold.ttf"
if not Path(FONT_BOLD).exists():
    FONT_BOLD = "/System/Library/Fonts/Helvetica.ttc"

SPECS = [
    ("ch4_part1_thumb.jpg", "PART 1: FRACTALS & ART", (236, 72, 153), "fractals"),
    ("ch4_part2_thumb.jpg", "PART 2: IMAGINATION & PROFILES", (56, 189, 248), "profiles"),
    ("ch4_part3_thumb.jpg", "PART 3: EULER & CUBE/CUBOID NETS", (16, 185, 129), "nets"),
    ("ch4_part4_thumb.jpg", "PART 4: CURVED NETS & SHORTEST PATH", (245, 158, 11), "ant_path"),
    ("ch4_part5_thumb.jpg", "PART 5: PROJECTIONS, SHADOWS & VIEWS", (168, 85, 247), "views"),
    ("ch4_part6_thumb.jpg", "PART 6: ISOMETRIC GRIDS & SUMMARY", (251, 191, 36), "isometric"),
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
    for gx in range(0, W, 48):
        draw.line([(gx, 0), (gx, H)], fill=(15, 23, 42), width=1)
    for gy in range(0, H, 48):
        draw.line([(0, gy), (W, gy)], fill=(15, 23, 42), width=1)

    glow = Image.new("RGB", (W, H), (0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.ellipse([680, 100, 1240, 620], fill=(accent[0] // 3, accent[1] // 3, accent[2] // 3))
    glow = glow.filter(ImageFilter.GaussianBlur(70))
    img = Image.blend(img, glow, 0.55)
    draw = ImageDraw.Draw(img)

    f_badge = ImageFont.truetype(FONT_BOLD, 22)
    f_title = ImageFont.truetype(FONT_BOLD, 64)
    f_sub = ImageFont.truetype(FONT_BOLD, 21)
    f_lbl = ImageFont.truetype(FONT_BOLD, 24)

    draw_pill(draw, 54, 92, 560, 52, "CLASS 8 MATHS (PART-II)  |  CHAPTER 4", (56, 189, 248), (226, 232, 240), f_badge)
    for off, col in [(5, (0, 0, 0)), (0, (255, 255, 255))]:
        draw.text((54 + off, 188 + off), "EXPLORING SOME", font=f_title, fill=col)
    for off, col in [(5, (0, 0, 0)), (0, accent)]:
        draw.text((54 + off, 272 + off), "GEOMETRIC THEMES", font=f_title, fill=col)
    draw_pill(draw, 54, 412, 605, 58, sub, accent, (255, 255, 255), f_sub)

    if kind == "fractals":
        draw.rectangle([780, 175, 1130, 525], fill=(236, 72, 153), outline=(255, 255, 255), width=4)
        draw.rectangle([897, 292, 1013, 408], fill=(5, 9, 20), outline=(255, 255, 255), width=3)
        for ox in [780, 897, 1014]:
            for oy in [175, 292, 409]:
                if ox == 897 and oy == 292:
                    continue
                draw.rectangle([ox + 38, oy + 38, ox + 78, oy + 78], fill=(5, 9, 20))
    elif kind == "profiles":
        draw.ellipse([755, 160, 965, 370], fill=(16, 185, 129), outline=(255, 255, 255), width=4)
        draw.polygon([(1050, 170), (940, 520), (1180, 520)], fill=(168, 85, 247), outline=(255, 255, 255), width=4)
        draw.rectangle([760, 410, 910, 540], fill=(56, 189, 248), outline=(255, 255, 255), width=4)
    elif kind == "nets":
        for c, r in [(1, 0), (0, 1), (1, 1), (2, 1), (3, 1), (1, 2)]:
            x0, y0 = 760 + c * 95, 210 + r * 95
            draw.rounded_rectangle([x0, y0, x0 + 88, y0 + 88], radius=10, fill=(16, 185, 129), outline=(255, 255, 255), width=3)
        draw.text((835, 535), "F + V - E = 2", font=f_lbl, fill=(253, 224, 71))
    elif kind == "ant_path":
        draw.polygon([(780, 470), (1120, 470), (1120, 210)], fill=(30, 58, 138), outline=(56, 189, 248), width=5)
        draw.line([(780, 470), (1120, 210)], fill=(251, 191, 36), width=7)
        draw.text((885, 490), "32 cm", font=f_lbl, fill=(125, 211, 252))
        draw.text((1132, 330), "24", font=f_lbl, fill=(233, 213, 255))
        draw.text((870, 285), "40 cm!", font=f_lbl, fill=(74, 222, 128))
    elif kind == "views":
        for i, (txt, col) in enumerate([("FRONT", (56, 189, 248)), ("TOP", (16, 185, 129)), ("SIDE", (168, 85, 247))]):
            bx = 735 + i * 165
            draw.rounded_rectangle([bx, 260, bx + 145, 430], radius=14, fill=(col[0] // 3, col[1] // 3, col[2] // 3), outline=col, width=4)
            draw.text((bx + 32, 332), txt, font=f_lbl, fill=(255, 255, 255))
    else:
        draw.polygon([(955, 165), (1125, 265), (1125, 465), (955, 565), (785, 465), (785, 265)], fill=(30, 58, 138), outline=(251, 191, 36), width=5)
        draw.line([(955, 365), (955, 165)], fill=(251, 191, 36), width=4)
        draw.line([(955, 365), (785, 465)], fill=(56, 189, 248), width=4)
        draw.line([(955, 365), (1125, 465)], fill=(16, 185, 129), width=4)

    img.save(OUT / fname, quality=95)
    print("Saved", OUT / fname)


if __name__ == "__main__":
    for spec in SPECS:
        make_thumb(*spec)
