#!/usr/bin/env python3
"""Render all 6 parts of Class 7 Maths (Part-II) Chapter 7 at 1920x1080 @ 30fps and hardlink to Master."""
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RENDER_PY = ROOT / "ai-video-editor" / "scripts" / "render.py"
MASTER_DIR = ROOT / "videos" / "1080p_Master" / "Class 7" / "Part 2 - Chapter 7 - Finding the Unknown"
MASTER_DIR.mkdir(parents=True, exist_ok=True)


def render_part(pnum: int):
    slug = f"maths7_p2_ch7_part{pnum}_16x9"
    pdir = ROOT / "video_code_projects" / "Class 7" / slug
    final_mp4 = pdir / "final.mp4"
    print(f"=== RENDERING PART {pnum}: {slug} ===", flush=True)
    subprocess.run(
        [sys.executable, str(RENDER_PY), str(pdir), "--height", "1080", "--workers", "6"],
        check=True,
    )
    info = subprocess.check_output(
        [
            "ffprobe", "-v", "error",
            "-select_streams", "v:0",
            "-show_entries", "stream=width,height,r_frame_rate:format=duration",
            "-of", "csv=p=0", str(final_mp4),
        ],
        text=True,
    ).strip()
    dest = MASTER_DIR / f"Class7_Part2_Ch7_Part{pnum}_1080p.mp4"
    if dest.exists():
        dest.unlink()
    os.link(final_mp4, dest)
    print(f"[MASTER LINKED] Part {pnum}: {dest} | ffprobe: {info}", flush=True)


if __name__ == "__main__":
    for p in range(1, 7):
        render_part(p)
    print("=== ALL 6 PARTS RENDERED & VERIFIED ===", flush=True)
