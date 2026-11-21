#!/usr/bin/env python3
"""
Syncs ALL videos from videos/ into Google Drive:
- Preserves clean folder hierarchy under 'Teaching Videos'
- Class 7 goes into Teaching Videos/Class 7/Maths/Ganita Prakash/...
- Checks existing files in Drive to avoid redundant re-uploads
- Resumable chunked upload with error handling and retry
- Saves sync progress to scripts/gdrive_sync_status.json
"""

import os
import sys
import time
import json
from pathlib import Path

ROOT = Path("/Users/jhadekartik/Downloads/animationonpeaks")
VIDEOS_DIR = ROOT / "videos"
sys.path.insert(0, str(ROOT / "scripts"))

from googleapiclient.http import MediaFileUpload
from gdrive_upload import get_service, ensure_folder_path

LOG_FILE = ROOT / "scripts" / "gdrive_sync_status.json"

def get_drive_target_folder(local_rel_path: Path) -> str:
    parts = list(local_rel_path.parts)
    # parts[0] is e.g. '1080p_Master', '720p_Draft', 'Shorts_and_Reels'
    top = parts[0]
    
    if top == "1080p_Master":
        sub_parts = parts[1:-1] # exclude filename
        if sub_parts and sub_parts[0] == "Class 7":
            # Teaching Videos/Class 7/Maths/Ganita Prakash/...
            ch = sub_parts[1] if len(sub_parts) > 1 else ""
            return f"Teaching Videos/Class 7/Maths/Ganita Prakash/{ch}".strip("/")
        elif sub_parts:
            # Teaching Videos/Class 8/... or Class 9/... or Class 10/...
            sub_str = "/".join(sub_parts)
            return f"Teaching Videos/{sub_str}"
        return "Teaching Videos"
    elif top == "720p_Draft":
        sub_parts = parts[1:-1]
        sub_str = "/".join(sub_parts)
        return f"Teaching Videos/720p_Draft/{sub_str}".strip("/")
    elif top == "Shorts_and_Reels":
        sub_parts = parts[1:-1]
        sub_str = "/".join(sub_parts)
        return f"Teaching Videos/Shorts_and_Reels/{sub_str}".strip("/")
    
    return "Teaching Videos"

def main():
    svc = get_service()
    
    # 1. Collect all local video files
    all_local_videos = []
    for root, dirs, files in os.walk(VIDEOS_DIR):
        for f in files:
            if f.endswith(('.mp4', '.mov', '.MP4', '.MOV')):
                local_path = Path(root) / f
                rel_path = local_path.relative_to(VIDEOS_DIR)
                target_folder = get_drive_target_folder(rel_path)
                sz_mb = local_path.stat().st_size / (1024 * 1024)
                all_local_videos.append({
                    "name": f,
                    "local_path": str(local_path),
                    "rel_path": str(rel_path),
                    "target_folder": target_folder,
                    "size_mb": sz_mb
                })
    
    # Sort with Class 7 first, then Class 8, 9, 10, then 720p
    def sort_key(item):
        p = item["rel_path"]
        if "Class 7" in p: return (0, p)
        if "Class 8" in p: return (1, p)
        if "Class 9" in p: return (2, p)
        if "Class 10" in p and "1080p" in p: return (3, p)
        if "Shorts" in p: return (4, p)
        return (5, p)
        
    all_local_videos.sort(key=sort_key)
    print(f"Total videos to check/sync: {len(all_local_videos)}")
    
    # 2. Build index of all files in Google Drive by name
    print("Fetching existing video inventory from Google Drive...")
    drive_inventory = {}
    page_token = None
    while True:
        res = svc.files().list(
            q="mimeType contains 'video/' and trashed = false",
            fields="nextPageToken, files(id, name, size, parents, webViewLink)",
            pageSize=1000,
            pageToken=page_token
        ).execute()
        for f in res.get("files", []):
            drive_inventory[f["name"]] = f
        page_token = res.get("nextPageToken")
        if not page_token:
            break
            
    print(f"Loaded {len(drive_inventory)} existing videos from Google Drive.")
    
    # 3. Process each video in order
    synced_records = []
    uploaded_count = 0
    skipped_count = 0
    
    # Cache for folder IDs
    folder_cache = {}
    def get_fid(folder_path):
        if folder_path not in folder_cache:
            folder_cache[folder_path] = ensure_folder_path(svc, folder_path)
        return folder_cache[folder_path]

    for idx, v in enumerate(all_local_videos, start=1):
        name = v["name"]
        local_p = Path(v["local_path"])
        target_dir = v["target_folder"]
        sz = v["size_mb"]
        
        # Check if already in Drive with similar size (within 1%)
        if name in drive_inventory:
            d_file = drive_inventory[name]
            d_sz = int(d_file.get("size", 0)) / (1024 * 1024)
            if abs(d_sz - sz) < 0.5 or (sz > 0 and abs(d_sz - sz) / sz < 0.02):
                print(f"[{idx}/{len(all_local_videos)}] [ALREADY ON DRIVE] {name} ({sz:.1f} MB)")
                synced_records.append({
                    "name": name,
                    "status": "already_present",
                    "drive_id": d_file["id"],
                    "link": d_file.get("webViewLink", "")
                })
                skipped_count += 1
                continue
        
        # Upload video
        print(f"\n[{idx}/{len(all_local_videos)}] >>> UPLOADING ({sz:.1f} MB): {name}")
        print(f"     Target Drive Folder: {target_dir}")
        folder_id = get_fid(target_dir)
        
        media = MediaFileUpload(str(local_p), chunksize=8 * 1024 * 1024, resumable=True, mimetype="video/mp4")
        meta = {"name": name, "parents": [folder_id]}
        
        t0 = time.time()
        req = svc.files().create(body=meta, media_body=media, fields="id, name, webViewLink")
        resp = None
        retries = 0
        while resp is None:
            try:
                status, resp = req.next_chunk()
                if status:
                    pct = int(status.progress() * 100)
                    print(f"     Uploading... {pct}%", end="\r", flush=True)
            except Exception as ex:
                retries += 1
                if retries > 5:
                    print(f"\n     Failed after 5 retries: {ex}")
                    break
                print(f"\n     Transient network error, retrying ({retries}/5)...")
                time.sleep(3)
                
        if resp:
            dur = time.time() - t0
            speed = sz / max(dur, 0.1)
            print(f"     UPLOADED in {dur:.1f}s ({speed:.2f} MB/s)")
            print(f"     Drive Link: {resp.get('webViewLink')}")
            uploaded_count += 1
            drive_inventory[name] = resp
            synced_records.append({
                "name": name,
                "status": "uploaded",
                "drive_id": resp["id"],
                "link": resp.get("webViewLink", "")
            })
        else:
            synced_records.append({
                "name": name,
                "status": "error",
                "drive_id": None,
                "link": None
            })
            
        # Save log checkpoint every 5 uploads
        if idx % 5 == 0:
            LOG_FILE.write_text(json.dumps(synced_records, indent=2))
            
    LOG_FILE.write_text(json.dumps(synced_records, indent=2))
    print("\n=======================================================")
    print(f"SYNC COMPLETE: {uploaded_count} uploaded, {skipped_count} verified already on Drive.")
    print(f"Log saved to: {LOG_FILE}")
    print("=======================================================")

if __name__ == "__main__":
    main()
