"""Generate 2 distinct 1920x1080 thumbnails for Class 9 Maths Part II Chapter 9."""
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
    f_chap = ImageFont.truetype(FONT_BOLD, 54)
    f_big = ImageFont.truetype(FONT_BOLD, 114)
    f_sub = ImageFont.truetype(FONT_BOLD, 42)

    # Top pill: CLASS 9 MATHS • CHAPTER 9
    pill_txt = "CLASS 9 MATHS • CHAPTER 9"
    draw.rounded_rectangle([90, 78, 790, 156], radius=38, fill=(10, 18, 38), outline=accent, width=4)
    draw.text((126, 95), pill_txt, font=f_pill, fill=(248, 250, 252))

    # Full Chapter Name
    draw.text((92, 184), "PROPOSITIONS AND", font=f_chap, fill=accent)
    draw.text((92, 248), "THEIR CONVERSES", font=f_chap, fill=(248, 250, 252))

    # Big 3D-shadow Part Title
    for dx, dy, col in [(6, 6, (0, 0, 0)), (0, 0, (251, 191, 36))]:
        draw.text((92 + dx, 370 + dy), part_lbl, font=f_big, fill=col)
    for dx, dy, col in [(6, 6, (0, 0, 0)), (0, 0, (255, 255, 255))]:
        draw.text((92 + dx, 512 + dy), big_title_1, font=f_big, fill=col)
    if big_title_2:
        for dx, dy, col in [(6, 6, (0, 0, 0)), (0, 0, (255, 255, 255))]:
            draw.text((92 + dx, 646 + dy), big_title_2, font=f_big, fill=col)

    # Subtitle bar
    draw.rounded_rectangle([90, 825, 1180, 910], radius=22, fill=(12, 22, 42), outline=accent, width=3)
    draw.text((124, 845), subtitle, font=f_sub, fill=(226, 232, 240))

    # Watermark
    f_wm = ImageFont.truetype(FONT_BOLD, 28)
    draw.text((W - 230, H - 55), "jhadekartik", font=f_wm, fill=(148, 163, 184))


def make_part1():
    im = make_gradient((8, 18, 38), (2, 6, 16))
    draw = ImageDraw.Draw(im)
    f_card = ImageFont.truetype(FONT_BOLD, 46)
    f_sm = ImageFont.truetype(FONT_BOLD, 34)

    # Right visual: X => Y vs Y => X logic flow
    draw.rounded_rectangle([1230, 180, 1830, 410], radius=32, fill=(15, 28, 56), outline=(56, 189, 248), width=5)
    draw.text((1280, 215), "PROPOSITION (P)", font=f_sm, fill=(56, 189, 248))
    draw.text((1280, 285), "If X, then Y  (X => Y)", font=f_card, fill=(248, 250, 252))

    draw.rounded_rectangle([1230, 470, 1830, 700], radius=32, fill=(15, 38, 32), outline=(52, 211, 153), width=5)
    draw.text((1280, 505), "CONVERSE (Q)", font=f_sm, fill=(52, 211, 153))
    draw.text((1280, 575), "If Y, then X  (Y => X)", font=f_card, fill=(248, 250, 252))

    draw.rounded_rectangle([1230, 760, 1830, 930], radius=32, fill=(42, 16, 24), outline=(248, 113, 113), width=5)
    draw.text((1280, 795), "COUNTEREXAMPLE", font=f_sm, fill=(248, 113, 113))
    draw.text((1280, 850), "Proves False Fast!", font=f_card, fill=(254, 226, 226))

    draw_header_and_titles(
        im, (56, 189, 248),
        "PART 1", "CONCEPTS &", "ALL EXAMPLES",
        "Examples 1-5, Discussion & Think & Reflect"
    )
    out = OUT_DIR / "ch9_part1_thumbnail.jpg"
    im.save(out, quality=95)
    print(f"Saved {out}")


def make_part2():
    im = make_gradient((22, 12, 38), (4, 6, 18))
    draw = ImageDraw.Draw(im)
    f_card = ImageFont.truetype(FONT_BOLD, 44)
    f_sm = ImageFont.truetype(FONT_BOLD, 34)

    # Right visual: Exercise 9.1 Triangle + Incentre I + Diagonals
    draw.rounded_rectangle([1230, 180, 1830, 620], radius=32, fill=(16, 20, 46), outline=(251, 191, 36), width=5)
    # Triangle ABC
    pts = [(1530, 230), (1320, 560), (1740, 560)]
    draw.polygon(pts, outline=(56, 189, 248), width=6)
    draw.line([(1320, 560), (1650, 420)], fill=(52, 211, 153), width=5)
    draw.line([(1740, 560), (1410, 420)], fill=(251, 191, 36), width=5)
    draw.ellipse([1520, 455, 1542, 477], fill=(248, 113, 113))
    draw.text((1555, 450), "I", font=f_sm, fill=(248, 113, 113))

    draw.rounded_rectangle([1230, 665, 1830, 930], radius=32, fill=(14, 34, 34), outline=(52, 211, 153), width=5)
    draw.text((1275, 705), "STEP-BY-STEP", font=f_sm, fill=(52, 211, 153))
    draw.text((1275, 765), "Q1 to Q17 Solved", font=f_card, fill=(248, 250, 252))
    draw.text((1275, 835), "Proofs + Counterexamples", font=f_sm, fill=(251, 191, 36))

    draw_header_and_titles(
        im, (251, 191, 36),
        "PART 2", "EXERCISE 9.1", "FULL SOLUTIONS",
        "All 17 Questions (Q1-Q17) + Chapter Summary"
    )
    out = OUT_DIR / "ch9_part2_thumbnail.jpg"
    im.save(out, quality=95)
    print(f"Saved {out}")


if __name__ == "__main__":
    make_part1()
    make_part2()
