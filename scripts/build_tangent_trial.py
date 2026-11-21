"""
Builds the 1-minute Trial Video (both 16:9 and 9:16) for:
  "If f(x) = x^3 - 3x^2 + 2, then the number of points where the tangent
   to the curve is parallel to the x-axis is:"
Includes:
  - en-IN-PrabhatNeural (-3%) voiceover with trimmed silence
  - Live voice-synced Kalam handwriting (no boxes, formula-first, down-by-down)
  - Real Graph Paper plotting f(x) = x^3 - 3x^2 + 2 & horizontal tangents at (0,2), (2,-2)
  - Circular background-removed presenter loop (addme .mov -> presenter_circle.mov)
"""
import asyncio
import json
import subprocess
import sys
from pathlib import Path

import edge_tts

ROOT = Path(__file__).resolve().parent.parent
VOICE = "en-IN-PrabhatNeural"
RATE = "-3%"

INTRO_VO = (
    "Let's solve this classic curve and tangent question step by step. "
    "We are given f of x equals x cubed minus 3 x squared plus 2, "
    "and we need the number of points where the tangent is parallel to the x-axis."
)

ROWS = [
    ("FORMULA & CONCEPT", "Formula: Slope of tangent m = f'(x)", "First, remember the formula: the slope of a tangent to a curve at any point x is its derivative, f prime of x.", "#fde047"),
    ("", "Parallel to x-axis => m = 0, so f'(x) = 0", "A line parallel to the x-axis is horizontal, so its slope m is zero. That means we must solve f prime of x equals zero.", "#fde047"),
    ("", "Power Rule: d/dx(x^n) = n * x^(n - 1)", "To differentiate, we use the power rule: the derivative of x to the n is n times x to the n minus 1.", "#fde047"),
    ("STEP-BY-STEP SOLUTION", "Step 1: f(x) = x^3 - 3x^2 + 2", "Step 1: write down the given function, f of x equals x cubed minus 3 x squared plus 2.", "#f8fafc"),
    ("", "Step 2: f'(x) = 3x^2 - 6x + 0 = 3x^2 - 6x", "Step 2: differentiate term by term. x cubed gives 3 x squared, minus 3 x squared gives minus 6 x, and the constant 2 becomes 0.", "#f8fafc"),
    ("", "Step 3: Set f'(x) = 0 => 3x^2 - 6x = 0", "Step 3: set the derivative equal to zero, so 3 x squared minus 6 x equals zero.", "#f8fafc"),
    ("", "Step 4: 3x(x - 2) = 0 => x = 0 or x = 2", "Step 4: factor out 3 x, giving 3 x times x minus 2 equals zero. So x equals 0 or x equals 2.", "#f8fafc"),
    ("", "Step 5: x = 0 => f(0) = 2  -> Point (0, 2)", "Step 5: plug x equals 0 back into f of x to get y equals 2, giving our first point, 0 comma 2.", "#38bdf8"),
    ("", "Step 6: x = 2 => f(2) = 8 - 12 + 2 = -2 -> (2, -2)", "Step 6: plug x equals 2 into f of x: 8 minus 12 plus 2 equals minus 2, giving the second point, 2 comma minus 2.", "#38bdf8"),
    ("FINAL ANSWER", "Number of points = 2  [(0, 2) and (2, -2)]", "Therefore, there are 2 points where the tangent is parallel to the x-axis: 0 comma 2 and 2 comma minus 2!", "#4ade80"),
]


def ffprobe_dur(p: Path) -> float:
    out = subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)],
        text=True,
    ).strip()
    return float(out)


async def synth_one(text: str, mp3: Path, wav: Path) -> float:
    if not wav.exists():
        raw = wav.with_suffix(".raw.wav")
        await edge_tts.Communicate(text, VOICE, rate=RATE).save(str(mp3))
        subprocess.run(["ffmpeg", "-y", "-i", str(mp3), "-ar", "48000", "-ac", "1", "-c:a", "pcm_s16le", str(raw)],
                       check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        subprocess.run([
            "ffmpeg", "-y", "-i", str(raw),
            "-af", "silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.04,areverse,silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.06,areverse",
            "-ar", "48000", "-ac", "1", "-c:a", "pcm_s16le", str(wav),
        ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        raw.unlink(missing_ok=True)
    return ffprobe_dur(wav)


def make_story_js_16x9(timings: list, total_dur: float) -> str:
    data = json.dumps({"timings": timings, "total": total_dur}, indent=2)
    return f"""(function () {{
const DATA = {data};
const W = 1280, H = 720;
const clamp = (v, a, b) => Math.max(a, Math.min(b, v));
const easeOut = t => 1 - Math.pow(1 - clamp(t, 0, 1), 3);
const prog = (t, t0, t1) => t1 <= t0 ? (t >= t0 ? 1 : 0) : clamp((t - t0) / (t1 - t0), 0, 1);

const HEADER = "TANGENT PARALLEL TO X-AXIS • STEP-BY-STEP SOLUTION";

function drawTopBar(ctx) {{
    ctx.save();
    ctx.fillStyle = '#040a14';
    ctx.fillRect(0, 0, W, 46);
    ctx.strokeStyle = 'rgba(56, 189, 248, 0.55)';
    ctx.lineWidth = 2;
    ctx.beginPath(); ctx.moveTo(0, 46); ctx.lineTo(W, 46); ctx.stroke();

    ctx.font = '700 13px Inter, sans-serif';
    ctx.fillStyle = '#38bdf8';
    ctx.textBaseline = 'middle';
    ctx.textAlign = 'left';
    ctx.fillText(HEADER, 24, 23);

    const pillW = 92, pillH = 24, pillX = W - 265, pillY = 11;
    ctx.fillStyle = 'rgba(56, 189, 248, 0.16)';
    ctx.strokeStyle = '#38bdf8';
    ctx.lineWidth = 1.4;
    ctx.beginPath(); ctx.roundRect(pillX, pillY, pillW, pillH, 12); ctx.fill(); ctx.stroke();
    ctx.font = '800 11px Inter, sans-serif';
    ctx.fillStyle = '#38bdf8';
    ctx.textAlign = 'center';
    ctx.fillText('EXAMPLE', pillX + pillW / 2, 23.5);

    ctx.textAlign = 'right';
    ctx.font = '700 12px Inter, sans-serif';
    ctx.fillStyle = '#fbbf24';
    ctx.fillText('CALCULUS • DERIVATIVES', W - 24, 23.5);
    ctx.restore();
}}

function drawWatermarks(ctx) {{
    ctx.save();
    ctx.fillStyle = 'rgba(255,255,255,0.04)';
    ctx.font = '800 66px Inter, sans-serif';
    ctx.textAlign = 'center';
    ctx.textBaseline = 'middle';
    ctx.fillText('jhadekartik', W * 0.5, H * 0.52);

    ctx.fillStyle = 'rgba(255,255,255,0.22)';
    ctx.font = '600 13px Inter, sans-serif';
    ctx.textAlign = 'right';
    ctx.textBaseline = 'bottom';
    ctx.fillText('jhadekartik', W - 18, H - 10);
    ctx.restore();
}}

function drawHandwritten(ctx, text, x, y, p, color, size, weight) {{
    if (p <= 0) return;
    ctx.save();
    ctx.font = `${{weight || 600}} ${{size}}px Kalam, cursive`;
    ctx.textBaseline = 'alphabetic';
    ctx.textAlign = 'left';
    const w = ctx.measureText(text).width;
    const drawW = w * clamp(p, 0, 1);
    ctx.beginPath();
    ctx.rect(x - 4, y - size * 1.15, drawW + 8, size * 1.5);
    ctx.clip();
    ctx.fillStyle = color;
    ctx.fillText(text, x, y);
    ctx.restore();

    if (p > 0.01 && p < 0.99) {{
      ctx.save();
      ctx.fillStyle = '#fbbf24';
      ctx.beginPath();
      ctx.arc(x + drawW, y - size * 0.25, 2.2, 0, Math.PI * 2);
      ctx.fill();
      ctx.restore();
    }}
}}

function drawRealGraph(ctx, t) {{
    // Right panel: x=735..1245, y=108..513 (leaves bottom-right clear for circular presenter PiP!)
    const gx = 735, gy = 108, gw = 510, gh = 405;
    const xMin = -1.2, xMax = 3.2, yMin = -3.5, yMax = 3.5;
    const mapX = xv => gx + 54 + ((xv - xMin) / (xMax - xMin)) * (gw - 76);
    const mapY = yv => gy + gh - 38 - ((yv - yMin) / (yMax - yMin)) * (gh - 72);

    ctx.save();
    ctx.fillStyle = '#031322';
    ctx.fillRect(gx, gy, gw, gh);
    ctx.strokeStyle = '#38bdf8';
    ctx.lineWidth = 1.6;
    ctx.strokeRect(gx, gy, gw, gh);

    // Minor grid (0.25 step)
    ctx.strokeStyle = 'rgba(56, 189, 248, 0.12)';
    ctx.lineWidth = 0.6;
    for (let x = -1; x <= 3; x += 0.25) {{
      const px = mapX(x);
      ctx.beginPath(); ctx.moveTo(px, gy + 34); ctx.lineTo(px, gy + gh - 38); ctx.stroke();
    }}
    for (let y = -3; y <= 3; y += 0.5) {{
      const py = mapY(y);
      ctx.beginPath(); ctx.moveTo(gx + 54, py); ctx.lineTo(gx + gw - 22, py); ctx.stroke();
    }}

    // Major grid (1.0 step)
    ctx.strokeStyle = 'rgba(56, 189, 248, 0.28)';
    ctx.lineWidth = 1.0;
    for (let x = -1; x <= 3; x += 1) {{
      const px = mapX(x);
      ctx.beginPath(); ctx.moveTo(px, gy + 34); ctx.lineTo(px, gy + gh - 38); ctx.stroke();
    }}
    for (let y = -3; y <= 3; y += 1) {{
      const py = mapY(y);
      ctx.beginPath(); ctx.moveTo(gx + 54, py); ctx.lineTo(gx + gw - 22, py); ctx.stroke();
    }}

    // Axes (x=0 and y=0)
    const ox = mapX(0), oy = mapY(0);
    ctx.strokeStyle = '#e2e8f0';
    ctx.lineWidth = 2;
    ctx.beginPath(); ctx.moveTo(gx + 54, oy); ctx.lineTo(gx + gw - 16, oy); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(ox, gy + gh - 38); ctx.lineTo(ox, gy + 30); ctx.stroke();

    // Ticks
    ctx.font = '600 11px Inter, sans-serif';
    ctx.fillStyle = '#94a3b8';
    ctx.textAlign = 'center';
    for (let x = -1; x <= 3; x += 1) {{
      ctx.fillText(String(x), mapX(x), oy + 14);
    }}
    ctx.textAlign = 'right';
    for (let y = -3; y <= 3; y += 1) {{
      if (y !== 0) ctx.fillText(String(y), ox - 6, mapY(y) + 4);
    }}

    ctx.font = '700 13px Inter, sans-serif';
    ctx.fillStyle = '#fbbf24';
    ctx.textAlign = 'center';
    ctx.fillText('Graph: f(x) = x^3 - 3x^2 + 2', gx + gw / 2, gy + 20);

    // Animate curve drawing from t=4s to t=14s
    const cp = easeOut(prog(t, 4, 14));
    if (cp > 0) {{
      const steps = Math.floor(120 * cp);
      ctx.strokeStyle = '#34d399';
      ctx.lineWidth = 3;
      ctx.beginPath();
      for (let i = 0; i <= steps; i++) {{
        const xv = -0.9 + (3.8 * i / 120);
        const yv = xv * xv * xv - 3 * xv * xv + 2;
        if (yv < yMin - 0.3 || yv > yMax + 0.3) continue;
        const px = mapX(xv), py = mapY(yv);
        if (i === 0) ctx.moveTo(px, py); else ctx.lineTo(px, py);
      }}
      ctx.stroke();
    }}

    // Horizontal tangent 1 at (0, 2) appears with Step 5
    const t5 = DATA.timings[7].t0;
    const p1 = easeOut(prog(t, t5, t5 + 1.8));
    if (p1 > 0) {{
      const px = mapX(0), py = mapY(2);
      ctx.strokeStyle = '#fbbf24';
      ctx.lineWidth = 2.4;
      ctx.setLineDash([6, 4]);
      ctx.beginPath();
      ctx.moveTo(px - 75 * p1, py);
      ctx.lineTo(px + 75 * p1, py);
      ctx.stroke();
      ctx.setLineDash([]);
      ctx.fillStyle = '#fbbf24';
      ctx.beginPath(); ctx.arc(px, py, 5.5, 0, Math.PI * 2); ctx.fill();
      ctx.font = '700 12px Inter, sans-serif';
      ctx.textAlign = 'left';
      ctx.fillText('(0, 2)  m=0', px + 10, py - 8);
    }}

    // Horizontal tangent 2 at (2, -2) appears with Step 6
    const t6 = DATA.timings[8].t0;
    const p2 = easeOut(prog(t, t6, t6 + 1.8));
    if (p2 > 0) {{
      const px = mapX(2), py = mapY(-2);
      ctx.strokeStyle = '#38bdf8';
      ctx.lineWidth = 2.4;
      ctx.setLineDash([6, 4]);
      ctx.beginPath();
      ctx.moveTo(px - 75 * p2, py);
      ctx.lineTo(px + 75 * p2, py);
      ctx.stroke();
      ctx.setLineDash([]);
      ctx.fillStyle = '#38bdf8';
      ctx.beginPath(); ctx.arc(px, py, 5.5, 0, Math.PI * 2); ctx.fill();
      ctx.font = '700 12px Inter, sans-serif';
      ctx.textAlign = 'left';
      ctx.fillText('(2, -2)  m=0', px + 10, py + 16);
    }}
    ctx.restore();
}}

function drawFrame(ctx, t, vw, vh) {{
    ctx.save();
    ctx.scale((vw || W) / W, (vh || H) / H);
    ctx.fillStyle = '#000000';
    ctx.fillRect(0, 0, W, H);
    drawTopBar(ctx);
    drawWatermarks(ctx);

    // Dashed split divider
    ctx.save();
    ctx.setLineDash([5, 6]);
    ctx.strokeStyle = 'rgba(148, 163, 184, 0.22)';
    ctx.lineWidth = 1.5;
    ctx.beginPath(); ctx.moveTo(714, 60); ctx.lineTo(714, 700); ctx.stroke();
    ctx.restore();

    drawHandwritten(ctx, 'Tangent Parallel to the x-axis', 26, 86, prog(t, 0.1, 2.2), '#fbbf24', 22, 700);
    drawHandwritten(ctx, 'Q: Find points on f(x) = x^3 - 3x^2 + 2 where tangent || x-axis', 26, 114, prog(t, 2.2, 5.2), '#94a3b8', 15, 500);

    let y = 148;
    for (let i = 0; i < DATA.timings.length; i++) {{
      const r = DATA.timings[i];
      if (r.sec) {{
        y += 8;
        if (t >= r.t0 - 0.1) {{
          ctx.save();
          ctx.font = '800 11px Inter, sans-serif';
          ctx.fillStyle = r.sec === 'FINAL ANSWER' ? '#34d399' : (r.sec === 'FORMULA & CONCEPT' ? '#fbbf24' : '#38bdf8');
          ctx.textAlign = 'left';
          ctx.fillText(r.sec, 26, y);
          ctx.restore();
        }}
        y += 26;
      }}
      const dur = Math.max(0.45, (r.t1 - r.t0) * 0.92);
      const p = prog(t, r.t0, r.t0 + dur);
      drawHandwritten(ctx, r.text, 28, y, p, r.color, 19, 600);
      y += 38;
    }}

    drawRealGraph(ctx, t);
    ctx.restore();
}}

window.EDIT = {{
    D: DATA.total,
    SPANS: [[0, DATA.total]],
    draw: drawFrame,
    score: function (k) {{
      if (!k || typeof k.hiss !== 'function') return;
      k.hiss(0.0, {{ color: 'pink', dur: 0.2, filter: 'bandpass', ff: [[0, 360], [0.1, 1100], [0.2, 420]], q: 1.0, gain: 0.08, a: 0.03, soft: true }});
    }}
}};
}})();
"""


def make_story_js_9x16(timings: list, total_dur: float) -> str:
    data = json.dumps({"timings": timings, "total": total_dur}, indent=2)
    return f"""(function () {{
const DATA = {data};
const W = 720, H = 1280;
const clamp = (v, a, b) => Math.max(a, Math.min(b, v));
const easeOut = t => 1 - Math.pow(1 - clamp(t, 0, 1), 3);
const prog = (t, t0, t1) => t1 <= t0 ? (t >= t0 ? 1 : 0) : clamp((t - t0) / (t1 - t0), 0, 1);

function drawTopBar(ctx) {{
    ctx.save();
    ctx.fillStyle = '#040a14';
    ctx.fillRect(0, 0, W, 56);
    ctx.strokeStyle = 'rgba(56, 189, 248, 0.55)';
    ctx.lineWidth = 2;
    ctx.beginPath(); ctx.moveTo(0, 56); ctx.lineTo(W, 56); ctx.stroke();

    ctx.font = '700 15px Inter, sans-serif';
    ctx.fillStyle = '#38bdf8';
    ctx.textBaseline = 'middle';
    ctx.textAlign = 'left';
    ctx.fillText('TANGENT PARALLEL TO X-AXIS', 22, 28);

    const pillW = 98, pillH = 26, pillX = W - 120, pillY = 15;
    ctx.fillStyle = 'rgba(56, 189, 248, 0.16)';
    ctx.strokeStyle = '#38bdf8';
    ctx.lineWidth = 1.4;
    ctx.beginPath(); ctx.roundRect(pillX, pillY, pillW, pillH, 13); ctx.fill(); ctx.stroke();
    ctx.font = '800 12px Inter, sans-serif';
    ctx.fillStyle = '#38bdf8';
    ctx.textAlign = 'center';
    ctx.fillText('EXAMPLE', pillX + pillW / 2, 28.5);
    ctx.restore();
}}

function drawWatermarks(ctx) {{
    ctx.save();
    ctx.fillStyle = 'rgba(255,255,255,0.04)';
    ctx.font = '800 58px Inter, sans-serif';
    ctx.textAlign = 'center';
    ctx.textBaseline = 'middle';
    ctx.fillText('jhadekartik', W * 0.5, H * 0.5);

    ctx.fillStyle = 'rgba(255,255,255,0.22)';
    ctx.font = '600 14px Inter, sans-serif';
    ctx.textAlign = 'left';
    ctx.textBaseline = 'bottom';
    ctx.fillText('jhadekartik', 22, H - 14);
    ctx.restore();
}}

function drawHandwritten(ctx, text, x, y, p, color, size, weight) {{
    if (p <= 0) return;
    ctx.save();
    ctx.font = `${{weight || 600}} ${{size}}px Kalam, cursive`;
    ctx.textBaseline = 'alphabetic';
    ctx.textAlign = 'left';
    const w = ctx.measureText(text).width;
    const drawW = w * clamp(p, 0, 1);
    ctx.beginPath();
    ctx.rect(x - 4, y - size * 1.15, drawW + 8, size * 1.5);
    ctx.clip();
    ctx.fillStyle = color;
    ctx.fillText(text, x, y);
    ctx.restore();

    if (p > 0.01 && p < 0.99) {{
      ctx.save();
      ctx.fillStyle = '#fbbf24';
      ctx.beginPath();
      ctx.arc(x + drawW, y - size * 0.25, 2.4, 0, Math.PI * 2);
      ctx.fill();
      ctx.restore();
    }}
}}

function drawRealGraph(ctx, t) {{
    // Bottom-left panel leaving bottom-right clear for presenter circle
    const gx = 28, gy = 785, gw = 465, gh = 420;
    const xMin = -1.2, xMax = 3.2, yMin = -3.5, yMax = 3.5;
    const mapX = xv => gx + 48 + ((xv - xMin) / (xMax - xMin)) * (gw - 70);
    const mapY = yv => gy + gh - 36 - ((yv - yMin) / (yMax - yMin)) * (gh - 70);

    ctx.save();
    ctx.fillStyle = '#031322';
    ctx.fillRect(gx, gy, gw, gh);
    ctx.strokeStyle = '#38bdf8';
    ctx.lineWidth = 1.6;
    ctx.strokeRect(gx, gy, gw, gh);

    ctx.strokeStyle = 'rgba(56, 189, 248, 0.12)';
    ctx.lineWidth = 0.6;
    for (let x = -1; x <= 3; x += 0.25) {{
      const px = mapX(x);
      ctx.beginPath(); ctx.moveTo(px, gy + 32); ctx.lineTo(px, gy + gh - 36); ctx.stroke();
    }}
    for (let y = -3; y <= 3; y += 0.5) {{
      const py = mapY(y);
      ctx.beginPath(); ctx.moveTo(gx + 48, py); ctx.lineTo(gx + gw - 22, py); ctx.stroke();
    }}

    ctx.strokeStyle = 'rgba(56, 189, 248, 0.28)';
    ctx.lineWidth = 1.0;
    for (let x = -1; x <= 3; x += 1) {{
      const px = mapX(x);
      ctx.beginPath(); ctx.moveTo(px, gy + 32); ctx.lineTo(px, gy + gh - 36); ctx.stroke();
    }}
    for (let y = -3; y <= 3; y += 1) {{
      const py = mapY(y);
      ctx.beginPath(); ctx.moveTo(gx + 48, py); ctx.lineTo(gx + gw - 22, py); ctx.stroke();
    }}

    const ox = mapX(0), oy = mapY(0);
    ctx.strokeStyle = '#e2e8f0';
    ctx.lineWidth = 2;
    ctx.beginPath(); ctx.moveTo(gx + 48, oy); ctx.lineTo(gx + gw - 16, oy); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(ox, gy + gh - 36); ctx.lineTo(ox, gy + 28); ctx.stroke();

    ctx.font = '600 11px Inter, sans-serif';
    ctx.fillStyle = '#94a3b8';
    ctx.textAlign = 'center';
    for (let x = -1; x <= 3; x += 1) ctx.fillText(String(x), mapX(x), oy + 14);
    ctx.textAlign = 'right';
    for (let y = -3; y <= 3; y += 1) if (y !== 0) ctx.fillText(String(y), ox - 6, mapY(y) + 4);

    ctx.font = '700 13px Inter, sans-serif';
    ctx.fillStyle = '#fbbf24';
    ctx.textAlign = 'center';
    ctx.fillText('f(x) = x^3 - 3x^2 + 2', gx + gw / 2, gy + 20);

    const cp = easeOut(prog(t, 4, 14));
    if (cp > 0) {{
      const steps = Math.floor(120 * cp);
      ctx.strokeStyle = '#34d399';
      ctx.lineWidth = 3;
      ctx.beginPath();
      for (let i = 0; i <= steps; i++) {{
        const xv = -0.9 + (3.8 * i / 120);
        const yv = xv * xv * xv - 3 * xv * xv + 2;
        if (yv < yMin - 0.3 || yv > yMax + 0.3) continue;
        const px = mapX(xv), py = mapY(yv);
        if (i === 0) ctx.moveTo(px, py); else ctx.lineTo(px, py);
      }}
      ctx.stroke();
    }}

    const t5 = DATA.timings[7].t0;
    const p1 = easeOut(prog(t, t5, t5 + 1.8));
    if (p1 > 0) {{
      const px = mapX(0), py = mapY(2);
      ctx.strokeStyle = '#fbbf24';
      ctx.lineWidth = 2.4;
      ctx.setLineDash([6, 4]);
      ctx.beginPath(); ctx.moveTo(px - 65 * p1, py); ctx.lineTo(px + 65 * p1, py); ctx.stroke();
      ctx.setLineDash([]);
      ctx.fillStyle = '#fbbf24';
      ctx.beginPath(); ctx.arc(px, py, 5.5, 0, Math.PI * 2); ctx.fill();
      ctx.font = '700 12px Inter, sans-serif';
      ctx.textAlign = 'left';
      ctx.fillText('(0, 2) m=0', px + 10, py - 8);
    }}

    const t6 = DATA.timings[8].t0;
    const p2 = easeOut(prog(t, t6, t6 + 1.8));
    if (p2 > 0) {{
      const px = mapX(2), py = mapY(-2);
      ctx.strokeStyle = '#38bdf8';
      ctx.lineWidth = 2.4;
      ctx.setLineDash([6, 4]);
      ctx.beginPath(); ctx.moveTo(px - 65 * p2, py); ctx.lineTo(px + 65 * p2, py); ctx.stroke();
      ctx.setLineDash([]);
      ctx.fillStyle = '#38bdf8';
      ctx.beginPath(); ctx.arc(px, py, 5.5, 0, Math.PI * 2); ctx.fill();
      ctx.font = '700 12px Inter, sans-serif';
      ctx.textAlign = 'left';
      ctx.fillText('(2, -2) m=0', px + 10, py + 16);
    }}
    ctx.restore();
}}

function drawFrame(ctx, t, vw, vh) {{
    ctx.save();
    ctx.scale((vw || W) / W, (vh || H) / H);
    ctx.fillStyle = '#000000';
    ctx.fillRect(0, 0, W, H);
    drawTopBar(ctx);
    drawWatermarks(ctx);

    drawHandwritten(ctx, 'Tangent Parallel to the x-axis', 24, 98, prog(t, 0.1, 2.2), '#fbbf24', 26, 700);
    drawHandwritten(ctx, 'Q: f(x) = x^3 - 3x^2 + 2  |  Find points where tangent || x-axis', 24, 132, prog(t, 2.2, 5.2), '#94a3b8', 17, 500);

    let y = 175;
    for (let i = 0; i < DATA.timings.length; i++) {{
      const r = DATA.timings[i];
      if (r.sec) {{
        y += 10;
        if (t >= r.t0 - 0.1) {{
          ctx.save();
          ctx.font = '800 13px Inter, sans-serif';
          ctx.fillStyle = r.sec === 'FINAL ANSWER' ? '#34d399' : (r.sec === 'FORMULA & CONCEPT' ? '#fbbf24' : '#38bdf8');
          ctx.textAlign = 'left';
          ctx.fillText(r.sec, 24, y);
          ctx.restore();
        }}
        y += 30;
      }}
      const dur = Math.max(0.45, (r.t1 - r.t0) * 0.92);
      const p = prog(t, r.t0, r.t0 + dur);
      drawHandwritten(ctx, r.text, 26, y, p, r.color, 21, 600);
      y += 42;
    }}

    drawRealGraph(ctx, t);
    ctx.restore();
}}

window.EDIT = {{
    D: DATA.total,
    SPANS: [[0, DATA.total]],
    draw: drawFrame,
    score: function (k) {{
      if (!k || typeof k.hiss !== 'function') return;
      k.hiss(0.0, {{ color: 'pink', dur: 0.2, filter: 'bandpass', ff: [[0, 360], [0.1, 1100], [0.2, 420]], q: 1.0, gain: 0.08, a: 0.03, soft: true }});
    }}
}};
}})();
"""


async def main():
    base_dir = ROOT / "videos" / "tangent_trial_shared"
    aud = base_dir / "audio"
    aud.mkdir(parents=True, exist_ok=True)

    clips = []
    d_intro = await synth_one(INTRO_VO, aud / "intro.mp3", aud / "intro.wav")
    clips.append(aud / "intro.wav")
    t = d_intro + 0.35

    timings = []
    for i, (sec, text, vo, color) in enumerate(ROWS):
        mp3 = aud / f"r{i:02d}.mp3"
        wav = aud / f"r{i:02d}.wav"
        d = await synth_one(vo, mp3, wav)
        clips.append(wav)
        timings.append({"sec": sec, "text": text, "color": color, "t0": round(t, 3), "t1": round(t + d, 3)})
        t += d + 0.25

    total_dur = round(t + 1.2, 2)

    # Concatenate WAVs with small silences matching t0/t1
    concat_wav = base_dir / "voiceover.wav"
    # Build filter_complex adelay or simple concat with silence padding
    sil_035 = aud / "sil_035.wav"
    sil_025 = aud / "sil_025.wav"
    sil_120 = aud / "sil_120.wav"
    subprocess.run(["ffmpeg", "-y", "-f", "lavfi", "-i", "anullsrc=r=48000:cl=mono", "-t", "0.35", "-c:a", "pcm_s16le", str(sil_035)], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    subprocess.run(["ffmpeg", "-y", "-f", "lavfi", "-i", "anullsrc=r=48000:cl=mono", "-t", "0.25", "-c:a", "pcm_s16le", str(sil_025)], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    subprocess.run(["ffmpeg", "-y", "-f", "lavfi", "-i", "anullsrc=r=48000:cl=mono", "-t", "1.20", "-c:a", "pcm_s16le", str(sil_120)], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    list_txt = aud / "concat.txt"
    with open(list_txt, "w") as f:
        f.write(f"file '{aud / 'intro.wav'}'\n")
        f.write(f"file '{sil_035}'\n")
        for i in range(len(ROWS)):
            f.write(f"file '{aud / f'r{i:02d}.wav'}'\n")
            f.write(f"file '{sil_025}'\n")
        f.write(f"file '{sil_120}'\n")
    subprocess.run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(list_txt), "-c:a", "pcm_s16le", str(concat_wav)], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    actual_dur = round(ffprobe_dur(concat_wav), 2)

    for mode, w, h, fn in [
        ("16x9", 1920, 1080, make_story_js_16x9),
        ("9x16", 1080, 1920, make_story_js_9x16),
    ]:
        work = ROOT / "videos" / f"tangent_trial_{mode}"
        work.mkdir(parents=True, exist_ok=True)
        cut = work / "cut.mp4"
        subprocess.run([
            "ffmpeg", "-y",
            "-f", "lavfi", "-i", f"color=c=black:s={w}x{h}:r=30:d={actual_dur}",
            "-i", str(concat_wav),
            "-c:v", "libopenh264", "-pix_fmt", "yuv420p",
            "-c:a", "aac", "-b:a", "192k",
            "-shortest", str(cut),
        ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

        (work / "edit.json").write_text(json.dumps({
            "input": str(cut),
            "output": str(work / "final.mp4"),
            "source": {"path": str(cut), "duration_seconds": actual_dur, "has_video": True, "has_audio": True, "audio_rate": 48000},
            "fps": 30,
            "silence_cut": False,
            "style": "chalk-talk",
            "captions": False,
            "cut_seconds": actual_dur,
            "width": w,
            "height": h,
            "story": str(work / "story.js"),
            "captions_mode": "none",
            "voiceGain": 1.0,
            "sfxGain": 0.45,
            "music": {"file": None},
        }, indent=2))
        (work / "story.js").write_text(fn(timings, actual_dur))
        print(f"Built {work} -> {actual_dur}s ({w}x{h})")


if __name__ == "__main__":
    asyncio.run(main())
