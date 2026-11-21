#!/usr/bin/env python3
"""Upload Class 7 Maths (Ganita Prakash Part-II) Chapter 4 (Another Peek Beyond the Point) Parts 1-6 to YouTube & Google Drive."""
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
        "title": "Another Peek Beyond the Point (Decimals) Class 7 Maths | Ganita Prakash Ch 4 (Part 1)",
        "topic": "Sec 4.1 Recap of Decimals (Jonali & Pallabi's Fraction-Decimal Table, Spices in kg), p. 68 Expanding Numerator Table, and Math Talk Rule for Dividing by 10, 100, 1000 (pp. 67-69)",
        "formulas": [
            "Tenths = 1/10 = 0.1  |  Hundredths = 1/100 = 0.01  |  Thousandths = 1/1000 = 0.001",
            "1 kg = 1000 g -> Divide grams by 1000 to convert to kg (50 g = 0.05 kg)",
            "Divide by 10^k: Shift the decimal point LEFT by k places (pad leading zeroes if needed)"
        ],
        "tags": [
            "Another Peek Beyond the Point Class 7", "Class 7 Maths Part 2 Chapter 4", "Ganita Prakash Part 2 Ch 4",
            "Decimal Tables Class 7 Maths", "Dividing by 10 100 1000 Class 7", "Jonali Pallabi Decimal Table",
            "Expanding Numerator Decimals", "NCERT Class 7 Maths New Book", "CBSE Class 7 Maths",
            "Class 7 Maths PYQ", "Another Peek Beyond the Point Part 1", "Decimals Class 7",
            "Ganita Prakash Class 7", "NCERT Solutions Class 7", "Step by Step Maths"
        ],
    },
    {
        "part": 2,
        "title": "Decimal Multiplication & Product Size Rules Class 7 Maths | Ganita Prakash Ch 4 (Part 2)",
        "topic": "Sec 4.2 Decimal Multiplication (Examples 1-4), Decimal-Place Counting Table & Example 5 (5.8 x 1.24 = 7.192), Is Product Always Greater? (3 Situations Table), and Figure it Out pp. 73-74 Q1-Q10 (pp. 69-74)",
        "formulas": [
            "Golden Rule: Ignore decimal points -> Multiply whole numbers -> Count total decimal places from both factors -> Place point from RIGHT",
            "Both factors > 1: Product > Both  |  Both 0..1: Product < Both  |  Mixed: Product is In Between",
            "Multiplying by 10, 100, 1000 shifts the decimal point RIGHT by 1, 2, 3 places"
        ],
        "tags": [
            "Decimal Multiplication Class 7", "Another Peek Beyond the Point Part 2", "Class 7 Maths Part 2 Chapter 4",
            "Ganita Prakash Part 2 Ch 4", "Decimal Places Counting Table", "Is Product Always Greater Class 7",
            "Figure it Out p 73 p 74 Class 7", "Multiplying Decimals by 10 100 1000", "NCERT Class 7 Maths New Book",
            "CBSE Class 7 Maths", "Class 7 Maths PYQ", "Ganita Prakash Solutions",
            "Exam Ready Maths", "Step by Step Maths", "Decimals Word Problems Class 7"
        ],
    },
    {
        "part": 3,
        "title": "Place-Value Long Division (1324÷4, 1325÷4, 237÷8) Class 7 Maths | Ganita Prakash Ch 4 (Part 3)",
        "topic": "Sec 4.3 Decimal Division (Ex 6, p. 75 Table, Ex 7), Place-Value Regrouping & Down-by-Down Division 1324÷4 = 331, Decimal Quotient 1325÷4 = 331.25, Ex 9 (237÷8 = 29.625 with H T O Tenths Hundredths Thousandths), Ex 10-11, and p. 83 Q1-Q4 (pp. 74-83)",
        "formulas": [
            "Place-Value Regrouping: 1 Th -> 10 H  |  1 H -> 10 T  |  1 T -> 10 O  |  1 One -> 10 Tenths (Place '.')",
            "237 ÷ 8 = 29.625 (Tens -> Ones -> Tenths -> Hundredths -> Thousandths)",
            "Fraction to Decimal: Multiply numerator & denominator to make denominator 10, 100, or 1000"
        ],
        "tags": [
            "Place Value Long Division Class 7", "Decimal Division Class 7 Maths", "1324 divided by 4 Place Value",
            "237 divided by 8 Long Division", "Another Peek Beyond the Point Part 3", "Class 7 Maths Part 2 Chapter 4",
            "Ganita Prakash Part 2 Ch 4", "Figure it Out p 83 Class 7", "Tenths Hundredths Thousandths Division",
            "NCERT Class 7 Maths New Book", "CBSE Class 7 Maths", "Class 7 Maths PYQ",
            "Ganita Prakash Class 7", "Step by Step Division", "Exam Ready Maths"
        ],
    },
    {
        "part": 4,
        "title": "Decimal Divisors, 1÷7 (142857) & Quotient Size Class 7 Maths | Ganita Prakash Ch 4 (Part 4)",
        "topic": "Division With a Decimal Divisor (Ex 12-13), Non-Terminating Repeating Decimals (10÷3, 1÷7 Cycle & Magic 142857, Emil Artin's 1927 Conjecture 1÷17), Dividend-Divisor-Quotient Table (p. 86), and Figure it Out pp. 86-87 Q1-Q10 & 1/2^n, 1/5^n Table (pp. 84-87)",
        "formulas": [
            "Decimal Divisor: Multiply BOTH dividend & divisor by 10, 100, or 1000 to make divisor a whole number",
            "1 ÷ 7 = 0.142857142857... (Cyclic 142857 x 1..6, and 142857 x 7 = 999,999)",
            "Divisor > 1: Quotient < Dividend  |  0 < Divisor < 1: Quotient > Dividend  |  Divisor = 1: Equal"
        ],
        "tags": [
            "Decimal Divisor Division Class 7", "Non Terminating Decimals Class 7", "Magic Number 142857 Class 7",
            "Emil Artin Conjecture Class 7", "Quotient Size Table p 86", "Another Peek Beyond the Point Part 4",
            "Class 7 Maths Part 2 Chapter 4", "Ganita Prakash Part 2 Ch 4", "Figure it Out p 86 p 87 Class 7",
            "Powers of 2 and 5 Decimals", "NCERT Class 7 Maths New Book", "CBSE Class 7 Maths",
            "Class 7 Maths PYQ", "Ganita Prakash Solutions", "Step by Step Maths"
        ],
    },
    {
        "part": 5,
        "title": "Leap Year Math (365.2422 Days) & Panchanga Class 7 Maths | Ganita Prakash Ch 4 (Part 5)",
        "topic": "Sec 4.4 Look Before You Leap! Earth's 365.2422 Days & Year 1-8 Table, 100th-Year & 400th-Year Calendar Adjustments (0.2 days off in 1000 years), and pp. 92-93 Try This (10,000 Years +2d Fix & Indian Calendars / Adhika Masa) (pp. 88-93)",
        "formulas": [
            "Earth takes 365.2422 days/yr -> Missing 0.2422 days/yr = 24.22 days in 100 yrs",
            "4-Year Rule: 100 calendar yrs = 36,525 days (+0.78 days over Earth's 36,524.22 days)",
            "Gregorian 100th & 400th Rule: Divisible by 400 -> 366d | Else ÷100 -> 365d | Else ÷4 -> 366d (242 leap yrs in 1000 yrs)"
        ],
        "tags": [
            "Look Before You Leap Class 7", "Leap Year Math Class 7", "Why 100th Year Not Leap Year",
            "400th Year Leap Year Rule", "Earth 365.2422 Days Class 7", "Indian Calendars Adhika Masa Class 7",
            "Another Peek Beyond the Point Part 5", "Class 7 Maths Part 2 Chapter 4", "Ganita Prakash Part 2 Ch 4",
            "Try This p 92 Class 7", "NCERT Class 7 Maths New Book", "CBSE Class 7 Maths",
            "Class 7 Maths PYQ", "Ganita Prakash Class 7", "Real Life Decimals"
        ],
    },
    {
        "part": 6,
        "title": "pp.93-95 Exercises, Metric Table, 3 PYQs & Hidato Class 7 Maths | Ganita Prakash Ch 4 (Part 6)",
        "topic": "Figure it Out p. 93 Q1-Q4 (Chikki vs Chips, Number-Line Arrows, Banana Profit, Bookshelf), p. 94 Q5-Q8 (Metric Table, Sridharacharya Patiganita, 756÷36=21), pp. 94-95 Q9-Q11 (5x5 a÷b Table, Digit Boxes, Order), 3 Classic CBSE/KV PYQs & Chapter 4 Summary + Hidato (pp. 93-96)",
        "formulas": [
            "Metric Conversions: 1 km = 1000 m  |  1 m = 100 cm  |  1 cm = 10 mm  |  1 kg = 1000 g  |  1 l = 1000 ml",
            "Sridharacharya Patiganita: 6.25 ÷ 2.5 = 2.5  |  60.25 ÷ 3.5 = 17 3/14",
            "Hidato Puzzle: Connect 1 to N in consecutive horizontal, vertical, or diagonal steps"
        ],
        "tags": [
            "Another Peek Beyond the Point Part 6", "Figure it Out p 93 p 94 p 95 Class 7", "5x5 Division Table Class 7",
            "Sridharacharya Patiganita Class 7", "Hidato Puzzle Class 7 Maths", "Metric Conversion Table Class 7",
            "Class 7 Maths Part 2 Chapter 4", "Ganita Prakash Part 2 Ch 4", "Decimals PYQs Class 7",
            "NCERT Class 7 Maths New Book", "CBSE Class 7 Maths", "Class 7 Maths PYQ",
            "Another Peek Beyond the Point Summary", "Full Chapter Revision", "Step by Step Maths"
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
    base_drive_folder = "Teaching Videos/Class 7/Maths/Ganita Prakash Part 2/Ch 4 - Another Peek Beyond the Point"

    results = []
    for info in PARTS:
        p = info["part"]
        vdir = ROOT / "video_code_projects" / "Class 7" / f"maths7_p2_ch4_part{p}_16x9"
        video_path = vdir / "final.mp4"
        thumb_path = ARTIFACTS / f"ch7_p2_4_part{p}_thumb.jpg"
        assert video_path.exists(), f"Missing video: {video_path}"
        assert thumb_path.exists(), f"Missing thumbnail: {thumb_path}"

        chapters = extract_chapters(vdir / "slides_meta.json")
        desc_parts = [
            f"Class 7 Maths (NCERT Ganita Prakash Part-II) | Chapter 4: Another Peek Beyond the Point - Part {p} of 6",
            f"Topic: {sanitize_text(info['topic'])}",
            "",
            "Learn every concept with our See → Feel → Solve pedagogy, crisp 3D textbook tables, step-by-step Place-Value Long Division (1324÷4, 1325÷4, 237÷8), Magic 142857 Remainder Loops, Leap Year Astronomy, Hidato Puzzles, and full exam-ready solutions from NCERT Ganita Prakash Part-II.",
            "",
            "CHAPTER TIMESTAMPS / SLIDES:",
            *chapters,
            "",
            "KEY FORMULAS & RULES IN THIS PART:",
            *[f"- {sanitize_text(f)}" for f in info.get("formulas", [])],
            "",
            "#Class7Maths #GanitaPrakash #AnotherPeekBeyondThePoint #DecimalsClass7 #NCERTMaths #CBSEClass7",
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
            remote_video_name = f"Class7_Maths_Part2_Ch4_Part{p}_1080p.mp4"
            remote_thumb_name = f"Class7_Maths_Part2_Ch4_Part{p}_thumb.jpg"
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

    out_json = ARTIFACTS / "ch7_p2_4_upload_results.json"
    out_json.write_text(json.dumps(results, indent=2), encoding="utf-8")
    print(f"Saved {out_json}", flush=True)


if __name__ == "__main__":
    main()
