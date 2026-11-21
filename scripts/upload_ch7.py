#!/usr/bin/env python3
"""Upload Class 8 Maths Part-II Chapter 7 (Area) Parts 1-5 to YouTube (SEO-optimized) & Google Drive."""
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
        "title": "Area Class 8 Maths | NCERT Ganita Prakash Ch 7 (Part 1) | Rectangles, Squares & Crosspaths",
        "topic": "Rectangles, Squares, Unit Grid Dissection & Crosspaths (pp. 148-152)",
        "formulas": [
            "Area of Rectangle = Length x Breadth (l x b)",
            "Area of Square = side x side (s^2)",
            "Crosspath Area = (l x w) + (b x w) - w^2 (subtract overlap once!)",
        ],
        "tags": [
            "Area Class 8 Maths", "Class 8 Maths Chapter 7", "Ganita Prakash Class 8",
            "NCERT Class 8 Maths", "Ganita Prakash Part 2 Chapter 7", "Area of Rectangle Class 8",
            "Area of Square Class 8", "Crosspath Area Problems", "Class 8 Maths Area Full Chapter",
            "CBSE Class 8 Maths", "Class 8 Maths Part 2", "Area and Perimeter Class 8",
            "NCERT Solutions Class 8 Maths", "Class 8 Maths Exam Questions", "Maths PYQ Class 8",
        ],
    },
    {
        "part": 2,
        "title": "Area of Triangle Class 8 Maths | NCERT Ganita Prakash Ch 7 (Part 2) | Mirror & Sulba Sutra",
        "topic": "Area of Triangles, Mirror Triangles & Bodhayana Sulba-Sutra (pp. 153-158)",
        "formulas": [
            "Area of Triangle = 1/2 x base x height",
            "Triangles on same base & between same parallels have equal area",
            "Obtuse Triangle: altitude falls outside the base",
        ],
        "tags": [
            "Area of Triangle Class 8", "Area Class 8 Maths", "Class 8 Maths Chapter 7",
            "Ganita Prakash Class 8", "NCERT Class 8 Maths", "Sulba Sutra Class 8 Maths",
            "Half Base into Height Proof", "Triangles Between Same Parallels",
            "CBSE Class 8 Maths", "Class 8 Maths Part 2", "NCERT Solutions Class 8 Maths",
            "Class 8 Maths Important Questions", "Maths PYQ Class 8", "Ganita Prakash Part 2",
        ],
    },
    {
        "part": 3,
        "title": "Area of Parallelogram & Polygons Class 8 | NCERT Ganita Prakash Ch 7 (Part 3) | Live Proof",
        "topic": "Polygon Triangulation & Parallelogram Area Proof (pp. 159-164)",
        "formulas": [
            "Area of Parallelogram = base x height (b x h)",
            "Area of Polygon = Sum of Areas of Triangulated Triangles",
            "Same base & same height → Equal Area Parallelograms",
        ],
        "tags": [
            "Area of Parallelogram Class 8", "Polygon Triangulation Class 8", "Area Class 8 Maths",
            "Class 8 Maths Chapter 7", "Ganita Prakash Class 8", "NCERT Class 8 Maths",
            "Parallelogram Area Proof", "Base into Height Proof", "CBSE Class 8 Maths",
            "Class 8 Maths Part 2", "NCERT Solutions Class 8 Maths", "Class 8 Maths PYQ",
            "Ganita Prakash Part 2 Chapter 7", "Class 8 Mensuration",
        ],
    },
    {
        "part": 4,
        "title": "Area of Rhombus & Trapezium Class 8 | NCERT Ganita Prakash Ch 7 (Part 4) | Full Proofs",
        "topic": "Rhombus (1/2 x d1 x d2) & Trapezium (1/2 x (a+b) x h) Proofs & PYQs (pp. 164-169)",
        "formulas": [
            "Area of Rhombus = 1/2 x d1 x d2",
            "Area of Trapezium = 1/2 x (a + b) x h",
            "Rhombus diagonals bisect each other at 90 degrees",
        ],
        "tags": [
            "Area of Rhombus Class 8", "Area of Trapezium Class 8", "Area Class 8 Maths",
            "Class 8 Maths Chapter 7", "Ganita Prakash Class 8", "NCERT Class 8 Maths",
            "Half d1 into d2 Proof", "Trapezium Area Formula Proof", "CBSE Class 8 Maths",
            "Class 8 Maths Part 2", "NCERT Solutions Class 8 Maths", "Class 8 Maths PYQ",
            "Ganita Prakash Part 2 Chapter 7", "Class 8 Mensuration",
        ],
    },
    {
        "part": 5,
        "title": "Area in Real Life & Unit Conversion Class 8 | NCERT Ganita Prakash Ch 7 (Part 5) | Summary",
        "topic": "A4 Sheet, Inches to cm, sq ft to sq m & Full Chapter 7 Formula Summary (pp. 170-171)",
        "formulas": [
            "1 inch = 2.54 cm | 1 foot = 12 inches",
            "1 m^2 = 10,000 cm^2 | 1 hectare = 10,000 m^2",
            "Complete Chapter 7 Area Formula Revision",
        ],
        "tags": [
            "Unit Conversion Area Class 8", "Area Class 8 Maths Summary", "Class 8 Maths Chapter 7",
            "Ganita Prakash Class 8", "NCERT Class 8 Maths", "Square Feet to Square Meter",
            "Inches to cm Class 8", "Class 8 Maths Formula Sheet", "CBSE Class 8 Maths",
            "Class 8 Maths Part 2", "NCERT Solutions Class 8 Maths", "Class 8 Maths Revision",
            "Ganita Prakash Part 2 Chapter 7", "A4 Sheet Area Maths",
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
    base_drive_folder = "Teaching Videos/Class 8/Maths/Ganita Prakash Part-II/Ch 7 - Area/Long_1080p"

    already_yt = {
        1: "wkHLBIjTHWs",
        2: "_9xRS7wyeBc",
    }
    results = []
    for info in PARTS:
        p = info["part"]
        vdir = ROOT / "videos" / f"maths8_p2_ch7_part{p}_16x9"
        video_path = vdir / "final.mp4"
        thumb_path = ARTIFACTS / f"ch7_part{p}_thumb.jpg"
        chapters = extract_chapters(vdir / "story.js")

        if p in already_yt:
            vid = already_yt[p]
            yt_url = f"https://www.youtube.com/watch?v={vid}"
            print(f"[YOUTUBE] Part {p} (already uploaded): {yt_url}", flush=True)
        else:
            desc_parts = [
                f"Class 8 Maths (NCERT Ganita Prakash Part-II) | Chapter 7: Area - Part {p} of 5",
                f"Topic: {info['topic']}",
                "",
                "Learn every concept, live geometric dissection, and full step-by-step exam-ready solutions directly from the NCERT Ganita Prakash Part-II textbook (with starred PYQs).",
                "",
                "Key Formulas Covered:",
                *[f"- {f}" for f in info["formulas"]],
                "",
                "Video Chapters (Timestamps):",
                *chapters,
                "",
                "#Class8Maths #GanitaPrakash #AreaClass8 #NCERTMaths #CBSEClass8 #MathsMadeEasy",
            ]
            desc = "\n".join(desc_parts)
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

    out_json = ARTIFACTS / "ch7_upload_results.json"
    out_json.write_text(json.dumps(results, indent=2))
    print(f"Saved {out_json}")


if __name__ == "__main__":
    main()