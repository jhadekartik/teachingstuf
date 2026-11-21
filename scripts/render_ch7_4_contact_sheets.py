"""
Render 1 representative still frame per slide across all 6 parts of Class 7 Maths Chapter 4
via ai-video-editor/scripts/render.py --stills, and composite 6 contact sheets:
  ch7_4_part{1..6}_all_frames.png
into the artifact directory for mandatory pre-render user inspection!
"""

import json
import math
import subprocess
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path("/Users/jhadekartik/Downloads/animationonpeaks")
VIDEOS_DIR = ROOT / "videos"
RENDER_PY = ROOT / "ai-video-editor/scripts/render.py"
ART_DIR = Path("/Users/jhadekartik/.gemini/antigravity/brain/3d6c1e72-f86c-4340-a0e6-7e61ccc88d4a")


def render_part_contact_sheet(pnum: int):
    vdir = VIDEOS_DIR / f"maths7_ch4_part{pnum}_16x9"
    slides = json.loads((vdir / "slides_meta.json").read_text())

    # Pick timestamp right near end of each slide so ALL rows & completed diagram appear cleanly!
    times = []
    for s in slides:
        times.append(round(max(s["t0"] + 0.5, s["t1"] - 0.15), 2))
    # Also sample 1st slide's full-screen hook if hookEnd > 1.0!
    if slides and slides[0].get("hookEnd", 0) > 1.5:
        times.insert(0, round(slides[0]["t0"] + slides[0]["hookEnd"] * 0.65, 2))

    times_arg = ",".join(f"{t:.2f}" for t in times)
    stills_dir = vdir / "stills"
    if stills_dir.exists():
        for old in stills_dir.glob("still_*.png"):
            old.unlink()

    subprocess.run(
        ["python3", str(RENDER_PY), str(vdir), "--height", "720", "--stills", times_arg],
        check=True,
    )

    imgs = sorted(stills_dir.glob("still_*.png"))
    assert len(imgs) >= len(slides), f"Part {pnum}: rendered {len(imgs)} stills for {len(slides)} slides"

    cols = 2
    rows = math.ceil(len(imgs) / cols)
    cw, ch = 640, 360
    pad = 12
    sheet = Image.new("RGB", (cols * (cw + pad) + pad, rows * (ch + pad) + pad + 44), (10, 14, 22))
    draw = ImageDraw.Draw(sheet)
    draw.text((pad, 10), f"CLASS 7 MATHS CH 4 — PART {pnum} ALL FRAMES ({len(slides)} Slides, {len(imgs)} Stills)", fill=(250, 204, 21))

    for idx, p in enumerate(imgs):
        im = Image.open(p).convert("RGB").resize((cw, ch), Image.Resampling.LANCZOS)
        r = idx // cols
        c = idx % cols
        x = pad + c * (cw + pad)
        y = 44 + pad + r * (ch + pad)
        sheet.paste(im, (x, y))
        draw.rectangle([x, y, x + cw - 1, y + ch - 1], outline=(56, 189, 248), width=1)

    out_png = ART_DIR / f"ch7_4_part{pnum}_all_frames.png"
    sheet.save(out_png)
    print(f"Saved contact sheet: {out_png} ({sheet.size[0]}x{sheet.size[1]})")


def main():
    for pnum in range(1, 7):
        render_part_contact_sheet(pnum)


if __name__ == "__main__":
    main()
