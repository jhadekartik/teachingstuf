#!/usr/bin/env python3
"""
Builds all 6 parts for Class 7 Maths (Part-II) Chapter 7: Finding the Unknown
(NCERT Ganita Prakash Part-II, pp. 164-190).
"""
import asyncio
import json
import os
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from maths7_p2_ch7_p1_3 import PARTS_1_3
from maths7_p2_ch7_p4_6 import PARTS_4_6
from build_maths7_p2_ch7_diagrams import DIAGRAM_JS

ROOT = Path(__file__).resolve().parent.parent
SHARED_JS = (ROOT / "scripts" / "shared_board_layout.js").read_text(encoding="utf-8")
VOICE = "en-IN-PrabhatNeural"
RATE = "-3%"
HEADER_TITLE = "CLASS 7 MATHS • CH 7: FINDING THE UNKNOWN"
ALL_PARTS = PARTS_1_3 + PARTS_4_6


def run_three_time_audit():
    total_slides = sum(len(p["slides"]) for p in ALL_PARTS)
    diag_types = []
    for part in ALL_PARTS:
        for idx, s in enumerate(part["slides"]):
            assert len(s["rows"]) >= 5, f"Part {part['pnum']} slide {idx+1} has <5 rows"
            assert len(s["vo"]) >= 3, f"Part {part['pnum']} slide {idx+1} has <3 vo lines"
            for field in [s["badge"], s["title"], s["sub"]]:
                assert "★" not in field and "☆" not in field, f"Star found in {field}"
            for r in s["rows"]:
                assert "★" not in r[0] and "★" not in r[1], f"Star found in row {r}"
            dt = s["diag"]["type"]
            assert dt not in diag_types, f"Duplicate diag.type {dt}"
            diag_types.append(dt)
    assert len(diag_types) == total_slides
    print(f"[3-TIME AUDIT PASSED] {len(ALL_PARTS)} parts | {total_slides} dedicated slides | {len(diag_types)} unique 3D diagrams | 0 stars")


async def _tts(text: str, out_mp3: Path):
    import edge_tts
    tmp = out_mp3.with_suffix(".raw.mp3")
    comm = edge_tts.Communicate(text, VOICE, rate=RATE)
    await comm.save(str(tmp))
    subprocess.run(
        [
            "ffmpeg", "-y", "-i", str(tmp),
            "-af", "silenceremove=start_periods=1:start_silence=0.05:start_threshold=-42dB,"
                   "areverse,silenceremove=start_periods=1:start_silence=0.05:start_threshold=-42dB,areverse",
            "-ar", "44100", "-ac", "1", "-b:a", "128k", str(out_mp3),
        ],
        check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )
    tmp.unlink(missing_ok=True)


def probe_dur(path: Path) -> float:
    out = subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(path)],
        text=True,
    ).strip()
    return float(out)


STORY_TEMPLATE = r"""__SHARED_JS__

(function () {
  const HEADER_TEXT = '__HEADER_TEXT__';
  const TOTAL_DUR = __TOTAL_DUR__;
  const SLIDES = __SLIDES__;

__DIAGRAM_JS__

  function drawFrame(ctx, t) {
    let cur = SLIDES[0];
    for (const s of SLIDES) {
      if (t >= s.t0 && t <= s.t1) { cur = s; break; }
      if (t > s.t1) cur = s;
    }
    BOARD_LAYOUT.renderSlide(ctx, cur, Math.max(0, t - cur.t0), HEADER_TEXT, renderDiagram);
  }

  window.EDIT = {
    D: TOTAL_DUR,
    SPANS: [[0, TOTAL_DUR]],
    draw: drawFrame,
    score: function (sfx, d) {
      if (sfx && typeof sfx.whoosh === 'function') {
        for (const s of SLIDES) {
          if (s.t0 > 0.5) sfx.whoosh(s.t0, 0.25, 0.12);
        }
      }
    }
  };
})();
"""


def infer_row_type(tag: str) -> str:
    u = tag.upper()
    if any(k in u for k in ("FORMULA", "RULE", "THEOREM", "EQUATION", "METHOD", "OBSERVATION")):
        return "formula"
    if any(k in u for k in ("ANSWER", "CHECK", "CONCLUSION", "VERIFY")):
        return "ans"
    return "step"


async def build_part(part: dict):
    pnum = part["pnum"]
    slug = part["slug"]
    pdir = ROOT / "video_code_projects" / "Class 7" / slug
    tts_dir = pdir / "tts"
    tts_dir.mkdir(parents=True, exist_ok=True)

    slides_js = []
    cur_t = 0.0

    for s_idx, s in enumerate(part["slides"]):
        s_t0 = cur_t
        hook_end = 0.0
        if s.get("hook_vo"):
            h_mp3 = tts_dir / f"s{s_idx:02d}_hook.mp3"
            if not h_mp3.exists():
                await _tts(s["hook_vo"], h_mp3)
            hd = probe_dur(h_mp3)
            cur_t += hd + 0.30
            hook_end = cur_t - s_t0

        rows_out = []
        n_rows = len(s["rows"])
        n_vo = len(s["vo"])
        for r_idx, (lbl, txt_val) in enumerate(s["rows"]):
            if r_idx < n_vo:
                v_mp3 = tts_dir / f"s{s_idx:02d}_r{r_idx:02d}.mp3"
                if not v_mp3.exists():
                    await _tts(s["vo"][r_idx], v_mp3)
                d = probe_dur(v_mp3)
                t0 = cur_t - s_t0
                cur_t += d + 0.22
                t1 = cur_t - s_t0
            else:
                t0 = cur_t - s_t0
                cur_t += 0.6
                t1 = cur_t - s_t0
            rows_out.append({
                "tag": lbl,
                "type": infer_row_type(lbl),
                "txt": txt_val,
                "t0": round(t0, 3),
                "t1": round(t1, 3),
            })

        if n_vo > n_rows:
            for extra_i in range(n_rows, n_vo):
                v_mp3 = tts_dir / f"s{s_idx:02d}_e{extra_i:02d}.mp3"
                if not v_mp3.exists():
                    await _tts(s["vo"][extra_i], v_mp3)
                d = probe_dur(v_mp3)
                cur_t += d + 0.22

        cur_t += 0.45
        slides_js.append({
            "mode": s["mode"],
            "badge": s["badge"],
            "title": s["title"],
            "q": s["sub"],
            "diag": s["diag"],
            "t0": round(s_t0, 3),
            "t1": round(cur_t, 3),
            "hookEnd": round(hook_end, 3),
            "rows": rows_out,
        })

    vo_mp3 = pdir / "voiceover.mp3"
    list_txt = pdir / "concat.txt"
    sil_22 = pdir / "sil22.mp3"
    sil_30 = pdir / "sil30.mp3"
    sil_45 = pdir / "sil45.mp3"
    for dur_s, sp in [(0.22, sil_22), (0.30, sil_30), (0.45, sil_45)]:
        if not sp.exists():
            subprocess.run(
                ["ffmpeg", "-y", "-f", "lavfi", "-i", "anullsrc=r=44100:cl=mono", "-t", str(dur_s), "-b:a", "128k", str(sp)],
                check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
            )

    lines = []
    for s_idx, s in enumerate(part["slides"]):
        if s.get("hook_vo"):
            lines.append(f"file '{(tts_dir / f's{s_idx:02d}_hook.mp3').resolve()}'")
            lines.append(f"file '{sil_30.resolve()}'")
        n_rows = len(s["rows"])
        n_vo = len(s["vo"])
        for r_idx in range(min(n_rows, n_vo)):
            lines.append(f"file '{(tts_dir / f's{s_idx:02d}_r{r_idx:02d}.mp3').resolve()}'")
            lines.append(f"file '{sil_22.resolve()}'")
        for extra_i in range(n_rows, n_vo):
            lines.append(f"file '{(tts_dir / f's{s_idx:02d}_e{extra_i:02d}.mp3').resolve()}'")
            lines.append(f"file '{sil_22.resolve()}'")
        lines.append(f"file '{sil_45.resolve()}'")
    concat_body = "\n".join(lines)
    if (not vo_mp3.exists()) or (not list_txt.exists()) or (list_txt.read_text(encoding="utf-8") != concat_body):
        list_txt.write_text(concat_body, encoding="utf-8")
        subprocess.run(
            ["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(list_txt), "-c:a", "libmp3lame", "-b:a", "128k", str(vo_mp3)],
            check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
        )

    vo_dur = probe_dur(vo_mp3)
    scale = vo_dur / max(0.1, cur_t)
    for sl in slides_js:
        sl["t0"] = round(sl["t0"] * scale, 3)
        sl["t1"] = round(sl["t1"] * scale, 3)
        sl["hookEnd"] = round(sl["hookEnd"] * scale, 3)
        for r in sl["rows"]:
            r["t0"] = round(r["t0"] * scale, 3)
            r["t1"] = round(r["t1"] * scale, 3)
    slides_js[-1]["t1"] = round(vo_dur, 3)

    cut_mp4 = pdir / "cut.mp4"
    if not cut_mp4.exists():
        subprocess.run(
            [
                "ffmpeg", "-y",
                "-f", "lavfi", "-i", f"color=c=black:s=1920x1080:r=30:d={vo_dur:.3f}",
                "-i", str(vo_mp3),
                "-c:v", "libopenh264", "-pix_fmt", "yuv420p", "-c:a", "aac", "-shortest", str(cut_mp4),
            ],
            check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
        )

    story_js = pdir / "story.js"
    code = (
        STORY_TEMPLATE
        .replace("__SHARED_JS__", SHARED_JS)
        .replace("__DIAGRAM_JS__", DIAGRAM_JS)
        .replace("__SLIDES__", json.dumps(slides_js, ensure_ascii=False))
        .replace("__TOTAL_DUR__", f"{vo_dur:.3f}")
        .replace("__HEADER_TEXT__", f"{HEADER_TITLE} ({part['part_label']})")
    )
    story_js.write_text(code, encoding="utf-8")
    subprocess.run(["node", "--check", str(story_js)], check=True)

    edit_json = pdir / "edit.json"
    edit_json.write_text(json.dumps({
        "style": "chalk-talk",
        "width": 1920,
        "height": 1080,
        "fps": 30,
        "duration": round(vo_dur, 3),
        "voiceover": "voiceover.mp3",
    }, indent=2), encoding="utf-8")

    (pdir / "slides_meta.json").write_text(json.dumps(slides_js, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"[BUILT PART {pnum}] {slug} | {len(slides_js)} slides | {vo_dur:.2f}s ({vo_dur/60:.1f} min)")


async def main():
    run_three_time_audit()
    for part in ALL_PARTS:
        await build_part(part)


if __name__ == "__main__":
    asyncio.run(main())
