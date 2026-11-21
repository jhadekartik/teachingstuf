#!/usr/bin/env python3
"""
Orchestrator to render remaining parts (Parts 2 to 6) of Class 7 Maths Chapter 4
at full 1080p 30fps using 4 parallel browser workers.
"""

import os
import subprocess
import time
from pathlib import Path

ROOT = Path("/Users/jhadekartik/Downloads/animationonpeaks")
VIDEOS_DIR = ROOT / "video_code_projects" / "Class 7"
RENDER_PY = ROOT / "ai-video-editor/scripts/render.py"

PARTS = [2, 3, 4, 5, 6]

def main():
    # If Part 1 finished as test_p1.mp4, move to final.mp4
    p1_dir = VIDEOS_DIR / "maths7_ch4_part1_16x9"
    if (p1_dir / "test_p1.mp4").exists() and not (p1_dir / "final.mp4").exists():
        (p1_dir / "test_p1.mp4").rename(p1_dir / "final.mp4")
        print("Moved Part 1 test_p1.mp4 -> final.mp4")

    for pnum in PARTS:
        vdir = VIDEOS_DIR / f"maths7_ch4_part{pnum}_16x9"
        out_mp4 = vdir / "final.mp4"
        if out_mp4.exists() and out_mp4.stat().st_size > 10_000_000:
            print(f"Part {pnum} final.mp4 already exists ({out_mp4.stat().st_size / 1e6:.1f} MB), skipping.")
            continue

        print(f"\n==========================================")
        print(f"RENDERING PART {pnum} AT 1080p 30fps (4 WORKERS)...")
        print(f"==========================================")
        t0 = time.time()
        cmd = [
            "python3", str(RENDER_PY), str(vdir),
            "--height", "1080",
            "--workers", "4",
            "--out", "final.mp4"
        ]
        subprocess.run(cmd, check=True)
        dur = time.time() - t0
        print(f"--> PART {pnum} RENDER COMPLETE in {dur:.1f}s ({dur/60:.2f} min)! File: {out_mp4}")

    print("\n==========================================")
    print("ALL 6 PARTS 1080p RENDERS COMPLETED SUCCESSFULLY!")
    print("==========================================")

if __name__ == '__main__':
    main()
