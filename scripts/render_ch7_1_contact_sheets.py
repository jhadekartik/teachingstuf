#!/usr/bin/env python3
"""Render 1 completed frame per slide across all 6 parts of Class 7 Ch 1 and build 6 contact sheets for user review."""
import json
import math
import re
import subprocess
from pathlib import Path
from PIL import Image, ImageDraw

ROOT = Path("/Users/jhadekartik/Downloads/animationonpeaks")
ARTIFACTS = Path("/Users/jhadekartik/.gemini/antigravity/brain/3d6c1e72-f86c-4340-a0e6-7e61ccc88d4a")


def get_slide_times(story_js: Path) -> list[float]:
    text = story_js.read_text(encoding="utf-8")
    m = re.search(r"const SLIDES\s*=\s*(\[.*?\]);\s*\n", text, re.S)
    slides = json.loads(m.group(1))
    return [round(max(sl["t0"] + 1.0, sl["t1"] - 0.35), 2) for sl in slides]


def make_grid(pngs: list[Path], out_path: Path, cols: int = 3):
    cw, ch = 640, 360
    rows = math.ceil(len(pngs) / cols)
    canvas = Image.new("RGB", (cols * cw, rows * ch), (10, 14, 22))
    draw = ImageDraw.Draw(canvas)
    for idx, p in enumerate(pngs):
        r, c = divmod(idx, cols)
        im = Image.open(p).convert("RGB").resize((cw, ch), Image.Resampling.LANCZOS)
        x, y = c * cw, r * ch
        canvas.paste(im, (x, y))
        draw.rectangle([x, y, x + cw - 1, y + ch - 1], outline=(56, 189, 248), width=2)
    canvas.save(out_path)
    print(f"Saved {out_path} ({len(pngs)} frames)", flush=True)


def main():
    for part in range(1, 7):
        vdir = ROOT / "videos" / f"maths7_ch1_part{part}_16x9"
        times = get_slide_times(vdir / "story.js")
        t_arg = ",".join(str(t) for t in times)
        subprocess.run(
            ["python3", str(ROOT / "ai-video-editor" / "scripts" / "render.py"), str(vdir), "--height", "720", "--stills", t_arg],
            check=True,
        )
        pngs = [vdir / "stills" / f"still_{t:08.2f}.png" for t in times]
        make_grid(pngs, ARTIFACTS / f"ch7_1_part{part}_all_frames.png", cols=3)


if __name__ == "__main__":
    main()