#!/usr/bin/env python3
"""
Builds 10 vertical 9:16 Shorts (1080x1920, 30fps) for Class 8 Maths Part 1 (Chapters 1-7),
using en-IN-PrabhatNeural (-3%) + ffmpeg silenceremove + live voice-synced Kalam handwriting
+ 10 unique custom 3D/vector visual illustrations on a pure #000000 black board (zero card boxes).
"""
import asyncio
import json
import subprocess
from pathlib import Path

import edge_tts

ROOT = Path(__file__).resolve().parent.parent
OUT_ROOT = ROOT / "videos" / "maths8_10shorts"
VOICE = "en-IN-PrabhatNeural"
RATE = "-3%"

SHORTS = [
    {
        "slug": "ch01_s1_hardy_ramanujan_1729",
        "pill": "CONCEPT", "badge": "Ch 1 • A Square & A Cube",
        "title": "Why 1729 Is a Magic Number!",
        "sub": "Hardy–Ramanujan Taxicab Number in 30s",
        "diag": "taxicab_1729",
        "diag_title": "1³ + 12³ = 1729 = 9³ + 10³",
        "rows": [
            {"tag": "STORY", "col": "#38bdf8", "text": "Hardy visited Ramanujan in taxi #1729 and called it dull!", "speak": "Professor Hardy visited Ramanujan in taxi number 1729 and called it a dull number."},
            {"tag": "GENIUS", "col": "#fde047", "text": "Ramanujan replied: 1729 is the SMALLEST sum of 2 cubes in 2 ways!", "speak": "Ramanujan instantly replied, 1729 is the smallest number expressible as the sum of two cubes in two different ways!"},
            {"tag": "WAY 1", "col": "#f8fafc", "text": "1³ + 12³ = 1 + 1728 = 1729", "speak": "First way: 1 cube plus 12 cube equals 1 plus 1728, which is 1729."},
            {"tag": "WAY 2", "col": "#4ade80", "text": "9³ + 10³ = 729 + 1000 = 1729!", "speak": "Second way: 9 cube plus 10 cube equals 729 plus 1000, also 1729!"},
        ],
        "caption": "Why 1729 Is Ramanujan's Magic Taxicab Number! 🚕🧊 1³+12³ = 9³+10³ #Class8Maths #Ramanujan #1729 #MathsShorts #Shorts",
    },
    {
        "slug": "ch01_s2_perfect_cube_trick",
        "pill": "EXAM HACK", "badge": "Ch 1 • Cube Roots",
        "title": "Instant Cube Root Trick!",
        "sub": "Find ∛3375 & ∛17576 in 5 seconds",
        "diag": "cube_triplets",
        "diag_title": "Prime Triplets & Last-Digit Map",
        "rows": [
            {"tag": "RULE", "col": "#38bdf8", "text": "Group prime factors in TRIPLETS (groups of 3)!", "speak": "To find a cube root by prime factorisation, group identical prime factors in triplets."},
            {"tag": "EXAMPLE", "col": "#f8fafc", "text": "3375 = (3 × 3 × 3) × (5 × 5 × 5) = 3³ × 5³", "speak": "For 3375, the prime factors form one triplet of 3 and one triplet of 5."},
            {"tag": "ANSWER", "col": "#fde047", "text": "Take 1 from each triplet: ∛3375 = 3 × 5 = 15!", "speak": "Take one number from each triplet: 3 times 5 gives 15!"},
            {"tag": "SHORTCUT", "col": "#4ade80", "text": "Last digit 6 → ends in 6! (∛17576: 2³<17<3³ → 26)", "speak": "Quick check: 17576 ends in 6, and 17 lies between 2 cube and 3 cube, so cube root is 26!"},
        ],
        "caption": "Find Any Perfect Cube Root in 5 Seconds! 🧊⚡ Class 8 Maths Ch 1 Trick #Class8Maths #CubeRoot #MathsTricks #Shorts",
    },
    {
        "slug": "ch02_s1_paper_fold_moon",
        "pill": "CONCEPT", "badge": "Ch 2 • Power Play",
        "title": "Fold Paper 42 Times → Moon!",
        "sub": "The Mind-Blowing Power of 2ⁿ",
        "diag": "paper_moon",
        "diag_title": "Thickness Doubles Every Fold: 0.1 mm × 2ⁿ",
        "rows": [
            {"tag": "START", "col": "#38bdf8", "text": "1 sheet of paper = 0.1 mm thick.", "speak": "Start with one normal sheet of paper, just 0.1 millimetre thick."},
            {"tag": "FOLD", "col": "#f8fafc", "text": "10 folds: 2¹⁰ × 0.1 mm ≈ 10 cm. 20 folds ≈ 105 m!", "speak": "Fold it 10 times and it is 10 centimetres. At 20 folds, it is taller than a 30-storey building!"},
            {"tag": "42 FOLDS", "col": "#fde047", "text": "2⁴² × 0.1 mm ≈ 4,39,804 km!", "speak": "At 42 folds, 2 to the power 42 times 0.1 millimetres is nearly 4 lakh 40 thousand kilometres!"},
            {"tag": "FACT", "col": "#4ade80", "text": "Moon distance = 3,84,400 km — You REACH THE MOON!", "speak": "Since the Moon is 3 lakh 84 thousand kilometres away, 42 folds reach the Moon!"},
        ],
        "caption": "Fold Paper 42 Times and Reach the Moon! 🌕📄 Exponential Growth 2⁴² #Class8Maths #PowerPlay #Exponents #Shorts",
    },
    {
        "slug": "ch02_s2_exponent_laws",
        "pill": "FORMULA", "badge": "Ch 2 • Laws of Exponents",
        "title": "5 Golden Exponent Laws!",
        "sub": "Never Confuse Powers Again",
        "diag": "exponent_ladder",
        "diag_title": "Power Ladder: +1 (×a) and -1 (÷a)",
        "rows": [
            {"tag": "MULTIPLY", "col": "#38bdf8", "text": "aᵐ × aⁿ = aᵐ⁺ⁿ   (Same base → ADD powers)", "speak": "Rule 1: When multiplying with the same base, add the powers."},
            {"tag": "DIVIDE", "col": "#f8fafc", "text": "aᵐ ÷ aⁿ = aᵐ⁻ⁿ   (Same base → SUBTRACT powers)", "speak": "Rule 2: When dividing with the same base, subtract the powers."},
            {"tag": "POWER", "col": "#fde047", "text": "(aᵐ)ⁿ = aᵐˣⁿ   and   a⁰ = 1 (for a ≠ 0)", "speak": "Rule 3: Power of a power multiplies, and anything non-zero to the power 0 is 1."},
            {"tag": "NEGATIVE", "col": "#4ade80", "text": "a⁻ⁿ = 1 / aⁿ   ⇒   2⁻³ = 1 / 2³ = 1/8!", "speak": "Rule 4: Negative power means reciprocal, so 2 power minus 3 is 1 by 8!"},
        ],
        "caption": "All 5 Exponent Laws in 30 Seconds! ⚡📘 Class 8 Maths Ch 2 Power Play #Class8Maths #Exponents #MathsFormulas #Shorts",
    },
    {
        "slug": "ch03_s1_babylonian_base60",
        "pill": "CONCEPT", "badge": "Ch 3 • A Story of Numbers",
        "title": "Why 1 Minute = 60 Seconds?",
        "sub": "The 4,000-Year-Old Babylonian Secret!",
        "diag": "base60_clock",
        "diag_title": "12 Finger Knuckles × 5 Fingers = 60!",
        "rows": [
            {"tag": "QUESTION", "col": "#38bdf8", "text": "We count in 10s, so why 60 s/min and 360° in a circle?", "speak": "We count in tens, so why does a minute have 60 seconds and a circle have 360 degrees?"},
            {"tag": "HISTORY", "col": "#f8fafc", "text": "Ancient Babylonians (2000 BCE) used Base-60!", "speak": "4000 years ago, the Babylonians used a Base-60 number system."},
            {"tag": "WHY 60?", "col": "#fde047", "text": "60 divides cleanly by 2, 3, 4, 5, 6, 10, 12, 15, 20, 30!", "speak": "60 is amazing because it divides cleanly by 2, 3, 4, 5, 6, 10, 12, and more!"},
            {"tag": "FINGERS", "col": "#4ade80", "text": "Thumb counts 12 knuckles × 5 fingers = 60!", "speak": "And you can count to 60 on your hands: 12 finger bones times 5 fingers equals 60!"},
        ],
        "caption": "Why 1 Minute Has 60 Seconds & Not 100! ⏳🏛️ Babylonian Base-60 Explained #Class8Maths #HistoryOfMaths #Base60 #Shorts",
    },
    {
        "slug": "ch04_s1_exterior_angles_360",
        "pill": "THEOREM", "badge": "Ch 4 • Quadrilaterals",
        "title": "Exterior Angles ALWAYS = 360°!",
        "sub": "Triangle, Pentagon, or 100-gon — Always 360°!",
        "diag": "walk_polygon",
        "diag_title": "1 Full Walk Around Any Polygon = 360° Turn",
        "rows": [
            {"tag": "SURPRISE", "col": "#38bdf8", "text": "Interior angle sum changes (180°, 360°, 540°...),", "speak": "Interior angle sum grows as a polygon gets more sides: 180, 360, 540 degrees."},
            {"tag": "BUT...", "col": "#fde047", "text": "Sum of EXTERIOR angles of ANY polygon = 360°!", "speak": "But the sum of exterior angles of any convex polygon is always 360 degrees!"},
            {"tag": "WHY?", "col": "#f8fafc", "text": "Walk around the boundary: you make 1 full turn = 360°!", "speak": "Imagine walking all the way around the shape. Each corner turns an exterior angle, and returning to the start makes one full 360 degree turn!"},
            {"tag": "REGULAR", "col": "#4ade80", "text": "Each exterior angle of regular n-gon = 360° / n!", "speak": "So for any regular n-sided polygon, each exterior angle is simply 360 divided by n!"},
        ],
        "caption": "Why Exterior Angles of ANY Polygon Always Sum to 360°! 🔄📐 #Class8Maths #Quadrilaterals #PolygonAngles #Shorts",
    },
    {
        "slug": "ch04_s2_quad_hierarchy",
        "pill": "EXAM HACK", "badge": "Ch 4 • Quadrilaterals",
        "title": "Square vs Rhombus vs Rectangle",
        "sub": "Diagonal Secret for 100% MCQ Accuracy!",
        "diag": "quad_diagonals",
        "diag_title": "Diagonal Rules: Bisect, Equal, 90°",
        "rows": [
            {"tag": "PARALLELOGRAM", "col": "#38bdf8", "text": "Diagonals BISECT each other.", "speak": "In every parallelogram, diagonals bisect each other."},
            {"tag": "RECTANGLE", "col": "#f8fafc", "text": "Diagonals are EQUAL + bisect each other.", "speak": "In a rectangle, diagonals are equal and bisect each other."},
            {"tag": "RHOMBUS", "col": "#fde047", "text": "Diagonals bisect at 90° (perpendicular)!", "speak": "In a rhombus, diagonals bisect each other at 90 degrees."},
            {"tag": "SQUARE", "col": "#4ade80", "text": "ALL THREE: Equal + Bisect + 90°!", "speak": "And a square is the super-shape: diagonals are equal, bisect each other, and meet at 90 degrees!"},
        ],
        "caption": "Square vs Rhombus vs Rectangle Diagonal Trick! 🔷✅ Never Miss Class 8 MCQs #Class8Maths #Quadrilaterals #Geometry #Shorts",
    },
    {
        "slug": "ch05_s1_1089_magic_trick",
        "pill": "CONCEPT", "badge": "Ch 5 • Number Play",
        "title": "The 1089 Magic Number Trick!",
        "sub": "Try ANY 3-Digit Number — Always Gives 1089!",
        "diag": "magic_1089",
        "diag_title": "732 − 237 = 495  →  495 + 594 = 1089!",
        "rows": [
            {"tag": "STEP 1", "col": "#38bdf8", "text": "Pick a 3-digit number (first > last): e.g. 732.", "speak": "Pick any 3-digit number where the first digit is bigger than the last, like 732."},
            {"tag": "STEP 2", "col": "#f8fafc", "text": "Reverse & Subtract: 732 − 237 = 495.", "speak": "Reverse it to 237 and subtract: 732 minus 237 equals 495."},
            {"tag": "STEP 3", "col": "#fde047", "text": "Reverse 495 → 594, then ADD: 495 + 594 = 1089!", "speak": "Now reverse 495 to 594 and add them: 495 plus 594 is always 1089!"},
            {"tag": "ALGEBRA", "col": "#4ade80", "text": "(100a+10b+c)−(100c+10b+a) = 99(a−c) → always 1089!", "speak": "Why? Because 99 times a minus c gives a multiple of 99 whose digits always reverse-add to 1089!"},
        ],
        "caption": "The 1089 Magic Math Trick Explained with Algebra! 🎩🔢 #Class8Maths #NumberPlay #MathMagic #Shorts",
    },
    {
        "slug": "ch06_s1_3d_identity_square",
        "pill": "CONCEPT", "badge": "Ch 6 • Identities",
        "title": "Why (a + b)² ≠ a² + b² !",
        "sub": "Visual Area Proof You Will NEVER Forget",
        "diag": "identity_area",
        "diag_title": "4 Tiles of (a + b) × (a + b)",
        "rows": [
            {"tag": "MISTAKE", "col": "#f87171", "text": "Common error: writing (a + b)² = a² + b²  ✗", "speak": "Stop! Never write a plus b whole squared equals a squared plus b squared!"},
            {"tag": "GEOMETRY", "col": "#38bdf8", "text": "Draw a square of side (a + b). Split into 4 pieces:", "speak": "Draw a square of side a plus b and slice it into 4 pieces."},
            {"tag": "PIECES", "col": "#fde047", "text": "1 big square (a²) + 1 small (b²) + TWO rectangles (ab + ab)!", "speak": "You get one a squared, one b squared, plus two extra a b rectangles!"},
            {"tag": "IDENTITY", "col": "#4ade80", "text": "(a + b)² = a² + 2ab + b²  (Never drop 2ab!)", "speak": "That is why a plus b whole squared equals a squared plus 2 a b plus b squared!"},
        ],
        "caption": "Why (a+b)² Is NOT a²+b²! 🟥🟦 Visual Proof of the 2ab Term #Class8Maths #Algebra #Identities #Shorts",
    },
    {
        "slug": "ch07_s1_gold_water_trairasika",
        "pill": "CONCEPT", "badge": "Ch 7 • Proportional Reasoning",
        "title": "1 L Gold = 19.3 kg vs Aryabhata!",
        "sub": "Ratio + Trairasika (Rule of 3) in 30s",
        "diag": "gold_trairasika",
        "diag_title": "1 L Gold (19.3 kg) : 1 L Water (1 kg) = 193 : 10",
        "rows": [
            {"tag": "COMPARE", "col": "#38bdf8", "text": "Equal 1 Litre volume: Gold = 19.3 kg, Water = 1 kg!", "speak": "Take equal 1 Litre cubes of gold and water: gold weighs 19.3 kg while water weighs just 1 kg!"},
            {"tag": "RATIO", "col": "#fde047", "text": "Ratio = 19.3 : 1 = 193 : 10 (Gold is 19.3× denser!)", "speak": "Their mass ratio is 193 to 10, so gold is 19.3 times heavier for the same volume."},
            {"tag": "TRAIRASIKA", "col": "#f8fafc", "text": "Aryabhata's Rule of 3: If a : b :: c : d, then a×d = b×c!", "speak": "And remember Aryabhata's Rule of Three: if a is to b as c is to d, cross multiply a d equals b c!"},
            {"tag": "EXAMPLE", "col": "#4ade80", "text": "120 students need 15 kg rice ⇒ 80 need (15×80)/120 = 10 kg!", "speak": "So if 120 students need 15 kg rice, 80 students need 15 times 80 divided by 120, which is 10 kg!"},
        ],
        "caption": "1 Litre Gold vs Water + Aryabhata's Rule of 3! 🥇💧 Class 8 Maths Ch 7 #Class8Maths #ProportionalReasoning #Trairasika #Shorts",
    },
]


async def tts_and_trim(text: str, mp3_path: Path, wav_path: Path) -> float:
    if not mp3_path.exists() or mp3_path.stat().st_size < 500:
        for attempt in range(4):
            try:
                comm = edge_tts.Communicate(text, VOICE, rate=RATE)
                await comm.save(str(mp3_path))
                break
            except Exception as e:
                if attempt == 3:
                    raise
                await asyncio.sleep(1.5 * (attempt + 1))
    subprocess.run(
        [
            "ffmpeg", "-y", "-i", str(mp3_path),
            "-af", "silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.04:stop_periods=-1:stop_duration=0.18:stop_threshold=-45dB",
            "-ar", "48000", "-ac", "1", str(wav_path),
        ],
        check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )
    out = subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(wav_path)],
        text=True,
    ).strip()
    return float(out)


async def gen_audio_and_timings(s: dict):
    sdir = OUT_ROOT / s["slug"]
    aud = sdir / "audio"
    aud.mkdir(parents=True, exist_ok=True)
    wavs = []
    timings = []
    t_cur = 0.25

    intro_wav = aud / "00_intro.wav"
    intro_dur = await tts_and_trim(s["title"], aud / "00_intro.mp3", intro_wav)
    wavs.append((t_cur, intro_wav))
    t_cur += intro_dur + 0.18

    for i, r in enumerate(s["rows"], 1):
        w = aud / f"{i:02d}_row.wav"
        d = await tts_and_trim(r["speak"], aud / f"{i:02d}_row.mp3", w)
        t0 = t_cur
        t1 = t_cur + d
        timings.append({"t0": round(t0, 3), "t1": round(t1, 3), "tag": r["tag"], "col": r["col"], "text": r["text"]})
        wavs.append((t0, w))
        t_cur = t1 + 0.22

    total_dur = max(t_cur + 0.65, 18.0)
    voice_wav = sdir / "voice.wav"
    inputs = []
    filters = []
    labels = []
    for idx, (ts, w) in enumerate(wavs):
        inputs.extend(["-i", str(w)])
        ms = int(round(ts * 1000))
        filters.append(f"[{idx}:a]adelay={ms}|{ms}[a{idx}]")
        labels.append(f"[a{idx}]")
    f_str = ";".join(filters) + f";{''.join(labels)}amix=inputs={len(wavs)}:normalize=0,apad=whole_dur={total_dur:.3f}[aout]"
    subprocess.run(
        ["ffmpeg", "-y", *inputs, "-filter_complex", f_str, "-map", "[aout]", "-ar", "48000", "-ac", "2", str(voice_wav)],
        check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )
    return voice_wav, timings, total_dur


JS_DIAGS = r"""
function drawShortDiag(ctx, kind, dTitle, t, TOTAL_DUR) {
  const rx = 28, ry = 768, rw = 664, rh = 440;
  const prog = clamp(t / Math.max(4, TOTAL_DUR * 0.72), 0, 1);

  ctx.save();
  ctx.fillStyle = '#38bdf8';
  ctx.font = '700 17px Inter, sans-serif';
  ctx.textAlign = 'center'; ctx.textBaseline = 'top';
  ctx.fillText(dTitle, rx + rw / 2, ry + 6);
  ctx.restore();

  const cx = rx + rw / 2, cy = ry + 235;
  ctx.save();

  if (kind === 'taxicab_1729') {
    const drawCube = (x, y, s, c1, c2, c3, lbl) => {
      const dh = s * 0.42;
      ctx.fillStyle = c1; ctx.beginPath(); ctx.moveTo(x, y-s-dh); ctx.lineTo(x+s, y-s); ctx.lineTo(x, y-s+dh); ctx.lineTo(x-s, y-s); ctx.closePath(); ctx.fill();
      ctx.fillStyle = c2; ctx.beginPath(); ctx.moveTo(x-s, y-s); ctx.lineTo(x, y-s+dh); ctx.lineTo(x, y+dh); ctx.lineTo(x-s, y); ctx.closePath(); ctx.fill();
      ctx.fillStyle = c3; ctx.beginPath(); ctx.moveTo(x, y-s+dh); ctx.lineTo(x+s, y-s); ctx.lineTo(x+s, y); ctx.lineTo(x, y+dh); ctx.closePath(); ctx.fill();
      ctx.fillStyle = '#f8fafc'; ctx.font = '700 16px Inter, sans-serif'; ctx.textAlign = 'center';
      ctx.fillText(lbl, x, y + dh + 18);
    };
    ctx.globalAlpha = easeOut(clamp(prog * 1.5, 0, 1));
    drawCube(cx - 210, cy + 15, 22, '#38bdf8', '#0284c7', '#075985', '1³ = 1');
    drawCube(cx - 85, cy + 45, 58, '#38bdf8', '#0284c7', '#075985', '12³ = 1728');
    ctx.fillStyle = '#fde047'; ctx.font = '700 28px Kalam, cursive'; ctx.textAlign = 'center';
    ctx.fillText('+', cx - 155, cy);
    ctx.fillText('= 1729 =', cx + 10, cy);
    ctx.globalAlpha = easeOut(clamp((prog - 0.35) * 1.6, 0, 1));
    drawCube(cx + 105, cy + 35, 44, '#34d399', '#059669', '#065f46', '9³ = 729');
    drawCube(cx + 225, cy + 40, 50, '#fbbf24', '#d97706', '#92400e', '10³ = 1000');
  } else if (kind === 'cube_triplets') {
    const groups = [['3', '#38bdf8', cx - 140], ['5', '#fbbf24', cx + 140]];
    groups.forEach((g, gi) => {
      const p = clamp(prog * 1.5 - gi * 0.25, 0, 1);
      if (p <= 0) return;
      ctx.globalAlpha = p;
      for (let k = 0; k < 3; k++) {
        const bx = g[2] + (k - 1) * 56, by = cy - 40;
        ctx.fillStyle = g[1]; ctx.fillRect(bx - 22, by - 22, 44, 44);
        ctx.fillStyle = '#000000'; ctx.font = '700 22px Inter, sans-serif'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
        ctx.fillText(g[0], bx, by);
      }
      ctx.strokeStyle = g[1]; ctx.lineWidth = 3;
      ctx.beginPath(); ctx.moveTo(g[2], cy - 10); ctx.lineTo(g[2], cy + 55); ctx.stroke();
      ctx.fillStyle = g[1]; ctx.font = '700 26px Kalam, cursive';
      ctx.fillText('Pick 1 → ' + g[0], g[2], cy + 82);
    });
    ctx.globalAlpha = clamp((prog - 0.6) * 2, 0, 1);
    ctx.fillStyle = '#4ade80'; ctx.font = '700 26px Inter, sans-serif'; ctx.textAlign = 'center';
    ctx.fillText('∛3375 = 3 × 5 = 15', cx, cy + 145);
  } else if (kind === 'paper_moon') {
    const bars = [['10 folds', 24, '#38bdf8', '10 cm'], ['20 folds', 72, '#34d399', '105 m'], ['30 folds', 140, '#fbbf24', '107 km'], ['42 folds', 230, '#f472b6', '4,39,804 km!']];
    bars.forEach((b, i) => {
      const p = easeOut(clamp(prog * 1.5 - i * 0.16, 0, 1));
      if (p <= 0) return;
      const bx = rx + 95 + i * 135, bw = 64, bh = b[1] * p, by = ry + 345 - bh;
      ctx.fillStyle = b[2]; ctx.fillRect(bx, by, bw, bh);
      ctx.fillStyle = '#f8fafc'; ctx.font = '700 14px Inter, sans-serif'; ctx.textAlign = 'center';
      ctx.fillText(b[0], bx + bw / 2, ry + 365);
      ctx.fillStyle = b[2]; ctx.fillText(b[3], bx + bw / 2, by - 16);
    });
    // Moon circle
    ctx.globalAlpha = clamp((prog - 0.5) * 2, 0, 1);
    ctx.fillStyle = '#fde047'; ctx.beginPath(); ctx.arc(rx + 530, ry + 95, 28, 0, Math.PI * 2); ctx.fill();
    ctx.fillStyle = '#000000'; ctx.font = '700 12px Inter, sans-serif'; ctx.textAlign = 'center'; ctx.fillText('MOON', rx + 530, ry + 99);
  } else if (kind === 'exponent_ladder') {
    const steps = [['2³ = 8', '#38bdf8'], ['2² = 4', '#38bdf8'], ['2¹ = 2', '#34d399'], ['2⁰ = 1', '#fde047'], ['2⁻¹ = ½', '#fbbf24'], ['2⁻² = ¼', '#f472b6'], ['2⁻³ = ⅛', '#f87171']];
    steps.forEach((s, i) => {
      const p = clamp(prog * 1.6 - i * 0.1, 0, 1);
      if (p <= 0) return;
      ctx.globalAlpha = p;
      const yy = ry + 62 + i * 48;
      ctx.fillStyle = s[1]; ctx.font = '700 24px Kalam, cursive'; ctx.textAlign = 'center';
      ctx.fillText(s[0], cx, yy);
      if (i < steps.length - 1) {
        ctx.fillStyle = '#94a3b8'; ctx.font = '700 13px Inter, sans-serif';
        ctx.fillText('÷ 2 ↓', cx + 125, yy + 22);
      }
    });
  } else if (kind === 'base60_clock') {
    const r = 135;
    ctx.strokeStyle = '#fbbf24'; ctx.lineWidth = 4;
    ctx.beginPath(); ctx.arc(cx, cy, r, 0, Math.PI * 2 * easeOut(clamp(prog * 1.4, 0, 1))); ctx.stroke();
    for (let k = 0; k < 12; k++) {
      const a = k * (Math.PI / 6) - Math.PI / 2;
      ctx.fillStyle = k % 3 === 0 ? '#38bdf8' : '#e2e8f0';
      ctx.beginPath(); ctx.arc(cx + Math.cos(a) * (r - 18), cy + Math.sin(a) * (r - 18), 5, 0, Math.PI * 2); ctx.fill();
    }
    ctx.fillStyle = '#fde047'; ctx.font = '700 28px Kalam, cursive'; ctx.textAlign = 'center';
    ctx.fillText('60 s = 1 min', cx, cy - 10);
    ctx.fillStyle = '#34d399'; ctx.font = '700 20px Inter, sans-serif';
    ctx.fillText('360° Circle', cx, cy + 28);
  } else if (kind === 'walk_polygon') {
    const pts = [[cx-130, cy+85], [cx+110, cy+95], [cx+165, cy-45], [cx-15, cy-115], [cx-155, cy-25]];
    const n = pts.length;
    ctx.strokeStyle = '#38bdf8'; ctx.lineWidth = 4;
    ctx.beginPath();
    pts.forEach((p, i) => { if (i === 0) ctx.moveTo(p[0], p[1]); else ctx.lineTo(p[0], p[1]); });
    ctx.closePath(); ctx.stroke();
    for (let i = 0; i < n; i++) {
      const a = pts[i], b = pts[(i + 1) % n];
      const dx = b[0] - a[0], dy = b[1] - a[1], len = Math.hypot(dx, dy);
      const ex = b[0] + (dx / len) * 48, ey = b[1] + (dy / len) * 48;
      ctx.strokeStyle = '#fbbf24'; ctx.setLineDash([4, 4]); ctx.lineWidth = 2;
      ctx.beginPath(); ctx.moveTo(b[0], b[1]); ctx.lineTo(ex, ey); ctx.stroke();
      ctx.setLineDash([]);
    }
    ctx.fillStyle = '#4ade80'; ctx.font = '700 22px Inter, sans-serif'; ctx.textAlign = 'center';
    ctx.fillText('Sum of Exterior Turns = 360°', cx, cy + 150);
  } else if (kind === 'quad_diagonals') {
    const shapes = [
      [cx - 170, cy - 15, 'Rectangle', 'Equal + Bisect', '#38bdf8', false],
      [cx, cy - 15, 'Rhombus', 'Bisect at 90°', '#fbbf24', true],
      [cx + 170, cy - 15, 'Square', 'Equal + 90°!', '#4ade80', true],
    ];
    shapes.forEach((s, i) => {
      const p = clamp(prog * 1.5 - i * 0.2, 0, 1);
      if (p <= 0) return;
      ctx.globalAlpha = p;
      const x = s[0], y = s[1];
      ctx.strokeStyle = s[4]; ctx.lineWidth = 3;
      if (i === 0) ctx.strokeRect(x - 62, y - 40, 124, 80);
      else if (i === 1) {
        ctx.beginPath(); ctx.moveTo(x, y-55); ctx.lineTo(x+55, y); ctx.lineTo(x, y+55); ctx.lineTo(x-55, y); ctx.closePath(); ctx.stroke();
      } else ctx.strokeRect(x - 48, y - 48, 96, 96);
      ctx.strokeStyle = '#e2e8f0'; ctx.setLineDash([4, 3]); ctx.lineWidth = 2;
      if (i === 1) {
        ctx.beginPath(); ctx.moveTo(x, y-55); ctx.lineTo(x, y+55); ctx.moveTo(x-55, y); ctx.lineTo(x+55, y); ctx.stroke();
      } else {
        const w = i === 0 ? 62 : 48, h = i === 0 ? 40 : 48;
        ctx.beginPath(); ctx.moveTo(x-w, y-h); ctx.lineTo(x+w, y+h); ctx.moveTo(x+w, y-h); ctx.lineTo(x-w, y+h); ctx.stroke();
      }
      ctx.setLineDash([]);
      ctx.fillStyle = s[4]; ctx.font = '700 16px Inter, sans-serif'; ctx.textAlign = 'center';
      ctx.fillText(s[2], x, y + 78);
      ctx.fillStyle = '#cbd5e1'; ctx.font = '700 13px Inter, sans-serif';
      ctx.fillText(s[3], x, y + 100);
    });
  } else if (kind === 'magic_1089') {
    const lines = [
      ['732 − 237', '= 495', '#38bdf8'],
      ['495 + 594', '= 1089!', '#fde047'],
      ['99 × (a − c)', 'Always 1089!', '#4ade80'],
    ];
    lines.forEach((l, i) => {
      const p = clamp(prog * 1.5 - i * 0.25, 0, 1);
      if (p <= 0) return;
      ctx.globalAlpha = p;
      const yy = ry + 115 + i * 95;
      ctx.fillStyle = l[2]; ctx.font = '700 32px Kalam, cursive'; ctx.textAlign = 'center';
      ctx.fillText(l[0] + '  ' + l[1], cx, yy);
    });
  } else if (kind === 'identity_area') {
    const x0 = cx - 135, y0 = ry + 75, a = 175, b = 95;
    const p = easeOut(clamp(prog * 1.4, 0, 1));
    ctx.globalAlpha = p;
    ctx.fillStyle = 'rgba(56,189,248,0.35)'; ctx.fillRect(x0, y0, a, a);
    ctx.fillStyle = 'rgba(251,191,36,0.35)'; ctx.fillRect(x0 + a, y0, b, a);
    ctx.fillStyle = 'rgba(251,191,36,0.35)'; ctx.fillRect(x0, y0 + a, a, b);
    ctx.fillStyle = 'rgba(52,211,153,0.45)'; ctx.fillRect(x0 + a, y0 + a, b, b);
    ctx.strokeStyle = '#f8fafc'; ctx.lineWidth = 2; ctx.strokeRect(x0, y0, a + b, a + b);
    ctx.beginPath(); ctx.moveTo(x0+a, y0); ctx.lineTo(x0+a, y0+a+b); ctx.moveTo(x0, y0+a); ctx.lineTo(x0+a+b, y0+a); ctx.stroke();
    ctx.fillStyle = '#f8fafc'; ctx.font = '700 24px Kalam, cursive'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
    ctx.fillText('a²', x0 + a/2, y0 + a/2);
    ctx.fillText('ab', x0 + a + b/2, y0 + a/2);
    ctx.fillText('ab', x0 + a/2, y0 + a + b/2);
    ctx.fillText('b²', x0 + a + b/2, y0 + a + b/2);
  } else if (kind === 'gold_trairasika') {
    const drawCube = (x, y, s, c1, c2, c3, l1, l2) => {
      const dh = s * 0.42;
      ctx.fillStyle = c1; ctx.beginPath(); ctx.moveTo(x, y-s-dh); ctx.lineTo(x+s, y-s); ctx.lineTo(x, y-s+dh); ctx.lineTo(x-s, y-s); ctx.closePath(); ctx.fill();
      ctx.fillStyle = c2; ctx.beginPath(); ctx.moveTo(x-s, y-s); ctx.lineTo(x, y-s+dh); ctx.lineTo(x, y+dh); ctx.lineTo(x-s, y); ctx.closePath(); ctx.fill();
      ctx.fillStyle = c3; ctx.beginPath(); ctx.moveTo(x, y-s+dh); ctx.lineTo(x+s, y-s); ctx.lineTo(x+s, y); ctx.lineTo(x, y+dh); ctx.closePath(); ctx.fill();
      ctx.fillStyle = '#f8fafc'; ctx.font = '700 17px Inter, sans-serif'; ctx.textAlign = 'center';
      ctx.fillText(l1, x, y + dh + 22);
      ctx.fillStyle = c1; ctx.fillText(l2, x, y + dh + 46);
    };
    ctx.globalAlpha = easeOut(clamp(prog * 1.4, 0, 1));
    drawCube(cx - 140, cy - 10, 56, '#fbbf24', '#d97706', '#92400e', '1 L Gold', '19.3 kg');
    drawCube(cx + 140, cy - 10, 56, '#38bdf8', '#0284c7', '#075985', '1 L Water', '1.0 kg');
    ctx.fillStyle = '#fde047'; ctx.font = '700 20px Inter, sans-serif'; ctx.textAlign = 'center';
    ctx.fillText('Trairasika: a : b :: c : d  ⇒  a×d = b×c', cx, cy + 125);
  }
  ctx.restore();
}
"""


def make_story_js(s: dict, timings: list, dur: float) -> str:
    rows_json = json.dumps(timings, ensure_ascii=False)
    pill_col = {"CONCEPT": "#10b981", "EXAM HACK": "#f59e0b", "FORMULA": "#38bdf8", "THEOREM": "#a855f7"}.get(s["pill"], "#10b981")
    return f"""(function () {{
  const W = 720, H = 1280;
  if (typeof document !== 'undefined') {{
    const stg = document.getElementById('stage');
    if (stg) {{
      stg.width = W;
      stg.height = H;
      if (stg.parentElement) stg.parentElement.style.aspectRatio = '9 / 16';
    }}
  }}
  const TOTAL_DUR = {dur:.3f};
  const ROWS = {rows_json};
  const TITLE = {json.dumps(s['title'])};
  const SUB = {json.dumps(s['sub'])};
  const PILL = {json.dumps(s['pill'])};
  const PILL_COL = {json.dumps(pill_col)};
  const BADGE = {json.dumps(s['badge'])};
  const DIAG = {json.dumps(s['diag'])};
  const D_TITLE = {json.dumps(s['diag_title'])};

  function clamp(v, a, b) {{ return v < a ? a : (v > b ? b : v); }}
  function easeOut(x) {{ x = clamp(x, 0, 1); return 1 - Math.pow(1 - x, 3); }}

  function wrapLines(ctx, text, maxW) {{
    const words = text.split(' ');
    const lines = [];
    let cur = '';
    for (const w of words) {{
      const test = cur ? cur + ' ' + w : w;
      if (ctx.measureText(test).width > maxW && cur) {{
        lines.push(cur);
        cur = w;
      }} else {{
        cur = test;
      }}
    }}
    if (cur) lines.push(cur);
    return lines;
  }}

  {JS_DIAGS}

  function renderFrame(ctx, t) {{
    ctx.fillStyle = '#000000';
    ctx.fillRect(0, 0, W, H);

    // Top bar (0..54)
    ctx.fillStyle = '#050811';
    ctx.fillRect(0, 0, W, 54);
    ctx.strokeStyle = 'rgba(56,189,248,0.28)';
    ctx.lineWidth = 1;
    ctx.beginPath(); ctx.moveTo(0, 54); ctx.lineTo(W, 54); ctx.stroke();

    ctx.fillStyle = '#e2e8f0';
    ctx.font = '700 14px Inter, sans-serif';
    ctx.textAlign = 'left'; ctx.textBaseline = 'middle';
    ctx.fillText('CLASS 8 MATHS • ' + BADGE.toUpperCase(), 24, 27);

    // Mode Pill
    ctx.font = '800 13px Inter, sans-serif';
    const pw = ctx.measureText(PILL).width + 24;
    ctx.fillStyle = PILL_COL;
    ctx.beginPath();
    ctx.roundRect(W - pw - 22, 13, pw, 28, 6);
    ctx.fill();
    ctx.fillStyle = '#000000';
    ctx.textAlign = 'center';
    ctx.fillText(PILL, W - pw / 2 - 22, 27);

    // Subtle horizontal centered watermark
    ctx.save();
    ctx.fillStyle = 'rgba(255,255,255,0.04)';
    ctx.font = '800 54px Inter, sans-serif';
    ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
    ctx.fillText('jhadekartik', W / 2, H / 2);
    ctx.restore();

    // Title + Subtitle
    ctx.fillStyle = '#fbbf24';
    ctx.font = '700 28px Kalam, cursive';
    ctx.textAlign = 'left'; ctx.textBaseline = 'top';
    ctx.fillText(TITLE, 28, 72);

    ctx.fillStyle = '#94a3b8';
    ctx.font = '700 17px Kalam, cursive';
    ctx.fillText(SUB, 28, 112);

    // Steps (live synced writing)
    let y = 158;
    const maxW = W - 130;
    for (const r of ROWS) {{
      if (t < r.t0) break;
      const dur = Math.max(0.45, (r.t1 - r.t0) * 0.92);
      const frac = clamp((t - r.t0) / dur, 0, 1);

      ctx.font = '800 13px Inter, sans-serif';
      ctx.fillStyle = '#38bdf8';
      ctx.textAlign = 'left'; ctx.textBaseline = 'top';
      ctx.fillText(r.tag, 28, y + 6);

      ctx.font = '700 23px Kalam, cursive';
      const lines = wrapLines(ctx, r.text, maxW);
      const totalChars = lines.join('').length;
      let charsLeft = Math.floor(totalChars * frac);
      let dotX = null, dotY = null;

      ctx.fillStyle = r.col;
      for (let li = 0; li < lines.length; li++) {{
        const ln = lines[li];
        const show = ln.slice(0, Math.max(0, charsLeft));
        if (show.length > 0) {{
          ctx.fillText(show, 108, y + li * 34);
          if (frac < 1 && charsLeft <= ln.length) {{
            dotX = 108 + ctx.measureText(show).width + 3;
            dotY = y + li * 34 + 14;
          }}
        }}
        charsLeft -= ln.length;
      }}
      if (dotX !== null) {{
        ctx.fillStyle = '#fbbf24';
        ctx.beginPath(); ctx.arc(dotX, dotY, 2.4, 0, Math.PI * 2); ctx.fill();
      }}
      y += lines.length * 34 + 22;
    }}

    // Divider + Custom Visual Illustration (bottom half y=745..1220)
    ctx.strokeStyle = 'rgba(148,163,184,0.22)';
    ctx.setLineDash([6, 6]);
    ctx.beginPath(); ctx.moveTo(28, 745); ctx.lineTo(W - 28, 745); ctx.stroke();
    ctx.setLineDash([]);

    drawShortDiag(ctx, DIAG, D_TITLE, t, TOTAL_DUR);

    // Bottom-right watermark
    ctx.fillStyle = 'rgba(255,255,255,0.22)';
    ctx.font = '700 14px Inter, sans-serif';
    ctx.textAlign = 'right'; ctx.textBaseline = 'bottom';
    ctx.fillText('jhadekartik', W - 24, H - 16);
  }}

  window.EDIT = {{
    D: TOTAL_DUR,
    SPANS: [[0, TOTAL_DUR]],
    draw: renderFrame,
    score: function () {{ return 0; }}
  }};
}})();
"""


async def build_all():
    OUT_ROOT.mkdir(parents=True, exist_ok=True)
    for idx, s in enumerate(SHORTS, 1):
        sdir = OUT_ROOT / s["slug"]
        wav, timings, dur = await gen_audio_and_timings(s)
        cut_mp4 = sdir / "cut.mp4"
        if not cut_mp4.exists() or cut_mp4.stat().st_size < 10000:
            subprocess.run(
                [
                    "ffmpeg", "-y",
                    "-f", "lavfi", "-i", f"color=c=black:s=1080x1920:r=30:d={dur:.3f}",
                    "-i", str(wav),
                    "-c:v", "libopenh264", "-pix_fmt", "yuv420p",
                    "-c:a", "aac", "-b:a", "192k", "-shortest",
                    str(cut_mp4),
                ],
                check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
            )
        (sdir / "story.js").write_text(make_story_js(s, timings, dur), encoding="utf-8")
        rel = f"videos/maths8_10shorts/{s['slug']}"
        edit_json = {
            "input": f"{rel}/cut.mp4",
            "output": f"{rel}/final.mp4",
            "source": {"path": f"{rel}/cut.mp4", "duration_seconds": round(dur, 3), "has_video": True, "has_audio": True, "audio_rate": 48000},
            "fps": 30, "silence_cut": False, "style": "chalk-talk", "captions": False,
            "cut_seconds": round(dur, 3), "width": 1080, "height": 1920,
        }
        (sdir / "edit.json").write_text(json.dumps(edit_json, indent=2), encoding="utf-8")
        print(f"[{idx:02d}/10] Built {s['slug']} ({dur:.2f}s)", flush=True)


if __name__ == "__main__":
    asyncio.run(build_all())
