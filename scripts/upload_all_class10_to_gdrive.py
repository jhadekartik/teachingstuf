#!/usr/bin/env python3
"""
Organizes and uploads ALL finished Class 10 videos on the device to Google Drive
under:
  Teaching Videos/Class 10/<Subject>/<Chapter>/<Long_1080p | Shorts>/
Skips files that already exist with the same name in the target Drive folder.
"""
import argparse
import os
import sys
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gdrive_upload import ensure_folder_path, get_service
from googleapiclient.http import MediaFileUpload

ROOT = Path(__file__).resolve().parent.parent
VIDEOS = ROOT / "videos"


def classify_class10():
    """Return list of (local_path, drive_folder, drive_filename)."""
    items = []

    # 1. Top-level *_1080p.mp4 or *_16x9.mp4 Class 10 Maths / Science masters
    top_mp4s = sorted(VIDEOS.glob("*.mp4"))
    seen_stems = set()
    # Prefer _1080p.mp4 over _16x9.mp4 if both exist for same stem
    for p in top_mp4s:
        n = p.name
        if n.startswith(("maths_chapter", "science_chapter")):
            stem = n.replace("_1080p.mp4", "").replace("_masterclass_1080p.mp4", "").replace("_masterclass_16x9.mp4", "").replace("_16x9.mp4", "")
            if stem in seen_stems:
                continue
            # Check if a 1080p variant exists
            p1080 = VIDEOS / (stem + "_1080p.mp4")
            p_mc1080 = VIDEOS / (stem + "_masterclass_1080p.mp4")
            chosen = p_mc1080 if p_mc1080.exists() else (p1080 if p1080.exists() else p)
            seen_stems.add(stem)

            if n.startswith("maths_chapter1_"):
                ch = "Ch 1 - Real Numbers"
                subj = "Maths"
            elif n.startswith("maths_chapter6_"):
                ch = "Ch 6 - Progressions"
                subj = "Maths"
            elif n.startswith("maths_chapter7_"):
                ch = "Ch 7 - Coordinate Geometry"
                subj = "Maths"
            elif n.startswith("maths_chapter8_"):
                ch = "Ch 8 - Similar Triangles"
                subj = "Maths"
            elif n.startswith("maths_chapter9_"):
                ch = "Ch 9 - Tangents and Secants"
                subj = "Maths"
            elif n.startswith("maths_chapter10_"):
                ch = "Ch 10 - Mensuration"
                subj = "Maths"
            elif n.startswith("maths_chapter11_"):
                ch = "Ch 11 - Trigonometry"
                subj = "Maths"
            elif n.startswith("maths_chapter12_"):
                ch = "Ch 12 - Applications of Trigonometry"
                subj = "Maths"
            elif n.startswith("maths_chapter13_"):
                ch = "Ch 13 - Probability"
                subj = "Maths"
            elif n.startswith("maths_chapter14_"):
                ch = "Ch 14 - Statistics"
                subj = "Maths"
            elif n.startswith("science_chapter1_"):
                ch = "Ch 1 - Chemical Reactions and Equations"
                subj = "Science/Chemistry"
            elif n.startswith("science_chapter2_"):
                ch = "Ch 2 - Acids Bases and Salts"
                subj = "Science/Chemistry"
            else:
                continue
            items.append((chosen, f"Teaching Videos/Class 10/{subj}/{ch}/Long_1080p", chosen.name))

    # 2. Subdirectory final_pub.mp4 / final.mp4 for Class 10 directories
    dir_map = [
        ("maths_sets_", "Maths", "Ch 2 - Sets"),
        ("maths_polynomials_", "Maths", "Ch 3 - Polynomials"),
        ("maths_linear_equations_", "Maths", "Ch 4 - Pair of Linear Equations"),
        ("maths_chapter4_", "Maths", "Ch 4 - Pair of Linear Equations"),
        ("maths_chapter5_", "Maths", "Ch 5 - Quadratic Equations"),
        ("science_chapter3_", "Science/Chemistry", "Ch 3 - Metals and Non-metals"),
        ("science_chapter4_", "Science/Chemistry", "Ch 4 - Carbon and Its Compounds"),
        ("science_chapter5_", "Science/Biology", "Ch 5 - Life Processes"),
        ("science_chapter6_", "Science/Biology", "Ch 6 - Control and Coordination"),
        ("science_chapter7_", "Science/Biology", "Ch 7 - How Do Organisms Reproduce"),
        ("science_chapter8_", "Science/Biology", "Ch 8 - Heredity"),
        ("physics_ch9_", "Science/Physics", "Ch 9 - Light Reflection and Refraction"),
        ("physics_ch10_", "Science/Physics", "Ch 10 - Human Eye and Colourful World"),
        ("physics_ch11_", "Science/Physics", "Ch 11 - Electricity"),
        ("physics_ch12_", "Science/Physics", "Ch 12 - Magnetic Effects of Electric Current"),
        ("science_ch13_", "Science/Environment", "Ch 13 - Our Environment"),
        ("history_ch1_", "Social Studies/History", "Ch 1 - Rise of Nationalism in Europe"),
    ]
    for d in sorted(VIDEOS.iterdir()):
        if not d.is_dir():
            continue
        for prefix, subj, ch in dir_map:
            if d.name.startswith(prefix):
                cand = d / "final_pub.mp4"
                if not cand.exists():
                    cand = d / "final.mp4"
                if cand.exists() and cand.stat().st_size > 200_000:
                    sub = "Shorts" if "9x16" in d.name else "Long_1080p"
                    items.append((cand, f"Teaching Videos/Class 10/{subj}/{ch}/{sub}", f"{d.name}.mp4"))
                break

    # 3. Class 10 Shorts folders
    shorts_map = [
        ("short_ch2_", "Science/Chemistry", "Ch 2 - Acids Bases and Salts"),
        ("short_ch5_", "Science/Biology", "Ch 5 - Life Processes"),
        ("shorts_ch6_", "Science/Biology", "Ch 6 - Control and Coordination"),
        ("shorts_ch7_", "Science/Biology", "Ch 7 - How Do Organisms Reproduce"),
        ("shorts_ch8_", "Science/Biology", "Ch 8 - Heredity"),
        ("shorts_ch9_", "Science/Physics", "Ch 9 - Light Reflection and Refraction"),
        ("shorts_ch10_", "Science/Physics", "Ch 10 - Human Eye and Colourful World"),
        ("shorts_ch11_", "Science/Physics", "Ch 11 - Electricity"),
        ("shorts_ch12_", "Science/Physics", "Ch 12 - Magnetic Effects of Electric Current"),
        ("shorts_ch13_", "Science/Environment", "Ch 13 - Our Environment"),
    ]
    for d in sorted(VIDEOS.iterdir()):
        if not d.is_dir():
            continue
        for prefix, subj, ch in shorts_map:
            if d.name.startswith(prefix):
                all_dir = d / "ALL_SHORTS_MP4"
                if all_dir.exists():
                    for mp4 in sorted(all_dir.glob("*.mp4")):
                        items.append((mp4, f"Teaching Videos/Class 10/{subj}/{ch}/Shorts", mp4.name))
                else:
                    for mp4 in sorted(d.rglob("*.mp4")):
                        if mp4.name not in ("cut.mp4",) and "chunks" not in str(mp4) and "_body.mp4" not in mp4.name:
                            items.append((mp4, f"Teaching Videos/Class 10/{subj}/{ch}/Shorts", f"{d.name}_{mp4.name}" if mp4.name == "final.mp4" else mp4.name))
                break

    return items


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    items = classify_class10()
    print(f"Found {len(items)} Class 10 videos to organize & upload.")
    if args.dry_run:
        for src, folder, name in items:
            print(f"  {folder}/{name}  <-  {src.relative_to(ROOT)}")
        return

    service = get_service()
    folder_cache = {}
    for idx, (src, folder, name) in enumerate(items, 1):
        if folder not in folder_cache:
            folder_cache[folder] = ensure_folder_path(service, folder)
        fid = folder_cache[folder]
        q = f"name = '{name.replace(chr(39), chr(92)+chr(39))}' and '{fid}' in parents and trashed = false"
        existing = service.files().list(q=q, fields="files(id)").execute().get("files", [])
        if existing:
            print(f"[{idx}/{len(items)}] SKIP (already in Drive): {folder}/{name}", flush=True)
            continue
        media = MediaFileUpload(str(src), mimetype="video/mp4", resumable=True, chunksize=8 * 1024 * 1024)
        req = service.files().create(body={"name": name, "parents": [fid]}, media_body=media, fields="id,webViewLink")
        resp = None
        while resp is None:
            _, resp = req.next_chunk()
        print(f"[{idx}/{len(items)}] UPLOADED: {folder}/{name} -> {resp['webViewLink']}", flush=True)


if __name__ == "__main__":
    main()
