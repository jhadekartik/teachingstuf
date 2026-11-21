# -*- coding: utf-8 -*-
"""
Build & 3-Time Verify Class 8 Maths (Part-II) Chapter 4 (6 Parts, 63 Slides)
Exploring Some Geometric Themes
"""
import asyncio
import json
import re
import subprocess
import sys
from pathlib import Path

import edge_tts

ROOT = Path("/Users/jhadekartik/Downloads/animationonpeaks")
sys.path.insert(0, str(ROOT / "scripts"))

from build_maths8_p2_ch4_engine import ENGINE_JS_TEMPLATE
from maths8_p2_ch4_p1_3 import PART_1_SLIDES, PART_2_SLIDES, PART_3_SLIDES
from maths8_p2_ch4_p4_6 import PART_4_SLIDES, PART_5_SLIDES, PART_6_SLIDES

VOICE = "en-IN-PrabhatNeural"
RATE = "-3%"

PARTS = [
    ("part1", "maths8_p2_ch4_part1_16x9", "CLASS 8 MATHS (PART-II) • CH 4 (PART 1): FRACTALS & ART", PART_1_SLIDES),
    ("part2", "maths8_p2_ch4_part2_16x9", "CLASS 8 MATHS (PART-II) • CH 4 (PART 2): IMAGINATION & PROFILES", PART_2_SLIDES),
    ("part3", "maths8_p2_ch4_part3_16x9", "CLASS 8 MATHS (PART-II) • CH 4 (PART 3): EULER & CUBE/CUBOID NETS", PART_3_SLIDES),
    ("part4", "maths8_p2_ch4_part4_16x9", "CLASS 8 MATHS (PART-II) • CH 4 (PART 4): CURVED NETS & SHORTEST PATH", PART_4_SLIDES),
    ("part5", "maths8_p2_ch4_part5_16x9", "CLASS 8 MATHS (PART-II) • CH 4 (PART 5): PROJECTIONS, SHADOWS & VIEWS", PART_5_SLIDES),
    ("part6", "maths8_p2_ch4_part6_16x9", "CLASS 8 MATHS (PART-II) • CH 4 (PART 6): ISOMETRIC GRIDS & SUMMARY", PART_6_SLIDES),
]

SUPPORTED_DIAG_TYPES = set(re.findall(r"case '([^']+)':", ENGINE_JS_TEMPLATE))


def run_three_time_verification():
    print("=" * 72)
    print("RUNNING 3-TIME PRE-RENDER QUALITY GATE (CLASS 8 PART-II CH 4)")
    print("=" * 72)

    all_slides = []
    expected_keywords = [
        "Fractals", "Carpet", "8ⁿ", "Gasket", "Set 1 Q1", "Set 1 Q2", "Set 1 Q3",
        "Koch", "Set 2 Q2", "Set 2 Q3", "Khajuraho", "Tesla", "Imagination Q3",
        "Imagination Q4", "Profiles", "Q5", "Q6", "Q7", "Q8", "Q9", "Q10", "Q11", "Q12",
        "Basic 3D Solids", "Euler", "Fig 4.1", "Q1(i)", "Q1(ii)", "Q1(iii)", "Q1(iv)",
        "Q1(v)", "Q1(vi)", "11 Possible Nets", "Q3(i)", "Q3(ii)", "Tetrahedron",
        "Cylinder", "Cone", "Octahedron", "Dodecahedron", "Ant & Laddu", "Unfolding Matters",
        "Try This", "Orthographic Projections", "Projected Length", "3 Orthographic Views",
        "p. 92", "p. 93", "Shadows", "p. 95 Q1", "p. 95 Q2(i)", "p. 95 Q2(ii)", "p. 95 Q2(iii)",
        "p. 96 Q3", "p. 97 Q5", "p. 97 Q6", "Isometric Projection", "Tetris", "p. 101 Q2",
        "p. 101 Q3", "p. 101 Q4(i)", "p. 102 Q4(ii)", "Summary",
    ]
    combined = []
    for pkey, _, _, slides in PARTS:
        for s in slides:
            all_slides.append((pkey, s))
            combined.append(s["title"] + " " + s["section"])

    joined = "\n".join(combined)
    missing_kw = [kw for kw in expected_keywords if kw not in joined]
    print(f"[VERIFY 1/3] Textbook coverage: {len(all_slides)} slides across 6 parts. Missing: {missing_kw}")
    assert not missing_kw, f"Missing textbook topics: {missing_kw}"

    min_rows = 999
    bad_slides = []
    for pkey, s in all_slides:
        rc = len(s["rows"])
        if rc < min_rows:
            min_rows = rc
        if rc < 5:
            bad_slides.append((pkey, s["title"], rc))
        for r in s["rows"]:
            assert r.get("label") and r.get("text") and r.get("speech"), f"Empty row field in {s['title']}"
    print(f"[VERIFY 2/3] Row depth check: min(rows) = {min_rows} (required >= 5). Under-5: {bad_slides}")
    assert not bad_slides, f"Slides below 5 rows: {bad_slides}"

    diag_types = [s["diag"]["type"] for _, s in all_slides]
    unique_diags = set(diag_types)
    reused = [dt for dt in unique_diags if diag_types.count(dt) > 1]
    unsupported = [dt for dt in unique_diags if dt not in SUPPORTED_DIAG_TYPES]
    print(f"[VERIFY 3/3] Unique diagrams: {len(unique_diags)}/{len(all_slides)}. Reused: {reused}, Unsupported: {unsupported}")
    assert not reused, f"Reused diagram templates: {reused}"
    assert not unsupported, f"Unsupported diagram types: {unsupported}"
    print("ALL 3 VERIFICATION CHECKS PASSED (ZERO REUSED DIAGRAMS)!\n")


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
            check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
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
        cursor_t += 0.55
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
            if "FORMULA" in u or "THEOREM" in u or "RULE" in u:
                tag_col, txt_col = "#fbbf24", "#fde047"
            elif "ANSWER" in u or "CONCLUSION" in u or "FINAL" in u:
                tag_col, txt_col = "#34d399", "#4ade80"
            elif "TIP" in u or "PARADOX" in u:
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

    mixed_m4a = vdir / "narration_mixed.m4a"
    inputs, filters, labels = [], [], []
    for idx, (clip_path, start_t) in enumerate(audio_clips):
        inputs.extend(["-i", str(clip_path)])
        delay_ms = int(round(start_t * 1000))
        lbl = f"a{idx}"
        filters.append(f"[{idx}:a]adelay={delay_ms}|{delay_ms},aresample=48000[{lbl}]")
        labels.append(f"[{lbl}]")

    amix_filter = ";".join(filters) + f";{''.join(labels)}amix=inputs={len(audio_clips)}:normalize=0,volume=1.35[aout]"
    subprocess.run(
        ["ffmpeg", "-y"] + inputs + ["-filter_complex", amix_filter, "-map", "[aout]", "-t", str(total_dur), "-c:a", "aac", "-b:a", "192k", str(mixed_m4a)],
        check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )

    cut_mp4 = vdir / "cut.mp4"
    subprocess.run(
        [
            "ffmpeg", "-y",
            "-f", "lavfi", "-i", f"color=c=black:s=1920x1080:r=30:d={total_dur}",
            "-i", str(mixed_m4a),
            "-c:v", "libopenh264", "-b:v", "2M", "-pix_fmt", "yuv420p",
            "-c:a", "copy", "-shortest", str(cut_mp4),
        ],
        check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )

    slides_json = json.dumps(timed_slides, ensure_ascii=False, indent=2)
    story_js = (
        ENGINE_JS_TEMPLATE
        .replace("__PART_LABEL__", json.dumps(top_label))
        .replace("__SLIDES__", slides_json)
        .replace("__TOTAL_DUR__", str(total_dur))
    )
    story_path = vdir / "story.js"
    story_path.write_text(story_js, encoding="utf-8")
    subprocess.run(["node", "--check", str(story_path)], check=True)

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
    print(f"  Staged & syntax-checked {vdir}\n")


async def main():
    run_three_time_verification()
    for pkey, folder_name, top_label, slides in PARTS:
        await build_part(pkey, folder_name, top_label, slides)
    print("ALL 6 PARTS VERIFIED AND STAGED!")


if __name__ == "__main__":
    asyncio.run(main())
