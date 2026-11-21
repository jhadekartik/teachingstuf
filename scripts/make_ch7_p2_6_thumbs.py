#!/usr/bin/env python3
"""
Generate all 6 YouTube 16:9 thumbnails for Class 7 Maths (Part-II) Chapter 6: Constructions and Tilings
using the REAL rendered 3D diagrams & animations from each part (Section 19 Rule — zero clipart, zero ★ stars!).
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops

ROOT = Path("/Users/jhadekartik/Downloads/animationonpeaks")
VIDEOS_DIR = ROOT / "video_code_projects/Class 7"
ART = Path("/Users/jhadekartik/.gemini/antigravity/brain/3d6c1e72-f86c-4340-a0e6-7e61ccc88d4a")

FONT_BOLD = "/System/Library/Fonts/Supplemental/Arial Bold.ttf"
FONT_REG = "/System/Library/Fonts/Supplemental/Arial.ttf"
if not Path(FONT_BOLD).exists():
    FONT_BOLD = "/System/Library/Fonts/Helvetica.ttc"
    FONT_REG = "/System/Library/Fonts/Helvetica.ttc"

PARTS = [
    (1, 0, "full_hook",   "SYMMETRICAL", "BISECTORS!", "Sec 6.1 Eyes, SSS/SAS Proof, 90° & Sulba-Sutras", "AX = AY = BX = BY  |  p.140 Q1-Q4 (pp. 136-142)", (56, 189, 248)),
    (2, 0, "full_hook",   "BISECT &", "PARALLELS!", "Angle Bisection SSS, 65.5° Trap & Parallel Lines", "Triangle OBC = OAC (SSS)  |  m || n (pp. 143-148)", (16, 185, 129)),
    (3, 6, "right_panel", "HEXAGONS &", "6-STARS!", "Trefoil/Pointed Arches, 60°/120°/30°/15° & Perp P", "6 x 60° = 360°  |  p.154-155 Q1-Q4 (pp. 149-155)", (245, 158, 11)),
    (4, 0, "full_hook",   "TANGRAMS &", "DOMINOES!", "Sec 6.2 Tangram 7 Pieces, m x n Parity & 5x3 Grids", "Odd x Odd Fails!  |  5x3 Corner vs Mid (pp. 155-158)", (244, 114, 182)),
    (5, 0, "full_hook",   "CHECKERBOARD", "INVARIANT!", "8 White vs 6 Black Proof, Plane n=3,4,6 & Escher", "Only Triangles, Squares & Hexagons! (pp. 159-162)", (34, 211, 238)),
    (6, 2, "right_panel", "3 CLASSIC", "PYQS!", "Construct 75°/105°, Parallel Algebra & Chessboard", "30W != 32B Impossible!  |  Summary (p. 163)", (168, 85, 247)),
]

for pnum, s_idx, mode, h1, h2, sub, badge_txt, col in PARTS:
    stills = sorted((VIDEOS_DIR / f"maths7_p2_ch6_part{pnum}_16x9/stills").glob("still_*.png"))
    src = Image.open(stills[s_idx]).convert("RGB")
    sw, sh = src.size

    if mode == "full_hook":
        crop = src.crop((int(sw * 0.03), int(sh * 0.14), int(sw * 0.97), int(sh * 0.88)))
    else:
        crop = src.crop((int(sw * 0.585), int(sh * 0.14), int(sw * 0.985), int(sh * 0.88)))

    gray = crop.convert("L")
    bw_mask = gray.point(lambda p: 255 if p > 18 else 0)
    bbox = bw_mask.getbbox()
    if bbox:
        pad_px = 18
        crop = crop.crop((
            max(0, bbox[0] - pad_px), max(0, bbox[1] - pad_px),
            min(crop.width, bbox[2] + pad_px), min(crop.height, bbox[3] + pad_px)
        ))

    canvas = Image.new("RGB", (1280, 720), (0, 0, 0))
    glow = Image.new("RGB", (1280, 720), (0, 0, 0))
    gdraw = ImageDraw.Draw(glow)
    gdraw.ellipse([660, 70, 1260, 670], fill=(int(col[0] * 0.16), int(col[1] * 0.16), int(col[2] * 0.16)))
    glow = glow.filter(ImageFilter.GaussianBlur(70))
    canvas = Image.blend(canvas, glow, 0.85)

    max_w, max_h = 580, 545
    scale = min(max_w / crop.width, max_h / crop.height)
    nw, nh = int(crop.width * scale), int(crop.height * scale)
    hero = crop.resize((nw, nh), Image.Resampling.LANCZOS)

    hx = 670 + (max_w - nw) // 2
    hy = 115 + (max_h - nh) // 2
    base_patch = canvas.crop((hx, hy, hx + nw, hy + nh))
    canvas.paste(ImageChops.lighter(base_patch, hero), (hx, hy))

    draw = ImageDraw.Draw(canvas)
    f_pill = ImageFont.truetype(FONT_BOLD, 24)
    f_part = ImageFont.truetype(FONT_BOLD, 28)
    f_ch = ImageFont.truetype(FONT_BOLD, 32)
    f_hook = ImageFont.truetype(FONT_BOLD, 66)
    f_sub = ImageFont.truetype(FONT_BOLD, 23)
    f_badge = ImageFont.truetype(FONT_BOLD, 21)
    f_foot = ImageFont.truetype(FONT_REG, 22)

    draw.rounded_rectangle([48, 38, 610, 92], radius=27, fill=col)
    draw.text((74, 51), "CLASS 7 MATHS (PART-II) • CHAPTER 6", font=f_pill, fill=(8, 12, 20))

    draw.rounded_rectangle([1045, 38, 1234, 92], radius=27, fill=(248, 250, 252))
    draw.text((1084, 49), f"PART {pnum}", font=f_part, fill=(8, 12, 20))

    draw.text((52, 126), "CONSTRUCTIONS AND TILINGS", font=f_ch, fill=(250, 204, 21))
    draw.text((52, 185), h1, font=f_hook, fill=(255, 255, 255))
    draw.text((52, 265), h2, font=f_hook, fill=col)
    draw.text((52, 380), sub, font=f_sub, fill=(226, 232, 240))

    draw.rounded_rectangle([52, 446, 650, 514], radius=14, fill=(14, 20, 34), outline=col, width=3)
    draw.text((74, 466), badge_txt, font=f_badge, fill=(248, 250, 252))

    draw.text((52, 646), "NCERT Ganita Prakash Part-II • Full Step-by-Step 3D Solutions", font=f_foot, fill=(148, 163, 184))
    draw.text((1128, 646), "jhadekartik", font=f_foot, fill=(148, 163, 184))

    out_path = ART / f"ch7_p2_6_part{pnum}_thumb.jpg"
    canvas.save(out_path, quality=94)
    print(f"Saved {out_path.name} (from {stills[s_idx].name}, hero {nw}x{nh})")
