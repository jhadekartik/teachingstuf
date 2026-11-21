#!/usr/bin/env python3
"""Upload Class 7 Maths (Ganita Prakash) Chapter 2 Parts 1-6 to YouTube (SEO-optimized) & Google Drive."""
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
        "title": "Arithmetic Expressions Class 7 Maths | NCERT Ganita Prakash Ch 2 (Part 1) | Comparing Tricks",
        "topic": "Simple Expressions, Mallika's Lunch (5x25), Balancing Equations & Comparing Without Calculating (pp. 24-26)",
        "formulas": [
            "LHS = RHS (Balance Scale Rule)",
            "Raja vs Joy Compensation: compare deltas instead of adding/subtracting full numbers",
            "10 + 2 = 12, 15 - 3 = 12, 3 x 4 = 12, 24 / 2 = 12",
        ],
        "tags": [
            "Arithmetic Expressions Class 7 Maths", "Class 7 Maths Chapter 2", "Ganita Prakash Class 7",
            "NCERT Class 7 Maths Chapter 2", "Comparing Expressions Class 7", "Figure it Out Class 7 Ch 2",
            "Raja and Joy Marbles Maths", "CBSE Class 7 Maths", "NCERT Solutions Class 7 Maths",
            "Class 7 Maths New Syllabus", "Class 7 Maths PYQ", "Ganita Prakash Chapter 2",
        ],
    },
    {
        "part": 2,
        "title": "Brackets, Terms & Adding Inverse Class 7 | NCERT Ganita Prakash Ch 2 (Part 2) | Token Model",
        "topic": "Shalini Comma Story, Mallesh Marbles (30 + 5x4), Irfan Change 100-(15+56), Terms & Inverse (pp. 26-29)",
        "formulas": [
            "Brackets () are evaluated FIRST",
            "Terms are parts separated by '+' signs",
            "a - b = a + (-b) (subtracting = adding the inverse)",
        ],
        "tags": [
            "Brackets and Terms Class 7 Maths", "Arithmetic Expressions Class 7", "Class 7 Maths Chapter 2 Part 2",
            "Ganita Prakash Class 7", "NCERT Class 7 Maths", "Terms in Expressions Class 7",
            "Token Model Integers Class 7", "Mallesh Marbles Class 7", "Irfan Shop Change Class 7",
            "CBSE Class 7 Maths", "NCERT Solutions Class 7 Maths", "Class 7 Maths PYQ",
        ],
    },
    {
        "part": 3,
        "title": "Commutative & Associative Properties Class 7 | NCERT Ganita Prakash Ch 2 (Part 3) | 3D Drone",
        "topic": "Madhu's 3D Drone (6m up, 4m down), Swapping & Grouping Terms, Order of Mixed Operations (pp. 29-32)",
        "formulas": [
            "Commutative Property of Addition: a + b = b + a",
            "Associative Property of Addition: (a + b) + c = a + (b + c)",
            "Priority: Brackets () first -> Terms (x, /) -> Add Terms (+)",
        ],
        "tags": [
            "Commutative Associative Property Class 7", "Madhu Drone Maths Class 7", "Arithmetic Expressions Class 7",
            "Class 7 Maths Chapter 2 Part 3", "Ganita Prakash Class 7", "NCERT Class 7 Maths",
            "Swapping and Grouping Terms Class 7", "Manasa Socks Shoes Maths", "CBSE Class 7 Maths",
            "NCERT Solutions Class 7 Maths", "Class 7 Maths PYQ", "Order of Operations Class 7",
        ],
    },
    {
        "part": 4,
        "title": "Removing Brackets I & 3D Cat Window Class 7 | NCERT Ganita Prakash Ch 2 (Part 4) | PYQs",
        "topic": "Story Expressions (Dosai, Cubes, Coins, Metro, 53 cm Window), Removing Minus Brackets & Tinker Terms I (pp. 32-38)",
        "formulas": [
            "a - (b + c) = a - b - c  |  a - (b - c) = a - b + c",
            "a + (b - c) = a + b - c (signs unchanged after +)",
            "Window Height = 7x5 + 6x2 + 2x3 = 53 cm",
        ],
        "tags": [
            "Removing Brackets Class 7 Maths", "3D Window Height Class 7 Maths", "Tinker the Terms Class 7",
            "Arithmetic Expressions Class 7", "Class 7 Maths Chapter 2 Part 4", "Ganita Prakash Class 7",
            "NCERT Class 7 Maths", "Minus Before Bracket Rule", "Jasoda Subtraction Trick Class 7",
            "CBSE Class 7 Maths", "NCERT Solutions Class 7 Maths", "Class 7 Maths PYQ",
        ],
    },
    {
        "part": 5,
        "title": "Distributive Property & 3D Tile Grids Class 7 | NCERT Ganita Prakash Ch 2 (Part 5) | Shortcuts",
        "topic": "Hotel Cutlets & Rasgullas, Republic Day Parade, Distributive Law, 97x25 Shortcut & 3D Tile Grids (pp. 38-42)",
        "formulas": [
            "Distributive Law: a x (b + c) = axb + axc  |  a x (b - c) = axb - axc",
            "97 x 25 = (100 - 3) x 25 = 2500 - 75 = 2425",
            "Tile Grid 1 = 52  |  Circle Grid 2 = 88",
        ],
        "tags": [
            "Distributive Property Class 7 Maths", "Removing Brackets 2 Class 7", "Arithmetic Expressions Class 7",
            "Class 7 Maths Chapter 2 Part 5", "Ganita Prakash Class 7", "NCERT Class 7 Maths",
            "Republic Day Parade Maths Class 7", "Tile Grid Sum Class 7", "CBSE Class 7 Maths",
            "NCERT Solutions Class 7 Maths", "Class 7 Maths PYQ", "Mental Math Shortcuts Class 7",
        ],
    },
    {
        "part": 6,
        "title": "3D Snail 10 cm Post & Expression Engineer | Class 7 Maths Ch 2 (Part 6) | Full Summary",
        "topic": "Begur Mangoes, Binu Savings, Snail 10 cm Post (8th Day!), Melvin Reading, Alternating Series & Four 4s (pp. 42-45)",
        "formulas": [
            "Snail 10 cm Post: 7 x (3 - 2) + 3 = 10 cm -> 8th Day (Not 10!)",
            "Melvin Stories: (7 - 2) x 8 = 7x8 - 2x8 = 40 stories",
            "Complete Chapter 2 Priority: Brackets -> Terms -> Combine",
        ],
        "tags": [
            "Snail Climbing Post Class 7 Maths", "Expression Engineer Class 7 Maths", "Arithmetic Expressions Summary",
            "Class 7 Maths Chapter 2 Part 6", "Ganita Prakash Class 7", "NCERT Class 7 Maths",
            "Four 4s Puzzle Class 7", "Melvin Reading Class 7 Maths", "CBSE Class 7 Maths",
            "NCERT Solutions Class 7 Maths", "Class 7 Maths PYQ", "Ganita Prakash Chapter 2",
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
    base_drive_folder = "Teaching Videos/Class 7/Maths/Ganita Prakash/Ch 2 - Arithmetic Expressions/Long_1080p"

    results = []
    for info in PARTS:
        p = info["part"]
        vdir = ROOT / "videos" / f"maths7_ch2_part{p}_16x9"
        video_path = vdir / "final.mp4"
        thumb_path = ARTIFACTS / f"ch7_2_part{p}_thumb.jpg"
        chapters = extract_chapters(vdir / "story.js")

        desc_parts = [
            f"Class 7 Maths (NCERT Ganita Prakash) | Chapter 2: Arithmetic Expressions - Part {p} of 6",
            f"Topic: {info['topic']}",
            "",
            "Learn every concept with our See → Feel → Solve method, animated 3D story visuals, and full step-by-step exam-ready solutions directly from NCERT Ganita Prakash.",
            "",
            "Key Formulas & Rules:",
            *[f"- {f}" for f in info["formulas"]],
            "",
            "Video Chapters (Timestamps):",
            *chapters,
            "",
            "#Class7Maths #GanitaPrakash #ArithmeticExpressions #NCERTMaths #CBSEClass7 #MathsMadeEasy",
        ]
        desc = "\n".join(desc_parts).replace("->", "→")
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

    out_json = ARTIFACTS / "ch7_2_upload_results.json"
    out_json.write_text(json.dumps(results, indent=2))
    print(f"Saved {out_json}", flush=True)


if __name__ == "__main__":
    main()
