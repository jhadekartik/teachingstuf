#!/usr/bin/env python3
"""Upload Class 7 Maths (Ganita Prakash Part-II) Chapter 3 (Finding Common Ground) Parts 1-6 to YouTube & Google Drive."""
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
        "title": "Finding Common Ground (HCF) Class 7 Maths | Ganita Prakash Part 2 Ch 3 (Part 1) | p.47-48",
        "topic": "Sec 3.1 The Greatest of All (HCF / GCD), Sameeksha's 12 ft x 16 ft Floor Tiling (4 ft tiles, 12 tiles), Lekhana's 84 kg & 108 kg Rice Bags (12 kg), and Jump Jackpot Game (a)-(d) (pp. 47-48)",
        "formulas": [
            "HCF (Highest Common Factor / GCD) = Greatest of all common factors of two or more numbers",
            "Sameeksha's Floor: Tile side = HCF(12, 16) = 4 ft -> Total tiles = (12/4) x (16/4) = 12 tiles",
            "Jump Jackpot: Longest jump landing on both numbers = HCF(a, b)"
        ],
        "tags": [
            "Finding Common Ground Class 7", "Class 7 Maths Part 2 Chapter 3", "Ganita Prakash Part 2 Ch 3",
            "HCF and LCM Class 7 Maths", "Sameeksha Floor Tiling HCF", "Lekhana Rice Bags HCF",
            "Jump Jackpot Class 7 Maths", "NCERT Class 7 Maths New Book", "CBSE Class 7 Maths",
            "Class 7 Maths PYQ", "Finding Common Ground Part 1", "Highest Common Factor Class 7",
            "Ganita Prakash Class 7", "NCERT Solutions Class 7", "Step by Step Maths"
        ],
    },
    {
        "part": 2,
        "title": "Prime Factorisation Division Method & Subparts Class 7 Maths | Ganita Prakash Part 2 Ch 3 (Part 2)",
        "topic": "Primes & Division Method (105, 30, 1200), Constructing All Factors from Prime Subparts (840 & 225), Figure it Out p.51 (a)-(e) (90, 105, 132, 360, 840) & Anshu's Conjecture Counterexample (96 vs 121) (pp. 49-52)",
        "formulas": [
            "Prime Factorisation: Keep dividing by prime numbers until only primes remain (1200 = 2^4 x 3 x 5^2)",
            "Factor Subparts: Every factor of a number is a subpart of its prime factorisation",
            "Counterexample: 96 = 2^5 x 3 (6 primes) vs 121 = 11 x 11 (2 primes) disproves Anshu's conjecture"
        ],
        "tags": [
            "Prime Factorisation Class 7", "Division Method Prime Factorisation", "Finding Factors Prime Subparts",
            "Anshu Conjecture Counterexample", "Finding Common Ground Part 2", "Class 7 Maths Part 2 Chapter 3",
            "Ganita Prakash Part 2 Ch 3", "Figure it Out p 51 Class 7", "NCERT Class 7 Maths New Book",
            "CBSE Class 7 Maths", "Class 7 Maths PYQ", "Factors of 360 and 840",
            "Ganita Prakash Solutions", "Exam Ready Maths", "Step by Step Maths"
        ],
    },
    {
        "part": 3,
        "title": "HCF by Prime Factorisation & Min-Power Rule Class 7 Maths | Ganita Prakash Part 2 Ch 3 (Part 3)",
        "topic": "Examples 1-3 Common Subparts & Co-Prime HCF (45/75, 112/84, 96/275), Figure it Out p.53 (a)-(e), Min-Power HCF Rule Ex 4 (30, 72) & Ex 5 (225, 750), and p.54 Q1-Q2 Composite Trap (pp. 52-54)",
        "formulas": [
            "Min-Power HCF Rule: Take the MINIMUM occurrences of each COMMON prime factor",
            "Co-Prime Numbers: Share NO common prime factors -> HCF = 1 (e.g. 96 & 275)",
            "Exam Trap: Never judge HCF from composite factors (72 = 6x12, 144 = 8x18 -> HCF = 72)"
        ],
        "tags": [
            "HCF by Prime Factorisation Class 7", "Min Power Rule HCF Class 7", "Co Prime Numbers Class 7",
            "Finding Common Ground Part 3", "Class 7 Maths Part 2 Chapter 3", "Ganita Prakash Part 2 Ch 3",
            "Figure it Out p 53 p 54 Class 7", "Composite Factorisation Trap", "NCERT Class 7 Maths New Book",
            "CBSE Class 7 Maths", "Class 7 Maths PYQ", "Ganita Prakash Class 7",
            "HCF Word Problems", "Exam Ready Maths", "Step by Step Solutions"
        ],
    },
    {
        "part": 4,
        "title": "Least Common Multiple (LCM), Torans & Gajak Class 7 Maths | Ganita Prakash Part 2 Ch 3 (Part 4)",
        "topic": "Sec 3.2 Least but not Last! Anshu & Guna's Torans (6 & 8 cm -> 24 cm), Kabamai's Free Gajak (7 & 10 days -> 70 days), Idli-Vada Game p.56 (a)-(d), Max-Power LCM Rule Ex 6-7 & p.58 (a)-(d) (pp. 55-58)",
        "formulas": [
            "LCM (Lowest Common Multiple) = Smallest of all common multiples of two or more numbers",
            "Max-Power LCM Rule: Take the MAXIMUM occurrences of ALL prime factors in either number",
            "Torans & Gajak: LCM(6, 8) = 24 cm  |  LCM(7, 10) = 70 days"
        ],
        "tags": [
            "LCM Class 7 Maths", "Least but not Last Class 7", "Anshu Guna Toran Problem",
            "Kabamai Free Gajak Class 7", "Idli Vada Game LCM Class 7", "Max Power Rule LCM",
            "Finding Common Ground Part 4", "Class 7 Maths Part 2 Chapter 3", "Ganita Prakash Part 2 Ch 3",
            "Figure it Out p 58 Class 7", "NCERT Class 7 Maths New Book", "CBSE Class 7 Maths",
            "Class 7 Maths PYQ", "Ganita Prakash Solutions", "Step by Step Maths"
        ],
    },
    {
        "part": 5,
        "title": "Joint HCF-LCM Ladder & HCF x LCM = Product Class 7 Maths | Ganita Prakash Part 2 Ch 3 (Part 5)",
        "topic": "Sec 3.3 Algebraic Generalisations (Consecutive, Even, Odd, Co-Prime), Doubling & Scaling Rules, Efficient Joint Ladder (84/180, 300/150, 630/770, 90/150, 84/132), and HCF x LCM = Product Proof (pp. 58-63)",
        "formulas": [
            "Joint Ladder: HCF = Left column product | LCM = Left column x Bottom co-prime row",
            "Golden Identity: HCF(a, b) x LCM(a, b) = a x b (Valid for 2 numbers ONLY!)",
            "Consecutive Numbers (n, n+1): HCF = 1 and LCM = n(n+1)  |  Consecutive Evens: HCF = 2"
        ],
        "tags": [
            "HCF x LCM = Product of Two Numbers", "Joint Division Ladder HCF LCM", "Finding Common Ground Part 5",
            "Class 7 Maths Part 2 Chapter 3", "Ganita Prakash Part 2 Ch 3", "Co Prime HCF LCM Rules",
            "Consecutive Even Odd HCF LCM", "Guna Anshu Shortcut Ladder", "NCERT Class 7 Maths New Book",
            "CBSE Class 7 Maths", "Class 7 Maths PYQ", "3 Number Trap HCF LCM",
            "Ganita Prakash Class 7", "Exam Ready Maths", "Step by Step Maths"
        ],
    },
    {
        "part": 6,
        "title": "p.63-64 Q1-Q13, Mahaviracharya, 3 PYQs & Mystery Colours Class 7 Maths | Ganita Prakash Ch 3 (Part 6)",
        "topic": "Figure it Out pp. 63-64 Q1-Q13 (Blue Stars 28th, Karnataka 105 Cows, 12x18x36 Box, Remainder 10 ÷ 11 = 2100, Dog & Rabbit 75 Leaps, Mahaviracharya 850 CE = 1), 3 Classic PYQs & Mystery Colours 101-110 (pp. 63-66)",
        "formulas": [
            "Mahaviracharya (850 CE): 8/15 + 1/20 + 7/36 + 11/63 + 1/21 = 1260/1260 = 1",
            "PYQ Traffic Lights: LCM(28, 42, 63) = 252s = 4 min 12s -> 10:04:12 a.m.",
            "Mystery Colours: 2=Green, 3=Pink, 5=Yellow, 7=Blue, >=11=Red (Prime-Factor Rings!)"
        ],
        "tags": [
            "Mystery Colours Class 7 Maths", "Mahaviracharya Fraction Problem 850 CE", "Karnataka Cowherd 105 Cows",
            "Dog and Rabbit Leaps Class 7", "Figure it Out p 63 p 64 Class 7", "Finding Common Ground Part 6",
            "Class 7 Maths Part 2 Chapter 3", "Ganita Prakash Part 2 Ch 3", "HCF LCM PYQs Class 7",
            "Traffic Lights LCM Question", "NCERT Class 7 Maths New Book", "CBSE Class 7 Maths",
            "Class 7 Maths PYQ", "Finding Common Ground Summary", "Full Chapter Revision"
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
    base_drive_folder = "Teaching Videos/Class 7/Maths/Ganita Prakash Part 2/Ch 3 - Finding Common Ground"

    results = []
    for info in PARTS:
        p = info["part"]
        vdir = ROOT / "video_code_projects" / "Class 7" / f"maths7_p2_ch3_part{p}_16x9"
        video_path = vdir / "final.mp4"
        thumb_path = ARTIFACTS / f"ch7_p2_3_part{p}_thumb.jpg"
        assert video_path.exists(), f"Missing video: {video_path}"
        assert thumb_path.exists(), f"Missing thumbnail: {thumb_path}"

        chapters = extract_chapters(vdir / "slides_meta.json")
        desc_parts = [
            f"Class 7 Maths (NCERT Ganita Prakash Part-II) | Chapter 3: Finding Common Ground - Part {p} of 6",
            f"Topic: {sanitize_text(info['topic'])}",
            "",
            "Learn every concept with our See → Feel → Solve pedagogy, Manim-style 3D Tiling Floors, Prime Division Ladders, Toran Strips, Mystery Prime-Factor Rings, and full step-by-step exam-ready solutions from NCERT Ganita Prakash Part-II.",
            "",
            "CHAPTER TIMESTAMPS / SLIDES:",
            *chapters,
            "",
            "KEY FORMULAS & RULES IN THIS PART:",
            *[f"- {sanitize_text(f)}" for f in info.get("formulas", [])],
            "",
            "#Class7Maths #GanitaPrakash #FindingCommonGround #HCFandLCM #NCERTMaths #CBSEClass7",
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
            remote_video_name = f"Class7_Maths_Part2_Ch3_Part{p}_1080p.mp4"
            remote_thumb_name = f"Class7_Maths_Part2_Ch3_Part{p}_thumb.jpg"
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

    out_json = ARTIFACTS / "ch7_p2_3_upload_results.json"
    out_json.write_text(json.dumps(results, indent=2), encoding="utf-8")
    print(f"Saved {out_json}", flush=True)


if __name__ == "__main__":
    main()
