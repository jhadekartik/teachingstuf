#!/usr/bin/env python3
"""Render --stills for all 6 parts of Class 7 Maths (Part-II) Ch 7 and build 6 contact sheets."""
import json
import math
import subprocess
import sys
from pathlib import Path
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent.parent
ARTIFACTS = Path("/Users/jhadekartik/.gemini/antigravity/brain/3d6c1e72-f86c-4340-a0e6-7e61ccc88d4a")
RENDER_PY = ROOT / "ai-video-editor" / "scripts" / "render.py"


def build_part_stills(pnum: int):
    slug = f"maths7_p2_ch7_part{pnum}_16x9"
    pdir = ROOT / "video_code_projects" / "Class 7" / slug
    stills_dir = pdir / "stills"
    stills_dir.mkdir(parents=True, exist_ok=True)
    meta = json.loads((pdir / "slides_meta.json").read_text(encoding="utf-8"))

    times = []
    for s in meta:
        t_mid = s["t0"] + 0.85 * (s["t1"] - s["t0"])
        times.append(f"{t_mid:.2f}")

    cmd = [
        sys.executable, str(RENDER_PY),
        str(pdir),
        "--stills", ",".join(times),
        "--height", "1080",
        "--workers", "4",
    ]
    subprocess.run(cmd, check=True)

    still_files = sorted(stills_dir.glob("still_*.png"))
    cols = 4
    rows = math.ceil(len(still_files) / cols)
    tw, th = 480, 270
    sheet = Image.new("RGB", (cols * tw, rows * th), (12, 12, 16))
    draw = ImageDraw.Draw(sheet)
    for idx, fp in enumerate(still_files):
        im = Image.open(fp).convert("RGB").resize((tw, th), Image.Resampling.LANCZOS)
        x = (idx % cols) * tw
        y = (idx // cols) * th
        sheet.paste(im, (x, y))
        draw.text((x + 8, y + 6), f"S{idx+1}", fill=(251, 191, 36))
    out_sheet = ARTIFACTS / f"ch7_p2_7_part{pnum}_stills.png"
    sheet.save(out_sheet)
    print(f"[STILLS SAVED] Part {pnum}: {len(still_files)} stills -> {out_sheet}")


if __name__ == "__main__":
    for p in range(1, 7):
        build_part_stills(p)
