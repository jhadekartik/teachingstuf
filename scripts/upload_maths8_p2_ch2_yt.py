# -*- coding: utf-8 -*-
"""Upload Class 8 Maths (Part-II) Chapter 2 (5 Parts) to YouTube."""
import subprocess
from pathlib import Path

ROOT = Path("/Users/jhadekartik/Downloads/animationonpeaks")
ARTIFACTS = Path("/Users/jhadekartik/.gemini/antigravity/brain/3d6c1e72-f86c-4340-a0e6-7e61ccc88d4a")

ITEMS = [
    {
        "folder": "maths8_p2_ch2_part1_16x9",
        "thumb": ARTIFACTS / "baudh_yana_pythagoras_thumb_1794769843171.jpg",
        "title": "The Baudhayana-Pythagoras Theorem | Class 8 Maths (Part-II) Chapter 2 (Part 1) | Doubling & Halving a Square",
        "desc": (
            "Class 8 Maths (Ganita Prakash Part-II) - Chapter 2: The Baudhayana-Pythagoras Theorem\n"
            "Part 1: Doubling & Halving a Square (NCERT Pages 33-37)\n\n"
            "Topics Covered in Part 1:\n"
            "1. Why doubling the side gives 4x area, not 2x\n"
            "2. Baudhayana Sulba-Sutra Verse 1.9: Square on the Diagonal\n"
            "3. East-West and North-South Lines Proof + Math Talk (45-degree bisection)\n"
            "4. Sequence of Doubling Squares (2 to 4 to 8 triangles) & Paper Cutout Activity\n"
            "5. Sec 2.2 Halving a Square: Tilted Inner Square & E-W/N-S Quadrants\n"
            "6. Paper Folding Activity: 1/4 Area Trap vs Folding Corners to PQRS\n"
            "7. Full In-Text Geometric Proof of PQRS (QS, PR, 45-degree angles & SAS Congruence)\n\n"
            "By jhadekartik | Full NCERT Line-by-Line School Series"
        ),
        "tags": "Class 8 Maths,Ganita Prakash,Baudhayana Pythagoras Theorem,Chapter 2,NCERT,Doubling a Square,Halving a Square,jhadekartik",
    },
    {
        "folder": "maths8_p2_ch2_part2_16x9",
        "thumb": ARTIFACTS / "baudhayana_pythagoras_thumbnail_1794769849745.jpg",
        "title": "The Baudhayana-Pythagoras Theorem | Class 8 Maths (Part-II) Chapter 2 (Part 2) | Root 2, Set 1 & Examples",
        "desc": (
            "Class 8 Maths (Ganita Prakash Part-II) - Chapter 2: The Baudhayana-Pythagoras Theorem\n"
            "Part 2: Hypotenuse of Isosceles Right Triangle, Root 2, Figure it Out Set 1 & Examples 1-2 (NCERT Pages 37-41)\n\n"
            "Topics Covered in Part 2:\n"
            "1. REST = 2 x PEAR and the Exact Number Root 2\n"
            "2. Zooming into Root 2: Decimal Bounds (1.414...)\n"
            "3. Why Root 2 Never Terminates (Last-Digit Proof)\n"
            "4. Try This: Euclid's Proof that Root 2 is Irrational (2n^2 = m^2)\n"
            "5. Figure it Out Set 1 (Q1, Q2(i)-(v), Q3) - Full Step-by-Step Solutions\n"
            "6. General Solution: SQVU = 2 x PQRS (c^2 = 2a^2)\n"
            "7. Worked Example 1 (a = 12 cm) & Worked Example 2 (c = Root 72 cm)\n\n"
            "By jhadekartik | Full NCERT Line-by-Line School Series"
        ),
        "tags": "Class 8 Maths,Ganita Prakash,Baudhayana Pythagoras Theorem,Root 2,Euclid Proof,Figure it Out Set 1,NCERT,jhadekartik",
    },
    {
        "folder": "maths8_p2_ch2_part3_16x9",
        "thumb": ARTIFACTS / "baudhayana_pythagoras_thumbnail_1794769847421.jpg",
        "title": "The Baudhayana-Pythagoras Theorem | Class 8 Maths (Part-II) Chapter 2 (Part 3) | a^2 + b^2 = c^2 & Set 2",
        "desc": (
            "Class 8 Maths (Ganita Prakash Part-II) - Chapter 2: The Baudhayana-Pythagoras Theorem\n"
            "Part 3: Combining Two Different Squares, Dissection Proof & Figure it Out Set 2 (NCERT Pages 41-47)\n\n"
            "Topics Covered in Part 3:\n"
            "1. Baudhayana Sulba-Sutra Verses 1.12 & 2.1: Combining Two Different Squares\n"
            "2. Baudhayana Dissection Proof Part 1 (Construction T, U, V, W, X and b - a)\n"
            "3. Baudhayana Dissection Proof Part 2 (Angles x + (90 - x) = 90 & c^2 = a^2 + b^2)\n"
            "4. Paper Activity: 2 Straight Cuts into 3 Pieces Covering c^2\n"
            "5. The Baudhayana-Pythagoras Theorem, History (c. 800 BCE & 500 BCE) & 3-4-5 Example\n"
            "6. Figure it Out Set 2 (Q1, Q2, Q3 Sulba-Sutra 1.10, Q4(i)-(v)) - Full Step-by-Step Solutions\n\n"
            "By jhadekartik | Full NCERT Line-by-Line School Series"
        ),
        "tags": "Class 8 Maths,Ganita Prakash,Baudhayana Pythagoras Theorem,Dissection Proof,Figure it Out Set 2,NCERT,jhadekartik",
    },
    {
        "folder": "maths8_p2_ch2_part4_16x9",
        "thumb": ARTIFACTS / "baudhayana_pythagoras_part4_thumbnail_1794769847843.jpg",
        "title": "The Baudhayana-Pythagoras Theorem | Class 8 Maths (Part-II) Chapter 2 (Part 4) | Triples, Set 3 & Fermat",
        "desc": (
            "Class 8 Maths (Ganita Prakash Part-II) - Chapter 2: The Baudhayana-Pythagoras Theorem\n"
            "Part 4: Integer Right Triangles, Scaling, Odd-Square Rule, Set 3 & Fermat's Last Theorem (NCERT Pages 48-51)\n\n"
            "Topics Covered in Part 4:\n"
            "1. Sulba-Sutra 1.13 Integer Right Triangles & Math Talk (All Triples up to 20)\n"
            "2. Scaling (ka, kb, kc), Dividing by Factor f & Primitive Triples\n"
            "3. Odd-Number Triple Generator: (n-1)^2 + (2n-1) = n^2 (9 & 25 Examples)\n"
            "4. Figure it Out Set 3 (Q1: 5 New Triples, Q2: Primitive Proof, Q3: Math Talk Missed Triples)\n"
            "5. Sec 2.6 Open Problem: Fermat's Last Theorem (1637 Margin Note to Andrew Wiles 1994)\n\n"
            "By jhadekartik | Full NCERT Line-by-Line School Series"
        ),
        "tags": "Class 8 Maths,Ganita Prakash,Pythagorean Triples,Baudhayana Triples,Fermat Last Theorem,Figure it Out Set 3,NCERT,jhadekartik",
    },
    {
        "folder": "maths8_p2_ch2_part5_16x9",
        "thumb": ARTIFACTS / "youtube_thumbnail_baudhayana_pythagoras_1794769852937.jpg",
        "title": "The Baudhayana-Pythagoras Theorem | Class 8 Maths (Part-II) Chapter 2 (Part 5) | Lilavati Lotus, Set 4 & Puzzle",
        "desc": (
            "Class 8 Maths (Ganita Prakash Part-II) - Chapter 2: The Baudhayana-Pythagoras Theorem\n"
            "Part 5: Applications, Lilavati Lotus, Figure it Out Set 4, Summary & Puzzle Time (NCERT Pages 52-54)\n\n"
            "Topics Covered in Part 5:\n"
            "1. Bhaskaracharya's Lilavati Lotus Problem (c. 1150 CE)\n"
            "2. Figure it Out Set 4 (Q1-Q9: 5 cm Square Diagonal, 6 Triangles, Rhombus 24 & 70, Longest Side Proof, True/False, 5 Integer Rectangles, 7^2 - 5^2 Square, Dot-Grid Squares, Equilateral Triangle Side 6)\n"
            "3. Chapter 2 Summary (All 6 NCERT Takeaways)\n"
            "4. Puzzle Time: Find the Colours! (3 Mislabelled Boxes Solved in 1 Pick)\n\n"
            "By jhadekartik | Full NCERT Line-by-Line School Series"
        ),
        "tags": "Class 8 Maths,Ganita Prakash,Lilavati Lotus,Figure it Out Set 4,Chapter 2 Summary,Puzzle Time,NCERT,jhadekartik",
    },
]

for idx, item in enumerate(ITEMS, 1):
    vdir = ROOT / "videos" / item["folder"]
    desc_path = vdir / "desc.txt"
    desc_path.write_text(item["desc"], encoding="utf-8")
    assert "<" not in item["desc"] and ">" not in item["desc"], "Invalid angle bracket in desc!"
    print(f"\n=== Uploading Part {idx}: {item['folder']} ===")
    subprocess.run(
        [
            "python3", str(ROOT / "scripts" / "youtube_upload.py"),
            "--video", str(vdir / "final.mp4"),
            "--title", item["title"],
            "--desc-file", str(desc_path),
            "--tags", item["tags"],
            "--privacy", "public",
            "--thumbnail", str(item["thumb"]),
        ],
        check=True,
    )
print("\nALL 5 PARTS UPLOADED TO YOUTUBE!")
