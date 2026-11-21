#!/usr/bin/env python3
"""
Retries uploading queued Class 9 Maths Ch 1 Reels from videos/maths9_ch1_ig_waitlist.json
to Instagram (@angenzwadi) once Graph API rate/processing limits clear.
"""
import json
import os
import subprocess

WAITLIST_PATH = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "videos", "maths9_ch1_ig_waitlist.json")


def main():
    with open(WAITLIST_PATH, "r") as f:
        items = json.load(f)

    updated = False
    for item in items:
        if item.get("status") == "uploaded":
            print(f"Skipping already uploaded: {item['slug']}")
            continue
        video = item["video"]
        if not os.path.exists(video):
            print(f"Missing video file: {video}")
            continue
        print(f"Uploading {item['slug']} to Instagram...")
        res = subprocess.run([
            "python3", "scripts/instagram_upload.py",
            "--video", video,
            "--caption", item["caption"],
            "--thumb-offset", "-1",
        ], capture_output=True, text=True)
        print(res.stdout)
        if res.returncode == 0:
            item["status"] = "uploaded"
            updated = True
        else:
            print(f"Failed ({res.returncode}): {res.stderr}")
            item["last_error"] = res.stderr.strip()[-300:]
            updated = True

    if updated:
        with open(WAITLIST_PATH, "w") as f:
            json.dump(items, f, indent=2)


if __name__ == "__main__":
    main()
