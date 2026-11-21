#!/usr/bin/env python3
"""
Builds `maths9_ch2_engine.js` for Class 9 Maths Ch 2 (Parts 1, 2, 3).
Manim-style pure-black (#000000) Interactive Coordinate & Polynomial Engine
with animated teacher pointer arrows, slope triangles, growing tiles & hexagons.
"""
import base64
import os

OUT_DIRS = [
    "videos/maths9_ch2_part1_intro_16x9",
    "videos/maths9_ch2_part2_graphs_16x9",
    "videos/maths9_ch2_part3_exercises_16x9",
]
for d in OUT_DIRS:
    os.makedirs(d, exist_ok=True)


def b64_jpg(path):
    with open(path, "rb") as f:
        return "data:image/jpeg;base64," + base64.b64encode(f.read()).decode("ascii")


PENS_GARDEN_B64 = b64_jpg("assets/maths9_ch2/pens_garden_3d.jpg")

ENGINE_JS = r"""// Class 9 Maths Ch 2 — Interactive Manim-Style Linear Polynomials Engine
(function () {
  const ASSETS = {
    pensGarden: "__PENS_GARDEN_B64__"
  };
  const IMG_CACHE = {};
  Object.keys(ASSETS).forEach((k) => {
    const im = new Image();
    im.src = ASSETS[k];
    IMG_CACHE[k] = im;
  });

  function clamp(v, lo, hi) { return Math.max(lo, Math.min(hi, v)); }
  function easeOut(t) { t = clamp(t, 0, 1); return 1 - Math.pow(1 - t, 3); }

  function rRect(ctx, x, y, w, h, r) {
    ctx.beginPath();
    ctx.roundRect(x, y, w, h, r);
  }

  function txt(ctx, s, x, y, col, sz, al, wt, fam) {
    ctx.save();
    ctx.fillStyle = col || '#f8fafc';
    ctx.font = (wt || '600') + ' ' + (sz || 13) + 'px "' + (fam || 'Inter') + '", sans-serif';
    ctx.textAlign = al || 'left';
    ctx.textBaseline = 'middle';
    ctx.fillText(s, x, y);
    ctx.restore();
  }

  function drawCirclePoint(ctx, x, y, label, sub, color, t, phase) {
    const p = 0.5 + 0.5 * Math.sin(t * 4.2 + (phase || 0));
    ctx.save();
    ctx.beginPath();
    ctx.arc(x, y, 10 + 4 * p, 0, Math.PI * 2);
    ctx.strokeStyle = color || '#38bdf8';
    ctx.globalAlpha = 0.35 + 0.25 * p;
    ctx.lineWidth = 2;
    ctx.stroke();

    ctx.globalAlpha = 1;
    ctx.beginPath();
    ctx.arc(x, y, 5.5, 0, Math.PI * 2);
    ctx.fillStyle = color || '#38bdf8';
    ctx.fill();
    ctx.strokeStyle = '#0f172a';
    ctx.lineWidth = 1.5;
    ctx.stroke();

    if (label) {
      const boxW = Math.max(54, label.length * 7.8 + 14);
      const bx = x + 10, by = y - 14;
      ctx.fillStyle = 'rgba(2, 6, 23, 0.90)';
      ctx.strokeStyle = color || '#38bdf8';
      ctx.lineWidth = 1.2;
      rRect(ctx, bx, by - 11, boxW, sub ? 32 : 20, 6);
      ctx.fill();
      ctx.stroke();
      txt(ctx, label, bx + 7, by - 1, '#f8fafc', 11.5, 'left', '700');
      if (sub) txt(ctx, sub, bx + 7, by + 13, '#94a3b8', 9.5, 'left', '600');
    }
    ctx.restore();
  }

  // Animated Teacher Pointer Arrow — snappy, bold & eye-catching
  function drawArrowPointer(ctx, fx, fy, tx, ty, label, color, prog) {
    const p = easeOut(clamp((prog === undefined ? 1 : prog) * 3.2, 0, 1));
    if (p <= 0.02) return;
    const cx = fx + (tx - fx) * p;
    const cy = fy + (ty - fy) * p;
    const ang = Math.atan2(ty - fy, tx - fx);
    ctx.save();
    ctx.strokeStyle = color || '#fbbf24';
    ctx.fillStyle = color || '#fbbf24';
    ctx.lineWidth = 3.4;
    ctx.shadowColor = color || '#fbbf24';
    ctx.shadowBlur = 12;
    ctx.beginPath();
    ctx.moveTo(fx, fy);
    ctx.lineTo(cx, cy);
    ctx.stroke();

    if (p > 0.2) {
      const hl = 12;
      ctx.beginPath();
      ctx.moveTo(cx, cy);
      ctx.lineTo(cx - hl * Math.cos(ang - 0.42), cy - hl * Math.sin(ang - 0.42));
      ctx.lineTo(cx - hl * Math.cos(ang + 0.42), cy - hl * Math.sin(ang + 0.42));
      ctx.closePath();
      ctx.fill();
    }
    if (label && p > 0.5) {
      ctx.shadowBlur = 0;
      const bw = Math.max(66, label.length * 7.2 + 16);
      const bx = clamp(fx - bw / 2, 748, 1236 - bw);
      const by = fy - 12;
      ctx.fillStyle = 'rgba(2, 6, 23, 0.94)';
      ctx.strokeStyle = color || '#fbbf24';
      ctx.lineWidth = 1.4;
      rRect(ctx, bx, by - 11, bw, 22, 6);
      ctx.fill();
      ctx.stroke();
      txt(ctx, label, bx + bw / 2, by, color || '#fbbf24', 11, 'center', '700');
    }
    ctx.restore();
  }

  function makeGrid(vx, vy, vw, vh, xMin, xMax, yMin, yMax, opts) {
    opts = opts || {};
    const padL = 36, padR = 20, padT = 22, padB = 26;
    const gx = vx + padL, gy = vy + padT, gw = vw - padL - padR, gh = vh - padT - padB;
    const toPx = (x, y) => [
      gx + ((x - xMin) / (xMax - xMin)) * gw,
      gy + gh - ((y - yMin) / (yMax - yMin)) * gh
    ];
    return { gx, gy, gw, gh, xMin, xMax, yMin, yMax, toPx };
  }

  function drawGrid(ctx, g, xStep, yStep) {
    xStep = xStep || 1;
    yStep = yStep || 1;
    ctx.save();
    ctx.fillStyle = '#040914';
    ctx.strokeStyle = 'rgba(56, 189, 248, 0.22)';
    ctx.lineWidth = 1.2;
    rRect(ctx, g.gx - 8, g.gy - 8, g.gw + 16, g.gh + 16, 10);
    ctx.fill();
    ctx.stroke();

    ctx.lineWidth = 0.7;
    for (let x = Math.ceil(g.xMin / xStep) * xStep; x <= g.xMax; x += xStep) {
      const [px] = g.toPx(x, 0);
      ctx.strokeStyle = Math.abs(x) < 1e-6 ? 'rgba(52, 211, 153, 0.92)' : 'rgba(148, 163, 184, 0.14)';
      ctx.lineWidth = Math.abs(x) < 1e-6 ? 2.0 : 0.7;
      ctx.beginPath();
      ctx.moveTo(px, g.gy);
      ctx.lineTo(px, g.gy + g.gh);
      ctx.stroke();
      if (Math.abs(x) > 1e-6) {
        const [, oy] = g.toPx(0, clamp(0, g.yMin, g.yMax));
        txt(ctx, String(x), px, oy + 12, '#94a3b8', 9.5, 'center', '600');
      }
    }
    for (let y = Math.ceil(g.yMin / yStep) * yStep; y <= g.yMax; y += yStep) {
      const [, py] = g.toPx(0, y);
      ctx.strokeStyle = Math.abs(y) < 1e-6 ? 'rgba(56, 189, 248, 0.92)' : 'rgba(148, 163, 184, 0.14)';
      ctx.lineWidth = Math.abs(y) < 1e-6 ? 2.0 : 0.7;
      ctx.beginPath();
      ctx.moveTo(g.gx, py);
      ctx.lineTo(g.gx + g.gw, py);
      ctx.stroke();
      if (Math.abs(y) > 1e-6) {
        const [ox] = g.toPx(clamp(0, g.xMin, g.xMax), 0);
        txt(ctx, String(y), ox - 11, py, '#94a3b8', 9.5, 'right', '600');
      }
    }
    if (g.xMin <= 0 && g.xMax >= 0 && g.yMin <= 0 && g.yMax >= 0) {
      const [ox, oy] = g.toPx(0, 0);
      txt(ctx, '0', ox - 8, oy + 11, '#cbd5e1', 9.5, 'right', '700');
    }
    const [xEnd, yAxisY] = g.toPx(g.xMax, clamp(0, g.yMin, g.yMax));
    const [xAxisX, yTop] = g.toPx(clamp(0, g.xMin, g.xMax), g.yMax);
    txt(ctx, 'x →', xEnd - 10, yAxisY - 11, '#38bdf8', 10.5, 'right', '700');
    txt(ctx, '↑ y', xAxisX + 14, yTop + 10, '#34d399', 10.5, 'left', '700');
    ctx.restore();
  }

  // Draw a snappy, bold animated line y = a*x + b clipped to the grid box
  function drawLinearLine(ctx, g, a, b, color, label, prog, lx) {
    const p = easeOut(clamp((prog === undefined ? 1 : prog) * 2.8, 0, 1));
    if (p <= 0.01) return;
    const pts = [];
    const candidates = [
      [g.xMin, a * g.xMin + b],
      [g.xMax, a * g.xMax + b],
    ];
    if (Math.abs(a) > 1e-6) {
      candidates.push([(g.yMin - b) / a, g.yMin]);
      candidates.push([(g.yMax - b) / a, g.yMax]);
    }
    for (const [cx, cy] of candidates) {
      if (cx >= g.xMin - 1e-4 && cx <= g.xMax + 1e-4 && cy >= g.yMin - 1e-4 && cy <= g.yMax + 1e-4) {
        if (!pts.some(q => Math.hypot(q[0] - cx, q[1] - cy) < 1e-3)) pts.push([cx, cy]);
      }
    }
    if (pts.length < 2) return;
    pts.sort((u, v) => u[0] - v[0]);
    const [x1, y1] = pts[0];
    const [x2, y2] = pts[pts.length - 1];
    const [px1, py1] = g.toPx(x1, y1);
    const [px2, py2] = g.toPx(x2, y2);
    const ex = px1 + (px2 - px1) * p;
    const ey = py1 + (py2 - py1) * p;

    ctx.save();
    ctx.strokeStyle = color || '#38bdf8';
    ctx.lineWidth = 2.6;
    ctx.shadowColor = color || '#38bdf8';
    ctx.shadowBlur = 8;
    ctx.beginPath();
    ctx.moveTo(px1, py1);
    ctx.lineTo(ex, ey);
    ctx.stroke();
    ctx.shadowBlur = 0;

    if (label && p > 0.6) {
      const tx = lx !== undefined ? lx : (x1 + x2) * 0.55;
      const ty = clamp(a * tx + b, g.yMin + 0.8, g.yMax - 0.8);
      const [lpx, lpy] = g.toPx(tx, ty);
      const bw = Math.max(54, label.length * 7.2 + 12);
      ctx.fillStyle = 'rgba(2, 6, 23, 0.90)';
      ctx.strokeStyle = color || '#38bdf8';
      ctx.lineWidth = 1.1;
      rRect(ctx, lpx - bw / 2, lpy - 22, bw, 19, 5);
      ctx.fill();
      ctx.stroke();
      txt(ctx, label, lpx, lpy - 12.5, color || '#38bdf8', 10.5, 'center', '700');
    }
    ctx.restore();
  }

  function drawBottomCaption(ctx, vx, vy, vw, vh, text, col) {
    txt(ctx, text, vx + vw / 2, vy + vh - 10, col || '#cbd5e1', 11.5, 'center', '600');
  }

  // ==================== SCENE IMPLEMENTATIONS ====================

  function scene_pens_garden(ctx, vx, vy, vw, vh, prog, t) {
    const im = IMG_CACHE.pensGarden;
    ctx.save();
    rRect(ctx, vx + 10, vy + 10, vw - 20, vh - 38, 12);
    ctx.fillStyle = '#040914';
    ctx.fill();
    ctx.strokeStyle = 'rgba(56, 189, 248, 0.25)';
    ctx.lineWidth = 1.2;
    ctx.stroke();

    if (im && im.complete && im.naturalWidth > 0) {
      ctx.save();
      rRect(ctx, vx + 16, vy + 16, vw - 32, vh - 50, 10);
      ctx.clip();
      const sc = Math.min((vw - 32) / im.naturalWidth, (vh - 50) / im.naturalHeight);
      const dw = im.naturalWidth * sc, dh = im.naturalHeight * sc;
      ctx.drawImage(im, vx + (vw - dw) / 2, vy + 16 + (vh - 50 - dh) / 2, dw, dh);
      ctx.restore();
    }
    // Teacher arrows pointing to Pens/Pencils & Garden
    drawArrowPointer(ctx, vx + 80, vy + 42, vx + 150, vy + 118, '4x + 5y + 3', '#38bdf8', clamp(prog * 2.2, 0, 1));
    drawArrowPointer(ctx, vx + vw - 95, vy + 42, vx + vw - 140, vy + 135, '200l + 160w + 50lw', '#fbbf24', clamp((prog - 0.35) * 2.2, 0, 1));
    drawBottomCaption(ctx, vx, vy, vw, vh, 'Real-Life Objects → Terms, Variables & Coefficients', '#38bdf8');
    ctx.restore();
  }

  function scene_polynomial_types(ctx, vx, vy, vw, vh, prog, t) {
    const tiers = [
      { deg: 'Degree 3', name: 'Cubic Polynomial', ex: '5y³ + y² + 2y − 1', col: '#a78bfa' },
      { deg: 'Degree 2', name: 'Quadratic Polynomial', ex: 'x² + 5x + 1  |  10x − x²', col: '#38bdf8' },
      { deg: 'Degree 1', name: 'LINEAR POLYNOMIAL (Ch 2!)', ex: '3z + 7  |  4z − 3  |  ax + b', col: '#34d399', hl: true },
      { deg: 'Degree 0', name: 'Constant Polynomial', ex: '8 = 8x⁰  |  −9 = −9x⁰', col: '#fbbf24' },
    ];
    const cardH = 66, gap = 14, startY = vy + 28;
    tiers.forEach((tr, i) => {
      const p = easeOut(clamp((prog * 1.4 - i * 0.16) * 2.2, 0, 1));
      const y = startY + i * (cardH + gap);
      const x = vx + 22 + (1 - p) * 24;
      ctx.save();
      ctx.globalAlpha = p;
      ctx.fillStyle = tr.hl ? 'rgba(52, 211, 153, 0.13)' : 'rgba(15, 23, 42, 0.86)';
      ctx.strokeStyle = tr.col;
      ctx.lineWidth = tr.hl ? 2.2 : 1.2;
      rRect(ctx, x, y, vw - 44, cardH, 10);
      ctx.fill();
      ctx.stroke();

      txt(ctx, tr.deg, x + 16, y + 22, tr.col, 13, 'left', '700');
      txt(ctx, tr.name, x + 110, y + 22, '#f8fafc', 13.5, 'left', '700');
      txt(ctx, tr.ex, x + 16, y + 46, '#cbd5e1', 12.5, 'left', '600');
      ctx.restore();
    });
    drawArrowPointer(ctx, vx + vw - 70, startY + 2 * (cardH + gap) + 33, vx + vw - 135, startY + 2 * (cardH + gap) + 33, 'FOCUS!', '#34d399', clamp((prog - 0.35) * 2.5, 0, 1));
    drawBottomCaption(ctx, vx, vy, vw, vh, 'Degree = Highest Power of the Variable', '#34d399');
  }

  function scene_function_machine(ctx, vx, vy, vw, vh, prog, t) {
    const cx = vx + vw / 2, cy = vy + vh / 2 - 12;
    ctx.save();
    // Funnel top
    ctx.fillStyle = 'rgba(56, 189, 248, 0.16)';
    ctx.strokeStyle = '#38bdf8';
    ctx.lineWidth = 2;
    ctx.beginPath();
    ctx.moveTo(cx - 56, cy - 122);
    ctx.lineTo(cx + 56, cy - 122);
    ctx.lineTo(cx + 22, cy - 72);
    ctx.lineTo(cx - 22, cy - 72);
    ctx.closePath();
    ctx.fill();
    ctx.stroke();

    // Machine body
    ctx.fillStyle = '#071226';
    ctx.strokeStyle = '#38bdf8';
    ctx.lineWidth = 2.4;
    rRect(ctx, cx - 125, cy - 72, 250, 128, 16);
    ctx.fill();
    ctx.stroke();

    txt(ctx, 'POLYNOMIAL MACHINE', cx, cy - 42, '#94a3b8', 11, 'center', '700');
    txt(ctx, 'y = 2x + 3', cx, cy - 8, '#fbbf24', 24, 'center', '800');
    txt(ctx, '2(4) + 3 = 11  |  2(−6) + 3 = −9', cx, cy + 28, '#cbd5e1', 12, 'center', '600');

    // Output chute
    ctx.fillStyle = 'rgba(52, 211, 153, 0.16)';
    ctx.strokeStyle = '#34d399';
    ctx.lineWidth = 2;
    rRect(ctx, cx - 28, cy + 56, 56, 44, 6);
    ctx.fill();
    ctx.stroke();

    // Animated orbs
    const phase = (t * 0.55) % 1;
    const inY = cy - 148 + clamp(phase * 2.2, 0, 1) * 76;
    ctx.beginPath();
    ctx.arc(cx, inY, 18, 0, Math.PI * 2);
    ctx.fillStyle = '#38bdf8';
    ctx.fill();
    txt(ctx, 'x=4', cx, inY, '#020617', 11, 'center', '800');

    const outY = cy + 66 + clamp((phase - 0.35) * 2.2, 0, 1) * 68;
    ctx.beginPath();
    ctx.arc(cx, outY, 20, 0, Math.PI * 2);
    ctx.fillStyle = '#34d399';
    ctx.fill();
    txt(ctx, 'y=11', cx, outY, '#020617', 11, 'center', '800');

    drawArrowPointer(ctx, cx - 155, cy - 135, cx - 26, cy - 135, 'INPUT x', '#38bdf8', 1);
    drawArrowPointer(ctx, cx + 155, cy + 122, cx + 28, cy + 122, 'OUTPUT y', '#34d399', 1);
    drawBottomCaption(ctx, vx, vy, vw, vh, 'Fig. 2.3: Substitute x → Get Unique Output y', '#fbbf24');
    ctx.restore();
  }

  function scene_square_tiles(ctx, vx, vy, vw, vh, prog, t) {
    const stages = [
      { n: 1, count: 1 },
      { n: 2, count: 3 },
      { n: 3, count: 5 },
      { n: 4, count: 7 },
    ];
    const sq = 22, baseY = vy + vh - 68;
    stages.forEach((st, idx) => {
      const x0 = vx + 36 + idx * 105;
      const show = clamp(prog * 1.4 - idx * 0.15, 0, 1);
      ctx.save();
      ctx.globalAlpha = easeOut(show);
      const rows = Math.ceil(st.count / 2);
      for (let k = 0; k < st.count; k++) {
        const col = k % 2 === 0 ? 0 : 1;
        const row = Math.floor(k / 2);
        const isNew = k >= st.count - 2 && st.n > 1;
        const rx = x0 + col * (sq + 2);
        const ry = baseY - (row + 1) * (sq + 2);
        ctx.fillStyle = isNew ? 'rgba(52, 211, 153, 0.85)' : 'rgba(251, 191, 36, 0.78)';
        ctx.strokeStyle = '#0f172a';
        ctx.lineWidth = 1.4;
        rRect(ctx, rx, ry, sq, sq, 3);
        ctx.fill();
        ctx.stroke();
      }
      txt(ctx, 'St ' + st.n + ': ' + st.count, x0 + 22, baseY + 18, '#f8fafc', 12, 'center', '700');
      if (idx > 0) txt(ctx, '+2', x0 - 20, baseY - 26, '#34d399', 12, 'center', '800');
      ctx.restore();
    });
    drawArrowPointer(ctx, vx + vw / 2, vy + 46, vx + 360, baseY - 98, 'nth Stage = 2n − 1', '#38bdf8', clamp(prog * 1.8, 0, 1));
    drawBottomCaption(ctx, vx, vy, vw, vh, 'Fig. 2.4: Constant +2 Step → Linear Pattern (2n − 1)', '#34d399');
  }

  function scene_growth_decay(ctx, vx, vy, vw, vh, prog, t) {
    const g = makeGrid(vx, vy, vw, vh - 18, 0, 10, 0, 10);
    drawGrid(ctx, g, 2, 2);
    // Growth line (scaled: y = 1 + 0.8x)
    drawLinearLine(ctx, g, 0.8, 1, '#34d399', 'Growth (+60/km)', clamp(prog * 1.5, 0, 1), 6.2);
    // Decay line (scaled: y = 8 - 0.75x)
    drawLinearLine(ctx, g, -0.75, 8, '#f87171', 'Decay (−0.5m/mo)', clamp((prog - 0.2) * 1.5, 0, 1), 5.5);
    const [gx, gy] = g.toPx(7, 6.6);
    const [dx, dy] = g.toPx(7, 2.75);
    drawArrowPointer(ctx, gx - 48, gy - 44, gx, gy, 'Rises (a > 0)', '#34d399', clamp((prog - 0.3) * 2, 0, 1));
    drawArrowPointer(ctx, dx - 48, dy + 40, dx, dy, 'Falls (a < 0)', '#f87171', clamp((prog - 0.45) * 2, 0, 1));
    drawBottomCaption(ctx, vx, vy, vw, vh, 'Linear Growth Rises (+) | Linear Decay Falls (−)', '#fbbf24');
  }

  function scene_plant_phone_growth_decay(ctx, vx, vy, vw, vh, prog, t) {
    const g = makeGrid(vx, vy, vw, vh - 18, 0, 10, 0, 10);
    drawGrid(ctx, g, 2, 2);
    drawLinearLine(ctx, g, 0.65, 1.75, '#34d399', 'Plant: 1.75 + 0.5t', clamp(prog * 1.6, 0, 1), 6);
    drawLinearLine(ctx, g, -0.8, 9.5, '#fbbf24', 'Phone: 10000 − 800t', clamp((prog - 0.25) * 1.6, 0, 1), 5);
    const [px, py] = g.toPx(7, 6.3);
    drawCirclePoint(ctx, px, py, 't=7 -> 5.25ft', null, '#34d399', t, 0);
    const [qx, qy] = g.toPx(8, 3.1);
    drawCirclePoint(ctx, qx, qy, 'Balance 0 at 40d', null, '#fbbf24', t, 1.2);
    drawBottomCaption(ctx, vx, vy, vw, vh, 'Ex 2.4: Constant Change Over Equal Time Intervals', '#38bdf8');
  }

  function scene_telecom_solve(ctx, vx, vy, vw, vh, prog, t) {
    const g = makeGrid(vx, vy, vw, vh - 18, 0, 25, 0, 650);
    drawGrid(ctx, g, 5, 100);
    drawLinearLine(ctx, g, 20, 150, '#38bdf8', 'y = 20x + 150', clamp(prog * 1.5, 0, 1), 14);
    const [p1x, p1y] = g.toPx(10, 350);
    const [p2x, p2y] = g.toPx(20, 550);
    const [bx, by] = g.toPx(0, 150);
    drawCirclePoint(ctx, p1x, p1y, '(10, 350)', null, '#fbbf24', t, 0);
    drawCirclePoint(ctx, p2x, p2y, '(20, 550)', null, '#34d399', t, 1);
    drawCirclePoint(ctx, bx, by, '(0, 150)', 'Fixed Fee b', '#a78bfa', t, 2);
    drawArrowPointer(ctx, bx + 95, by + 35, bx + 8, by + 4, 'b = ₹150', '#a78bfa', clamp((prog - 0.3) * 2, 0, 1));
    drawBottomCaption(ctx, vx, vy, vw, vh, 'Ex 11: Slope a = ₹20/GB | Fixed y-Intercept b = ₹150', '#38bdf8');
  }

  function scene_line_2x_plus_1(ctx, vx, vy, vw, vh, prog, t) {
    const g = makeGrid(vx, vy, vw, vh - 18, -2, 6, -2, 10);
    drawGrid(ctx, g, 1, 2);
    drawLinearLine(ctx, g, 2, 1, '#34d399', 'y = 2x + 1', clamp(prog * 1.4, 0, 1), 2.3);
    const [ax, ay] = g.toPx(0, 1);
    const [bx, by] = g.toPx(3, 7);
    const [cx, cy] = g.toPx(1, 3);
    drawCirclePoint(ctx, ax, ay, 'A(0, 1)', 'x=0 -> y=1', '#fbbf24', t, 0);
    drawCirclePoint(ctx, cx, cy, '(1, 3)', null, '#38bdf8', t, 0.8);
    drawCirclePoint(ctx, bx, by, 'B(3, 7)', 'x=3 -> y=7', '#34d399', t, 1.6);
    drawArrowPointer(ctx, ax - 70, ay - 35, ax - 6, ay - 4, 'y-int A(0,1)', '#fbbf24', clamp((prog - 0.15) * 2, 0, 1));
    drawArrowPointer(ctx, bx - 75, by + 40, bx - 6, by + 5, 'Point B(3,7)', '#34d399', clamp((prog - 0.35) * 2, 0, 1));
    drawBottomCaption(ctx, vx, vy, vw, vh, 'Fig. 2.5: Plot Two Points A(0,1) & B(3,7) → Join Straight Line', '#34d399');
  }

  function scene_guess_lines(ctx, vx, vy, vw, vh, prog, t) {
    const g = makeGrid(vx, vy, vw, vh - 18, -4, 5, -7, 13);
    drawGrid(ctx, g, 1, 2);
    drawLinearLine(ctx, g, 3, 0, '#38bdf8', 'y = 3x', clamp(prog * 1.4, 0, 1), 2.8);
    drawLinearLine(ctx, g, -2, 0, '#f87171', 'y = −2x', clamp((prog - 0.25) * 1.4, 0, 1), -2.2);
    [[1, 3, '#38bdf8'], [3, 9, '#38bdf8'], [-2, 4, '#f87171'], [2, -4, '#f87171']].forEach(([x, y, c], i) => {
      const [px, py] = g.toPx(x, y);
      drawCirclePoint(ctx, px, py, '(' + x + ',' + y + ')', null, c, t, i);
    });
    const [p3x, p3y] = g.toPx(3, 9);
    drawArrowPointer(ctx, p3x - 75, p3y + 15, p3x - 8, p3y + 3, 'y = 3×x', '#38bdf8', clamp((prog - 0.2) * 2, 0, 1));
    const [n2x, n2y] = g.toPx(-2, 4);
    drawArrowPointer(ctx, n2x + 75, n2y - 30, n2x + 8, n2y - 4, 'y = −2×x', '#f87171', clamp((prog - 0.4) * 2, 0, 1));
    drawBottomCaption(ctx, vx, vy, vw, vh, 'Figs. 2.6 & 2.7: Constant Ratio y/x Gives Slope a in y = ax', '#38bdf8');
  }

  function scene_pos_slopes(ctx, vx, vy, vw, vh, prog, t) {
    const g = makeGrid(vx, vy, vw, vh - 18, -5, 6, -4, 5);
    drawGrid(ctx, g, 1, 1);
    drawLinearLine(ctx, g, 0.5, 0, '#38bdf8', 'y = ½x', clamp(prog * 1.5, 0, 1), 4.0);
    drawLinearLine(ctx, g, 1.0, 0, '#fbbf24', 'y = x', clamp((prog - 0.15) * 1.5, 0, 1), 3.3);
    drawLinearLine(ctx, g, 2.0, 0, '#34d399', 'y = 2x', clamp((prog - 0.3) * 1.5, 0, 1), 1.8);
    const [ox, oy] = g.toPx(0, 0);
    drawCirclePoint(ctx, ox, oy, '(0,0)', null, '#f8fafc', t, 0);
    const [sx, sy] = g.toPx(2, 4);
    drawArrowPointer(ctx, sx - 80, sy + 10, sx - 6, sy + 2, 'a>1 Steeper', '#34d399', clamp((prog - 0.35) * 2, 0, 1));
    const [fx, fy] = g.toPx(4, 2);
    drawArrowPointer(ctx, fx - 20, fy + 55, fx, fy + 6, 'a<1 Flatter', '#38bdf8', clamp((prog - 0.45) * 2, 0, 1));
    drawBottomCaption(ctx, vx, vy, vw, vh, 'Fig. 2.9: Positive Slopes (a > 0) All Pass (0,0) — Larger a = Steeper!', '#fbbf24');
  }

  function scene_neg_slopes(ctx, vx, vy, vw, vh, prog, t) {
    const g = makeGrid(vx, vy, vw, vh - 18, -6, 6, -5, 5);
    drawGrid(ctx, g, 2, 1);
    drawLinearLine(ctx, g, -1 / 3, 0, '#38bdf8', 'y = −⅓x', clamp(prog * 1.5, 0, 1), -4.0);
    drawLinearLine(ctx, g, -1.0, 0, '#fbbf24', 'y = −x', clamp((prog - 0.15) * 1.5, 0, 1), -3.2);
    drawLinearLine(ctx, g, -3.0, 0, '#f87171', 'y = −3x', clamp((prog - 0.3) * 1.5, 0, 1), -1.3);
    const [ox, oy] = g.toPx(0, 0);
    drawCirclePoint(ctx, ox, oy, '(0,0)', null, '#f8fafc', t, 0);
    const [dx, dy] = g.toPx(-1.2, 3.6);
    drawArrowPointer(ctx, dx + 80, dy, dx + 6, dy, 'Steep Decay', '#f87171', clamp((prog - 0.35) * 2, 0, 1));
    drawBottomCaption(ctx, vx, vy, vw, vh, 'Fig. 2.11: Negative Slopes Fall Left → Right (Linear Decay)', '#f87171');
  }

  function scene_parallel_lines(ctx, vx, vy, vw, vh, prog, t) {
    const g = makeGrid(vx, vy, vw, vh - 18, -4, 4, -3, 8);
    drawGrid(ctx, g, 1, 1);
    drawLinearLine(ctx, g, 2, -1, '#38bdf8', 'y = 2x − 1', clamp(prog * 1.5, 0, 1), 2.1);
    drawLinearLine(ctx, g, 2, 1, '#34d399', 'y = 2x + 1', clamp((prog - 0.15) * 1.5, 0, 1), 1.8);
    drawLinearLine(ctx, g, 2, 5, '#fbbf24', 'y = 2x + 5', clamp((prog - 0.3) * 1.5, 0, 1), 0.7);
    [[0, -1, '#38bdf8', '(0,-1)'], [0, 1, '#34d399', '(0,1)'], [0, 5, '#fbbf24', '(0,5)']].forEach(([x, y, c, lbl], i) => {
      const [px, py] = g.toPx(x, y);
      drawCirclePoint(ctx, px, py, lbl, null, c, t, i);
    });
    const [ay1x, ay1y] = g.toPx(0, 1);
    const [ay2x, ay2y] = g.toPx(0, 5);
    drawArrowPointer(ctx, ay1x - 78, (ay1y + ay2y) / 2, ay2x - 8, ay2y + 4, 'Shift b (Parallel!)', '#fbbf24', clamp((prog - 0.4) * 2, 0, 1));
    drawBottomCaption(ctx, vx, vy, vw, vh, 'Figs. 2.13–2.14: Same Slope a = 2 → Parallel Lines | (0, b) = y-Intercept', '#fbbf24');
  }

  function scene_ex26_1(ctx, vx, vy, vw, vh, prog, t) {
    const g = makeGrid(vx, vy, vw, vh - 18, -4, 4, -6, 6);
    drawGrid(ctx, g, 1, 2);
    drawLinearLine(ctx, g, 4, 0, '#34d399', 'y = 4x', clamp(prog * 1.5, 0, 1), 1.2);
    drawLinearLine(ctx, g, 1, 0, '#38bdf8', 'y = x', clamp((prog - 0.1) * 1.5, 0, 1), 3.0);
    drawLinearLine(ctx, g, -6, 0, '#f87171', 'y = −6x', clamp((prog - 0.25) * 1.5, 0, 1), -0.8);
    drawLinearLine(ctx, g, -1, 0, '#fbbf24', 'y = −x', clamp((prog - 0.35) * 1.5, 0, 1), -3.0);
    const [ox, oy] = g.toPx(0, 0);
    drawCirclePoint(ctx, ox, oy, 'Origin (0,0)', null, '#f8fafc', t, 0);
    drawBottomCaption(ctx, vx, vy, vw, vh, 'Ex 2.6 (i)–(iii): Larger |a| = Steeper Slope Through (0, 0)', '#34d399');
  }

  function scene_ex26_2(ctx, vx, vy, vw, vh, prog, t) {
    const g = makeGrid(vx, vy, vw, vh - 18, -4, 4, -5, 6);
    drawGrid(ctx, g, 1, 2);
    drawLinearLine(ctx, g, 3, -1, '#38bdf8', '3x − 1', clamp(prog * 1.5, 0, 1), 1.6);
    drawLinearLine(ctx, g, 3, 0, '#34d399', '3x', clamp((prog - 0.15) * 1.5, 0, 1), 1.4);
    drawLinearLine(ctx, g, 3, 1, '#fbbf24', '3x + 1', clamp((prog - 0.3) * 1.5, 0, 1), 1.1);
    drawLinearLine(ctx, g, -2, -3, '#f87171', '−2x − 3', clamp((prog - 0.45) * 1.5, 0, 1), -1.2);
    const [p1x, p1y] = g.toPx(0, 1);
    drawArrowPointer(ctx, p1x - 85, p1y + 15, p1x - 6, p1y + 2, 'Parallel (a=3)', '#fbbf24', clamp((prog - 0.35) * 2, 0, 1));
    drawBottomCaption(ctx, vx, vy, vw, vh, 'Ex 2.6 (iv)–(v): Equal Slopes Stay Parallel; Opposite Slopes Cross', '#fbbf24');
  }

  function scene_eoc_parallel_check(ctx, vx, vy, vw, vh, prog, t) {
    const g = makeGrid(vx, vy, vw, vh - 18, -4, 5, -5, 6);
    drawGrid(ctx, g, 1, 2);
    drawLinearLine(ctx, g, 2, 3.5, '#34d399', 'y = 2x + 3.5', clamp(prog * 1.5, 0, 1), -1.0);
    drawLinearLine(ctx, g, 2, -11 / 3, '#38bdf8', 'y = 2x − 11/3', clamp((prog - 0.2) * 1.5, 0, 1), 2.8);
    drawLinearLine(ctx, g, -3, 4, '#f87171', 'y = −3x + 4', clamp((prog - 0.35) * 1.5, 0, 1), 1.8);
    const [px, py] = g.toPx(0, 3.5);
    drawArrowPointer(ctx, px + 85, py - 10, px + 8, py, 'Slope a = 2', '#34d399', clamp((prog - 0.3) * 2, 0, 1));
    drawBottomCaption(ctx, vx, vy, vw, vh, '*Q7: Compare Slopes — Both (ii) and (iv) Have a = 2 (Parallel!)', '#34d399');
  }

  function scene_eoc_kelvin_work(ctx, vx, vy, vw, vh, prog, t) {
    const g = makeGrid(vx, vy, vw, vh - 18, 0, 5, 0, 12);
    drawGrid(ctx, g, 1, 2);
    drawLinearLine(ctx, g, 3, 0, '#fbbf24', 'Work w = 3d', clamp(prog * 1.5, 0, 1), 3.1);
    const [wx, wy] = g.toPx(2, 6);
    drawCirclePoint(ctx, wx, wy, '(d=2, w=6)', 'Verified!', '#34d399', t, 0);
    drawArrowPointer(ctx, wx + 80, wy - 35, wx + 8, wy - 4, 'd=2 -> w=6', '#34d399', clamp((prog - 0.35) * 2, 0, 1));
    drawBottomCaption(ctx, vx, vy, vw, vh, '*Q9: Work w = 3d Passes Through Origin; At d = 2, w = 6 Units', '#fbbf24');
  }

  function scene_eoc_hexagons(ctx, vx, vy, vw, vh, prog, t) {
    const cx0 = vx + 78, cy0 = vy + 125, r = 34;
    function drawHex(x, y, shareLeft, col) {
      ctx.save();
      for (let i = 0; i < 6; i++) {
        if (shareLeft && i === 2) continue;
        const a1 = (Math.PI / 3) * i - Math.PI / 6;
        const a2 = (Math.PI / 3) * (i + 1) - Math.PI / 6;
        ctx.strokeStyle = col;
        ctx.lineWidth = 3;
        ctx.beginPath();
        ctx.moveTo(x + r * Math.cos(a1), y + r * Math.sin(a1));
        ctx.lineTo(x + r * Math.cos(a2), y + r * Math.sin(a2));
        ctx.stroke();
      }
      ctx.restore();
    }
    // Stage 1: 1 hex (6 sticks)
    drawHex(cx0, cy0, false, '#fbbf24');
    txt(ctx, 'St 1: 6', cx0, cy0 + 54, '#fbbf24', 12, 'center', '700');

    // Stage 3: 3 shared hexagons (16 sticks)
    const sx0 = vx + 185, sy0 = vy + 125;
    if (prog > 0.15) {
      drawHex(sx0, sy0, false, '#38bdf8');
      drawHex(sx0 + r * 1.732, sy0, true, '#34d399');
      drawHex(sx0 + r * 3.464, sy0, true, '#a78bfa');
      txt(ctx, 'St 2: 11 (+5)   |   St 3: 16 (+5)', sx0 + r * 1.73, sy0 + 54, '#34d399', 12, 'center', '700');
    }
    drawArrowPointer(ctx, sx0 + r * 2.5, sy0 - 65, sx0 + r * 1.732, sy0 - 20, '+5 New Sticks', '#34d399', clamp((prog - 0.3) * 2, 0, 1));
    txt(ctx, 'Rule: 5n + 1  |  St 15 = 76  |  200? NO (5n = 199)', vx + vw / 2, vy + vh - 68, '#f8fafc', 13, 'center', '700');
    drawBottomCaption(ctx, vx, vy, vw, vh, '*Q12: Each Shared Side Saves 1 Stick → Add +5 Per Hexagon', '#34d399');
  }

  function scene_eoc_final_and_summary(ctx, vx, vy, vw, vh, prog, t) {
    const g = makeGrid(vx, vy, vw, vh - 18, -4, 6, -4, 6);
    drawGrid(ctx, g, 1, 1);
    // *Q14 family f(x) = a(x + 1) all passing (-1, 0)!
    drawLinearLine(ctx, g, 0.5, 0.5, '#38bdf8', 'a=0.5', clamp(prog * 1.5, 0, 1), 3.0);
    drawLinearLine(ctx, g, 1.5, 1.5, '#34d399', 'a=1.5', clamp((prog - 0.15) * 1.5, 0, 1), 1.8);
    drawLinearLine(ctx, g, 3.0, 3.0, '#fbbf24', 'a=3', clamp((prog - 0.3) * 1.5, 0, 1), 0.7);
    const [ix, iy] = g.toPx(-1, 0);
    drawCirclePoint(ctx, ix, iy, '(−1, 0)', 'Common Point!', '#f472b6', t, 0);
    drawArrowPointer(ctx, ix - 75, iy - 50, ix - 6, iy - 5, 'All meet (-1,0)', '#f472b6', clamp((prog - 0.35) * 2, 0, 1));
    drawBottomCaption(ctx, vx, vy, vw, vh, '*Q14: Every f(x) = ax + a = a(x + 1) Passes Through (−1, 0)!', '#f472b6');
  }

  window.MATHS9_CH2_ENGINE = {
    draw: function (ctx, sceneName, vx, vy, vw, vh, prog, t) {
      const fnMap = {
        scene_pens_garden,
        scene_polynomial_types,
        scene_function_machine,
        scene_square_tiles,
        scene_growth_decay,
        scene_plant_phone_growth_decay,
        scene_telecom_solve,
        scene_line_2x_plus_1,
        scene_guess_lines,
        scene_pos_slopes,
        scene_neg_slopes,
        scene_parallel_lines,
        scene_ex26_1,
        scene_ex26_2,
        scene_eoc_parallel_check,
        scene_eoc_kelvin_work,
        scene_eoc_hexagons,
        scene_eoc_final_and_summary,
      };
      const fn = fnMap[sceneName] || scene_line_2x_plus_1;
      fn(ctx, vx, vy, vw, vh, prog, t);
    }
  };
})();
"""

final_js = ENGINE_JS.replace("__PENS_GARDEN_B64__", PENS_GARDEN_B64)
for d in OUT_DIRS:
    out_path = os.path.join(d, "maths9_ch2_engine.js")
    with open(out_path, "w") as f:
        f.write(final_js)
    print(f"Wrote {out_path} ({len(final_js)} bytes)")
