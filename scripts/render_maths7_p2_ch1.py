#!/usr/bin/env python3
import os, shutil, subprocess, time
from pathlib import Path

ROOT = Path("/Users/jhadekartik/Downloads/animationonpeaks")
VIDEOS_DIR = ROOT / "video_code_projects" / "Class 7"
MASTER_DIR = ROOT / "videos" / "1080p_Master" / "Class 7" / "Part 2 - Chapter 1 - Geometric Twins"
ART_DIR = Path("/Users/jhadekartik/.gemini/antigravity/brain/3d6c1e72-f86c-4340-a0e6-7e61ccc88d4a")
RENDER_PY = ROOT / "ai-video-editor/scripts/render.py"

PART_NAMES = {
    1: "Part 1 - Sec 1.1 Congruence, Superimposition & Figure it Out Q1-Q4",
    2: "Part 2 - Sec 1.2 SSS Compass Proof, Vertex Order, AAA Trap & PYQs",
    3: "Part 3 - SAS, Why SSA Fails, ASA & Bowtie Proofs",
    4: "Part 4 - AAS, RHS, 5 Valid vs 2 Trap Rules, Isosceles & Equilateral 60°",
    5: "Part 5 - p.20 Figure it Out Q1, Q2(a-e) & Q3 Parallel Proof",
    6: "Part 6 - p.21-23 Q4-Q6, Master Summary & 5x5 L-Tetromino Puzzle",
}

MASTER_DIR.mkdir(parents=True, exist_ok=True)

for p in range(1, 7):
    vdir = VIDEOS_DIR / f"maths7_p2_ch1_part{p}_16x9"
    out_mp4 = vdir / "final.mp4"
    if out_mp4.exists() and out_mp4.stat().st_size > 10_000_000:
        print(f"Part {p} already rendered, skipping.", flush=True)
    else:
        print(f"\n=== RENDERING PART-II CHAPTER 1 PART {p} AT 1080p 30fps (6 WORKERS + APPLE GPU) ===", flush=True)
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

    dest_mp4 = MASTER_DIR / f"Class 7 Maths Part 2 Ch 1 - {PART_NAMES[p]}.mp4"
    if dest_mp4.exists():
        dest_mp4.unlink()
    os.link(out_mp4, dest_mp4)

    src_thumb = ART_DIR / f"ch7_p2_1_part{p}_thumb.jpg"
    if src_thumb.exists():
        shutil.copy2(src_thumb, MASTER_DIR / f"Class 7 Maths Part 2 Ch 1 - Part {p} Thumbnail.jpg")

    prev_jpg = ART_DIR / f"ch7_p2_1_part{p}_video_preview.jpg"
    subprocess.run([
        "ffmpeg", "-y", "-i", str(out_mp4),
        "-vf", f"fps=4/{max(dur, 10):.2f},scale=640:360,tile=2x2",
        "-frames:v", "1", "-q:v", "3", str(prev_jpg),
        "-loglevel", "error"
    ], check=True)

print("\nALL 6 PARTS OF PART-II CHAPTER 1 RENDERED, VERIFIED (1920x1080), AND HARDLINKED TO 1080p_Master!", flush=True)
