#!/usr/bin/env python3
"""Instagram Scheduled Reel Poster (@angenzwadi) for Nov 26 (Batch 8), Nov 27 (Batch 5), Nov 28 (Batch 6).
Usage:
  python3 scripts/ig_scheduled_poster.py --init
  python3 scripts/ig_scheduled_poster.py --run-due
"""
import argparse
import datetime
import json
import os
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import instagram_upload as ig_up

QUEUE_PATH = Path("/Users/jhadekartik/.gemini/antigravity/brain/3d6c1e72-f86c-4340-a0e6-7e61ccc88d4a/ig_schedule_queue.json")
CI_QUEUE_PATH = ROOT / "scripts" / "ig_schedule_queue.json"
IST = datetime.timezone(datetime.timedelta(hours=5, minutes=30))


def build_queue():
    import build_batch8_unit7_10_shorts as b8
    import upload_batch5_tri_const_yt_gd as b5
    import upload_batch6_yt_gd as b6
    items = []
    # Nov 26: Batch 8 (10 reels) -> 3pm (3), 6pm (3), 9pm (3), 12am (1 = 27 Nov 00:00)
    nov26_slots = (
        ["2026-11-26T15:00:00+05:30"] * 3
        + ["2026-11-26T18:00:00+05:30"] * 3
        + ["2026-11-26T21:00:00+05:30"] * 3
        + ["2026-11-27T00:00:00+05:30"] * 1
    )
    for s, ts in zip(b8.SHORTS, nov26_slots):
        items.append({
            "id": s["id"],
            "batch": "Batch_8_Unit7",
            "video": str(ROOT / "videos" / "Shorts_9x16" / "Batch_8_Unit7" / f"{s['id']}.mp4"),
            "caption": f"{s['title']}\n\n{s['q']}\n{s['rows'][-1]['txt']}\n\n#Class7Maths #NCERT #MathsReels #MathsTricks #jhadekartik",
            "scheduled_ist": ts,
            "status": "pending",
            "instagram_media_id": None,
        })

    # Nov 27: Batch 5 (10 reels) -> 9am (2), 3pm (3), 6pm (3), 9pm (2)
    nov27_slots = (
        ["2026-11-27T09:00:00+05:30"] * 2
        + ["2026-11-27T15:00:00+05:30"] * 3
        + ["2026-11-27T18:00:00+05:30"] * 3
        + ["2026-11-27T21:00:00+05:30"] * 2
    )
    for it, ts in zip(b5.ITEMS, nov27_slots):
        items.append({
            "id": it["id"],
            "batch": "Batch_5_TriConst",
            "video": str(ROOT / "videos" / "Shorts_9x16" / "Batch_5_TriConst" / f"{it['id']}.mp4"),
            "caption": f"{it['title'].replace('#Shorts', '').strip()}\n\n{it['desc'].replace('#Shorts', '#MathsReels')}",
            "scheduled_ist": ts,
            "status": "pending",
            "instagram_media_id": None,
        })

    # Nov 28: Batch 6 (10 reels) -> 9am (2), 3pm (3), 6pm (3), 9pm (2)
    nov28_slots = (
        ["2026-11-28T09:00:00+05:30"] * 2
        + ["2026-11-28T15:00:00+05:30"] * 3
        + ["2026-11-28T18:00:00+05:30"] * 3
        + ["2026-11-28T21:00:00+05:30"] * 2
    )
    for it, ts in zip(b6.ITEMS, nov28_slots):
        items.append({
            "id": it["id"],
            "batch": "Batch_6_Class8",
            "video": str(ROOT / "videos" / "Shorts_9x16" / "Batch_6_Class8" / f"{it['id']}.mp4"),
            "caption": f"{it['title'].replace('#Shorts', '').strip()}\n\n{it['desc'].replace('#Shorts', '#MathsReels')}",
            "scheduled_ist": ts,
            "status": "pending",
            "instagram_media_id": None,
        })

    QUEUE_PATH.write_text(json.dumps(items, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"[INIT] Saved {len(items)} scheduled IG Reels -> {QUEUE_PATH}", flush=True)


def run_due(ci=False):
    qpath = CI_QUEUE_PATH if ci else QUEUE_PATH
    if not qpath.exists():
        if ci:
            raise FileNotFoundError(f"Missing {qpath}")
        build_queue()
    items = json.loads(qpath.read_text(encoding="utf-8"))
    now = datetime.datetime.now(IST)
    tok = os.environ.get("IG_ACCESS_TOKEN", "").strip()
    if tok:
        ig_cfg = {
            "access_token": tok,
            "ig_user_id": os.environ.get("IG_USER_ID", "17841473300023824").strip(),
            "page_id": os.environ.get("FB_PAGE_ID", "1352798294592886").strip(),
        }
    else:
        ig_cfg = json.load(open(ig_up.CFG_PATH))
    posted_now = 0
    for item in items:
        if item.get("status") == "posted":
            continue
        due_dt = datetime.datetime.fromisoformat(item["scheduled_ist"])
        if now >= due_dt:
            vp = Path(item["video"])
            vpath = vp if vp.is_absolute() else (ROOT / vp)
            if not vpath.exists():
                print(f"[SKIP MISSING] {vpath}", flush=True)
                continue
            print(f"[IG+FB POSTING] {item['scheduled_ist']} | {item['id']}...", flush=True)
            for attempt in range(4):
                try:
                    res = ig_up.upload_reel(video_path=str(vpath), caption=item["caption"], cfg=ig_cfg)
                    ig_id = res.get("id") if isinstance(res, dict) else str(res)
                    fb_id = item.get("facebook_video_id")
                    try:
                        fb_res = ig_up.upload_fb_reel(video_path=str(vpath), caption=item["caption"], cfg=ig_cfg)
                        fb_id = fb_res.get("id") if isinstance(fb_res, dict) else str(fb_res)
                    except Exception as fb_err:
                        print(f"  [FB WARN] {item['id']} FB upload skipped/error: {fb_err}", flush=True)
                    item["status"] = "posted"
                    item["instagram_media_id"] = ig_id
                    if fb_id:
                        item["facebook_video_id"] = fb_id
                    posted_now += 1
                    qpath.write_text(json.dumps(items, indent=2, ensure_ascii=False), encoding="utf-8")
                    print(f"  [LIVE] {item['id']} -> IG:{ig_id} | FB:{fb_id}", flush=True)
                    time.sleep(8)
                    break
                except Exception as e:
                    print(f"  Attempt {attempt+1} error: {e}", flush=True)
                    time.sleep(10)
    rem = sum(1 for x in items if x.get("status") != "posted")
    print(f"[RUN-DUE DONE] Posted now: {posted_now} | Remaining scheduled: {rem}", flush=True)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--init", action="store_true")
    ap.add_argument("--run-due", action="store_true")
    ap.add_argument("--ci", action="store_true")
    a = ap.parse_args()
    if a.init:
        build_queue()
    if a.run_due:
        run_due(ci=a.ci)
