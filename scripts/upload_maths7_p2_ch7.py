#!/usr/bin/env python3
"""Upload Class 7 Maths (Ganita Prakash Part-II) Chapter 7 (Finding the Unknown) Parts 1-6 to YouTube & Google Drive."""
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
        "title": "Balance & Hanging Mobiles (Fig. 7.1–7.8) Class 7 Maths | Ganita Prakash Ch 7 (Part 1)",
        "topic": "Sec 7.1 Finding the Unknown: Balanced Hanging Mobiles (Fig. 7.1 Leaves & Flowers, Fig. 7.2 Starfish & Fish, Fig. 7.3 Book & Jars, Fig. 7.4 Sun, Cloud & Bolts, Fig. 7.5 Crowns & Octagons) & Two-Pan Weighing Scales (Fig. 7.6 Bread & Eggs, Fig. 7.7 Stars & Targets, Fig. 7.8 Apples, Orange & Bananas) + Part 1 Recap (pp. 164-165)",
        "formulas": [
            "Balanced Hanging Mobile: Left Arm Total = Right Arm Total = Top Weight / 2",
            "Two-Pan Scale Equality: Left Pan Total = Right Pan Total (LHS = RHS)",
            "Cancel Equal Shapes: Removing identical items from both sides preserves balance"
        ],
        "tags": [
            "Finding the Unknown Class 7 Maths", "Class 7 Maths Part 2 Chapter 7", "Ganita Prakash Part 2 Ch 7",
            "Balance and Mobiles Class 7", "Fig 7.1 to 7.8 Ganita Prakash", "Pan Balance Puzzles Class 7",
            "Linear Equations Introduction Class 7", "NCERT Class 7 Maths New Book", "CBSE Class 7 Maths",
            "Class 7 Maths PYQ", "Finding the Unknown Part 1", "Ganita Prakash Class 7",
            "NCERT Solutions Class 7", "Algebra Basics Class 7", "Step by Step Maths"
        ],
    },
    {
        "part": 2,
        "title": "Linear Equations, Sack Scales & Matchsticks (p. 172) Class 7 Maths | Ganita Prakash Ch 7 (Part 2)",
        "topic": "What is a Linear Equation (LHS = RHS & 4 Balance Moves), Rice Sack Scales (Fig. 7.9-7.12, Examples 1-4), Matchstick Triangle Chains (Example 5: 2n+1=99, Example 6: 200 Sticks Impossible), p. 172 Figure it Out Q1(a)-(e) & Q2 (x+4=x+5 No Solution) + Part 2 Recap (pp. 166-172)",
        "formulas": [
            "Balance Principle: Add, subtract, multiply, or divide BOTH sides by the same non-zero number",
            "Matchstick Triangles: n triangles need 2n + 1 sticks (always odd, so 200 is impossible!)",
            "No Solution Case: If variables cancel leaving a false statement like 4 = 5, no solution exists"
        ],
        "tags": [
            "Simple Equations Class 7 Maths", "LHS equals RHS Class 7", "Matchstick Pattern Algebra Class 7",
            "Figure it Out p 172 Class 7", "Finding the Unknown Part 2", "Class 7 Maths Part 2 Chapter 7",
            "Ganita Prakash Part 2 Ch 7", "Sack Balance Equations", "No Solution Equation Class 7",
            "NCERT Class 7 Maths New Book", "CBSE Class 7 Maths", "Class 7 Maths PYQ",
            "Ganita Prakash Solutions", "Exam Ready Maths", "Step by Step Maths"
        ],
    },
    {
        "part": 3,
        "title": "Word Problems & Transposition Shortcut (p. 181 Q1-Q2e) Class 7 Maths | Ganita Prakash Ch 7 (Part 3)",
        "topic": "Sec 7.2 Setting Up Equations from Word Stories, Examples 7-13 (Triangle Sequence, Raghav's Rs 500 Party Budget, Madhu & Sujatha Savings Tie, Number Puzzle, Garden Perimeter, Two Numbers Sum=60, Decimal Equation), Transposition Shortcut (+ to -, * to /), Brackets (Ex 14-15), and p. 181 Figure it Out Q1 & Q2(a)-(e) (pp. 172-181)",
        "formulas": [
            "Transposition Rule: Crossing '=' flips operation (+ <-> -, * <-> /)",
            "Distributive Property: a(b + c) = ab + ac (multiply EVERY term inside brackets!)",
            "Word Problem Steps: Let unknown = x -> Form LHS = RHS -> Solve -> Check with units"
        ],
        "tags": [
            "Transposition Method Class 7 Maths", "Algebra Word Problems Class 7", "Finding the Unknown Part 3",
            "Figure it Out p 181 Class 7", "Class 7 Maths Part 2 Chapter 7", "Ganita Prakash Part 2 Ch 7",
            "Solving Linear Equations Class 7", "Brackets in Equations Class 7", "NCERT Class 7 Maths New Book",
            "CBSE Class 7 Maths", "Class 7 Maths PYQ", "Ganita Prakash Solutions",
            "Word Problems Made Easy", "Exam Ready Maths", "Step by Step Maths"
        ],
    },
    {
        "part": 4,
        "title": "p. 181 Q2(f)-Q6 & Mind the Mistake (Cards 1-9) Class 7 Maths | Ganita Prakash Ch 7 (Part 4)",
        "topic": "p. 181 Figure it Out Q2(f)-(g), Q3 (3-Digit Number 258), Q4 (Brick Weight 2 kg), Q5 (Quarter + 9 = Number), Q6(a)-(e) (4k+1=13), and Sec 7.3 Mind the Mistake, Mend the Mistake (All 9 Error Analysis Cards 1-9) (pp. 181-182)",
        "formulas": [
            "5 Deadly Traps: (1) Sign flip error, (2) Partial division, (3) Bracket sign/term skip, (4) Unlike terms, (5) Flipped final ratio",
            "Direct Expression Trick: Given 4k + 1 = 13 -> 8k + 2 = 2(4k + 1) = 26 without solving for k!",
            "Always Verify: Plug your final answer into BOTH LHS and RHS to catch errors"
        ],
        "tags": [
            "Mind the Mistake Mend the Mistake Class 7", "Algebra Common Mistakes Class 7", "Figure it Out p 181 Q3 Q4 Q5 Q6",
            "Finding the Unknown Part 4", "Class 7 Maths Part 2 Chapter 7", "Ganita Prakash Part 2 Ch 7",
            "Brick Weight Puzzle Class 7", "3 Digit Number Algebra Puzzle", "NCERT Class 7 Maths New Book",
            "CBSE Class 7 Maths", "Class 7 Maths PYQ", "Ganita Prakash Solutions",
            "Error Analysis Maths", "Exam Ready Maths", "Step by Step Maths"
        ],
    },
    {
        "part": 5,
        "title": "Bijaganita History, Function Machines & p. 185-187 Q1-Q10 Class 7 | Ganita Prakash Ch 7 (Part 5)",
        "topic": "Sec 7.4 A Pinch of History (Bijaganita, Brahmagupta 628 CE, Al-Khwarizmi Al-Jabr 825 CE, ya & ru notation), Example 16 (Bhaskaracharya's Horses 1150 CE), Brahmagupta's General Formula x = (D-B)/(A-C), and End-of-Chapter Figure it Out pp. 185-187 Q1(a)-(c), Q2 (Ranju's Notes), Q3 (Black Blobs), Q4(a)-(b) & Q5(i)-(ii) (Machines), Q6 (Taxi), Q7, Q8 (Window Grill), Q9 (Juice & Shake), Q10 (pp. 182-187)",
        "formulas": [
            "Brahmagupta's Formula (628 CE): For Ax + B = Cx + D, x = (D - B) / (A - C)",
            "Reverse Function Machine: Undo operations in exact reverse order with inverse operations",
            "Window Grill (Q8): Top/Bottom (3+3) + 4 Rods (4*2) + 5 Gaps (5g) = 34 cm -> g = 4 cm"
        ],
        "tags": [
            "Bijaganita History Class 7 Maths", "Brahmagupta Formula Class 7", "Bhaskaracharya Horse Problem",
            "Function Machines Class 7 Maths", "Window Grill Problem Class 7", "Figure it Out p 185 p 186 p 187",
            "Finding the Unknown Part 5", "Class 7 Maths Part 2 Chapter 7", "Ganita Prakash Part 2 Ch 7",
            "NCERT Class 7 Maths New Book", "CBSE Class 7 Maths", "Class 7 Maths PYQ",
            "Ganita Prakash Solutions", "Exam Ready Maths", "Step by Step Maths"
        ],
    },
    {
        "part": 6,
        "title": "Q11-Q20, Equation Maze, Magic Trick & CBSE PYQ Class 7 Maths | Ganita Prakash Ch 7 (Part 6)",
        "topic": "End-of-Chapter pp. 187-190 Q11(a)-(c), Q12(i)-(ii) (Triangle Angles), Q13, Q14 (Bakhshali Manuscript 300 CE), Q15 (Giraffe 5m), Q16 (Stick Patterns 3n+3 & 6n+1), Q17, Q18(a)-(h), Q19 (Equation Maze), Q20 (28 Heads & 80 Feet), p. 190 Magic Trick Proof, Classic CBSE PYQ (Fractional Equation), and Chapter 7 Full Summary (pp. 187-190)",
        "formulas": [
            "Angle Sum Property: Sum of 3 interior angles of any triangle = 180°",
            "Bakhshali Manuscript (300 CE): x + 2x + 6x + 24x = 132 -> 33x = 132 -> x = 4",
            "Magic Trick Proof: ((2x + 10)/2) - x + 3 = (x + 5) - x + 3 = 8 ALWAYS!"
        ],
        "tags": [
            "Finding the Unknown Part 6", "Bakhshali Manuscript Class 7", "Equation Maze Class 7 Maths",
            "Donkeys and Children 28 Heads 80 Feet", "Number Magic Trick Algebra Proof", "Class 7 Maths Ch 7 PYQ",
            "Figure it Out p 188 p 189 Class 7", "Class 7 Maths Part 2 Chapter 7", "Ganita Prakash Part 2 Ch 7",
            "NCERT Class 7 Maths New Book", "CBSE Class 7 Maths", "Ganita Prakash Solutions",
            "Chapter 7 Full Summary", "Exam Ready Maths", "Step by Step Maths"
        ],
    },
]


def sanitize_text(s: str) -> str:
    return (
        s.replace("<->", " to/from ")
         .replace("->", " to ")
         .replace("<=", " less than or equal to ")
         .replace(">=", " greater than or equal to ")
         .replace("<", " less than ")
         .replace(">", " greater than ")
    )


def fmt_ts(sec: float) -> str:
    m = int(sec // 60)
    s = int(sec % 60)
    return f"{m:02d}:{s:02d}"


def extract_chapters(meta_path: Path) -> list[str]:
    slides = json.loads(meta_path.read_text(encoding="utf-8"))
    lines = []
    for sl in slides:
        lines.append(f"{fmt_ts(sl['t0'])} {sanitize_text(sl['title'])}")
    return lines


def main():
    yt = get_authenticated_service()
    check_channel(yt)
    try:
        gd = get_gdrive_service()
    except Exception as ge:
        print(f"[WARN] GDrive skipped: {ge}", flush=True)
        gd = None

    results = []
    for info in PARTS:
        p = info["part"]
        vdir = ROOT / "video_code_projects" / "Class 7" / f"maths7_p2_ch7_part{p}_16x9"
        video_path = vdir / "final.mp4"
        thumb_path = ARTIFACTS / f"ch7_p2_7_part{p}_thumb.jpg"
        assert video_path.exists(), f"Missing video: {video_path}"
        assert thumb_path.exists(), f"Missing thumbnail: {thumb_path}"

        chapters = extract_chapters(vdir / "slides_meta.json")
        desc_parts = [
            f"Class 7 Maths (NCERT Ganita Prakash Part-II) | Chapter 7: Finding the Unknown - Part {p} of 6",
            f"Topic: {sanitize_text(info['topic'])}",
            "",
            "Learn every concept with our See, Feel, Solve pedagogy, Manim-style 3D Hanging Mobiles, Weighing Scales, Number-Line Jumps, Sub-Zero Thermometers, Function Machines, Mistake Detectors, Ancient Bijaganita, Classic CBSE PYQs, and full step-by-step exam-ready solutions from NCERT Ganita Prakash Part-II.",
            "",
            "CHAPTER TIMESTAMPS / SLIDES:",
            *chapters,
            "",
            "KEY FORMULAS & RULES IN THIS PART:",
            *[f"- {sanitize_text(f)}" for f in info.get("formulas", [])],
            "",
            "#Class7Maths #GanitaPrakash #FindingTheUnknown #LinearEquations #NCERTMaths #CBSEClass7",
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
            remote_video_name = f"Class7_Maths_Part2_Ch7_Part{p}_1080p.mp4"
            remote_thumb_name = f"Class7_Maths_Part2_Ch7_Part{p}_thumb.jpg"
            gd_res = gdrive_upload_file(gd, video_path, "Class 7 Maths Part 2 Ch 7", make_public=False, remote_name=remote_video_name)
            gd_thumb = gdrive_upload_file(gd, thumb_path, "Class 7 Maths Part 2 Ch 7", make_public=False, remote_name=remote_thumb_name)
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

    out_json = ARTIFACTS / "ch7_p2_7_upload_results.json"
    out_json.write_text(json.dumps(results, indent=2), encoding="utf-8")
    print(f"Saved {out_json}", flush=True)


if __name__ == "__main__":
    main()
