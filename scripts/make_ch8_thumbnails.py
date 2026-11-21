"""Generate 3 distinct 1920x1080 thumbnails for Class 9 Maths Chapter 8."""
import math
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

OUT_DIR = Path("/Users/jhadekartik/.gemini/antigravity/brain/3d6c1e72-f86c-4340-a0e6-7e61ccc88d4a")
FONT_BOLD = "/System/Library/Fonts/Supplemental/Arial Bold.ttf"
W, H = 1920, 1080


def make_gradient(c1, c2):
    im = Image.new("RGB", (W, H), c1)
    draw = ImageDraw.Draw(im)
    for y in range(H):
        t = y / (H - 1)
        r = int(c1[0] + (c2[0] - c1[0]) * t)
        g = int(c1[1] + (c2[1] - c1[1]) * t)
        b = int(c1[2] + (c2[2] - c1[2]) * t)
        draw.line([(0, y), (W, y)], fill=(r, g, b))
    return im


def draw_header_and_titles(im, accent, part_lbl, big_title_1, big_title_2, subtitle):
    draw = ImageDraw.Draw(im)
    f_pill = ImageFont.truetype(FONT_BOLD, 40)
    f_chap = ImageFont.truetype(FONT_BOLD, 56)
    f_big = ImageFont.truetype(FONT_BOLD, 118)
    f_sub = ImageFont.truetype(FONT_BOLD, 44)

    # Top pill: CLASS 9 MATHS • CHAPTER 8
    pill_txt = "CLASS 9 MATHS • CHAPTER 8"
    draw.rounded_rectangle([90, 80, 790, 158], radius=38, fill=(10, 18, 38), outline=accent, width=4)
    draw.text((126, 97), pill_txt, font=f_pill, fill=(248, 250, 252))

    # Full Chapter Name
    draw.text((92, 188), "EXPLORING SEQUENCES", font=f_chap, fill=accent)
    draw.text((92, 254), "AND PROGRESSIONS", font=f_chap, fill=(248, 250, 252))

    # Big 3D-shadow Part Title
    for dx, dy, col in [(6, 6, (0, 0, 0)), (0, 0, (251, 191, 36))]:
        draw.text((92 + dx, 375 + dy), part_lbl, font=f_big, fill=col)
    for dx, dy, col in [(6, 6, (0, 0, 0)), (0, 0, (255, 255, 255))]:
        draw.text((92 + dx, 520 + dy), big_title_1, font=f_big, fill=col)
    if big_title_2:
        for dx, dy, col in [(6, 6, (0, 0, 0)), (0, 0, (255, 255, 255))]:
            draw.text((92 + dx, 655 + dy), big_title_2, font=f_big, fill=col)

    draw.text((94, 860), subtitle, font=f_sub, fill=(203, 213, 225))


def thumb_part1():
    im = make_gradient((8, 18, 48), (15, 38, 88))
    draw = ImageDraw.Draw(im)
    # Triangular dots visual on right
    cx, cy = 1480, 420
    for row in range(6):
        for col in range(row + 1):
            x = cx + (col - row / 2) * 58
            y = cy - 160 + row * 56
            draw.ellipse([x - 18, y - 18, x + 18, y + 18], fill=(251, 191, 36), outline=(255, 255, 255), width=2)
    f_seq = ImageFont.truetype(FONT_BOLD, 48)
    draw.text((1200, 740), "1, 2, 3, 5, 8, 13, 21...", font=f_seq, fill=(56, 189, 248))
    draw_header_and_titles(
        im, (56, 189, 248),
        "PART 1:", "SEQUENCES &", "RECURSION",
        "Explicit Rules, Virahanka-Fibonacci & Ex 8.1"
    )
    out = OUT_DIR / "ch8_part1_thumbnail.jpg"
    im.save(out, quality=95)
    print("Saved:", out)


def thumb_part2():
    im = make_gradient((6, 36, 36), (12, 68, 62))
    draw = ImageDraw.Draw(im)
    # Graph paper box on right
    gx, gy, gw, gh = 1140, 180, 680, 680
    draw.rectangle([gx, gy, gx + gw, gy + gh], fill=(4, 18, 38), outline=(52, 211, 153), width=5)
    for k in range(1, 17):
        draw.line([(gx + k * 40, gy), (gx + k * 40, gy + gh)], fill=(14, 165, 233, 60), width=1)
        draw.line([(gx, gy + k * 40), (gx + gw, gy + k * 40)], fill=(14, 165, 233, 60), width=1)
    # AP straight line (green)
    draw.line([(gx + 60, gy + 600), (gx + 620, gy + 180)], fill=(52, 211, 153), width=8)
    # GP curve (gold)
    pts = [(gx + 60 + i * 56, gy + 610 - int(8 * (1.52 ** i))) for i in range(10)]
    draw.line(pts, fill=(251, 191, 36), width=8)
    draw_header_and_titles(
        im, (52, 211, 153),
        "PART 2:", "AP & GP", "PROGRESSIONS",
        "Sum of n Naturals, Fractals & Ex 8.2-8.3"
    )
    out = OUT_DIR / "ch8_part2_thumbnail.jpg"
    im.save(out, quality=95)
    print("Saved:", out)


def thumb_part3():
    im = make_gradient((34, 14, 58), (64, 20, 96))
    draw = ImageDraw.Draw(im)
    # Sierpinski-style triangle nested on right
    def tri(x, y, s, d):
        if d == 0:
            h = s * math.sqrt(3) / 2
            draw.polygon([(x, y - h * 0.55), (x - s / 2, y + h * 0.45), (x + s / 2, y + h * 0.45)], fill=(251, 191, 36))
            return
        h = s * math.sqrt(3) / 2
        tri(x, y - h * 0.275, s / 2, d - 1)
        tri(x - s / 4, y + h * 0.225, s / 2, d - 1)
        tri(x + s / 4, y + h * 0.225, s / 2, d - 1)

    tri(1480, 520, 560, 3)
    draw_header_and_titles(
        im, (192, 132, 252),
        "PART 3:", "ALL 15 EOC", "EXERCISES",
        "Full Step-by-Step Solutions & Summary"
    )
    out = OUT_DIR / "ch8_part3_thumbnail.jpg"
    im.save(out, quality=95)
    print("Saved:", out)


if __name__ == "__main__":
    thumb_part1()
    thumb_part2()
    thumb_part3()
