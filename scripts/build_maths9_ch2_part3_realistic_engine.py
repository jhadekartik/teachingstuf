#!/usr/bin/env python3
"""
Builds the REAL GRAPH PAPER visual engine (matching the Class 10 Ch 3 Polynomials
template) for Class 9 Maths Ch 2 Part 3:
  videos/maths9_ch2_part3_exercises_16x9/maths9_ch2_engine.js
Without touching Part 1 or Part 2.
"""
import os

ENGINE_JS = r"""
window.MATHS9_CH2_ENGINE = (function () {
  function clamp(v, lo, hi) { return Math.max(lo, Math.min(hi, v)); }
  function easeOut(x) { const c = clamp(x, 0, 1); return 1 - Math.pow(1 - c, 3); }

  function drawConstrainedText(ctx, text, x, y, maxW, font, size, color, align) {
    ctx.save();
    ctx.font = font.includes('px') ? font : (font.replace(/^(\d+\s+)?/, m => (m || '') + size + 'px '));
    // Normalize font string cleanly
    let fStr = font;
    if (!/\d+px/.test(fStr)) {
      const m = fStr.match(/^(\d{3})\s+(.*)$/);
      if (m) fStr = `${m[1]} ${size}px ${m[2]}`;
      else fStr = `${size}px ${fStr}`;
    }
    ctx.font = fStr;
    ctx.fillStyle = color || '#ffffff';
    ctx.textAlign = align || 'left';
    ctx.textBaseline = 'middle';
    const w = ctx.measureText(text).width;
    if (maxW && w > maxW) {
      const sc = maxW / w;
      const newSize = Math.max(10, Math.floor(size * sc));
      ctx.font = fStr.replace(/\d+px/, newSize + 'px');
    }
    ctx.fillText(text, x, y);
    ctx.restore();
  }

  // Exact REAL GRAPH PAPER grid (fine 1mm-style subgrid + 1cm cyan grid + X-X', Y-Y' axes + ticks)
  function drawRealisticGraphPaper(ctx, gx, gy, gw, gh, xRange, yRange, opts) {
    opts = opts || {};
    ctx.save();
    ctx.fillStyle = '#041226';
    ctx.fillRect(gx, gy, gw, gh);

    // Minor 10px Grid Lines
    ctx.strokeStyle = 'rgba(14, 165, 233, 0.14)';
    ctx.lineWidth = 0.8;
    for (let x = gx; x <= gx + gw; x += 10) {
      ctx.beginPath(); ctx.moveTo(x, gy); ctx.lineTo(x, gy + gh); ctx.stroke();
    }
    for (let y = gy; y <= gy + gh; y += 10) {
      ctx.beginPath(); ctx.moveTo(gx, y); ctx.lineTo(gx + gw, y); ctx.stroke();
    }

    // Major 30px Grid Lines
    ctx.strokeStyle = 'rgba(14, 165, 233, 0.40)';
    ctx.lineWidth = 1.4;
    for (let x = gx; x <= gx + gw; x += 30) {
      ctx.beginPath(); ctx.moveTo(x, gy); ctx.lineTo(x, gy + gh); ctx.stroke();
    }
    for (let y = gy; y <= gy + gh; y += 30) {
      ctx.beginPath(); ctx.moveTo(gx, y); ctx.lineTo(gx + gw, y); ctx.stroke();
    }

    // Outer Cyan Graph Paper Border
    ctx.strokeStyle = '#38bdf8';
    ctx.lineWidth = 2.5;
    ctx.strokeRect(gx, gy, gw, gh);

    const scaleX = gw / (xRange[1] - xRange[0]);
    const scaleY = gh / (yRange[1] - yRange[0]);
    const originX = gx - xRange[0] * scaleX;
    const originY = gy + yRange[1] * scaleY;

    // Axes (drawn if within box, else along left/bottom edge)
    const axY = clamp(originY, gy + 18, gy + gh - 18);
    const axX = clamp(originX, gx + 18, gx + gw - 18);

    ctx.strokeStyle = '#ffffff';
    ctx.lineWidth = 2.2;
    ctx.beginPath(); ctx.moveTo(gx, axY); ctx.lineTo(gx + gw, axY); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(axX, gy); ctx.lineTo(axX, gy + gh); ctx.stroke();

    // Axis Labels
    ctx.font = '700 14px "Inter", sans-serif';
    ctx.fillStyle = '#ffffff';
    ctx.textAlign = 'left';  ctx.fillText(opts.xNegLabel || "X'", gx + 8, axY - 10);
    ctx.textAlign = 'right'; ctx.fillText(opts.xPosLabel || "X", gx + gw - 8, axY - 10);
    ctx.textAlign = 'center';
    ctx.fillText(opts.yPosLabel || "Y", axX + 15, gy + 16);
    ctx.fillText(opts.yNegLabel || "Y'", axX + 15, gy + gh - 8);
    if (xRange[0] <= 0 && xRange[1] >= 0 && yRange[0] <= 0 && yRange[1] >= 0) {
      ctx.fillText("O", axX - 12, axY + 15);
    }

    // Tick Marks
    const stepX = opts.stepX || Math.max(1, Math.round((xRange[1] - xRange[0]) / 8));
    const stepY = opts.stepY || Math.max(1, Math.round((yRange[1] - yRange[0]) / 8));
    ctx.font = '600 11px "Inter", monospace';
    ctx.fillStyle = '#94a3b8';
    ctx.strokeStyle = '#ffffff';
    ctx.lineWidth = 1.4;
    for (let xv = Math.ceil(xRange[0]); xv <= xRange[1]; xv += stepX) {
      if (xv === 0 && xRange[0] <= 0 && xRange[1] >= 0) continue;
      const px = gx + (xv - xRange[0]) * scaleX;
      if (px >= gx + 20 && px <= gx + gw - 20) {
        ctx.beginPath(); ctx.moveTo(px, axY - 4); ctx.lineTo(px, axY + 4); ctx.stroke();
        ctx.textAlign = 'center';
        ctx.fillText(String(xv), px, axY + 15);
      }
    }
    for (let yv = Math.ceil(yRange[0]); yv <= yRange[1]; yv += stepY) {
      if (yv === 0 && yRange[0] <= 0 && yRange[1] >= 0) continue;
      const py = gy + (yRange[1] - yv) * scaleY;
      if (py >= gy + 18 && py <= gy + gh - 18) {
        ctx.beginPath(); ctx.moveTo(axX - 4, py); ctx.lineTo(axX + 4, py); ctx.stroke();
        ctx.textAlign = 'right';
        ctx.fillText(String(yv), axX - 8, py + 4);
      }
    }
    ctx.restore();

    return {
      toScreenX: (v) => gx + (v - xRange[0]) * scaleX,
      toScreenY: (v) => gy + (yRange[1] - v) * scaleY,
    };
  }

  // Pulsing highlight ring + clean boxed callout
  function drawTargetBox(ctx, sx, sy, label, time, color, offsetDx, offsetDy) {
    ctx.save();
    const pulse = 1 + 0.14 * Math.sin(time * 6);
    ctx.strokeStyle = color || '#facc15';
    ctx.lineWidth = 2.4;
    ctx.beginPath(); ctx.arc(sx, sy, 9.5 * pulse, 0, Math.PI * 2); ctx.stroke();
    ctx.fillStyle = color || '#facc15';
    ctx.beginPath(); ctx.arc(sx, sy, 4.5, 0, Math.PI * 2); ctx.fill();

    const bx = sx + (offsetDx || 0);
    const by = sy + (offsetDy !== undefined ? offsetDy : -32);
    ctx.font = '700 12.5px "Kalam", cursive';
    const bw = Math.max(92, ctx.measureText(label).width + 18);
    ctx.fillStyle = 'rgba(15, 23, 42, 0.94)';
    ctx.fillRect(bx - bw / 2, by - 12, bw, 24);
    ctx.strokeStyle = color || '#facc15';
    ctx.lineWidth = 1.4;
    ctx.strokeRect(bx - bw / 2, by - 12, bw, 24);
    ctx.fillStyle = color || '#facc15';
    ctx.textAlign = 'center';
    ctx.textBaseline = 'middle';
    ctx.fillText(label, bx, by);
    ctx.restore();
  }

  function drawLineSeg(ctx, coords, x1, y1, x2, y2, color, prog, width) {
    const p = easeOut(clamp(prog, 0, 1));
    if (p <= 0.01) return;
    const sx1 = coords.toScreenX(x1), sy1 = coords.toScreenY(y1);
    const sx2 = coords.toScreenX(x2), sy2 = coords.toScreenY(y2);
    const ex = sx1 + (sx2 - sx1) * p;
    const ey = sy1 + (sy2 - sy1) * p;
    ctx.save();
    ctx.strokeStyle = color;
    ctx.lineWidth = width || 3;
    ctx.beginPath(); ctx.moveTo(sx1, sy1); ctx.lineTo(ex, ey); ctx.stroke();
    ctx.restore();
  }

  function drawDot(ctx, coords, x, y, lbl, dx, dy, col) {
    const sx = coords.toScreenX(x), sy = coords.toScreenY(y);
    ctx.save();
    ctx.fillStyle = col || '#ffffff';
    ctx.beginPath(); ctx.arc(sx, sy, 4.5, 0, Math.PI * 2); ctx.fill();
    if (lbl) {
      ctx.font = '700 12px "Inter", sans-serif';
      ctx.fillStyle = col || '#ffffff';
      ctx.textAlign = (dx || 8) < 0 ? 'right' : 'left';
      ctx.fillText(lbl, sx + (dx || 8), sy + (dy || -8));
    }
    ctx.restore();
  }

  // Top Table Card matching Table 3.1 screenshot
  function drawTableCard(ctx, x, y, w, h, title, cols) {
    ctx.save();
    ctx.fillStyle = 'rgba(56, 189, 248, 0.08)';
    ctx.fillRect(x, y, w, h);
    ctx.strokeStyle = '#38bdf8';
    ctx.lineWidth = 1.5;
    ctx.strokeRect(x, y, w, h);
    drawConstrainedText(ctx, title, x + 12, y + 17, w - 24, '700 "Cabin Sketch", cursive', 16, '#facc15');
    const colW = (w - 20) / cols.length;
    cols.forEach((c, idx) => {
      const cx = x + 12 + idx * colW;
      drawConstrainedText(ctx, c[0], cx, y + 42, colW - 8, '600 "Kalam", cursive', 13.5, c[2] || '#e2e8f0');
      drawConstrainedText(ctx, c[1], cx, y + 63, colW - 8, '700 "Kalam", cursive', 14, c[3] || '#38bdf8');
    });
    ctx.restore();
  }

  function drawCardFrame(ctx, rx, ry, rw, rh, title, subtitle, footer) {
    ctx.fillStyle = 'rgba(255, 255, 255, 0.03)';
    ctx.fillRect(rx, ry, rw, rh);
    ctx.strokeStyle = '#ffffff';
    ctx.lineWidth = 2.8;
    ctx.strokeRect(rx, ry, rw, rh);

    ctx.font = '700 21px "Cabin Sketch", cursive';
    ctx.fillStyle = '#ffffff';
    ctx.textAlign = 'left';
    ctx.fillText(title, rx + 14, ry + 26);

    ctx.font = '14px "Kalam", cursive';
    ctx.fillStyle = '#94a3b8';
    ctx.fillText(subtitle, rx + 14, ry + 46);

    // Bottom banner
    ctx.fillStyle = 'rgba(56, 189, 248, 0.14)';
    ctx.fillRect(rx + 12, ry + rh - 42, rw - 24, 32);
    ctx.strokeStyle = '#38bdf8';
    ctx.lineWidth = 1.5;
    ctx.strokeRect(rx + 12, ry + rh - 42, rw - 24, 32);
    drawConstrainedText(ctx, footer, rx + rw / 2, ry + rh - 26, rw - 36, '700 "Kalam", cursive', 14.5, '#38bdf8', 'center');
  }

  function draw(ctx, visual, x, y, w, h, prog, t) {
    // Use generous right-panel bounds inside 1280x720 canvas, above kinetic bar
    const rx = 736, ry = 132, rw = 516, rh = 466;
    ctx.save();
    const p1 = clamp(prog * 2.5, 0, 1);
    const p2 = clamp((prog - 0.18) * 2.5, 0, 1);
    const p3 = clamp((prog - 0.36) * 2.5, 0, 1);

    if (visual === 'scene_ex26_1') {
      drawCardFrame(ctx, rx, ry, rw, rh,
        'REAL GRAPH PAPER: ROLE OF SLOPE "a"',
        'Comparing y = (1/2)x, y = x, y = 2x, y = -3x through Origin (0, 0)',
        'All y = ax pass through (0,0) — Larger |a| = Steeper Line!'
      );
      drawTableCard(ctx, rx + 14, ry + 58, rw - 28, 78, 'Table 2.6(i): Slopes Passing Through (0, 0)', [
        ['y = 0.5x', 'a = +0.5', '#38bdf8', '#38bdf8'],
        ['y = x', 'a = +1', '#facc15', '#facc15'],
        ['y = 2x', 'a = +2', '#34d399', '#34d399'],
        ['y = -3x', 'a = -3', '#f87171', '#f87171'],
      ]);
      const gx = rx + 14, gy = ry + 144, gw = rw - 28, gh = 270;
      const coords = drawRealisticGraphPaper(ctx, gx, gy, gw, gh, [-4, 4], [-5, 5], { stepX: 1, stepY: 1 });
      ctx.save(); ctx.beginPath(); ctx.rect(gx + 2, gy + 2, gw - 4, gh - 4); ctx.clip();
      drawLineSeg(ctx, coords, -4, -2, 4, 2, '#38bdf8', p1, 2.8);
      drawLineSeg(ctx, coords, -4, -4, 4, 4, '#facc15', p2, 3.0);
      drawLineSeg(ctx, coords, -2.5, -5, 2.5, 5, '#34d399', p3, 3.2);
      drawLineSeg(ctx, coords, -1.6, 4.8, 1.6, -4.8, '#f87171', p3, 2.8);
      drawDot(ctx, coords, 2, 1, 'y=0.5x (2,1)', 8, 12, '#38bdf8');
      drawDot(ctx, coords, 2, 4, 'y=2x (2,4)', -10, -8, '#34d399');
      drawTargetBox(ctx, coords.toScreenX(0), coords.toScreenY(0), 'ORIGIN (0, 0)', t, '#facc15', -72, 26);
      ctx.restore();

    } else if (visual === 'scene_ex26_2') {
      drawCardFrame(ctx, rx, ry, rw, rh,
        'REAL GRAPH PAPER: PARALLEL VERTICAL SHIFTS',
        'Plotting y = 2x + 3.5, y = 2x, and y = 2x - 11/3 (Same Slope a = 2)',
        'Same Slope a = 2 -> Lines Never Meet (Parallel!) Separated by b!'
      );
      drawTableCard(ctx, rx + 14, ry + 58, rw - 28, 78, 'Table 2.6(iv): Comparing Slope a & y-Intercept b', [
        ['y = 2x + 3.5', '(0, +3.5)', '#34d399', '#34d399'],
        ['y = 2x', '(0, 0)', '#facc15', '#facc15'],
        ['y = 2x - 11/3', '(0, -3.67)', '#38bdf8', '#38bdf8'],
      ]);
      const gx = rx + 14, gy = ry + 144, gw = rw - 28, gh = 270;
      const coords = drawRealisticGraphPaper(ctx, gx, gy, gw, gh, [-3, 3], [-5, 6], { stepX: 1, stepY: 2 });
      ctx.save(); ctx.beginPath(); ctx.rect(gx + 2, gy + 2, gw - 4, gh - 4); ctx.clip();
      drawLineSeg(ctx, coords, -2.5, -5, 2.5, 5, '#facc15', p1, 2.8);
      drawLineSeg(ctx, coords, -2.5, -1.5, 1.2, 5.9, '#34d399', p2, 3.2);
      drawLineSeg(ctx, coords, -0.6, -4.87, 3, 2.33, '#38bdf8', p3, 3.0);
      drawDot(ctx, coords, 0, 3.5, '(0, 3.5)', -10, -8, '#34d399');
      drawDot(ctx, coords, 0, -3.67, '(0, -11/3)', 10, 12, '#38bdf8');
      drawTargetBox(ctx, coords.toScreenX(0), coords.toScreenY(3.5), 'b = +3.5', t, '#34d399', 68, -14);
      ctx.restore();

    } else if (visual === 'scene_eoc_parallel_check') {
      drawCardFrame(ctx, rx, ry, rw, rh,
        'REAL GRAPH PAPER: PARALLEL LINES CHECK (Q1–*Q6)',
        'Comparing y = 4 - x (a=-1, b=4) vs y = 1 - x (a=-1, b=1) & y = 4 + x (a=+1)',
        'Parallel iff Slope "a" is Equal: y = 4 - x || y = 1 - x (a = -1)!'
      );
      drawTableCard(ctx, rx + 14, ry + 58, rw - 28, 78, 'EOC Q4–*Q6: Comparing Slopes a & Intercepts b', [
        ['y = 4 - x', 'a = -1, b = 4', '#facc15', '#facc15'],
        ['y = 1 - x', 'a = -1 (PARALLEL ✔)', '#34d399', '#34d399'],
        ['y = 4 + x', 'a = +1 (CROSSES ✗)', '#f87171', '#f87171'],
      ]);
      const gx = rx + 14, gy = ry + 144, gw = rw - 28, gh = 270;
      const coords = drawRealisticGraphPaper(ctx, gx, gy, gw, gh, [-2, 6], [-2, 6], { stepX: 1, stepY: 1 });
      ctx.save(); ctx.beginPath(); ctx.rect(gx + 2, gy + 2, gw - 4, gh - 4); ctx.clip();
      drawLineSeg(ctx, coords, -1, 5, 5, -1, '#facc15', p1, 3.0);
      drawLineSeg(ctx, coords, -1, 2, 3, -2, '#34d399', p2, 3.0);
      drawLineSeg(ctx, coords, -2, 2, 2, 6, '#f87171', p3, 2.8);
      drawTargetBox(ctx, coords.toScreenX(0), coords.toScreenY(4), 'INTERSECT (0,4)', t, '#f87171', 76, -12);
      ctx.restore();

    } else if (visual === 'scene_eoc_kelvin_work') {
      drawCardFrame(ctx, rx, ry, rw, rh,
        'REAL GRAPH PAPER: KELVIN-FAHRENHEIT (*Q8 & *Q9)',
        'Linear Relation F = 1.8(K - 273) + 32  |  Work W = 10d (Force = 10 N)',
        'Slope = 1.8 °F/K  |  At K = 273: F = 32°F  |  At K = 373: F = 212°F!'
      );
      drawTableCard(ctx, rx + 14, ry + 58, rw - 28, 78, 'Table (*Q8): Kelvin (K) to Fahrenheit (°F)', [
        ['K = 273', 'F = 32°F', '#38bdf8', '#38bdf8'],
        ['K = 313', 'F = 104°F', '#34d399', '#34d399'],
        ['K = 373', 'F = 212°F', '#facc15', '#facc15'],
        ['*Q9 Work', 'W = 10 d', '#f87171', '#f87171'],
      ]);
      const gx = rx + 14, gy = ry + 144, gw = rw - 28, gh = 270;
      const coords = drawRealisticGraphPaper(ctx, gx, gy, gw, gh, [260, 390], [0, 240], { stepX: 30, stepY: 60, xNegLabel: '260K', xPosLabel: 'K', yPosLabel: '°F', yNegLabel: '0' });
      ctx.save(); ctx.beginPath(); ctx.rect(gx + 2, gy + 2, gw - 4, gh - 4); ctx.clip();
      drawLineSeg(ctx, coords, 273, 32, 373, 212, '#38bdf8', p1, 3.2);
      drawDot(ctx, coords, 273, 32, '(273, 32)', 10, 12, '#38bdf8');
      drawDot(ctx, coords, 313, 104, '(313, 104)', 10, 8, '#34d399');
      drawTargetBox(ctx, coords.toScreenX(373), coords.toScreenY(212), '(373 K, 212°F)', t, '#facc15', -76, 22);
      ctx.restore();

    } else if (visual === 'scene_eoc_hexagons') {
      drawCardFrame(ctx, rx, ry, rw, rh,
        'REAL GRAPH PAPER: HEXAGON PATTERN (*Q12)',
        'Step 1: 6 sticks | Step 2: 11 (+5) | Step 3: 16 (+5) => S(n) = 5n + 1',
        'Every Extra Hexagon Adds 5 Matchsticks => Linear Polynomial S(n) = 5n + 1!'
      );
      drawTableCard(ctx, rx + 14, ry + 58, rw - 28, 78, 'Table (*Q12): Hexagons (n) vs Matchsticks S(n)', [
        ['n = 1', 'S = 6', '#facc15', '#facc15'],
        ['n = 2', 'S = 11 (+5)', '#38bdf8', '#38bdf8'],
        ['n = 3', 'S = 16 (+5)', '#34d399', '#34d399'],
        ['n = 10', 'S = 51', '#f8fafc', '#38bdf8'],
      ]);
      const gx = rx + 14, gy = ry + 144, gw = rw - 28, gh = 270;
      const coords = drawRealisticGraphPaper(ctx, gx, gy, gw, gh, [0, 5], [0, 25], { stepX: 1, stepY: 5, xNegLabel: '0', xPosLabel: 'n', yPosLabel: 'S(n)', yNegLabel: '0' });
      ctx.save(); ctx.beginPath(); ctx.rect(gx + 2, gy + 2, gw - 4, gh - 4); ctx.clip();
      drawLineSeg(ctx, coords, 0, 1, 4.4, 23, '#34d399', p1, 3.2);
      drawDot(ctx, coords, 1, 6, '(1, 6)', 10, 10, '#facc15');
      drawDot(ctx, coords, 2, 11, '(2, 11)', 10, 10, '#38bdf8');
      drawTargetBox(ctx, coords.toScreenX(3), coords.toScreenY(16), 'n=3 -> 16 sticks', t, '#34d399', -68, -28);
      ctx.restore();

    } else {
      drawCardFrame(ctx, rx, ry, rw, rh,
        'REAL GRAPH PAPER: CHAPTER 2 MASTER SUMMARY',
        'General Linear Polynomial: y = ax + b (Slope a, y-Intercept b, Zero -b/a)',
        'Linear Graph = Straight Line  |  y-int (0, b)  |  Zero (-b/a, 0)!'
      );
      drawTableCard(ctx, rx + 14, ry + 58, rw - 28, 78, 'Master Summary: y = 2x + 2 (a = 2, b = 2)', [
        ['x = -1', 'y = 0 (ZERO)', '#facc15', '#facc15'],
        ['x = 0', 'y = 2 (b)', '#34d399', '#34d399'],
        ['x = 1', 'y = 4', '#38bdf8', '#38bdf8'],
        ['x = 2', 'y = 6', '#f8fafc', '#38bdf8'],
      ]);
      const gx = rx + 14, gy = ry + 144, gw = rw - 28, gh = 270;
      const coords = drawRealisticGraphPaper(ctx, gx, gy, gw, gh, [-3, 4], [-3, 7], { stepX: 1, stepY: 2 });
      ctx.save(); ctx.beginPath(); ctx.rect(gx + 2, gy + 2, gw - 4, gh - 4); ctx.clip();
      drawLineSeg(ctx, coords, -2.5, -3, 2.5, 7, '#38bdf8', p1, 3.2);
      drawDot(ctx, coords, 0, 2, 'b = (0, 2)', 10, -6, '#34d399');
      drawDot(ctx, coords, 1, 4, '(1, 4)', 10, -6, '#ffffff');
      drawTargetBox(ctx, coords.toScreenX(-1), coords.toScreenY(0), 'ZERO: x = -b/a = -1', t, '#facc15', -66, -30);
      ctx.restore();
    }

    ctx.restore();
  }

  return { draw };
})();
"""


def main():
    p3_dir = "videos/maths9_ch2_part3_exercises_16x9"
    eng_path = os.path.join(p3_dir, "maths9_ch2_engine.js")
    with open(eng_path, "w", encoding="utf-8") as f:
        f.write(ENGINE_JS.strip() + "\n")
    print(f"Wrote REAL GRAPH PAPER Part 3 engine: {eng_path} ({len(ENGINE_JS):,} chars)")


if __name__ == "__main__":
    main()
