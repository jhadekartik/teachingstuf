#!/usr/bin/env python3
"""Build all 6 parts of Class 8 Maths (Part-II) Chapter 1: Fractions in Disguise.
- 1 Question = 1 Full Dedicated Slide (every example, in-text prompt, and Figure it Out Q).
- Pure #000000 black screen, ZERO card boxes, bold 21px Kalam handwriting.
- Voice: en-IN-PrabhatNeural (-3%) with ffmpeg silenceremove & 4x retry.
"""

import asyncio
import json
import subprocess
import sys
from pathlib import Path

import edge_tts

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_maths8_p2_ch1_engine import ENGINE_JS_TEMPLATE
from maths8_p2_ch1_p1_3 import PART1_LABEL, PART1_SLIDES, PART2_LABEL, PART2_SLIDES, PART3_LABEL, PART3_SLIDES
from maths8_p2_ch1_p4_6 import PART4_LABEL, PART4_SLIDES, PART5_LABEL, PART5_SLIDES, PART6_LABEL, PART6_SLIDES

VOICE = "en-IN-PrabhatNeural"
RATE = "-3%"


async def gen_tts(text, out_mp3):
    if out_mp3.exists() and out_mp3.stat().st_size > 1000:
        return
    for attempt in range(4):
        try:
            comm = edge_tts.Communicate(text, VOICE, rate=RATE)
            await comm.save(str(out_mp3))
            return
        except Exception:
            if attempt == 3:
                raise
            await asyncio.sleep(2 * (attempt + 1))


def get_dur(path):
    r = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(path)],
        capture_output=True, text=True, check=True,
    )
    return float(r.stdout.strip())


def make_story_js(slides, total_dur, part_label):
    js = ENGINE_JS_TEMPLATE.replace("__PART_LABEL__", json.dumps(part_label))
    js = js.replace("__SLIDES__", json.dumps(slides, ensure_ascii=False))
    js = js.replace("__TOTAL_DUR__", f"{total_dur:.3f}")
    return js


def build_part(part_num, part_label, slides):
    out_dir = Path(f"videos/maths8_p2_ch1_part{part_num}_16x9")
    audio_dir = out_dir / "audio"
    audio_dir.mkdir(parents=True, exist_ok=True)

    t = 0.0
    concat_files = []
    for si, s in enumerate(slides):
        s["t0"] = round(t, 3)
        for ri, r in enumerate(s["rows"]):
            raw_mp3 = audio_dir / f"s{si:02d}_r{ri:02d}_raw.mp3"
            trim_wav = audio_dir / f"s{si:02d}_r{ri:02d}.wav"
            asyncio.run(gen_tts(r["speech"], raw_mp3))
            subprocess.run([
                "ffmpeg", "-y", "-i", str(raw_mp3),
                "-af", "silenceremove=start_periods=1:start_silence=0.05:start_threshold=-40dB,areverse,silenceremove=start_periods=1:start_silence=0.05:start_threshold=-40dB,areverse",
                "-ar", "48000", "-ac", "2", str(trim_wav),
            ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)
            dur = get_dur(trim_wav)
            r["t0"] = round(t, 3)
            r["t1"] = round(t + dur, 3)
            t += dur + 0.30
            concat_files.append(trim_wav)

            sil_wav = audio_dir / f"s{si:02d}_r{ri:02d}_sil.wav"
            subprocess.run([
                "ffmpeg", "-y", "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo",
                "-t", "0.30", str(sil_wav),
            ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)
            concat_files.append(sil_wav)

        hold_wav = audio_dir / f"s{si:02d}_hold.wav"
        subprocess.run([
            "ffmpeg", "-y", "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo",
            "-t", "0.80", str(hold_wav),
        ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)
        concat_files.append(hold_wav)
        t += 0.80
        s["t1"] = round(t, 3)

    concat_txt = out_dir / "concat.txt"
    concat_txt.write_text("\n".join(f"file '{p.resolve()}'" for p in concat_files), encoding="utf-8")
    voice_wav = out_dir / "voice.wav"
    subprocess.run([
        "ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(concat_txt),
        "-c", "copy", str(voice_wav),
    ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)

    cut_mp4 = out_dir / "cut.mp4"
    subprocess.run([
        "ffmpeg", "-y", "-f", "lavfi", "-i", f"color=c=black:s=1920x1080:r=30:d={t:.3f}",
        "-i", str(voice_wav),
        "-c:v", "libopenh264", "-pix_fmt", "yuv420p", "-c:a", "aac", "-shortest", str(cut_mp4),
    ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)

    story_js = out_dir / "story.js"
    story_js.write_text(make_story_js(slides, t, part_label), encoding="utf-8")

    edit_json = out_dir / "edit.json"
    edit_json.write_text(json.dumps({
        "input": "cut.mp4",
        "output": "final.mp4",
        "width": 1920,
        "height": 1080,
        "fps": 30,
        "style": "chalk-talk",
        "story": "story.js",
        "duration": round(t, 3),
    }, indent=2), encoding="utf-8")
    print(f"Built Part-II Ch1 Part {part_num}: {len(slides)} slides, {t:.1f}s -> {out_dir}")


if __name__ == "__main__":
    parts = [
        (1, PART1_LABEL, PART1_SLIDES),
        (2, PART2_LABEL, PART2_SLIDES),
        (3, PART3_LABEL, PART3_SLIDES),
        (4, PART4_LABEL, PART4_SLIDES),
        (5, PART5_LABEL, PART5_SLIDES),
        (6, PART6_LABEL, PART6_SLIDES),
    ]
    sel = [int(a) for a in sys.argv[1:]] if len(sys.argv) > 1 else [1, 2, 3, 4, 5, 6]
    for pnum, plabel, pslides in parts:
        if pnum in sel:
            build_part(pnum, plabel, pslides)
