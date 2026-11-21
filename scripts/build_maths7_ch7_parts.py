#!/usr/bin/env python3
"""
Build all 6 parts of Class 7 Maths (Ganita Prakash) Chapter 7: A Tale of Three Intersecting Lines
Outputs to:
  /Users/jhadekartik/Downloads/animationonpeaks/video_code_projects/Class 7/maths7_ch7_part{1..6}_16x9/
Uses locked shared_board_layout.js (zero overlap, ctx.clip(), wrapLines, auto-shrink 20->15px).
"""

import asyncio
import hashlib
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path("/Users/jhadekartik/Downloads/animationonpeaks")
sys.path.insert(0, str(ROOT / "scripts"))

from maths7_ch7_p1_3 import PARTS_1_TO_3
from maths7_ch7_p4_6 import PARTS_4_TO_6
from build_maths7_ch7_diagrams import DIAGRAM_JS

VOICE = "en-IN-PrabhatNeural"
RATE = "-3%"
VIDEOS_DIR = ROOT / "video_code_projects" / "Class 7"
CACHE_DIR = ROOT / "cache_tts_ch7_7"
SHARED_LAYOUT_JS = (ROOT / "scripts" / "shared_board_layout.js").read_text(encoding="utf-8")


def run_three_time_audit(all_parts):
    print("=== RUNNING 3-TIME MANDATORY PRE-RENDER AUDIT ===")
    for pass_num in range(1, 4):
        assert len(all_parts) == 6, f"Expected 6 parts, got {len(all_parts)}"
        all_diags = []
        total_slides = 0
        for part in all_parts:
            for s in part["slides"]:
                total_slides += 1
                assert len(s["rows"]) >= 5, f"Part {part['part']} '{s['title']}' has < 5 rows!"
                dt = s["diag"]["type"]
                all_diags.append(dt)
                assert dt not in ("bar_model", "ratio_bars", "bar_model_dual"), f"Banned template {dt}"
                assert f"case '{dt}':" in DIAGRAM_JS, f"Missing diagram renderer case '{dt}' in DIAGRAM_JS!"
        assert len(set(all_diags)) == total_slides, (
            f"Duplicate diag types! Unique={len(set(all_diags))}, Total={total_slides}"
        )
        print(f"  [Audit Pass {pass_num}/3 PASSED] 6 Parts | {total_slides} Slides | {len(set(all_diags))} Unique Diagrams | All >=5 rows")


async def _gen_tts(text, out_mp3):
    import edge_tts
    comm = edge_tts.Communicate(text, VOICE, rate=RATE)
    await comm.save(str(out_mp3))


def get_tts_clip(text, idx_label):
    CACHE_DIR.mkdir(parents=True, exist_ok=True)
    h = hashlib.md5(f"{VOICE}|{RATE}|{text}".encode("utf-8")).hexdigest()[:12]
    raw_mp3 = CACHE_DIR / f"raw_{h}.mp3"
    clean_mp3 = CACHE_DIR / f"clean_{h}.mp3"

    if not clean_mp3.exists() or clean_mp3.stat().st_size < 1000:
        if not raw_mp3.exists() or raw_mp3.stat().st_size < 1000:
            asyncio.run(_gen_tts(text, raw_mp3))
        cmd = [
            "ffmpeg", "-y", "-i", str(raw_mp3),
            "-af", "silenceremove=start_periods=1:start_silence=0.05:start_threshold=-48dB,areverse,silenceremove=start_periods=1:start_silence=0.05:start_threshold=-48dB,areverse",
            "-ar", "44100", "-ac", "1", "-b:a", "128k", str(clean_mp3),
            "-loglevel", "error"
        ]
        subprocess.run(cmd, check=True)

    probe = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "json", str(clean_mp3)],
        capture_output=True, text=True, check=True
    )
    dur = float(json.loads(probe.stdout)["format"]["duration"])
    return clean_mp3, dur


def probe_duration(path):
    out = subprocess.check_output([
        "ffprobe", "-v", "error", "-show_entries", "format=duration",
        "-of", "default=noprint_wrappers=1:nokey=1", str(path)
    ]).decode().strip()
    return float(out)


def make_silence_mp3(dur_sec, out_path):
    subprocess.run([
        "ffmpeg", "-y", "-f", "lavfi", "-i", "anullsrc=r=44100:cl=mono",
        "-t", f"{dur_sec:.3f}", "-b:a", "128k", str(out_path), "-loglevel", "error"
    ], check=True)


def build_part(part_info):
    pnum = part_info["part"]
    slug = part_info["slug"]
    pdir = VIDEOS_DIR / slug
    pdir.mkdir(parents=True, exist_ok=True)
    CACHE_DIR.mkdir(parents=True, exist_ok=True)
    print(f"\n>>> Building Part {pnum}: {slug} ({len(part_info['slides'])} slides)")

    audio_segments = []
    sil_025 = CACHE_DIR / "sil_025.mp3"
    sil_045 = CACHE_DIR / "sil_045.mp3"
    sil_065 = CACHE_DIR / "sil_065.mp3"
    if not sil_025.exists(): make_silence_mp3(0.25, sil_025)
    if not sil_045.exists(): make_silence_mp3(0.45, sil_045)
    if not sil_065.exists(): make_silence_mp3(0.65, sil_065)

    cur_t = 0.0
    js_slides = []

    for s_idx, s in enumerate(part_info["slides"]):
        s_t0 = cur_t
        hook_end = 0.0
        if s.get("hook_vo"):
            clip, d = get_tts_clip(s["hook_vo"], f"p{pnum}_s{s_idx}_hook")
            audio_segments.append(clip)
            cur_t += d
            audio_segments.append(sil_045)
            cur_t += 0.45
            hook_end = cur_t - s_t0

        js_rows = []
        for r_idx, r in enumerate(s["rows"]):
            r_t0 = cur_t - s_t0
            clip, d = get_tts_clip(r["vo"], f"p{pnum}_s{s_idx}_r{r_idx}")
            audio_segments.append(clip)
            cur_t += d
            r_t1 = cur_t - s_t0
            js_rows.append({
                "tag": r["tag"],
                "type": r["type"],
                "txt": r["txt"],
                "t0": round(r_t0, 3),
                "t1": round(r_t1, 3),
            })
            audio_segments.append(sil_025)
            cur_t += 0.25

        audio_segments.append(sil_065)
        cur_t += 0.65
        s_t1 = cur_t

        js_slides.append({
            "mode": s["mode"],
            "badge": s["badge"],
            "title": s["title"],
            "q": s["q"],
            "t0": round(s_t0, 3),
            "t1": round(s_t1, 3),
            "hookEnd": round(hook_end, 3),
            "rows": js_rows,
            "diag": s["diag"],
        })

    # Concatenate voiceover (reuse if already built and concat.txt matches)
    concat_txt = pdir / "concat.txt"
    concat_body = "\n".join(f"file '{p}'" for p in audio_segments)
    vo_mp3 = pdir / "voiceover.mp3"
    need_audio = (not vo_mp3.exists()) or (not concat_txt.exists()) or (concat_txt.read_text(encoding="utf-8") != concat_body)
    if need_audio:
        concat_txt.write_text(concat_body, encoding="utf-8")
        subprocess.run([
            "ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(concat_txt),
            "-c:a", "libmp3lame", "-b:a", "192k", str(vo_mp3), "-loglevel", "error"
        ], check=True)

    # Probe exact concatenated audio duration & scale slide timestamps to 100% sync
    vo_dur = probe_duration(vo_mp3)
    ratio = vo_dur / max(cur_t, 1e-6)
    for s in js_slides:
        s["t0"] = round(s["t0"] * ratio, 3)
        s["t1"] = round(s["t1"] * ratio, 3)
        s["hookEnd"] = round(s["hookEnd"] * ratio, 3)
        for r in s["rows"]:
            r["t0"] = round(r["t0"] * ratio, 3)
            r["t1"] = round(r["t1"] * ratio, 3)
    total_dur = round(vo_dur, 3)
    print(f"  Exact synced duration: {total_dur:.3f}s ({total_dur/60:.2f} min, ratio={ratio:.5f})")

    # Create pure black 1920x1080 cut.mp4 (reuse if already exact duration)
    cut_mp4 = pdir / "cut.mp4"
    if need_audio or (not cut_mp4.exists()) or abs(probe_duration(cut_mp4) - total_dur) > 0.15:
        subprocess.run([
            "ffmpeg", "-y",
            "-f", "lavfi", "-i", f"color=c=black:s=1920x1080:r=30:d={total_dur:.3f}",
            "-i", str(vo_mp3),
            "-c:v", "libopenh264", "-b:v", "500k", "-pix_fmt", "yuv420p",
            "-c:a", "aac", "-b:a", "192k", "-shortest", str(cut_mp4),
            "-loglevel", "error"
        ], check=True)

    # Build story.js using locked SHARED_LAYOUT_JS
    header_label = f"CLASS 7 MATHS • CH 7 (PART {pnum}): THREE INTERSECTING LINES"
    story_js = f"""{SHARED_LAYOUT_JS}

(function () {{
  const HEADER_TEXT = {json.dumps(header_label)};
  const TOTAL_DUR = {total_dur};
  const SLIDES = {json.dumps(js_slides)};

{DIAGRAM_JS}

  function drawFrame(ctx, t) {{
    let cur = SLIDES[0];
    for (const s of SLIDES) {{
      if (t >= s.t0 && t <= s.t1) {{ cur = s; break; }}
      if (t > s.t1) cur = s;
    }}
    BOARD_LAYOUT.renderSlide(ctx, cur, Math.max(0, t - cur.t0), HEADER_TEXT, renderDiagram);
  }}

  window.EDIT = {{
    D: TOTAL_DUR,
    SPANS: [[0, TOTAL_DUR]],
    draw: drawFrame,
    score: function (sfx, d) {{
      if (sfx && typeof sfx.whoosh === 'function') {{
        for (const s of SLIDES) {{
          if (s.t0 > 0.5) sfx.whoosh(s.t0, 0.25, 0.12);
        }}
      }}
    }}
  }};
}})();
"""
    story_path = pdir / "story.js"
    story_path.write_text(story_js, encoding="utf-8")
    subprocess.run(["node", "--check", str(story_path)], check=True)

    # edit.json
    edit_json = {
        "style": "chalk-talk",
        "width": 1920,
        "height": 1080,
        "fps": 30,
        "duration": total_dur,
        "voiceover": "voiceover.mp3",
    }
    (pdir / "edit.json").write_text(json.dumps(edit_json, indent=2), encoding="utf-8")
    (pdir / "slides_meta.json").write_text(json.dumps(js_slides, indent=2), encoding="utf-8")
    print(f"  [OK] Built {slug} cleanly (node --check passed!)")


def main():
    all_parts = PARTS_1_TO_3 + PARTS_4_TO_6
    run_three_time_audit(all_parts)
    for part in all_parts:
        build_part(part)
    print("\nALL 6 PARTS OF CHAPTER 7 BUILT & AUDITED SUCCESSFULLY!")


if __name__ == "__main__":
    main()
