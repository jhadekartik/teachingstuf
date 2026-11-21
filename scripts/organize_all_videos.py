#!/usr/bin/env python3
"""
Cleanly organizes ALL teaching videos from Class 7, 8, 9, 10 into videos/
using hardlinks (0 bytes disk overhead).
"""

import os
import shutil
from pathlib import Path

ROOT = Path("/Users/jhadekartik/Downloads/animationonpeaks")
VIDEOS_DIR = ROOT / "videos"
MASTER_1080 = VIDEOS_DIR / "1080p_Master"
DRAFT_720 = VIDEOS_DIR / "720p_Draft"
SHORTS_DIR = VIDEOS_DIR / "Shorts_and_Reels"
OTV_DIR = ROOT / "Organized_Teaching_Videos"
CODE_DIR = ROOT / "video_code_projects"

def safe_link(src, dst):
    dst.parent.mkdir(parents=True, exist_ok=True)
    if dst.exists():
        if dst.samefile(src):
            return  # Already linked
        dst.unlink()
    try:
        os.link(src, dst)
    except Exception as e:
        print(f"Error linking {src} -> {dst}: {e}")

def organize_class7():
    print("Organizing Class 7 videos from video_code_projects/Class 7...")
    ch_names = {
        1: "Chapter 1 - Large Numbers",
        2: "Chapter 2 - Fractions",
        3: "Chapter 3 - Decimals",
        4: "Chapter 4 - Expressions Using Letter-Numbers"
    }
    c7_dir = CODE_DIR / "Class 7"
    for ch_num, ch_title in ch_names.items():
        dst_folder = MASTER_1080 / "Class 7" / ch_title
        for part in range(1, 7):
            proj_dir = c7_dir / f"maths7_ch{ch_num}_part{part}_16x9"
            final_mp4 = proj_dir / "final.mp4"
            if final_mp4.exists() and final_mp4.stat().st_size > 1_000_000:
                dst_file = dst_folder / f"Class7_Maths_Ch{ch_num}_Part{part}_1080p.mp4"
                safe_link(final_mp4, dst_file)
                print(f"  Linked Class 7 Ch {ch_num} Part {part} -> {dst_file.relative_to(ROOT)}")

def organize_from_otv():
    print("Organizing Class 8, 9, 10 & Reels from Organized_Teaching_Videos...")
    # Walk OTV
    for root, dirs, files in os.walk(OTV_DIR):
        for f in files:
            if not f.endswith(('.mp4', '.mov', '.MP4', '.MOV')):
                continue
            src = Path(root) / f
            rel = src.relative_to(OTV_DIR)
            parts = rel.parts

            top_class = parts[0]  # e.g., 'Class 8', 'Class 9', 'Class 10', 'JEE_and_Reels'

            # Classify destination
            if top_class == "JEE_and_Reels":
                dst = SHORTS_DIR / "JEE_and_Reels" / f
            elif "Shorts" in str(rel) or "20_Shorts_Collection" in str(rel):
                # Put in Shorts
                if top_class == "Class 8":
                    dst = SHORTS_DIR / "Class 8 Shorts" / f
                elif top_class == "Class 9":
                    dst = SHORTS_DIR / "Class 9 Shorts" / f
                else:
                    dst = SHORTS_DIR / top_class / f
            else:
                # 1080p Masterclass
                # Keep the clean subfolder hierarchy
                sub_path = Path(*parts)
                dst = MASTER_1080 / sub_path

            safe_link(src, dst)

def clean_existing_loose_videos():
    print("Cleaning existing loose files in 1080p_Master and 720p_Draft...")
    # 720p Draft: move loose files into 720p_Draft/Class 10
    c10_draft = DRAFT_720 / "Class 10"
    c10_draft.mkdir(parents=True, exist_ok=True)
    for f in list(DRAFT_720.iterdir()):
        if f.is_file() and f.suffix in ['.mp4', '.mov']:
            shutil.move(str(f), str(c10_draft / f.name))

    # 1080p Master loose files: remove if already linked inside Class 10
    for f in list(MASTER_1080.iterdir()):
        if f.is_file() and f.suffix in ['.mp4', '.mov']:
            f.unlink()

def main():
    clean_existing_loose_videos()
    organize_class7()
    organize_from_otv()
    print("\nSUCCESS! Counting videos in videos/ directory:")
    total = 0
    for root, dirs, files in os.walk(VIDEOS_DIR):
        vids = [f for f in files if f.endswith(('.mp4', '.mov'))]
        if vids:
            rel = Path(root).relative_to(VIDEOS_DIR)
            print(f"  videos/{rel}: {len(vids)} videos")
            total += len(vids)
    print(f"\nTOTAL VIDEOS IN videos/: {total}")

if __name__ == '__main__':
    main()
