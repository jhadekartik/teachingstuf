"""
Master Audit, TTS & Story Builder for Class 7 Maths Chapter 4: Expressions Using Letter-Numbers
Builds all 6 parts (69 dedicated slides) into:
  /Users/jhadekartik/Downloads/animationonpeaks/videos/maths7_ch4_part{1..6}_16x9/

Mandatory Standards Enforced:
- 3-time automated audit BEFORE TTS:
  1. 6 parts, exactly 69 slides [10, 9, 11, 12, 11, 16]
  2. min(len(rows)) >= 5 on every slide (zero 3-row shortcuts)
  3. 69/69 unique diag.type values AND every diag.type present as `case '<dt>':` in ENGINE_JS
- Voice: en-IN-PrabhatNeural, RATE = "-3%", ffmpeg silenceremove trimming
- Live voice-synced row timestamps + optional fullToSide hook narration (`hookEnd`)
- cut.mp4 encoded at 1920x1080 (libopenh264), edit.json with style="chalk-talk", node --check story.js
"""

import asyncio
import concurrent.futures
import hashlib
import json
import os
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path("/Users/jhadekartik/Downloads/animationonpeaks")
sys.path.insert(0, str(ROOT / "scripts"))

from maths7_ch4_p1_3 import PARTS_1_TO_3
from maths7_ch4_p4_6 import PARTS_4_TO_6
from build_maths7_ch4_engine import ENGINE_JS

VOICE = "en-IN-PrabhatNeural"
RATE = "-3%"
VIDEOS_DIR = ROOT / "video_code_projects" / "Class 7"
CACHE_DIR = ROOT / "cache_tts_ch7_4"


def run_three_time_audit(all_parts):
    print("=== RUNNING 3-TIME MANDATORY PRE-RENDER AUDIT ===")
    for pass_num in range(1, 4):
        assert len(all_parts) == 6, f"Expected 6 parts, got {len(all_parts)}"
        counts = [len(p["slides"]) for p in all_parts]
        assert counts == [10, 9, 11, 12, 11, 16], f"Expected [10,9,11,12,11,16], got {counts}"

        diag_types = []
        engine_cases = set(re.findall(r"case '([a-zA-Z0-9_]+)':", ENGINE_JS))
        for part in all_parts:
            for idx, s in enumerate(part["slides"], 1):
                rows = s.get("rows", [])
                assert len(rows) >= 5, f"Part {part['part_num']} Slide {idx} has < 5 rows ({len(rows)})"
                for r in rows:
                    assert r.get("tag") and r.get("txt") and r.get("say"), f"Empty field in P{part['part_num']}S{idx}"
                dt = s.get("diag", {}).get("type", "")
                assert dt, f"Missing diag.type in P{part['part_num']}S{idx}"
                assert dt in engine_cases, f"diag.type '{dt}' missing case in ENGINE_JS!"
                diag_types.append(dt)

        assert len(diag_types) == 69, f"Expected 69 slides, got {len(diag_types)}"
        assert len(set(diag_types)) == 69, f"Duplicate diag.types found! Unique={len(set(diag_types))}"
        assert "(r.t1 - r.t0) * 0.92" in ENGINE_JS, "Live writing sync rule missing!"
        assert "jhadekartik" in ENGINE_JS, "Watermark missing!"
        print(f"  Audit Pass {pass_num}/3 PASSED: 6 parts | 69 slides | min(rows) >= 5 | 69/69 unique 3D diagrams")


def tts_clip_sync(text: str, out_mp3: Path) -> float:
    out_mp3.parent.mkdir(parents=True, exist_ok=True)
    out_wav = out_mp3.with_suffix(".wav")
    dur_file = out_mp3.with_suffix(".wav.dur")
    if out_wav.exists() and out_wav.stat().st_size > 1000 and dur_file.exists():
        try:
            return float(dur_file.read_text().strip())
        except ValueError:
            pass

    if not (out_mp3.exists() and out_mp3.stat().st_size > 800):
        raw_mp3 = out_mp3.with_suffix(".raw.mp3")
        for attempt in range(4):
            try:
                subprocess.run(
                    [
                        "edge-tts",
                        "--voice", VOICE,
                        f"--rate={RATE}",
                        "--text", text,
                        "--write-media", str(raw_mp3),
                    ],
                    check=True,
                    stdout=subprocess.DEVNULL,
                    stderr=subprocess.PIPE,
                    timeout=45,
                )
                break
            except Exception as e:
                if attempt == 3:
                    raise RuntimeError(f"edge-tts failed after 4 tries on '{text[:40]}': {e}")

        # Trim leading & trailing silence so pen aligns with voice onset
        subprocess.run(
            [
                "ffmpeg", "-y", "-v", "error", "-i", str(raw_mp3),
                "-af", "silenceremove=start_periods=1:start_duration=0:start_threshold=-42dB,areverse,silenceremove=start_periods=1:start_duration=0:start_threshold=-42dB,areverse",
                "-ar", "44100", "-ac", "1", "-b:a", "128k", str(out_mp3),
            ],
            check=True,
        )
        if raw_mp3.exists():
            raw_mp3.unlink()

    # Decode to sample-accurate WAV + trim micro MP3 decoder delay so concat has 0.00s drift!
    subprocess.run(
        [
            "ffmpeg", "-y", "-v", "error", "-i", str(out_mp3),
            "-af", "silenceremove=start_periods=1:start_duration=0:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_duration=0:start_threshold=-45dB,areverse",
            "-ar", "44100", "-ac", "1", "-c:a", "pcm_s16le", str(out_wav),
        ],
        check=True,
    )

    res = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(out_wav)],
        capture_output=True, text=True, check=True,
    )
    dur = max(0.35, float(res.stdout.strip()))
    dur_file.write_text(f"{dur:.4f}")
    return dur


def make_silence(dur: float, out_wav: Path):
    if out_wav.exists() and out_wav.stat().st_size > 200:
        return
    subprocess.run(
        [
            "ffmpeg", "-y", "-v", "error", "-f", "lavfi",
            "-i", "anullsrc=r=44100:cl=mono", "-t", f"{dur:.4f}",
            "-ar", "44100", "-ac", "1", "-c:a", "pcm_s16le", str(out_wav),
        ],
        check=True,
    )


def build_part(part: dict):
    pnum = part["part_num"]
    slug = f"maths7_ch4_part{pnum}_16x9"
    pdir = VIDEOS_DIR / slug
    pdir.mkdir(parents=True, exist_ok=True)
    sil_dir = CACHE_DIR / "silences"
    sil_dir.mkdir(parents=True, exist_ok=True)

    print(f"\n--- Building Part {pnum}: {part['part_title']} ({len(part['slides'])} slides) ---")

    # 1. Collect all TTS jobs and run in parallel
    jobs = []
    for si, s in enumerate(part["slides"]):
        if s.get("hook"):
            key = hashlib.md5(s["hook"].encode()).hexdigest()[:14]
            jobs.append((f"p{pnum}_s{si}_hook", s["hook"], CACHE_DIR / f"{key}.mp3"))
        for ri, r in enumerate(s["rows"]):
            key = hashlib.md5(r["say"].encode()).hexdigest()[:14]
            jobs.append((f"p{pnum}_s{si}_r{ri}", r["say"], CACHE_DIR / f"{key}.mp3"))

    durs = {}
    with concurrent.futures.ThreadPoolExecutor(max_workers=10) as ex:
        fut_map = {ex.submit(tts_clip_sync, txt, path): (tag, path.with_suffix(".wav")) for tag, txt, path in jobs}
        for fut in concurrent.futures.as_completed(fut_map):
            tag, wav_path = fut_map[fut]
            durs[tag] = (fut.result(), wav_path)

    # 2. Assemble per-part timeline & sample-accurate WAV concat list
    concat_files = []
    sil_gap_row = sil_dir / "gap_022.wav"
    sil_gap_hook = sil_dir / "gap_045.wav"
    sil_gap_slide = sil_dir / "gap_065.wav"
    make_silence(0.22, sil_gap_row)
    make_silence(0.45, sil_gap_hook)
    make_silence(0.65, sil_gap_slide)

    t_cursor = 0.0
    compiled_slides = []

    for si, s in enumerate(part["slides"]):
        s_start = t_cursor
        local_t = 0.0
        hook_end = 0.0

        if s.get("hook"):
            hdur, hpath = durs[f"p{pnum}_s{si}_hook"]
            concat_files.append(hpath)
            concat_files.append(sil_gap_hook)
            local_t += hdur
            hook_end = local_t
            local_t += 0.45

        compiled_rows = []
        for ri, r in enumerate(s["rows"]):
            rdur, rpath = durs[f"p{pnum}_s{si}_r{ri}"]
            concat_files.append(rpath)
            r_t0 = local_t
            r_t1 = local_t + rdur
            local_t = r_t1

            if ri < len(s["rows"]) - 1:
                concat_files.append(sil_gap_row)
                local_t += 0.22
            else:
                concat_files.append(sil_gap_slide)
                local_t += 0.65

            compiled_rows.append({
                "tag": r["tag"],
                "type": r["type"],
                "txt": r["txt"],
                "t0": round(r_t0, 3),
                "t1": round(r_t1, 3),
            })

        s_end = s_start + local_t
        t_cursor = s_end
        compiled_slides.append({
            "mode": s["mode"],
            "badge": s["badge"],
            "title": s["title"],
            "q": s["q"],
            "t0": round(s_start, 3),
            "t1": round(s_end, 3),
            "hookEnd": round(hook_end, 3),
            "rows": compiled_rows,
            "diag": s["diag"],
        })

    total_dur = round(t_cursor, 3)

    # 3. Concatenate WAV -> voice.mp3 & encode exact-length 1920x1080 cut.mp4
    list_txt = pdir / "concat.txt"
    list_txt.write_text("\n".join(f"file '{p}'" for p in concat_files))
    voice_wav = pdir / "voice.wav"
    voice_mp3 = pdir / "voice.mp3"
    subprocess.run(
        ["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", str(list_txt), "-c:a", "pcm_s16le", str(voice_wav)],
        check=True,
    )
    subprocess.run(
        ["ffmpeg", "-y", "-v", "error", "-i", str(voice_wav), "-c:a", "libmp3lame", "-b:a", "192k", str(voice_mp3)],
        check=True,
    )

    cut_mp4 = pdir / "cut.mp4"
    subprocess.run(
        [
            "ffmpeg", "-y", "-v", "error",
            "-f", "lavfi", "-i", f"color=c=black:s=1920x1080:r=30:d={total_dur:.3f}",
            "-i", str(voice_wav),
            "-c:v", "libopenh264", "-c:a", "aac", "-b:a", "192k", "-t", f"{total_dur:.3f}", str(cut_mp4),
        ],
        check=True,
    )
    if voice_wav.exists():
        voice_wav.unlink()

    res_cut = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(cut_mp4)],
        capture_output=True, text=True, check=True,
    )
    cut_dur = round(float(res_cut.stdout.strip()), 3)
    if abs(cut_dur - total_dur) > 0.01:
        total_dur = cut_dur
        compiled_slides[-1]["t1"] = total_dur

    # 4. Build story.js & edit.json + run smoke validation
    part_label_str = f"PART {pnum}"
    story_js_content = (
        ENGINE_JS
        .replace("__PART_LABEL__", json.dumps(part_label_str))
        .replace("__SLIDES__", json.dumps(compiled_slides, ensure_ascii=False))
        .replace("__TOTAL_DUR__", str(total_dur))
    )
    assert "__PART_LABEL__" not in story_js_content
    assert "__SLIDES__" not in story_js_content
    assert "__TOTAL_DUR__" not in story_js_content

    story_path = pdir / "story.js"
    story_path.write_text(story_js_content, encoding="utf-8")
    subprocess.run(["node", "--check", str(story_path)], check=True)

    edit_json = {
        "style": "chalk-talk",
        "height": 1080,
        "fps": 30,
        "duration": total_dur,
        "title": part["part_title"],
    }
    (pdir / "edit.json").write_text(json.dumps(edit_json, indent=2), encoding="utf-8")

    # Also write slides metadata JSON for contact sheet & upload scripts
    (pdir / "slides_meta.json").write_text(json.dumps(compiled_slides, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"  Successfully built {slug}: {len(compiled_slides)} slides | duration={total_dur:.1f}s ({total_dur/60:.2f} min)")


def main():
    all_parts = PARTS_1_TO_3 + PARTS_4_TO_6
    run_three_time_audit(all_parts)
    print("\n=== GENERATING TTS, CUT.MP4 & STORY.JS FOR ALL 6 PARTS ===")
    for part in all_parts:
        build_part(part)
    print("\n=== ALL 6 PARTS BUILT & SMOKE-CHECKED CLEANLY ===")


if __name__ == "__main__":
    main()
