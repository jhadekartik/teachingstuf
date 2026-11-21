#!/usr/bin/env python3
"""Upload Class 7 Maths (Ganita Prakash) Chapter 5 Parts 1-6 to YouTube (SEO-optimized) & Google Drive."""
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
        "title": "Parallel and Intersecting Lines Class 7 Maths | NCERT Ganita Prakash Ch 5 (Part 1) | Linear Pairs & VOA",
        "topic": "Across the Line (Fig 5.1-5.2), Linear Pairs (180 deg) & Vertically Opposite Angles Proof, Fig 5.3, Perpendicular Lines (90 deg), Between Lines (Fig 5.5) & Real-Life Parallels (Fig 5.6) (pp. 106-110)",
        "formulas": [
            "Linear Pair Rule: Adjacent angles on a straight line always sum to 180 deg",
            "Vertically Opposite Angles (VOA): Always equal when two lines intersect",
            "Perpendicular Lines: Intersect at 90 deg (four equal right angles = 360 deg)"
        ],
        "tags": [
            "Parallel and Intersecting Lines Class 7", "Class 7 Maths Chapter 5", "Ganita Prakash Class 7 Ch 5",
            "NCERT Class 7 Maths Chapter 5", "Linear Pairs Class 7", "Vertically Opposite Angles Proof",
            "Perpendicular Lines Class 7", "Fig 5.5 Class 7 Maths", "CBSE Class 7 Maths",
            "NCERT Solutions Class 7 Maths", "Lines and Angles Class 7", "Class 7 Maths New Syllabus",
            "Class 7 Maths PYQ", "Ganita Prakash Chapter 5", "Parallel Lines Definition"
        ],
    },
    {
        "part": 2,
        "title": "Live Paper Folding & Notations Class 7 Maths | Ganita Prakash Ch 5 (Part 2) | Dot Grid Q1-Q5",
        "topic": "Live Paper Folding Activity 2 (Fig 5.7, 2^n + 1 rule), Triangle Corner Fold Motion (Fig 5.8), Parallel & 90 deg Notations (Fig 5.9), and Figure it Out Q1-Q5 (pp. 111-114)",
        "formulas": [
            "Paper Folding Parallel Lines Pattern after n folds = 2^n + 1",
            "Parallel Notation: Matching arrows (> with >, >> with >>); 90 deg Square Symbol",
            "Dot-Grid Perpendicular Slope Trick: (dx, dy) becomes (-dy, dx)"
        ],
        "tags": [
            "Parallel and Intersecting Lines Class 7", "Class 7 Maths Chapter 5 Part 2", "Ganita Prakash Ch 5",
            "Paper Folding Parallel Lines", "Fig 5.7 Fig 5.8 Class 7", "Parallel Line Notations",
            "Dot Paper Perpendicular Lines", "Figure it Out Class 7 Ch 5", "CBSE Class 7 Maths",
            "NCERT Class 7 Maths", "Lines and Angles Activity", "Class 7 Maths PYQ",
            "Ganita Prakash Chapter 5 Solutions", "Geometry Notations Class 7", "Origami Parallel Lines"
        ],
    },
    {
        "part": 3,
        "title": "Transversals & Corresponding Angles Class 7 Maths | Ganita Prakash Ch 5 (Part 3) | Set Square Construction",
        "topic": "Transversals (Fig 5.14, max 4 distinct angles), Corresponding Angles (F-Shape) & Activity 3, Tracing Paper Proof (Activity 4-5), Sliding Set Square & Paper-Fold Parallel Through Point A (pp. 115-120)",
        "formulas": [
            "Transversal cutting two lines forms 8 angles with a maximum of 4 distinct measures",
            "Corresponding Angles (F-shape) are equal IF AND ONLY IF lines are parallel",
            "If two lines are perpendicular to the same line t, they are parallel (90 deg = 90 deg)"
        ],
        "tags": [
            "Transversals Class 7 Maths", "Corresponding Angles Class 7", "Class 7 Maths Chapter 5 Part 3",
            "Ganita Prakash Class 7 Ch 5", "Set Square Parallel Lines", "Parallel Line Through Point A",
            "Tracing Paper Proof Geometry", "F Shape Angles", "CBSE Class 7 Maths",
            "NCERT Class 7 Maths Chapter 5", "Class 7 Maths PYQ", "Transversal 8 Angles",
            "Geometry Construction Class 7", "Ganita Prakash Chapter 5", "Lines and Angles"
        ],
    },
    {
        "part": 4,
        "title": "Alternate & Co-Interior Angles Class 7 Maths | Ganita Prakash Ch 5 (Part 4) | Examples 1-4",
        "topic": "Alternate Angles (Z-Shape) Proof & Activity 6, Co-Interior Angles Sum = 180 deg Proof, and Worked Examples 1, 2, 3, and 4 (pp. 120-122)",
        "formulas": [
            "Alternate Interior Angles (Z-shape) on parallel lines are ALWAYS equal",
            "Co-Interior Angles (C/U-shape) on same side of transversal ALWAYS sum to 180 deg",
            "Parallelism Test: Unequal corresponding/alternate angles prove lines are NOT parallel"
        ],
        "tags": [
            "Alternate Interior Angles Class 7", "Co Interior Angles Class 7", "Class 7 Maths Chapter 5 Part 4",
            "Ganita Prakash Class 7 Ch 5", "Z Shape C Shape Angles", "Class 7 Maths Examples Ch 5",
            "NCERT Class 7 Maths Chapter 5", "CBSE Class 7 Maths", "Parallel Lines Proof Class 7",
            "Class 7 Maths PYQ", "Ganita Prakash Chapter 5", "Transversal Angle Proofs",
            "Interior Angles Sum 180", "Lines and Angles Class 7", "Exam Ready Geometry"
        ],
    },
    {
        "part": 5,
        "title": "Figure It Out Q1 (All 10 Subparts a-j) Class 7 Maths | Ganita Prakash Ch 5 (Part 5) | Complete Solutions",
        "topic": "Figure it Out Q1 Fig 5.30 (p. 123) — All 10 Subparts (a) to (j) solved step-by-step on dedicated slides: a=48, b=52, c=81, d=99, e=69, f=48, g=122, h=75, i=54, j=97 deg",
        "formulas": [
            "Corresponding Angles (F-shape) on parallel lines are equal",
            "Alternate Interior Angles (Z-shape) on parallel lines are equal",
            "Linear Pairs and Co-Interior Angles sum to 180 deg"
        ],
        "tags": [
            "Figure it Out Q1 Class 7 Ch 5", "Fig 5.30 Class 7 Maths", "Class 7 Maths Chapter 5 Part 5",
            "Ganita Prakash Class 7 Ch 5", "NCERT Class 7 Maths Chapter 5", "Class 7 Maths Solutions p 123",
            "Parallel Lines Practice Questions", "CBSE Class 7 Maths", "Class 7 Maths PYQ",
            "Transversal Angle Numericals", "Ganita Prakash Chapter 5", "Find Marked Angles Class 7",
            "Lines and Angles Exercise", "Exam Solutions Class 7", "Step by Step Maths"
        ],
    },
    {
        "part": 6,
        "title": "Figure It Out Q2-Q6 & Zig-Zag PYQs Class 7 Maths | Ganita Prakash Ch 5 (Part 6) | Full Chapter Summary",
        "topic": "Figure it Out Q2(i-iv), Q3(i-ii), Q4 (Fig 5.33), Q5 (Fig 5.34), Q6 Zig-Zag Auxiliary Lines (Fig 5.35, 108 deg), Top Algebraic CBSE PYQs, Sec 5.9 Parallel Illusions & Chapter 5 Summary (pp. 124-126)",
        "formulas": [
            "Zig-Zag Auxiliary Parallel Line Method: Split turning angles via Alternate Interior Angles",
            "Right Triangle Acute Angles Sum = 90 deg",
            "Algebraic PYQs: Co-Interior = 180 deg | Alternate Interior = Equal"
        ],
        "tags": [
            "Class 7 Maths Chapter 5 Part 6", "Ganita Prakash Class 7 Ch 5", "Figure it Out Q2 Q3 Q4 Q5 Q6",
            "Zig Zag Parallel Lines Class 7", "Fig 5.35 Class 7 Maths", "Parallel Illusions Class 7",
            "Algebraic Parallel Lines PYQ", "CBSE Class 7 Maths", "NCERT Class 7 Maths Chapter 5",
            "Class 7 Maths Chapter 5 Summary", "Class 7 Maths PYQ", "Ganita Prakash Chapter 5",
            "4 Mark Geometry Question", "Lines and Angles Full Chapter", "Exam Ready Solutions"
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
    base_drive_folder = "Teaching Videos/Class 7/Maths/Ganita Prakash/Ch 5 - Parallel and Intersecting Lines"

    already_yt = {
        1: ("5ap59EiEyBs", "https://drive.google.com/file/d/1N6K2QKykQK-YDx9Gve1crlp2F6lyWGEk/view?usp=drivesdk"),
        2: ("cQV51_zlfwk", None),
    }

    results = []
    for info in PARTS:
        p = info["part"]
        vdir = ROOT / "video_code_projects" / "Class 7" / f"maths7_ch5_part{p}_16x9"
        video_path = vdir / "final.mp4"
        thumb_path = ARTIFACTS / f"ch7_5_part{p}_thumb.jpg"
        assert video_path.exists(), f"Missing video: {video_path}"
        assert thumb_path.exists(), f"Missing thumbnail: {thumb_path}"

        if p in already_yt and already_yt[p][1]:
            vid, gd_url = already_yt[p]
            yt_url = f"https://www.youtube.com/watch?v={vid}"
            print(f"[SKIP] Part {p} already uploaded: {yt_url} | {gd_url}", flush=True)
            results.append({"part": p, "title": info["title"], "youtube_id": vid, "youtube_url": yt_url, "gdrive_video": gd_url})
            continue

        if p in already_yt:
            vid = already_yt[p][0]
            yt_url = f"https://www.youtube.com/watch?v={vid}"
            print(f"[YOUTUBE] Part {p} (already uploaded): {yt_url}", flush=True)
        else:
            chapters = extract_chapters(vdir / "slides_meta.json")
            desc_parts = [
                f"Class 7 Maths (NCERT Ganita Prakash) | Chapter 5: Parallel and Intersecting Lines - Part {p} of 6",
                f"Topic: {sanitize_text(info['topic'])}",
                "",
                "Learn every concept with our See → Feel → Solve pedagogy, live paper-folding & set-square animations, and full step-by-step exam-ready solutions directly from NCERT Ganita Prakash.",
                "",
                "★ CHAPTER TIMESTAMPS / SLIDES:",
                *chapters,
                "",
                "★ KEY FORMULAS & RULES IN THIS PART:",
                *[f"• {sanitize_text(f)}" for f in info.get("formulas", [])],
                "",
                "#Class7Maths #GanitaPrakash #ParallelAndIntersectingLines #NCERTMaths #CBSEClass7",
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

        remote_video_name = f"Class7_Maths_Ch5_Part{p}_1080p.mp4"
        remote_thumb_name = f"Class7_Maths_Ch5_Part{p}_thumb.jpg"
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

    out_json = ARTIFACTS / "ch7_5_upload_results.json"
    out_json.write_text(json.dumps(results, indent=2), encoding="utf-8")
    print(f"Saved {out_json}", flush=True)


if __name__ == "__main__":
    main()
