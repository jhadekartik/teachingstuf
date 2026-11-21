# -*- coding: utf-8 -*-
"""Upload Class 8 Maths (Part-II Ch 1, Ch 2 & Part-I 10 Shorts) to Google Drive."""
import sys
from pathlib import Path
from googleapiclient.http import MediaFileUpload

ROOT = Path("/Users/jhadekartik/Downloads/animationonpeaks")
sys.path.insert(0, str(ROOT / "scripts"))
from gdrive_upload import get_service, ensure_folder_path


def upload_as(service, local_path: Path, folder_path: str, drive_name: str):
    folder_id = ensure_folder_path(service, folder_path)
    q = (
        f"name = '{drive_name.replace(chr(39), chr(92)+chr(39))}' "
        f"and '{folder_id}' in parents and trashed = false"
    )
    existing = service.files().list(q=q, fields="files(id, name)").execute().get("files", [])
    media = MediaFileUpload(str(local_path), resumable=True)
    if existing:
        fid = existing[0]["id"]
        res = service.files().update(fileId=fid, media_body=media, fields="id, name, webViewLink").execute()
        action = "Updated"
    else:
        meta = {"name": drive_name, "parents": [folder_id]}
        res = service.files().create(body=meta, media_body=media, fields="id, name, webViewLink").execute()
        action = "Uploaded"
    print(f"  [{action}] {folder_path}/{drive_name} -> {res.get('webViewLink')}")


def main():
    svc = get_service()

    # 1. Class 8 Maths Part-II Ch 1 (6 parts)
    ch1_folder = "Teaching Videos/Class 8/Maths/Part-II Ch 1 - Fractions/Long_1080p"
    print(f"=== Uploading {ch1_folder} ===")
    for i in range(1, 7):
        p = ROOT / "videos" / f"maths8_p2_ch1_part{i}_16x9" / "final.mp4"
        upload_as(svc, p, ch1_folder, f"Class8_Part2_Ch1_Part{i}_1080p.mp4")

    # 2. Class 8 Maths Part-II Ch 2 (5 parts)
    ch2_folder = "Teaching Videos/Class 8/Maths/Part-II Ch 2 - The Baudhayana-Pythagoras Theorem/Long_1080p"
    print(f"\n=== Uploading {ch2_folder} ===")
    for i in range(1, 6):
        p = ROOT / "videos" / f"maths8_p2_ch2_part{i}_16x9" / "final.mp4"
        upload_as(svc, p, ch2_folder, f"Class8_Part2_Ch2_Part{i}_1080p.mp4")

    # 3. Class 8 Maths Part-I Shorts (10 shorts)
    shorts_folder = "Teaching Videos/Class 8/Maths/Part-I Shorts"
    print(f"\n=== Uploading {shorts_folder} ===")
    for sdir in sorted((ROOT / "videos" / "maths8_10shorts").iterdir()):
        fp = sdir / "final.mp4"
        if sdir.is_dir() and fp.exists():
            upload_as(svc, fp, shorts_folder, f"{sdir.name}.mp4")

    print("\nALL 21 CLASS 8 VIDEOS UPLOADED TO GOOGLE DRIVE!")


if __name__ == "__main__":
    main()
