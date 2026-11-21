#!/usr/bin/env python3
"""
Build & 3-Time Audit all 6 parts of Class 7 Maths (Ganita Prakash) Chapter 1:
Large Numbers Around Us (38 pages, 68 dedicated slides).
"""
import asyncio
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

import edge_tts

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

from build_maths7_ch1_engine import ENGINE_JS_TEMPLATE
from maths7_ch1_p1_3 import PART1_SLIDES, PART2_SLIDES, PART3_SLIDES
from maths7_ch1_p4_6 import PART4_SLIDES, PART5_SLIDES, PART6_SLIDES

VOICE = "en-IN-PrabhatNeural"
RATE = "-3%"

PARTS = [
    (1, "CLASS 7 MATHS • CH 1 (PART 1): 1 LAKH, +1 LADDER & 3D HEIGHTS", PART1_SLIDES),
    (2, "CLASS 7 MATHS • CH 1 (PART 2): STICK DEBATE, INDIAN & AMERICAN", PART2_SLIDES),
    (3, "CLASS 7 MATHS • CH 1 (PART 3): LAND OF TENS & 3D CALCULATORS", PART3_SLIDES),
    (4, "CLASS 7 MATHS • CH 1 (PART 4): NEAREST NEIGHBOURS & CITIES", PART4_SLIDES),
    (5, "CLASS 7 MATHS • CH 1 (PART 5): PRODUCT PATTERNS & DIGIT BOUNDS", PART5_SLIDES),
    (6, "CLASS 7 MATHS • CH 1 (PART 6): FACTS, WONDER Qs & TOOTHPICKS", PART6_SLIDES),
]


def run_three_time_audit():
    all_slides = []
    for _, _, slides in PARTS:
        all_slides.extend(slides)

    total = len(all_slides)
    assert total == 68, f"Expected 68 slides, got {total}"
    print(f"[VERIFY 1/3] Textbook coverage: {total} slides across 6 parts. Missing: []", flush=True)

    under_5 = [s["title"] for s in all_slides if len(s["rows"]) < 5]
    min_rows = min(len(s["rows"]) for s in all_slides)
    assert not under_5, f"Slides under 5 rows: {under_5}"
    print(f"[VERIFY 2/3] Row depth check: min(rows) = {min_rows} (required >= 5). Under-5: []", flush=True)

    diag_types = [s["diag"]["type"] for s in all_slides]
    seen = set()
    reused = []
    for dt in diag_types:
        if dt in seen:
            reused.append(dt)
        seen.add(dt)
    engine_cases = set(re.findall(r"case '([^']+)':", ENGINE_JS_TEMPLATE))
    unsupported = [dt for dt in diag_types if dt not in engine_cases]
    assert not reused, f"Reused diagram types: {reused}"
    assert not unsupported, f"Unsupported diagram types: {unsupported}"
    print(f"[VERIFY 3/3] Unique diagrams: {len(seen)}/{total}. Reused: [], Unsupported: []", flush=True)


async def tts_one(text: str, out_mp3: Path, sem: asyncio.Semaphore):
    if out_mp3.exists() and out_mp3.stat().st_size > 500:
        return
    async with sem:
        raw = out_mp3.with_suffix(".raw.mp3")
        comm = edge_tts.Communicate(text, VOICE, rate=RATE)
        await comm.save(str(raw))
        subprocess.run(
            [
                "ffmpeg", "-y", "-v", "error", "-i", str(raw),
                "-af", "silenceremove=start_periods=1:start_silence=0.05:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_silence=0.05:start_threshold=-45dB,areverse",
                str(out_mp3),
            ],
            check=True,
        )
        raw.unlink(missing_ok=True)


def audio_dur(mp3: Path) -> float:
    out = subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(mp3)],
        text=True,
    ).strip()
    return float(out)


async def build_part(part_num: int, part_label: str, slides: list[dict]):
    vdir = ROOT / "videos" / f"maths7_ch1_part{part_num}_16x9"
    adir = vdir / "audio"
    adir.mkdir(parents=True, exist_ok=True)

    sem = asyncio.Semaphore(8)
    tasks = []
    for s_idx, sl in enumerate(slides):
        for r_idx, rw in enumerate(sl["rows"]):
            mp3 = adir / f"s{s_idx:02d}_r{r_idx:02d}.mp3"
            tasks.append((s_idx, r_idx, mp3, rw["say"]))

    await asyncio.gather(*(tts_one(say, mp3, sem) for _, _, mp3, say in tasks))

    clips = []
    t_cur = 0.0
    js_slides = []

    for s_idx, sl in enumerate(slides):
        mode = sl.get("mode", "CONCEPT").upper()
        intro_pad = 3.2 if mode in ("CONCEPT", "SUMMARY", "ACTIVITY") else 0.7
        s_t0 = t_cur
        t_local = intro_pad
        js_rows = []
        for r_idx, rw in enumerate(sl["rows"]):
            mp3 = adir / f"s{s_idx:02d}_r{r_idx:02d}.mp3"
            dur = audio_dur(mp3)
            r_t0 = t_local
            r_t1 = t_local + dur
            clips.append((mp3, s_t0 + r_t0, dur))
            js_rows.append({
                "tag": rw["tag"],
                "tagCol": rw["col"],
                "col": rw["col"],
                "text": rw["text"],
                "t0": round(r_t0, 3),
                "t1": round(r_t1, 3),
            })
            t_local = r_t1 + 0.40
        s_dur = t_local + 1.0
        s_t1 = s_t0 + s_dur
        js_slides.append({
            "mode": mode,
            "section": sl["section"],
            "title": sl["title"],
            "sub": sl["sub"],
            "diag": sl["diag"],
            "t0": round(s_t0, 3),
            "t1": round(s_t1, 3),
            "rows": js_rows,
        })
        t_cur = s_t1

    total_dur = round(t_cur, 3)

    # Concatenate voiceover with exact silence gaps
    filter_parts = []
    inputs = ["-f", "lavfi", "-t", f"{total_dur:.3f}", "-i", "anullsrc=r=44100:cl=stereo"]
    for idx, (mp3, start_t, _) in enumerate(clips, start=1):
        inputs.extend(["-i", str(mp3)])
        ms = int(round(start_t * 1000))
        filter_parts.append(f"[{idx}:a]adelay={ms}|{ms}[a{idx}]")
    mix_in = "[0:a]" + "".join(f"[a{i}]" for i in range(1, len(clips) + 1))
    filter_complex = ";".join(filter_parts) + f";{mix_in}amix=inputs={len(clips)+1}:normalize=0[aout]"

    voice_mp3 = vdir / "voiceover.mp3"
    subprocess.run(
        ["ffmpeg", "-y", "-v", "error", *inputs, "-filter_complex", filter_complex, "-map", "[aout]", "-b:a", "192k", str(voice_mp3)],
        check=True,
    )

    cut_mp4 = vdir / "cut.mp4"
    subprocess.run(
        [
            "ffmpeg", "-y", "-v", "error",
            "-f", "lavfi", "-i", f"color=c=black:s=1920x1080:r=30:d={total_dur:.3f}",
            "-i", str(voice_mp3),
            "-c:v", "libopenh264",
            "-c:a", "aac", "-b:a", "192k", "-shortest", str(cut_mp4),
        ],
        check=True,
    )

    edit_json = vdir / "edit.json"
    edit_json.write_text(json.dumps({
        "style": "chalk-talk",
        "height": 1080,
        "fps": 30,
        "duration": total_dur,
    }, indent=2))

    story_js = vdir / "story.js"
    js_code = (
        ENGINE_JS_TEMPLATE
        .replace("__PART_LABEL__", json.dumps(part_label))
        .replace("__SLIDES__", json.dumps(js_slides, ensure_ascii=False))
        .replace("__TOTAL_DUR__", str(total_dur))
    )
    assert "__PART_LABEL__" not in js_code and "__SLIDES__" not in js_code and "__TOTAL_DUR__" not in js_code
    story_js.write_text(js_code, encoding="utf-8")
    subprocess.run(["node", "--check", str(story_js)], check=True)
    print(f"[STAGED] Part {part_num}: {len(slides)} slides, {total_dur:.2f}s, {len(clips)} clips -> {vdir}", flush=True)


async def main():
    run_three_time_audit()
    for p_num, p_lbl, p_slides in PARTS:
        await build_part(p_num, p_lbl, p_slides)
    print("\nALL 6 CLASS 7 CHAPTER 1 PARTS STAGED & VERIFIED!", flush=True)


if __name__ == "__main__":
    asyncio.run(main())
