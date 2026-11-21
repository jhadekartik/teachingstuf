#!/usr/bin/env python3
"""
Generate all 6 YouTube 16:9 thumbnails for Class 7 Maths (Part-II) Chapter 1: Geometric Twins
using the REAL rendered 3D Manim diagrams & full-screen hook stills from each part (Section 19 Rule!).
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT = Path("/Users/jhadekartik/Downloads/animationonpeaks")
VIDEOS_DIR = ROOT / "video_code_projects/Class 7"
ART = Path("/Users/jhadekartik/.gemini/antigravity/brain/3d6c1e72-f86c-4340-a0e6-7e61ccc88d4a")

FONT_BOLD = "/System/Library/Fonts/Supplemental/Arial Bold.ttf"
FONT_REG = "/System/Library/Fonts/Supplemental/Arial.ttf"
if not Path(FONT_BOLD).exists():
    FONT_BOLD = "/System/Library/Fonts/Helvetica.ttc"
    FONT_REG = "/System/Library/Fonts/Helvetica.ttc"

# (pnum, still_index, crop_mode, hook_line1, hook_line2, sub, badge_txt, accent_rgb)
# crop_mode: 'full_hook' crops the central 3D graphic from a full-screen hook still (1280x720)
#            'right_panel' crops the right diagram panel (x=742..1265, y=92..650) from a half-screen still
PARTS = [
    (1, 4, "right_panel", "CONGRUENT", "TWINS!", "p.3 Organic 3D Shapes & Superimposition", "Droplets • Leaves • Tick Marks (pp. 1-4)", (56, 189, 248)),
    (2, 0, "full_hook",   "SSS COMPASS", "MAGIC!", "Sec 1.2 Twin Circles & Exact Vertex Order", "ΔABE ≅ ΔABF  |  4-6-8 cm Circles (pp. 4-10)", (250, 204, 21)),
    (3, 2, "right_panel", "WHY SSA", "FAILS!", "SAS, ASA, Bowtie Proofs & 2-Triangle Trap", "4 cm Arc Cuts 30° Ray TWICE! (pp. 10-14)", (245, 158, 11)),
    (4, 0, "full_hook",   "AAS, RHS &", "60° PROOF!", "5 Valid Rules vs 2 Traps & Isosceles Magic", "35° + 75° -> 70°  |  RHS & 60° (pp. 14-19)", (16, 185, 129)),
    (5, 6, "right_panel", "PROVE LINES", "PARALLEL!", "p.20 Figure it Out Q1, Q2(a-e) & Q3 Bowtie", "ΔAOB ≅ ΔDOC (SAS)  ->  AB || CD (p. 20)", (236, 72, 153)),
    (6, 6, "right_panel", "5x5 PUZZLE", "SOLVED!", "p.21-23 Q4-Q6, Mindmap & 6 L-Tetrominoes", "24 Squares = 6 Congruent L-Twins! (pp. 21-23)", (168, 85, 247)),
]

for pnum, s_idx, mode, h1, h2, sub, badge_txt, col in PARTS:
    stills = sorted((VIDEOS_DIR / f"maths7_p2_ch1_part{pnum}_16x9/stills").glob("still_*.png"))
    src = Image.open(stills[s_idx]).convert("RGB")
    sw, sh = src.size  # 1280x720

    if mode == "full_hook":
        # Crop pure 3D hero diagram from center of full-screen hook (excluding top bar, title & footer)
        crop = src.crop((int(sw * 0.14), int(sh * 0.14), int(sw * 0.86), int(sh * 0.88)))
    else:
        # Crop right diagram panel (excluding top header, diagram title & footer)
        crop = src.crop((int(sw * 0.585), int(sh * 0.14), int(sw * 0.985), int(sh * 0.88)))

    # Tight bounding-box trim on near-black pixels so the 3D graphic fills the right side dramatically!
    gray = crop.convert("L")
    bw_mask = gray.point(lambda p: 255 if p > 18 else 0)
    bbox = bw_mask.getbbox()
    if bbox:
        pad_px = 18
        x0 = max(0, bbox[0] - pad_px)
        y0 = max(0, bbox[1] - pad_px)
        x1 = min(crop.width, bbox[2] + pad_px)
        y1 = min(crop.height, bbox[3] + pad_px)
        crop = crop.crop((x0, y0, x1, y1))

    # Pure #000000 canvas so the real 3D diagram blends seamlessly with ZERO border/seams!
    canvas = Image.new("RGB", (1280, 720), (0, 0, 0))

    # Subtle ambient radial glow behind the 3D diagram on the right
    glow = Image.new("RGB", (1280, 720), (0, 0, 0))
    gdraw = ImageDraw.Draw(glow)
    gdraw.ellipse([660, 70, 1260, 670], fill=(int(col[0] * 0.16), int(col[1] * 0.16), int(col[2] * 0.16)))
    glow = glow.filter(ImageFilter.GaussianBlur(70))
    canvas = Image.blend(canvas, glow, 0.85)

    # Fit cropped real 3D graphic into right hero zone (x=665..1245, y=110..655)
    max_w, max_h = 580, 545
    scale = min(max_w / crop.width, max_h / crop.height)
    nw, nh = int(crop.width * scale), int(crop.height * scale)
    hero = crop.resize((nw, nh), Image.Resampling.LANCZOS)

    # Soft alpha mask from luminance so pure-black corners merge invisibly over the subtle glow
    hx = 670 + (max_w - nw) // 2
    hy = 115 + (max_h - nh) // 2
    # Screen-like blend: paste using max(canvas, hero) so zero dark rectangle ever appears!
    base_patch = canvas.crop((hx, hy, hx + nw, hy + nh))
    from PIL import ImageChops
    blended = ImageChops.lighter(base_patch, hero)
    canvas.paste(blended, (hx, hy))

    draw = ImageDraw.Draw(canvas)

    f_pill = ImageFont.truetype(FONT_BOLD, 24)
    f_part = ImageFont.truetype(FONT_BOLD, 28)
    f_ch = ImageFont.truetype(FONT_BOLD, 34)
    f_hook = ImageFont.truetype(FONT_BOLD, 76)
    f_sub = ImageFont.truetype(FONT_BOLD, 26)
    f_badge = ImageFont.truetype(FONT_BOLD, 24)
    f_foot = ImageFont.truetype(FONT_REG, 22)

    # Top-left Class/Chapter Pill
    draw.rounded_rectangle([48, 38, 610, 92], radius=27, fill=col)
    draw.text((74, 51), "CLASS 7 MATHS (PART-II) • CHAPTER 1", font=f_pill, fill=(8, 12, 20))

    # Top-right Part Pill
    draw.rounded_rectangle([1045, 38, 1234, 92], radius=27, fill=(248, 250, 252))
    draw.text((1084, 49), f"PART {pnum}", font=f_part, fill=(8, 12, 20))

    # Chapter name
    draw.text((52, 126), "GEOMETRIC TWINS", font=f_ch, fill=(250, 204, 21))

    # Massive 2-line YouTube CTR Hook
    draw.text((52, 185), h1, font=f_hook, fill=(255, 255, 255))
    draw.text((52, 272), h2, font=f_hook, fill=col)

    # Subtitle
    draw.text((52, 382), sub, font=f_sub, fill=(226, 232, 240))

    # Formula / Key highlight bar (clean accent line, no box clutter)
    # Replace ≅ with = if font lacks glyph
    safe_badge = badge_txt.replace("≅", "=")
    draw.rounded_rectangle([52, 446, 650, 514], radius=14, fill=(14, 20, 34), outline=col, width=3)
    draw.text((74, 466), safe_badge, font=f_badge, fill=(248, 250, 252))

    # Footer
    draw.text((52, 646), "NCERT Ganita Prakash Part-II • Full Step-by-Step 3D Solutions", font=f_foot, fill=(148, 163, 184))
    draw.text((1128, 646), "jhadekartik", font=f_foot, fill=(148, 163, 184))

    out_path = ART / f"ch7_p2_1_part{pnum}_thumb.jpg"
    canvas.save(out_path, quality=94)
    print(f"Saved {out_path.name} (from {stills[s_idx].name}, hero {nw}x{nh})")
