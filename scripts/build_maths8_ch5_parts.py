#!/usr/bin/env python3
"""Build Class 8 Maths • Chapter 5: Number Play (5 Parts, 1920x1080).
Pure #000000 black screen, zero boxes/cards, en-IN-PrabhatNeural (-3%), live synced handwriting.
"""

import asyncio
import json
import subprocess
import sys
from pathlib import Path

import edge_tts

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
from build_maths8_ch5_engine import make_story_js

VOICE = "en-IN-PrabhatNeural"
RATE = "-3%"


async def gen_tts_trimmed(text: str, out_mp3: Path, out_wav: Path):
    comm = edge_tts.Communicate(text, VOICE, rate=RATE)
    await comm.save(str(out_mp3))
    cmd = [
        "ffmpeg", "-y", "-i", str(out_mp3),
        "-af", "silenceremove=start_periods=1:start_silence=0.05:start_threshold=-50dB,areverse,silenceremove=start_periods=1:start_silence=0.05:start_threshold=-50dB,areverse",
        "-ar", "48000", "-ac", "2", str(out_wav)
    ]
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    res = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(out_wav)],
        capture_output=True, text=True, check=True
    )
    return float(res.stdout.strip())


async def build_part(part_num: int):
    part_title, slides_spec = get_part_spec(part_num)
    out_dir = ROOT / "videos" / f"maths8_ch5_part{part_num}_16x9"
    audio_dir = out_dir / "audio"
    out_dir.mkdir(parents=True, exist_ok=True)
    audio_dir.mkdir(parents=True, exist_ok=True)

    slides = []
    concat_inputs = []
    t_cur = 0.0
    sfx_cues = []

    for si, sl in enumerate(slides_spec):
        t_slide_start = t_cur
        if sl.get("mode") in ("CONCEPT", "SUMMARY"):
            sfx_cues.append({"time": round(t_cur, 3), "type": "whoosh"})
        else:
            if si > 0:
                sfx_cues.append({"time": round(t_cur, 3), "type": "page"})

        rows_out = []
        for ri, row in enumerate(sl["rows"]):
            wav_path = audio_dir / f"s{si:02d}_r{ri:02d}.wav"
            mp3_path = audio_dir / f"s{si:02d}_r{ri:02d}.mp3"
            dur = await gen_tts_trimmed(row["say"], mp3_path, wav_path)
            t0 = t_cur
            t1 = t_cur + dur
            rows_out.append({
                "tag": row.get("tag", ""),
                "tagCol": row.get("tagCol", "#38bdf8"),
                "text": row["text"],
                "col": row.get("col", "#f8fafc"),
                "t0": round(t0, 3),
                "t1": round(t1, 3),
            })
            concat_inputs.append(wav_path)
            t_cur = t1 + 0.25
            sil_wav = audio_dir / f"sil_{si:02d}_{ri:02d}.wav"
            subprocess.run(
                ["ffmpeg", "-y", "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-t", "0.25", str(sil_wav)],
                check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL
            )
            concat_inputs.append(sil_wav)

        # Slide end pause 0.6s
        end_sil = audio_dir / f"sil_end_{si:02d}.wav"
        subprocess.run(
            ["ffmpeg", "-y", "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-t", "0.60", str(end_sil)],
            check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL
        )
        concat_inputs.append(end_sil)
        t_cur += 0.60

        slides.append({
            "mode": sl["mode"],
            "badge": sl["badge"],
            "title": sl["title"],
            "sub": sl.get("sub", ""),
            "diag": sl.get("diag", ""),
            "diag_title": sl.get("diag_title", ""),
            "diag_data": sl.get("diag_data", {}),
            "rows": rows_out,
            "t_start": round(t_slide_start, 3),
            "t_end": round(t_cur, 3),
        })

    # Concat audio
    list_file = audio_dir / "concat.txt"
    with open(list_file, "w") as f:
        for p in concat_inputs:
            f.write(f"file '{p}'\n")
    full_wav = out_dir / "voice.wav"
    subprocess.run(
        ["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(list_file), "-c:a", "pcm_s16le", str(full_wav)],
        check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL
    )

    # Create 1920x1080 pure black cut.mp4 with voice.wav
    cut_mp4 = out_dir / "cut.mp4"
    subprocess.run(
        [
            "ffmpeg", "-y", "-f", "lavfi", "-i", f"color=c=black:s=1920x1080:r=30:d={t_cur:.3f}",
            "-i", str(full_wav),
            "-c:v", "libopenh264", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest",
            str(cut_mp4)
        ],
        check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL
    )

    # Write story.js and edit.json
    story_js = make_story_js(slides, t_cur, part_title, part_num)
    (out_dir / "story.js").write_text(story_js, encoding="utf-8")

    edit_json = {
        "input": str(out_dir / "cut.mp4"),
        "output": str(out_dir / "final.mp4"),
        "width": 1920,
        "height": 1080,
        "fps": 30,
        "style": "chalk-talk",
        "story": str(out_dir / "story.js"),
        "duration": round(t_cur, 3),
        "sfx": sfx_cues,
    }
    (out_dir / "edit.json").write_text(json.dumps(edit_json, indent=2), encoding="utf-8")
    print(f"[PART {part_num}] Built {len(slides)} slides, {t_cur:.2f}s ({t_cur/60:.1f} min) -> {out_dir}")


def R(tag, text, say, col="#f8fafc", tagCol="#38bdf8"):
    return {"tag": tag, "text": text, "say": say, "col": col, "tagCol": tagCol}


def get_part_spec(part_num: int):
    # =========================================================================
    # PART 1: 5.1 Consecutive Sums, Parity Switching, Breaking Even & Pairs to 4
    # =========================================================================
    if part_num == 1:
        return "CONSECUTIVE SUMS, PARITY & PAIRS TO MAKE FOURS", [
            {
                "mode": "CONCEPT", "badge": "P. 112 INTRO",
                "title": "5.1 Is This a Multiple Of? — Sum of Consecutive Numbers",
                "sub": "Anshu explores sums of consecutive numbers: 7 = 3+4, 10 = 1+2+3+4, 12 = 3+4+5, 15 = 7+8 = 4+5+6 = 1+2+3+4+5.",
                "diag": "concept_steps", "diag_title": "Consecutive Sum Patterns",
                "diag_data": {
                    "items": [
                        {"head": "All Odd Numbers (>1)", "body": "2n + 1 = n + (n + 1). Every odd number is a sum of 2 consecutive numbers!", "col": "#4ade80"},
                        {"head": "Multiple Ways (e.g. 15)", "body": "15 = 7+8 = 4+5+6 = 1+2+3+4+5 (numbers with odd factors > 1).", "col": "#38bdf8"},
                        {"head": "Powers of 2 (1, 2, 4, 8, 16...)", "body": "Cannot be written as a sum of positive consecutive numbers!", "col": "#fb7185"},
                        {"head": "Zero using Integers", "body": "(−2) + (−1) + 0 + 1 + 2 = 0 (symmetric around 0!).", "col": "#fbbf24"},
                    ],
                    "notes": [["Only powers of 2 fail with positive numbers!", "#fde047"]]
                },
                "rows": [
                    R("INTRO", "Welcome to Class 8 Maths Chapter 5: Number Play! We begin Section 5.1 by investigating sums of consecutive numbers.", "Welcome to Class 8 Maths Chapter 5, Number Play! We begin Section 5.1 by investigating sums of consecutive numbers."),
                    R("Q1 & Q2", "Can every natural number be written as a consecutive sum? No! Powers of 2 like 1, 2, 4, 8, 16 cannot. Numbers with an odd factor > 1 (like 15 = 3×5) can be written in multiple ways.", "Can every natural number be written as a consecutive sum? No! Powers of 2 like 1, 2, 4, 8, 16 cannot. Numbers with an odd factor greater than 1, like 15, can be written in multiple ways.", "#38bdf8"),
                    R("Q3 (EVEN)", "Every odd number 2n+1 = n + (n+1). What about even numbers? Multiples of 2 with an odd factor work (e.g. 6 = 1+2+3, 10 = 1+2+3+4), but powers of 2 never work.", "Every odd number 2 n plus 1 equals n plus n plus 1. For even numbers, those with an odd factor work, like 6 and 10, but powers of 2 never work."),
                    R("Q4 (ZERO)", "Can we write 0 as a sum of consecutive integers? Yes! (−1) + 0 + 1 = 0, or (−2) + (−1) + 0 + 1 + 2 = 0.", "Can we write 0 as a sum of consecutive integers? Yes! Minus 1 plus 0 plus 1 equals 0, or minus 2 plus minus 1 plus 0 plus 1 plus 2 equals 0.", "#4ade80", "#34d399"),
                ]
            },
            {
                "mode": "ACTIVITY", "badge": "P. 112–113",
                "title": "4 Consecutive Numbers with '+' and '−' Signs",
                "sub": "Take any 4 consecutive numbers, e.g. 3, 4, 5, 6. Place '+' and '−' signs in between. How many possibilities exist?",
                "diag": "tree_expr", "diag_title": "Decision Tree: 3 ± 4 ± 5 ± 6 (8 Ways)",
                "diag_data": {
                    "root": "3", "levels": ["4", "5", "6"],
                    "results": ["18 (Even)", "6 (Even)", "8 (Even)", "−4 (Even)", "10 (Even)", "−2 (Even)", "0 (Even)", "−12 (Even)"],
                    "notes": [["2 × 2 × 2 = 8 expressions — ALL are EVEN!", "#4ade80"]]
                },
                "rows": [
                    R("COUNT", "There are 3 gaps between 4 numbers, each with 2 choices (+ or −). So 2 × 2 × 2 = 8 possible expressions.", "There are 3 gaps between 4 numbers, each with 2 choices, plus or minus. So 2 times 2 times 2 equals 8 possible expressions."),
                    R("ALL 8", "3+4+5+6=18, 3+4+5−6=6, 3+4−5+6=8, 3+4−5−6=−4, 3−4+5+6=10, 3−4+5−6=−2, 3−4−5+6=0, 3−4−5−6=−12.", "Evaluating all 8 expressions gives 18, 6, 8, minus 4, 10, minus 2, 0, and minus 12.", "#38bdf8"),
                    R("OTHER SETS", "Try 5, 6, 7, 8: 5+6−7+8 = 12, 5−6−7−8 = −16. Every result is a multiple of 2 (even parity, including negative even numbers!).", "Try 5, 6, 7, 8: 5 plus 6 minus 7 plus 8 is 12, and 5 minus 6 minus 7 minus 8 is minus 16. Every single result has even parity!"),
                    R("WHY?", "Why does this happen? Because in any 4 consecutive numbers, 2 are odd and 2 are even! Odd ± Odd = Even, Even ± Even = Even.", "Why does this happen? Because any 4 consecutive numbers contain 2 odd and 2 even numbers, so their sum or difference is always even!", "#4ade80", "#34d399"),
                ]
            },
            {
                "mode": "CONCEPT", "badge": "P. 114–115",
                "title": "Why Do All 8 Expressions Share the Same Parity? (3 Proofs)",
                "sub": "Take ANY 4 numbers a, b, c, d. Why do all 8 combinations a ± b ± c ± d have the exact same parity?",
                "diag": "tree_expr", "diag_title": "General Tree: a ± b ± c ± d",
                "diag_data": {
                    "root": "a", "levels": ["b", "c", "d"],
                    "results": ["+b+c+d", "+b+c−d", "+b−c+d", "+b−c−d", "−b+c+d", "−b+c−d", "−b−c+d", "−b−c−d"],
                    "notes": [["Switching any sign changes the value by 2x (Even)!", "#fde047"]]
                },
                "rows": [
                    R("EXPLANATION 1", "Compare (a + b − c − d) with (a − b − c − d). Difference = (a+b−c−d) − (a−b−c−d) = 2b, which is ALWAYS EVEN!", "Explanation 1: Compare a plus b minus c minus d with a minus b minus c minus d. Their difference is 2 b, which is always even!", "#fde047", "#fbbf24"),
                    R("SIGN SWITCH", "Switching '−c' to '+c' gives (a+b+c−d) − (a+b−c−d) = 2c (also even!). If two numbers differ by an even number, they MUST have the same parity.", "Similarly, switching minus c to plus c changes the value by 2 c, also even. Numbers differing by an even number always have the same parity."),
                    R("EXPLANATION 2", "Parity rules: odd ± odd = even, even ± even = even, odd ± even = odd. Thus a + b and a − b always have the same parity; extending this, all a ± b ± c ± d match!", "Explanation 2: Since a plus b and a minus b always have the same parity, extending this step by step proves all 8 expressions share the same parity.", "#38bdf8"),
                    R("TOKEN & BEYOND", "Explanation 3: Flipping a '+' token to '−' changes the total by an even number (2×token). And yes — this holds for ANY count of numbers, not just 4!", "Explanation 3: In the token model, flipping any sign shifts the total by twice that number. And this holds for any count of numbers, not just 4!", "#4ade80", "#34d399"),
                ]
            },
            {
                "mode": "EXERCISE", "badge": "P. 115 BREAK EVEN",
                "title": "Breaking Even — Arithmetic Parity Without Computing",
                "sub": "Without computing the exact value, find out which of the following arithmetic expressions are even.",
                "diag": "concept_steps", "diag_title": "Parity Rules Checklist",
                "diag_data": {
                    "items": [
                        {"head": "Odd ± Odd = Even", "body": "43 + 37 (O+O) → Even!   543 − 479 (O−O) → Even!", "col": "#4ade80"},
                        {"head": "Even ± Even = Even", "body": "672 − 348 (E−E) → Even!", "col": "#4ade80"},
                        {"head": "Even ± Odd = Odd", "body": "708 − 477 (E−O) → Odd!   809 + 214 (O+E) → Odd!", "col": "#fb7185"},
                        {"head": "Products & Powers", "body": "4 × 347 × 3 has even factor 4 → Even!   119 × 303 (O×O) → Odd!   513³ (O³) → Odd!", "col": "#38bdf8"},
                    ],
                    "notes": [["Even expressions: 43+37, 672−348, 4×347×3, 543−479.", "#4ade80"]]
                },
                "rows": [
                    R("SUM & DIFF 1", "(1) 43 + 37: Odd + Odd = EVEN.  (2) 672 − 348: Even − Even = EVEN.  (3) 4 × 347 × 3: Product has an even factor (4), so EVEN.", "43 plus 37 is odd plus odd, which is even. 672 minus 348 is even minus even, which is even. 4 times 347 times 3 has an even factor 4, so it is even."),
                    R("SUM & DIFF 2", "(4) 708 − 477: Even − Odd = ODD.  (5) 809 + 214: Odd + Even = ODD.  (6) 543 − 479: Odd − Odd = EVEN.", "708 minus 477 is even minus odd, which is odd. 809 plus 214 is odd plus even, which is odd. 543 minus 479 is odd minus odd, which is even.", "#38bdf8"),
                    R("PROD & POWER", "(7) 119 × 303: Odd × Odd = ODD.  (8) 513³ = 513 × 513 × 513: Odd × Odd × Odd = ODD.", "119 times 303 is odd times odd, which is odd. 513 cubed is a product of three odd numbers, so it is odd."),
                    R("FINAL LIST", "Therefore, ONLY 43 + 37, 672 − 348, 4 × 347 × 3, and 543 − 479 are EVEN.", "Therefore, only 43 plus 37, 672 minus 348, 4 times 347 times 3, and 543 minus 479 are even.", "#4ade80", "#34d399"),
                ]
            },
            {
                "mode": "EXERCISE", "badge": "P. 115–116 ALGEBRA",
                "title": "Breaking Even — Algebraic Expressions Always Even?",
                "sub": "Identify which algebraic expressions ALWAYS give an even number for any integer values, with examples & non-examples.",
                "diag": "concept_steps", "diag_title": "Always Even vs Not Always Even",
                "diag_data": {
                    "items": [
                        {"head": "Always Even (Factor of 2)", "body": "2a+2b = 2(a+b);  4m+2n = 2(2m+n);  2u−4v = 2(u−2v);  13k−5k = 8k = 2(4k);  4k×3j = 12kj = 2(6kj).", "col": "#4ade80"},
                        {"head": "Not Always Even: 3g + 5h", "body": "If g=1, h=1 → 8 (Even). If g=1, h=2 → 13 (Odd)!", "col": "#fb7185"},
                        {"head": "Not Always Even: 6m − 3n", "body": "If m=1, n=2 → 0 (Even). If m=1, n=1 → 3 (Odd)!", "col": "#fb7185"},
                        {"head": "Not Always Even: x²+2 & b²+1", "body": "x²+2: x=6→38 (E), x=3→11 (O). b²+1: b=3→10 (E), b=2→5 (O).", "col": "#fbbf24"},
                    ],
                    "notes": [["5 expressions are ALWAYS even; 4 are NOT always even.", "#fde047"]]
                },
                "rows": [
                    R("ALWAYS EVEN", "An expression is always even if 2 can be factored out: 2a+2b = 2(a+b), 4m+2n = 2(2m+n), 2u−4v = 2(u−2v), 13k−5k = 8k = 2(4k), and 4k×3j = 2(6kj).", "Five expressions are always even because 2 factors out cleanly: 2 a plus 2 b, 4 m plus 2 n, 2 u minus 4 v, 13 k minus 5 k which equals 8 k, and 4 k times 3 j.", "#4ade80"),
                    R("3g + 5h", "3g + 5h is NOT always even: if g=1, h=1 then 3+5 = 8 (even); if g=1, h=2 then 3+10 = 13 (odd).", "3 g plus 5 h is not always even: g equals 1, h equals 1 gives 8, which is even, but g equals 1, h equals 2 gives 13, which is odd.", "#38bdf8"),
                    R("6m − 3n", "6m − 3n is NOT always even: if m=1, n=2 then 6−6 = 0 (even); if m=1, n=1 then 6−3 = 3 (odd).", "6 m minus 3 n is not always even: m equals 1, n equals 2 gives 0, but m equals 1, n equals 1 gives 3, which is odd."),
                    R("SQUARES", "x² + 2: x=6 → 38 (even), x=3 → 11 (odd). b² + 1: b=3 → 10 (even), b=2 → 5 (odd). So neither is always even!", "x squared plus 2 is 38 when x is 6, but 11 when x is 3. b squared plus 1 is 10 when b is 3, but 5 when b is 2. Neither is always even!", "#fde047", "#fbbf24"),
                ]
            },
            {
                "mode": "CONCEPT", "badge": "P. 116–118",
                "title": "Pairs to Make Fours — Adding Two Even Numbers",
                "sub": "When is the sum of two even numbers divisible by 4? Examine the two types of even numbers: 4p and 4p + 2.",
                "diag": "dot_rows", "diag_title": "Visualising Remainders Mod 4",
                "diag_data": {
                    "groups": [
                        {"label": "Case 1: 4p + 4q = 4(p + q)  [Multiple of 4]", "labelCol": "#4ade80", "cols": 4, "rows": 2, "dotCol": "#38bdf8", "rowNote": "p+q rows of 4", "space": 14},
                        {"label": "Case 2: (4p+2) + (4q+2) = 4(p+q+1)  [Multiple of 4]", "labelCol": "#4ade80", "cols": 4, "rows": 2, "rem": 4, "dotCol": "#38bdf8", "remCol": "#fbbf24", "remNote": "2 + 2 = 1 full row of 4!", "space": 14},
                        {"label": "Case 3: 4p + (4q+2) = 4(p+q) + 2  [NOT Mult of 4]", "labelCol": "#fb7185", "cols": 4, "rows": 2, "rem": 2, "dotCol": "#38bdf8", "remCol": "#fb7185", "remNote": "Remainder 2 left over!", "space": 8},
                    ],
                    "notes": [["Same type → Multiple of 4! Mixed types → Remainder 2!", "#fde047"]]
                },
                "rows": [
                    R("TWO TYPES", "Every even number is either a multiple of 4 (4p, remainder 0) or 2 more than a multiple of 4 (4p + 2, remainder 2).", "Every even number is either of the form 4 p, leaving remainder 0, or 4 p plus 2, leaving remainder 2 when divided by 4."),
                    R("CASE 1", "4p + 4q = 4(p + q). Adding two multiples of 4 ALWAYS gives a multiple of 4. Example: 12 + 16 = 28 = 4(3 + 4).", "Case 1: 4 p plus 4 q equals 4 times p plus q. Two multiples of 4 always add up to a multiple of 4, like 12 plus 16 equals 28.", "#4ade80"),
                    R("CASE 2", "(4p + 2) + (4q + 2) = 4p + 4q + 4 = 4(p + q + 1). Their remainders of 2 combine to form 4! Example: 2 + 6 = 8, 6 + 10 = 16.", "Case 2: 4 p plus 2, plus 4 q plus 2, equals 4 times p plus q plus 1. The two remainders of 2 combine to make a full row of 4!", "#38bdf8"),
                    R("CASE 3", "4p + (4q + 2) = 4(p + q) + 2. Adding a multiple of 4 and a non-multiple of 4 NEVER gives a multiple of 4 (leaves remainder 2, e.g. 8 + 6 = 14).", "Case 3: 4 p plus 4 q plus 2 equals 4 times p plus q, plus 2. This always leaves remainder 2, so it is never divisible by 4!", "#fb7185", "#fbbf24"),
                ]
            },
        ]

    # =========================================================================
    # PART 2: Always/Sometimes/Never + What Remains + Figure it Out p. 122
    # =========================================================================
    elif part_num == 2:
        return "ALWAYS/SOMETIMES/NEVER, REMAINDERS & FIGURE IT OUT P. 122", [
            {
                "mode": "CONCEPT", "badge": "P. 118–119",
                "title": "Always, Sometimes, or Never — Statements 1, 2 & 3",
                "sub": "Examine divisibility statements using algebra & dot-row visualisations.",
                "diag": "dot_rows", "diag_title": "8a + 8b = 8(a+b) & (7j)×m",
                "diag_data": {
                    "groups": [
                        {"label": "Stmt 1: 8a ± 8b = 8(a ± b)  [ALWAYS TRUE]", "labelCol": "#4ade80", "cols": 8, "rows": 2, "dotCol": "#38bdf8", "rowNote": "a±b rows of 8", "space": 14},
                        {"label": "Stmt 2: 72 = 48+24 (Yes) vs 72 = 50+22 (No)", "labelCol": "#fbbf24", "cols": 8, "rows": 1, "rem": 3, "dotCol": "#38bdf8", "remCol": "#fb7185", "remNote": "p, q need NOT be ×8", "space": 14},
                        {"label": "Stmt 3: (7j)×m = 7(jm)  [ALWAYS TRUE]", "labelCol": "#4ade80", "cols": 7, "rows": 2, "dotCol": "#4ade80", "rowNote": "mj rows of 7", "space": 8},
                    ],
                    "notes": [["If a|M & a|N → a|(M±N). If A|k → k divides all multiples of A.", "#fde047"]]
                },
                "rows": [
                    R("STMT 1", "If 8 divides M and N, then M = 8a, N = 8b. So M + N = 8(a+b) and M − N = 8(a−b). ALWAYS TRUE (holds for subtraction too!).", "Statement 1: If 8 divides M and N, then M plus N equals 8 times a plus b, and M minus N equals 8 times a minus b. Always true, for subtraction too!", "#4ade80"),
                    R("STMT 2", "If 8 divides a sum, must 8 divide both parts? SOMETIMES TRUE: 72 = 48 + 24 (both ×8), but 72 = 50 + 22 (neither is ×8).", "Statement 2: If a number is divisible by 8, 8 need not divide the two numbers summing to it: 72 equals 48 plus 24 works, but 50 plus 22 does not. Sometimes true!", "#fbbf24"),
                    R("STMT 3", "If a number is divisible by 7 (7j), all its multiples (7j)×m = 7(jm) have 7 as a factor. ALWAYS TRUE.", "Statement 3: If a number is 7 j, any multiple 7 j times m has 7 as a factor, so it is always divisible by 7!", "#38bdf8"),
                ]
            },
            {
                "mode": "CONCEPT", "badge": "P. 120–121",
                "title": "Always, Sometimes, or Never — Statements 4 to 8 (LCM Rule!)",
                "sub": "Factors, multiples, LCM(k, m), and parity of Odd + Even.",
                "diag": "concept_steps", "diag_title": "Key Generalisations (Stmts 4–8)",
                "diag_data": {
                    "items": [
                        {"head": "Stmt 4: Div by 12 → Div by all factors of 12", "body": "12m = 2×6×m = 3×4×m. ALWAYS TRUE!", "col": "#4ade80"},
                        {"head": "Stmt 5: Div by 7 → Div by any multiple 7m?", "body": "42 is div by 14 (7×2) but NOT by 28 (7×4). SOMETIMES TRUE.", "col": "#fbbf24"},
                        {"head": "Stmts 6 & 7: LCM Rule!", "body": "Div by 9 & 4 → LCM(9,4)=36 (ALWAYS). Div by 6 & 4 → LCM(6,4)=12, NOT 24 (SOMETIMES, e.g. 12)!", "col": "#38bdf8"},
                        {"head": "Stmt 8: Odd + Even = Multiple of 6?", "body": "2n + (2m+1) = 6j → 2(n+m) = 6j−1 (Even = Odd, impossible!). NEVER TRUE!", "col": "#fb7185"},
                    ],
                    "notes": [["If A is divisible by k and m, A is divisible by LCM(k, m)!", "#fde047"]]
                },
                "rows": [
                    R("STMT 4 & 5", "Stmt 4: 12m = 2×6×m = 3×4×m, so it's divisible by every factor of 12 (ALWAYS TRUE). Stmt 5: 7k ÷ 7m works iff m divides k, e.g. 42÷14 works, 42÷28 fails (SOMETIMES TRUE).", "Statement 4 is always true because every factor of 12 divides 12 m. Statement 5 is sometimes true: 42 is divisible by 14, not by 28."),
                    R("STMT 6 & 7", "Stmt 6: LCM(9, 4) = 36, so divisible by 9 & 4 → ALWAYS divisible by 36. Stmt 7: LCM(6, 4) = 12, NOT 24! Counterexample: 12 is divisible by 6 and 4, not 24 (SOMETIMES TRUE).", "Statement 6 is always true since LCM of 9 and 4 is 36. Statement 7 is only sometimes true because LCM of 6 and 4 is 12, and 12 is not divisible by 24!", "#38bdf8"),
                    R("STMT 8", "Odd + Even = 2n + (2m + 1) = 6j ⇒ 2(n + m) = 6j − 1. Left side is even, right side is odd — NEVER TRUE! (Note: use 2n and 2m+1, not 2n and 2n+1, so they can be independent!)", "Statement 8 is never true: an odd plus an even is odd, never a multiple of 6. Also, we use 2 n and 2 m plus 1 so the two numbers can vary independently!", "#fb7185", "#fbbf24"),
                ]
            },
            {
                "mode": "CONCEPT", "badge": "P. 121–122",
                "title": "What Remains? — Remainder 3 When Divided by 5",
                "sub": "Which algebraic expression(s) capture all numbers leaving remainder 3 when divided by 5?",
                "diag": "table_clean", "diag_title": "5k + 3 vs 5k − 2",
                "diag_data": {
                    "headers": ["k", "0", "1", "2", "3", "4", "5"],
                    "rows": [
                        ["5k + 3", "3", "8", "13", "18", "23", "28"],
                        ["5k − 2 (k≥1)", "—", "3", "8", "13", "18", "23"],
                    ],
                    "notes": [["Both (iv) 5k + 3 and (v) 5k − 2 (for k ≥ 1) generate 3, 8, 13, 18, 23...!", "#4ade80"]]
                },
                "rows": [
                    R("QUESTION", "Options: (i) 3k+5, (ii) 3k−5, (iii) 3k/5, (iv) 5k+3, (v) 5k−2, (vi) 5k−3.", "Which expressions capture all numbers leaving remainder 3 when divided by 5?"),
                    R("EXPLANATION", "Multiples of 5 are 5k. Numbers 3 more than a multiple of 5 are 5k + 3 (for k = 0, 1, 2... → 3, 8, 13, 18, 23...).", "Multiples of 5 have the form 5 k, so 3 more than a multiple of 5 is 5 k plus 3, giving 3, 8, 13, 18, 23.", "#38bdf8"),
                    R("SECOND FORM", "Being 3 more than a multiple of 5 is the same as being 2 less than the next multiple of 5! So 5k − 2 (for k ≥ 1) gives the exact same numbers: 3, 8, 13, 18, 23.", "Equivalently, 3 more than a multiple of 5 is 2 less than the next multiple of 5, so 5 k minus 2 for k at least 1 also works!", "#4ade80", "#34d399"),
                ]
            },
            {
                "mode": "EXERCISE", "badge": "P. 122 FIO Q1",
                "title": "Figure it Out (p. 122) — Q1: Sum of 4 Consecutive Numbers = 34",
                "sub": "1. The sum of four consecutive numbers is 34. What are these numbers?",
                "diag": "concept_steps", "diag_title": "Algebraic Setup & Check",
                "diag_data": {
                    "items": [
                        {"head": "Let 4 Consecutive Numbers be:", "body": "n,  n + 1,  n + 2,  n + 3", "col": "#38bdf8"},
                        {"head": "Sum Equation", "body": "4n + 6 = 34  ⇒  4n = 28  ⇒  n = 7", "col": "#fbbf24"},
                        {"head": "Verification", "body": "7 + 8 + 9 + 10 = 34 ✓", "col": "#4ade80"},
                    ],
                    "notes": [["Answer: 7, 8, 9, and 10.", "#4ade80"]]
                },
                "rows": [
                    R("LET", "Let the four consecutive numbers be n, (n + 1), (n + 2), and (n + 3).", "Let the four consecutive numbers be n, n plus 1, n plus 2, and n plus 3."),
                    R("EQUATION", "Given their sum is 34: n + (n + 1) + (n + 2) + (n + 3) = 34 ⇒ 4n + 6 = 34.", "Their sum is 4 n plus 6 equals 34.", "#38bdf8"),
                    R("SOLVE", "Subtract 6: 4n = 34 − 6 = 28. Divide by 4: n = 28 ÷ 4 = 7.", "Subtracting 6 gives 4 n equals 28, so n equals 7."),
                    R("ANSWER", "Therefore, the four consecutive numbers are 7, 8, 9, and 10. (Check: 7 + 8 + 9 + 10 = 34).", "Therefore, the four consecutive numbers are 7, 8, 9, and 10.", "#4ade80", "#34d399"),
                ]
            },
            {
                "mode": "EXERCISE", "badge": "P. 122 FIO Q2",
                "title": "Figure it Out (p. 122) — Q2: Greatest of 5 Consecutive Numbers",
                "sub": "2. Suppose p is the greatest of five consecutive numbers. Describe the other four numbers in terms of p.",
                "diag": "concept_steps", "diag_title": "Stepping Backwards from p",
                "diag_data": {
                    "items": [
                        {"head": "Greatest (5th) Number", "body": "p", "col": "#fbbf24"},
                        {"head": "4th, 3rd, 2nd, 1st Numbers", "body": "(p − 1),  (p − 2),  (p − 3),  (p − 4)", "col": "#38bdf8"},
                        {"head": "Example (if p = 10)", "body": "6, 7, 8, 9, 10", "col": "#4ade80"},
                    ],
                    "notes": [["Other 4 numbers: (p − 4), (p − 3), (p − 2), (p − 1).", "#4ade80"]]
                },
                "rows": [
                    R("CONCEPT", "Consecutive integers increase by 1 as we go up, and decrease by 1 as we go down.", "Consecutive integers decrease by 1 each step going down."),
                    R("STEPS", "Since p is the greatest of the 5 consecutive numbers, the preceding numbers are p − 1, p − 2, p − 3, and p − 4.", "Since p is the greatest, the other four numbers are p minus 1, p minus 2, p minus 3, and p minus 4.", "#38bdf8"),
                    R("ANSWER", "In ascending order, the five consecutive numbers are: (p − 4), (p − 3), (p − 2), (p − 1), p.", "In ascending order, the four smaller numbers are p minus 4, p minus 3, p minus 2, and p minus 1.", "#4ade80", "#34d399"),
                ]
            },
            {
                "mode": "EXERCISE", "badge": "P. 122 FIO Q3",
                "title": "Figure it Out (p. 122) — Q3 (i)–(v): Always, Sometimes, or Never?",
                "sub": "Determine whether each statement is always true, sometimes true, or never true. Give examples, non-examples & algebraic proof.",
                "diag": "concept_steps", "diag_title": "Q3 Summary (i) to (v)",
                "diag_data": {
                    "items": [
                        {"head": "(i) Sum of 2 even nos is mult of 3", "body": "SOMETIMES: 2+4=6 (Yes), 2+6=8 (No). 2a+2b=2(a+b).", "col": "#fbbf24"},
                        {"head": "(ii) Not div by 18 ⇒ not div by 9", "body": "SOMETIMES: 30 (neither), 27 (not by 18, YES by 9!).", "col": "#fbbf24"},
                        {"head": "(iii) Neither div by 6 ⇒ sum not div by 6", "body": "SOMETIMES: 9+11=20 (No), 8+10=18 (Yes!).", "col": "#fbbf24"},
                        {"head": "(iv) Mult of 6 + Mult of 9 = Mult of 3", "body": "ALWAYS: 6x + 9y = 3(2x + 3y) ✓", "col": "#4ade80"},
                        {"head": "(v) Mult of 6 + Mult of 3 = Mult of 9", "body": "SOMETIMES: 18+9=27 (Yes), 12+9=21 (No).", "col": "#fbbf24"},
                    ],
                    "notes": [["Only (iv) is ALWAYS TRUE; (i), (ii), (iii), (v) are SOMETIMES TRUE!", "#fde047"]]
                },
                "rows": [
                    R("(i)", "(i) SOMETIMES TRUE: 2a + 2b = 2(a + b) is a multiple of 3 iff (a + b) is a multiple of 3. Ex: 2 + 4 = 6 (Yes); Non-ex: 2 + 6 = 8 (No).", "Part 1: Sometimes true. 2 plus 4 equals 6 is a multiple of 3, but 2 plus 6 equals 8 is not."),
                    R("(ii)", "(ii) SOMETIMES TRUE: 9 divides 18, not vice versa. Ex: 30 is not divisible by 18 or 9. Non-ex: 27 (odd multiple of 9) is not divisible by 18, yet divisible by 9!", "Part 2: Sometimes true. 30 is divisible by neither, but 27 is not divisible by 18 yet is divisible by 9.", "#38bdf8"),
                    R("(iii)", "(iii) SOMETIMES TRUE: If a = 6p+r₁ and b = 6q+r₂, a+b is divisible by 6 if r₁+r₂ = 6. Ex: 9+11 = 20 (No); Non-ex: 8+10 = 18 (Yes!).", "Part 3: Sometimes true. 9 and 11 sum to 20, not divisible by 6; but 8 and 10 sum to 18, which is divisible by 6!"),
                    R("(iv)", "(iv) ALWAYS TRUE: Let numbers be 6x and 9y. Sum = 6x + 9y = 3(2x + 3y), which always has 3 as a factor!", "Part 4: Always true. 6 x plus 9 y equals 3 times 2 x plus 3 y, which is always a multiple of 3!", "#4ade80"),
                    R("(v)", "(v) SOMETIMES TRUE: 6x + 3y = 3(2x + y), multiple of 9 iff 3 divides (2x + y). Ex: 18 + 9 = 27 (Yes); Non-ex: 12 + 9 = 21 (No).", "Part 5: Sometimes true. 18 plus 9 equals 27 is a multiple of 9, while 12 plus 9 equals 21 is not.", "#fde047", "#fbbf24"),
                ]
            },
            {
                "mode": "EXERCISE", "badge": "P. 122 FIO Q4",
                "title": "Figure it Out (p. 122) — Q4: Remainder 2 When Divided by 3 & 4",
                "sub": "4. Find a few numbers that leave a remainder of 2 when divided by 3 and a remainder of 2 when divided by 4. Write an algebraic expression.",
                "diag": "concept_steps", "diag_title": "LCM(3, 4) + Remainder 2",
                "diag_data": {
                    "items": [
                        {"head": "Condition", "body": "x = 3a + 2  and  x = 4b + 2  ⇒  x − 2 is a multiple of 3 and 4.", "col": "#38bdf8"},
                        {"head": "LCM(3, 4) = 12", "body": "So x − 2 = 12n  ⇒  x = 12n + 2", "col": "#fbbf24"},
                        {"head": "Examples (n = 0, 1, 2, 3...)", "body": "2, 14, 26, 38, 50, ...", "col": "#4ade80"},
                    ],
                    "notes": [["General expression: 12n + 2 (for integer n ≥ 0).", "#4ade80"]]
                },
                "rows": [
                    R("GIVEN", "Let the number be x. Given x = 3a + 2 and x = 4b + 2, so (x − 2) is divisible by both 3 and 4.", "Let the number be x. Since x leaves remainder 2 when divided by 3 and by 4, x minus 2 is a multiple of both 3 and 4."),
                    R("LCM", "Therefore, (x − 2) must be a multiple of LCM(3, 4) = 12. That is, x − 2 = 12n.", "Thus x minus 2 is a multiple of the LCM of 3 and 4, which is 12.", "#38bdf8"),
                    R("ANSWER", "Algebraic expression: x = 12n + 2 (n = 0, 1, 2, ...). Examples: 2, 14, 26, 38, 50.", "So the general algebraic expression is 12 n plus 2, giving numbers like 2, 14, 26, 38, and 50.", "#4ade80", "#34d399"),
                ]
            },
            {
                "mode": "EXERCISE", "badge": "P. 122 FIO Q5",
                "title": "Figure it Out (p. 122) — Q5: The Pebbles Riddle",
                "sub": "5. Group in 3's → rem 1; pair up (2's) → rem 1; group by 5 → rem 1; group by 7 → rem 0. Less than 100. Find the pebbles!",
                "diag": "concept_steps", "diag_title": "Solving the Pebbles Riddle",
                "diag_data": {
                    "items": [
                        {"head": "Remainders", "body": "Div by 2, 3, and 5 all leave remainder 1!", "col": "#38bdf8"},
                        {"head": "LCM(2, 3, 5) = 30", "body": "So pebbles p = 30k + 1 (and p < 100).", "col": "#fbbf24"},
                        {"head": "Candidates (k = 1, 2, 3)", "body": "31 (not ÷7),  61 (not ÷7),  91 = 7 × 13 ✓!", "col": "#4ade80"},
                    ],
                    "notes": [["91 pebbles! (91 = 3×30+1 = 2×45+1 = 5×18+1 = 7×13)", "#4ade80"]]
                },
                "rows": [
                    R("GIVEN", "Let the number of pebbles be p (< 100). Grouping by 2, 3, and 5 each leaves a remainder of 1. Grouping by 7 leaves 0.", "Let the number of pebbles be p, less than 100. Grouping by 2, 3, and 5 each leaves remainder 1, while grouping by 7 leaves remainder 0."),
                    R("LCM", "So (p − 1) is a multiple of 2, 3, and 5. LCM(2, 3, 5) = 30. Hence p = 30k + 1.", "So p minus 1 is a multiple of the LCM of 2, 3, and 5, which is 30. Thus p equals 30 k plus 1.", "#38bdf8"),
                    R("TEST < 100", "For k = 1, 2, 3: possible values are 31, 61, and 91. Check divisibility by 7: 31÷7 (rem 3), 61÷7 (rem 5), 91 = 7 × 13 (exact!).", "Testing k equals 1, 2, 3 gives 31, 61, and 91. Only 91 is divisible by 7, since 7 times 13 equals 91."),
                    R("ANSWER", "Therefore, the number of pebbles is 91.", "Therefore, the number of pebbles is 91.", "#4ade80", "#34d399"),
                ]
            },
            {
                "mode": "EXERCISE", "badge": "P. 122 FIO Q6",
                "title": "Figure it Out (p. 122) — Q6: Tathagat's Claim",
                "sub": "6. Tathagat wrote numbers leaving remainder 2 when divided by 6. He claims: 'If you add any three such numbers, the sum will always be a multiple of 6.' Is this true?",
                "diag": "dot_rows", "diag_title": "(6a+2) + (6b+2) + (6c+2) = 6(a+b+c+1)",
                "diag_data": {
                    "groups": [
                        {"label": "Three numbers: 6a+2, 6b+2, 6c+2", "labelCol": "#38bdf8", "cols": 6, "rows": 3, "rem": 6, "dotCol": "#38bdf8", "remCol": "#4ade80", "remNote": "2 + 2 + 2 = 6 (1 full row!)", "space": 10},
                    ],
                    "notes": [["Sum of 3 remainders of 2 = 6 ⇒ ALWAYS a multiple of 6!", "#4ade80"]]
                },
                "rows": [
                    R("ALGEBRA", "Let the three numbers be (6a + 2), (6b + 2), and (6c + 2), where a, b, c are non-negative integers.", "Let the three numbers be 6 a plus 2, 6 b plus 2, and 6 c plus 2."),
                    R("SUM", "Sum = (6a + 2) + (6b + 2) + (6c + 2) = 6a + 6b + 6c + 6 = 6(a + b + c + 1).", "Adding them gives 6 a plus 6 b plus 6 c plus 6, which factors as 6 times a plus b plus c plus 1.", "#38bdf8"),
                    R("EXAMPLE", "Example: 8 + 14 + 20 = 42 = 6 × 7 (multiple of 6!).", "For example, 8 plus 14 plus 20 equals 42, which is 6 times 7."),
                    R("ANSWER", "Yes! Since 6 is a factor of the sum, Tathagat's claim is ALWAYS TRUE.", "Yes! Tathagat's claim is always true!", "#4ade80", "#34d399"),
                ]
            },
            {
                "mode": "EXERCISE", "badge": "P. 123 FIO Q7",
                "title": "Figure it Out (p. 123) — Q7: Remainders of 4779 + 661 & 4779 − 661 Mod 7",
                "sub": "7. Divided by 7, 661 leaves rem 3 and 4779 leaves rem 5. Find remainders of (i) 4779 + 661 and (ii) 4779 − 661 algebraically & visually.",
                "diag": "dot_rows", "diag_title": "Visual Method (Groups of 7 + Remainders)",
                "diag_data": {
                    "groups": [
                        {"label": "(i) 4779 + 661: Rem 5 + Rem 3 = 8 = 7 + 1", "labelCol": "#38bdf8", "cols": 7, "rows": 1, "rem": 1, "dotCol": "#38bdf8", "remCol": "#4ade80", "remNote": "Remainder = 1", "space": 14},
                        {"label": "(ii) 4779 − 661: Rem 5 − Rem 3 = 2", "labelCol": "#fbbf24", "cols": 7, "rows": 1, "rem": 2, "dotCol": "#38bdf8", "remCol": "#fbbf24", "remNote": "Remainder = 2", "space": 8},
                    ],
                    "notes": [["(i) Remainder = 1;  (ii) Remainder = 2.", "#4ade80"]]
                },
                "rows": [
                    R("GIVEN", "4779 = 7p + 5 (leaves remainder 5) and 661 = 7q + 3 (leaves remainder 3).", "Write 4779 as 7 p plus 5, and 661 as 7 q plus 3."),
                    R("(i) SUM", "(i) 4779 + 661 = (7p + 5) + (7q + 3) = 7p + 7q + 8 = 7(p + q + 1) + 1. Visually, 5 + 3 = 8 dots form 1 group of 7 with 1 dot left. Remainder = 1.", "For part 1, 4779 plus 661 equals 7 times p plus q plus 1, plus 1. Visually, 5 plus 3 equals 8 dots, giving 1 full row of 7 and remainder 1.", "#38bdf8"),
                    R("(ii) DIFF", "(ii) 4779 − 661 = (7p + 5) − (7q + 3) = 7(p − q) + 2. Visually, cancelling 3 dots from 5 leaves 2 dots. Remainder = 2.", "For part 2, 4779 minus 661 equals 7 times p minus q, plus 2. Visually, 5 minus 3 leaves remainder 2.", "#4ade80", "#34d399"),
                ]
            },
            {
                "mode": "EXERCISE", "badge": "P. 123 FIO Q8",
                "title": "Figure it Out (p. 123) — Q8: Remainders 2, 3, 4 by 3, 4, 5",
                "sub": "8. Find a number leaving rem 2 by 3, rem 3 by 4, and rem 4 by 5. What is the smallest such number and why?",
                "diag": "concept_steps", "diag_title": "Key Insight: 1 Less Than Divisor!",
                "diag_data": {
                    "items": [
                        {"head": "Compare Remainder & Divisor", "body": "3 − 2 = 1,   4 − 3 = 1,   5 − 4 = 1.", "col": "#38bdf8"},
                        {"head": "Therefore (x + 1) is Divisible!", "body": "x + 1 is a common multiple of 3, 4, and 5!", "col": "#fbbf24"},
                        {"head": "Smallest Positive Common Multiple", "body": "LCM(3, 4, 5) = 3 × 4 × 5 = 60  ⇒  x = 60 − 1 = 59!", "col": "#4ade80"},
                    ],
                    "notes": [["Smallest such number is 59! (Next: 119, 179, ...)", "#4ade80"]]
                },
                "rows": [
                    R("OBSERVATION", "Notice each remainder is exactly 1 less than its divisor: 3 − 2 = 1, 4 − 3 = 1, and 5 − 4 = 1.", "Notice each remainder is 1 less than its divisor: 3 minus 2 is 1, 4 minus 3 is 1, and 5 minus 4 is 1."),
                    R("ALGEBRA", "So if we add 1 to the number x, then (x + 1) is exactly divisible by 3, 4, and 5! Thus (x + 1) is a common multiple of 3, 4, and 5.", "So x plus 1 is a common multiple of 3, 4, and 5.", "#38bdf8"),
                    R("SMALLEST", "The smallest positive common multiple of 3, 4, and 5 is LCM(3, 4, 5) = 3 × 4 × 5 = 60. Hence x + 1 = 60 ⇒ x = 59.", "The smallest common multiple is the LCM of 3, 4, and 5, which is 60. Thus x equals 60 minus 1, which is 59.", "#4ade80", "#34d399"),
                ]
            },
        ]

    # =========================================================================
    # PART 3: 5.2 Checking Divisibility Quickly (10, 5, 2, 4, 8, 9, 3, 11, 6, 24)
    # =========================================================================
    elif part_num == 3:
        return "CHECKING DIVISIBILITY QUICKLY (2, 3, 4, 5, 8, 9, 10, 11, 6, 24)", [
            {
                "mode": "CONCEPT", "badge": "P. 123 SEC 5.2",
                "title": "5.2 Place-Value Algebra: Divisibility by 10, 5, 2, 4, and 8",
                "sub": "General form of a number: ... + 1000d + 100c + 10b + a. Explain why the shortcuts work!",
                "diag": "place_blocks", "diag_title": "Why Last Digits Decide 10, 5, 2, 4, 8",
                "diag_data": {
                    "rows": [
                        {"left": "By 10", "mid": "10(...+100d+10c+b) + a", "rem": "a = 0"},
                        {"left": "By 5",  "mid": "5(2b + 20c + 200d + ...) + a", "rem": "a ∈ {0, 5}"},
                        {"left": "By 2",  "mid": "2(5b + 50c + 500d + ...) + a", "rem": "a ∈ {0,2,4,6,8}"},
                        {"left": "By 4",  "mid": "4(25c + 250d + ...) + (10b + a)", "rem": "4 | ba"},
                        {"left": "By 8",  "mid": "8(125d + ...) + (100c + 10b + a)", "rem": "8 | cba"},
                    ],
                    "notes": [["10=2×5 (1 digit), 100=4×25 (2 digits), 1000=8×125 (3 digits)!", "#4ade80"]]
                },
                "rows": [
                    R("GENERAL FORM", "Any number ...dcba = ... + 1000d + 100c + 10b + a.", "Any number can be written in expanded form as dots plus 1000 d plus 100 c plus 10 b plus a."),
                    R("10, 5, 2", "Every term from 10b upward is a multiple of 10 (and hence of 5 and 2). So divisibility by 10, 5, or 2 depends ONLY on the units digit a!", "Since 10 b, 100 c, and higher terms are all multiples of 10, 5, and 2, only the units digit a decides divisibility by 10, 5, and 2.", "#38bdf8"),
                    R("BY 4", "100 = 4 × 25, so 100c, 1000d, ... are all multiples of 4. Only the last 2 digits (10b + a) need to be divisible by 4!", "For 4, since 100 equals 4 times 25, 100 c and higher terms are multiples of 4. Only the last two digits, 10 b plus a, matter."),
                    R("BY 8", "1000 = 8 × 125, so 1000d and higher terms are multiples of 8. Only the last 3 digits (100c + 10b + a) need to be divisible by 8!", "For 8, since 1000 equals 8 times 125, 1000 d and higher terms are multiples of 8. Only the last three digits matter!", "#4ade80", "#34d399"),
                ]
            },
            {
                "mode": "CONCEPT", "badge": "P. 124–126",
                "title": "A Shortcut for Divisibility by 9 (and Why It Works)",
                "sub": "Why does 427 ÷ 9 leave remainder 4, and 7309 ÷ 9 leave remainder 1?",
                "diag": "place_blocks", "diag_title": "Place Values as (Multiple of 9) + 1",
                "diag_data": {
                    "rows": [
                        {"left": "1, 10, 100", "mid": "0+1,  9+1,  99+1", "rem": "Rem = 1 each!"},
                        {"left": "427", "mid": "4(99+1) + 2(9+1) + 7", "rem": "4+2+7 = 13 → 4"},
                        {"left": "7309", "mid": "7(999+1)+3(99+1)+0+9", "rem": "7+3+0+9 = 19 → 1"},
                        {"left": "Stmts (i)–(iv)", "mid": "ALL FOUR are CORRECT!", "rem": "If and only if!"},
                    ],
                    "notes": [["A number is divisible by 9 ⇔ Sum of its digits is divisible by 9!", "#4ade80"]]
                },
                "rows": [
                    R("PLACE VALUE", "1 = 0+1, 10 = 9+1, 100 = 99+1, 1000 = 999+1. Every power of 10 leaves a remainder of 1 when divided by 9!", "Every power of 10 is 1 more than a multiple of 9: 10 is 9 plus 1, 100 is 99 plus 1, 1000 is 999 plus 1."),
                    R("427 & 7309", "427 = (4×99 + 2×9) + (4 + 2 + 7) = mult of 9 + 13 ⇒ rem 1 + 3 = 4. For 7309: 7 + 3 + 0 + 9 = 19 → 1 + 9 = 10 → 1 + 0 = 1.", "Thus 427 leaves the same remainder as 4 plus 2 plus 7 equals 13, which gives remainder 4. For 7309, the digit sum is 19, then 10, then 1.", "#38bdf8"),
                    R("RULE & STMTS", "A number is divisible by 9 IF AND ONLY IF its digit sum is divisible by 9. Thus all four statements (i)–(iv) on p. 125–126 are TRUE!", "A number is divisible by 9 if and only if the sum of its digits is divisible by 9, so all four statements i through iv are correct!", "#4ade80", "#34d399"),
                ]
            },
            {
                "mode": "EXERCISE", "badge": "P. 126 FIO",
                "title": "Figure it Out (p. 126) — Q1 to Q4 & Shortcut for 3",
                "sub": "Divisibility by 9 problems + why the same digit-sum shortcut works for 3.",
                "diag": "concept_steps", "diag_title": "FIO p. 126 Solutions (Q1–Q4)",
                "diag_data": {
                    "items": [
                        {"head": "Q1: Divisible by 9?", "body": "(i) 123 (6: No), (ii) 405 (9: YES!), (iii) 8888 (32: No), (iv) 93547 (28: No), (v) 358095 (30: No).", "col": "#38bdf8"},
                        {"head": "Q2: Smallest ×9 with no odd digits", "body": "Even digits {0,2,4,6,8}. Sum 9 impossible (even!). Next mult is 18: 2+8+8 = 18 ⇒ 288!", "col": "#4ade80"},
                        {"head": "Q3 & Q4: Closest to 6000 & 4300–4400", "body": "Q3: 6000÷9 rem 6 ⇒ 6003.  Q4: 4302 to 4392 (step 9) ⇒ 11 multiples!", "col": "#fbbf24"},
                    ],
                    "notes": [["For 3: 10 = 3×3+1, 100 = 3×33+1... Every power of 10 leaves rem 1 mod 3!", "#fde047"]]
                },
                "rows": [
                    R("Q1", "Q1: Digit sums: 123→6 (No), 405→9 (YES), 8888→32 (No), 93547→28 (No), 358095→30 (No). Only (ii) 405 is divisible by 9.", "Question 1: Only 405 has a digit sum of 9, so only 405 is divisible by 9."),
                    R("Q2", "Q2: Even digits are 0, 2, 4, 6, 8. Sum of even digits is even, so sum = 9 is impossible; smallest even multiple of 9 is 18. Smallest number: 288 (2+8+8 = 18).", "Question 2: Even digits can't sum to 9, so the smallest possible sum is 18. Using 2, 8, and 8 gives 288.", "#4ade80"),
                    R("Q3 & Q4", "Q3: 6000 has digit sum 6 (3 away from 9, 6 away from 0), so closest multiple is 6003. Q4: Multiples of 9 between 4300 and 4400 are 4302, 4311, ..., 4392 → (4392−4302)/9 + 1 = 11.", "Question 3: Closest multiple to 6000 is 6003. Question 4: From 4302 to 4392, there are 11 multiples of 9.", "#38bdf8"),
                    R("BY 3", "Shortcut for 3: 10 = 9+1 = 3(3)+1, 100 = 99+1 = 3(33)+1. Every power of 10 leaves remainder 1 mod 3, so N is divisible by 3 iff its digit sum is divisible by 3!", "For 3, every power of 10 also leaves remainder 1, so a number is divisible by 3 if and only if its digit sum is divisible by 3.", "#fde047", "#fbbf24"),
                ]
            },
            {
                "mode": "CONCEPT", "badge": "P. 127–128",
                "title": "A Shortcut for Divisibility by 11 (Alternating +1 and −1)",
                "sub": "Units (1) = 11×0+1, Tens (10) = 11×1−1, Hundreds (100) = 11×9+1, Thousands (1000) = 11×91−1...",
                "diag": "place_blocks", "diag_title": "Alternating Excess & Short Mod 11",
                "diag_data": {
                    "rows": [
                        {"left": "1, 100, 10000", "mid": "+1 excess each", "rem": "Units, Hundreds..."},
                        {"left": "10, 1000, ...", "mid": "−1 short each", "rem": "Tens, Thousands..."},
                        {"left": "462", "mid": "(2 + 4) − 6 = 0", "rem": "Divisible by 11!"},
                        {"left": "328105", "mid": "+5−0+1−8+2−3 = −3", "rem": "Rem = 8 (11−3)!"},
                    ],
                    "notes": [["If alternating sum is 0 or a multiple of 11 ⇒ Remainder is 0 (Divisible by 11)!", "#4ade80"]]
                },
                "rows": [
                    R("PATTERN", "Place values alternate: 1 is 1 more than 11×0; 10 is 1 less than 11; 100 is 1 more than 99; 1000 is 1 less than 1001!", "Place values alternate between 1 more and 1 less than a multiple of 11."),
                    R("462 & 328105", "For 462: excess (2+4) − short (6) = 0 ⇒ Divisible by 11! For 328105: excess (2+1+5)=8, short (3+0+8)=11 ⇒ 8−11 = −3 (3 short of ×11, so remainder 8).", "For 462, 2 plus 4 minus 6 is 0, so it is divisible by 11. For 328105, excess 8 minus short 11 equals minus 3, meaning remainder 8.", "#38bdf8"),
                    R("PRACTICE (p.128)", "(i) 158: +8−5+1 = 4 (Rem 4). (ii) 841: +1−4+8 = 5 (Rem 5). (iii) 481: +1−8+4 = −3 ⇒ Rem 8. (iv) 5529: +9−2+5−5 = 7 (Rem 7). (v) 90904: 4−0+9−0+9 = 22 (Div!). (vi) 857076: 6−7+0−7+5−8 = −11 (Div!).", "Testing the 6 numbers on page 128: 158 leaves 4, 841 leaves 5, 481 leaves 8, 5529 leaves 7, while 90904 and 857076 give 22 and minus 11, so both are divisible by 11!", "#4ade80", "#34d399"),
                ]
            },
            {
                "mode": "EXERCISE", "badge": "P. 129 TABLE & P. 130",
                "title": "Divisibility Table (p. 129) + Shortcuts for 6 and 24",
                "sub": "Complete the 10-number divisibility table and understand why 24 needs 3 & 8 (not 4 & 6).",
                "diag": "table_clean", "diag_title": "Complete Divisibility Table (p. 129)",
                "diag_data": {
                    "headers": ["Num", "2", "3", "4", "5", "6", "8", "9", "10", "11"],
                    "rows": [
                        ["128", "Yes", "No", "Yes", "No", "No", "Yes", "No", "No", "No"],
                        ["990", "Yes", "Yes", "No", "Yes", "Yes", "No", "Yes", "Yes", "Yes"],
                        ["1586", "Yes", "No", "No", "No", "No", "No", "No", "No", "No"],
                        ["275", "No", "No", "No", "Yes", "No", "No", "No", "No", "Yes"],
                        ["6686", "Yes", "No", "No", "No", "No", "No", "No", "No", "No"],
                        ["639210", "Yes", "Yes", "No", "Yes", "Yes", "No", "No", "Yes", "Yes"],
                        ["429714", "Yes", "Yes", "No", "No", "Yes", "No", "Yes", "No", "No"],
                        ["2856", "Yes", "Yes", "Yes", "No", "Yes", "Yes", "No", "No", "No"],
                        ["3060", "Yes", "Yes", "Yes", "Yes", "Yes", "No", "Yes", "Yes", "No"],
                        ["406839", "No", "Yes", "No", "No", "No", "No", "No", "No", "No"],
                    ],
                    "notes": [["Co-prime rule: For 6 use 2 & 3; for 24 use 3 & 8 (LCM = 24)!", "#fde047"]]
                },
                "rows": [
                    R("QUICK WAY", "Use hierarchy! If divisible by 8 → automatically by 4 & 2. If by 9 → automatically by 3. If by 10 → by 5 & 2. If by 2 & 3 → by 6!", "Quick trick: divisibility by 8 implies 4 and 2; by 9 implies 3; by 10 implies 5 and 2; and by 2 and 3 implies 6!"),
                    R("BY 6", "Check 38 (2✓,3✗→No), 225 (2✗,3✓→No), 186 (2✓,3✓→Yes, 6×31), 64 (2✓,3✗→No). Co-prime factors 2 and 3 work because LCM(2, 3) = 6.", "For 6, checking both 2 and 3 works because their LCM is 6. Thus 186 is divisible by 6, while 38, 225, and 64 are not.", "#38bdf8"),
                    R("BY 24", "4 and 6 do NOT work for 24 because LCM(4, 6) = 12 (e.g. 12 is divisible by 4 and 6, not 24!). Instead, check 3 and 8 because 24 = 3 × 8 and LCM(3, 8) = 24!", "For 24, checking 4 and 6 fails because LCM of 4 and 6 is 12. Instead check 3 and 8, whose prime factors are co-prime and LCM is 24!", "#4ade80", "#34d399"),
                ]
            },
        ]

    # =========================================================================
    # PART 4: Digital Roots + Figure it Out p. 131 + 5.3 Cryptarithms
    # =========================================================================
    elif part_num == 4:
        return "DIGITAL ROOTS & DIGITS IN DISGUISE (CRYPTARITHMS)", [
            {
                "mode": "CONCEPT", "badge": "P. 130–131",
                "title": "Digital Roots, Patterns & Aryabhata II's Mahāsiddhānta",
                "sub": "Add digits repeatedly until a single digit remains: e.g. 489710 → 29 → 11 → 2. Used by Aryabhata II (c. 950 CE) to check arithmetic!",
                "diag": "concept_steps", "diag_title": "Digital Root Discoveries (p. 130)",
                "diag_data": {
                    "items": [
                        {"head": "Remainder Mod 9 Property", "body": "Digital root = remainder mod 9 (if multiple of 9, digital root is 9!).", "col": "#38bdf8"},
                        {"head": "600–700 Digital Roots", "body": "DR 5: 608,617,...,698 | DR 7: 601,610,...,691 | DR 3: 606,615,...,696.", "col": "#fbbf24"},
                        {"head": "Consecutive Multiples", "body": "×3: 3,6,9 repeat | ×6: 6,3,9 repeat | ×4: 4,8,3,7,2,6,1,5,9 | 6k+1: 7,4,1 repeat!", "col": "#4ade80"},
                        {"head": "Digital Root Club Riddle", "body": "Smallest odd digits (all 1s), count=9, sum=9, root=9 ⇒ 11,11,11,111!", "col": "#a855f7"},
                    ],
                    "notes": [["12 consecutive numbers cycle 1,2,3,4,5,6,7,8,9,1,2,3!", "#fde047"]]
                },
                "rows": [
                    R("DEFINITION", "Adding digits repeatedly until 1 digit remains gives the Digital Root. Example: 489710 → 4+8+9+7+1+0 = 29 → 2+9 = 11 → 1+1 = 2.", "Adding digits repeatedly until a single digit remains gives the digital root. For 489710, we get 29, then 11, then 2."),
                    R("PATTERNS", "Between 600 and 700, numbers step by 9! Multiples of 3 cycle 3,6,9; multiples of 6 cycle 6,3,9; and 6k+1 numbers cycle 7,4,1.", "Between 600 and 700, matching digital roots step by 9. Multiples of 3 cycle 3, 6, 9, while 6 k plus 1 numbers cycle 7, 4, 1.", "#38bdf8"),
                    R("RIDDLE & HISTORY", "Digital Root Club Riddle: 9 digits, each the smallest odd digit (1), sum = 9, root = 9 ⇒ 11,11,11,111 (Eleven crore eleven lakh eleven thousand one hundred eleven). Aryabhata II (c. 950 CE) used this in Mahāsiddhānta!", "For the Digital Root Club riddle, nine 1s give 11 crore 11 lakh 11 thousand 111! Aryabhata the Second used digital roots in Mahasiddhanta around 950 CE to verify calculations.", "#4ade80", "#34d399"),
                ]
            },
            {
                "mode": "EXERCISE", "badge": "P. 131 FIO Q1–Q4",
                "title": "Figure it Out (p. 131) — Digital Root Questions 1 to 4",
                "sub": "Full exam solutions for Q1 (+10), Q2 (+11 sequence), Q3 (9a + 36b + 13), and Q4 (conjectures).",
                "diag": "concept_steps", "diag_title": "Digital Root FIO (p. 131)",
                "diag_data": {
                    "items": [
                        {"head": "Q1: DR(N) = 5 ⇒ DR(N + 10)?", "body": "DR(10) = 1.  5 + 1 = 6!  (Ex: 40000001 → 40000011, DR=6)", "col": "#4ade80"},
                        {"head": "Q2: +11 Sequence (start 10)", "body": "10(1), 21(3), 32(5), 43(7), 54(9), 65(2), 76(4), 87(6), 98(8), 109(1)...", "col": "#38bdf8"},
                        {"head": "Q3: 9a + 36b + 13", "body": "= 9(a + 4b + 1) + 4  ⇒  DR = 9 + 4 = 13 → 4!", "col": "#fbbf24"},
                        {"head": "Q4: Parity & Mod 3 / Mod 9", "body": "(i) No parity link (e.g. 10 is even, DR=1 odd). (ii) DR∈{1,4,7}→rem 1÷3; {2,5,8}→rem 2÷3; {3,6,9}→rem 0÷3!", "col": "#a855f7"},
                    ],
                    "notes": [["Adding 11 adds 2 to the digital root (mod 9)!", "#fde047"]]
                },
                "rows": [
                    R("Q1", "Q1: Adding 10 adds 1 to the digital root (since DR(10) = 1+0 = 1). So 5 + 1 = 6. (Ex: 40000001 + 10 = 40000011 → DR = 6).", "Question 1: Adding 10 increases the digital root by 1, so 5 plus 1 equals 6."),
                    R("Q2", "Q2: Starting at 10 and adding 11 repeatedly: 10, 21, 32, 43, 54, 65, 76, 87, 98, 109... Digital roots: 1, 3, 5, 7, 9, 2, 4, 6, 8, 1 (cycles by +2 mod 9!).", "Question 2: Repeatedly adding 11 increases the digital root by 2 each step, cycling 1, 3, 5, 7, 9, 2, 4, 6, 8.", "#38bdf8"),
                    R("Q3", "Q3: 9a + 36b + 13 = 9(a + 4b + 1) + 4. Since 9(a+4b+1) is a multiple of 9 (DR = 9), DR = 9 + 4 = 13 → 1 + 3 = 4.", "Question 3: Rewrite 9 a plus 36 b plus 13 as 9 times a plus 4 b plus 1, plus 4. Its digital root is 4.", "#fbbf24"),
                    R("Q4", "Q4: (i) No fixed link between parity and digital root (10 is even, DR=1; 11 is odd, DR=2). (ii) Mod 3: DR 1,4,7 → rem 1; DR 2,5,8 → rem 2; DR 3,6,9 → rem 0. Mod 9: DR = remainder (or 0 if DR=9).", "Question 4: Parity has no consistent link with digital root, whereas digital root directly gives the remainder when divided by 3 or 9!", "#4ade80", "#34d399"),
                ]
            },
            {
                "mode": "EXERCISE", "badge": "P. 131 CRYPTARITHMS",
                "title": "5.3 Digits in Disguise — Addition Cryptarithms (i)–(iv)",
                "sub": "Each letter stands for a distinct digit (0–9); the first digit of a number is never 0.",
                "diag": "crypt_grid", "diag_title": "Addition Cryptarithms Solved",
                "diag_data": {
                    "items": [
                        {"label": "(i) A1 + 1B = B0", "lines": ["  A 1", "+ 1 B", "  B 0"], "sol": "A = 7, B = 9  (71 + 19 = 90)"},
                        {"label": "(ii) AB + 37 = 6A", "lines": ["  A B", "+ 3 7", "  6 A"], "sol": "A = 2, B = 5  (25 + 37 = 62)"},
                        {"label": "(iii) ON + ON + ON = PO", "lines": ["  O N", "+ O N + O N", "  P O"], "sol": "N = 1, O = 3, P = 9  (31×3 = 93)"},
                        {"label": "(iv) QR + QR + QR = PRR", "lines": ["  Q R", "+ Q R + Q R", "  P R R"], "sol": "Q = 8, R = 5, P = 2  (85×3 = 255)"},
                    ],
                    "notes": [["Always start from the units column and check carries!", "#fde047"]]
                },
                "rows": [
                    R("(i) A1+1B=B0", "Units: 1 + B ends in 0 ⇒ B = 9 (carry 1). Tens: 1 + A + 1 = B = 9 ⇒ A = 7. Check: 71 + 19 = 90 ✓.", "Part 1: 1 plus B ends in 0, so B equals 9 with carry 1. Then 1 plus A plus 1 equals 9, so A equals 7. 71 plus 19 equals 90."),
                    R("(ii) AB+37=6A", "Units: B + 7 ends in A. Tens: A + 3 (+ carry) = 6. With carry 1, A = 2, so B + 7 = 12 ⇒ B = 5. Check: 25 + 37 = 62 ✓.", "Part 2: With carry 1 to the tens place, A plus 3 plus 1 equals 6, so A equals 2, and B plus 7 equals 12 gives B equals 5. 25 plus 37 equals 62.", "#38bdf8"),
                    R("(iii) 3×ON=PO", "3 × N ends in O, and 3 × O = P (no carry since PO is 2-digit, so O ≤ 3). Try O = 3 ⇒ P = 9, 3 × N = 3 ⇒ N = 1. Check: 31 × 3 = 93 ✓.", "Part 3: 3 times ON equals PO means O is at most 3. Setting O equals 3 gives P equals 9 and N equals 1: 31 times 3 equals 93."),
                    R("(iv) 3×QR=PRR", "3 × R ends in R ⇒ R ∈ {0, 5}. If R = 5 (carry 1), 3Q + 1 = 10P + 5 ⇒ 3Q = 10P + 4 ⇒ P = 2, Q = 8. Check: 85 × 3 = 255 ✓.", "Part 4: 3 times R ends in R, so R equals 5 with carry 1. Then 3 Q plus 1 ends in 5, giving Q equals 8 and P equals 2: 85 times 3 equals 255!", "#4ade80", "#34d399"),
                ]
            },
            {
                "mode": "EXERCISE", "badge": "P. 131–132 MULT",
                "title": "5.3 Multiplication Cryptarithms: Guided (v)–(vii) & Practice (i)–(vi)",
                "sub": "Using estimation, units-digit properties, and bounds to solve multiplication cryptarithms.",
                "diag": "crypt_grid", "diag_title": "Multiplication Cryptarithms (p. 132)",
                "diag_data": {
                    "items": [
                        {"label": "(v) PQ×8=RS  |  (vi) GH×H=9K  |  (vii) BYE×6=RAY", "lines": ["12 × 8 = 96  |  47 × 2 = 94  |  B = 1, Y even < 7"], "sol": "Guided reasoning (pp. 131–132): bounds & units-digit parity!"},
                        {"label": "Practice (i)–(iii)", "lines": ["UT×3=PUT: 50×3=150", "AB×5=BC: 19×5=95", "L2N×2=2NP: 125×2=250"], "sol": "(i) U=5,T=0,P=1  (ii) A=1,B=9,C=5  (iii) L=1,N=5,P=0"},
                        {"label": "Practice (iv)–(vi)", "lines": ["XY×4=ZX: 23×4=92", "PP×QQ=PRP: 22×11=242", "JK×6=KKK: 74×6=444"], "sol": "(iv) X=2,Y=3,Z=9  (v) P=2,Q=1,R=4  (vi) J=7,K=4"},
                    ],
                    "notes": [["Every product verified digit-by-digit!", "#4ade80"]]
                },
                "rows": [
                    R("GUIDED (v)–(vii)", "(v) PQ × 8 = RS: 12 × 8 = 96 (13×8 = 104 is 3-digit!). (vi) GH × H = 9K: H² ends in K ≠ H, so 16 × 6 = 96? Wait: H=6, K=6! Better: 12×8=96 (H=8,K=6) or 47×2=94! (vii) BYE × 6 = RAY: B=1, Y is even < 7.", "In guided examples: 12 times 8 equals 96 because 13 times 8 is 104. For GH times H equals 9K, 47 times 2 equals 94 or 12 times 8 equals 96. For BYE times 6 equals RAY, B must be 1 and Y is even and less than 7."),
                    R("(i) & (ii)", "(i) UT × 3 = PUT: 50 × 3 = 150 (U=5, T=0, P=1). (ii) AB × 5 = BC: units digit 5×B ends in C ⇒ C=5, B=9, A=1 → 19 × 5 = 95 ✓.", "Practice 1: 50 times 3 equals 150. Practice 2: 19 times 5 equals 95.", "#38bdf8"),
                    R("(iii) & (iv)", "(iii) L2N × 2 = 2NP: L=1, N=5, P=0 → 125 × 2 = 250 ✓. (iv) XY × 4 = ZX: 4×X < 10 ⇒ X=2, 4×3=12 ⇒ Y=3, Z=9 → 23 × 4 = 92 ✓.", "Practice 3: 125 times 2 equals 250. Practice 4: 23 times 4 equals 92."),
                    R("(v) & (vi)", "(v) PP × QQ = PRP: 22 × 11 = 242 (P=2, Q=1, R=4) ✓. (vi) JK × 6 = KKK: K×6 ends in K (K even: 2,4,6,8). 444 ÷ 6 = 74 ⇒ J=7, K=4 ✓.", "Practice 5: 22 times 11 equals 242. Practice 6: 74 times 6 equals 444!", "#4ade80", "#34d399"),
                ]
            },
        ]

    # =========================================================================
    # PART 5: Figure it Out (pp. 132–134, Q1–Q16), Summary & Navakankari Puzzle
    # =========================================================================
    elif part_num == 5:
        return "FIGURE IT OUT (PP. 132–134), SUMMARY & PUZZLE TIME", [
            {
                "mode": "EXERCISE", "badge": "P. 132 FIO Q1–Q2",
                "title": "Figure it Out (p. 132) — Q1 (31z5 ÷ 9) & Q2 (Snehal's Claim)",
                "sub": "1. If 31z5 is a multiple of 9, find z (two answers).  2. Snehal: (12n+8) + (12m−4) is always a multiple of 8.",
                "diag": "concept_steps", "diag_title": "Q1 & Q2 Step-by-Step",
                "diag_data": {
                    "items": [
                        {"head": "Q1: 31z5 is a Multiple of 9", "body": "Digit sum = 3 + 1 + z + 5 = 9 + z. For 9+z to be ×9, z = 0 (sum 9) or z = 9 (sum 18)!", "col": "#4ade80"},
                        {"head": "Q2: Snehal's Claim", "body": "a = 12n + 8, b = 12m − 4 ⇒ a + b = 12(n + m) + 4 = 12k + 4.", "col": "#38bdf8"},
                        {"head": "Counterexample for Q2", "body": "Take k = 2: 12(2) + 4 = 28, NOT a multiple of 8! (Claim is FALSE).", "col": "#fb7185"},
                    ],
                    "notes": [["Q1: z = 0 or 9 (3105, 3195).  Q2: Snehal's claim is FALSE.", "#fde047"]]
                },
                "rows": [
                    R("Q1", "Q1: Sum of digits of 31z5 = 3 + 1 + z + 5 = 9 + z. Since z is a single digit (0–9), 9 + z lies between 9 and 18. Two multiples of 9 lie here: 9 (z=0) and 18 (z=9). So z = 0 or 9!", "Question 1: Digit sum of 3 1 z 5 is 9 plus z. Since z is between 0 and 9, both 9 and 18 are reachable, giving two answers: z equals 0 or z equals 9."),
                    R("Q2 ALGEBRA", "Q2: Let a = 12n + 8 and b = 12m − 4. Sum: a + b = 12(n + m) + 4 = 12k + 4.", "Question 2: Let the two numbers be 12 n plus 8 and 12 m minus 4. Their sum is 12 times n plus m, plus 4, or 12 k plus 4.", "#38bdf8"),
                    R("Q2 VERDICT", "Test k = 1: 16 (div by 8). Test k = 2: 28 (NOT divisible by 8!). Therefore, Snehal's claim is FALSE.", "For k equals 2, 12 times 2 plus 4 equals 28, which is not divisible by 8. So Snehal's claim is false.", "#fb7185", "#fbbf24"),
                ]
            },
            {
                "mode": "EXERCISE", "badge": "P. 132 FIO Q3–Q4",
                "title": "Figure it Out (p. 132) — Q3 (Sum of ×3) & Q4 (Sreelatha's Conjecture)",
                "sub": "3. When is the sum of two multiples of 3 a multiple of 6?  4. Sreelatha: reversing or shuffling digits of a multiple of 9 stays divisible by 9.",
                "diag": "concept_steps", "diag_title": "Q3 & Q4 Proofs",
                "diag_data": {
                    "items": [
                        {"head": "Q3: 3m + 3n = 3(m + n)", "body": "Multiple of 6 iff (m + n) is EVEN ⇒ both m, n are even OR both m, n are odd!", "col": "#38bdf8"},
                        {"head": "Q3: When NOT a mult of 6?", "body": "When one is even and one is odd (e.g. 6 + 9 = 15, not ×6).", "col": "#fb7185"},
                        {"head": "Q4: Digit Reversal & Shuffles", "body": "Reversing or shuffling digits keeps the digit sum unchanged ⇒ ALWAYS divisible by 9!", "col": "#4ade80"},
                    ],
                    "notes": [["Q3: Same parity of quotients m, n.  Q4: Always TRUE for any shuffle!", "#4ade80"]]
                },
                "rows": [
                    R("Q3", "Q3: Let the multiples of 3 be 3m and 3n. Sum = 3(m + n). This is a multiple of 6 = 3×2 iff (m + n) is even — i.e., m and n are both even (6+12=18) or both odd (3+9=12). If one is even and one odd (6+9=15), it is NOT a multiple of 6!", "Question 3: 3 m plus 3 n equals 3 times m plus n. This is a multiple of 6 when m and n have the same parity, and not when one is even and the other is odd."),
                    R("Q4 (i)&(ii)", "Q4: (i) Reversing digits does not change the sum of the digits, so Sreelatha's conjecture is ALWAYS TRUE! (ii) Any rearrangement (shuffle) of the digits also keeps the digit sum identical, so it remains a multiple of 9.", "Question 4: Reversing or shuffling the digits of a number leaves the sum of its digits unchanged, so any rearrangement of a multiple of 9 is still a multiple of 9!", "#4ade80", "#34d399"),
                ]
            },
            {
                "mode": "EXERCISE", "badge": "P. 132–133 Q5–Q6",
                "title": "Figure it Out (pp. 132–133) — Q5 (48a23b ÷ 18) & Q6 (3p7q8 ÷ 44)",
                "sub": "5. List all pairs (a, b) if 48a23b is a multiple of 18.  6. List all pairs (p, q) if 3p7q8 is divisible by 44.",
                "diag": "concept_steps", "diag_title": "All Valid Digit Pairs",
                "diag_data": {
                    "items": [
                        {"head": "Q5: 48a23b ÷ 18 (2 & 9)", "body": "Even ⇒ b ∈ {0, 2, 4, 6, 8}. Sum = 17 + a + b must be ×9 (18 or 27).", "col": "#38bdf8"},
                        {"head": "Q5 Pairs (a, b)", "body": "(1, 0),  (8, 2),  (6, 4),  (4, 6),  (2, 8) — 5 pairs!", "col": "#4ade80"},
                        {"head": "Q6: 3p7q8 ÷ 44 (4 & 11)", "body": "4 | q8 ⇒ q ∈ {0, 2, 4, 6, 8}.  11 | (8+7+3) − (p+q) = 18 − (p+q).", "col": "#fbbf24"},
                        {"head": "Q6 Pairs (p, q)", "body": "p+q = 7 ⇒ (7, 0), (5, 2), (3, 4), (1, 6) — 4 pairs! (p+q=18 invalid).", "col": "#4ade80"},
                    ],
                    "notes": [["Q5: 5 pairs;  Q6: 4 pairs!", "#fde047"]]
                },
                "rows": [
                    R("Q5", "Q5: Divisible by 18 means divisible by 2 and 9. So b ∈ {0, 2, 4, 6, 8}, and 4+8+a+2+3+b = 17+a+b is a multiple of 9 (18 or 27). Pairs (a, b): (1,0), (8,2), (6,4), (4,6), (2,8).", "Question 5: Divisible by 18 means divisible by 2 and 9. Testing even b values with digit sum 17 plus a plus b as a multiple of 9 gives 5 pairs: 1,0; 8,2; 6,4; 4,6; and 2,8."),
                    R("Q6", "Q6: Divisible by 44 means divisible by 4 and 11 (co-prime!). For 4: q8 is divisible by 4 ⇒ q ∈ {0,2,4,6,8}. For 11: (8+7+3) − (p+q) = 18 − (p+q) is 0 or 11. p+q=18 fails for even q (p≤9), so p+q = 7 ⇒ (7,0), (5,2), (3,4), (1,6).", "Question 6: Divisible by 44 means divisible by 4 and 11. Since q 8 must be divisible by 4, q is even. Using the 11 rule gives p plus q equals 7, yielding 4 pairs: 7,0; 5,2; 3,4; and 1,6.", "#4ade80", "#34d399"),
                ]
            },
            {
                "mode": "EXERCISE", "badge": "P. 133 FIO Q7–Q9",
                "title": "Figure it Out (p. 133) — Q7, Q8 & Q9",
                "sub": "7. 3 consecutive numbers div by 2, 3, 4.  8. Five multiples of 36 between 45,000 & 47,000.  9. 5 consecutive even numbers, middle 5p.",
                "diag": "concept_steps", "diag_title": "Q7, Q8, Q9 Quick Check",
                "diag_data": {
                    "items": [
                        {"head": "Q7: Consecutive ×2, ×3, ×4", "body": "Smallest: 2, 3, 4. Since LCM(2,3,4)=12, repeats every 12: (14,15,16), (26,27,28)...", "col": "#4ade80"},
                        {"head": "Q8: 5 Multiples of 36 (45k–47k)", "body": "45000 ÷ 36 = 1250! So 45000+36k: 45036, 45072, 45108, 45144, 45180!", "col": "#38bdf8"},
                        {"head": "Q9: 5 Consecutive Even (Mid = 5p)", "body": "(5p − 4),  (5p − 2),  5p,  (5p + 2),  (5p + 4)", "col": "#fbbf24"},
                    ],
                    "notes": [["Q8 check: 45000 = 36 × 1250, so add 36 repeatedly!", "#fde047"]]
                },
                "rows": [
                    R("Q7", "Q7: Smallest triple is 2, 3, 4. Since LCM(2, 3, 4) = 12, adding 12 preserves each remainder: next are 14, 15, 16; 26, 27, 28 — repeating every 12!", "Question 7: 2, 3, 4 is the first triple, and because the LCM of 2, 3, and 4 is 12, the pattern repeats every 12, giving 14, 15, 16 and so on."),
                    R("Q8", "Q8: 36 = 4 × 9. Notice 45,000 ends in 00 (÷4) and sum 4+5 = 9 (÷9), so 45,000 is already a multiple of 36! Adding 36 gives: 45,036; 45,072; 45,108; 45,144; 45,180.", "Question 8: 45,000 is divisible by both 4 and 9, so it is a multiple of 36. Adding 36 five times gives 45,036; 45,072; 45,108; 45,144; and 45,180.", "#38bdf8"),
                    R("Q9", "Q9: Consecutive even numbers differ by 2. With middle 5p, the five numbers are: (5p − 4), (5p − 2), 5p, (5p + 2), (5p + 4).", "Question 9: Stepping by 2 on both sides of 5 p gives 5 p minus 4, 5 p minus 2, 5 p, 5 p plus 2, and 5 p plus 4.", "#4ade80", "#34d399"),
                ]
            },
            {
                "mode": "EXERCISE", "badge": "P. 133 FIO Q10–Q11",
                "title": "Figure it Out (p. 133) — Q10 (6-Digit ÷15 & ÷6) & Q11 (Deepak)",
                "sub": "10. 6-digit number divisible by 15 whose reverse is divisible by 6.  11. Deepak: some multiples of 11 doubled aren't multiples of 11.",
                "diag": "concept_steps", "diag_title": "Q10 & Q11 Solutions",
                "diag_data": {
                    "items": [
                        {"head": "Q10: abcdef ÷ 15, fedcba ÷ 6", "body": "f = 5 (if f=0, reverse isn't 6-digit!); a ∈ {2,4,6,8}; digit sum ÷ 3.", "col": "#38bdf8"},
                        {"head": "Q10 Examples", "body": "200025 (rev 520002 ÷ 6),  200055,  200085,  202005.", "col": "#4ade80"},
                        {"head": "Q11: Deepak's Claim", "body": "Let n = 11k ⇒ 2n = 22k = 11(2k), ALWAYS a multiple of 11! (FALSE)", "col": "#fb7185"},
                    ],
                    "notes": [["Q10: 200025 works!  Q11: Deepak's claim is FALSE.", "#fde047"]]
                },
                "rows": [
                    R("Q10", "Q10: Let the 6-digit number be abcdef. Divisible by 15 (3 & 5) ⇒ f = 0 or 5, but f ≠ 0 (else reverse 0edcba is 5-digit!), so f = 5. Reverse is divisible by 6 (2 & 3) ⇒ a is even (2, 4, 6, 8) and sum of digits is divisible by 3. Example: 200025 (sum = 9, reverse 520002 ÷ 6).", "Question 10: The last digit must be 5 so the reverse is still 6 digits, and the first digit must be even so the reverse is divisible by 2, with digit sum divisible by 3. Example: 200025."),
                    R("Q11", "Q11: Deepak's claim is FALSE. Any multiple of 11 has the form n = 11k. Doubling it gives 2n = 22k = 11(2k), which ALWAYS has 11 as a factor!", "Question 11: Deepak's claim is false. Doubling 11 k gives 22 k, which equals 11 times 2 k, so it is always a multiple of 11.", "#4ade80", "#34d399"),
                ]
            },
            {
                "mode": "EXERCISE", "badge": "P. 133 FIO Q12",
                "title": "Figure it Out (p. 133) — Q12 (i)–(iv): Always, Sometimes, or Never?",
                "sub": "Determine whether each statement is Always True, Sometimes True, or Never True, with algebraic proof.",
                "diag": "concept_steps", "diag_title": "Q12 Algebraic Proofs",
                "diag_data": {
                    "items": [
                        {"head": "(i) (Mult of 6) × (Mult of 3) = Mult of 9?", "body": "(6a) × (3b) = 18ab = 9(2ab)  ⇒  ALWAYS TRUE!", "col": "#4ade80"},
                        {"head": "(ii) Sum of 3 consecutive even nos ÷ 6?", "body": "2n + (2n+2) + (2n+4) = 6n + 6 = 6(n+1)  ⇒  ALWAYS TRUE!", "col": "#4ade80"},
                        {"head": "(iii) abcdef ÷ 6 ⇒ badcef ÷ 6?", "body": "Units digit f unchanged (still even!) & digit sum unchanged (still ÷3!) ⇒ ALWAYS TRUE!", "col": "#4ade80"},
                        {"head": "(iv) 8(7b−3) − 4(11b+1) = Mult of 12?", "body": "= 56b − 24 − 44b − 4 = 12b − 28 = 12(b−2) − 4  ⇒  NEVER TRUE!", "col": "#fb7185"},
                    ],
                    "notes": [["(i), (ii), (iii) ALWAYS TRUE;  (iv) NEVER TRUE!", "#fde047"]]
                },
                "rows": [
                    R("(i) & (ii)", "(i) (6a)(3b) = 18ab = 9(2ab) → ALWAYS TRUE. (ii) 2n + (2n+2) + (2n+4) = 6n + 6 = 6(n+1) → ALWAYS TRUE.", "Part 1: 6 a times 3 b equals 9 times 2 a b, always true. Part 2: 3 consecutive even numbers sum to 6 n plus 6, always divisible by 6."),
                    R("(iii)", "(iii) In badcef, the units digit f is unchanged (so still divisible by 2) and the digit sum is unchanged (still divisible by 3). Hence ALWAYS TRUE!", "Part 3: Swapping the first four digits keeps both the units digit and the digit sum unchanged, so badcef is always divisible by 6!", "#38bdf8"),
                    R("(iv)", "(iv) Expand: 8(7b−3) − 4(11b+1) = 56b − 24 − 44b − 4 = 12b − 28 = 12(b−2) − 4. Leaves remainder −4 (or 8) mod 12, so NEVER TRUE!", "Part 4: Expanding gives 12 b minus 28, which is 4 less than a multiple of 12, so it is never true!", "#fb7185", "#fbbf24"),
                ]
            },
            {
                "mode": "EXERCISE", "badge": "P. 133 FIO Q13–Q14",
                "title": "Figure it Out (p. 133) — Q13 (Sum Mod 3) & Q14 (Consecutive Products)",
                "sub": "13. When is the sum of 3 numbers divisible by 3?  14. Product of 2, 3, 4, and 5 consecutive integers.",
                "diag": "concept_steps", "diag_title": "Q13 & Q14 Generalisations",
                "diag_data": {
                    "items": [
                        {"head": "Q13: Remainders Mod 3 (0, 1, 2)", "body": "Sum ÷ 3 iff R₁+R₂+R₃ ∈ {0, 3, 6}: (0,0,0), (1,1,1), (2,2,2), or (0,1,2)!", "col": "#38bdf8"},
                        {"head": "Q14: 2 & 3 Consecutive Integers", "body": "2 in a row: 1 even ⇒ ×2.  3 in a row: ≥1 even & 1 ×3 ⇒ ×6!", "col": "#4ade80"},
                        {"head": "Q14: 4 & 5 Consecutive Integers", "body": "4 in a row: ×2, ×4 (extra 2!), ×3 ⇒ 24!  5 in a row: adds ×5 ⇒ 120!", "col": "#fbbf24"},
                    ],
                    "notes": [["Product of k consecutive integers is ALWAYS divisible by k! = 1×2×...×k!", "#fde047"]]
                },
                "rows": [
                    R("Q13", "Q13: Remainders mod 3 can be 0, 1, or 2. Sum n₁+n₂+n₃ is divisible by 3 iff R₁+R₂+R₃ is 0, 3, or 6 — i.e., all three have the SAME remainder (0,0,0; 1,1,1; 2,2,2) OR all three have DIFFERENT remainders (0, 1, 2)!", "Question 13: The sum of three numbers is divisible by 3 when all three leave the same remainder, or when they leave three different remainders: 0, 1, and 2."),
                    R("Q14 (2 & 3)", "Q14: Among 2 consecutive integers, one is even ⇒ product is ALWAYS ×2. Among 3 consecutive integers, at least one is even and one is ×3 ⇒ product is ALWAYS ×6.", "Question 14: Two consecutive integers include an even number, so their product is a multiple of 2. Three consecutive integers include a multiple of 2 and of 3, so their product is a multiple of 6.", "#38bdf8"),
                    R("Q14 (4 & 5)", "Among 4 consecutive integers, there is a ×4, another even (×2), and a ×3 ⇒ product is ALWAYS a multiple of 24! Among 5 consecutive integers, there is also a ×5 ⇒ ALWAYS a multiple of 120!", "Four consecutive integers always multiply to a multiple of 24, and five consecutive integers always multiply to a multiple of 120!", "#4ade80", "#34d399"),
                ]
            },
            {
                "mode": "EXERCISE", "badge": "P. 133–134 Q15–Q16",
                "title": "Figure it Out (pp. 133–134) — Q15 (Cryptarithms) & Q16 (Venn Diagram)",
                "sub": "15. (i) EF × E = GGG, (ii) WOW × 5 = MEOW.  16. Venn diagram for multiples of 4, 8, and 32.",
                "diag": "venn_mult", "diag_title": "Q16 Answer: Option (iv) — Concentric!",
                "diag_data": {
                    "notes": [["Q15: (i) 37×3 = 111; (ii) 575×5 = 2875.  Q16: Option (iv)!", "#4ade80"]]
                },
                "rows": [
                    R("Q15 (i)", "Q15(i): EF × E = GGG = 111 × G = 3 × 37 × G. Since EF is 2-digit and E is 1-digit, E = 3, EF = 37, GGG = 111 ⇒ E = 3, F = 7, G = 1!", "Question 15 part 1: GGG equals 111 times G, which factors as 3 times 37 times G. Thus 37 times 3 equals 111, giving E equals 3, F equals 7, and G equals 1."),
                    R("Q15 (ii)", "Q15(ii): WOW × 5 = MEOW. Units: W×5 ends in W ⇒ W = 5 (since W≠0). 5O5 × 5 = 2500 + 50×O + 25 = ME O 5. Try O = 7: 575 × 5 = 2875 ⇒ W=5, O=7, M=2, E=8!", "Part 2: W times 5 ends in W, so W equals 5. Testing O gives 575 times 5 equals 2875, so W is 5, O is 7, M is 2, and E is 8.", "#38bdf8"),
                    R("Q16 VENN", "Q16: Every multiple of 32 is also a multiple of 8, and every multiple of 8 is a multiple of 4! So Multiples of 32 ⊂ Multiples of 8 ⊂ Multiples of 4 → Option (iv)!", "Question 16: Every multiple of 32 is a multiple of 8, and every multiple of 8 is a multiple of 4. Therefore Option 4, the nested concentric circles, is correct!", "#4ade80", "#34d399"),
                ]
            },
            {
                "mode": "SUMMARY", "badge": "P. 134–135 END",
                "title": "Chapter 5 Summary & Puzzle Time: Navakankari (Nine Men's Morris)",
                "sub": "Key divisibility theorems + Traditional Indian strategy board game Navakankari (p. 135).",
                "diag": "navakankari", "diag_title": "Navakankari (Sālu Mane Āṭa / Nine Men's Morris)",
                "diag_data": {
                    "notes": [["Goal: Form horizontal/vertical lines of 3 pawns to capture opponent's pawns!", "#fde047"]]
                },
                "rows": [
                    R("DIVISIBILITY", "Summary: (1) If a|b, all multiples of a are divisible by b, and a is divisible by all factors of b. (2) If a|m and a|n, then a|(m+n) and a|(m−n). (3) If a|b and a|c, then a|LCM(b, c).", "Chapter Summary: If a is divisible by b, all multiples of a are divisible by b, and a is divisible by all factors of b. Also, divisibility by b and c implies divisibility by their LCM.", "#38bdf8"),
                    R("SHORTCUTS", "Shortcuts: 3 & 9 use digit sums (digital roots); 11 uses alternating +/− digit sums; algebra + visual dot models prove WHY they always work!", "Divisibility by 3 and 9 uses digit sums, and 11 uses alternating sums — all proven using place-value algebra and visualisations."),
                    R("PUZZLE TIME", "Navakankari (p. 135): 2 players, 9 pawns each on 24 intersections. Place turns → slide to adjacent empty points → form a line of 3 (mill) to remove 1 opponent pawn. Win by reducing opponent to < 3 pawns or blocking all moves!", "Finally, Puzzle Time introduces Navakankari, or Nine Men's Morris: two players place and slide 9 pawns to form lines of 3 and capture opponent pawns. Thank you for watching!", "#4ade80", "#fbbf24"),
                ]
            },
        ]

    else:
        raise ValueError(f"Unknown part_num: {part_num}")


if __name__ == "__main__":
    p = int(sys.argv[1])
    asyncio.run(build_part(p))
