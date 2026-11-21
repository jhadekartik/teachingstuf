#!/usr/bin/env python3
"""
Builds TTS audio, 1920x1080 cut.mp4, story.js, and edit.json
for Class 9 Maths Ch 4: Exploring Algebraic Identities (Complete Single-Part Masterclass).
"""
import asyncio
import json
import os
import subprocess
import sys

import edge_tts

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_maths9_ch4_engine import make_story_js

WORK_DIR = "videos/maths9_ch4_full_16x9"
sys.path.insert(0, WORK_DIR)
from ch4_data import PAGES

VOICE = "en-IN-PrabhatNeural"
RATE = "+2%"
LEAD_PAD = 0.25
ROW_PAUSE = 0.22
PAGE_END_PAUSE = 0.50


def probe_duration(path):
    r = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "default=noprint_wrappers=1:nokey=1", path],
        capture_output=True, text=True, check=True,
    )
    return float(r.stdout.strip())


async def synth_one(sem, text, mp3_path, wav_path):
    if os.path.exists(wav_path) and os.path.getsize(wav_path) > 4000:
        return
    async with sem:
        for attempt in range(4):
            try:
                comm = edge_tts.Communicate(text, VOICE, rate=RATE)
                await comm.save(mp3_path)
                subprocess.run(
                    ["ffmpeg", "-y", "-i", mp3_path, "-ar", "48000", "-ac", "2", wav_path],
                    check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
                )
                return
            except Exception:
                if attempt == 3:
                    raise
                await asyncio.sleep(1.5 * (attempt + 1))


async def build():
    audio_dir = os.path.join(WORK_DIR, "audio")
    os.makedirs(audio_dir, exist_ok=True)
    sem = asyncio.Semaphore(6)
    tasks = []
    idx = 0
    for pi, pg in enumerate(PAGES):
        for ri, r in enumerate(pg["rows"]):
            mp3 = os.path.join(audio_dir, f"p{pi:02d}_r{ri:02d}.mp3")
            wav = os.path.join(audio_dir, f"p{pi:02d}_r{ri:02d}.wav")
            r["_wav"] = wav
            tasks.append(synth_one(sem, r["speak"], mp3, wav))
            idx += 1
    await asyncio.gather(*tasks)

    # Assemble timeline & concat audio
    concat_list = os.path.join(WORK_DIR, "concat_audio.txt")
    t = 0.0
    lines = []

    def add_sil(dur, tag):
        p = os.path.join(audio_dir, f"sil_{tag}.wav")
        if not os.path.exists(p):
            subprocess.run(
                ["ffmpeg", "-y", "-f", "lavfi", "-i", f"anullsrc=r=48000:cl=stereo:d={dur:.3f}", p],
                check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
            )
        lines.append(f"file '{os.path.abspath(p)}'")
        return dur

    t += add_sil(LEAD_PAD, "lead")
    pages_js = []
    for pi, pg in enumerate(PAGES):
        pg_t0 = t
        rows_js = []
        for ri, r in enumerate(pg["rows"]):
            d = probe_duration(r["_wav"])
            r_t0 = t
            lines.append(f"file '{os.path.abspath(r['_wav'])}'")
            t += d
            r_t1 = t
            raw_txt = r.get("txt", "")
            auto_lines = r.get("lines") or [p.strip() for p in raw_txt.replace(" | ", "\n").replace(" ⇒ ", "\n⇒ ").split("\n") if p.strip()]
            kind = r.get("kind") or ("ans" if ri == len(pg["rows"]) - 1 else "")
            rows_js.append({
                "lbl": r.get("lbl", ""),
                "txt": raw_txt,
                "lines": auto_lines,
                "kind": kind,
                "t0": round(r_t0, 3),
                "t1": round(r_t1, 3),
            })
            if ri < len(pg["rows"]) - 1:
                t += add_sil(ROW_PAUSE, f"row_{pi}_{ri}")
        t += add_sil(PAGE_END_PAUSE, f"page_{pi}")
        pg_t1 = t
        pages_js.append({
            "mode": pg.get("mode", "split"),
            "badge": pg.get("badge", ""),
            "title": pg.get("title", ""),
            "subtitle": pg.get("subtitle", ""),
            "question": pg.get("question", ""),
            "diagram": pg.get("diagram", "generic"),
            "extra": pg.get("extra"),
            "t0": round(pg_t0, 3),
            "t1": round(pg_t1, 3),
            "rows": rows_js,
        })

    with open(concat_list, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")

    cut_wav = os.path.join(WORK_DIR, "cut.wav")
    subprocess.run(
        ["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", concat_list, "-c:a", "pcm_s16le", cut_wav],
        check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )
    dur = probe_duration(cut_wav)
    cut_mp4 = os.path.join(WORK_DIR, "cut.mp4")
    subprocess.run(
        [
            "ffmpeg", "-y",
            "-f", "lavfi", "-i", f"color=c=black:s=1920x1080:r=30:d={dur:.3f}",
            "-i", cut_wav,
            "-c:v", "libopenh264", "-pix_fmt", "yuv420p",
            "-c:a", "aac", "-b:a", "192k", "-shortest",
            cut_mp4,
        ],
        check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )

    story_js = make_story_js(
        pages_js,
        dur,
        "CLASS 9 MATHS • CH 4: EXPLORING ALGEBRAIC IDENTITIES",
        "NCERT Class 9 Maths — Ch. 4 Complete",
    )
    with open(os.path.join(WORK_DIR, "story.js"), "w", encoding="utf-8") as f:
        f.write(story_js)

    edit_json = {
        "input": f"{WORK_DIR}/cut.mp4",
        "output": f"{WORK_DIR}/final.mp4",
        "source": {
            "path": f"{WORK_DIR}/cut.mp4",
            "duration_seconds": round(dur, 3),
            "has_video": True,
            "has_audio": True,
            "audio_rate": 48000,
        },
        "fps": 30,
        "silence_cut": False,
        "style": "chalk-talk",
        "captions": False,
        "cut_seconds": round(dur, 3),
        "width": 1920,
        "height": 1080,
    }
    with open(os.path.join(WORK_DIR, "edit.json"), "w", encoding="utf-8") as f:
        json.dump(edit_json, f, indent=2)
    print(f"Built {WORK_DIR}: {len(PAGES)} slides, {dur:.2f}s ({dur/60:.2f} min)")


if __name__ == "__main__":
    asyncio.run(build())
