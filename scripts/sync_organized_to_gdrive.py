# -*- coding: utf-8 -*-
"""
Sync Organized_Teaching_Videos/ to Google Drive under Teaching Videos/
preserving the exact same Class -> Subject -> Chapter folder names.
Skips files that already exist in the target Drive folder.
"""
import sys
from pathlib import Path
from googleapiclient.http import MediaFileUpload

ROOT = Path("/Users/jhadekartik/Downloads/animationonpeaks")
SRC = ROOT / "Organized_Teaching_Videos"
sys.path.insert(0, str(ROOT / "scripts"))
from gdrive_upload import get_service

_FOLDER_CACHE = {}


def ensure_folder_cached(service, folder_path: str) -> str:
    if folder_path in _FOLDER_CACHE:
        return _FOLDER_CACHE[folder_path]
    parent_id = "root"
    built = []
    for part in [p.strip() for p in folder_path.split("/") if p.strip()]:
        built.append(part)
        key = "/".join(built)
        if key in _FOLDER_CACHE:
            parent_id = _FOLDER_CACHE[key]
            continue
        q = (
            f"name = '{part.replace(chr(39), chr(92)+chr(39))}' "
            f"and mimeType = 'application/vnd.google-apps.folder' "
            f"and '{parent_id}' in parents and trashed = false"
        )
        res = service.files().list(q=q, fields="files(id, name)", spaces="drive").execute()
        files = res.get("files", [])
        if files:
            parent_id = files[0]["id"]
        else:
            meta = {
                "name": part,
                "mimeType": "application/vnd.google-apps.folder",
                "parents": [parent_id],
            }
            created = service.files().create(body=meta, fields="id").execute()
            parent_id = created["id"]
        _FOLDER_CACHE[key] = parent_id
    return parent_id


def main():
    svc = get_service()
    all_mp4s = sorted(SRC.rglob("*.mp4"))
    print(f"Found {len(all_mp4s)} videos in {SRC} to sync to Google Drive...\n", flush=True)

    existing_cache = {}
    uploaded = 0
    skipped = 0

    for idx, fpath in enumerate(all_mp4s, 1):
        rel_dir = fpath.parent.relative_to(SRC).as_posix()
        drive_folder = f"Teaching Videos/{rel_dir}"
        folder_id = ensure_folder_cached(svc, drive_folder)

        if folder_id not in existing_cache:
            res = svc.files().list(
                q=f"'{folder_id}' in parents and trashed = false",
                fields="files(id, name)",
                pageSize=200,
            ).execute()
            existing_cache[folder_id] = {f["name"]: f["id"] for f in res.get("files", [])}

        if fpath.name in existing_cache[folder_id]:
            skipped += 1
            if skipped <= 10 or skipped % 20 == 0:
                print(f"[{idx}/{len(all_mp4s)}] [SKIP existing] {drive_folder}/{fpath.name}", flush=True)
            continue

        media = MediaFileUpload(str(fpath), resumable=True)
        meta = {"name": fpath.name, "parents": [folder_id]}
        created = svc.files().create(body=meta, media_body=media, fields="id, name").execute()
        existing_cache[folder_id][fpath.name] = created["id"]
        uploaded += 1
        print(f"[{idx}/{len(all_mp4s)}] [UPLOADED] {drive_folder}/{fpath.name}", flush=True)

    print(f"\nSYNC COMPLETE! Uploaded: {uploaded}, Skipped existing: {skipped}, Total: {len(all_mp4s)}")


if __name__ == "__main__":
    main()
