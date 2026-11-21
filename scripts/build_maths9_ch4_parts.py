#!/usr/bin/env python3
"""
Builds TTS audio (silence-trimmed for 100% sync), 1920x1080 cut.mp4, story.js, and edit.json
for Class 9 Maths Ch 4 (Part 1 or Part 2).
Usage: python3 scripts/build_maths9_ch4_parts.py 1|2
"""
import asyncio
import importlib.util
import json
import os
import re
import subprocess
import sys

import edge_tts

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_maths9_ch4_engine import make_story_js

VOICE = "en-IN-PrabhatNeural"
RATE = "+2%"
LEAD_PAD = 0.20
ROW_PAUSE = 0.18
PAGE_END_PAUSE = 0.45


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
                # Trim leading & trailing silence so r.t0 / r.t1 match actual voice onset & end
                subprocess.run(
                    [
                        "ffmpeg", "-y", "-i", mp3_path,
                        "-af", "silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.04,areverse,silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.06,areverse",
                        "-ar", "48000", "-ac", "2", wav_path,
                    ],
                    check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
                )
                return
            except Exception:
                if attempt == 3:
                    raise
                await asyncio.sleep(1.5 * (attempt + 1))


def load_pages(work_dir, mod_name):
    p = os.path.join(work_dir, f"{mod_name}.py")
    spec = importlib.util.spec_from_file_location(mod_name, p)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.PAGES


async def build(part_num):
    work_dir = f"videos/maths9_ch4_part{part_num}_16x9"
    mod_name = f"ch4_part{part_num}_data"
    PAGES = load_pages(work_dir, mod_name)

    audio_dir = os.path.join(work_dir, "audio")
    os.makedirs(audio_dir, exist_ok=True)
    sem = asyncio.Semaphore(8)
    tasks = []
    for pi, pg in enumerate(PAGES):
        for ri, r in enumerate(pg["rows"]):
            mp3 = os.path.join(audio_dir, f"p{pi:02d}_r{ri:02d}.mp3")
            wav = os.path.join(audio_dir, f"p{pi:02d}_r{ri:02d}.wav")
            r["_wav"] = wav
            tasks.append(synth_one(sem, r["speak"], mp3, wav))
    await asyncio.gather(*tasks)

    concat_list = os.path.join(work_dir, "concat_audio.txt")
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
        badge = re.sub(r"\s*\(PP?\.\s*[\d–-]+\)", "", pg.get("badge", "")).strip()
        pages_js.append({
            "mode": pg.get("mode", "split"),
            "mood": pg.get("mood", "concept" if pg.get("mode") == "full" else "solve"),
            "badge": badge,
            "title": pg.get("title", ""),
            "subtitle": pg.get("subtitle", ""),
            "question": pg.get("question", ""),
            "diagram": pg.get("diagram", "none"),
            "extra": pg.get("extra"),
            "t0": round(pg_t0, 3),
            "t1": round(pg_t1, 3),
            "rows": rows_js,
        })

    with open(concat_list, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")

    cut_wav = os.path.join(work_dir, "cut.wav")
    subprocess.run(
        ["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", concat_list, "-c:a", "pcm_s16le", cut_wav],
        check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )
    dur = probe_duration(cut_wav)
    cut_mp4 = os.path.join(work_dir, "cut.mp4")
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
        f"CLASS 9 MATHS • CH 4 (PART {part_num}): EXPLORING ALGEBRAIC IDENTITIES",
    )
    with open(os.path.join(work_dir, "story.js"), "w", encoding="utf-8") as f:
        f.write(story_js)

    edit_json = {
        "input": f"{work_dir}/cut.mp4",
        "output": f"{work_dir}/final.mp4",
        "source": {
            "path": f"{work_dir}/cut.mp4",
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
        "story": f"{work_dir}/story.js",
        "captions_mode": "none",
    }
    with open(os.path.join(work_dir, "edit.json"), "w", encoding="utf-8") as f:
        json.dump(edit_json, f, indent=1)
    print(f"CH4 PART {part_num} BUILT: {len(pages_js)} pages, {dur:.2f}s ({dur/60:.2f} min)")


if __name__ == "__main__":
    part = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    asyncio.run(build(part))
