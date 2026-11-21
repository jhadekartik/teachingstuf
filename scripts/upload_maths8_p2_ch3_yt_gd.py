# -*- coding: utf-8 -*-
"""Upload Class 8 Maths (Part-II) Chapter 3 (6 Parts) to YouTube & Google Drive."""
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path("/Users/jhadekartik/Downloads/animationonpeaks")
ARTIFACTS = Path("/Users/jhadekartik/.gemini/antigravity/brain/3d6c1e72-f86c-4340-a0e6-7e61ccc88d4a")
ORG_DIR = ROOT / "Organized_Teaching_Videos" / "Class 8" / "Maths" / "Part-II Ch 3 - Proportional Reasoning-2" / "Long_1080p"

sys.path.insert(0, str(ROOT / "scripts"))
from sync_organized_to_gdrive import ensure_folder_cached
from gdrive_upload import get_service
from googleapiclient.http import MediaFileUpload

ITEMS = [
    {
        "folder": "maths8_p2_ch3_part1_16x9",
        "thumb": ARTIFACTS / "math_ch3_thumbnail_1794813210520.jpg",
        "title": "Proportional Reasoning-2 | Class 8 Maths (Part-II) Chapter 3 (Part 1) | Maps (RF) & Multi-Term Ratios",
        "desc": (
            "Class 8 Maths (Ganita Prakash Part-II) - Chapter 3: Proportional Reasoning-2\n"
            "Part 1: Proportionality Recap, Ratios in Maps (RF) & Multi-Term Ratios (NCERT Pages 55-58)\n\n"
            "Topics Covered in Part 1:\n"
            "1. Sec 3.1: Idli Batter Hook (6:3 vs 4:2) & Cross-Multiplication (a x d = b x c)\n"
            "2. Sec 3.2: Representative Fraction (RF = 1 : 60,00,000) & Geographical vs Road Distance\n"
            "3. Convert 60,00,000 cm to 60 km + South India Map Distances (Bengaluru-Chennai, Mangaluru-Chennai)\n"
            "4. Different Map Scales Check + Classroom Map Making Activity (1 : 50)\n"
            "5. Sec 3.3: Multi-Term Ratios (Spice Mix 8:4:2:1 vs 4:2:1:0.5)\n"
            "6. Example 1 (Purple Paint 2:3:5), Example 2 (Concrete 1:1.5:3) & Bonus PYQ (Fractional Ratio via LCM)\n\n"
            "By jhadekartik | Full NCERT Line-by-Line School Series"
        ),
        "tags": "Class 8 Maths,Ganita Prakash,Proportional Reasoning 2,Chapter 3,NCERT,Representative Fraction,Multi Term Ratios,jhadekartik",
    },
    {
        "folder": "maths8_p2_ch3_part2_16x9",
        "thumb": ARTIFACTS / "ch3_part2_thumb.jpg",
        "title": "Proportional Reasoning-2 | Class 8 Maths (Part-II) Chapter 3 (Part 2) | Dividing a Whole & Set 1",
        "desc": (
            "Class 8 Maths (Ganita Prakash Part-II) - Chapter 3: Proportional Reasoning-2\n"
            "Part 2: Dividing a Whole in a Ratio, Examples 3-5 & Figure it Out Set 1 (NCERT Pages 58-60)\n\n"
            "Topics Covered in Part 2:\n"
            "1. Sec 3.4: Dividing a Whole x in Ratio a:b:c (General Formula)\n"
            "2. Example 3 (110 Units Concrete), Example 4 (50 ml Purple Paint) & Example 5 PYQ (Triangle Angles 1:3:5)\n"
            "3. Figure it Out Set 1 Q1 (Cricket Practice 150 min), Q2 (Library Books), Q3 PYQ (100 Coins Value)\n"
            "4. Set 1 Q4 Math Talk (Are 3:4:5 Triangles Congruent?), Q5 (Triangle Inequality 1:3:5)\n"
            "5. Bonus PYQ: Purse with Rs.1, 50p, 25p Coins in Ratio 5:6:8 (= Rs.420)\n\n"
            "By jhadekartik | Full NCERT Line-by-Line School Series"
        ),
        "tags": "Class 8 Maths,Ganita Prakash,Proportional Reasoning 2,Dividing a Whole,Figure it Out Set 1,Coin Ratio PYQ,NCERT,jhadekartik",
    },
    {
        "folder": "maths8_p2_ch3_part3_16x9",
        "thumb": ARTIFACTS / "pie_chart_youtube_thumbnail_1794813216331.jpg",
        "title": "Proportional Reasoning-2 | Class 8 Maths (Part-II) Chapter 3 (Part 3) | Pie Charts & Set 2",
        "desc": (
            "Class 8 Maths (Ganita Prakash Part-II) - Chapter 3: Proportional Reasoning-2\n"
            "Part 3: A Slice of the Pie (Pie Charts) & Figure it Out Set 2 (NCERT Pages 60-63)\n\n"
            "Topics Covered in Part 3:\n"
            "1. Sec 3.5: What is a Pie Chart & Central Angle Formula (Value/Total x 360)\n"
            "2. Worked Table: 40 Students' Grades (12:10:8:6:4 to HCF 2 to 108, 90, 72, 54, 36 deg)\n"
            "3. Steps 1-7: Step-by-Step Protractor Pie Chart Construction (AB, AC, AD, AE, AF)\n"
            "4. Figure it Out Set 2 Q1 (360 People Seasons), Q2 (TV Channels %), Q3 (Class Subjects Survey)\n"
            "5. Bonus PYQ: Reverse Pie Chart Reading (720 Students Cricket vs Football)\n\n"
            "By jhadekartik | Full NCERT Line-by-Line School Series"
        ),
        "tags": "Class 8 Maths,Ganita Prakash,Pie Charts,Central Angle,Figure it Out Set 2,NCERT,jhadekartik",
    },
    {
        "folder": "maths8_p2_ch3_part4_16x9",
        "thumb": ARTIFACTS / "ch3_part4_thumb.jpg",
        "title": "Proportional Reasoning-2 | Class 8 Maths (Part-II) Chapter 3 (Part 4) | Inverse Proportion & Set 3",
        "desc": (
            "Class 8 Maths (Ganita Prakash Part-II) - Chapter 3: Proportional Reasoning-2\n"
            "Part 4: Direct Recap, Inverse Proportions (xy = k), Examples 1-6 & Set 3 (NCERT Pages 63-67)\n\n"
            "Topics Covered in Part 4:\n"
            "1. Sec 3.6 Direct Proportion Recap & Example 1 (5 Workers Move 4500 Bricks)\n"
            "2. Inverse Proportion Concept & Example 2 Math Talk (Lucknow-Kanpur Speed vs Time, xy = 90)\n"
            "3. Figure it Out Set 3 Q1(i)-(iii) & Q2 (Inverse Table Verification & Missing Cells)\n"
            "4. Example 3 (20 Workers 4 Days), Example 4 (2 Pumps 18h), Example 5 PYQ (80 Students Provisions)\n"
            "5. Example 6 PYQ (Ram 1h & Shyam 1.5h Cutting Vegetables Together = 3/5 h)\n\n"
            "By jhadekartik | Full NCERT Line-by-Line School Series"
        ),
        "tags": "Class 8 Maths,Ganita Prakash,Inverse Proportion,Direct Proportion,Figure it Out Set 3,Time and Work,NCERT,jhadekartik",
    },
    {
        "folder": "maths8_p2_ch3_part5_16x9",
        "thumb": ARTIFACTS / "ch3_part5_thumb.jpg",
        "title": "Proportional Reasoning-2 | Class 8 Maths (Part-II) Chapter 3 (Part 5) | Figure it Out Set 4 (Q1-Q4, Q6-Q7)",
        "desc": (
            "Class 8 Maths (Ganita Prakash Part-II) - Chapter 3: Proportional Reasoning-2\n"
            "Part 5: Figure it Out Set 4 Q1(i)-(vi), Q2, Q3, Q4 & Q6-Q7 (NCERT Pages 67-68)\n\n"
            "Topics Covered in Part 5:\n"
            "1. Set 4 Q1(i)-(vi): Every Subpart on Its Own Slide (Taps, Painters, Car Petrol, Cyclist, Cloth, Book)\n"
            "2. Set 4 Q2: 24 Pencils Cost Rs.120 to 20 Pencils\n"
            "3. Set 4 Q3 PYQ: Building Water Tank (20 Families 6 Days to 30 Families + Assumptions)\n"
            "4. Set 4 Q4: 8 Living Beings Sleep Hours Donut Charts\n"
            "5. Set 4 Q6 (Fence Painters + Assumptions) & Q7 (2 Tanks 6h to 5 Tanks)\n\n"
            "By jhadekartik | Full NCERT Line-by-Line School Series"
        ),
        "tags": "Class 8 Maths,Ganita Prakash,Figure it Out Set 4,Inverse Proportion Word Problems,Sleep Donut Chart,NCERT,jhadekartik",
    },
    {
        "folder": "maths8_p2_ch3_part6_16x9",
        "thumb": ARTIFACTS / "ch3_part6_thumb.jpg",
        "title": "Proportional Reasoning-2 | Class 8 Maths (Part-II) Chapter 3 (Part 6) | Set 4 (Q5, Q8-Q12) & Summary",
        "desc": (
            "Class 8 Maths (Ganita Prakash Part-II) - Chapter 3: Proportional Reasoning-2\n"
            "Part 6: Figure it Out Set 4 Q5(i)-(iv), Q8-Q12 & Chapter Summary (NCERT Pages 68-69)\n\n"
            "Topics Covered in Part 6:\n"
            "1. Set 4 Q5(i)-(iv) PYQ: Transport Pie Chart (Bus 120, Walk 90, Cycle 60, Two-wheeler 60, Car 30 deg)\n"
            "2. Set 4 Q8 (25x12 Chairs to 20/row) & Q9 (8x45 min School Periods to 9 Periods)\n"
            "3. Set 4 Q10 PYQ: Small Pump (3h) + Large Pump (2h) Together = 1h 12m\n"
            "4. Set 4 Q11 (42 Machines 63 Days to 54 Days) & Q12 PYQ (Car 60 km/h 2h to 80 km/h)\n"
            "5. Chapter 3 Summary: All 4 Core Rules & Exam Formula Sheet (p. 69)\n\n"
            "By jhadekartik | Full NCERT Line-by-Line School Series"
        ),
        "tags": "Class 8 Maths,Ganita Prakash,Figure it Out Set 4,Transport Pie Chart,Two Pumps PYQ,Chapter 3 Summary,NCERT,jhadekartik",
    },
]


def main():
    ORG_DIR.mkdir(parents=True, exist_ok=True)
    svc = get_service()
    drive_folder = "Teaching Videos/Class 8/Maths/Part-II Ch 3 - Proportional Reasoning-2/Long_1080p"
    folder_id = ensure_folder_cached(svc, drive_folder)

    for idx, item in enumerate(ITEMS, 1):
        if idx <= 2:
            continue
        vdir = ROOT / "videos" / item["folder"]
        vfile = vdir / "final.mp4"
        desc_path = vdir / "desc.txt"
        desc_path.write_text(item["desc"], encoding="utf-8")
        assert "<" not in item["desc"] and ">" not in item["desc"], "Angle bracket in desc!"

        # 1. YouTube Upload
        print(f"\n=== [{idx}/6] YouTube Upload: {item['folder']} ===")
        subprocess.run(
            [
                "python3", str(ROOT / "scripts" / "youtube_upload.py"),
                "--video", str(vfile),
                "--title", item["title"],
                "--desc-file", str(desc_path),
                "--tags", item["tags"],
                "--privacy", "public",
                "--thumbnail", str(item["thumb"]),
            ],
            check=True,
        )

        # 2. Local Organized Hardlink + Google Drive Upload
        drive_name = f"Class8_Part2_Ch3_Part{idx}_1080p.mp4"
        org_file = ORG_DIR / drive_name
        if org_file.exists():
            org_file.unlink()
        os.link(vfile, org_file)

        q = f"name = '{drive_name}' and '{folder_id}' in parents and trashed = false"
        existing = svc.files().list(q=q, fields="files(id)").execute().get("files", [])
        media = MediaFileUpload(str(vfile), resumable=True)
        if existing:
            res = svc.files().update(fileId=existing[0]["id"], media_body=media, fields="id,webViewLink").execute()
        else:
            res = svc.files().create(body={"name": drive_name, "parents": [folder_id]}, media_body=media, fields="id,webViewLink").execute()
        print(f"  [GDrive] {drive_folder}/{drive_name} -> {res.get('webViewLink')}")

    print("\nALL 6 PARTS UPLOADED TO YOUTUBE & GOOGLE DRIVE!")


if __name__ == "__main__":
    main()
