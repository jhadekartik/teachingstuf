"""Unified Part Builder for Class 9 Maths Ch 12: Quadrilaterals (Parts 1..4)."""
import asyncio
import importlib.util
import json
import os
import subprocess
import sys

import edge_tts

ROOT = "/Users/jhadekartik/Downloads/animationonpeaks"
sys.path.insert(0, os.path.join(ROOT, "scripts"))
from build_maths9_ch12_engine import make_story_js  # noqa: E402

VOICE = "en-IN-PrabhatNeural"
RATE = "-3%"


async def synth_line(text, out_mp3):
    comm = edge_tts.Communicate(text, VOICE, rate=RATE)
    await comm.save(out_mp3)


def probe_duration(path):
    res = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "default=noprint_wrappers=1:nokey=1", path],
        capture_output=True, text=True, check=True
    )
    return float(res.stdout.strip())


def build_part(part_num):
    part_dir = os.path.join(ROOT, f"videos/maths9_ch12_part{part_num}_16x9")
    data_path = os.path.join(part_dir, f"ch12_part{part_num}_data.py")
    spec = importlib.util.spec_from_file_location(f"ch12_part{part_num}_data", data_path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)

    audio_dir = os.path.join(part_dir, "audio_clips")
    os.makedirs(audio_dir, exist_ok=True)

    pages_out = []
    concat_list = []
    cur_t = 0.0
    clip_idx = 0

    for p_idx, pg in enumerate(mod.PAGES):
        page_t0 = cur_t
        rows_out = []
        # Lead-in silence for title/question display (0.6s)
        lead_wav = os.path.join(audio_dir, f"lead_{p_idx:02d}.wav")
        subprocess.run(
            ["ffmpeg", "-y", "-f", "lavfi", "-i", "anullsrc=r=24000:cl=mono",
             "-t", "0.60", lead_wav],
            capture_output=True, check=True
        )
        concat_list.append(lead_wav)
        cur_t += 0.60

        for r_idx, row in enumerate(pg["rows"]):
            raw_mp3 = os.path.join(audio_dir, f"c_{clip_idx:03d}_raw.mp3")
            trim_wav = os.path.join(audio_dir, f"c_{clip_idx:03d}.wav")
            if not os.path.exists(trim_wav):
                asyncio.run(synth_line(row["speak"], raw_mp3))
                subprocess.run(
                    ["ffmpeg", "-y", "-i", raw_mp3, "-af",
                     "silenceremove=start_periods=1:start_silence=0.05:start_threshold=-45dB,"
                     "areverse,silenceremove=start_periods=1:start_silence=0.05:start_threshold=-45dB,areverse",
                     "-ar", "24000", "-ac", "1", trim_wav],
                    capture_output=True, check=True
                )
            d = probe_duration(trim_wav)
            t0 = cur_t
            t1 = cur_t + d
            rows_out.append({
                "label": row.get("label", ""),
                "text": row["text"],
                "style": row.get("style", "step"),
                "t0": round(t0, 3),
                "t1": round(t1, 3),
            })
            concat_list.append(trim_wav)
            cur_t = t1

            # Short 0.25s breath pause between rows
            gap_wav = os.path.join(audio_dir, f"gap_{clip_idx:03d}.wav")
            if not os.path.exists(gap_wav):
                subprocess.run(
                    ["ffmpeg", "-y", "-f", "lavfi", "-i", "anullsrc=r=24000:cl=mono",
                     "-t", "0.25", gap_wav],
                    capture_output=True, check=True
                )
            concat_list.append(gap_wav)
            cur_t += 0.25
            clip_idx += 1

        # End-of-slide pause (0.7s)
        tail_wav = os.path.join(audio_dir, f"tail_{p_idx:02d}.wav")
        subprocess.run(
            ["ffmpeg", "-y", "-f", "lavfi", "-i", "anullsrc=r=24000:cl=mono",
             "-t", "0.70", tail_wav],
            capture_output=True, check=True
        )
        concat_list.append(tail_wav)
        cur_t += 0.70

        pages_out.append({
            "mood": pg["mood"],
            "badge": pg.get("badge", ""),
            "title": pg["title"],
            "question": pg.get("question", ""),
            "diagram": pg.get("diagram"),
            "extra": pg.get("extra"),
            "t0": round(page_t0, 3),
            "t1": round(cur_t, 3),
            "rows": rows_out,
        })

    concat_txt = os.path.join(part_dir, "concat.txt")
    with open(concat_txt, "w") as f:
        for p in concat_list:
            f.write(f"file '{p}'\n")

    narration_wav = os.path.join(part_dir, "narration.wav")
    subprocess.run(
        ["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", concat_txt,
         "-c:a", "pcm_s16le", narration_wav],
        capture_output=True, check=True
    )

    cut_mp4 = os.path.join(part_dir, "cut.mp4")
    subprocess.run(
        ["ffmpeg", "-y", "-f", "lavfi", "-i", f"color=c=black:s=1920x1080:r=30:d={cur_t:.3f}",
         "-i", narration_wav, "-c:v", "libopenh264", "-pix_fmt", "yuv420p",
         "-c:a", "aac", "-b:a", "192k", "-shortest", cut_mp4],
        capture_output=True, check=True
    )

    story_js = make_story_js(pages_out, cur_t, mod.HEADER_TEXT)
    with open(os.path.join(part_dir, "story.js"), "w", encoding="utf-8") as f:
        f.write(story_js)

    edit_json = {
        "input": cut_mp4,
        "output": os.path.join(part_dir, "final.mp4"),
        "width": 1920,
        "height": 1080,
        "fps": 30,
        "style": "chalk-talk",
        "story": os.path.join(part_dir, "story.js"),
        "duration": round(cur_t, 3),
    }
    with open(os.path.join(part_dir, "edit.json"), "w", encoding="utf-8") as f:
        json.dump(edit_json, f, indent=2)

    print(f"Built Part {part_num}: {len(pages_out)} slides, duration={cur_t:.2f}s -> {part_dir}")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python3 scripts/build_maths9_ch12_parts.py <1|2|3|4|all>")
        sys.exit(1)
    arg = sys.argv[1]
    parts = [1, 2, 3, 4] if arg == "all" else [int(arg)]
    for p in parts:
        build_part(p)
