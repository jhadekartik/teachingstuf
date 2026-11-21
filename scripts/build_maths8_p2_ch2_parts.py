# -*- coding: utf-8 -*-
"""
Build & 3-Time Verify Class 8 Maths (Part-II) Chapter 2 (5 Parts)
The Baudhayana-Pythagoras Theorem
"""
import asyncio
import json
import os
import re
import subprocess
import sys
from pathlib import Path

import edge_tts

ROOT = Path("/Users/jhadekartik/Downloads/animationonpeaks")
sys.path.insert(0, str(ROOT / "scripts"))

from build_maths8_p2_ch2_engine import ENGINE_JS_TEMPLATE
from maths8_p2_ch2_p1_3 import PART_1_SLIDES, PART_2_SLIDES, PART_3_SLIDES
from maths8_p2_ch2_p4_5 import PART_4_SLIDES, PART_5_SLIDES

VOICE = "en-IN-PrabhatNeural"
RATE = "-3%"

PARTS = [
    ("part1", "maths8_p2_ch2_part1_16x9", "CLASS 8 MATHS (PART-II) • CH 2 (PART 1): DOUBLING & HALVING A SQUARE", PART_1_SLIDES),
    ("part2", "maths8_p2_ch2_part2_16x9", "CLASS 8 MATHS (PART-II) • CH 2 (PART 2): ROOT 2, SET 1 & EXAMPLES", PART_2_SLIDES),
    ("part3", "maths8_p2_ch2_part3_16x9", "CLASS 8 MATHS (PART-II) • CH 2 (PART 3): BAUDHĀYANA-PYTHAGORAS & SET 2", PART_3_SLIDES),
    ("part4", "maths8_p2_ch2_part4_16x9", "CLASS 8 MATHS (PART-II) • CH 2 (PART 4): TRIPLES, SET 3 & FERMAT", PART_4_SLIDES),
    ("part5", "maths8_p2_ch2_part5_16x9", "CLASS 8 MATHS (PART-II) • CH 2 (PART 5): LĪLĀVATĪ, SET 4 & PUZZLE", PART_5_SLIDES),
]

SUPPORTED_DIAG_TYPES = set(re.findall(r"case '([^']+)':", ENGINE_JS_TEMPLATE))


def run_three_time_verification():
    print("=" * 72)
    print("RUNNING 3-TIME PRE-RENDER QUALITY GATE (CLASS 8 PART-II CH 2)")
    print("=" * 72)

    all_slides = []
    # Check 1: Textbook completeness & structure
    expected_keywords = [
        "2×2 = 4×", "1.9", "E-W & N-S", "2 → 4 → 8", "Halving", "PQRS",
        "REST = 2 × PEAR", "1.414", "Never Terminates", "Euclid", "Set 1 Q1",
        "Set 1 Q2", "Set 1 Q3", "Example 1", "Example 2", "1.12", "Dissection",
        "Paper Activity", "3-4-5", "Set 2 Q1", "Set 2 Q2", "Set 2 Q3", "Set 2 Q4",
        "1.13", "Scaling", "Odd-Number", "Set 3 Q1", "Set 3 Q2", "Fermat",
        "Lotus", "Set 4 Q1", "Set 4 Q2", "Set 4 Q3", "Set 4 Q4", "Set 4 Q6",
        "Set 4 Q8", "Set 4 Q9", "Summary", "Puzzle"
    ]
    combined_titles = []
    for pkey, _, _, slides in PARTS:
        for s in slides:
            all_slides.append((pkey, s))
            combined_titles.append(s["title"] + " " + s["section"])

    joined = "\n".join(combined_titles)
    missing_kw = [kw for kw in expected_keywords if kw not in joined]
    print(f"[VERIFY 1/3] Textbook coverage check: {len(all_slides)} slides across 5 parts. Missing keywords: {missing_kw}")
    assert not missing_kw, f"Missing textbook topics: {missing_kw}"

    # Check 2: Minimum 5 rows per slide + valid speech
    min_rows = 999
    bad_slides = []
    for pkey, s in all_slides:
        rcount = len(s["rows"])
        if rcount < min_rows:
            min_rows = rcount
        if rcount < 5:
            bad_slides.append((pkey, s["title"], rcount))
        for r in s["rows"]:
            assert r.get("label") and r.get("text") and r.get("speech"), f"Empty field in {s['title']}"
    print(f"[VERIFY 2/3] Row depth check: min(rows) = {min_rows} (required >= 5). Under-5 slides: {bad_slides}")
    assert not bad_slides, f"Slides below 5 rows: {bad_slides}"

    # Check 3: Zero consecutive duplicate diagrams + all diag types supported
    consec_dupes = []
    unsupported_diags = []
    for pkey, _, _, slides in PARTS:
        prev_t = None
        for idx, s in enumerate(slides):
            dt = s["diag"]["type"]
            if dt not in SUPPORTED_DIAG_TYPES:
                unsupported_diags.append((pkey, s["title"], dt))
            if dt == prev_t:
                consec_dupes.append((pkey, idx, s["title"], dt))
            prev_t = dt
    print(f"[VERIFY 3/3] Diagram check: consec_dupes = {consec_dupes}, unsupported = {unsupported_diags}")
    assert not consec_dupes, f"Consecutive duplicate diagrams: {consec_dupes}"
    assert not unsupported_diags, f"Unsupported diagram types: {unsupported_diags}"
    print("ALL 3 VERIFICATION CHECKS PASSED!\n")


def ffprobe_duration(path: Path) -> float:
    out = subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "default=noprint_wrappers=1:nokey=1", str(path)],
        text=True,
    ).strip()
    return float(out)


async def synth_row(text: str, raw_mp3: Path, clean_mp3: Path) -> float:
    if not clean_mp3.exists() or clean_mp3.stat().st_size < 1000:
        comm = edge_tts.Communicate(text, VOICE, rate=RATE)
        await comm.save(str(raw_mp3))
        subprocess.run(
            [
                "ffmpeg", "-y", "-i", str(raw_mp3),
                "-af", "silenceremove=start_periods=1:start_duration=0.05:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_duration=0.05:start_threshold=-45dB,areverse",
                "-c:a", "libmp3lame", "-b:a", "192k", str(clean_mp3),
            ],
            check=True,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
    return ffprobe_duration(clean_mp3)


async def build_part(pkey: str, folder_name: str, top_label: str, slides: list):
    vdir = ROOT / "videos" / folder_name
    aud_dir = vdir / "audio"
    vdir.mkdir(parents=True, exist_ok=True)
    aud_dir.mkdir(parents=True, exist_ok=True)

    print(f"--- Building {folder_name} ({len(slides)} slides) ---")
    timed_slides = []
    audio_clips = []
    cursor_t = 0.45

    for si, s in enumerate(slides):
        slide_t0 = cursor_t
        cursor_t += 0.55  # brief visual lead-in
        timed_rows = []
        for ri, r in enumerate(s["rows"]):
            raw_mp3 = aud_dir / f"s{si:02d}_r{ri:02d}_raw.mp3"
            clean_mp3 = aud_dir / f"s{si:02d}_r{ri:02d}.mp3"
            dur = await synth_row(r["speech"], raw_mp3, clean_mp3)
            t0 = round(cursor_t, 3)
            t1 = round(cursor_t + dur, 3)
            audio_clips.append((clean_mp3, t0))
            tag = r["label"]
            u = tag.upper()
            if "FORMULA" in u or "THEOREM" in u or "SANSKRIT" in u:
                tag_col, txt_col = "#fbbf24", "#fde047"
            elif "ANSWER" in u or "CONCLUSION" in u or "FINAL" in u:
                tag_col, txt_col = "#34d399", "#4ade80"
            elif "TIP" in u:
                tag_col, txt_col = "#a855f7", "#e9d5ff"
            else:
                tag_col, txt_col = "#38bdf8", "#f8fafc"
            timed_rows.append({"tag": tag, "tagCol": tag_col, "col": txt_col, "text": r["text"], "t0": t0, "t1": t1})
            cursor_t = t1 + 0.35
        cursor_t += 0.65
        slide_t1 = round(cursor_t, 3)
        timed_slides.append({
            "mode": s["mode"],
            "section": s["section"],
            "title": s["title"],
            "subtitle": s["subtitle"],
            "diag": s["diag"],
            "t0": round(slide_t0, 3),
            "t1": slide_t1,
            "rows": timed_rows,
        })

    total_dur = round(cursor_t + 0.5, 2)
    print(f"  Total duration: {total_dur:.2f}s ({len(audio_clips)} voice clips)")

    # Build mixed audio track
    mixed_m4a = vdir / "narration_mixed.m4a"
    inputs = []
    filters = []
    labels = []
    for idx, (clip_path, start_t) in enumerate(audio_clips):
        inputs.extend(["-i", str(clip_path)])
        delay_ms = int(round(start_t * 1000))
        lbl = f"a{idx}"
        filters.append(f"[{idx}:a]adelay={delay_ms}|{delay_ms},aresample=48000[{lbl}]")
        labels.append(f"[{lbl}]")

    amix_filter = ";".join(filters) + f";{''.join(labels)}amix=inputs={len(audio_clips)}:normalize=0,volume=1.35[aout]"
    subprocess.run(
        ["ffmpeg", "-y"] + inputs + ["-filter_complex", amix_filter, "-map", "[aout]", "-t", str(total_dur), "-c:a", "aac", "-b:a", "192k", str(mixed_m4a)],
        check=True,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )

    # Build cut.mp4 (1920x1080 black base + narration)
    cut_mp4 = vdir / "cut.mp4"
    subprocess.run(
        [
            "ffmpeg", "-y",
            "-f", "lavfi", "-i", f"color=c=black:s=1920x1080:r=30:d={total_dur}",
            "-i", str(mixed_m4a),
            "-c:v", "libopenh264", "-b:v", "2M", "-pix_fmt", "yuv420p",
            "-c:a", "copy", "-shortest", str(cut_mp4),
        ],
        check=True,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )

    # Write story.js
    slides_json = json.dumps(timed_slides, ensure_ascii=False, indent=2)
    story_js = (
        ENGINE_JS_TEMPLATE
        .replace("__PART_LABEL__", json.dumps(top_label))
        .replace("__SLIDES__", slides_json)
        .replace("__TOTAL_DUR__", str(total_dur))
    )
    (vdir / "story.js").write_text(story_js, encoding="utf-8")

    # Write edit.json
    edit_json = {
        "input": "cut.mp4",
        "output": "final.mp4",
        "story": "story.js",
        "style": "chalk-talk",
        "width": 1920,
        "height": 1080,
        "fps": 30,
    }
    (vdir / "edit.json").write_text(json.dumps(edit_json, indent=2), encoding="utf-8")
    print(f"  Staged {vdir}/cut.mp4, story.js, edit.json\n")


async def main():
    run_three_time_verification()
    for pkey, folder_name, top_label, slides in PARTS:
        await build_part(pkey, folder_name, top_label, slides)
    print("ALL 5 PARTS VERIFIED AND STAGED!")


if __name__ == "__main__":
    asyncio.run(main())
