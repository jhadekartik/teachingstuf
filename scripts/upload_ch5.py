#!/usr/bin/env python3
"""Upload Class 8 Maths (Part-II) Chapter 5 (Parts 1-6) to YouTube and Google Drive."""
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import youtube_upload
import gdrive_upload

ART_DIR = Path("/Users/jhadekartik/.gemini/antigravity/brain/3d6c1e72-f86c-4340-a0e6-7e61ccc88d4a")
DRIVE_FOLDER = "Teaching Videos/Class 8/Maths/Ganita Prakash Part-II/Ch 5 - Tales by Dots and Lines/Long_1080p"

PARTS = [
    {
        "part": 1,
        "video": ROOT / "videos/maths8_p2_ch5_part1_16x9/final.mp4",
        "thumb": ART_DIR / "ch5_part1_thumb.jpg",
        "title": "Class 8 Maths Part-II Chapter 5 (Part 1) | Tales by Dots and Lines: The Balancing Act & Mean",
        "tags": "Class 8 Maths,Ganita Prakash Part 2,Chapter 5,Tales by Dots and Lines,Arithmetic Mean,Dot Plots,Balancing Act,NCERT Maths",
        "desc": (
            "Class 8 Maths (Ganita Prakash Part-II) - Chapter 5: Tales by Dots and Lines (Part 1)\n\n"
            "Topics Covered in Part 1:\n"
            "1. The Balancing Act: Mean of 2 and 3 Numbers on Dot Plots\n"
            "2. Why Mean is the Centre: Total Distance LHS equals RHS Proof\n"
            "3. Uniqueness of the Mean (Only One Balance Point)\n"
            "4. Including or Removing a Value (Mean Changes and Fair-Share)\n"
            "5. Unchanging Mean: Adding or Removing 2 or 3 Balanced Values"
        ),
    },
    {
        "part": 2,
        "video": ROOT / "videos/maths8_p2_ch5_part2_16x9/final.mp4",
        "thumb": ART_DIR / "ch5_part2_thumb.jpg",
        "title": "Class 8 Maths Part-II Chapter 5 (Part 2) | Tales by Dots and Lines: Shifting, Scaling & Frequencies",
        "tags": "Class 8 Maths,Ganita Prakash Part 2,Chapter 5,Shifting Mean,Scaling Mean,Median,Frequency Table,Cumulative Frequency,NCERT Maths",
        "desc": (
            "Class 8 Maths (Ganita Prakash Part-II) - Chapter 5: Tales by Dots and Lines (Part 2)\n\n"
            "Topics Covered in Part 2:\n"
            "1. Shifting Every Value (+k or -k) and Algebraic Proof\n"
            "2. Scaling Every Value (x2, x5) and Algebraic Proof\n"
            "3. Tinkering with Median and Outlier Robustness\n"
            "4. Finding the Unknown (Coach Balwan's Wrestlers) and Corrected Mean (Venkayya's Coconuts)\n"
            "5. Mean and Median with Frequencies (Cumulative Frequency Method)"
        ),
    },
    {
        "part": 3,
        "video": ROOT / "videos/maths8_p2_ch5_part3_16x9/final.mp4",
        "thumb": ART_DIR / "ch5_part3_thumb.jpg",
        "title": "Class 8 Maths Part-II Chapter 5 (Part 3) | Tales by Dots and Lines: Spreadsheets & Fig It Out Q1-Q6",
        "tags": "Class 8 Maths,Ganita Prakash Part 2,Chapter 5,Spreadsheets,SUM,AVERAGE,Figure it Out,NCERT Maths",
        "desc": (
            "Class 8 Maths (Ganita Prakash Part-II) - Chapter 5: Tales by Dots and Lines (Part 3)\n\n"
            "Topics Covered in Part 3:\n"
            "1. Spreadsheets: Cells, Ranges, =SUM and =AVERAGE (Sudhakar's Marks Table)\n"
            "2. Figure it Out 5.1 Q1(i)-(iii): Mean of First 50 Natural, Odd and Multiples of 4\n"
            "3. Figure it Out 5.1 Q2: Missing Dot on Dot Plot (Mean = 9)\n"
            "4. Figure it Out 5.1 Q3 and Q4: Height Without Shoes and Song Lengths\n"
            "5. Figure it Out 5.1 Q5 and Q6: Keeping Median Unchanged and Always/Sometimes/Never True"
        ),
    },
    {
        "part": 4,
        "video": ROOT / "videos/maths8_p2_ch5_part4_16x9/final.mp4",
        "thumb": ART_DIR / "ch5_part4_thumb.jpg",
        "title": "Class 8 Maths Part-II Chapter 5 (Part 4) | Tales by Dots and Lines: Fig It Out Q7-Q11 & Line Graphs",
        "tags": "Class 8 Maths,Ganita Prakash Part 2,Chapter 5,Line Graphs,Space Jam,Monsoon Rainfall,Dart Competition,NCERT Maths",
        "desc": (
            "Class 8 Maths (Ganita Prakash Part-II) - Chapter 5: Tales by Dots and Lines (Part 4)\n\n"
            "Topics Covered in Part 4:\n"
            "1. Figure it Out 5.1 Q7, Q8 and Q9: Unknown y, Total Sum and Possible p Values\n"
            "2. Figure it Out 5.1 Q10 and Q11: Cycle Rides Dot Plot and Dart Competition Frequency Table\n"
            "3. Line Graphs Concept: Kerala vs Punjab Monthly Maximum Temperature\n"
            "4. Space Jam: Annual Space Launches and Rate of Change (Steepness)\n"
            "5. Catch the Pattern in Rain: West Coast vs East Coast Monsoons"
        ),
    },
    {
        "part": 5,
        "video": ROOT / "videos/maths8_p2_ch5_part5_16x9/final.mp4",
        "thumb": ART_DIR / "ch5_part5_thumb.jpg",
        "title": "Class 8 Maths Part-II Chapter 5 (Part 5) | Tales by Dots and Lines: Fig It Out 5.2, Maps & Strips",
        "tags": "Class 8 Maths,Ganita Prakash Part 2,Chapter 5,Infographics,Wheat vs Rice,Activity Strips,Sleepy Deepy,NCERT Maths",
        "desc": (
            "Class 8 Maths (Ganita Prakash Part-II) - Chapter 5: Tales by Dots and Lines (Part 5)\n\n"
            "Topics Covered in Part 5:\n"
            "1. Figure it Out 5.2 Q1: Shop Visiting vs Purchasing Line Graph\n"
            "2. Figure it Out 5.2 Q2: Rainfall Days in 4 Indian Cities and Monthly Births in India\n"
            "3. Infographics: Wheat vs Rice Preference Map of India\n"
            "4. What Can a Strip Say? Manoj's 48-Box 24-Hour Activity Strips\n"
            "5. Data Story: Sleepy-Deepy (80-Point Smooth Sleep Curve Across Ages)"
        ),
    },
    {
        "part": 6,
        "video": ROOT / "videos/maths8_p2_ch5_part6_16x9/final.mp4",
        "thumb": ART_DIR / "ch5_part6_thumb.jpg",
        "title": "Class 8 Maths Part-II Chapter 5 (Part 6) | Tales by Dots and Lines: Final Qs, Summary & Game of Hex",
        "tags": "Class 8 Maths,Ganita Prakash Part 2,Chapter 5,Mean Grid,Game of Hex,Sunrise Sunset,Chapter Summary,NCERT Maths",
        "desc": (
            "Class 8 Maths (Ganita Prakash Part-II) - Chapter 5: Tales by Dots and Lines (Part 6)\n\n"
            "Topics Covered in Part 6:\n"
            "1. Final Figure it Out Q1-Q5: 3x3 Mean Grid, Dataset Construction, Blanks and Algebra Proofs\n"
            "2. Final Figure it Out Q6-Q8: New Admissions, Balance Check and Weight Swap\n"
            "3. Final Figure it Out Q9-Q13: Salt Prices, Household Lighting, Hobbies and Strip Projects\n"
            "4. Final Figure it Out Q14-Q15: Sunrise/Sunset Across India and Moonrise/Moonset\n"
            "5. Chapter 5 Summary and Puzzle Time: 11x11 Game of Hex"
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

    print("\n=== ALL 6 PARTS UPLOADED ===")
    for part, vid_id, gid in results:
        print(f"Part {part}: YouTube=https://youtu.be/{vid_id} | DriveID={gid}")


if __name__ == "__main__":
    main()
