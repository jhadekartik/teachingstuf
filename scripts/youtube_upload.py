#!/usr/bin/env python3
"""
Reusable YouTube Data API v3 Uploader for Class 10 Chalkboard Videos
---------------------------------------------------------------------
Credentials:
  - OAuth Desktop Client JSON: .secrets/youtube_client_secrets.json
  - Saved Refresh Token:       .secrets/youtube_token.json

Usage:
  1. Connect & verify channel once:
     python3 scripts/youtube_upload.py --check-auth

  2. Upload a rendered 1080p video:
     python3 scripts/youtube_upload.py \
       --video videos/science_chapter1_chemical_reactions_part1_1080p.mp4 \
       --title "Chemical Reactions and Equations Class 10 (Part 1) ..." \
       --desc-file path/to/description.txt \
       --tags "Class 10 Science,Chemical Reactions,NCERT" \
       --privacy private \
       --thumbnail path/to/thumb.png
"""
import argparse
import os
import sys
import time
from pathlib import Path

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError
from googleapiclient.http import MediaFileUpload

ROOT = Path(__file__).resolve().parent.parent
CLIENT_SECRETS_FILE = ROOT / ".secrets" / "youtube_client_secrets.json"
TOKEN_FILE = ROOT / ".secrets" / "youtube_token.json"

SCOPES = [
    "https://www.googleapis.com/auth/youtube.upload",
    "https://www.googleapis.com/auth/youtube.readonly",
]

RETRIABLE_STATUS_CODES = {500, 502, 503, 504}


def get_authenticated_service():
    if not CLIENT_SECRETS_FILE.exists():
        raise FileNotFoundError(
            f"Missing OAuth client secrets file: {CLIENT_SECRETS_FILE}"
        )

    creds = None
    if TOKEN_FILE.exists():
        creds = Credentials.from_authorized_user_file(str(TOKEN_FILE), SCOPES)

    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            try:
                creds.refresh(Request())
            except Exception:
                creds = None
        if not creds:
            print("Opening browser for 1-time YouTube Google account authorization...", flush=True)
            flow = InstalledAppFlow.from_client_secrets_file(str(CLIENT_SECRETS_FILE), SCOPES)
            creds = flow.run_local_server(port=0, prompt="consent")
        TOKEN_FILE.parent.mkdir(parents=True, exist_ok=True)
        TOKEN_FILE.write_text(creds.to_json())
        os.chmod(TOKEN_FILE, 0o600)

    return build("youtube", "v3", credentials=creds)


def check_channel(youtube):
    resp = youtube.channels().list(part="snippet,statistics", mine=True).execute()
    items = resp.get("items", [])
    if not items:
        print("Authenticated, but no YouTube channel found on this Google account.")
        return None
    ch = items[0]
    title = ch["snippet"]["title"]
    cid = ch["id"]
    subs = ch.get("statistics", {}).get("subscriberCount", "?")
    print(f"Connected YouTube Channel: {title} (ID: {cid}, Subscribers: {subs})")
    return ch


def upload_video(
    youtube,
    video_path: Path,
    title: str,
    description: str,
    tags: list[str],
    category_id: str,
    privacy: str,
    made_for_kids: bool,
    thumbnail_path: Path | None = None,
):
    if not video_path.exists():
        raise FileNotFoundError(f"Video not found: {video_path}")

    clean_title = title.strip()[:100]
    body = {
        "snippet": {
            "title": clean_title,
            "description": description.strip(),
            "tags": [t.strip() for t in tags if t.strip()][:30],
            "categoryId": category_id,
        },
        "status": {
            "privacyStatus": privacy,
            "selfDeclaredMadeForKids": made_for_kids,
        },
    }

    media = MediaFileUpload(
        str(video_path),
        chunksize=8 * 1024 * 1024,
        resumable=True,
        mimetype="video/mp4",
    )

    request = youtube.videos().insert(
        part="snippet,status",
        body=body,
        media_body=media,
    )

    print(f"Uploading {video_path.name} ({video_path.stat().st_size / (1024*1024):.1f} MB) as '{privacy}'...", flush=True)
    response = None
    retry = 0
    while response is None:
        try:
            status, response = request.next_chunk()
            if status:
                print(f"  Upload progress: {int(status.progress() * 100)}%", flush=True)
        except HttpError as err:
            if err.resp.status in RETRIABLE_STATUS_CODES and retry < 5:
                retry += 1
                time.sleep(2 ** retry)
                continue
            raise

    video_id = response["id"]
    actual_privacy = response.get("status", {}).get("privacyStatus", privacy)
    watch_url = f"https://youtu.be/{video_id}"
    studio_url = f"https://studio.youtube.com/video/{video_id}/edit"
    print(f"Upload complete! Video ID: {video_id} (privacyStatus={actual_privacy})")
    print(f"  Watch URL:  {watch_url}")
    print(f"  Studio URL: {studio_url}")

    if thumbnail_path:
        if not thumbnail_path.exists():
            print(f"Warning: Thumbnail not found at {thumbnail_path}; skipping thumbnail.", file=sys.stderr)
        else:
            try:
                youtube.thumbnails().set(
                    videoId=video_id,
                    media_body=MediaFileUpload(str(thumbnail_path)),
                ).execute()
                print(f"  Thumbnail uploaded: {thumbnail_path.name}")
            except HttpError as thumb_err:
                print(f"  Thumbnail skipped (channel verification may be required): {thumb_err}", file=sys.stderr)

    return response


def main():
    parser = argparse.ArgumentParser(description="Upload videos cleanly to YouTube via Data API v3.")
    parser.add_argument("--check-auth", action="store_true", help="Authenticate & verify YouTube channel connection.")
    parser.add_argument("--video", type=Path, help="Path to MP4 file to upload.")
    parser.add_argument("--title", default="", help="Video title (<= 100 chars).")
    parser.add_argument("--description", default="", help="Video description text.")
    parser.add_argument("--desc-file", type=Path, help="Read description from text/markdown file.")
    parser.add_argument("--tags", default="", help="Comma-separated YouTube tags.")
    parser.add_argument("--category", default="27", help="YouTube category ID (default: 27 = Education).")
    parser.add_argument("--privacy", choices=["private", "unlisted", "public"], default="private", help="Initial privacy status.")
    parser.add_argument("--made-for-kids", action="store_true", help="Mark as Made for Kids (default: False).")
    parser.add_argument("--thumbnail", type=Path, help="Optional PNG/JPG custom thumbnail.")
    args = parser.parse_args()

    try:
        youtube = get_authenticated_service()
        ch = check_channel(youtube)
        if args.check_auth and not args.video:
            return
        if not args.video:
            parser.error("Provide --video <path> or --check-auth.")
        if not args.title:
            parser.error("--title is required when uploading a video.")

        desc = args.description
        if args.desc_file:
            desc = args.desc_file.read_text(encoding="utf-8")

        tags = [t.strip() for t in args.tags.split(",")] if args.tags else []
        upload_video(
            youtube=youtube,
            video_path=args.video,
            title=args.title,
            description=desc,
            tags=tags,
            category_id=args.category,
            privacy=args.privacy,
            made_for_kids=args.made_for_kids,
            thumbnail_path=args.thumbnail,
        )
    except HttpError as err:
        msg = err.content.decode("utf-8", errors="ignore") if getattr(err, "content", None) else str(err)
        if "accessNotConfigured" in msg or "YouTube Data API v3 has not been used" in msg:
            print(
                "\nACTION NEEDED IN GOOGLE CLOUD CONSOLE:\n"
                "Enable 'YouTube Data API v3' for project 'yt-agent-514503' here:\n"
                "https://console.developers.google.com/apis/api/youtube.googleapis.com/overview?project=yt-agent-514503\n",
                file=sys.stderr,
            )
        else:
            print(f"\nYouTube API Error: {msg}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
