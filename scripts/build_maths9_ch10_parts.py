"""
Builds Part 1..5 of Class 9 Maths Part II Ch 10 (How Quantities Combine: Understanding Data).
Usage: python3 scripts/build_maths9_ch10_parts.py <1|2|3|4|5>
"""
import asyncio
import importlib.util
import json
import subprocess
import sys
from pathlib import Path

import edge_tts

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
from build_maths9_ch10_engine import make_story_js  # noqa: E402

VOICE = "en-IN-PrabhatNeural"
RATE = "-3%"

PART_CONFIG = {
    1: {
        "work": ROOT / "videos" / "maths9_ch10_part1_16x9",
        "data_file": "ch10_part1_data.py",
        "header": "CLASS 9 MATHS • CH 10 (PART 1): AVERAGE OF AVERAGES, MIXTURES & EX 10.1",
    },
    2: {
        "work": ROOT / "videos" / "maths9_ch10_part2_16x9",
        "data_file": "ch10_part2_data.py",
        "header": "CLASS 9 MATHS • CH 10 (PART 2): CUSTOM WEIGHTS, EXAMPLE 6 & EX 10.2",
    },
    3: {
        "work": ROOT / "videos" / "maths9_ch10_part3_16x9",
        "data_file": "ch10_part3_data.py",
        "header": "CLASS 9 MATHS • CH 10 (PART 3): RATING TOPICS & EXERCISE SET 10.3",
    },
    4: {
        "work": ROOT / "videos" / "maths9_ch10_part4_16x9",
        "data_file": "ch10_part4_data.py",
        "header": "CLASS 9 MATHS • CH 10 (PART 4): VISUALISING DATA, EX 10.4 & EX 10.5",
    },
    5: {
        "work": ROOT / "videos" / "maths9_ch10_part5_16x9",
        "data_file": "ch10_part5_data.py",
        "header": "CLASS 9 MATHS • CH 10 (PART 5): END-OF-CHAPTER EXERCISES & SUMMARY",
    },
}


def ffprobe_dur(p: Path) -> float:
    out = subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)],
        text=True,
    ).strip()
    return float(out)


async def synth_one(text: str, mp3: Path, wav: Path) -> float:
    if not wav.exists():
        raw_wav = wav.with_suffix(".raw.wav")
        await edge_tts.Communicate(text, VOICE, rate=RATE).save(str(mp3))
        subprocess.run(
            ["ffmpeg", "-y", "-i", str(mp3), "-ar", "48000", "-ac", "1", "-c:a", "pcm_s16le", str(raw_wav)],
            check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
        )
        subprocess.run(
            [
                "ffmpeg", "-y", "-i", str(raw_wav),
                "-af", "silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.04,areverse,silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.06,areverse",
                "-ar", "48000", "-ac", "1", "-c:a", "pcm_s16le", str(wav),
            ],
            check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
        )
        raw_wav.unlink(missing_ok=True)
    return ffprobe_dur(wav)


async def build_part(part_num: int):
    cfg = PART_CONFIG[part_num]
    work = cfg["work"]
    work.mkdir(parents=True, exist_ok=True)
    aud = work / "audio"
    aud.mkdir(exist_ok=True)

    spec = importlib.util.spec_from_file_location("part_data", work / cfg["data_file"])
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    PAGES = mod.PAGES

    clips = []
    t = 0.0
    built_pages = []
    for pi, pg in enumerate(PAGES):
        pg_t0 = t
        intro_wav = aud / f"p{pi:02d}_intro.wav"
        d_intro = await synth_one(pg["intro_vo"], aud / f"p{pi:02d}_intro.mp3", intro_wav)
        clips.append(intro_wav)
        t += d_intro

        rows_built = []
        for ri, r in enumerate(pg["rows"]):
            r_wav = aud / f"p{pi:02d}_r{ri:02d}.wav"
            d_r = await synth_one(r["vo"], aud / f"p{pi:02d}_r{ri:02d}.mp3", r_wav)
            clips.append(r_wav)
            rows_built.append({
                "lbl": r["lbl"],
                "lines": r["lines"],
                "kind": r["kind"],
                "t0": round(t, 3),
                "t1": round(t + d_r, 3),
            })
            t += d_r

        pad_wav = aud / f"p{pi:02d}_pad.wav"
        if not pad_wav.exists():
            subprocess.run(
                ["ffmpeg", "-y", "-f", "lavfi", "-i", "anullsrc=r=48000:cl=mono", "-t", "0.45", "-c:a", "pcm_s16le", str(pad_wav)],
                check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
            )
        clips.append(pad_wav)
        t += 0.45

        built_pages.append({
            "mode": pg["mode"],
            "mood": pg["mood"],
            "badge": pg["badge"],
            "title": pg["title"],
            "subtitle": pg["subtitle"],
            "question": pg.get("question", ""),
            "diagram": pg["diagram"],
            "extra": pg.get("extra", {}),
            "t0": round(pg_t0, 3),
            "t1": round(t, 3),
            "rows": rows_built,
        })

    concat_txt = work / "audio" / "concat.txt"
    concat_txt.write_text("\n".join(f"file '{p}'" for p in clips) + "\n")
    voice_wav = work / "audio" / "voiceover.wav"
    subprocess.run(
        ["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(concat_txt), "-c:a", "pcm_s16le", str(voice_wav)],
        check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )
    total_dur = round(ffprobe_dur(voice_wav), 3)

    cut_mp4 = work / "cut.mp4"
    subprocess.run(
        [
            "ffmpeg", "-y",
            "-f", "lavfi", "-i", f"color=c=black:s=1920x1080:r=30:d={total_dur}",
            "-i", str(voice_wav),
            "-c:v", "libopenh264", "-pix_fmt", "yuv420p",
            "-c:a", "aac", "-b:a", "192k", "-shortest",
            str(cut_mp4),
        ],
        check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )

    story_js = work / "story.js"
    story_js.write_text(make_story_js(built_pages, total_dur, cfg["header"]))

    edit_json = {
        "input": f"videos/{work.name}/cut.mp4",
        "output": f"videos/{work.name}/final.mp4",
        "source": {
            "path": f"videos/{work.name}/cut.mp4",
            "duration_seconds": total_dur,
            "has_video": True,
            "has_audio": True,
            "audio_rate": 48000,
        },
        "fps": 30,
        "silence_cut": False,
        "style": "chalk-talk",
        "captions": False,
        "cut_seconds": total_dur,
        "width": 1920,
        "height": 1080,
        "story": f"videos/{work.name}/story.js",
        "captions_mode": "none",
        "voiceGain": 1.0,
        "sfxGain": 0.45,
        "music": {"file": None},
    }
    (work / "edit.json").write_text(json.dumps(edit_json, indent=1))
    print(f"Built Ch 10 Part {part_num}: {len(built_pages)} pages, {total_dur:.2f}s ({total_dur/60:.2f} min) -> {work}")


if __name__ == "__main__":
    p = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    asyncio.run(build_part(p))
