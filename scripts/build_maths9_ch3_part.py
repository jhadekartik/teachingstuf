#!/usr/bin/env python3
"""
Dual-Mode Builder (Audio + 1920x1080 cut.mp4 + story.js + edit.json)
for Class 9 Maths Ch 3: The World of Numbers (Parts 1, 2, 3).
  - mode == "full"  : Full-Screen Concept Explanation
  - mode == "split" : Divided-Screen Step-by-Step Solving + Real Graph Paper
"""
import asyncio
import json
import os
import subprocess
import sys

import edge_tts

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_maths9_ch3_engine import write_engine

VOICE = "en-IN-PrabhatNeural"
RATE = "+2%"
LEAD_PAD = 0.25
ROW_PAUSE = 0.20
PAGE_END_PAUSE = 0.55

PARTS = {
    "part1": {
        "dir": "videos/maths9_ch3_part1_numbers_16x9",
        "data_mod": "ch3_part1_data",
        "header": "CLASS 9 MATHS • CH 3 PART 1: DAWN OF NUMBERS, ZERO, INTEGERS & Q (PP. 1–10)",
        "footer": "NCERT Class 9 Maths (Ganita Manjari) — Ch. 3 Part 1 (Pages 1–10)",
    },
    "part2": {
        "dir": "videos/maths9_ch3_part2_irrationals_16x9",
        "data_mod": "ch3_part2_data",
        "header": "CLASS 9 MATHS • CH 3 PART 2: NUMBER LINE, IRRATIONALS √2, π & DECIMALS (PP. 10–21)",
        "footer": "NCERT Class 9 Maths (Ganita Manjari) — Ch. 3 Part 2 (Pages 10–21)",
    },
    "part3": {
        "dir": "videos/maths9_ch3_part3_exercises_16x9",
        "data_mod": "ch3_part3_data",
        "header": "CLASS 9 MATHS • CH 3 PART 3: EX 3.5, ALL 16 EOC Qs & SUMMARY (PP. 21–27)",
        "footer": "NCERT Class 9 Maths (Ganita Manjari) — Ch. 3 Part 3 (Pages 21–27)",
    },
}


def probe_duration(path):
    r = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "default=noprint_wrappers=1:nokey=1", path],
        capture_output=True, text=True, check=True,
    )
    return float(r.stdout.strip())


async def synth_one(sem, text, mp3_path, wav_path):
    if os.path.exists(wav_path) and os.path.getsize(wav_path) > 4000:
        return
    async with sem:
        for attempt in range(4):
            try:
                comm = edge_tts.Communicate(text, VOICE, rate=RATE)
                await comm.save(mp3_path)
                break
            except Exception:
                if attempt == 3:
                    raise
                await asyncio.sleep(1.5 * (attempt + 1))
        subprocess.run(
            ["ffmpeg", "-y", "-i", mp3_path, "-ar", "48000", "-ac", "2", wav_path],
            check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
        )


async def build_audio(beats, out_dir):
    os.makedirs(out_dir, exist_ok=True)
    audio_dir = os.path.join(out_dir, "audio")
    os.makedirs(audio_dir, exist_ok=True)
    sem = asyncio.Semaphore(6)
    tasks = []
    for bi, beat in enumerate(beats):
        for ri, row in enumerate(beat["rows"]):
            mp3_p = os.path.join(audio_dir, f"b{bi}_r{ri}.mp3")
            wav_p = os.path.join(audio_dir, f"b{bi}_r{ri}.wav")
            tasks.append(synth_one(sem, row["speak"], mp3_p, wav_p))
    await asyncio.gather(*tasks)

    t_cur = 0.0
    pages_timings = []
    concat_inputs = []
    filter_parts = []
    idx = 0

    for bi, beat in enumerate(beats):
        page_start = t_cur
        t_cur += LEAD_PAD
        concat_inputs += ["-f", "lavfi", "-t", f"{LEAD_PAD:.4f}", "-i", "anullsrc=r=48000:cl=stereo"]
        filter_parts.append(f"[{idx}:a]")
        idx += 1

        row_timings = []
        for ri in range(len(beat["rows"])):
            wav_p = os.path.join(audio_dir, f"b{bi}_r{ri}.wav")
            dur = probe_duration(wav_p)
            r_start = t_cur
            r_end = r_start + dur
            row_timings.append({"rowIdx": ri, "start": round(r_start, 3), "end": round(r_end, 3)})
            concat_inputs += ["-i", wav_p]
            filter_parts.append(f"[{idx}:a]")
            idx += 1
            t_cur = r_end

            pause = PAGE_END_PAUSE if ri == len(beat["rows"]) - 1 else ROW_PAUSE
            concat_inputs += ["-f", "lavfi", "-t", f"{pause:.4f}", "-i", "anullsrc=r=48000:cl=stereo"]
            filter_parts.append(f"[{idx}:a]")
            idx += 1
            t_cur += pause

        pages_timings.append({
            "pageStart": round(page_start, 3),
            "pageEnd": round(t_cur, 3),
            "rowTimings": row_timings,
        })

    total_dur = t_cur
    cut_wav = os.path.join(out_dir, "cut.wav")
    fc = "".join(filter_parts) + f"concat=n={idx}:v=0:a=1[aout]"
    cmd = ["ffmpeg", "-y"] + concat_inputs + ["-filter_complex", fc, "-map", "[aout]", "-ar", "48000", "-ac", "2", cut_wav]
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    cut_mp4 = os.path.join(out_dir, "cut.mp4")
    subprocess.run(
        [
            "ffmpeg", "-y",
            "-f", "lavfi", "-i", f"color=c=black:s=1920x1080:r=30:d={total_dur:.3f}",
            "-i", cut_wav,
            "-c:v", "libopenh264", "-pix_fmt", "yuv420p",
            "-c:a", "aac", "-b:a", "192k", "-shortest",
            cut_mp4,
        ],
        check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )

    timings = {"totalDuration": round(total_dur, 3), "pages": pages_timings}
    with open(os.path.join(out_dir, "timings.json"), "w") as f:
        json.dump(timings, f, indent=2)
    print(f"[{out_dir}] Built 1920x1080 cut.mp4 ({total_dur:.2f}s)")
    return timings


def build_story(cfg, beats, timings):
    out_dir = cfg["dir"]
    write_engine(out_dir)

    sys.path.insert(0, os.path.abspath("videos/science_chapter3_metals_part1_16x9"))
    import make_sci_ch3_part1_story as p1_mod

    head_js = p1_mod.head_js.replace("PART 1 (pp. 37-45)", cfg["header"]).replace(
        "NCERT Class 10 Science — Ch. 3 Part 1: Metals & Non-metals (pp. 37–45)", cfg["footer"]
    )
    shared_helpers_js = p1_mod.shared_helpers_js
    shared_chem_js = p1_mod.shared_chem_js
    stage_prefix_js = p1_mod.sci_ch3_p1_visuals_js[:p1_mod.sci_ch3_p1_visuals_js.index("  function drawKineticKeywordBar")]
    tail_js = p1_mod.tail_js

    maths_visuals_js = r"""
  function drawKineticKeywordBar(ctx, page, activeIdx, activeProg, cx = 992, y = 604, w = 440) {
    if (!page || !page.rows || activeIdx < 0 || activeIdx >= page.rows.length) return;
    const row = page.rows[activeIdx];
    const caps = row.caps || [];
    if (!caps.length) return;
    const rawCap = caps[Math.min(caps.length - 1, Math.floor(activeProg * caps.length))];
    const norm = rawCap.split('*').join('');
    if (!norm) return;
    ctx.save();
    drawLabel(ctx, cx, y + 17, norm, '#38bdf8', 15, 'center', 'Inter');
    ctx.restore();
  }

  function drawRightAnimation(ctx, visual, activeIdx, activeProg, globalT, page) {
    ctx.save();
    ctx.fillStyle = '#000000';
    ctx.fillRect(720, 70, 540, 580);
    ctx.restore();
    if (window.MATHS9_CH3_ENGINE) {
      window.MATHS9_CH3_ENGINE.draw(ctx, visual, 744, 144, 496, 446, activeProg, globalT);
    }
    drawKineticKeywordBar(ctx, page, activeIdx, activeProg, 992, 604, 440);
  }
"""
    dual_mode_dispatch = """    if (activePage.mode === 'full' && window.MATHS9_CH3_ENGINE) {
      let activeIdx = 0;
      let activeProg = 0;
      const rts = activePage.rowTimings || [];
      for (let i = 0; i < rts.length; i++) {
        if (t >= rts[i].audioStart) {
          activeIdx = rts[i].rowIndex;
          const d = Math.max(0.1, rts[i].audioEnd - rts[i].audioStart);
          activeProg = Math.max(0, Math.min(1, (t - rts[i].audioStart) / d));
        }
      }
      window.MATHS9_CH3_ENGINE.drawFullConcept(ctx, activePage, activeIdx, activeProg, t);
    } else {
      const res = drawLeftBoard(ctx, activePage, t);
      drawRightAnimation(ctx, activePage.visual, res.activeRowIdx, res.activeRowProg, t, activePage);
    }"""
    custom_tail = tail_js.replace(
        "    const res = drawLeftBoard(ctx, activePage, t);\n    drawRightAnimation(ctx, activePage.visual, res.activeRowIdx, res.activeRowProg, t);",
        dual_mode_dispatch,
    )

    timed_beats = []
    for bi, beat in enumerate(beats):
        tp = timings["pages"][bi]
        rows_out = [
            {"tag": r["tag"], "text": "\n".join(r["lines"]), "caps": r.get("caps", [])}
            for r in beat["rows"]
        ]
        rt_norm = [
            {"rowIndex": rt["rowIdx"], "audioStart": rt["start"], "audioEnd": rt["end"]}
            for rt in tp["rowTimings"]
        ]
        timed_beats.append({
            "index": bi,
            "id": beat["id"],
            "badge": beat["pill"],
            "title": beat["title"],
            "start": tp["pageStart"],
            "end": tp["pageEnd"],
            "duration": tp["pageEnd"] - tp["pageStart"],
            "pages": [{
                "heading": beat["card_title"],
                "subheading": beat["card_sub"],
                "mode": beat.get("mode", "split"),
                "visual": beat["visual"],
                "pageStart": tp["pageStart"],
                "pageEnd": tp["pageEnd"],
                "introStart": tp["pageStart"],
                "introEnd": tp["pageStart"],
                "rows": rows_out,
                "rowTimings": rt_norm,
            }],
        })

    with open(os.path.join(out_dir, "maths9_ch3_engine.js"), "r", encoding="utf-8") as f:
        engine_js = f.read()

    timed_json_str = json.dumps(timed_beats, ensure_ascii=False, indent=2)
    story_js = (
        engine_js + "\n;\n"
        + head_js + shared_helpers_js + "\n" + shared_chem_js + "\n"
        + stage_prefix_js + "\n" + maths_visuals_js + "\n" + custom_tail
    )
    story_js = story_js.replace("__TOTAL_DURATION__", str(timings["totalDuration"])).replace("__TIMED_BEATS_JSON__", timed_json_str)

    with open(os.path.join(out_dir, "story.js"), "w", encoding="utf-8") as f:
        f.write(story_js)

    dur = float(timings["totalDuration"])
    edit_json = {
        "input": f"{out_dir}/cut.mp4",
        "output": f"{out_dir}/final.mp4",
        "source": {
            "path": f"{out_dir}/cut.mp4",
            "duration_seconds": dur,
            "has_video": True,
            "has_audio": True,
            "audio_rate": 48000,
        },
        "fps": 30,
        "silence_cut": False,
        "style": "chalk-talk",
        "captions": False,
        "cut_seconds": dur,
        "width": 1280,
        "height": 720,
    }
    with open(os.path.join(out_dir, "edit.json"), "w") as f:
        json.dump(edit_json, f, indent=2)
    print(f"[{out_dir}] Wrote story.js ({len(story_js):,} bytes) & edit.json (dur={dur:.2f}s)")


async def main():
    part_keys = sys.argv[1:] if len(sys.argv) > 1 else ["part1", "part2", "part3"]
    for pk in part_keys:
        cfg = PARTS[pk]
        sys.path.insert(0, os.path.abspath(cfg["dir"]))
        mod = __import__(cfg["data_mod"])
        timings = await build_audio(mod.BEATS_DATA, cfg["dir"])
        build_story(cfg, mod.BEATS_DATA, timings)


if __name__ == "__main__":
    asyncio.run(main())
