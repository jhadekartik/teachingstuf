#!/usr/bin/env python3
"""
Google Drive Uploader & Folder Organizer for Teaching Videos
------------------------------------------------------------
Uses .secrets/youtube_client_secrets.json and saves .secrets/gdrive_token.json.

Folder layout created automatically under Drive root:
  Teaching Videos/
    Instructions_and_Rules/
    Class 10/Science/Biology/Ch 6 - Control and Coordination/
      Long_1080p/
      Shorts/
"""
import argparse
import json
import os
import sys
from pathlib import Path

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError
from googleapiclient.http import MediaFileUpload

ROOT = Path(__file__).resolve().parent.parent
CLIENT_SECRETS_FILE = ROOT / ".secrets" / "youtube_client_secrets.json"
TOKEN_FILE = ROOT / ".secrets" / "gdrive_token.json"
SCOPES = ["https://www.googleapis.com/auth/drive.file"]


def get_service():
    creds = None
    if TOKEN_FILE.exists():
        creds = Credentials.from_authorized_user_file(str(TOKEN_FILE), SCOPES)
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            if not CLIENT_SECRETS_FILE.exists():
                raise FileNotFoundError(f"Missing {CLIENT_SECRETS_FILE}")
            flow = InstalledAppFlow.from_client_secrets_file(str(CLIENT_SECRETS_FILE), SCOPES)
            creds = flow.run_local_server(port=0)
        TOKEN_FILE.parent.mkdir(parents=True, exist_ok=True)
        TOKEN_FILE.write_text(creds.to_json())
    return build("drive", "v3", credentials=creds)


def ensure_folder_path(service, folder_path: str) -> str:
    parent_id = "root"
    for part in [p.strip() for p in folder_path.split("/") if p.strip()]:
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
    return parent_id


def upload_file(service, local_path: Path, folder_path: str, make_public: bool = False, remote_name: str = None) -> dict:
    folder_id = ensure_folder_path(service, folder_path)
    name = remote_name if remote_name else local_path.name
    q = (
        f"name = '{name.replace(chr(39), chr(92)+chr(39))}' "
        f"and '{folder_id}' in parents and trashed = false"
    )
    existing = service.files().list(q=q, fields="files(id, name)").execute().get("files", [])
    media = MediaFileUpload(str(local_path), resumable=True, chunksize=8 * 1024 * 1024)
    if existing:
        file_id = existing[0]["id"]
        f = service.files().update(fileId=file_id, media_body=media, fields="id, name, webViewLink").execute()
    else:
        meta = {"name": name, "parents": [folder_id]}
        f = service.files().create(body=meta, media_body=media, fields="id, name, webViewLink").execute()
        file_id = f["id"]

    if make_public:
        service.permissions().create(
            fileId=file_id,
            body={"type": "anyone", "role": "reader"},
        ).execute()

    direct_url = f"https://drive.usercontent.google.com/download?id={file_id}&export=download&confirm=t"
    return {"id": file_id, "name": name, "webViewLink": f.get("webViewLink"), "direct_url": direct_url}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check-auth", action="store_true")
    ap.add_argument("--upload", help="Local file path to upload")
    ap.add_argument("--folder", default="Teaching Videos", help="Target Drive folder path")
    ap.add_argument("--public", action="store_true", help="Share as anyone-with-link reader")
    ap.add_argument("--sync-rules", action="store_true", help="Upload all rulebooks & setup guides")
    args = ap.parse_args()

    try:
        service = get_service()
    except HttpError as e:
        print(f"Google Drive API error: {e}", file=sys.stderr)
        sys.exit(1)

    if args.check_auth:
        about = service.about().get(fields="user(displayName, emailAddress)").execute()
        u = about.get("user", {})
        print(f"Connected Google Drive: {u.get('displayName')} ({u.get('emailAddress')})")
        ensure_folder_path(service, "Teaching Videos/Instructions_and_Rules")
        ensure_folder_path(service, "Teaching Videos/Class 10/Science/Biology/Ch 6 - Control and Coordination/Long_1080p")
        ensure_folder_path(service, "Teaching Videos/Class 10/Science/Biology/Ch 6 - Control and Coordination/Shorts")
        print("Created/verified folder structure under 'Teaching Videos/'.")
    elif args.sync_rules:
        docs = [
            "BIOLOGY_VIDEO_PRODUCTION_RULES.md",
            "CHEMISTRY_VIDEO_PRODUCTION_RULES.md",
            "PHYSICS_VIDEO_PRODUCTION_RULES.md",
            "VIDEO_PRODUCTION_RULES.md",
            "INSTAGRAM_REELS_SETUP_GUIDE.md",
        ]
        for d in docs:
            p = ROOT / d
            if p.exists():
                info = upload_file(service, p, "Teaching Videos/Instructions_and_Rules")
                print(f"Synced {d} -> {info['webViewLink']}")
    elif args.upload:
        p = Path(args.upload)
        if not p.exists():
            print(f"File not found: {p}", file=sys.stderr)
            sys.exit(1)
        info = upload_file(service, p, args.folder, make_public=args.public)
        print(json.dumps(info, indent=2))
    else:
        ap.print_help()


if __name__ == "__main__":
    main()
