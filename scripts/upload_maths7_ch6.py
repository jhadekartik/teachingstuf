#!/usr/bin/env python3
"""Upload Class 7 Maths (Ganita Prakash) Chapter 6 (Number Play) Parts 1-6 to YouTube & Google Drive."""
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
        "title": "Number Play Class 7 Maths | NCERT Ganita Prakash Ch 6 (Part 1) | Height Line-Up Secret & Q1-Q2",
        "topic": "Sec 6.1 Numbers Tell Us Things (Height Line-Up Puzzle), Figure it Out Q1(a-f) & Q2(a-f) (pp. 127-130)",
        "formulas": [
            "Height Line-Up Rule: Each person's number counts how many taller people stand immediately in front",
            "Reconstruct the tallest person first (always calls out 0!), then work down in descending height",
            "Verify every seat count left-to-right so zero inversions are missed"
        ],
        "tags": [
            "Number Play Class 7 Maths", "Class 7 Maths Chapter 6", "Ganita Prakash Class 7 Ch 6",
            "NCERT Class 7 Maths Chapter 6", "Height Line Up Puzzle Class 7", "Numbers Tell Us Things",
            "Figure it Out Class 7 Ch 6", "CBSE Class 7 Maths", "NCERT Solutions Class 7 Maths",
            "Class 7 Maths New Syllabus", "Class 7 Maths PYQ", "Ganita Prakash Chapter 6",
            "Logical Puzzles Class 7", "Exam Ready Maths Class 7", "Step by Step Solutions"
        ],
    },
    {
        "part": 2,
        "title": "Parity Proofs (Even & Odd) Class 7 Maths | Ganita Prakash Ch 6 (Part 2) | Kishor 5-Box & Coins",
        "topic": "Sec 6.2 Picking Parity (Dot-Pair Proofs), Kishor's 5-Box Puzzle (5 Odds = Odd != 30), Coins & 2n / 2n-1 Algebraic Parity (pp. 130-134)",
        "formulas": [
            "Even number = 2n (all dots pair up cleanly) | Odd number = 2n - 1 or 2n + 1 (1 dot left over)",
            "Even + Even = Even | Odd + Odd = Even | Even + Odd = Odd",
            "Sum of an ODD count of odd numbers (like 5 odds) is ALWAYS ODD, so it can NEVER equal 30!"
        ],
        "tags": [
            "Parity Class 7 Maths", "Number Play Class 7 Part 2", "Class 7 Maths Chapter 6",
            "Ganita Prakash Class 7 Ch 6", "Kishor 5 Box Puzzle", "Even and Odd Proofs Class 7",
            "2n and 2n-1 Class 7", "NCERT Class 7 Maths Chapter 6", "CBSE Class 7 Maths",
            "Class 7 Maths PYQ", "Ganita Prakash Chapter 6 Solutions", "Parity Dot Pair Proof",
            "Coin Flip Parity Puzzle", "Class 7 Maths New Syllabus", "Step by Step Maths"
        ],
    },
    {
        "part": 3,
        "title": "3x3 Magic Square Proof Class 7 Maths | NCERT Ganita Prakash Ch 6 (Part 3) | Magic Sum 15 & Centre 5",
        "topic": "Circle-Sum Grids, 3x3 Magic Square (1-9), Proof Why Total = 45, Magic Sum = 15, Centre = 5, and Transformations (+1 & x2) (pp. 134-138)",
        "formulas": [
            "Sum of numbers 1 to 9 = 45, split equally across 3 rows -> Magic Sum = 45 / 3 = 15",
            "Centre Proof: 4 lines pass through centre c -> 4(15) = 45 + 3c -> 3c = 15 -> Centre c = 5 ALWAYS!",
            "Corners must be EVEN (2, 4, 6, 8) and edges ODD (1, 3, 7, 9); adding k adds 3k to Magic Sum"
        ],
        "tags": [
            "3x3 Magic Square Proof Class 7", "Number Play Class 7 Part 3", "Class 7 Maths Chapter 6",
            "Ganita Prakash Class 7 Ch 6", "Magic Sum 15 Proof", "Why Centre is 5 Magic Square",
            "Magic Square Transformations", "NCERT Class 7 Maths Chapter 6", "CBSE Class 7 Maths",
            "Class 7 Maths PYQ", "Ganita Prakash Chapter 6", "Circle Sum Grid Class 7",
            "Maths Puzzles Class 7", "Exam Ready Proofs", "NCERT Solutions Class 7"
        ],
    },
    {
        "part": 4,
        "title": "Chautisa Yantra 4x4 & Lo Shu Magic Square Class 7 Maths | Ganita Prakash Ch 6 (Part 4) | m-Square",
        "topic": "Generalised m-Square (Magic Sum = 3m), Lo Shu Square, Kubera Kolam (Sum = 72), and Khajuraho Chautisa Yantra 4x4 (Magic Sum = 34) (pp. 138-140)",
        "formulas": [
            "Generalised 3x3 Magic Square with centre m ALWAYS has Magic Sum = 3m",
            "Chautisa Yantra (Khajuraho 4x4): Every row, column, diagonal, and 2x2 sub-square sums to 34!",
            "Kubera Kolam 3x3 uses numbers 20 to 28 (centre 24) -> Magic Sum = 3 x 24 = 72"
        ],
        "tags": [
            "Chautisa Yantra 4x4 Class 7", "Lo Shu Magic Square Class 7", "Number Play Class 7 Part 4",
            "Class 7 Maths Chapter 6", "Ganita Prakash Class 7 Ch 6", "Generalised Magic Square 3m",
            "Kubera Kolam Magic Square", "Khajuraho Magic Square 34", "NCERT Class 7 Maths Chapter 6",
            "CBSE Class 7 Maths", "Class 7 Maths PYQ", "Indian Mathematics Heritage",
            "Ganita Prakash Chapter 6", "Magic Squares Class 7", "Step by Step Solutions"
        ],
    },
    {
        "part": 5,
        "title": "Virahanka-Fibonacci Numbers Class 7 Maths | Ganita Prakash Ch 6 (Part 5) | Poetry Beats & Parity",
        "topic": "Sec 6.4 Virahanka-Fibonacci Sequence (1, 2, 3, 5, 8, 13, 21, 34...), Sanskrit Poetry Beats (700 CE), Nature/Daisies & [Odd, Even, Odd] Parity Cycle (pp. 140-143)",
        "formulas": [
            "Virahanka-Fibonacci Rule: Every term is the sum of the two preceding terms (F(n) = F(n-1) + F(n-2))",
            "Sanskrit Poetry Rhythms (short = 1 beat, long = 2 beats): Number of n-beat rhythms = Virahanka number!",
            "Parity Cycle repeats every 3 terms: [Odd, Even, Odd, Odd, Even, Odd, ...]"
        ],
        "tags": [
            "Virahanka Fibonacci Numbers Class 7", "Number Play Class 7 Part 5", "Class 7 Maths Chapter 6",
            "Ganita Prakash Class 7 Ch 6", "Virahanka Numbers 700 CE", "Fibonacci Sequence Class 7",
            "Poetry Beats Maths Class 7", "Fibonacci Parity Pattern", "NCERT Class 7 Maths Chapter 6",
            "CBSE Class 7 Maths", "Class 7 Maths PYQ", "Ganita Prakash Chapter 6",
            "Nature Fibonacci Daisies", "Indian Mathematics Class 7", "Step by Step Maths"
        ],
    },
    {
        "part": 6,
        "title": "Cryptarithms & Figure It Out Q1-Q11 Class 7 Maths | Ganita Prakash Ch 6 (Part 6) | Full Revision",
        "topic": "Sec 6.5 Digits in Disguise (Cryptarithms T+T+T=UT, KP+KP=PRR), End-of-Chapter Figure it Out Q1-Q11 (Light Bulbs, Gauss Sum 5050, Parity & Summary) (pp. 143-145)",
        "formulas": [
            "Cryptarithm Rules: Each letter = unique digit (0-9); leading letter can NEVER be 0",
            "Light Bulb Toggle Rule: Odd number of toggles = ON, Even number of toggles = OFF (77 toggles = ON/OFF based on start!)",
            "Gauss Pairing Trick: 1 + 2 + ... + 100 = 50 pairs x 101 = 5050"
        ],
        "tags": [
            "Cryptarithms Class 7 Maths", "Digits in Disguise Class 7", "Number Play Class 7 Part 6",
            "Class 7 Maths Chapter 6", "Ganita Prakash Class 7 Ch 6", "Figure it Out Q1 to Q11 Ch 6",
            "T+T+T=UT Cryptarithm", "KP+KP=PRR Solution", "NCERT Class 7 Maths Chapter 6",
            "CBSE Class 7 Maths", "Class 7 Maths PYQ", "Gauss Sum 1 to 100",
            "Ganita Prakash Chapter 6 Summary", "Full Chapter Revision Class 7", "Exam Ready Solutions"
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
    base_drive_folder = "Teaching Videos/Class 7/Maths/Ganita Prakash/Ch 6 - Number Play"

    results = []
    for info in PARTS:
        p = info["part"]
        vdir = ROOT / "video_code_projects" / "Class 7" / f"maths7_ch6_part{p}_16x9"
        video_path = vdir / "final.mp4"
        thumb_path = ARTIFACTS / f"ch7_6_part{p}_thumb.jpg"
        assert video_path.exists(), f"Missing video: {video_path}"
        assert thumb_path.exists(), f"Missing thumbnail: {thumb_path}"

        chapters = extract_chapters(vdir / "slides_meta.json")
        desc_parts = [
            f"Class 7 Maths (NCERT Ganita Prakash) | Chapter 6: Number Play - Part {p} of 6",
            f"Topic: {sanitize_text(info['topic'])}",
            "",
            "Learn every concept with our See → Feel → Solve pedagogy, custom 3D animations, and full step-by-step exam-ready solutions directly from NCERT Ganita Prakash.",
            "",
            "★ CHAPTER TIMESTAMPS / SLIDES:",
            *chapters,
            "",
            "★ KEY FORMULAS & RULES IN THIS PART:",
            *[f"• {sanitize_text(f)}" for f in info.get("formulas", [])],
            "",
            "#Class7Maths #GanitaPrakash #NumberPlay #MagicSquare #VirahankaFibonacci #NCERTMaths #CBSEClass7",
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

        remote_video_name = f"Class7_Maths_Ch6_Part{p}_1080p.mp4"
        remote_thumb_name = f"Class7_Maths_Ch6_Part{p}_thumb.jpg"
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

    out_json = ARTIFACTS / "ch7_6_upload_results.json"
    out_json.write_text(json.dumps(results, indent=2), encoding="utf-8")
    print(f"Saved {out_json}", flush=True)


if __name__ == "__main__":
    main()
