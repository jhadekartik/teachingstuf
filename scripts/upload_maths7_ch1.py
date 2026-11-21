#!/usr/bin/env python3
"""Upload Class 7 Maths (Ganita Prakash) Chapter 1 Parts 1-6 to YouTube (SEO-optimized) & Google Drive."""
import json
import re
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
        "title": "Large Numbers Around Us Class 7 Maths | NCERT Ganita Prakash Ch 1 (Part 1) | 1 Lakh & 3D Heights",
        "topic": "1 Lakh Rice Varieties, +1 Digit Ladder & Winding Path, Chintamani Population & 3D Heights (pp. 1-3)",
        "formulas": [
            "Days in y years (no leap years) = 365 x y",
            "1 Lakh = 1,00,000 (smallest 6-digit number = 99,999 + 1)",
            "Somu's Building = 40 m | Statue of Unity = 180 m | Kunchikal Waterfall = 450 m",
        ],
        "tags": [
            "Large Numbers Around Us Class 7", "Class 7 Maths Chapter 1", "Ganita Prakash Class 7",
            "NCERT Class 7 Maths Chapter 1", "One Lakh Class 7 Maths", "Somu Building Statue of Unity Maths",
            "Kunchikal Waterfall Maths Class 7", "Chintamani Population Class 7", "CBSE Class 7 Maths",
            "Ganita Prakash Chapter 1 Solutions", "NCERT Solutions Class 7 Maths", "Class 7 Maths New Syllabus",
            "Class 7 Maths PYQ", "Large Numbers Class 7", "Maths Made Easy Class 7",
        ],
    },
    {
        "part": 2,
        "title": "Indian vs American Number System Class 7 Maths | NCERT Ganita Prakash Ch 1 (Part 2) | PYQs",
        "topic": "Is 1 Lakh Big? (Stick Debate), 3-2-2-2 Comma Rule, Indian vs American System & Conversions (pp. 4-5, 8-9)",
        "formulas": [
            "Indian Commas: 3-2-2-2 (Right to Left) | American Commas: 3-3-3-3",
            "1 Lakh = 100 Thousand (5 zeros) | 10 Lakhs = 1 Million (6 zeros)",
            "1 Crore = 10 Million (7 zeros) | 1 Arab = 100 Crore = 1 Billion (9 zeros)",
        ],
        "tags": [
            "Indian vs American Number System Class 7", "Large Numbers Around Us Class 7",
            "Class 7 Maths Chapter 1 Part 2", "Ganita Prakash Class 7", "NCERT Class 7 Maths",
            "3-2-2-2 Comma Rule", "Lakh Crore Million Billion Conversion", "Figure it Out Class 7 Ch 1",
            "CBSE Class 7 Maths", "NCERT Solutions Class 7 Maths", "Class 7 Maths PYQ",
            "Place Value System Class 7", "Ganita Prakash Chapter 1", "Class 7 Maths New Book",
        ],
    },
    {
        "part": 3,
        "title": "Land of Tens Class 7 Maths | NCERT Ganita Prakash Ch 1 (Part 3) | Chitti & Sippy Calculators",
        "topic": "Thoughtful Thousands (+1000), Tedious Tens (+10), Handy Hundreds (+100), Creative Chitti & Systematic Sippy (pp. 5-7)",
        "formulas": [
            "Presses of +1000 = Number / 1000 | +100 = Number / 100 | +10 = Number / 10",
            "Systematic Sippy Minimum Clicks = Sum of Digits in Base-10 Expanded Form",
            "1 press of +100 = 10 presses of +10",
        ],
        "tags": [
            "Land of Tens Class 7 Maths", "Creative Chitti Systematic Sippy", "Large Numbers Around Us Class 7",
            "Class 7 Maths Chapter 1 Part 3", "Ganita Prakash Class 7", "NCERT Class 7 Maths",
            "Thoughtful Thousands Tedious Tens", "Handy Hundreds Class 7", "Minimum Button Clicks Maths",
            "CBSE Class 7 Maths", "NCERT Solutions Class 7 Maths", "Class 7 Maths PYQ",
            "Ganita Prakash Chapter 1", "Class 7 Maths New Syllabus",
        ],
    },
    {
        "part": 4,
        "title": "Nearest Neighbours & City Populations Class 7 | NCERT Ganita Prakash Ch 1 (Part 4) | Rounding",
        "topic": "Exact vs Approximate, 5 Nearest Neighbours, 5 Crore Puzzle & 20 Indian City Populations (pp. 9-13)",
        "formulas": [
            "Nearest Neighbour: check next right digit (less than 5 down, 5 or more up)",
            "Round UP for food/seats; Round DOWN for time to bus; EXACT for banks/phones",
            "All 5 neighbours = 5,00,00,000 for 4,99,99,500 to 5,00,00,499",
        ],
        "tags": [
            "Nearest Neighbours Class 7 Maths", "Rounding Off Large Numbers Class 7",
            "Populations of Cities Class 7 Maths", "Large Numbers Around Us Class 7",
            "Class 7 Maths Chapter 1 Part 4", "Ganita Prakash Class 7", "NCERT Class 7 Maths",
            "Exact and Approximate Values Class 7", "CBSE Class 7 Maths", "NCERT Solutions Class 7 Maths",
            "Class 7 Maths PYQ", "Ganita Prakash Chapter 1", "Class 7 Maths New Book",
        ],
    },
    {
        "part": 5,
        "title": "Patterns in Products & Digit Bounds Class 7 | NCERT Ganita Prakash Ch 1 (Part 5) | Shortcuts",
        "topic": "Multiplication Shortcuts (x5, x25, x125), Growing Pattern Boxes & Roxie's Digit-Count Bounds (pp. 13-15)",
        "formulas": [
            "x 5 = /2 x 10 | x 25 = /4 x 100 | x 125 = /8 x 1000",
            "m-digit x n-digit product ALWAYS has (m + n - 1) or (m + n) digits",
            "Palindromic 11s: 1111 x 1111 = 12,34,321",
        ],
        "tags": [
            "Patterns in Products Class 7 Maths", "Multiplication Shortcuts Class 7",
            "Roxie Digit Bounds Class 7", "Large Numbers Around Us Class 7",
            "Class 7 Maths Chapter 1 Part 5", "Ganita Prakash Class 7", "NCERT Class 7 Maths",
            "How Long is the Product Class 7", "CBSE Class 7 Maths", "NCERT Solutions Class 7 Maths",
            "Class 7 Maths PYQ", "Ganita Prakash Chapter 1", "Vedic Maths Shortcuts Class 7",
        ],
    },
    {
        "part": 6,
        "title": "Fascinating Facts, 1,80,000 Coins & Toothpick Digits | Class 7 Maths Ch 1 (Part 6) | Full End",
        "topic": "Fascinating Facts, Did You Ever Wonder, Final Figure it Out Q1-Q14, Toothpick Digits & Summary (pp. 16-23)",
        "formulas": [
            "180 m Statue of Unity = 1,80,000 mm = 1,80,000 coins (1 mm thick)",
            "1 day = 1,440 minutes = 86,400 seconds",
            "7-Segment Sticks: 0:6, 1:2, 2:5, 3:5, 4:4, 5:5, 6:6, 7:3, 8:7, 9:6",
        ],
        "tags": [
            "Toothpick Digits Class 7 Maths", "Statue of Unity Coins Class 7 Maths",
            "Fascinating Facts Large Numbers Class 7", "Did You Ever Wonder Class 7",
            "Large Numbers Around Us Class 7", "Class 7 Maths Chapter 1 Part 6",
            "Ganita Prakash Class 7", "NCERT Class 7 Maths", "CBSE Class 7 Maths",
            "NCERT Solutions Class 7 Maths", "Class 7 Maths PYQ", "Ganita Prakash Chapter 1 Summary",
        ],
    },
]


def extract_chapters(story_js: Path) -> list[str]:
    text = story_js.read_text(encoding="utf-8")
    m = re.search(r"const SLIDES\s*=\s*(\[.*?\]);\s*\n", text, re.S)
    if not m:
        return []
    slides = json.loads(m.group(1))
    lines = []
    for idx, sl in enumerate(slides):
        t0 = 0 if idx == 0 else int(round(sl.get("t0", 0)))
        mm, ss = divmod(t0, 60)
        title = sl.get("title", f"Slide {idx+1}").replace("<", "").replace(">", "")
        lines.append(f"{mm:02d}:{ss:02d} {title}")
    return lines


def main():
    yt = get_authenticated_service()
    check_channel(yt)
    gd = get_gdrive_service()
    base_drive_folder = "Teaching Videos/Class 7/Maths/Ganita Prakash/Ch 1 - Large Numbers Around Us/Long_1080p"

    results = []
    for info in PARTS:
        p = info["part"]
        vdir = ROOT / "videos" / f"maths7_ch1_part{p}_16x9"
        video_path = vdir / "final.mp4"
        thumb_path = ARTIFACTS / f"ch7_1_part{p}_thumb.jpg"
        chapters = extract_chapters(vdir / "story.js")

        desc_parts = [
            f"Class 7 Maths (NCERT Ganita Prakash) | Chapter 1: Large Numbers Around Us - Part {p} of 6",
            f"Topic: {info['topic']}",
            "",
            "Learn every concept with our See -> Feel -> Solve method, animated 3D visuals, stick-figure stories, and full step-by-step exam-ready solutions directly from NCERT Ganita Prakash.",
            "",
            "Key Formulas & Rules:",
            *[f"- {f}" for f in info["formulas"]],
            "",
            "Video Chapters (Timestamps):",
            *chapters,
            "",
            "#Class7Maths #GanitaPrakash #LargeNumbersAroundUs #NCERTMaths #CBSEClass7 #MathsMadeEasy",
        ]
        desc = "\n".join(desc_parts)
        desc = desc.replace("->", "→")
        assert "<" not in desc and ">" not in desc, "Invalid < or > in description!"

        body = {
            "snippet": {
                "title": info["title"][:100],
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

        part_folder = f"{base_drive_folder}/Part_{p}"
        gd_res = gdrive_upload_file(gd, video_path, part_folder, make_public=False)
        gd_thumb = gdrive_upload_file(gd, thumb_path, part_folder, make_public=False)
        print(f"[GDRIVE]  Part {p}: {gd_res['webViewLink']}", flush=True)

        results.append({
            "part": p,
            "youtube_id": vid,
            "youtube_url": yt_url,
            "gdrive_video": gd_res["webViewLink"],
            "gdrive_thumb": gd_thumb["webViewLink"],
        })

    out_json = ARTIFACTS / "ch7_1_upload_results.json"
    out_json.write_text(json.dumps(results, indent=2))
    print(f"Saved {out_json}", flush=True)


if __name__ == "__main__":
    main()
