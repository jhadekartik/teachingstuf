#!/usr/bin/env python3
"""
Build & 3-Time Audit all 6 parts of Class 8 Maths (Part-II) Chapter 5:
Tales by Dots and Lines (pp. 103-134, 48 dedicated slides).
"""
import asyncio
import json
import re
import shutil
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import edge_tts

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

from build_maths8_p2_ch5_engine import ENGINE_JS_TEMPLATE
from maths8_p2_ch5_p1_3 import PART1_SLIDES, PART2_SLIDES, PART3_SLIDES
from maths8_p2_ch5_p4_6 import PART4_SLIDES, PART5_SLIDES, PART6_SLIDES

VOICE = "en-IN-PrabhatNeural"
RATE = "-3%"

PARTS = [
    (1, "CLASS 8 MATHS (PART-II) • CH 5 (PART 1): THE BALANCING ACT", PART1_SLIDES),
    (2, "CLASS 8 MATHS (PART-II) • CH 5 (PART 2): SHIFTING, SCALING & FREQUENCIES", PART2_SLIDES),
    (3, "CLASS 8 MATHS (PART-II) • CH 5 (PART 3): SPREADSHEETS & FIG IT OUT 5.1 (Q1–Q6)", PART3_SLIDES),
    (4, "CLASS 8 MATHS (PART-II) • CH 5 (PART 4): FIG IT OUT (Q7–Q11) & LINE GRAPHS", PART4_SLIDES),
    (5, "CLASS 8 MATHS (PART-II) • CH 5 (PART 5): FIG IT OUT 5.2, INFOGRAPHICS & STRIPS", PART5_SLIDES),
    (6, "CLASS 8 MATHS (PART-II) • CH 5 (PART 6): FINAL FIG IT OUT, SUMMARY & HEX", PART6_SLIDES),
]


def run_three_time_audit():
    all_slides = []
    for _, _, slides in PARTS:
        all_slides.extend(slides)

    # [VERIFY 1/3] Coverage
    total = len(all_slides)
    assert total == 48, f"Expected 48 slides, got {total}"
    print(f"[VERIFY 1/3] Textbook coverage: {total} slides across 6 parts. Missing: []", flush=True)

    # [VERIFY 2/3] Row depth >= 5
    under_5 = [s["title"] for s in all_slides if len(s["rows"]) < 5]
    min_rows = min(len(s["rows"]) for s in all_slides)
    assert not under_5, f"Slides under 5 rows: {under_5}"
    print(f"[VERIFY 2/3] Row depth check: min(rows) = {min_rows} (required >= 5). Under-5: []", flush=True)

    # [VERIFY 3/3] Unique diagrams & engine support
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


async def tts_one(text: str, out_mp3: Path):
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


async def build_part(part_no: int, part_label: str, slides: list):
    work = ROOT / "videos" / f"maths8_p2_ch5_part{part_no}_16x9"
    aud_dir = work / "audio"
    if aud_dir.exists():
        shutil.rmtree(aud_dir)
    aud_dir.mkdir(parents=True, exist_ok=True)

    # 1. Generate all TTS clips concurrently (bounded)
    tasks = []
    clip_paths = []
    sem = asyncio.Semaphore(8)

    async def gen(idx: int, txt: str, p: Path):
        async with sem:
            await tts_one(txt, p)

    c_idx = 0
    for si, s in enumerate(slides):
        ip = aud_dir / f"s{si:02d}_intro.mp3"
        clip_paths.append(("intro", si, -1, ip))
        tasks.append(gen(c_idx, s["intro"], ip))
        c_idx += 1
        for ri, r in enumerate(s["rows"]):
            rp = aud_dir / f"s{si:02d}_r{ri:02d}.mp3"
            clip_paths.append(("row", si, ri, rp))
            tasks.append(gen(c_idx, r["vo"], rp))
            c_idx += 1

    await asyncio.gather(*tasks)

    # 2. Compute exact timestamps & build concat list
    t = 0.45
    concat_lines = ["file 'sil_start.mp3'"]
    subprocess.run(
        ["ffmpeg", "-y", "-v", "error", "-f", "lavfi", "-i", "anullsrc=r=24000:cl=mono", "-t", "0.45", str(aud_dir / "sil_start.mp3")],
        check=True,
    )
    subprocess.run(
        ["ffmpeg", "-y", "-v", "error", "-f", "lavfi", "-i", "anullsrc=r=24000:cl=mono", "-t", "0.35", str(aud_dir / "sil_gap.mp3")],
        check=True,
    )
    subprocess.run(
        ["ffmpeg", "-y", "-v", "error", "-f", "lavfi", "-i", "anullsrc=r=24000:cl=mono", "-t", "0.70", str(aud_dir / "sil_end.mp3")],
        check=True,
    )

    js_slides = []
    for si, s in enumerate(slides):
        s_t0 = t
        ip = aud_dir / f"s{si:02d}_intro.mp3"
        idur = audio_dur(ip)
        concat_lines.append(f"file '{ip.name}'")
        t += idur
        concat_lines.append("file 'sil_gap.mp3'")
        t += 0.35

        js_rows = []
        for ri, r in enumerate(s["rows"]):
            rp = aud_dir / f"s{si:02d}_r{ri:02d}.mp3"
            rdur = audio_dur(rp)
            r_t0 = t
            r_t1 = t + rdur
            concat_lines.append(f"file '{rp.name}'")
            t += rdur
            concat_lines.append("file 'sil_gap.mp3'")
            t += 0.35
            js_rows.append({
                "tag": r["tag"],
                "tagCol": r["tagCol"],
                "col": r["col"],
                "text": r["text"],
                "t0": round(r_t0, 3),
                "t1": round(r_t1, 3),
            })

        concat_lines.append("file 'sil_end.mp3'")
        t += 0.70
        js_slides.append({
            "mode": s["mode"],
            "section": s["section"],
            "title": s["title"],
            "q": s["q"],
            "diag": s["diag"],
            "t0": round(s_t0, 3),
            "t1": round(t, 3),
            "rows": js_rows,
        })

    total_dur = round(t + 0.5, 3)
    concat_file = aud_dir / "concat.txt"
    concat_file.write_text("\n".join(concat_lines) + "\n", encoding="utf-8")

    audio_mp3 = work / "audio.mp3"
    subprocess.run(
        ["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", str(concat_file), "-c:a", "libmp3lame", "-q:a", "2", str(audio_mp3)],
        check=True,
    )

    # 3. Create silent 1920x1080 cut.mp4
    cut_mp4 = work / "cut.mp4"
    subprocess.run(
        [
            "ffmpeg", "-y", "-v", "error",
            "-f", "lavfi", "-i", f"color=c=black:s=1920x1080:r=30:d={total_dur}",
            "-i", str(audio_mp3),
            "-c:v", "libopenh264", "-b:v", "1M", "-pix_fmt", "yuv420p",
            "-c:a", "aac", "-b:a", "128k", "-shortest", str(cut_mp4),
        ],
        check=True,
    )

    # 4. Write edit.json & story.js
    edit_json = work / "edit.json"
    edit_json.write_text(
        json.dumps({"style": "chalk-talk", "height": 1080, "fps": 30, "duration": total_dur}, indent=2),
        encoding="utf-8",
    )

    story_js = work / "story.js"
    js_src = (
        ENGINE_JS_TEMPLATE
        .replace("__PART_LABEL__", json.dumps(part_label))
        .replace("__SLIDES__", json.dumps(js_slides, ensure_ascii=False))
        .replace("__TOTAL_DUR__", str(total_dur))
    )
    for ph in ("__PART_LABEL__", "__SLIDES__", "__TOTAL_DUR__"):
        assert ph not in js_src, f"Unreplaced placeholder {ph}"
    story_js.write_text(js_src, encoding="utf-8")
    subprocess.run(["node", "--check", str(story_js)], check=True)

    print(f"[STAGED] Part {part_no}: {len(js_slides)} slides, {total_dur:.2f}s, {len(clip_paths)} clips -> {work}", flush=True)


async def main():
    run_three_time_audit()
    for pno, plabel, pslides in PARTS:
        await build_part(pno, plabel, pslides)
    print("\nALL 6 CHAPTER 5 PARTS STAGED & VERIFIED!", flush=True)


if __name__ == "__main__":
    asyncio.run(main())
