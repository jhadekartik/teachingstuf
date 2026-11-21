"""Upload a Class 9 Maths long 16:9 video to YouTube (with thumbnail) + Google Drive.
Usage: python3 scripts/publish_maths9_long.py <video> <thumb> <drive_folder> <drive_name> <title> <desc_file>
"""
import shutil
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import youtube_upload as yu  # noqa: E402
import gdrive_upload as gu  # noqa: E402


def main():
    video, thumb, folder, name, title, desc_file = sys.argv[1:7]
    desc = Path(desc_file).read_text(encoding="utf-8")
    for bad in "<>":
        title = title.replace(bad, "")
        desc = desc.replace(bad, "")
    tags = ["class 9 maths", "ncert class 9", "ganita prakash", "class 9 maths new syllabus",
            "jhadekartik", "cbse class 9", "maths explained", "ncert solutions"]
    yt = yu.get_authenticated_service()
    res = yu.upload_video(yt, Path(video), title[:100], desc, tags, "27", "public", False,
                          thumbnail_path=Path(thumb) if thumb and thumb != "-" else None)
    print("YOUTUBE:", res)

    tmpdir = Path(tempfile.mkdtemp())
    named = tmpdir / name
    shutil.copy(video, named)
    svc = gu.get_service()
    info = gu.upload_file(svc, named, folder)
    print("GDRIVE:", info)


if __name__ == "__main__":
    main()
