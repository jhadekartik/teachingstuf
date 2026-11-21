#!/usr/bin/env python3
"""Upload Class 8 Maths (Part-II) Chapter 6 (Parts 1-3) to YouTube and Google Drive."""
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import youtube_upload
import gdrive_upload

ART_DIR = Path("/Users/jhadekartik/.gemini/antigravity/brain/3d6c1e72-f86c-4340-a0e6-7e61ccc88d4a")
DRIVE_FOLDER = "Teaching Videos/Class 8/Maths/Ganita Prakash Part-II/Ch 6 - Algebra Play/Long_1080p"

PARTS = [
    {
        "part": 1,
        "video": ROOT / "videos/maths8_p2_ch6_part1_16x9/final.mp4",
        "thumb": ART_DIR / "ch6_part1_thumb.jpg",
        "title": "Class 8 Maths Part-II Chapter 6 (Part 1) | Algebra Play: Number Tricks & Number Pyramids",
        "tags": "Class 8 Maths,Ganita Prakash Part 2,Chapter 6,Algebra Play,Think of a Number,Date Trick,Number Pyramids,Virahanka Fibonacci,NCERT Maths",
        "desc": (
            "Class 8 Maths (Ganita Prakash Part-II) - Chapter 6: Algebra Play (Part 1)\n\n"
            "Topics Covered in Part 1:\n"
            "1. Think of a Number Tricks and How Algebra Explains Them\n"
            "2. Shubham and Mukta's Birthday Date Trick (100M + 165 + D)\n"
            "3. Number Pyramids: Bottom-Up and Step-by-Step Top-Down Arrow Solving\n"
            "4. Algebraic Number Pyramids (a + 2b + c and a + 3b + 3c + d)\n"
            "5. Virahanka-Fibonacci Number Pyramids (Q4-Q6)"
        ),
    },
    {
        "part": 2,
        "video": ROOT / "videos/maths8_p2_ch6_part2_16x9/final.mp4",
        "thumb": ART_DIR / "ch6_part2_thumb.jpg",
        "title": "Class 8 Maths Part-II Chapter 6 (Part 2) | Algebra Play: Calendar Magic, Grids & Divisibility",
        "tags": "Class 8 Maths,Ganita Prakash Part 2,Chapter 6,Algebra Play,Calendar Magic,Algebra Grids,Largest Product,Divisibility Tricks,NCERT Maths",
        "desc": (
            "Class 8 Maths (Ganita Prakash Part-II) - Chapter 6: Algebra Play (Part 2)\n\n"
            "Topics Covered in Part 2:\n"
            "1. Calendar Magic: 2x2 Grid Formula (4a + 16) and Custom 10x10 Grids\n"
            "2. Algebra Shape Grids (Squares, Circles and Diamonds)\n"
            "3. The Largest Product from 3 Digits (qp x r Algebraic Proof)\n"
            "4. Decoding Divisibility Tricks: |ba - ab| = 9|b - a| and ab + ba = 11(a + b)\n"
            "5. Cyclic 3-Digit Sum (3 x 37) and 6-Digit abcabc (7 x 11 x 13 = 1001)"
        ),
    },
    {
        "part": 3,
        "video": ROOT / "videos/maths8_p2_ch6_part3_16x9/final.mp4",
        "thumb": ART_DIR / "ch6_part3_thumb.jpg",
        "title": "Class 8 Maths Part-II Chapter 6 (Part 3) | Algebra Play: Word Problems, Genie & Summary",
        "tags": "Class 8 Maths,Ganita Prakash Part 2,Chapter 6,Algebra Play,Karim and Genie,Horses and Hens,Dosa Cart,NCERT Maths",
        "desc": (
            "Class 8 Maths (Ganita Prakash Part-II) - Chapter 6: Algebra Play (Part 3)\n\n"
            "Topics Covered in Part 3:\n"
            "1. 3 Shrines and Magical Doubling Ponds (8x = 7y)\n"
            "2. Farmyard Heads and Legs (Horses and Hens), Age Problem and Cowherds\n"
            "3. Dosa Cart Profit Model (Selling Price and Target Sales)\n"
            "4. Odd-Number Fraction Sequence Proof (n^2 / 3n^2 = 1/3)\n"
            "5. Karim and the Genie Doubling Puzzle and Chapter 6 Summary"
        ),
    },
]


def main():
    for p in PARTS:
        assert "<" not in p["desc"] and ">" not in p["desc"], f"Invalid chars in Part {p['part']} desc"
        assert p["video"].exists(), f"Missing video: {p['video']}"
        assert p["thumb"].exists(), f"Missing thumb: {p['thumb']}"

    yt = youtube_upload.get_authenticated_service()
    youtube_upload.check_channel(yt)
    drv = gdrive_upload.get_service()

    results = []
    for p in PARTS:
        print(f"\n=== Uploading Part {p['part']} to YouTube ===", flush=True)
        vid_id = youtube_upload.upload_video(
            youtube=yt,
            video_path=p["video"],
            title=p["title"],
            description=p["desc"],
            tags=[t.strip() for t in p["tags"].split(",")],
            category_id="27",
            privacy="public",
            made_for_kids=False,
            thumbnail_path=p["thumb"],
        )
        print(f"=== Uploading Part {p['part']} to Google Drive ===", flush=True)
        g_res = gdrive_upload.upload_file(drv, p["video"], DRIVE_FOLDER)
        results.append((p["part"], vid_id, g_res.get("id")))

    print("\n=== ALL 3 PARTS UPLOADED ===")
    for part, vid_id, gid in results:
        print(f"Part {part}: YouTube=https://youtu.be/{vid_id} | DriveID={gid}")


if __name__ == "__main__":
    main()
