#!/usr/bin/env python3
import os, shutil, subprocess, time
from pathlib import Path

ROOT = Path("/Users/jhadekartik/Downloads/animationonpeaks")
VIDEOS_DIR = ROOT / "video_code_projects" / "Class 7"
MASTER_DIR = ROOT / "videos" / "1080p_Master" / "Class 7" / "Part 2 - Chapter 6 - Constructions and Tilings"
ART_DIR = Path("/Users/jhadekartik/.gemini/antigravity/brain/3d6c1e72-f86c-4340-a0e6-7e61ccc88d4a")
RENDER_PY = ROOT / "ai-video-editor/scripts/render.py"

PART_NAMES = {
    1: "Part 1 - Sec 6.1 Eyes, Perpendicular Bisector Proof, 90 Deg & Sulba-Sutras",
    2: "Part 2 - Angle Bisection SSS, p.144-145 Q1-Q6, Copying Angles & Parallel Lines",
    3: "Part 3 - Trefoil & Pointed Arches, Regular Hexagon 360 Deg & p.154-155 Q1-Q4",
    4: "Part 4 - Sec 6.2 Chinese Tangrams, 2x1 Domino Parity & 5x3 Grids",
    5: "Part 5 - Checkerboard Invariant, Plane Tiling n=3,4,6, Escher & Honeycombs",
    6: "Part 6 - 3 Classic CBSE PYQs (75-105, Parallel Algebra, Chessboard) & Summary",
}

MASTER_DIR.mkdir(parents=True, exist_ok=True)

for p in range(1, 7):
    vdir = VIDEOS_DIR / f"maths7_p2_ch6_part{p}_16x9"
    out_mp4 = vdir / "final.mp4"
    if out_mp4.exists() and out_mp4.stat().st_size > 10_000_000:
        print(f"Part {p} already rendered, skipping.", flush=True)
    else:
        print(f"\n=== RENDERING PART-II CHAPTER 6 PART {p} AT 1080p 30fps (6 WORKERS + APPLE GPU) ===", flush=True)
        t0 = time.time()
        subprocess.run([
            "python3", str(RENDER_PY), str(vdir),
            "--height", "1080", "--workers", "6", "--out", "final.mp4"
        ], check=True)
        print(f"--> PART {p} COMPLETE in {(time.time() - t0)/60:.2f} min", flush=True)

    dims = subprocess.check_output([
        "ffprobe", "-v", "error", "-select_streams", "v:0",
        "-show_entries", "stream=width,height", "-of", "csv=p=0", str(out_mp4)
    ]).decode().strip()
    dur = float(subprocess.check_output([
        "ffprobe", "-v", "error", "-show_entries", "format=duration",
        "-of", "default=noprint_wrappers=1:nokey=1", str(out_mp4)
    ]).decode().strip())
    assert dims == "1920,1080", f"Part {p} unexpected dims: {dims}"
    print(f"  [VERIFIED] Part {p}: {dims}, {dur:.2f}s ({dur/60:.2f} min), {out_mp4.stat().st_size/1e6:.1f} MB", flush=True)

    dest_mp4 = MASTER_DIR / f"Class 7 Maths Part-2 Ch 6 - {PART_NAMES[p]}.mp4"
    if dest_mp4.exists():
        dest_mp4.unlink()
    os.link(out_mp4, dest_mp4)

    src_thumb = ART_DIR / f"ch7_p2_6_part{p}_thumb.jpg"
    if src_thumb.exists():
        shutil.copy2(src_thumb, MASTER_DIR / f"Class 7 Maths Part-2 Ch 6 - Part {p} Thumbnail.jpg")

    prev_jpg = ART_DIR / f"ch7_p2_6_part{p}_video_preview.jpg"
    subprocess.run([
        "ffmpeg", "-y", "-i", str(out_mp4),
        "-vf", f"fps=4/{max(dur, 10):.2f},scale=640:360,tile=2x2",
        "-frames:v", "1", "-q:v", "3", str(prev_jpg),
        "-loglevel", "error"
    ], check=True)

print("\nALL 6 PARTS OF PART-II CHAPTER 6 RENDERED, VERIFIED (1920x1080), AND HARDLINKED TO 1080p_Master!", flush=True)
