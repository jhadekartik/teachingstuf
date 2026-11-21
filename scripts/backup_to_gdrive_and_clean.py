#!/usr/bin/env python3
"""Back up all code from video_code_projects/ + missing 48 Class 7 1080p MP4s to Google Drive, then clean caches."""
import json
import shutil
import subprocess
import sys
import zipfile
from pathlib import Path

ROOT = Path("/Users/jhadekartik/Downloads/animationonpeaks")
ARTIFACTS = Path("/Users/jhadekartik/.gemini/antigravity/brain/3d6c1e72-f86c-4340-a0e6-7e61ccc88d4a")
sys.path.insert(0, str(ROOT / "scripts"))

from gdrive_upload import get_service, upload_file

CODE_EXTS = {".js", ".py", ".json", ".md", ".txt", ".html", ".css", ".sh"}
MISSING_CH7_DIRS = [
    "Chapter 8 - Working with Fractions",
    "Part 2 - Chapter 1 - Geometric Twins",
    "Part 2 - Chapter 2 - Operations with Integers",
    "Part 2 - Chapter 3 - Finding Common Ground",
    "Part 2 - Chapter 4 - Another Peek Beyond the Point",
    "Part 2 - Chapter 5 - Connecting the Dots",
    "Part 2 - Chapter 6 - Constructions and Tilings",
    "Part 2 - Chapter 7 - Finding the Unknown",
]


def main():
    gd = get_service()
    results = {"code_backup": None, "class7_videos": []}

    # 1. Zip all code files from video_code_projects/
    vcp = ROOT / "video_code_projects"
    zip_path = Path("/tmp/video_code_projects_code_backup.zip")
    count = 0
    with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for fp in sorted(vcp.rglob("*")):
            if fp.is_file() and fp.suffix.lower() in CODE_EXTS:
                zf.write(fp, fp.relative_to(ROOT))
                count += 1
    zip_mb = zip_path.stat().st_size / (1024 * 1024)
    print(f"[ZIP CREATED] {count} code files -> {zip_path} ({zip_mb:.1f} MB)", flush=True)

    # 2. Upload code backup zip to Google Drive
    res_zip = upload_file(gd, zip_path, "Teaching Videos/Code_Backups", make_public=False, remote_name="video_code_projects_code_backup.zip")
    results["code_backup"] = res_zip["webViewLink"]
    print(f"[GDRIVE CODE BACKUP] {res_zip['webViewLink']}", flush=True)

    # 3. Upload all missing Class 7 1080p MP4s
    m_root = ROOT / "videos" / "1080p_Master" / "Class 7"
    total_vids = 0
    for ch_name in MISSING_CH7_DIRS:
        ch_dir = m_root / ch_name
        if not ch_dir.exists():
            print(f"[WARN] Missing folder: {ch_dir}", flush=True)
            continue
        mp4s = sorted(ch_dir.glob("*.mp4"))
        drive_folder = f"Teaching Videos/Class 7/Maths/{ch_name}"
        for mp4 in mp4s:
            r = upload_file(gd, mp4, drive_folder, make_public=False, remote_name=mp4.name)
            total_vids += 1
            results["class7_videos"].append({
                "chapter": ch_name,
                "file": mp4.name,
                "link": r["webViewLink"],
            })
            print(f"[GDRIVE {total_vids:02d}] {ch_name} / {mp4.name} -> {r['webViewLink']}", flush=True)

    out_json = ARTIFACTS / "gdrive_backup_results.json"
    out_json.write_text(json.dumps(results, indent=2), encoding="utf-8")
    print(f"[BACKUP COMPLETE] Saved {out_json} ({total_vids} videos + code zip)", flush=True)

    # 4. Safe cleanup ONLY after all uploads succeeded
    if vcp.exists():
        shutil.rmtree(vcp)
        print("[CLEANED] Removed video_code_projects/", flush=True)
    for cdir in sorted(ROOT.glob("cache_tts_ch7_p2_*")):
        if cdir.is_dir():
            shutil.rmtree(cdir)
            print(f"[CLEANED] Removed {cdir.name}/", flush=True)
    zip_path.unlink(missing_ok=True)

    print("=== DISK SPACE AFTER CLEANUP ===", flush=True)
    print(subprocess.check_output(["df", "-h", str(ROOT)], text=True).strip(), flush=True)


if __name__ == "__main__":
    main()
