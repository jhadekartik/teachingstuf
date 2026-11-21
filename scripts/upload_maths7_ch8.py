#!/usr/bin/env python3
"""Upload Class 7 Maths (Ganita Prakash) Chapter 8 (Working with Fractions) Parts 1-6 to YouTube & Google Drive."""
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
        "title": "Working with Fractions Class 7 Maths | Ganita Prakash Ch 8 (Part 1) | Multiplier-Multiplicand Flow",
        "topic": "Sec 8.1 Multiplication of Fractions (Aaron & Tortoise), Multiplier-Multiplicand Curved-Arrow Method (2/5 x 3), Examples 1 & 2, and Figure it Out Q1-Q5(a-d) (pp. 173-177)",
        "formulas": [
            "Whole x Fraction = Repeated Addition: n x (a/b) = (n x a) / b",
            "Multiplier-Multiplicand Method: First divide Multiplicand by denominator, then multiply by numerator",
            "Mixed Fractions: Always convert mixed fractions to improper fractions BEFORE multiplying"
        ],
        "tags": [
            "Working with Fractions Class 7", "Class 7 Maths Chapter 8", "Ganita Prakash Class 7 Ch 8",
            "NCERT Class 7 Maths Chapter 8", "Multiplication of Fractions Class 7", "Multiplier Multiplicand Fractions",
            "Figure it Out Class 7 Ch 8", "Tenzin Milk Problem Class 7", "CBSE Class 7 Maths",
            "NCERT Solutions Class 7 Maths", "Class 7 Maths New Syllabus", "Class 7 Maths PYQ",
            "Ganita Prakash Chapter 8", "Mixed Fraction Multiplication", "Step by Step Maths"
        ],
    },
    {
        "part": 2,
        "title": "Multiplying Two Fractions & Unit-Square Grids Class 7 Maths | Ganita Prakash Ch 8 (Part 2) | Fig 8.1",
        "topic": "Unit-Square Area Model (1/2 x 1/4), Fig 8.1 (3/4 x 2/5), Fig 8.2 Improper Fraction 'Whole' Box (5/4 x 3/2), Fig 8.3 Area, p. 180-181 Q1-Q2, and Brahmagupta 628 CE Formula (pp. 177-182)",
        "formulas": [
            "Unit-Square Grid Model: Rows = denominator of multiplicand, Columns = denominator of multiplier",
            "Brahmagupta's Multiplication Formula (628 CE): (a/b) x (c/d) = (a x c) / (b x d)",
            "Exam Rule: NEVER take LCM when multiplying fractions — multiply top x top, bottom x bottom"
        ],
        "tags": [
            "Multiplying Two Fractions Class 7", "Unit Square Fraction Multiplication", "Fig 8.1 Fig 8.2 Class 7",
            "Working with Fractions Class 7 Part 2", "Class 7 Maths Chapter 8", "Ganita Prakash Class 7 Ch 8",
            "Brahmagupta Formula Fractions", "Figure it Out p 180 p 181", "NCERT Class 7 Maths Chapter 8",
            "CBSE Class 7 Maths", "Class 7 Maths PYQ", "Area Model Fractions Class 7",
            "Ganita Prakash Chapter 8 Solutions", "Improper Fraction Multiplication", "Exam Ready Maths"
        ],
    },
    {
        "part": 3,
        "title": "Apavartana Cancelling, Water Tank & Product Size Class 7 Maths | Ganita Prakash Ch 8 (Part 3) | Q1-Q5",
        "topic": "Simplifying to Lowest Form (Apavartana — Umasvati c. 150 CE), p. 183-184 Q1(a-e) Water Tank, Q2(a-c) Somu's Land, Q3 Rectangle Area, Q4 4 Saplings, Q5 Heavier Weight, Product Size & Commutativity (pp. 182-186)",
        "formulas": [
            "Apavartana (Cancelling Common Factors): Divide any numerator and denominator by common factors BEFORE multiplying",
            "Product Scaling: Multiplying by a fraction between 0 and 1 SHRINKS; multiplying by greater than 1 GROWS",
            "Order of Multiplication (Commutativity): (a/b) x (c/d) = (c/d) x (a/b)"
        ],
        "tags": [
            "Apavartana Fractions Class 7", "Cancelling Common Factors Class 7", "Working with Fractions Part 3",
            "Class 7 Maths Chapter 8", "Ganita Prakash Class 7 Ch 8", "Somu Land Problem Class 7",
            "Water Tank Fraction Problem", "Is Product Always Greater Class 7", "Order of Multiplication Fractions",
            "NCERT Class 7 Maths Chapter 8", "CBSE Class 7 Maths", "Class 7 Maths PYQ",
            "Tsewang 4 Saplings Problem", "Ganita Prakash Chapter 8", "Step by Step Solutions"
        ],
    },
    {
        "part": 4,
        "title": "Division of Fractions, Reciprocals & Shaded Area Puzzles Class 7 Maths | Ganita Prakash Ch 8 (Part 4)",
        "topic": "Sec 8.2 Division as Missing-Factor Multiplication, Reciprocal & Brahmagupta's Division Formula, Quotient Size Rules, Examples 3-5 (Tea, Shulbasutra Bricks, 4 Fountains), Fig 8.4-8.6 Shaded Area (3/32), Lilavati Dramma & History (pp. 186-195)",
        "formulas": [
            "Reciprocal Rule: Reciprocal of (c/d) is (d/c), and (c/d) x (d/c) = 1 ALWAYS",
            "Brahmagupta's Division Formula (628 CE): (a/b) ÷ (c/d) = (a/b) x (d/c) = (a x d) / (b x c)",
            "Quotient Scaling: Dividing by a divisor between 0 and 1 makes the Quotient GREATER than the Dividend"
        ],
        "tags": [
            "Division of Fractions Class 7", "Reciprocal of Fraction Class 7", "Brahmagupta Division Formula",
            "Working with Fractions Part 4", "Class 7 Maths Chapter 8", "Ganita Prakash Class 7 Ch 8",
            "Fractional Relations Class 7", "Fig 8.4 Shaded Area 3/32", "Bhaskara Lilavati Dramma Problem",
            "Shulbasutra Bricks Example", "Four Fountains Cistern Problem", "NCERT Class 7 Maths Chapter 8",
            "CBSE Class 7 Maths", "Class 7 Maths PYQ", "Indian Mathematics History"
        ],
    },
    {
        "part": 5,
        "title": "All 10 Fraction Division Problems (p. 196 Q1 & Q2) Class 7 Maths | Ganita Prakash Ch 8 (Part 5)",
        "topic": "Figure it Out p. 196 Q1(1-10) — All 10 Division Grid Problems solved on dedicated slides (including 3 2/3 ÷ 1 3/8), plus Q2(a) Maria's Lace, Q2(b) Ribbon Badges, and Q2(c) Baker's Flour (p. 196)",
        "formulas": [
            "Keep the Dividend, Change ÷ to x, Flip the Divisor (Reciprocal): (a/b) ÷ (c/d) = (a/b) x (d/c)",
            "Mixed Fraction Division: Convert BOTH mixed fractions to improper fractions BEFORE flipping",
            "Word Problem Check: Total Quantity ÷ Size of 1 Piece = Number of Pieces"
        ],
        "tags": [
            "Figure it Out p 196 Class 7", "Fraction Division Questions Class 7", "Working with Fractions Part 5",
            "Class 7 Maths Chapter 8", "Ganita Prakash Class 7 Ch 8", "Mixed Fraction Division Class 7",
            "Maria Lace Problem Class 7", "Baker Flour Fraction Problem", "NCERT Class 7 Maths Chapter 8",
            "CBSE Class 7 Maths", "Class 7 Maths PYQ", "Ganita Prakash Chapter 8 Solutions",
            "Division Word Problems Fractions", "Exam Ready Maths Class 7", "Step by Step Maths"
        ],
    },
    {
        "part": 6,
        "title": "Ant Colony Puzzle, Telescoping 1/n & 8-Queens Chess Class 7 Maths | Ganita Prakash Ch 8 (Part 6)",
        "topic": "Figure it Out pp. 197-198 Q3 (Rotis), Q4 (Patiganita = 40), Q5 (Mira's Novel), Q6 (Car Petrol), Q7 (Train vs Plane), Q8 (Mariam's Cake), Q9 (Compare Product), Q10 (Shaded 3/32), Q11 (Ant Colony Fig 8.7), Q12 (Telescoping = 1/n), Summary & 8-Queens Chess Puzzle (pp. 197-199)",
        "formulas": [
            "Patiganita Shortcut: 1 ÷ (1/n) = n (every unit-fraction division flips to a whole number!)",
            "Telescoping Product Proof: (1 - 1/2)(1 - 1/3)...(1 - 1/n) = (1/2)(2/3)...((n-1)/n) = 1/n",
            "Ant Colony Binary Tree (Fig 8.7): Mango Tree = 29/32 | Sugarcane Field = 3/32 (Sum = 1)"
        ],
        "tags": [
            "Ant Colony Fraction Problem Class 7", "Fig 8.7 Class 7 Maths", "Telescoping Product Fractions Class 7",
            "Working with Fractions Part 6", "Class 7 Maths Chapter 8", "Ganita Prakash Class 7 Ch 8",
            "Figure it Out p 197 p 198", "Patiganita Sridharacharya Class 7", "Non Attacking 8 Queens Puzzle",
            "Class 7 Maths Chapter 8 Summary", "NCERT Class 7 Maths Chapter 8", "CBSE Class 7 Maths",
            "Class 7 Maths PYQ", "Ganita Prakash Chapter 8", "Full Chapter Revision Class 7"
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
    try:
        gd = get_gdrive_service()
    except Exception as ge:
        print(f"[WARN] Google Drive auth expired/skipped (continuing YouTube upload): {ge}", flush=True)
        gd = None
    base_drive_folder = "Teaching Videos/Class 7/Maths/Ganita Prakash/Ch 8 - Working with Fractions"

    results = []
    for info in PARTS:
        p = info["part"]
        vdir = ROOT / "video_code_projects" / "Class 7" / f"maths7_ch8_part{p}_16x9"
        video_path = vdir / "final.mp4"
        thumb_path = ARTIFACTS / f"ch7_8_part{p}_thumb.jpg"
        assert video_path.exists(), f"Missing video: {video_path}"
        assert thumb_path.exists(), f"Missing thumbnail: {thumb_path}"

        chapters = extract_chapters(vdir / "slides_meta.json")
        desc_parts = [
            f"Class 7 Maths (NCERT Ganita Prakash) | Chapter 8: Working with Fractions - Part {p} of 6",
            f"Topic: {sanitize_text(info['topic'])}",
            "",
            "Learn every concept with our See → Feel → Solve pedagogy, Manim-style 3D extruded crystal unit-square grids (Fig 8.1 & 8.2), Multiplier-Multiplicand curved-arrow flow, and full step-by-step exam-ready solutions from NCERT Ganita Prakash.",
            "",
            "★ CHAPTER TIMESTAMPS / SLIDES:",
            *chapters,
            "",
            "★ KEY FORMULAS & RULES IN THIS PART:",
            *[f"• {sanitize_text(f)}" for f in info.get("formulas", [])],
            "",
            "#Class7Maths #GanitaPrakash #WorkingWithFractions #FractionsClass7 #NCERTMaths #CBSEClass7",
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

        gd_vid_link, gd_th_link = None, None
        if gd is not None:
            remote_video_name = f"Class7_Maths_Ch8_Part{p}_1080p.mp4"
            remote_thumb_name = f"Class7_Maths_Ch8_Part{p}_thumb.jpg"
            gd_res = gdrive_upload_file(gd, video_path, base_drive_folder, make_public=False, remote_name=remote_video_name)
            gd_thumb = gdrive_upload_file(gd, thumb_path, base_drive_folder, make_public=False, remote_name=remote_thumb_name)
            gd_vid_link, gd_th_link = gd_res["webViewLink"], gd_thumb["webViewLink"]
            print(f"[GDRIVE]  Part {p}: {gd_vid_link}", flush=True)

        results.append({
            "part": p,
            "title": info["title"],
            "youtube_id": vid,
            "youtube_url": yt_url,
            "gdrive_video": gd_vid_link,
            "gdrive_thumb": gd_th_link,
        })

    out_json = ARTIFACTS / "ch7_8_upload_results.json"
    out_json.write_text(json.dumps(results, indent=2), encoding="utf-8")
    print(f"Saved {out_json}", flush=True)


if __name__ == "__main__":
    main()
