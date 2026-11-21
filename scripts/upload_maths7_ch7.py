#!/usr/bin/env python3
"""Upload Class 7 Maths (Ganita Prakash) Chapter 7 Parts 1-6 to YouTube (SEO-optimized) & Google Drive."""
import json
import sys
from pathlib import Path

ROOT = Path("/Users/jhadekartik/Downloads/animationonpeaks")
ARTIFACTS = Path("/Users/jhadekartik/.gemini/antigravity/brain/3d6c1e72-f86c-4340-a0e6-7e61ccc88d4a")
sys.path.insert(0, str(ROOT / "scripts"))

from googleapiclient.http import MediaFileUpload
from youtube_upload import get_authenticated_service, check_channel
from gdrive_upload import get_service as get_gdrive_service, upload_file as gdrive_upload_file

PARTS = [
    {
        "part": 1,
        "title": "A Tale of Three Intersecting Lines Class 7 Maths | Ganita Prakash Ch 7 (Part 1) | SSS Construction",
        "topic": "Sec 7.1 Equilateral Triangle (4 cm) with Compass & Circles, Sec 7.2 SSS Construction (4,5,6 cm), Construct Q1(a-e), and Circle Webs Q2(i-ii) (pp. 146-151)",
        "formulas": [
            "Every point on a circle of radius r is at exact distance r from its centre",
            "Equilateral Triangle: All 3 sides equal and all 3 angles equal 60 deg",
            "SSS Construction: Draw base AB, draw arcs of radii AC from A and BC from B to meet at C"
        ],
        "tags": [
            "A Tale of Three Intersecting Lines Class 7", "Class 7 Maths Chapter 7", "Ganita Prakash Class 7 Ch 7",
            "NCERT Class 7 Maths Chapter 7", "Equilateral Triangle Construction", "SSS Triangle Construction Class 7",
            "Compass Construction Class 7", "CBSE Class 7 Maths", "NCERT Solutions Class 7 Maths",
            "Triangles Class 7 Maths", "Class 7 Maths New Syllabus", "Class 7 Maths PYQ",
            "Ganita Prakash Chapter 7", "Isosceles Triangle Circle", "Geometry Construction Class 7"
        ],
    },
    {
        "part": 2,
        "title": "Triangle Inequality Rule Class 7 Maths | NCERT Ganita Prakash Ch 7 (Part 2) | Figure It Out Q1-Q2",
        "topic": "Why (3,4,8) & (2,3,6) Fail, Tent-Tree-Pole Direct vs Roundabout Proof, Figure it Out p. 154 Q1-Q2(a-c), 2-Comparison Trick, Circles Test (Fig 7.5), and p. 156 Q1(a-g) (pp. 151-156)",
        "formulas": [
            "Triangle Inequality Theorem: Sum of any two sides of a triangle is strictly greater than the third side (a + b greater than c)",
            "Fast Exam Check: Order sides a less than or equal to b less than or equal to c, then check ONLY a + b greater than c",
            "Equality Trap: If a + b = c, the points lie on a flat straight line (NO triangle!)"
        ],
        "tags": [
            "Triangle Inequality Class 7", "A Tale of Three Intersecting Lines Class 7", "Class 7 Maths Chapter 7 Part 2",
            "Ganita Prakash Class 7 Ch 7", "NCERT Class 7 Maths Chapter 7", "Figure it Out p 154 p 156",
            "Can a Triangle Be Formed", "Tent Tree Pole Class 7", "CBSE Class 7 Maths",
            "Class 7 Maths PYQ", "Ganita Prakash Chapter 7 Solutions", "Triangles and Circles Class 7",
            "Sum of Two Sides of Triangle", "Exam Ready Maths Class 7", "Step by Step Geometry"
        ],
    },
    {
        "part": 3,
        "title": "3 Cases of Circles & Third Side Rule Class 7 Maths | Ganita Prakash Ch 7 (Part 3) | p. 159 Q1-Q3",
        "topic": "3 Cases of Circles (Touch, Gap, Intersect Internally), Figure it Out p. 159 Q1(a-d), Q2 Equilateral (50,50,50 & general s), and Try This Q3(a-c) Third Side Range Rule (pp. 157-160)",
        "formulas": [
            "Case 1 (Touch): r1 + r2 = AB (flat line, no triangle); Case 2 (Gap): r1 + r2 less than AB (no triangle)",
            "Case 3 (Intersect): r1 + r2 greater than AB (circles meet at 2 points, triangle ALWAYS exists!)",
            "Third Side Range Rule: Difference less than Third Side less than Sum"
        ],
        "tags": [
            "Third Side of Triangle Rule", "3 Cases of Circles Class 7", "Class 7 Maths Chapter 7 Part 3",
            "Ganita Prakash Class 7 Ch 7", "A Tale of Three Intersecting Lines", "Figure it Out p 159 Class 7",
            "NCERT Class 7 Maths Chapter 7", "CBSE Class 7 Maths", "Class 7 Maths PYQ",
            "Range of Third Side of Triangle", "Equilateral Triangle Proof", "Ganita Prakash Chapter 7",
            "Triangle Inequality Circles", "Class 7 Maths Solutions", "Geometry Tricks Class 7"
        ],
    },
    {
        "part": 4,
        "title": "SAS & ASA Triangle Construction Class 7 Maths | Ganita Prakash Ch 7 (Part 4) | p. 161-163 Solutions",
        "topic": "Sec 7.3 SAS Construction & p. 161 Q1(a-c), Math Talk (180 deg Hinge), ASA Construction & p. 162 Q1(a-c), Parallel-Line Angle Rule, and p. 163 Q1(a-d) & Q2(a-d) (pp. 160-163)",
        "formulas": [
            "SAS Construction: Any two sides and included angle between 0 deg and 180 deg form a unique triangle",
            "ASA Construction: Two angles and included side form a triangle if and only if Angle A + Angle B less than 180 deg",
            "Parallel-Line Cutoff: When Angle A + Angle B is 180 deg or more, the rays stay parallel or diverge"
        ],
        "tags": [
            "SAS Triangle Construction Class 7", "ASA Triangle Construction Class 7", "Class 7 Maths Chapter 7 Part 4",
            "Ganita Prakash Class 7 Ch 7", "A Tale of Three Intersecting Lines", "Figure it Out p 161 p 162 p 163",
            "When Do Two Angles Form a Triangle", "Parallel Line Rule Angles", "NCERT Class 7 Maths Chapter 7",
            "CBSE Class 7 Maths", "Class 7 Maths PYQ", "Protractor Triangle Construction",
            "Ganita Prakash Chapter 7", "Triangles Class 7 Solutions", "Exam Ready Geometry"
        ],
    },
    {
        "part": 5,
        "title": "Angle Sum Property 180° & Exterior Angle Class 7 Maths | Ganita Prakash Ch 7 (Part 5) | Euclid Proof",
        "topic": "Parallel Line Proof (Fig 7.6), p. 165 Q1(a-d), Q2 (Can All Angles Be 70 deg?), Q3 (Isosceles 50 deg), Angle Sum Property (180 deg) Euclid + Paper Folding, Ratio PYQ (1:2:3), and Exterior Angle Property (pp. 164-167)",
        "formulas": [
            "Angle Sum Property of a Triangle: Angle A + Angle B + Angle C = 180 deg ALWAYS",
            "Equilateral Triangle Angles: 3x = 180 deg implies each angle is locked at 60 deg",
            "Exterior Angle Property: Exterior Angle = Sum of two interior opposite angles (Angle ACD = Angle A + Angle B)"
        ],
        "tags": [
            "Angle Sum Property of Triangle Class 7", "Exterior Angle Property Class 7", "Class 7 Maths Chapter 7 Part 5",
            "Ganita Prakash Class 7 Ch 7", "A Tale of Three Intersecting Lines", "Euclid Proof 180 Degrees",
            "Paper Folding 180 Degrees Triangle", "Figure it Out p 165 Class 7", "Angles in Ratio 1 2 3 PYQ",
            "NCERT Class 7 Maths Chapter 7", "CBSE Class 7 Maths", "Class 7 Maths PYQ",
            "Ganita Prakash Chapter 7", "Triangle Proofs Class 7", "Step by Step Maths"
        ],
    },
    {
        "part": 6,
        "title": "Altitudes of a Triangle & 3D Spider Box Puzzle Class 7 Maths | Ganita Prakash Ch 7 (Part 6) | Summary",
        "topic": "Sec 7.4 Altitudes (Inside vs Outside in Obtuse), Sliding Set Square Construction, Sec 7.5 6 Types of Triangles, p. 170-171 Q1-Q4, Master Summary, and Puzzle Time: Spider's Shortest Path in a 3D Box (pp. 167-172)",
        "formulas": [
            "Altitude: Perpendicular (90 deg) line segment from a vertex to the opposite side (or extended side in obtuse triangles)",
            "6 Triangle Types: Equilateral, Isosceles, Scalene (by sides) | Acute, Right, Obtuse (by angles)",
            "3D Box Shortest Surface Path: Unfold two adjacent faces into a flat 2D net and draw a straight diagonal line"
        ],
        "tags": [
            "Altitudes of a Triangle Class 7", "Set Square Altitude Construction", "Class 7 Maths Chapter 7 Part 6",
            "Ganita Prakash Class 7 Ch 7", "A Tale of Three Intersecting Lines", "Types of Triangles Class 7",
            "Spider Shortest Path 3D Box Puzzle", "Figure it Out p 170 p 171", "Obtuse Triangle Outside Altitude",
            "NCERT Class 7 Maths Chapter 7", "CBSE Class 7 Maths", "Class 7 Maths PYQ",
            "Class 7 Maths Chapter 7 Summary", "Ganita Prakash Chapter 7", "Full Chapter Revision"
        ],
    },
]


def sanitize_text(s: str) -> str:
    return s.replace("<", "less than ").replace(">", "greater than ")


def extract_chapters(meta_path: Path):
    slides = json.loads(meta_path.read_text(encoding="utf-8"))
    lines = []
    for idx, sl in enumerate(slides):
        sec = int(round(sl["t0"]))
        mm, ss = divmod(sec, 60)
        title = sanitize_text(sl.get("title", f"Slide {idx + 1}"))
        lines.append(f"{mm:02d}:{ss:02d} {title}")
    return lines


def main():
    yt = get_authenticated_service()
    check_channel(yt)
    gd = get_gdrive_service()
    base_drive_folder = "Teaching Videos/Class 7/Maths/Ganita Prakash/Ch 7 - A Tale of Three Intersecting Lines"

    results = []
    for info in PARTS:
        p = info["part"]
        vdir = ROOT / "video_code_projects" / "Class 7" / f"maths7_ch7_part{p}_16x9"
        video_path = vdir / "final.mp4"
        thumb_path = ARTIFACTS / f"ch7_7_part{p}_thumb.jpg"
        assert video_path.exists(), f"Missing video: {video_path}"
        assert thumb_path.exists(), f"Missing thumbnail: {thumb_path}"

        chapters = extract_chapters(vdir / "slides_meta.json")
        desc_parts = [
            f"Class 7 Maths (NCERT Ganita Prakash) | Chapter 7: A Tale of Three Intersecting Lines - Part {p} of 6",
            f"Topic: {sanitize_text(info['topic'])}",
            "",
            "Learn every concept with our See → Feel → Solve pedagogy, Manim-style 3D extruded crystal prisms, glowing compass & circle constructions, and full step-by-step exam-ready solutions from NCERT Ganita Prakash.",
            "",
            "★ CHAPTER TIMESTAMPS / SLIDES:",
            *chapters,
            "",
            "★ KEY FORMULAS & RULES IN THIS PART:",
            *[f"• {sanitize_text(f)}" for f in info.get("formulas", [])],
            "",
            "#Class7Maths #GanitaPrakash #ThreeIntersectingLines #TrianglesClass7 #NCERTMaths #CBSEClass7",
        ]
        description = "\n".join(desc_parts)
        assert "<" not in description and ">" not in description, "HTML tags not allowed in YT description"

        body = {
            "snippet": {
                "title": info["title"][:100],
                "description": description,
                "tags": info["tags"][:25],
                "categoryId": "27",
                "defaultLanguage": "en-IN",
                "defaultAudioLanguage": "en-IN",
            },
            "status": {
                "privacyStatus": "public",
                "selfDeclaredMadeForKids": False,
            },
        }
        media = MediaFileUpload(str(video_path), chunksize=8 * 1024 * 1024, resumable=True, mimetype="video/mp4")
        req = yt.videos().insert(part="snippet,status", body=body, media_body=media)
        resp = None
        while resp is None:
            _, resp = req.next_chunk()
        vid = resp["id"]
        try:
            yt.thumbnails().set(videoId=vid, media_body=MediaFileUpload(str(thumb_path), mimetype="image/jpeg")).execute()
        except Exception as te:
            print(f"[WARN] Part {p} YT thumbnail skipped (quota/auth): {te}", flush=True)
        yt_url = f"https://www.youtube.com/watch?v={vid}"
        print(f"[YOUTUBE] Part {p}: {yt_url}", flush=True)

        remote_video_name = f"Class7_Maths_Ch7_Part{p}_1080p.mp4"
        remote_thumb_name = f"Class7_Maths_Ch7_Part{p}_thumb.jpg"
        gd_res = gdrive_upload_file(gd, video_path, base_drive_folder, make_public=False, remote_name=remote_video_name)
        gd_thumb = gdrive_upload_file(gd, thumb_path, base_drive_folder, make_public=False, remote_name=remote_thumb_name)
        print(f"[GDRIVE]  Part {p}: {gd_res['webViewLink']}", flush=True)

        results.append({
            "part": p,
            "title": info["title"],
            "youtube_id": vid,
            "youtube_url": yt_url,
            "gdrive_video": gd_res["webViewLink"],
            "gdrive_thumb": gd_thumb["webViewLink"],
        })

    out_json = ARTIFACTS / "ch7_7_upload_results.json"
    out_json.write_text(json.dumps(results, indent=2), encoding="utf-8")
    print(f"Saved {out_json}", flush=True)


if __name__ == "__main__":
    main()
