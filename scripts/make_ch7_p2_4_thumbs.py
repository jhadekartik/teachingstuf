#!/usr/bin/env python3
"""
Generate all 6 YouTube 16:9 thumbnails for Class 7 Maths (Part-II) Chapter 4: Another Peek Beyond the Point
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
    (1, 0, "full_hook",   "DECIMAL", "TABLES!", "Sec 4.1 Recap, Spices in kg & ÷10/100/1000 Jump", "457/100 = 4.57  |  50g = 0.05 kg (pp. 67-69)", (56, 189, 248)),
    (2, 1, "right_panel", "DECIMAL", "MULTIPLY!", "Examples 1-5, Decimal Places Table & p.73-74", "5.8 x 1.24 = 7.192 (3 dp!)  |  Q1-Q10 (pp. 69-74)", (16, 185, 129)),
    (3, 1, "right_panel", "PLACE-VALUE", "DIVISION!", "1324÷4 Regrouping, 1325÷4, 237÷8 & p.83 Q1-Q4", "8) 237 (029.625  |  Th H T O . 1/10 (pp. 74-83)", (245, 158, 11)),
    (4, 1, "right_panel", "MAGIC", "142857!", "Decimal Divisors, 1÷7 Loop & p.86-87 Exercises", "1÷7 = 0.142857...  |  1/2^5 & 1/5^5 (pp. 84-87)", (244, 114, 182)),
    (5, 0, "full_hook",   "LEAP YEAR", "MATH!", "Earth's 365.2422 Days, 100th/400th & Panchanga", "400th-Yr Rule: 0.2d in 1000 yrs! (pp. 88-93)", (34, 211, 238)),
    (6, 4, "right_panel", "HIDATO &", "PYQS!", "p.93-95 Q1-Q11, Metric Table, 3 PYQs & Hidato", "1 -> 40 Continuous Path + Full Recap! (pp. 93-96)", (168, 85, 247)),
]

for pnum, s_idx, mode, h1, h2, sub, badge_txt, col in PARTS:
    stills = sorted((VIDEOS_DIR / f"maths7_p2_ch4_part{pnum}_16x9/stills").glob("still_*.png"))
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
    f_ch = ImageFont.truetype(FONT_BOLD, 30)
    f_hook = ImageFont.truetype(FONT_BOLD, 70)
    f_sub = ImageFont.truetype(FONT_BOLD, 24)
    f_badge = ImageFont.truetype(FONT_BOLD, 22)
    f_foot = ImageFont.truetype(FONT_REG, 22)

    draw.rounded_rectangle([48, 38, 610, 92], radius=27, fill=col)
    draw.text((74, 51), "CLASS 7 MATHS (PART-II) • CHAPTER 4", font=f_pill, fill=(8, 12, 20))

    draw.rounded_rectangle([1045, 38, 1234, 92], radius=27, fill=(248, 250, 252))
    draw.text((1084, 49), f"PART {pnum}", font=f_part, fill=(8, 12, 20))

    draw.text((52, 126), "ANOTHER PEEK BEYOND THE POINT", font=f_ch, fill=(250, 204, 21))
    draw.text((52, 185), h1, font=f_hook, fill=(255, 255, 255))
    draw.text((52, 270), h2, font=f_hook, fill=col)
    draw.text((52, 380), sub, font=f_sub, fill=(226, 232, 240))

    draw.rounded_rectangle([52, 446, 650, 514], radius=14, fill=(14, 20, 34), outline=col, width=3)
    draw.text((74, 466), badge_txt, font=f_badge, fill=(248, 250, 252))

    draw.text((52, 646), "NCERT Ganita Prakash Part-II • Full Step-by-Step 3D Solutions", font=f_foot, fill=(148, 163, 184))
    draw.text((1128, 646), "jhadekartik", font=f_foot, fill=(148, 163, 184))

    out_path = ART / f"ch7_p2_4_part{pnum}_thumb.jpg"
    canvas.save(out_path, quality=94)
    print(f"Saved {out_path.name} (from {stills[s_idx].name}, hero {nw}x{nh})")
