#!/usr/bin/env python3
"""Upload Class 8 Maths (Part-II) Chapter 4 (Parts 1-6) to YouTube and Google Drive."""
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import youtube_upload
import gdrive_upload

ART_DIR = Path("/Users/jhadekartik/.gemini/antigravity/brain/3d6c1e72-f86c-4340-a0e6-7e61ccc88d4a")
DRIVE_FOLDER = "Teaching Videos/Class 8/Maths/Ganita Prakash Part-II/Ch 4 - Exploring Some Geometric Themes/Long_1080p"

PARTS = [
    {
        "part": 1,
        "video": ROOT / "videos/maths8_p2_ch4_part1_16x9/final.mp4",
        "thumb": ART_DIR / "ch4_part1_thumb.jpg",
        "title": "Class 8 Maths Part-II Chapter 4 (Part 1) | Exploring Some Geometric Themes: Fractals & Koch Snowflake",
        "tags": "Class 8 Maths,Ganita Prakash Part 2,Chapter 4,Exploring Some Geometric Themes,Fractals,Koch Snowflake,Sierpinski Carpet,NCERT Maths",
        "desc": (
            "Class 8 Maths (Ganita Prakash Part-II) - Chapter 4: Exploring Some Geometric Themes (Part 1)\n\n"
            "Topics Covered in Part 1:\n"
            "1. Introduction to Fractals and Self-Similarity\n"
            "2. Sierpinski Carpet and Triangle Patterns\n"
            "3. Koch Snowflake Construction Step-by-Step\n"
            "4. Perimeter vs Area in Fractals (Infinite Perimeter, Finite Area)\n"
            "5. All NCERT Textbook Questions, Activities and Exam-Ready Solutions\n\n"
            "Watch all parts of Chapter 4 in sequence for 100% exam preparation."
        ),
    },
    {
        "part": 2,
        "video": ROOT / "videos/maths8_p2_ch4_part2_16x9/final.mp4",
        "thumb": ART_DIR / "ch4_part2_thumb.jpg",
        "title": "Class 8 Maths Part-II Chapter 4 (Part 2) | Exploring Some Geometric Themes: 3D Slicing & Profiles",
        "tags": "Class 8 Maths,Ganita Prakash Part 2,Chapter 4,3D Slicing,Cross Sections,Profiles,Cube Hexagon Slice,NCERT Maths",
        "desc": (
            "Class 8 Maths (Ganita Prakash Part-II) - Chapter 4: Exploring Some Geometric Themes (Part 2)\n\n"
            "Topics Covered in Part 2:\n"
            "1. 3D Imagination and Cross-Sections of Solids\n"
            "2. Slicing a Cube at Thirds and Corner Cuts\n"
            "3. Regular Hexagon Cross-Section of a Cube\n"
            "4. Cylinder, Cone and Prism Slicing Profiles\n"
            "5. Full Step-by-Step NCERT Solutions and Visualisations"
        ),
    },
    {
        "part": 3,
        "video": ROOT / "videos/maths8_p2_ch4_part3_16x9/final.mp4",
        "thumb": ART_DIR / "ch4_part3_thumb.jpg",
        "title": "Class 8 Maths Part-II Chapter 4 (Part 3) | Exploring Some Geometric Themes: Euler's Formula & Cube Nets",
        "tags": "Class 8 Maths,Ganita Prakash Part 2,Chapter 4,Eulers Formula,V-E+F=2,Cube Nets,Cuboid Nets,NCERT Maths",
        "desc": (
            "Class 8 Maths (Ganita Prakash Part-II) - Chapter 4: Exploring Some Geometric Themes (Part 3)\n\n"
            "Topics Covered in Part 3:\n"
            "1. Euler's Polyhedral Formula (V - E + F = 2) with Proof & PYQs\n"
            "2. What is a Net? (Cube Net vs Packaging Flaps)\n"
            "3. All 11 Possible Nets of a Cube\n"
            "4. Cuboid Nets and Opposite Faces Identification\n"
            "5. Complete Exam-Paper Step-by-Step Solutions"
        ),
    },
    {
        "part": 4,
        "video": ROOT / "videos/maths8_p2_ch4_part4_16x9/final.mp4",
        "thumb": ART_DIR / "ch4_part4_thumb.jpg",
        "title": "Class 8 Maths Part-II Chapter 4 (Part 4) | Exploring Some Geometric Themes: Curved Nets & Shortest Path",
        "tags": "Class 8 Maths,Ganita Prakash Part 2,Chapter 4,Curved Nets,Cylinder Net,Cone Net,Octahedron,Shortest Path,NCERT Maths",
        "desc": (
            "Class 8 Maths (Ganita Prakash Part-II) - Chapter 4: Exploring Some Geometric Themes (Part 4)\n\n"
            "Topics Covered in Part 4:\n"
            "1. Nets of Curved 3D Solids (Cylinder and Cone)\n"
            "2. Triangular Prism Net and Regular Octahedron (11 Nets)\n"
            "3. Shortest Path on a Cube Surface via Unfolding Nets\n"
            "4. Shortest Path on a Cylinder Surface\n"
            "5. Complete Exam-Ready Step-by-Step Solutions"
        ),
    },
    {
        "part": 5,
        "video": ROOT / "videos/maths8_p2_ch4_part5_16x9/final.mp4",
        "thumb": ART_DIR / "ch4_part5_thumb.jpg",
        "title": "Class 8 Maths Part-II Chapter 4 (Part 5) | Exploring Some Geometric Themes: Projections, Shadows & Views",
        "tags": "Class 8 Maths,Ganita Prakash Part 2,Chapter 4,Projections,Shadows,Front Top Side Views,NCERT Maths",
        "desc": (
            "Class 8 Maths (Ganita Prakash Part-II) - Chapter 4: Exploring Some Geometric Themes (Part 5)\n\n"
            "Topics Covered in Part 5:\n"
            "1. Orthographic Projections and Shadow Geometry\n"
            "2. Projected Length Rule (p less than or equal to l)\n"
            "3. Projections of Polygons, Cubes, Cones and Cylinders\n"
            "4. Front, Top and Side Views of 3D Block Structures\n"
            "5. Full NCERT Textbook Exercises Solved Step-by-Step"
        ),
    },
    {
        "part": 6,
        "video": ROOT / "videos/maths8_p2_ch4_part6_16x9/final.mp4",
        "thumb": ART_DIR / "ch4_part6_thumb.jpg",
        "title": "Class 8 Maths Part-II Chapter 4 (Part 6) | Exploring Some Geometric Themes: Isometric Drawings & Summary",
        "tags": "Class 8 Maths,Ganita Prakash Part 2,Chapter 4,Isometric Drawing,Isometric Dot Paper,Chapter Summary,NCERT Maths",
        "desc": (
            "Class 8 Maths (Ganita Prakash Part-II) - Chapter 4: Exploring Some Geometric Themes (Part 6)\n\n"
            "Topics Covered in Part 6:\n"
            "1. Isometric Dot Paper and 30-Degree Axes\n"
            "2. Converting 2D Views into 3D Isometric Drawings\n"
            "3. Counting Hidden Cubes in Isometric Solids\n"
            "4. Complete Chapter 4 Summary, Formulas and Exam Checklist\n"
            "5. All End-of-Chapter Problems Solved Step-by-Step"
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
