#!/usr/bin/env python3
"""Upload Class 7 Maths (Ganita Prakash Part-II) Chapter 6 (Constructions and Tilings) Parts 1-6 to YouTube & Google Drive."""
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
        "title": "Constructions and Tilings (Perpendicular Bisector & 90°) Class 7 Maths | Ganita Prakash Ch 6 (Part 1)",
        "topic": "Sec 6.1 Eyes Symmetry (AX=AY=BX=BY), Perpendicular Bisector Congruence Proof (SSS & SAS), Equidistance Theorem, Compass Steps, p. 140 Figure it Out Q1-Q4, 90° Angle at Point O, & Sulba-Sutras Rope Method + p. 142 Q1-Q2 (pp. 136-142)",
        "formulas": [
            "Perpendicular Bisector Proof: ΔABX ≅ ΔABY (SSS) -> ΔAOX ≅ ΔAOY (SAS) -> OX = OY & ∠AOX = 90°",
            "Equidistance Theorem: Any point equidistant from X & Y (AX = AY) lies on the perpendicular bisector",
            "p. 140 Radii Rule: Top & bottom arc pairs can have different radii (r1 != r2), but each pair MUST match!"
        ],
        "tags": [
            "Constructions and Tilings Class 7", "Class 7 Maths Part 2 Chapter 6", "Ganita Prakash Part 2 Ch 6",
            "Perpendicular Bisector Class 7 Maths", "Sulba Sutras Rope Construction", "Figure it Out p 140 Class 7",
            "Construct 90 Degree Angle Compass", "Eyes Construction Class 7", "NCERT Class 7 Maths New Book",
            "CBSE Class 7 Maths", "Class 7 Maths PYQ", "Constructions and Tilings Part 1",
            "Ganita Prakash Class 7", "NCERT Solutions Class 7", "Step by Step Maths"
        ],
    },
    {
        "part": 2,
        "title": "Angle Bisection, Copying Angles & Parallel Lines Class 7 Maths | Ganita Prakash Ch 6 (Part 2)",
        "topic": "Angle Bisection & SSS Proof (ΔOBC ≅ ΔOAC), 45° & 8-Petal Design, p. 144-145 Figure it Out Q1-Q6 (65.5° Trap, Rope Bisector, Max Petals in Square), Copying an Angle (ΔABC ≅ ΔXYZ), Constructing Parallel Lines via Corresponding Angles & p. 148 Q1-Q2 (pp. 143-148)",
        "formulas": [
            "Angle Bisector Proof: OB = OA, BC = AC, OC = OC -> ΔOBC ≅ ΔOAC (SSS) -> ∠BOC = ∠AOC",
            "65.5° Trap: Repeated bisections of 60°/90° give multiples of 15°/2^k — 65.5° CANNOT be constructed!",
            "Parallel Lines: Copy corresponding angle using compass chord CD -> Equal corresponding angles => m || n"
        ],
        "tags": [
            "Angle Bisector Class 7 Maths", "Construct Parallel Lines Compass Class 7", "Copy an Angle Class 7",
            "65.5 Degree Angle Constructible Trap", "Constructions and Tilings Part 2", "Class 7 Maths Part 2 Chapter 6",
            "Ganita Prakash Part 2 Ch 6", "Figure it Out p 144 p 148 Class 7", "NCERT Class 7 Maths New Book",
            "CBSE Class 7 Maths", "Class 7 Maths PYQ", "8 Pointed Star Compass",
            "Ganita Prakash Solutions", "Exam Ready Maths", "Step by Step Maths"
        ],
    },
    {
        "part": 3,
        "title": "Arch Designs, Regular Hexagon (360° Rule) & 60°/30°/15° Class 7 Maths | Ganita Prakash Ch 6 (Part 3)",
        "topic": "Trefoil Arch (Red Fort) & Pointed Arch (Fig. 6.11), Regular Hexagon via 6 Equilateral Triangles (6 x 60° = 360°), 70° Gap Puzzle (∠AOI = 50°), Constructing 60°, 120°, 30°, 15° & 6-Pointed Star, and pp. 154-155 Figure it Out Q1-Q4 (Perpendicular from External Point P) (pp. 149-155)",
        "formulas": [
            "Regular Hexagon: 6 x 60° = 360° around centre O; interior angle = 60° + 60° = 120°",
            "60° & 120°: Equilateral ΔABC gives 60°, straight-line supplement gives 120°",
            "Perpendicular from External Point P: Cut line l at A, B (PA=PB), bisect chord AB at Q -> PQ ⊥ l"
        ],
        "tags": [
            "Regular Hexagon Compass Class 7", "Construct 60 30 15 Degree Angles", "Perpendicular From External Point P",
            "Trefoil Arch Pointed Arch Class 7", "6 Pointed Star Geometry Class 7", "Constructions and Tilings Part 3",
            "Class 7 Maths Part 2 Chapter 6", "Ganita Prakash Part 2 Ch 6", "Figure it Out p 154 p 155 Class 7",
            "NCERT Class 7 Maths New Book", "CBSE Class 7 Maths", "Class 7 Maths PYQ",
            "Ganita Prakash Class 7", "Exam Ready Maths", "Step by Step Maths"
        ],
    },
    {
        "part": 4,
        "title": "Tangrams & 2x1 Domino Grid Tiling Parity Class 7 Maths | Ganita Prakash Ch 6 (Part 4)",
        "topic": "Sec 6.2 Chinese Tangrams (7 Pieces A-G & Arrow), p. 156 Figure it Out 10 Tangram Silhouettes, Tiling Rectangular Grids with 2x1 Dominoes (4x6, 4x7 vs 5x7 Odd-Area Proof), General m x n Grid Rules, & p. 158 Math Talk 5x3 Minus Corner vs Top-Middle (pp. 155-158)",
        "formulas": [
            "Tangrams: All 7 pieces (A-G) rearrange with zero gaps/overlaps preserving total square area",
            "m x n Domino Tiling: Tileable with 2x1 dominoes IF AND ONLY IF at least one of m or n is EVEN",
            "5x7 Parity Proof: Area = 35 (Odd), while k dominoes cover 2k (Even) squares -> IMPOSSIBLE!"
        ],
        "tags": [
            "Tangrams Class 7 Maths", "2x1 Domino Tiling Class 7", "m x n Grid Tiling Parity",
            "Constructions and Tilings Part 4", "Class 7 Maths Part 2 Chapter 6", "Ganita Prakash Part 2 Ch 6",
            "Figure it Out p 156 p 158 Class 7", "5x3 Grid Tiling Math Talk", "NCERT Class 7 Maths New Book",
            "CBSE Class 7 Maths", "Class 7 Maths PYQ", "Ganita Prakash Solutions",
            "Exam Ready Maths", "Step by Step Maths", "Geometric Tiling Class 7"
        ],
    },
    {
        "part": 5,
        "title": "Checkerboard Invariant & Tiling the Entire Plane (n=3,4,6) Class 7 Maths | Ch 6 (Part 5)",
        "topic": "Checkerboard Colouring Invariant (Figs. 6.13-6.14: 8 White vs 6 Black Proof), p. 160 Math Talk Non-Tileable 5x3 Removals, p. 160 Figure it Out Q1 (L-Trominoes) & Q2 (7x7 Minus Corner = 48 Sq), Tiling the Entire Plane (Only Regular n=3,4,6), Escher, 2023 Aperiodic Tile & Honeycombs (pp. 159-162)",
        "formulas": [
            "Checkerboard Invariant: Every 2x1 domino covers 1 Black + 1 White -> Must have Equal B & W squares!",
            "Plane Tiling Rule: 360° / Interior Angle must be a whole number -> ONLY n=3 (60°), n=4 (90°), n=6 (120°)!",
            "Honeycombs: Hexagons tile with zero wasted space & minimum wax perimeter"
        ],
        "tags": [
            "Checkerboard Colouring Invariant Class 7", "Tiling the Plane Regular Polygons", "Why Pentagon Cannot Tile Plane",
            "Escher Tiling Class 7 Maths", "Honeycomb Hexagon Geometry", "Constructions and Tilings Part 5",
            "Class 7 Maths Part 2 Chapter 6", "Ganita Prakash Part 2 Ch 6", "Figure it Out p 160 Class 7",
            "NCERT Class 7 Maths New Book", "CBSE Class 7 Maths", "Class 7 Maths PYQ",
            "Ganita Prakash Class 7", "Exam Ready Maths", "Step by Step Maths"
        ],
    },
    {
        "part": 6,
        "title": "75°/105°, Parallel Algebra, Mutilated Chessboard PYQs & Summary | Ganita Prakash Ch 6 (Part 6)",
        "topic": "3 Classic CBSE/KV Exam PYQs: (1) Construct 75° & 105° Using Ruler & Compass, (2) Parallel Line Through External P + Transversal Equation (3x+10° = 5x-30° -> x=20°), (3) Mutilated 8x8 Chessboard (62 Squares -> 30W != 32B Impossible!), & Chapter 6 Master Summary (p. 163)",
        "formulas": [
            "75° = 60° + 15° (bisect 60°-90°)  |  105° = 90° + 15° (bisect 90°-120°)",
            "Parallel Transversal: Equal corresponding angles -> 3x + 10 = 5x - 30 -> x = 20° (70°)",
            "Mutilated 8x8 Chessboard: Opposite corners share the same colour -> 30W != 32B -> IMPOSSIBLE!"
        ],
        "tags": [
            "Constructions and Tilings Part 6", "Construct 75 and 105 Degree Angles", "Mutilated Chessboard Domino Proof",
            "Constructions and Tilings PYQs Class 7", "Parallel Line Construction PYQ", "Class 7 Maths Part 2 Chapter 6",
            "Ganita Prakash Part 2 Ch 6", "NCERT Class 7 Maths New Book", "CBSE Class 7 Maths",
            "Class 7 Maths PYQ", "Constructions and Tilings Summary", "Full Chapter Revision",
            "Geometric Constructions Class 7", "Exam Ready Maths", "Step by Step Maths"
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
    base_drive_folder = "Teaching Videos/Class 7/Maths/Ganita Prakash Part 2/Ch 6 - Constructions and Tilings"

    results = []
    for info in PARTS:
        p = info["part"]
        vdir = ROOT / "video_code_projects" / "Class 7" / f"maths7_p2_ch6_part{p}_16x9"
        video_path = vdir / "final.mp4"
        thumb_path = ARTIFACTS / f"ch7_p2_6_part{p}_thumb.jpg"
        assert video_path.exists(), f"Missing video: {video_path}"
        assert thumb_path.exists(), f"Missing thumbnail: {thumb_path}"

        chapters = extract_chapters(vdir / "slides_meta.json")
        desc_parts = [
            f"Class 7 Maths (NCERT Ganita Prakash Part-II) | Chapter 6: Constructions and Tilings - Part {p} of 6",
            f"Topic: {sanitize_text(info['topic'])}",
            "",
            "Learn every concept with our See → Feel → Solve pedagogy, Manim-style 3D Extruded Prisms, Animated Compass & Ruler Constructions, Tangrams, Checkerboard Parity Proofs, Regular & Escher Tilings, 3 Classic PYQs, and full step-by-step exam-ready solutions from NCERT Ganita Prakash Part-II.",
            "",
            "CHAPTER TIMESTAMPS / SLIDES:",
            *chapters,
            "",
            "KEY FORMULAS & PROOFS IN THIS PART:",
            *[f"- {sanitize_text(f)}" for f in info.get("formulas", [])],
            "",
            "#Class7Maths #GanitaPrakash #ConstructionsAndTilings #GeometryClass7 #NCERTMaths #CBSEClass7",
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
            remote_video_name = f"Class7_Maths_Part2_Ch6_Part{p}_1080p.mp4"
            remote_thumb_name = f"Class7_Maths_Part2_Ch6_Part{p}_thumb.jpg"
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

    out_json = ARTIFACTS / "ch7_p2_6_upload_results.json"
    out_json.write_text(json.dumps(results, indent=2), encoding="utf-8")
    print(f"Saved {out_json}", flush=True)


if __name__ == "__main__":
    main()
