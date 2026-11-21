#!/usr/bin/env python3
"""
Full Reconciliation Audit:
1. Count and list all rendered videos in /Users/jhadekartik/Downloads/animationonpeaks/videos/
2. Query Google Drive API to list all files and folders in Google Drive
3. Match local videos against Google Drive to report exact status
"""

import json
import os
import sys
from pathlib import Path
from google.oauth2.credentials import Credentials
from google.auth.transport.requests import Request
from googleapiclient.discovery import build

ROOT = Path("/Users/jhadekartik/Downloads/animationonpeaks")
VIDEOS_DIR = ROOT / "videos"
TOKEN_FILE = ROOT / ".secrets" / "gdrive_token.json"

def scan_local_videos():
    local_videos = []
    # Look for all final.mp4 and other standalone .mp4 video files in videos/
    for p in VIDEOS_DIR.rglob("final.mp4"):
        size = p.stat().st_size
        rel = p.relative_to(VIDEOS_DIR)
        parent_name = p.parent.name
        local_videos.append({
            "path": str(p),
            "rel": str(rel),
            "folder": parent_name,
            "size_mb": round(size / (1024 * 1024), 2),
            "type": "final.mp4"
        })

    # Also look for any other non-cut, non-temp mp4s in videos root or subfolders
    for p in VIDEOS_DIR.rglob("*.mp4"):
        if p.name in ("final.mp4", "cut.mp4") or ".chunks" in str(p) or "stills" in str(p):
            continue
        size = p.stat().st_size
        if size > 1_000_000: # greater than 1MB
            rel = p.relative_to(VIDEOS_DIR)
            local_videos.append({
                "path": str(p),
                "rel": str(rel),
                "folder": p.parent.name,
                "size_mb": round(size / (1024 * 1024), 2),
                "type": p.name
            })
    return local_videos

def fetch_gdrive_files():
    if not TOKEN_FILE.exists():
        print(f"ERROR: {TOKEN_FILE} not found!")
        return []

    creds = Credentials.from_authorized_user_file(str(TOKEN_FILE))
    if creds.expired and creds.refresh_token:
        creds.refresh(Request())
        TOKEN_FILE.write_text(creds.to_json())

    service = build("drive", "v3", credentials=creds)

    all_files = []
    page_token = None
    while True:
        res = service.files().list(
            pageSize=1000,
            fields="nextPageToken, files(id, name, mimeType, size, parents, createdTime, webViewLink)",
            pageToken=page_token
        ).execute()
        files = res.get("files", [])
        all_files.extend(files)
        page_token = res.get("nextPageToken")
        if not page_token:
            break
    return all_files

def main():
    print("=== SCANNING LOCAL VIDEOS IN /videos ===")
    local_vids = scan_local_videos()
    print(f"Total Local Rendered Videos found: {len(local_vids)}")

    # Categorize local
    categories = {}
    for v in local_vids:
        f = v["folder"]
        cat = "Other / Misc"
        if "maths8" in f:
            cat = "Class 8 Maths"
        elif "maths7" in f:
            cat = "Class 7 Maths"
        elif "science" in f or "physics" in f or "bio" in f:
            cat = "Class 10 Science / Physics / Bio"
        elif "history" in f:
            cat = "History / Social Science"
        elif "jee" in f or "hyperbola" in f or "projectile" in f:
            cat = "JEE Physics & Maths"
        elif "9x16" in f or "reel" in f or "short" in f:
            cat = "Shorts / Reels"
        categories.setdefault(cat, []).append(v)

    print("\n--- Local Breakdown by Category ---")
    for cat, items in sorted(categories.items()):
        total_size = sum(i["size_mb"] for i in items)
        print(f"  {cat}: {len(items)} videos ({total_size:.1f} MB)")

    print("\n=== CONNECTING TO GOOGLE DRIVE API ===")
    gdrive_files = fetch_gdrive_files()
    print(f"Total Items Accessible in Google Drive: {len(gdrive_files)}")

    folders = [f for f in gdrive_files if f.get("mimeType") == "application/vnd.google-apps.folder"]
    videos = [f for f in gdrive_files if "video" in f.get("mimeType", "") or f.get("name", "").endswith(".mp4") or f.get("name", "").endswith(".mov")]
    others = [f for f in gdrive_files if f not in folders and f not in videos]

    print(f"  Google Drive Folders: {len(folders)}")
    print(f"  Google Drive Videos: {len(videos)}")
    print(f"  Google Drive Other Files (PDFs, JSONs, images): {len(others)}")

    # Print Drive folder structure
    folder_map = {f["id"]: f["name"] for f in folders}
    print("\n--- Google Drive Folders ---")
    for f in sorted(folders, key=lambda x: x["name"]):
        print(f"  📁 {f['name']} (ID: {f['id']})")

    # Match local vs Google Drive
    gdrive_video_names = {v["name"].lower(): v for v in videos}

    matched = []
    unmatched_local = []
    for lv in local_vids:
        # Check by folder name or file name
        fname = lv["folder"]
        found = False
        for gv_name in gdrive_video_names:
            if fname.lower() in gv_name or gv_name in fname.lower():
                matched.append((lv, gdrive_video_names[gv_name]))
                found = True
                break
        if not found:
            unmatched_local.append(lv)

    print("\n==========================================")
    print("RECONCILIATION SUMMARY:")
    print("==========================================")
    print(f"1. Total Local Rendered Videos: {len(local_vids)}")
    print(f"2. Total Videos Stored on Google Drive: {len(videos)}")
    print(f"3. Matched Local Videos on Google Drive: {len(matched)}")
    print(f"4. Local Videos NOT YET on Google Drive: {len(unmatched_local)}")

    out_data = {
        "local_count": len(local_vids),
        "gdrive_video_count": len(videos),
        "gdrive_total_files": len(gdrive_files),
        "local_by_category": {k: len(v) for k, v in categories.items()},
        "gdrive_videos": [{"name": v.get("name"), "size": v.get("size"), "created": v.get("createdTime")} for v in videos],
        "unmatched_local": [v["folder"] for v in unmatched_local]
    }
    with open("gdrive_audit_report.json", "w", encoding="utf-8") as f:
        json.dump(out_data, f, indent=2)
    print("\nSaved full audit report to gdrive_audit_report.json")

if __name__ == '__main__':
    main()
