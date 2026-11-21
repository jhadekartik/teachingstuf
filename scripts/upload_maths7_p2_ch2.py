#!/usr/bin/env python3
"""Upload Class 7 Maths (Ganita Prakash Part-II) Chapter 2 (Operations with Integers) Parts 1-6 to YouTube & Google Drive."""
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
        "title": "Operations with Integers Class 7 Maths | Ganita Prakash Part 2 Ch 2 (Part 1) | Carrom & Tokens",
        "topic": "Sec 2.1 Rakesh's Number Puzzle, Figure it Out p.25 Q(a)-(f), Carrom Coin Integers (P = a + b), p.26-27 Q1, Q2, Try This 1-3, Token Model (+7)-(+18) Zero Pairs & Math Talk (pp. 24-28)",
        "formulas": [
            "Carrom Coin Final Position: P = a + b (Rightward = +ve, Leftward = -ve)",
            "Subtraction Rule: Subtracting an integer = Adding its Additive Inverse: a - b = a + (-b)",
            "Sum & Difference Trick: 2 x First = Sum + Difference"
        ],
        "tags": [
            "Operations with Integers Class 7", "Ganita Prakash Part 2 Ch 2", "Class 7 Maths Part 2 Chapter 2",
            "Carrom Coin Integers Class 7", "Token Model Zero Pairs Class 7", "Rakesh Puzzle Class 7 Maths",
            "Figure it Out p 25 Class 7", "Additive Inverse Class 7", "NCERT Class 7 Maths New Book",
            "CBSE Class 7 Maths", "Class 7 Maths PYQ", "Operations with Integers Part 1",
            "Ganita Prakash Class 7", "NCERT Solutions Class 7", "Step by Step Maths"
        ],
    },
    {
        "part": 2,
        "title": "Multiplication of Integers & Token Bag Model Class 7 Maths | Ganita Prakash Part 2 Ch 2 (Part 2)",
        "topic": "Sec 2.2 Empty Bag Token Model (4x(-2), (-4)x2, (-4)x(-2) = +8), Figure it Out p.31 Q1(a-d), Q2(a-c), Q3 Math Talk, Patterns in Multiplication & Times-3 Table (pp. 29-34)",
        "formulas": [
            "Same Signs -> POSITIVE: (+) x (+) = (+) and (-) x (-) = (+)",
            "Opposite Signs -> NEGATIVE: (+) x (-) = (-) and (-) x (+) = (-)",
            "Empty Bag Rule: Positive multiplier = PLACE tokens; Negative multiplier = REMOVE from zero pairs"
        ],
        "tags": [
            "Multiplication of Integers Class 7", "Negative Times Negative Positive", "Empty Bag Token Model",
            "Operations with Integers Part 2", "Class 7 Maths Part 2 Chapter 2", "Ganita Prakash Part 2 Ch 2",
            "Figure it Out p 31 Class 7", "Patterns in Integer Multiplication", "Times 3 Table Integers",
            "NCERT Class 7 Maths New Book", "CBSE Class 7 Maths", "Class 7 Maths PYQ",
            "Integer Sign Rules", "Ganita Prakash Solutions", "Exam Ready Maths"
        ],
    },
    {
        "part": 3,
        "title": "Brahmagupta Rules, Elevator Shaft & Live Magic Grid Class 7 Maths | Ganita Prakash Part 2 Ch 2 (Part 3)",
        "topic": "Identity 1xa=a & (-1)xa=-a, Commutativity (a x b = b x a), Brahmagupta's Rules (628 CE), Ex 1 (Mala 50 MCQs), Ex 2 (Mining Shaft Elevator), and Magic Grid Live Round 1-4 Cutting (pp. 34-38)",
        "formulas": [
            "Multiplicative Identity: 1 x a = a  |  Additive Inverse via -1: (-1) x a = -a",
            "Commutative Property: a x b = b x a for all integers",
            "Magic Grid Secret: Every pick takes 1 cell per row & column -> Product = (-6) x 14 x 20 x 18 = -30,240"
        ],
        "tags": [
            "Magic Grid of Integers Class 7", "Brahmagupta Rules Integers 628 CE", "Mining Shaft Elevator Example 2",
            "Mala 50 MCQ Example 1 Class 7", "Operations with Integers Part 3", "Class 7 Maths Part 2 Chapter 2",
            "Ganita Prakash Part 2 Ch 2", "Commutative Property Integers", "NCERT Class 7 Maths New Book",
            "CBSE Class 7 Maths", "Class 7 Maths PYQ", "Fortune and Debt Brahmagupta",
            "Ganita Prakash Class 7", "Step by Step Solutions", "Exam Ready Maths"
        ],
    },
    {
        "part": 4,
        "title": "Division of Integers, Distributivity & Pattern Machines Class 7 Maths | Ganita Prakash Part 2 Ch 2 (Part 4)",
        "topic": "Division of Integers & Sign Rules, Figure it Out p.39 Q1-Q4 (Freezing Room, Cement Profit/Loss, Fill in Blanks), Associativity, Many (-1)s, Distributive Token Grid & Pattern Machines 1-2 (pp. 38-42)",
        "formulas": [
            "Division Sign Rules: Same signs -> (+), Opposite signs -> (-) (divisor ≠ 0)",
            "Associative Law: a x (b x c) = (a x b) x c  |  Even negatives -> (+), Odd negatives -> (-)",
            "Distributive Law: a x (b + c) = (a x b) + (a x c)"
        ],
        "tags": [
            "Division of Integers Class 7", "Distributive Property Integers Class 7", "Pattern Machine 1 and 2 Class 7",
            "Cement Company Question p 39", "Freezing Room Temperature Class 7", "Operations with Integers Part 4",
            "Class 7 Maths Part 2 Chapter 2", "Ganita Prakash Part 2 Ch 2", "Figure it Out p 39 Class 7",
            "Associative Property Integers", "NCERT Class 7 Maths New Book", "CBSE Class 7 Maths",
            "Class 7 Maths PYQ", "Ganita Prakash Solutions", "Step by Step Maths"
        ],
    },
    {
        "part": 5,
        "title": "Collatz Conjecture, Anita & Anil Test Marks (p.42-43 Q1-Q9) Class 7 Maths | Ganita Prakash Part 2 Ch 2 (Part 5)",
        "topic": "Figure it Out pp. 42-43 Q1-Q4, Q5 Modified Integer Collatz Conjecture (-7, -21, -6), Q6(a-b) Anita & Anil Test Marks (+4/-2), Q7 Machine 3 (a - bc), Q8 Temp Drop & Q9 Consecutive Numbers (pp. 42-43)",
        "formulas": [
            "Collatz Integer Rule: Even n -> n/2  |  Odd n -> -3n + 1",
            "Test Score Formula: Incorrect Answers = (Total Score - Marks from Correct) ÷ (Penalty per wrong)",
            "Machine 3 Rule: Output = a - (b x c)"
        ],
        "tags": [
            "Figure it Out p 42 p 43 Class 7", "Modified Collatz Conjecture Class 7", "Anita Anil Test Marks Class 7",
            "Pattern Machine 3 Class 7", "Operations with Integers Part 5", "Class 7 Maths Part 2 Chapter 2",
            "Ganita Prakash Part 2 Ch 2", "Consecutive Integers Product -6 120", "NCERT Class 7 Maths New Book",
            "CBSE Class 7 Maths", "Class 7 Maths PYQ", "Negative Marking Word Problems",
            "Ganita Prakash Class 7", "Exam Ready Maths", "Step by Step Maths"
        ],
    },
    {
        "part": 6,
        "title": "Alien Pibs Coins, p.44 Q10-Q16, 3 Exam PYQs & Terhuchu Class 7 Maths | Ganita Prakash Part 2 Ch 2 (Part 6)",
        "topic": "p.43-44 Q10 Alien Pibs Coins (+13 & -9), Q11-Q14 Distributive Shortcuts, Q15 Max (+60) & Min (-60), Q16 Blanks, 3 Classic CBSE/KV PYQs, Chapter Summary & Terhuchu Board Game (pp. 43-46)",
        "formulas": [
            "Alien Pibs: 7(+13) + 10(-9) = +1 -> ANY integer can be formed (including 1568!)",
            "Q15 Symmetry: Max = ((-2)-(3+5)) x (-6) = +60  |  Min = ((3-(-2))+5) x (-6) = -60",
            "PYQ Distributive: 53 x (-9) - (-109) x 53 = 53 x (-9 + 109) = 5,300"
        ],
        "tags": [
            "Alien Pibs Coins Class 7", "Figure it Out p 44 Class 7", "Terhuchu Game Assam Nagaland Class 7",
            "Operations with Integers Part 6", "Class 7 Maths Part 2 Chapter 2", "Ganita Prakash Part 2 Ch 2",
            "Operations with Integers PYQs", "Distributive Property PYQ Class 7", "Mine Shaft PYQ Class 7",
            "NCERT Class 7 Maths New Book", "CBSE Class 7 Maths", "Class 7 Maths PYQ",
            "Operations with Integers Summary", "Ganita Prakash Class 7", "Full Chapter Revision"
        ],
    },
]


def sanitize_text(s: str) -> str:
    return (
        s.replace("<->", "↔")
        .replace("->", "→")
        .replace("<=", "≤")
        .replace(">=", "≥")
        .replace("<", "less than ")
        .replace(">", "greater than ")
    )


def extract_chapters(meta_path: Path):
    slides = json.loads(meta_path.read_text(encoding="utf-8"))
    lines = []
    for idx, sl in enumerate(slides):
        sec = int(round(sl["t0"]))
        mm, ss = divmod(sec, 60)
        title = sanitize_text(sl.get("title", f"Slide {idx + 1}")).replace("★", "").strip()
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
    base_drive_folder = "Teaching Videos/Class 7/Maths/Ganita Prakash Part 2/Ch 2 - Operations with Integers"

    results = []
    for info in PARTS:
        p = info["part"]
        vdir = ROOT / "video_code_projects" / "Class 7" / f"maths7_p2_ch2_part{p}_16x9"
        video_path = vdir / "final.mp4"
        thumb_path = ARTIFACTS / f"ch7_p2_2_part{p}_thumb.jpg"
        assert video_path.exists(), f"Missing video: {video_path}"
        assert thumb_path.exists(), f"Missing thumbnail: {thumb_path}"

        chapters = extract_chapters(vdir / "slides_meta.json")
        desc_parts = [
            f"Class 7 Maths (NCERT Ganita Prakash Part-II) | Chapter 2: Operations with Integers - Part {p} of 6",
            f"Topic: {sanitize_text(info['topic'])}",
            "",
            "Learn every concept with our See → Feel → Solve pedagogy, Manim-style 3D Carrom Coins, Zero-Pair Token Bags, Live Magic Grid Cutting, and full step-by-step exam-ready solutions from NCERT Ganita Prakash Part-II.",
            "",
            "CHAPTER TIMESTAMPS / SLIDES:",
            *chapters,
            "",
            "KEY FORMULAS & RULES IN THIS PART:",
            *[f"- {sanitize_text(f)}" for f in info.get("formulas", [])],
            "",
            "#Class7Maths #GanitaPrakash #OperationsWithIntegers #IntegersClass7 #NCERTMaths #CBSEClass7",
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
            remote_video_name = f"Class7_Maths_Part2_Ch2_Part{p}_1080p.mp4"
            remote_thumb_name = f"Class7_Maths_Part2_Ch2_Part{p}_thumb.jpg"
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

    out_json = ARTIFACTS / "ch7_p2_2_upload_results.json"
    out_json.write_text(json.dumps(results, indent=2), encoding="utf-8")
    print(f"Saved {out_json}", flush=True)


if __name__ == "__main__":
    main()
