#!/usr/bin/env python3
"""Upload Class 7 Maths (Ganita Prakash Part-II) Chapter 1 (Geometric Twins) Parts 1-6 to YouTube & Google Drive."""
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
        "title": "Geometric Twins (Congruence) Class 7 Maths | Ganita Prakash Part 2 Ch 1 (Part 1) | p.1-4",
        "topic": "Sec 1.1 Geometric Twins (Signboard Tick Mystery), Superimposition (Slide, Rotate & Flip), and Figure it Out p.3-4 Q1, Q2 (3D Droplets, Clouds, Starbursts, Leaves), Q3(a-b) Circles & Rectangles, Q4 Y-Figures (pp. 1-4)",
        "formulas": [
            "Congruent Figures = EXACT same SHAPE and SIZE (superimpose 100% by sliding, rotating, or flipping)",
            "Circles: Congruent IF AND ONLY IF they have the same RADIUS (r1 = r2)",
            "Rectangles: Congruent IF AND ONLY IF both Length and Breadth match (l1 = l2 and b1 = b2)"
        ],
        "tags": [
            "Geometric Twins Class 7", "Class 7 Maths Part 2 Chapter 1", "Ganita Prakash Part 2 Ch 1",
            "Congruence of Triangles Class 7", "Superimposition Geometry Class 7", "Figure it Out p 3 Class 7",
            "Congruent Circles and Rectangles", "NCERT Class 7 Maths New Book", "CBSE Class 7 Maths",
            "Class 7 Maths PYQ", "Geometric Twins Part 1", "NCERT Solutions Class 7 Maths",
            "Congruence Class 7", "Ganita Prakash Class 7", "Step by Step Maths"
        ],
    },
    {
        "part": 2,
        "title": "SSS Congruence Compass Circles & Vertex Order Class 7 Maths | Ganita Prakash Part 2 Ch 1 (Part 2)",
        "topic": "Sec 1.2 SSS Congruence (Meera & Rabia's Compass Circles ΔABE ≅ ΔABF), Exact Vertex Correspondence (ΔABC ≅ ΔXYZ), Fig. 1.1 Rectangle Cutout, p.8-9 Q1-Q4 (Kite & Arrowhead), Why AAA Fails & PYQ CPCT (pp. 4-10)",
        "formulas": [
            "SSS (Side-Side-Side): All 3 sides of one triangle equal to 3 sides of another -> Congruent!",
            "Vertex Order Matters: Corresponding vertices MUST match 1st-to-1st, 2nd-to-2nd, 3rd-to-3rd",
            "AAA Trap: Equal angles give SIMILAR triangles (same shape, different sizes) — NOT Congruent!"
        ],
        "tags": [
            "SSS Congruence Class 7", "Compass Circles ABE ABF Class 7", "Vertex Correspondence Triangles",
            "Geometric Twins Part 2", "Class 7 Maths Part 2 Chapter 1", "Ganita Prakash Part 2 Ch 1",
            "Why AAA Fails Congruence", "Kite Proof Class 7 Maths", "Figure it Out p 8 p 9 Class 7",
            "CPCT Class 7 Maths", "NCERT Class 7 Maths New Book", "CBSE Class 7 Maths",
            "Class 7 Maths PYQ", "Congruence of Triangles", "Exam Ready Maths"
        ],
    },
    {
        "part": 3,
        "title": "SAS, Why SSA Fails & ASA Congruence Proofs Class 7 Maths | Ganita Prakash Part 2 Ch 1 (Part 3)",
        "topic": "SAS Congruence (Two Sides + Included Angle), Why SSA Fails (4 cm Arc cuts 30 deg Ray Twice at R & S), ASA Congruence (2 Angles + Included Side), Bowtie Proof & p.13-14 Q1-Q4 (pp. 10-14)",
        "formulas": [
            "SAS (Side-Angle-Side): Two sides and the INCLUDED (sandwiched) angle must match",
            "SSA Fails: A non-included angle can produce 2 different triangles (ambiguous case)",
            "ASA (Angle-Side-Angle): Two angles and the INCLUDED side between them guarantee congruence"
        ],
        "tags": [
            "SAS Congruence Class 7", "ASA Congruence Class 7", "Why SSA Fails Class 7",
            "Geometric Twins Part 3", "Class 7 Maths Part 2 Chapter 1", "Ganita Prakash Part 2 Ch 1",
            "Bowtie Triangle Proof Class 7", "Figure it Out p 13 p 14 Class 7", "Overlapping Triangles ASA",
            "NCERT Class 7 Maths New Book", "CBSE Class 7 Maths", "Class 7 Maths PYQ",
            "Included Angle SAS", "Congruence of Triangles Class 7", "Step by Step Solutions"
        ],
    },
    {
        "part": 4,
        "title": "AAS, RHS, Isosceles & Equilateral 60 deg Proof Class 7 Maths | Ganita Prakash Part 2 Ch 1 (Part 4)",
        "topic": "Fig 1.2 AAS Congruence (Angle Sum 180 deg -> ASA), RHS Congruence (90 deg + Hypotenuse + Leg), 5 Valid Rules vs 2 Traps, Sec 1.3 Isosceles Base-Angles Proof, Equilateral 60 deg Proof, Real Life & SAS vs RHS Trap (pp. 14-19)",
        "formulas": [
            "AAS (Angle-Angle-Side): Two angles + corresponding non-included side -> Congruent (via 180 deg Angle Sum)",
            "RHS (Right-Hypotenuse-Side): 90 deg angle + Hypotenuse (opposite 90 deg) + 1 Leg -> Congruent",
            "Isosceles Theorem: Angles opposite equal sides are ALWAYS equal | Equilateral Triangle: 60 deg each"
        ],
        "tags": [
            "AAS Congruence Class 7", "RHS Congruence Class 7", "Isosceles Triangle Theorem Class 7",
            "Equilateral Triangle 60 Degree Proof", "Geometric Twins Part 4", "Class 7 Maths Part 2 Chapter 1",
            "Ganita Prakash Part 2 Ch 1", "5 Congruence Rules vs AAA SSA", "SAS vs RHS Exam Trap",
            "NCERT Class 7 Maths New Book", "CBSE Class 7 Maths", "Class 7 Maths PYQ",
            "Howrah Bridge Truss Congruence", "Congruence Proofs Class 7", "Exam Ready Maths"
        ],
    },
    {
        "part": 5,
        "title": "Figure it Out p.20 Q1, Q2(a-e) & Q3 Parallel Proof Class 7 Maths | Ganita Prakash Part 2 Ch 1 (Part 5)",
        "topic": "Complete p.20 Figure it Out Solutions: Q1 (ΔAIR ≅ ΔFLY Corresponding Parts), Q2(a) SSS, Q2(b) SAS, Q2(c) RHS, Q2(d) AAS, Q2(e) SSA Trap, and Q3 Proving AB || CD via SAS + Alternate Interior Angles (p. 20)",
        "formulas": [
            "CPCT: Corresponding Parts of Congruent Triangles are ALWAYS equal",
            "Parallel Lines Proof: Equal Alternate Interior Angles (∠OAB = ∠ODC) prove AB || CD",
            "Exam Check: Always verify whether the given angle is INCLUDED (SAS) or NON-INCLUDED (SSA trap)"
        ],
        "tags": [
            "Figure it Out p 20 Class 7", "Geometric Twins Part 5", "Class 7 Maths Part 2 Chapter 1",
            "Ganita Prakash Part 2 Ch 1", "Prove AB Parallel CD Class 7", "ΔAIR ΔFLY Congruence",
            "SSS SAS ASA AAS RHS Practice", "SSA Trap Question Class 7", "NCERT Class 7 Maths New Book",
            "CBSE Class 7 Maths", "Class 7 Maths PYQ", "Full Exercise Solutions Class 7",
            "CPCT Questions Class 7", "Ganita Prakash Solutions", "Step by Step Maths"
        ],
    },
    {
        "part": 6,
        "title": "p.21-23 Q4-Q6, Circle Radii & 5x5 L-Tetromino Puzzle Class 7 Maths | Ganita Prakash Part 2 Ch 1 (Part 6)",
        "topic": "Figure it Out pp. 21-23 Q4 (Square Congruent in 2 Ways, Isosceles = 2 vs Equilateral = 6 Ways), Q5 (Circle Centre A 120 deg -> 30, 30), Q6 (Mega Congruence Grid), Chapter Summary Mindmap & p.23 5x5 Puzzle Time (6 Congruent L-Tetrominoes)",
        "formulas": [
            "Square Diagonal: ΔABC ≅ ΔADC (Flip) AND ΔABC ≅ ΔCDA (180 deg Rotate) — 2 valid ways",
            "Circle Radii Triangle: Radii of the same circle are equal (AB = AC) -> Isosceles triangle",
            "p.23 5x5 Puzzle: 24 white squares ÷ 6 congruent pieces = 4 squares each (6 Congruent L-Tetrominoes)"
        ],
        "tags": [
            "Figure it Out p 21 Class 7", "5x5 L Tetromino Puzzle Class 7", "Puzzle Time p 23 Ganita Prakash",
            "Geometric Twins Part 6", "Class 7 Maths Part 2 Chapter 1", "Ganita Prakash Part 2 Ch 1",
            "Mega Congruence Grid Q6 Class 7", "Circle Centre 120 Degree Triangle", "Square Diagonal 2 Ways Congruence",
            "Geometric Twins Chapter Summary", "NCERT Class 7 Maths New Book", "CBSE Class 7 Maths",
            "Class 7 Maths PYQ", "Ganita Prakash Chapter 1", "Full Chapter Revision Class 7"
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


def get_or_create_playlist(yt, title: str, description: str) -> str:
    req = yt.playlists().list(part="snippet", mine=True, maxResults=50)
    resp = req.execute()
    for item in resp.get("items", []):
        if item["snippet"]["title"] == title:
            return item["id"]
    created = yt.playlists().insert(
        part="snippet,status",
        body={
            "snippet": {"title": title, "description": description, "defaultLanguage": "en-IN"},
            "status": {"privacyStatus": "public"},
        },
    ).execute()
    return created["id"]


def main():
    yt = get_authenticated_service()
    check_channel(yt)
    try:
        gd = get_gdrive_service()
    except Exception as ge:
        print(f"[WARN] Google Drive auth expired/skipped (continuing YouTube upload): {ge}", flush=True)
        gd = None
    base_drive_folder = "Teaching Videos/Class 7/Maths/Ganita Prakash Part 2/Ch 1 - Geometric Twins"

    playlist_id = None
    try:
        playlist_id = get_or_create_playlist(
            yt,
            "Class 7 Maths (Part 2) | Ch 1: Geometric Twins (Ganita Prakash)",
            "Complete NCERT Ganita Prakash Part-II Chapter 1 (Geometric Twins / Congruence of Triangles) in 6 parts with 3D animations and full exam-ready step-by-step solutions.",
        )
        print(f"[PLAYLIST] ID: {playlist_id}", flush=True)
    except Exception as pe:
        print(f"[WARN] Playlist creation/lookup skipped: {pe}", flush=True)

    results = []
    for info in PARTS:
        p = info["part"]
        vdir = ROOT / "video_code_projects" / "Class 7" / f"maths7_p2_ch1_part{p}_16x9"
        video_path = vdir / "final.mp4"
        thumb_path = ARTIFACTS / f"ch7_p2_1_part{p}_thumb.jpg"
        assert video_path.exists(), f"Missing video: {video_path}"
        assert thumb_path.exists(), f"Missing thumbnail: {thumb_path}"

        chapters = extract_chapters(vdir / "slides_meta.json")
        desc_parts = [
            f"Class 7 Maths (NCERT Ganita Prakash Part-II) | Chapter 1: Geometric Twins - Part {p} of 6",
            f"Topic: {sanitize_text(info['topic'])}",
            "",
            "Learn every concept with our See → Feel → Solve pedagogy, Manim-style 3D extruded crystal triangles, compass circles, and full step-by-step exam-ready solutions from NCERT Ganita Prakash Part-II.",
            "",
            "CHAPTER TIMESTAMPS / SLIDES:",
            *chapters,
            "",
            "KEY FORMULAS & RULES IN THIS PART:",
            *[f"- {sanitize_text(f)}" for f in info.get("formulas", [])],
            "",
            "#Class7Maths #GanitaPrakash #GeometricTwins #CongruenceOfTriangles #NCERTMaths #CBSEClass7",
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

        if playlist_id:
            try:
                yt.playlistItems().insert(
                    part="snippet",
                    body={"snippet": {"playlistId": playlist_id, "resourceId": {"kind": "youtube#video", "videoId": vid}}},
                ).execute()
            except Exception as pie:
                print(f"[WARN] Part {p} playlist add skipped: {pie}", flush=True)

        yt_url = f"https://www.youtube.com/watch?v={vid}"
        print(f"[YOUTUBE] Part {p}: {yt_url}", flush=True)

        gd_vid_link, gd_th_link = None, None
        if gd is not None:
            remote_video_name = f"Class7_Maths_Part2_Ch1_Part{p}_1080p.mp4"
            remote_thumb_name = f"Class7_Maths_Part2_Ch1_Part{p}_thumb.jpg"
            gd_res = gdrive_upload_file(gd, video_path, base_drive_folder, make_public=False, remote_name=remote_video_name)
            gd_thumb = gdrive_upload_file(gd, thumb_path, base_drive_folder, make_public=False, remote_name=remote_thumb_name)
            gd_vid_link, gd_th_link = gd_res["webViewLink"], gd_thumb["webViewLink"]
            print(f"[GDRIVE]  Part {p}: {gd_vid_link}", flush=True)

        results.append({
            "part": p,
            "title": info["title"],
            "youtube_id": vid,
            "youtube_url": yt_url,
            "playlist_id": playlist_id,
            "gdrive_video": gd_vid_link,
            "gdrive_thumb": gd_th_link,
        })

    out_json = ARTIFACTS / "ch7_p2_1_upload_results.json"
    out_json.write_text(json.dumps(results, indent=2), encoding="utf-8")
    print(f"Saved {out_json}", flush=True)


if __name__ == "__main__":
    main()
