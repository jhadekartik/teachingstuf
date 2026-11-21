#!/usr/bin/env python3
"""Upload Class 7 Maths (Ganita Prakash) Chapter 4 Parts 1-6 to YouTube (SEO-optimized) & Google Drive."""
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
        "title": "Expressions Using Letter-Numbers Class 7 Maths | NCERT Ganita Prakash Ch 4 (Part 1) | 3D Matchsticks",
        "topic": "Why Letter-Numbers, Sibling Ages (Shabnam & Aftab), Matchstick L Patterns (Fig 4.2 2n), Sweet Stall (35c + 60j), Polygons Perimeter (4q, 5s, 6h), Pipe (20+k) & 2x3 Calendar Grid (pp. 81-85)",
        "formulas": [
            "Matchstick L pattern rule: Total sticks = 2 * n = 2n",
            "Regular polygon perimeter = (Number of sides) * (Side length)",
            "Calendar 2x3 grid offsets from day w: Top = w-8, w-7, w-6 | Bottom = w-1, w, w+1",
        ],
        "tags": [
            "Expressions Using Letter-Numbers Class 7", "Class 7 Maths Chapter 4", "Ganita Prakash Class 7 Ch 4",
            "NCERT Class 7 Maths Chapter 4", "Letter Numbers Class 7", "Matchstick L Pattern Class 7",
            "Algebraic Expressions Class 7", "CBSE Class 7 Maths", "NCERT Solutions Class 7 Maths",
            "Class 7 Maths New Syllabus", "Class 7 Maths PYQ", "Ganita Prakash Chapter 4",
            "Algebra Introduction Class 7", "Calendar Grid Algebra", "Variables Class 7 Maths",
        ],
    },
    {
        "part": 2,
        "title": "Arithmetic Expressions & Omission of 'x' Class 7 | NCERT Ganita Prakash Ch 4 (Part 2) | 3D Blocks",
        "topic": "Precedence & Brackets, 3D Number Block Swapping ((83-13)+(28+32)=130), Dual Methods 68-(18+13)=37, Multiples of 4, Shortening 4*n into 4n, Substituting Values & Mind the Mistake (pp. 85-88)",
        "formulas": [
            "Commutative swapping: 83 + 28 - 13 + 32 = (83 - 13) + (28 + 32) = 70 + 60 = 130",
            "Removing brackets with minus outside: -(a + b) = -a - b  |  -(a - b) = -a + b",
            "Omission convention: 4 * n is written 4n; ab means a * b (numbers always first!)",
        ],
        "tags": [
            "Arithmetic Expressions Class 7", "Omission of Multiplication Sign", "Class 7 Maths Chapter 4 Part 2",
            "Ganita Prakash Class 7", "NCERT Class 7 Maths Chapter 4", "Grouping Terms Class 7",
            "Mind the Mistake Algebra Class 7", "Evaluating Expressions Class 7", "CBSE Class 7 Maths",
            "NCERT Solutions Class 7 Maths", "Class 7 Maths PYQ", "Distributive Law Class 7",
            "BODMAS Algebra Class 7", "Ganita Prakash Chapter 4", "Algebraic Expressions Part 2",
        ],
    },
    {
        "part": 3,
        "title": "Simplification & Like Terms Class 7 | NCERT Ganita Prakash Ch 4 (Part 3) | 3D Flow Machine",
        "topic": "Rectangle Perimeter (2l + 2b), Stationery Sales (18c + 11d), Geometric Area Strips (4v+3v=7v), Like vs Unlike Terms, Chair & Table Rental, Quiz Scores, 5u vs 5+u Machine & Grids (pp. 88-93)",
        "formulas": [
            "Combining like terms: ax + bx = (a + b)x  |  ax - bx = (a - b)x",
            "Distributive law: a(b + c) = ab + ac  |  4(x + y) - y = 4x + 3y",
            "Multiplication vs Addition: 5u != 5 + u everywhere (5u scales, 5+u shifts)",
        ],
        "tags": [
            "Like and Unlike Terms Class 7", "Simplification of Algebraic Expressions", "Class 7 Maths Chapter 4 Part 3",
            "Ganita Prakash Class 7 Ch 4", "NCERT Class 7 Maths Chapter 4", "Rectangle Perimeter Algebra",
            "5u vs 5+u Machine p 92", "Distributive Property Geometry Strips", "CBSE Class 7 Maths",
            "NCERT Solutions Class 7 Maths", "Class 7 Maths PYQ", "Combining Like Terms Class 7",
            "Quiz Scoring Algebra", "Ganita Prakash Chapter 4", "Algebra Simplification Part 3",
        ],
    },
    {
        "part": 4,
        "title": "Figure it Out & Mistake Menders Class 7 | NCERT Ganita Prakash Ch 4 (Part 4) | 3D Visual Grids",
        "topic": "Figure it Out p. 93-94 Q1 Grids (10y+2x-4, 8p+12q+2, 60k-20g), Q2 Simplification (a) to (k), Mind the Mistake pp. 94-95 (Items 1 to 11) & Letter-Term Theorem (pp. 93-95)",
        "formulas": [
            "Standalone letter has coefficient 1: 4a - a = (4 - 1)a = 3a (not 4!)",
            "Repeated addition vs multiplication: x + x = 2x  |  x * x = x^2",
            "Double minus distributes to plus: 5a - (2a - 3) = 5a - 2a + 3 = 3a + 3",
        ],
        "tags": [
            "Figure it Out Class 7 Maths Chapter 4", "Algebra Simplification Exercises", "Class 7 Maths Chapter 4 Part 4",
            "Mind the Mistake Ganita Prakash", "NCERT Class 7 Maths Chapter 4", "Visual Sum Grids Algebra",
            "Distributive Expansion Traps", "Exponent vs Coefficient Algebra", "CBSE Class 7 Maths",
            "NCERT Solutions Class 7 Maths", "Class 7 Maths PYQ", "Algebra Mistake Menders",
            "Number of Letters Theorem", "Ganita Prakash Chapter 4", "Algebra Figure it Out",
        ],
    },
    {
        "part": 5,
        "title": "Formula Detective & Saree Mandalas Class 7 | NCERT Ganita Prakash Ch 4 (Part 5) | 3D Gears",
        "topic": "Formula Detective 3D Gear Machines (2a - b, a + b - 2, ab + 1), Saree Border Mandalas A, B, C (3n, 3n-1, 3n-2), Modulo 3 (99, 122, 148), 2x2 Calendar Proof (2a + 8) & Plus Cross (5a) (pp. 95-101)",
        "formulas": [
            "Formula Detective Green Gear: Output = 2a - b",
            "Saree Border Period-3 formulas: Design C = 3n | Design B = 3n - 1 | Design A = 3n - 2",
            "Calendar 2x2 Square Proof: Diagonals a + (a+8) = (a+1) + (a+7) = 2a + 8",
            "Calendar Plus Cross Proof: (a-7) + (a-1) + a + (a+1) + (a+7) = 5a = 5 * Center",
            "Matchstick Triangles: 3 + 2(y - 1) = 2y + 1 sticks (Step 33 = 67, Step 84 = 169)",
        ],
        "tags": [
            "Formula Detective Class 7 Maths", "Saree Border Patterns Algebra", "Class 7 Maths Chapter 4 Part 5",
            "Calendar Patterns Algebra Proof", "NCERT Class 7 Maths Chapter 4", "Modulo 3 Division Patterns",
            "Calendar Diagonals 2a + 8", "Calendar Plus Cross 5a", "CBSE Class 7 Maths",
            "NCERT Solutions Class 7 Maths", "Class 7 Maths PYQ", "Matchstick Triangles 2y + 1",
            "Ganita Prakash Class 7 Ch 4", "Formula Detective Machine 1 2 3", "Ganita Prakash Chapter 4",
        ],
    },
    {
        "part": 6,
        "title": "All Exercises Q1 to Q15 Solved Class 7 | NCERT Ganita Prakash Ch 4 (Part 6) | Full Chapter Solutions",
        "topic": "End-of-Chapter Q1-Q15: Jowar Roti (30x+20y), Snail in 10 Days (10(u-d)), Cycling Race (105+21z), 4-Way Flow, Train Time (4t+6=22 min), Simplification, Addition, Subtraction, Folded Rope (r+2), Squares (3w+1), Traffic Signal (90,190,343), Step Squares X (4n+1) & 4-Col Grid (4(r-1)+c) (pp. 102-105)",
        "formulas": [
            "Folded rope cut once: Pieces = r + 2 (10 folds = 12 pieces)",
            "Matchstick squares: Sticks = 3w + 1 (10 squares = 31 sticks)",
            "Traffic light 4-beat cycle: Red(4n-3), Green(4n-1), Yellow(2n) | Pos 90=Yellow, 190=Yellow, 343=Green",
            "Expanding X-squares: Squares = 4n + 1 | Vertices = 16n + 4 (Step 50 = 201 sq, 804 ver)",
            "Endless 4-column grid: Cell address = 4(r - 1) + c (124 in (31,4), 147 in (37,3), 201 in (51,1))",
        ],
        "tags": [
            "Class 7 Maths Chapter 4 Exercises Q1 to Q15", "Ganita Prakash Ch 4 Solutions", "Class 7 Maths Chapter 4 Part 6",
            "Folded Rope Cutting Formula", "Matchstick Squares 3w + 1", "Traffic Signal Cycle Algebra",
            "Step Squares X Pattern", "Endless Column Grid Formula", "CBSE Class 7 Maths",
            "NCERT Solutions Class 7 Maths", "Class 7 Maths PYQ", "Expressions Using Letter-Numbers Final",
            "Full Chapter Exercise Solutions", "Ganita Prakash Chapter 4", "Class 7 Maths Complete Revision",
        ],
    },
]


def sanitize_text(txt: str) -> str:
    return (
        txt.replace("<->", "↔")
        .replace("->", "→")
        .replace("<", "less than ")
        .replace(">", "greater than ")
    )


def extract_chapters(slides_meta_path: Path) -> list[str]:
    slides = json.loads(slides_meta_path.read_text(encoding="utf-8"))
    lines = []
    for idx, sl in enumerate(slides):
        t0 = 0 if idx == 0 else int(round(sl.get("t0", 0)))
        mm, ss = divmod(t0, 60)
        title = sanitize_text(sl.get("title", f"Slide {idx + 1}"))
        lines.append(f"{mm:02d}:{ss:02d} {title}")
    return lines


def main():
    yt = get_authenticated_service()
    check_channel(yt)
    gd = get_gdrive_service()
    base_drive_folder = "Teaching Videos/Class 7/Maths/Ganita Prakash/Ch 4 - Expressions Using Letter-Numbers"

    results = []
    for info in PARTS:
        p = info["part"]
        vdir = ROOT / "video_code_projects" / "Class 7" / f"maths7_ch4_part{p}_16x9"
        video_path = vdir / "final.mp4"
        thumb_path = ARTIFACTS / f"ch7_4_part{p}_thumb.jpg"
        assert video_path.exists(), f"Missing video: {video_path}"
        assert thumb_path.exists(), f"Missing thumbnail: {thumb_path}"

        chapters = extract_chapters(vdir / "slides_meta.json")
        desc_parts = [
            f"Class 7 Maths (NCERT Ganita Prakash) | Chapter 4: Expressions Using Letter-Numbers - Part {p} of 6",
            f"Topic: {sanitize_text(info['topic'])}",
            "",
            "Learn every concept with our See → Feel → Solve pedagogy, specular 3D Canvas2D mechanical models, and full step-by-step exam-ready solutions directly from NCERT Ganita Prakash.",
            "",
            "Key Formulas & Rules:",
            *[f"- {sanitize_text(f)}" for f in info["formulas"]],
            "",
            "Video Chapters (Timestamps):",
            *chapters,
            "",
            "#Class7Maths #GanitaPrakash #ExpressionsUsingLetterNumbers #AlgebraClass7 #NCERTMaths #CBSEClass7 #MathsMadeEasy",
        ]
        desc = "\n".join(desc_parts)
        assert "<" not in desc and ">" not in desc, f"Invalid < or > in description for Part {p}!"
        assert len(info["title"]) <= 100, f"Title too long for Part {p}: {len(info['title'])}"

        body = {
            "snippet": {
                "title": info["title"],
                "description": desc,
                "tags": info["tags"][:30],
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
        yt.thumbnails().set(videoId=vid, media_body=MediaFileUpload(str(thumb_path), mimetype="image/jpeg")).execute()
        yt_url = f"https://www.youtube.com/watch?v={vid}"
        print(f"[YOUTUBE] Part {p}: {yt_url}", flush=True)

        remote_video_name = f"Class7_Maths_Ch4_Part{p}_1080p.mp4"
        remote_thumb_name = f"Class7_Maths_Ch4_Part{p}_thumb.jpg"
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

    out_json = ARTIFACTS / "ch7_4_upload_results.json"
    out_json.write_text(json.dumps(results, indent=2), encoding="utf-8")
    print(f"Saved {out_json}", flush=True)


if __name__ == "__main__":
    main()
