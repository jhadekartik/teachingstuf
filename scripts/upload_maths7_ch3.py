#!/usr/bin/env python3
"""Upload Class 7 Maths (Ganita Prakash) Chapter 3 Parts 1-6 to YouTube (SEO-optimized) & Google Drive."""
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
        "title": "A Peek Beyond the Point Class 7 Maths | NCERT Ganita Prakash Ch 3 (Part 1) | Tenths & 3D Ruler",
        "topic": "Need for Tenths (Sonu's Screws), Measuring Eraser, Pencil, Chalk, USB & Leaf on 3D Rulers, Ordering & Adding Tenths (pp. 46-50)",
        "formulas": [
            "1 whole unit = 10/10 (each centimetre split into 10 equal tenth ticks)",
            "Mixed to improper tenths: a b/10 = ((a x 10) + b) / 10",
            "Adding tenths (Sonu's Arm): 2 7/10 + 3 6/10 = 5 + 13/10 = 6 3/10",
        ],
        "tags": [
            "A Peek Beyond the Point Class 7 Maths", "Class 7 Maths Chapter 3", "Ganita Prakash Class 7 Ch 3",
            "NCERT Class 7 Maths Chapter 3", "Tenths Class 7 Maths", "Sonu Screws Class 7 Maths",
            "Fractional Units Class 7", "CBSE Class 7 Maths", "NCERT Solutions Class 7 Maths",
            "Class 7 Maths New Syllabus", "Class 7 Maths PYQ", "Decimals Class 7 Maths",
            "Measuring on Ruler Class 7", "Mixed Fractions Tenths", "Ganita Prakash Chapter 3",
        ],
    },
    {
        "part": 2,
        "title": "Fractional Tenths & Hundredths Class 7 | NCERT Ganita Prakash Ch 3 (Part 2) | 3D Honeybee & Wires",
        "topic": "3D Honeybee Body Length, Subtracting Lengths (Shylaja's Finger), Danio vs Goby Fish, Tenth Sequences, Folding Strip Into Hundredths & Wire Scale (pp. 51-56)",
        "formulas": [
            "Borrowing in tenths: 1 whole = 10/10 (e.g., 12 4/10 = 11 14/10)",
            "Creating hundredths: Half of 1/10 = 1/100; 1/10 = 10/100; 1 whole = 100/100",
            "Copper wire length = wholes + tenths/10 + hundredths/100",
        ],
        "tags": [
            "Fractional Tenths Hundredths Class 7", "A Peek Beyond the Point Part 2", "Class 7 Maths Chapter 3",
            "Honeybee Maths Class 7", "Shylaja Finger Subtraction Class 7", "One Hundredths Class 7 Maths",
            "Ganita Prakash Class 7", "NCERT Class 7 Maths Chapter 3", "Tenth Sequences Class 7",
            "Copper Wires Hundredths p 54", "CBSE Class 7 Maths", "NCERT Solutions Class 7 Maths",
            "Class 7 Maths PYQ", "Decimals Introduction Class 7", "Ganita Prakash Chapter 3",
        ],
    },
    {
        "part": 3,
        "title": "One-Hundredths & Place Value Class 7 | NCERT Ganita Prakash Ch 3 (Part 3) | 3D Abacus & Odometer",
        "topic": "Adding & Subtracting Hundredths with Borrow (483+268 & 653-268 link), Figure It Out p. 58 (a)-(f), Base-10 Place Value, Decimal Point 705/70.5/7.05/0.274 & Table p. 63 (pp. 56-64)",
        "formulas": [
            "10/100 = 1/10 (carry +1 to tenths) | 10/10 = 1 (carry +1 to wholes)",
            "Place-value shift: 1 step Left = x10  |  1 step Right = /10",
            "Read decimal digits after '.' one by one (0.274 = 'zero point two seven four')",
        ],
        "tags": [
            "Decimal Place Value Class 7 Maths", "One Hundredths Addition Subtraction", "Class 7 Maths Chapter 3 Part 3",
            "A Peek Beyond the Point Part 3", "Figure It Out p 58 Class 7", "Decimal Point Class 7 Maths",
            "Place Value Table p 63 Class 7", "Ganita Prakash Class 7", "NCERT Class 7 Maths",
            "Base 10 Place Value System", "CBSE Class 7 Maths", "NCERT Solutions Class 7 Maths",
            "Class 7 Maths PYQ", "Regrouping Tenths Class 7", "Ganita Prakash Chapter 3",
        ],
    },
    {
        "part": 4,
        "title": "Metric & Money Conversions Class 7 | NCERT Ganita Prakash Ch 3 (Part 4) | mm to m, g to kg & Rupee",
        "topic": "Converting mm to cm, cm to m (4 cm Zero Trap!), g to kg (254 g split & 11.111 kg Rice Heaps), mg to g & Rupee to Paise (1970s Hotel Bill & 5 p Zero Trap) (pp. 64-68)",
        "formulas": [
            "1 mm = 1/10 cm = 0.1 cm  |  1 cm = 1/100 m = 0.01 m  |  1 mm = 1/1000 m = 0.001 m",
            "1 g = 1/1000 kg = 0.001 kg  |  1 mg = 1/1000 g = 0.001 g",
            "1 paise = 1/100 rupee = Rs 0.01 (Trap shield: 4 cm = 0.04 m, 5 p = Rs 0.05)",
        ],
        "tags": [
            "Metric Conversions Decimals Class 7", "mm to cm to m Class 7 Maths", "Grams to Kilograms Decimals Class 7",
            "Rupees and Paise Decimals Class 7", "A Peek Beyond the Point Part 4", "Class 7 Maths Chapter 3",
            "Ganita Prakash Class 7", "NCERT Class 7 Maths", "1970s Hotel Bill Maths Class 7",
            "Rice Heaps 11.111 kg Class 7", "Zero Trap in Decimals", "CBSE Class 7 Maths",
            "NCERT Solutions Class 7 Maths", "Class 7 Maths PYQ", "Ganita Prakash Chapter 3",
        ],
    },
    {
        "part": 5,
        "title": "Comparing Decimals & Number Line Class 7 | NCERT Ganita Prakash Ch 3 (Part 5) | Add & Subtract",
        "topic": "Zooming Decimals on Number Line (A,B,C,D & a-h), Zero Dilemma (0.2=0.20 vs 0.002), Left-to-Right Comparison (6.456 vs 6.465), Target 25 Puzzle, Column Add/Subtract, Sequences & Decimal History (pp. 69-78)",
        "formulas": [
            "Zooming ruler: divide 0.1 into 10 parts -> 0.01; divide 0.01 into 10 parts -> 0.001",
            "Comparing decimals: match units -> tenths -> hundredths -> thousandths strictly Left to Right",
            "Column Addition & Subtraction: ALWAYS align decimal points '.' vertically!",
        ],
        "tags": [
            "Comparing Decimals Class 7 Maths", "Decimals on Number Line Class 7", "Addition Subtraction of Decimals Class 7",
            "A Peek Beyond the Point Part 5", "Class 7 Maths Chapter 3", "Ganita Prakash Class 7",
            "Zero Dilemma 0.2 vs 0.002", "Magnify Number Line Thousandths", "Closest Decimal Puzzle Target 25",
            "Figure It Out p 75 Class 7", "Decimal Disasters History", "CBSE Class 7 Maths",
            "NCERT Solutions Class 7 Maths", "Class 7 Maths PYQ", "Ganita Prakash Chapter 3",
        ],
    },
    {
        "part": 6,
        "title": "Figure It Out Q1 to Q16 Solutions Class 7 | NCERT Ganita Prakash Ch 3 (Part 6) | Full Exercise",
        "topic": "Complete Step-by-Step Solutions to EVERY Question Q1-Q16 (pp. 78-80): Fractions to Decimals, Expansion, 6.4..6.6 Line, Ordering, Digit Puzzles, Vegetable/Milk/Tinku Word Problems, mm in km, Railway Insurance, Olympiad & Recap",
        "formulas": [
            "Equalize decimal places with trailing zeros before comparing or adding/subtracting",
            "1 km = 1000 m x 100 cm x 10 mm = 10,00,000 mm (1 Million mm)",
            "Equivalent fractions -> decimals: scale denominator to 10, 100 or 1000",
        ],
        "tags": [
            "Figure It Out Q1 to Q16 Class 7 Maths", "Class 7 Maths Chapter 3 Full Exercise", "A Peek Beyond the Point Part 6",
            "Ganita Prakash Chapter 3 Solutions", "NCERT Class 7 Maths Chapter 3 Exercise", "Class 7 Maths Ch 3 Q1 to Q16",
            "Mahi Vegetable Weight Class 7", "Pintu Milk Dairy Class 7", "Tinku Weight Change Class 7",
            "How Many Millimetres in 1 Kilometre", "Indian Railways Travel Insurance Maths", "Olympiad Decimal Puzzle Q15",
            "CBSE Class 7 Maths", "NCERT Solutions Class 7 Maths", "Class 7 Maths PYQ",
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
    base_drive_folder = "Teaching Videos/Class 7/Maths/Ganita Prakash/Ch 3 - A Peek Beyond the Point/Long_1080p"

    results = []
    for info in PARTS:
        p = info["part"]
        vdir = ROOT / "videos" / f"maths7_ch3_part{p}_16x9"
        video_path = vdir / "final.mp4"
        thumb_path = ARTIFACTS / f"ch7_3_part{p}_thumb.jpg"
        assert video_path.exists(), f"Missing video: {video_path}"
        assert thumb_path.exists(), f"Missing thumbnail: {thumb_path}"

        chapters = extract_chapters(vdir / "slides_meta.json")
        desc_parts = [
            f"Class 7 Maths (NCERT Ganita Prakash) | Chapter 3: A Peek Beyond the Point - Part {p} of 6",
            f"Topic: {sanitize_text(info['topic'])}",
            "",
            "Learn every concept with our See → Feel → Solve method, specular 3D rulers & story visuals, and full step-by-step exam-ready solutions directly from NCERT Ganita Prakash.",
            "",
            "Key Formulas & Rules:",
            *[f"- {sanitize_text(f)}" for f in info["formulas"]],
            "",
            "Video Chapters (Timestamps):",
            *chapters,
            "",
            "#Class7Maths #GanitaPrakash #APeekBeyondThePoint #DecimalsClass7 #NCERTMaths #CBSEClass7 #MathsMadeEasy",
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

        part_folder = f"{base_drive_folder}/Part_{p}"
        gd_res = gdrive_upload_file(gd, video_path, part_folder, make_public=False)
        gd_thumb = gdrive_upload_file(gd, thumb_path, part_folder, make_public=False)
        print(f"[GDRIVE]  Part {p}: {gd_res['webViewLink']}", flush=True)

        results.append({
            "part": p,
            "title": info["title"],
            "youtube_id": vid,
            "youtube_url": yt_url,
            "gdrive_video": gd_res["webViewLink"],
            "gdrive_thumb": gd_thumb["webViewLink"],
        })

    out_json = ARTIFACTS / "ch7_3_upload_results.json"
    out_json.write_text(json.dumps(results, indent=2), encoding="utf-8")
    print(f"Saved {out_json}", flush=True)


if __name__ == "__main__":
    main()
