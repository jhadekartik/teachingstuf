"""
Builds any of the 4 deep parts of Class 9 Maths Ch 6 (Measuring Space: Perimeter and Area).
Usage: python3 scripts/build_maths9_ch6_parts.py <1|2|3|4>
"""
import asyncio
import importlib.util
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

import edge_tts

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
from build_maths9_ch6_engine import make_story_js  # noqa: E402

VOICE = "en-IN-NeerjaExpressiveNeural"
RATE = "-3%"

PART_CONFIG = {
    1: {
        "work": ROOT / "videos" / "maths9_ch6_part1_16x9",
        "data_file": "ch6_part1_data.py",
        "header": "CLASS 9 MATHS • CH 6 (PART 1): MEASURING SPACE — PERIMETER & PI",
    },
    2: {
        "work": ROOT / "videos" / "maths9_ch6_part2_16x9",
        "data_file": "ch6_part2_data.py",
        "header": "CLASS 9 MATHS • CH 6 (PART 2): AREA, HERON'S & BRAHMAGUPTA'S FORMULAS",
    },
    3: {
        "work": ROOT / "videos" / "maths9_ch6_part3_16x9",
        "data_file": "ch6_part3_data.py",
        "header": "CLASS 9 MATHS • CH 6 (PART 3): EX 6.2, CIRCLE AREA, SECTORS & EX 6.3",
    },
    4: {
        "work": ROOT / "videos" / "maths9_ch6_part4_16x9",
        "data_file": "ch6_part4_data.py",
        "header": "CLASS 9 MATHS • CH 6 (PART 4): END-OF-CHAPTER SOLUTIONS & SUMMARY",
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
        # Trim leading & trailing dead silence so voice starts immediately on pen onset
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

        built_rows = []
        for ri, row in enumerate(pg["rows"]):
            row_wav = aud / f"p{pi:02d}_r{ri:02d}.wav"
            d_row = await synth_one(row["vo"], aud / f"p{pi:02d}_r{ri:02d}.mp3", row_wav)
            clips.append(row_wav)
            r_t0 = t
            t += d_row
            built_rows.append({
                "lbl": row.get("lbl", ""),
                "lines": row.get("lines") or [row.get("txt", "")],
                "kind": row.get("kind", "step"),
                "t0": round(r_t0, 3),
                "t1": round(t, 3),
            })

        sil = aud / f"p{pi:02d}_sil.wav"
        if not sil.exists():
            subprocess.run(
                ["ffmpeg", "-y", "-f", "lavfi", "-i", "anullsrc=r=48000:cl=mono", "-t", "0.45", "-c:a", "pcm_s16le", str(sil)],
                check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
            )
        clips.append(sil)
        t += 0.45

        badge = re.sub(r"\s*\(PP?\.\s*[\d–\-]+\)", "", pg.get("badge", ""), flags=re.I).strip()
        built_pages.append({
            "mode": pg.get("mode", "full"),
            "mood": pg.get("mood", "solve"),
            "badge": badge,
            "title": pg.get("title", ""),
            "subtitle": pg.get("subtitle", ""),
            "question": pg.get("question", ""),
            "diagram": pg.get("diagram", "none"),
            "extra": pg.get("extra", {}),
            "t0": round(pg_t0, 3),
            "t1": round(t, 3),
            "rows": built_rows,
        })

    concat_txt = aud / "concat.txt"
    concat_txt.write_text("".join(f"file '{c.resolve()}'\n" for c in clips))
    nar_wav = aud / "narration.wav"
    subprocess.run(
        ["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(concat_txt), "-c:a", "pcm_s16le", str(nar_wav)],
        check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )
    total_dur = ffprobe_dur(nar_wav)

    cut_mp4 = work / "cut.mp4"
    subprocess.run(
        [
            "ffmpeg", "-y",
            "-f", "lavfi", "-i", f"color=c=black:s=1920x1080:r=30:d={total_dur:.3f}",
            "-i", str(nar_wav),
            "-c:v", "libopenh264", "-b:v", "1M", "-pix_fmt", "yuv420p",
            "-c:a", "aac", "-b:a", "192k", "-shortest", str(cut_mp4),
        ],
        check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )

    story_js = work / "story.js"
    story_js.write_text(make_story_js(built_pages, total_dur, cfg["header"]), encoding="utf-8")

    edit_json = {
        "input": f"videos/maths9_ch6_part{part_num}_16x9/cut.mp4",
        "output": f"videos/maths9_ch6_part{part_num}_16x9/final.mp4",
        "source": {
            "path": f"videos/maths9_ch6_part{part_num}_16x9/cut.mp4",
            "duration_seconds": round(total_dur, 3),
            "has_video": True,
            "has_audio": True,
            "audio_rate": 48000,
        },
        "fps": 30,
        "silence_cut": False,
        "style": "chalk-talk",
        "captions": False,
        "cut_seconds": round(total_dur, 3),
        "width": 1920,
        "height": 1080,
        "story": f"videos/maths9_ch6_part{part_num}_16x9/story.js",
        "captions_mode": "none",
        "voiceGain": 1.0,
        "sfxGain": 0.45,
        "music": {"file": None},
    }
    (work / "edit.json").write_text(json.dumps(edit_json, indent=2), encoding="utf-8")

    fonts_dst = work / "fonts"
    fonts_dst.mkdir(exist_ok=True)
    for f in (ROOT / "assets" / "fonts").glob("*.ttf"):
        shutil.copy(f, fonts_dst / f.name)

    print(f"CH6 PART {part_num} BUILT: {len(built_pages)} pages, {total_dur:.2f}s ({total_dur/60:.2f} min)")


if __name__ == "__main__":
    p = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    asyncio.run(build_part(p))
