#!/usr/bin/env python3
import subprocess, time
from pathlib import Path

ROOT = Path("/Users/jhadekartik/Downloads/animationonpeaks")
VIDEOS_DIR = ROOT / "video_code_projects" / "Class 7"
RENDER_PY = ROOT / "ai-video-editor/scripts/render.py"

for p in range(1, 7):
    vdir = VIDEOS_DIR / f"maths7_ch6_part{p}_16x9"
    out_mp4 = vdir / "final.mp4"
    if out_mp4.exists() and out_mp4.stat().st_size > 10_000_000:
        print(f"Part {p} already rendered, skipping.")
        continue
    print(f"\n=== RENDERING CHAPTER 6 PART {p} AT 1080p 30fps (4 WORKERS) ===", flush=True)
    t0 = time.time()
    subprocess.run([
        "python3", str(RENDER_PY), str(vdir),
        "--height", "1080", "--workers", "4", "--out", "final.mp4"
    ], check=True)
    print(f"--> PART {p} COMPLETE in {(time.time() - t0)/60:.2f} min", flush=True)

print("\nALL 6 PARTS OF CHAPTER 6 RENDERED SUCCESSFULLY!")
