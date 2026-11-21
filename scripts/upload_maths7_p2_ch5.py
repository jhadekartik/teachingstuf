#!/usr/bin/env python3
"""Upload Class 7 Maths (Ganita Prakash Part-II) Chapter 5 (Connecting the Dots...) Parts 1-6 to YouTube & Google Drive."""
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
        "title": "Connecting the Dots (Mean & Stat Questions) Class 7 Maths | Ganita Prakash Ch 5 (Part 1)",
        "topic": "Sec 5.1 Of Questions and Statements (+ p. 98 Math Talk), Sec 5.2 Representative Values (Shubman vs Yashasvi), Average as Fair-Share (Guavas, Hibiscus, Ancient Indian Terms), and p. 101 Figure it Out Q1-Q5 (pp. 97-101)",
        "formulas": [
            "Statistical Question = Answered by collecting data that varies across a group or over time",
            "Arithmetic Mean = (Sum of all values in data) / (Number of values in data)",
            "Fair-Share = Equal share each member gets when the total is distributed equally"
        ],
        "tags": [
            "Connecting the Dots Class 7", "Class 7 Maths Part 2 Chapter 5", "Ganita Prakash Part 2 Ch 5",
            "Arithmetic Mean Class 7 Maths", "Statistical Questions Class 7", "Fair Share Average Class 7",
            "Figure it Out p 101 Class 7", "Shubman Yashasvi Average", "NCERT Class 7 Maths New Book",
            "CBSE Class 7 Maths", "Class 7 Maths PYQ", "Connecting the Dots Part 1",
            "Ganita Prakash Class 7", "NCERT Solutions Class 7", "Step by Step Maths"
        ],
    },
    {
        "part": 2,
        "title": "Dot Plots, Outliers, Medians & Zero vs No Value Class 7 Maths | Ganita Prakash Ch 5 (Part 2)",
        "topic": "Know Your Onions! (Yahapur vs Wahapur Dot Plots), Outliers & Medians (Yaangba vs Poovizhi), Bookworm (Outlier 40) & Newspaper Pages, Zero vs No Value (p. 111), A Mean Foot, and pp. 112-113 Figure it Out Q1-Q7 (pp. 101-113)",
        "formulas": [
            "Median = Middle value of SORTED data (Odd: middle term; Even: average of two middle terms)",
            "Outlier Effect: Low outlier pulls Mean < Median | High outlier pulls Mean > Median | Median resists outliers",
            "Zero (0) counts in the denominator; '—' (Did not play) is excluded from count"
        ],
        "tags": [
            "Median and Outliers Class 7", "Dot Plots Class 7 Maths", "Zero vs No Value Class 7",
            "Know Your Onions Yahapur Wahapur", "Connecting the Dots Part 2", "Class 7 Maths Part 2 Chapter 5",
            "Ganita Prakash Part 2 Ch 5", "Figure it Out p 112 p 113 Class 7", "NCERT Class 7 Maths New Book",
            "CBSE Class 7 Maths", "Class 7 Maths PYQ", "Mean vs Median Class 7",
            "Ganita Prakash Solutions", "Exam Ready Maths", "Step by Step Maths"
        ],
    },
    {
        "part": 3,
        "title": "Double & Clustered Bar Graphs Class 7 Maths | Ganita Prakash Part 2 Ch 5 (Part 3)",
        "topic": "Sec 5.3 Visualising Data: Clubbing the Columns (Yahapur & Wahapur), 10..9..8..Take Off! Worldwide Rocket Launches (2-Step Process & p. 118), Summer & Winter Daylight Hours (Helsinki vs Wellington), and 20-Over Cricket Double Bar Graph (pp. 114-122)",
        "formulas": [
            "Clustered / Double Column Graph = Places bars side-by-side sharing one scale for instant comparison",
            "2-Step Graph Reading: Step 1 Identify scale, axes & patterns -> Step 2 Infer & justify conclusions",
            "Opposite Hemispheres show inverted seasonal daylight curves"
        ],
        "tags": [
            "Double Bar Graph Class 7 Maths", "Clustered Bar Graph Class 7", "Visualising Data Class 7",
            "Connecting the Dots Part 3", "Class 7 Maths Part 2 Chapter 5", "Ganita Prakash Part 2 Ch 5",
            "Rocket Launches Graph Class 7", "Helsinki Wellington Daylight Graph", "Cricket Double Bar Graph Class 7",
            "NCERT Class 7 Maths New Book", "CBSE Class 7 Maths", "Class 7 Maths PYQ",
            "Ganita Prakash Class 7", "Exam Ready Maths", "Step by Step Maths"
        ],
    },
    {
        "part": 4,
        "title": "Animal Speeds, Superpowers, Temperature & EVs Graphs Class 7 Maths | Ganita Prakash Ch 5 (Part 4)",
        "topic": "Figure it Out pp. 122-125 Q1 (How Fast? Animal Speeds Infographic), Q2 (Preyashi's Superpower Survey Grade 5 vs 9), Q3 (Jodhpur Temperature 1 unit = 4°C), and Q4 (Electric Vehicles Registered 2022-2024 (a)-(f)) (pp. 122-125)",
        "formulas": [
            "Animal Speeds Scale: 1 unit = 16 kph (Peregrine Falcon 322 kph ≈ 2 x Swift 170 kph)",
            "Superpower Survey: Grade 5 (6,12,2,5) vs Grade 9 (5,7,10,3) at Scale 1 unit = 2 students",
            "EV Scale Trap: On a 25,000 scale, small bar differences still represent thousands of vehicles!"
        ],
        "tags": [
            "Animal Speeds Infographic Class 7", "Figure it Out p 123 p 124 p 125 Class 7", "EV Registrations Graph Class 7",
            "Jodhpur Temperature Bar Graph Class 7", "Preyashi Superpower Survey", "Connecting the Dots Part 4",
            "Class 7 Maths Part 2 Chapter 5", "Ganita Prakash Part 2 Ch 5", "NCERT Class 7 Maths New Book",
            "CBSE Class 7 Maths", "Class 7 Maths PYQ", "Double Bar Graph Questions Class 7",
            "Ganita Prakash Solutions", "Exam Ready Maths", "Step by Step Maths"
        ],
    },
    {
        "part": 5,
        "title": "Data Detective, India Heights (1989-2019) & p.129-130 Q1-Q4 Class 7 Maths | Ch 5 (Part 5)",
        "topic": "Sec 5.4 Data Detective (School A vs School B), India Heights 1989-2019 Table & Global 19-Yr Graph (pp. 125-128), A Mean Decision! Door Joke, and pp. 129-130 Figure it Out Q1-Q4 (Pockets Dot Plots, Player A/B/C, GK Quiz, Colony Sports) (pp. 125-130)",
        "formulas": [
            "Never generalise an entire country's height from just 1 or 2 schools",
            "Player B (0 counts, ÷ 4) vs Player C (Did not play, ÷ 3) -> Player A is best (12.5)",
            "Colony Sports Double Bar: Scale 1 unit = 200 people (Cricket leads Watching & Participating)"
        ],
        "tags": [
            "Data Detective Class 7 Maths", "India Heights 1989 2019 Class 7", "Figure it Out p 129 p 130 Class 7",
            "Player A B C Did Not Play PYQ", "Colony Sports Double Bar Graph", "Connecting the Dots Part 5",
            "Class 7 Maths Part 2 Chapter 5", "Ganita Prakash Part 2 Ch 5", "Pockets Dot Plot Class 7",
            "NCERT Class 7 Maths New Book", "CBSE Class 7 Maths", "Class 7 Maths PYQ",
            "Ganita Prakash Class 7", "Exam Ready Maths", "Step by Step Maths"
        ],
    },
    {
        "part": 6,
        "title": "Skyscrapers, Sudoku, 3 Classic PYQs & Lock 415 Class 7 Maths | Ganita Prakash Ch 5 (Part 6)",
        "topic": "pp. 130-133 Figure it Out Q5-Q13 (17 Students Median, Sec A/B MCQ, Skyscrapers, Measure Table, Aditi Sudoku Week 1 vs 2, Projects), 3 Classic CBSE/KV PYQs (Missing x, Excluded No, Term I/II), Chapter 5 Summary, & It's Puzzle Time! 3-Digit Lock (415) (pp. 130-135)",
        "formulas": [
            "Skyscrapers Trap: Number of buildings (>150m) != Height of tallest building",
            "Sum from Mean: Sum = Mean x n (Used for Missing x & Included/Excluded PYQs)",
            "Puzzle Time Lock Code (p. 135): 4 - 1 - 5"
        ],
        "tags": [
            "Connecting the Dots Part 6", "Figure it Out p 131 p 132 Class 7", "3 Digit Number Lock 415 Class 7",
            "Aditi Sudoku Dot Plot Class 7", "Skyscrapers Graph Class 7", "Data Handling PYQs Class 7",
            "Class 7 Maths Part 2 Chapter 5", "Ganita Prakash Part 2 Ch 5", "NCERT Class 7 Maths New Book",
            "CBSE Class 7 Maths", "Class 7 Maths PYQ", "Connecting the Dots Summary",
            "Full Chapter Revision", "Mean Median Missing x PYQ", "Step by Step Maths"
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
    base_drive_folder = "Teaching Videos/Class 7/Maths/Ganita Prakash Part 2/Ch 5 - Connecting the Dots"

    results = []
    for info in PARTS:
        p = info["part"]
        vdir = ROOT / "video_code_projects" / "Class 7" / f"maths7_p2_ch5_part{p}_16x9"
        video_path = vdir / "final.mp4"
        thumb_path = ARTIFACTS / f"ch7_p2_5_part{p}_thumb.jpg"
        assert video_path.exists(), f"Missing video: {video_path}"
        assert thumb_path.exists(), f"Missing thumbnail: {thumb_path}"

        chapters = extract_chapters(vdir / "slides_meta.json")
        desc_parts = [
            f"Class 7 Maths (NCERT Ganita Prakash Part-II) | Chapter 5: Connecting the Dots... - Part {p} of 6",
            f"Topic: {sanitize_text(info['topic'])}",
            "",
            "Learn every concept with our See → Feel → Solve pedagogy, 3D Dot Plots, Clustered & Double Bar Graphs, Fair-Share Guavas, India Heights Survey, 3 Classic PYQs, Lock 415 Puzzle, and full step-by-step exam-ready solutions from NCERT Ganita Prakash Part-II.",
            "",
            "CHAPTER TIMESTAMPS / SLIDES:",
            *chapters,
            "",
            "KEY FORMULAS & RULES IN THIS PART:",
            *[f"- {sanitize_text(f)}" for f in info.get("formulas", [])],
            "",
            "#Class7Maths #GanitaPrakash #ConnectingTheDots #DataHandlingClass7 #NCERTMaths #CBSEClass7",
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
            remote_video_name = f"Class7_Maths_Part2_Ch5_Part{p}_1080p.mp4"
            remote_thumb_name = f"Class7_Maths_Part2_Ch5_Part{p}_thumb.jpg"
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

    out_json = ARTIFACTS / "ch7_p2_5_upload_results.json"
    out_json.write_text(json.dumps(results, indent=2), encoding="utf-8")
    print(f"Saved {out_json}", flush=True)


if __name__ == "__main__":
    main()
