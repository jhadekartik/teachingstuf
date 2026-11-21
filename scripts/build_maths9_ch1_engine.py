#!/usr/bin/env python3
"""
Builds `videos/maths9_ch1_part1_coordinates_16x9/maths9_ch1_engine.js`
Interactive 2D+3D Coordinate Geometry Engine for Class 9 Maths Ch 1 (Part 1).
"""
import base64
import os

OUT_DIR = "videos/maths9_ch1_part1_coordinates_16x9"
os.makedirs(OUT_DIR, exist_ok=True)


def b64_png(path):
    with open(path, "rb") as f:
        return "data:image/png;base64," + base64.b64encode(f.read()).decode("ascii")


HIST_B64 = b64_png("assets/maths9_ch1/history_3d.png")
ROOM_B64 = b64_png("assets/maths9_ch1/room_3d.png")

ENGINE_JS = r"""// Class 9 Maths Ch 1 — Interactive Coordinate Geometry & 3D Engine
(function () {
  const ASSETS = {
    history3d: "__HIST_B64__",
    room3d: "__ROOM_B64__"
  };
  const IMG_CACHE = {};
  Object.keys(ASSETS).forEach((k) => {
    const im = new Image();
    im.src = ASSETS[k];
    IMG_CACHE[k] = im;
  });

  function clamp(v, lo, hi) { return Math.max(lo, Math.min(hi, v)); }
  function easeOut(t) { t = clamp(t, 0, 1); return 1 - Math.pow(1 - t, 3); }

  function drawCirclePoint(ctx, x, y, label, sub, color, t, phase) {
    const p = 0.5 + 0.5 * Math.sin(t * 4.2 + (phase || 0));
    ctx.save();
    ctx.beginPath();
    ctx.arc(x, y, 7 + p * 6, 0, Math.PI * 2);
    ctx.strokeStyle = color;
    ctx.globalAlpha = 0.45 + 0.35 * p;
    ctx.lineWidth = 2;
    ctx.stroke();

    ctx.beginPath();
    ctx.arc(x, y, 4.5, 0, Math.PI * 2);
    ctx.fillStyle = color;
    ctx.globalAlpha = 1;
    ctx.fill();

    if (label) {
      ctx.font = '700 12px "Inter", sans-serif';
      const tw = ctx.measureText(label).width;
      const bw = Math.max(tw + 16, sub ? ctx.measureText(sub).width + 16 : 0);
      const bh = sub ? 34 : 22;
      const bx = x + 11;
      const by = y - bh / 2;
      ctx.fillStyle = 'rgba(15, 23, 42, 0.90)';
      ctx.strokeStyle = color;
      ctx.lineWidth = 1.3;
      ctx.beginPath();
      ctx.roundRect(bx, by, bw, bh, 6);
      ctx.fill();
      ctx.stroke();

      ctx.fillStyle = '#f8fafc';
      ctx.textAlign = 'left';
      ctx.textBaseline = 'middle';
      ctx.fillText(label, bx + 8, sub ? by + 11 : by + bh / 2);
      if (sub) {
        ctx.font = '500 10px "Inter", sans-serif';
        ctx.fillStyle = '#cbd5e1';
        ctx.fillText(sub, bx + 8, by + 24);
      }
    }
    ctx.restore();
  }

  function drawCard(ctx, x, y, w, h, title, body, accent, alpha) {
    ctx.save();
    ctx.globalAlpha = clamp(alpha, 0, 1);
    ctx.fillStyle = 'rgba(15, 23, 42, 0.86)';
    ctx.strokeStyle = accent || '#38bdf8';
    ctx.lineWidth = 1.5;
    ctx.beginPath();
    ctx.roundRect(x, y, w, h, 10);
    ctx.fill();
    ctx.stroke();

    ctx.fillStyle = accent || '#38bdf8';
    ctx.font = '700 13px "Inter", sans-serif';
    ctx.textAlign = 'left';
    ctx.textBaseline = 'top';
    ctx.fillText(title, x + 14, y + 10);

    ctx.fillStyle = '#e2e8f0';
    ctx.font = '500 12px "Inter", sans-serif';
    String(body || '').split('\n').forEach((ln, idx) => {
      ctx.fillText(ln, x + 14, y + 31 + idx * 17);
    });
    ctx.restore();
  }

  function drawImageCentered(ctx, key, cx, cy, maxW, maxH, floatAmp, t, glowColor) {
    const im = IMG_CACHE[key];
    if (!im || !im.complete || !im.naturalWidth) return null;
    const sc = Math.min(maxW / im.naturalWidth, maxH / im.naturalHeight);
    const dw = im.naturalWidth * sc;
    const dh = im.naturalHeight * sc;
    const dy = Math.sin(t * 1.5) * (floatAmp || 4);
    ctx.save();
    const grad = ctx.createRadialGradient(cx, cy, dw * 0.08, cx, cy, dw * 0.65);
    grad.addColorStop(0, glowColor || 'rgba(56, 189, 248, 0.22)');
    grad.addColorStop(1, 'rgba(0, 0, 0, 0)');
    ctx.fillStyle = grad;
    ctx.beginPath(); ctx.arc(cx, cy, dw * 0.65, 0, Math.PI * 2); ctx.fill();
    ctx.drawImage(im, cx - dw / 2, cy - dh / 2 + dy, dw, dh);
    ctx.restore();
    return { x: cx - dw / 2, y: cy - dh / 2 + dy, w: dw, h: dh };
  }

  // Reusable Cartesian Grid Renderer
  function drawCartesianGrid(ctx, gx, gy, gw, gh, xMin, xMax, yMin, yMax) {
    const toPxX = (x) => gx + ((x - xMin) / (xMax - xMin)) * gw;
    const toPxY = (y) => gy + gh - ((y - yMin) / (yMax - yMin)) * gh;
    const ox = toPxX(0), oy = toPxY(0);

    ctx.save();
    ctx.fillStyle = 'rgba(10, 18, 30, 0.78)';
    ctx.strokeStyle = 'rgba(148, 163, 184, 0.22)';
    ctx.lineWidth = 1;
    ctx.beginPath();
    ctx.roundRect(gx, gy, gw, gh, 10);
    ctx.fill();
    ctx.stroke();

    // Grid lines
    for (let x = Math.ceil(xMin); x <= Math.floor(xMax); x++) {
      const px = toPxX(x);
      ctx.strokeStyle = x === 0 ? '#10b981' : 'rgba(148, 163, 184, 0.14)';
      ctx.lineWidth = x === 0 ? 2.2 : 1;
      ctx.beginPath(); ctx.moveTo(px, gy + 8); ctx.lineTo(px, gy + gh - 8); ctx.stroke();
      if (x !== 0) {
        ctx.fillStyle = '#94a3b8';
        ctx.font = '600 10.5px "Inter", sans-serif';
        ctx.textAlign = 'center';
        ctx.fillText(String(x), px, clamp(oy + 13, gy + 14, gy + gh - 6));
      }
    }
    for (let y = Math.ceil(yMin); y <= Math.floor(yMax); y++) {
      const py = toPxY(y);
      ctx.strokeStyle = y === 0 ? '#38bdf8' : 'rgba(148, 163, 184, 0.14)';
      ctx.lineWidth = y === 0 ? 2.2 : 1;
      ctx.beginPath(); ctx.moveTo(gx + 8, py); ctx.lineTo(gx + gw - 8, py); ctx.stroke();
      if (y !== 0) {
        ctx.fillStyle = '#94a3b8';
        ctx.font = '600 10.5px "Inter", sans-serif';
        ctx.textAlign = 'right';
        ctx.fillText(String(y), clamp(ox - 6, gx + 20, gx + gw - 10), py + 3);
      }
    }

    // Axis labels
    ctx.fillStyle = '#38bdf8';
    ctx.font = '700 12px "Inter", sans-serif';
    ctx.textAlign = 'right';
    ctx.fillText('x-axis →', gx + gw - 10, clamp(oy - 10, gy + 16, gy + gh - 18));

    ctx.fillStyle = '#10b981';
    ctx.textAlign = 'left';
    ctx.fillText('↑ y-axis', clamp(ox + 8, gx + 10, gx + gw - 60), gy + 18);

    ctx.restore();
    return { toPxX, toPxY, ox, oy };
  }

  // Scene 1: Real-life Coordinates (Cinema, Chess, GPS)
  function drawIntroRealLife(ctx, vx, vy, vw, vh, prog, t) {
    const cards = [
      {
        title: '1. CINEMA HALL SEAT',
        sub: 'Row G, Seat 12  →  (12, G)',
        accent: '#fbbf24',
        kind: 'cinema'
      },
      {
        title: '2. CHESSBOARD SQUARE',
        sub: 'File e, Rank 4  →  (e, 4)',
        accent: '#38bdf8',
        kind: 'chess'
      },
      {
        title: '3. GOOGLE MAPS / GPS',
        sub: 'Longitude & Latitude  →  (x, y)',
        accent: '#10b981',
        kind: 'gps'
      }
    ];
    const cw = (vw - 48) / 3;
    const ch = vh - 30;
    cards.forEach((cd, idx) => {
      const cx = vx + 8 + idx * (cw + 16);
      const cy = vy + 10;
      const al = easeOut((prog - idx * 0.14) * 2.1);
      ctx.save();
      ctx.globalAlpha = clamp(al, 0, 1);
      ctx.fillStyle = 'rgba(15, 23, 42, 0.85)';
      ctx.strokeStyle = cd.accent;
      ctx.lineWidth = 1.6;
      ctx.beginPath(); ctx.roundRect(cx, cy, cw, ch, 12); ctx.fill(); ctx.stroke();

      ctx.fillStyle = cd.accent;
      ctx.font = '700 14px "Inter", sans-serif';
      ctx.textAlign = 'center';
      ctx.fillText(cd.title, cx + cw / 2, cy + 22);

      // Draw mini interactive visual inside each card
      const gx = cx + 28, gy = cy + 62, gw = cw - 56, gh = ch - 135;
      if (cd.kind === 'cinema') {
        const cols = 6, rows = 5;
        const sw = gw / cols, sh = gh / rows;
        for (let r = 0; r < rows; r++) {
          for (let c = 0; c < cols; c++) {
            const isTarget = r === 2 && c === 3;
            ctx.fillStyle = isTarget ? '#fbbf24' : 'rgba(148, 163, 184, 0.22)';
            ctx.beginPath();
            ctx.roundRect(gx + c * sw + 4, gy + r * sh + 4, sw - 8, sh - 8, 4);
            ctx.fill();
            if (isTarget) {
              drawCirclePoint(ctx, gx + c * sw + sw / 2, gy + r * sh + sh / 2, 'G-12', '', '#fbbf24', t, 0);
            }
          }
        }
      } else if (cd.kind === 'chess') {
        const n = 5, sq = Math.min(gw, gh) / n;
        const bx = cx + (cw - sq * n) / 2;
        for (let r = 0; r < n; r++) {
          for (let c = 0; c < n; c++) {
            const isTarget = r === 1 && c === 3;
            ctx.fillStyle = isTarget ? '#38bdf8' : ((r + c) % 2 === 0 ? 'rgba(226,232,240,0.22)' : 'rgba(15,23,42,0.9)');
            ctx.fillRect(bx + c * sq, gy + r * sq, sq, sq);
            if (isTarget) {
              drawCirclePoint(ctx, bx + c * sq + sq / 2, gy + r * sq + sq / 2, 'e4', '', '#38bdf8', t, 1.2);
            }
          }
        }
      } else {
        const g = drawCartesianGrid(ctx, gx, gy, gw, gh, -3, 3, -3, 3);
        const px = g.toPxX(2), py = g.toPxY(1.5);
        ctx.strokeStyle = '#10b981'; ctx.setLineDash([4, 4]); ctx.lineWidth = 1.5;
        ctx.beginPath(); ctx.moveTo(px, g.oy); ctx.lineTo(px, py); ctx.lineTo(g.ox, py); ctx.stroke();
        ctx.setLineDash([]);
        drawCirclePoint(ctx, px, py, 'GPS Pin', '(2, 1.5)', '#10b981', t, 2.4);
      }

      ctx.fillStyle = '#f8fafc';
      ctx.font = '700 13px "Inter", sans-serif';
      ctx.textAlign = 'center';
      ctx.fillText(cd.sub, cx + cw / 2, cy + ch - 28);
      ctx.restore();
    });
  }

  // Scene 2: History Timeline + 3D Astrolabe/Grid
  function drawHistoryTimeline3D(ctx, vx, vy, vw, vh, prog, t) {
    drawImageCentered(ctx, 'history3d', vx + vw * 0.25, vy + vh * 0.50, vw * 0.46, vh * 0.88, 4, t, 'rgba(251, 191, 36, 0.24)');

    const rx = vx + vw * 0.51;
    const rw = vw * 0.47;
    const items = [
      { yr: '2500 BCE • SINDHU-SARASVATĪ', b: '10 m N–S & E–W grid streets; Baudhāyana (800 BCE) N–S/E–W geometry', c: '#fbbf24' },
      { yr: '499 CE • UJJAYINĪ & ĀRYABHAṬA', b: 'Central meridian (Ozine/Arin); Celestial Coordinates & sines', c: '#38bdf8' },
      { yr: '628 CE • BRAHMAGUPTA', b: 'Formalised Zero (Origin) & Negative Numbers (4 Quadrants)', c: '#10b981' },
      { yr: '1637 CE • DESCARTES & FERMAT', b: 'Al-Bīrūnī & Ömar Khayyām → Descartes linked Algebra + Geometry', c: '#c084fc' }
    ];
    items.forEach((it, idx) => {
      const iy = vy + 18 + idx * 96;
      const al = easeOut((prog - idx * 0.14) * 2.1);
      drawCard(ctx, rx, iy, rw, 84, it.yr, it.b, it.c, al);
    });
  }

  // Scene 3: Reiaan's Room 3D + 2D Map (Fig. 1.1)
  function drawReiaanRoom3D(ctx, vx, vy, vw, vh, prog, t) {
    drawImageCentered(ctx, 'room3d', vx + vw * 0.26, vy + vh * 0.50, vw * 0.48, vh * 0.86, 4, t, 'rgba(56, 189, 248, 0.22)');

    const rx = vx + vw * 0.53;
    const rw = vw * 0.45;
    drawCard(ctx, rx, vy + 18, rw, 95,
      'SHALINI’S TACTILE MAP (FIG. 1.1)',
      '• Scale: 1 cm = 1 foot\n• Pins mark corners + thick wool connects edges\n• Helps Reiaan feel room positions with fingers',
      '#fbbf24', 1
    );
    drawCard(ctx, rx, vy + 128, rw, 108,
      'EXACT ROOM DIMENSIONS',
      '• Bedroom: 12 ft × 10 ft\n• Bathroom: 6 ft × 9 ft (left of bedroom)\n• Wardrobe: 4 ft × 2 ft (bottom wall)',
      '#38bdf8', easeOut(prog * 1.8)
    );
    drawCard(ctx, rx, vy + 252, rw, 110,
      'WHY CAN’T WINDOWS BE MARKED?',
      '• Fig. 1.1 is ONLY a 2-D map of the FLOOR (x, y)\n• Windows sit UP on the walls (height = 3rd axis z)\n• Need 3-D coordinates (x, y, z) to mark windows!',
      '#ef4444', easeOut((prog - 0.25) * 1.8)
    );
  }

  // Scene 4: Cartesian Axes Fig. 1.2
  function drawCartesianAxesFig12(ctx, vx, vy, vw, vh, prog, t) {
    const gw = vw * 0.58, gh = vh - 16;
    const g = drawCartesianGrid(ctx, vx + 8, vy + 8, gw, gh, -7, 7, -5, 5);

    const pts = [
      { x: 0, y: 0, lbl: 'O (0, 0)', sub: 'Origin', col: '#fbbf24', at: 0.0 },
      { x: 4.5, y: 0, lbl: 'B (4.5, 0)', sub: 'On x-axis (+)', col: '#38bdf8', at: 0.2 },
      { x: -2.9, y: 0, lbl: 'E (−2.9, 0)', sub: 'On x-axis (−)', col: '#ef4444', at: 0.35 },
      { x: 0, y: 4, lbl: 'H (0, 4)', sub: 'On y-axis (+)', col: '#10b981', at: 0.5 },
      { x: 0, y: -4.5, lbl: 'G (0, −4.5)', sub: 'On y-axis (−)', col: '#c084fc', at: 0.65 }
    ];
    pts.forEach((p, i) => {
      if (prog >= p.at) {
        drawCirclePoint(ctx, g.toPxX(p.x), g.toPxY(p.y), p.lbl, p.sub, p.col, t, i * 1.1);
      }
    });

    const rx = vx + gw + 24;
    const rw = vw - gw - 32;
    drawCard(ctx, rx, vy + 16, rw, 86, 'ORIGIN O (0, 0)', 'Intersection of horizontal x-axis\nand vertical y-axis.', '#fbbf24', 1);
    drawCard(ctx, rx, vy + 116, rw, 94, 'POINT ON X-AXIS: (x, 0)', 'y-coordinate is ALWAYS 0.\nx > 0 → right of O | x < 0 → left of O.', '#38bdf8', easeOut((prog - 0.15) * 2));
    drawCard(ctx, rx, vy + 224, rw, 94, 'POINT ON Y-AXIS: (0, y)', 'x-coordinate is ALWAYS 0.\ny > 0 → above O | y < 0 → below O.', '#10b981', easeOut((prog - 0.35) * 2));
    drawCard(ctx, rx, vy + 332, rw, 64, 'NOTATION', 'Drop "=" sign: write P = (x, y) as P(x, y).', '#c084fc', easeOut((prog - 0.55) * 2));
  }

  // Scene 5: Exercise Set 1.1 Interactive Fig. 1.3 (supports both wide & Q&A right pane)
  function drawExercise11Fig13(ctx, vx, vy, vw, vh, prog, t) {
    const gw = vw;
    const gh = vh - 68;
    const g = drawCartesianGrid(ctx, vx + 4, vy + 4, gw - 8, gh, -1, 13, -1, 11);

    // Draw room O(0,0)-A(12,0)-B(12,10)-C(0,10)
    ctx.save();
    ctx.strokeStyle = '#94a3b8';
    ctx.lineWidth = 2.4;
    ctx.strokeRect(g.toPxX(0), g.toPxY(10), g.toPxX(12) - g.toPxX(0), g.toPxY(0) - g.toPxY(10));

    // Wardrobe W1(3,0) to W2(7,0) height 2
    ctx.fillStyle = 'rgba(245, 158, 11, 0.25)';
    ctx.strokeStyle = '#f59e0b';
    ctx.lineWidth = 1.6;
    ctx.fillRect(g.toPxX(3), g.toPxY(2), g.toPxX(7) - g.toPxX(3), g.toPxY(0) - g.toPxY(2));
    ctx.strokeRect(g.toPxX(3), g.toPxY(2), g.toPxX(7) - g.toPxX(3), g.toPxY(0) - g.toPxY(2));
    ctx.fillStyle = '#fbbf24'; ctx.font = '600 10.5px "Inter", sans-serif'; ctx.textAlign = 'center';
    ctx.fillText('Wardrobe', g.toPxX(5), g.toPxY(1));

    // Bed (1,5) to (6,8)
    ctx.fillStyle = 'rgba(56, 189, 248, 0.18)';
    ctx.strokeStyle = '#38bdf8';
    ctx.fillRect(g.toPxX(1), g.toPxY(8), g.toPxX(6) - g.toPxX(1), g.toPxY(5) - g.toPxY(8));
    ctx.strokeRect(g.toPxX(1), g.toPxY(8), g.toPxX(6) - g.toPxX(1), g.toPxY(5) - g.toPxY(8));
    ctx.fillStyle = '#38bdf8';
    ctx.fillText('Bed', g.toPxX(3.5), g.toPxY(6.5));

    // Highlight Room Door D1(7.5, 0) to R1(11.5, 0)
    ctx.strokeStyle = '#10b981'; ctx.lineWidth = 5;
    ctx.beginPath(); ctx.moveTo(g.toPxX(7.5), g.toPxY(0)); ctx.lineTo(g.toPxX(11.5), g.toPxY(0)); ctx.stroke();

    // Highlight Bathroom Door B1(0, 1.5) to B2(0, 4)
    ctx.strokeStyle = '#f472b6'; ctx.lineWidth = 5;
    ctx.beginPath(); ctx.moveTo(g.toPxX(0), g.toPxY(1.5)); ctx.lineTo(g.toPxX(0), g.toPxY(4)); ctx.stroke();
    ctx.restore();

    drawCirclePoint(ctx, g.toPxX(7.5), g.toPxY(0), 'D₁(7.5,0)', '', '#10b981', t, 0);
    drawCirclePoint(ctx, g.toPxX(11.5), g.toPxY(0), 'R₁(11.5,0)', '', '#10b981', t, 1.0);
    drawCirclePoint(ctx, g.toPxX(0), g.toPxY(1.5), 'B₁(0,1.5)', '', '#f472b6', t, 2.0);
    drawCirclePoint(ctx, g.toPxX(0), g.toPxY(4), 'B₂(0,4)', '', '#f472b6', t, 3.0);

    // Summary strip at bottom of graph
    drawCard(ctx, vx + 4, vy + gh + 10, gw - 8, 54,
      'ROOM DOOR: 11.5 − 7.5 = 4 ft (Wheelchair OK ✔)',
      'BATHROOM DOOR: 4 − 1.5 = 2.5 ft (Narrower ✔)',
      '#10b981', 1
    );
  }

  // Scene 6 (Part 2): Four Quadrants Fig. 1.4 (Manim-grade spacious graph)
  function drawQuadrantsFig14(ctx, vx, vy, vw, vh, prog, t) {
    const gh = vh - 28;
    const g = drawCartesianGrid(ctx, vx + 4, vy + 4, vw - 8, gh, -7, 7, -6, 6);

    const quads = [
      { x0: g.ox, y0: g.yMinPx, w: g.xMaxPx - g.ox, h: g.oy - g.yMinPx, col: 'rgba(16, 185, 129, 0.07)', lbl: 'Q I (+, +)', lx: 3.5, ly: 4.2, tc: '#10b981' },
      { x0: g.xMinPx, y0: g.yMinPx, w: g.ox - g.xMinPx, h: g.oy - g.yMinPx, col: 'rgba(56, 189, 248, 0.07)', lbl: 'Q II (−, +)', lx: -3.5, ly: 4.2, tc: '#38bdf8' },
      { x0: g.xMinPx, y0: g.oy, w: g.ox - g.xMinPx, h: g.yMaxPx - g.oy, col: 'rgba(251, 191, 36, 0.07)', lbl: 'Q III (−, −)', lx: -3.5, ly: -4.2, tc: '#fbbf24' },
      { x0: g.ox, y0: g.oy, w: g.xMaxPx - g.ox, h: g.yMaxPx - g.oy, col: 'rgba(192, 132, 252, 0.07)', lbl: 'Q IV (+, −)', lx: 3.5, ly: -4.2, tc: '#c084fc' }
    ];
    ctx.save();
    quads.forEach(q => {
      ctx.fillStyle = q.col;
      ctx.fillRect(q.x0, q.y0, q.w, q.h);
      ctx.fillStyle = q.tc;
      ctx.font = '800 13px "Inter", sans-serif';
      ctx.textAlign = 'center';
      ctx.fillText(q.lbl, g.toPxX(q.lx), g.toPxY(q.ly));
    });
    ctx.restore();

    const pts = [
      { x: 4, y: 2, lbl: 'P(4, 2)', sub: 'Q I', col: '#10b981', at: 0.0 },
      { x: -5, y: 3, lbl: 'Q(−5, 3)', sub: 'Q II', col: '#38bdf8', at: 0.15 },
      { x: -4, y: -3, lbl: 'R(−4, −3)', sub: 'Q III', col: '#fbbf24', at: 0.30 },
      { x: 3, y: -5, lbl: 'S(3, −5)', sub: 'Q IV', col: '#c084fc', at: 0.45 }
    ];
    pts.forEach((p, i) => {
      if (prog >= p.at) {
        const px = g.toPxX(p.x), py = g.toPxY(p.y);
        ctx.save();
        ctx.strokeStyle = p.col; ctx.setLineDash([4, 4]); ctx.lineWidth = 1.4;
        ctx.beginPath(); ctx.moveTo(px, g.oy); ctx.lineTo(px, py); ctx.lineTo(g.ox, py); ctx.stroke();
        ctx.restore();
        drawCirclePoint(ctx, px, py, p.lbl, p.sub, p.col, t, i * 0.9);
      }
    });

    ctx.save();
    ctx.fillStyle = '#94a3b8'; ctx.font = '600 12px "Kalam", cursive'; ctx.textAlign = 'center';
    ctx.fillText('Order Matters: Q(−5, 3) ≠ S(3, −5)  |  Axes: (x, 0) & (0, y)', vx + vw / 2, vy + vh - 8);
    ctx.restore();
  }

  // Scene 7 (Part 2): Ex 1.2 Study Table & Bathroom Door Swing (Bedroom Q I)
  function drawEx12TableDoor(ctx, vx, vy, vw, vh, prog, t) {
    const gh = vh - 28;
    const g = drawCartesianGrid(ctx, vx + 4, vy + 4, vw - 8, gh, -1, 13, -1, 11);

    ctx.save();
    ctx.strokeStyle = '#94a3b8'; ctx.lineWidth = 2.2;
    ctx.strokeRect(g.toPxX(0), g.toPxY(10), g.toPxX(12) - g.toPxX(0), g.toPxY(0) - g.toPxY(10));

    ctx.fillStyle = 'rgba(245, 158, 11, 0.25)'; ctx.strokeStyle = '#f59e0b'; ctx.lineWidth = 1.6;
    ctx.fillRect(g.toPxX(3), g.toPxY(2), g.toPxX(7) - g.toPxX(3), g.toPxY(0) - g.toPxY(2));
    ctx.strokeRect(g.toPxX(3), g.toPxY(2), g.toPxX(7) - g.toPxX(3), g.toPxY(0) - g.toPxY(2));
    ctx.fillStyle = '#fbbf24'; ctx.font = '700 10.5px "Inter", sans-serif'; ctx.textAlign = 'center';
    ctx.fillText('Wardrobe (x: 3..7)', g.toPxX(5), g.toPxY(1));

    ctx.fillStyle = 'rgba(56, 189, 248, 0.16)'; ctx.strokeStyle = '#38bdf8';
    ctx.fillRect(g.toPxX(1), g.toPxY(8), g.toPxX(6) - g.toPxX(1), g.toPxY(5) - g.toPxY(8));
    ctx.strokeRect(g.toPxX(1), g.toPxY(8), g.toPxX(6) - g.toPxX(1), g.toPxY(5) - g.toPxY(8));
    ctx.fillStyle = '#38bdf8'; ctx.fillText('Bed', g.toPxX(3.5), g.toPxY(6.5));

    ctx.fillStyle = 'rgba(16, 185, 129, 0.28)'; ctx.strokeStyle = '#10b981'; ctx.lineWidth = 2;
    ctx.fillRect(g.toPxX(8), g.toPxY(9), g.toPxX(11) - g.toPxX(8), g.toPxY(7) - g.toPxY(9));
    ctx.strokeRect(g.toPxX(8), g.toPxY(9), g.toPxX(11) - g.toPxX(8), g.toPxY(7) - g.toPxY(9));
    ctx.fillStyle = '#10b981'; ctx.fillText('Table 3×2', g.toPxX(9.5), g.toPxY(8));

    const hx = g.toPxX(0), hy = g.toPxY(1.5);
    const rxPx = g.toPxX(2.5) - g.toPxX(0);
    const ryPx = g.toPxY(1.5) - g.toPxY(4);
    ctx.strokeStyle = '#f472b6'; ctx.lineWidth = 2; ctx.setLineDash([4, 3]);
    ctx.beginPath();
    ctx.ellipse(hx, hy, rxPx, ryPx, 0, -Math.PI / 2, 0);
    ctx.stroke();
    ctx.setLineDash([]);
    ctx.fillStyle = 'rgba(244, 114, 182, 0.14)';
    ctx.beginPath(); ctx.moveTo(hx, hy);
    ctx.ellipse(hx, hy, rxPx, ryPx, 0, -Math.PI / 2, 0);
    ctx.closePath(); ctx.fill();
    ctx.restore();

    drawCirclePoint(ctx, g.toPxX(8), g.toPxY(9), '(8,9)', '', '#10b981', t, 0);
    drawCirclePoint(ctx, g.toPxX(11), g.toPxY(9), '(11,9)', '', '#10b981', t, 0.5);
    drawCirclePoint(ctx, g.toPxX(11), g.toPxY(7), '(11,7)', '', '#10b981', t, 1.0);
    drawCirclePoint(ctx, g.toPxX(8), g.toPxY(7), '4th (8,7)', '', '#fbbf24', t, 1.5);
    drawCirclePoint(ctx, g.toPxX(0), g.toPxY(1.5), 'B₁(0,1.5)', '', '#f472b6', t, 2.0);
    drawCirclePoint(ctx, g.toPxX(2.5), g.toPxY(1.5), '2.5<3', '', '#f472b6', t, 2.5);

    ctx.save();
    ctx.fillStyle = '#94a3b8'; ctx.font = '600 12px "Kalam", cursive'; ctx.textAlign = 'center';
    ctx.fillText('Table 4th foot = (8, 7) | Door swing 2.5 ft < 3 ft ⇒ NO HIT ✔', vx + vw / 2, vy + vh - 8);
    ctx.restore();
  }

  // Scene 8 (Part 2): Ex 1.2 Bathroom (Q II) & Dining Room (Q III/IV) Fig. 1.5
  function drawEx12BathDining(ctx, vx, vy, vw, vh, prog, t) {
    const gh = vh - 28;
    const g = drawCartesianGrid(ctx, vx + 4, vy + 4, vw - 8, gh, -8, 14, -17, 12);

    ctx.save();
    ctx.fillStyle = 'rgba(56, 189, 248, 0.12)'; ctx.strokeStyle = '#38bdf8'; ctx.lineWidth = 2;
    ctx.fillRect(g.toPxX(-6), g.toPxY(10), g.toPxX(0) - g.toPxX(-6), g.toPxY(0) - g.toPxY(10));
    ctx.strokeRect(g.toPxX(-6), g.toPxY(10), g.toPxX(0) - g.toPxX(-6), g.toPxY(0) - g.toPxY(10));

    ctx.fillStyle = 'rgba(16, 185, 129, 0.25)'; ctx.strokeStyle = '#10b981';
    ctx.fillRect(g.toPxX(-6), g.toPxY(10), g.toPxX(-3) - g.toPxX(-6), g.toPxY(6) - g.toPxY(10));
    ctx.strokeRect(g.toPxX(-6), g.toPxY(10), g.toPxX(-3) - g.toPxX(-6), g.toPxY(6) - g.toPxY(10));
    ctx.fillStyle = '#10b981'; ctx.font = '700 10px "Inter", sans-serif'; ctx.textAlign = 'center';
    ctx.fillText('SHWR', g.toPxX(-4.5), g.toPxY(8));

    ctx.fillStyle = 'rgba(251, 191, 36, 0.25)'; ctx.strokeStyle = '#fbbf24';
    ctx.fillRect(g.toPxX(-6), g.toPxY(2), g.toPxX(-3) - g.toPxX(-6), g.toPxY(0) - g.toPxY(2));
    ctx.strokeRect(g.toPxX(-6), g.toPxY(2), g.toPxX(-3) - g.toPxX(-6), g.toPxY(0) - g.toPxY(2));
    ctx.fillStyle = 'rgba(192, 132, 252, 0.25)'; ctx.strokeStyle = '#c084fc';
    ctx.fillRect(g.toPxX(-6), g.toPxY(5.5), g.toPxX(-4) - g.toPxX(-6), g.toPxY(2.5) - g.toPxY(5.5));
    ctx.strokeRect(g.toPxX(-6), g.toPxY(5.5), g.toPxX(-4) - g.toPxX(-6), g.toPxY(2.5) - g.toPxY(5.5));

    ctx.strokeStyle = '#64748b'; ctx.lineWidth = 1.6;
    ctx.strokeRect(g.toPxX(0), g.toPxY(10), g.toPxX(12) - g.toPxX(0), g.toPxY(0) - g.toPxY(10));
    ctx.fillStyle = '#94a3b8'; ctx.fillText('Bedroom', g.toPxX(6), g.toPxY(5));

    ctx.fillStyle = 'rgba(244, 114, 182, 0.10)'; ctx.strokeStyle = '#f472b6'; ctx.lineWidth = 2;
    ctx.fillRect(g.toPxX(-6), g.toPxY(0), g.toPxX(12) - g.toPxX(-6), g.toPxY(-15) - g.toPxY(0));
    ctx.strokeRect(g.toPxX(-6), g.toPxY(0), g.toPxX(12) - g.toPxX(-6), g.toPxY(-15) - g.toPxY(0));

    ctx.fillStyle = 'rgba(251, 191, 36, 0.30)'; ctx.strokeStyle = '#fbbf24';
    ctx.fillRect(g.toPxX(0.5), g.toPxY(-6), g.toPxX(5.5) - g.toPxX(0.5), g.toPxY(-9) - g.toPxY(-6));
    ctx.strokeRect(g.toPxX(0.5), g.toPxY(-6), g.toPxX(5.5) - g.toPxX(0.5), g.toPxY(-9) - g.toPxY(-6));
    ctx.fillStyle = '#fbbf24'; ctx.fillText('Table 5×3', g.toPxX(3), g.toPxY(-7.5));
    ctx.restore();

    drawCirclePoint(ctx, g.toPxX(-6), g.toPxY(10), 'R(−6,10)', '', '#38bdf8', t, 0);
    drawCirclePoint(ctx, g.toPxX(-6), g.toPxY(0), 'P(−6,0)', '', '#38bdf8', t, 0.6);
    drawCirclePoint(ctx, g.toPxX(12), g.toPxY(0), 'A(12,0)', '', '#f472b6', t, 1.2);
    drawCirclePoint(ctx, g.toPxX(-6), g.toPxY(-15), 'D₁(−6,−15)', '', '#f472b6', t, 1.8);
    drawCirclePoint(ctx, g.toPxX(12), g.toPxY(-15), 'D₂(12,−15)', '', '#f472b6', t, 2.4);
    drawCirclePoint(ctx, g.toPxX(3), g.toPxY(-7.5), '(3,−7.5)', '', '#fbbf24', t, 3.0);

    ctx.save();
    ctx.fillStyle = '#94a3b8'; ctx.font = '600 12px "Kalam", cursive'; ctx.textAlign = 'center';
    ctx.fillText('Bathroom (Q II) + 18×15 Dining Room (Q III/IV) | Table Centre (3, −7.5)', vx + vw / 2, vy + vh - 8);
    ctx.restore();
  }

  // Scene 9 (Part 3): Triangle ADM Fig. 1.6 & Fig. 1.7
  function drawDistanceAdmFig1617(ctx, vx, vy, vw, vh, prog, t) {
    const gh = vh - 28;
    const g = drawCartesianGrid(ctx, vx + 4, vy + 4, vw - 8, gh, -1, 11, -1, 8);

    const ax = g.toPxX(3), ay = g.toPxY(4);
    const dx = g.toPxX(7), dy = g.toPxY(1);
    const mx = g.toPxX(9), my = g.toPxY(6);
    const cxp = g.toPxX(3), cyp = g.toPxY(1);

    ctx.save();
    ctx.fillStyle = 'rgba(16, 185, 129, 0.12)';
    ctx.strokeStyle = '#10b981'; ctx.lineWidth = 2.4;
    ctx.beginPath(); ctx.moveTo(ax, ay); ctx.lineTo(dx, dy); ctx.lineTo(mx, my); ctx.closePath();
    ctx.fill(); ctx.stroke();

    ctx.strokeStyle = '#fbbf24'; ctx.setLineDash([5, 4]); ctx.lineWidth = 1.8;
    ctx.beginPath(); ctx.moveTo(ax, ay); ctx.lineTo(cxp, cyp); ctx.lineTo(dx, dy); ctx.stroke();
    ctx.setLineDash([]);

    ctx.strokeStyle = '#fbbf24'; ctx.lineWidth = 1.5;
    ctx.strokeRect(cxp, cyp - 11, 11, 11);

    ctx.fillStyle = '#fbbf24'; ctx.font = '700 12px "Inter", sans-serif'; ctx.textAlign = 'center';
    ctx.fillText('AC = 3', cxp - 26, (ay + cyp) / 2);
    ctx.fillText('CD = 4', (cxp + dx) / 2, cyp + 16);
    ctx.fillStyle = '#38bdf8';
    ctx.fillText('AD = 5', (ax + dx) / 2 + 18, (ay + dy) / 2 - 8);
    ctx.fillStyle = '#10b981';
    ctx.fillText('DM = √29', (dx + mx) / 2 + 28, (dy + my) / 2);
    ctx.fillText('MA = √40', (ax + mx) / 2 - 12, (ay + my) / 2 - 14);
    ctx.restore();

    drawCirclePoint(ctx, ax, ay, 'A(3,4)', '', '#fbbf24', t, 0);
    drawCirclePoint(ctx, dx, dy, 'D(7,1)', '', '#38bdf8', t, 0.7);
    drawCirclePoint(ctx, mx, my, 'M(9,6)', '', '#10b981', t, 1.4);
    drawCirclePoint(ctx, cxp, cyp, 'C(3,1)', '', '#c084fc', t, 2.1);

    ctx.save();
    ctx.fillStyle = '#94a3b8'; ctx.font = '600 12px "Kalam", cursive'; ctx.textAlign = 'center';
    ctx.fillText('AD = √(4² + 3²) = 5  |  DM = √29  |  MA = √40', vx + vw / 2, vy + vh - 8);
    ctx.restore();
  }

  // Scene 10 (Part 3): General Distance Formula Fig. 1.8
  function drawDistanceFormulaFig18(ctx, vx, vy, vw, vh, prog, t) {
    const gw = vw * 0.56, gh = vh - 16;
    const g = drawCartesianGrid(ctx, vx + 4, vy + 4, gw - 8, gh, -1, 10, -1, 8);

    const ax = g.toPxX(2), ay = g.toPxY(6);
    const dx = g.toPxX(8), dy = g.toPxY(2);
    const fx = g.toPxX(2), fy = g.toPxY(2);

    ctx.save();
    // Right triangle AFD
    ctx.fillStyle = 'rgba(56, 189, 248, 0.12)';
    ctx.beginPath(); ctx.moveTo(ax, ay); ctx.lineTo(fx, fy); ctx.lineTo(dx, dy); ctx.closePath(); ctx.fill();

    // Legs
    ctx.strokeStyle = '#fbbf24'; ctx.setLineDash([5, 4]); ctx.lineWidth = 2;
    ctx.beginPath(); ctx.moveTo(ax, ay); ctx.lineTo(fx, fy); ctx.lineTo(dx, dy); ctx.stroke();
    ctx.setLineDash([]);

    // Right-angle box at F
    ctx.strokeStyle = '#fbbf24'; ctx.lineWidth = 1.6;
    ctx.strokeRect(fx, fy - 12, 12, 12);

    // Hypotenuse AD
    ctx.strokeStyle = '#10b981'; ctx.lineWidth = 3.2;
    ctx.beginPath(); ctx.moveTo(ax, ay); ctx.lineTo(dx, dy); ctx.stroke();

    ctx.fillStyle = '#fbbf24'; ctx.font = '700 13px "Inter", sans-serif'; ctx.textAlign = 'center';
    ctx.fillText('y₂ − y₁', fx - 28, (ay + fy) / 2);
    ctx.fillText('x₂ − x₁', (fx + dx) / 2, fy + 18);
    ctx.fillStyle = '#10b981';
    ctx.fillText('√((x₂−x₁)² + (y₂−y₁)²)', (ax + dx) / 2 + 48, (ay + dy) / 2 - 14);
    ctx.restore();

    drawCirclePoint(ctx, ax, ay, 'A(x₁, y₁)', '', '#38bdf8', t, 0);
    drawCirclePoint(ctx, dx, dy, 'D(x₂, y₂)', '', '#38bdf8', t, 0.8);
    drawCirclePoint(ctx, fx, fy, 'F(x₁, y₂)', '', '#fbbf24', t, 1.6);

    const rx = vx + gw + 14, rw = vw - gw - 18;
    drawCard(ctx, rx, vy + 16, rw, 95,
      '1. FORM RIGHT TRIANGLE AFD',
      'Corner F shares x₁ with A and y₂ with D:\nF(x₁, y₂), right angle at F.',
      '#fbbf24', 1
    );
    drawCard(ctx, rx, vy + 126, rw, 95,
      '2. HORIZONTAL & VERTICAL LEGS',
      'FD = |x₂ − x₁|  (along x-axis)\nAF = |y₂ − y₁|  (along y-axis)',
      '#38bdf8', easeOut((prog - 0.15) * 2)
    );
    drawCard(ctx, rx, vy + 236, rw, 105,
      '3. DISTANCE FORMULA',
      'AD = √((x₂ − x₁)² + (y₂ − y₁)²)\nSquares erase negative signs ⇒ ALWAYS ≥ 0!',
      '#10b981', easeOut((prog - 0.35) * 2)
    );
  }

  // Scene 11 (Part 3): Reflection in y-Axis Fig. 1.9
  function drawReflectionFig19(ctx, vx, vy, vw, vh, prog, t) {
    const gh = vh - 28;
    const g = drawCartesianGrid(ctx, vx + 4, vy + 4, vw - 8, gh, -10, 10, -1, 8);

    ctx.save();
    ctx.fillStyle = 'rgba(16, 185, 129, 0.14)'; ctx.strokeStyle = '#10b981'; ctx.lineWidth = 2.2;
    ctx.beginPath();
    ctx.moveTo(g.toPxX(3), g.toPxY(4)); ctx.lineTo(g.toPxX(7), g.toPxY(1)); ctx.lineTo(g.toPxX(9), g.toPxY(6));
    ctx.closePath(); ctx.fill(); ctx.stroke();

    ctx.fillStyle = 'rgba(56, 189, 248, 0.14)'; ctx.strokeStyle = '#38bdf8'; ctx.lineWidth = 2.2;
    ctx.beginPath();
    ctx.moveTo(g.toPxX(-3), g.toPxY(4)); ctx.lineTo(g.toPxX(-7), g.toPxY(1)); ctx.lineTo(g.toPxX(-9), g.toPxY(6));
    ctx.closePath(); ctx.fill(); ctx.stroke();

    ctx.strokeStyle = 'rgba(251, 191, 36, 0.45)'; ctx.setLineDash([4, 4]); ctx.lineWidth = 1.3;
    [[3, 4], [7, 1], [9, 6]].forEach(([px, py]) => {
      ctx.beginPath(); ctx.moveTo(g.toPxX(-px), g.toPxY(py)); ctx.lineTo(g.toPxX(px), g.toPxY(py)); ctx.stroke();
    });
    ctx.setLineDash([]);
    ctx.restore();

    drawCirclePoint(ctx, g.toPxX(3), g.toPxY(4), 'A(3,4)', '', '#10b981', t, 0);
    drawCirclePoint(ctx, g.toPxX(7), g.toPxY(1), 'D(7,1)', '', '#10b981', t, 0.5);
    drawCirclePoint(ctx, g.toPxX(9), g.toPxY(6), 'M(9,6)', '', '#10b981', t, 1.0);
    drawCirclePoint(ctx, g.toPxX(-3), g.toPxY(4), "A'(−3,4)", '', '#38bdf8', t, 1.5);
    drawCirclePoint(ctx, g.toPxX(-7), g.toPxY(1), "D'(−7,1)", '', '#38bdf8', t, 2.0);
    drawCirclePoint(ctx, g.toPxX(-9), g.toPxY(6), "M'(−9,6)", '', '#38bdf8', t, 2.5);

    ctx.save();
    ctx.fillStyle = '#94a3b8'; ctx.font = '600 12px "Kalam", cursive'; ctx.textAlign = 'center';
    ctx.fillText("y-Axis Reflection: (x, y) → (−x, y) | Side lengths PRESERVED ✔", vx + vw / 2, vy + vh - 8);
    ctx.restore();
  }

  // Scene 12 (Part 4): Q3 RAMP Quadrilateral
  function drawExEndQ3Ramp(ctx, vx, vy, vw, vh, prog, t) {
    const gh = vh - 28;
    const g = drawCartesianGrid(ctx, vx + 4, vy + 4, vw - 8, gh, -7, 5, -4, 4);
    const pts = [[3, 0], [0, -2], [-5, -2], [-5, 2]];
    ctx.save();
    ctx.fillStyle = 'rgba(56, 189, 248, 0.14)'; ctx.strokeStyle = '#38bdf8'; ctx.lineWidth = 2.4;
    ctx.beginPath();
    pts.forEach(([x, y], i) => i === 0 ? ctx.moveTo(g.toPxX(x), g.toPxY(y)) : ctx.lineTo(g.toPxX(x), g.toPxY(y)));
    ctx.closePath(); ctx.fill(); ctx.stroke();
    ctx.strokeStyle = '#fbbf24'; ctx.lineWidth = 1.6;
    ctx.strokeRect(g.toPxX(-5), g.toPxY(-2) - 11, 11, 11);
    ctx.restore();
    drawCirclePoint(ctx, g.toPxX(3), g.toPxY(0), 'R(3,0)', '', '#fbbf24', t, 0);
    drawCirclePoint(ctx, g.toPxX(0), g.toPxY(-2), 'A(0,−2)', '', '#38bdf8', t, 0.5);
    drawCirclePoint(ctx, g.toPxX(-5), g.toPxY(-2), 'M(−5,−2)', '', '#10b981', t, 1.0);
    drawCirclePoint(ctx, g.toPxX(-5), g.toPxY(2), 'P(−5,2)', '', '#10b981', t, 1.5);
    ctx.save();
    ctx.fillStyle = '#94a3b8'; ctx.font = '600 12px "Kalam", cursive'; ctx.textAlign = 'center';
    ctx.fillText('AM ⊥ MP | M(−5,−2) & P(−5,2) are mirror images in x-axis ✔', vx + vw / 2, vy + vh - 8);
    ctx.restore();
  }

  // Scene 13 (Part 4): *Q6 Collinear MAG vs *Q7 Non-collinear RBC
  function drawExEndCollinear(ctx, vx, vy, vw, vh, prog, t) {
    const gh = vh - 28;
    const g = drawCartesianGrid(ctx, vx + 4, vy + 4, vw - 8, gh, -7, 8, -13, 9);
    ctx.save();
    ctx.strokeStyle = '#10b981'; ctx.lineWidth = 2.6;
    ctx.beginPath(); ctx.moveTo(g.toPxX(-3), g.toPxY(-4)); ctx.lineTo(g.toPxX(6), g.toPxY(8)); ctx.stroke();
    ctx.strokeStyle = '#ef4444'; ctx.setLineDash([4, 4]); ctx.lineWidth = 2;
    ctx.beginPath(); ctx.moveTo(g.toPxX(-5), g.toPxY(-1)); ctx.lineTo(g.toPxX(-2), g.toPxY(-5)); ctx.lineTo(g.toPxX(4), g.toPxY(-12)); ctx.stroke();
    ctx.restore();
    drawCirclePoint(ctx, g.toPxX(-3), g.toPxY(-4), 'M(−3,−4)', '', '#10b981', t, 0);
    drawCirclePoint(ctx, g.toPxX(0), g.toPxY(0), 'A(0,0)', '', '#10b981', t, 0.4);
    drawCirclePoint(ctx, g.toPxX(6), g.toPxY(8), 'G(6,8)', '', '#10b981', t, 0.8);
    drawCirclePoint(ctx, g.toPxX(-5), g.toPxY(-1), 'R(−5,−1)', '', '#ef4444', t, 1.2);
    drawCirclePoint(ctx, g.toPxX(-2), g.toPxY(-5), 'B(−2,−5)', '', '#ef4444', t, 1.6);
    drawCirclePoint(ctx, g.toPxX(4), g.toPxY(-12), 'C(4,−12)', '', '#ef4444', t, 2.0);
    ctx.save();
    ctx.fillStyle = '#94a3b8'; ctx.font = '600 12px "Kalam", cursive'; ctx.textAlign = 'center';
    ctx.fillText('MAG: 5+10=15 (Collinear ✔) | RBC: 5+√85≠√202 (Not Collinear ✘)', vx + vw / 2, vy + vh - 8);
    ctx.restore();
  }

  // Scene 14 (Part 4): *Q10 Midpoint & *Q11 Trisection
  function drawExEndMidpointTrisect(ctx, vx, vy, vw, vh, prog, t) {
    const gh = vh - 28;
    const g = drawCartesianGrid(ctx, vx + 4, vy + 4, vw - 8, gh, 0, 18, -4, 9);
    ctx.save();
    ctx.strokeStyle = '#38bdf8'; ctx.lineWidth = 2.8;
    ctx.beginPath(); ctx.moveTo(g.toPxX(4), g.toPxY(7)); ctx.lineTo(g.toPxX(16), g.toPxY(-2)); ctx.stroke();
    ctx.restore();
    drawCirclePoint(ctx, g.toPxX(4), g.toPxY(7), 'A(4,7)', '', '#fbbf24', t, 0);
    drawCirclePoint(ctx, g.toPxX(8), g.toPxY(4), 'P(8,4)', '1/3', '#10b981', t, 0.7);
    drawCirclePoint(ctx, g.toPxX(12), g.toPxY(1), 'Q(12,1)', '2/3', '#38bdf8', t, 1.4);
    drawCirclePoint(ctx, g.toPxX(16), g.toPxY(-2), 'B(16,−2)', '', '#c084fc', t, 2.1);
    ctx.save();
    ctx.fillStyle = '#94a3b8'; ctx.font = '600 12px "Kalam", cursive'; ctx.textAlign = 'center';
    ctx.fillText('Trisection: Δx/3=+4, Δy/3=−3 ⇒ P(8,4), Q(12,1) ✔', vx + vw / 2, vy + vh - 8);
    ctx.restore();
  }

  // Scene 15 (Part 4): *Q12 Circle K (r = √65)
  function drawExEndCircleK(ctx, vx, vy, vw, vh, prog, t) {
    const gh = vh - 28;
    const g = drawCartesianGrid(ctx, vx + 4, vy + 4, vw - 8, gh, -10, 10, -10, 10);
    const r = Math.sqrt(65);
    const rxPx = g.toPxX(r) - g.toPxX(0);
    const ryPx = g.toPxY(0) - g.toPxY(r);
    ctx.save();
    ctx.strokeStyle = '#fbbf24'; ctx.lineWidth = 2.4;
    ctx.fillStyle = 'rgba(251, 191, 36, 0.08)';
    ctx.beginPath(); ctx.ellipse(g.ox, g.oy, rxPx, ryPx, 0, 0, Math.PI * 2); ctx.fill(); ctx.stroke();
    ctx.restore();
    drawCirclePoint(ctx, g.toPxX(1), g.toPxY(-8), 'A(1,−8)', 'ON', '#10b981', t, 0);
    drawCirclePoint(ctx, g.toPxX(-4), g.toPxY(7), 'B(−4,7)', 'ON', '#10b981', t, 0.5);
    drawCirclePoint(ctx, g.toPxX(-7), g.toPxY(-4), 'C(−7,−4)', 'ON', '#10b981', t, 1.0);
    drawCirclePoint(ctx, g.toPxX(-5), g.toPxY(6), 'D(−5,6)', 'IN', '#38bdf8', t, 1.5);
    drawCirclePoint(ctx, g.toPxX(0), g.toPxY(9), 'E(0,9)', 'OUT', '#ef4444', t, 2.0);
    ctx.save();
    ctx.fillStyle = '#94a3b8'; ctx.font = '600 12px "Kalam", cursive'; ctx.textAlign = 'center';
    ctx.fillText('Circle K: r = √65 | D(√61) Inside, E(9) Outside ✔', vx + vw / 2, vy + vh - 8);
    ctx.restore();
  }

  // Scene 16 (Part 4): Q16 Square ABCD (Area = 10)
  function drawExEndCityPixelsSquare(ctx, vx, vy, vw, vh, prog, t) {
    const gh = vh - 28;
    const g = drawCartesianGrid(ctx, vx + 4, vy + 4, vw - 8, gh, -3, 3, -3, 3);
    const pts = [[2, 1], [-1, 2], [-2, -1], [1, -2]];
    ctx.save();
    ctx.fillStyle = 'rgba(16, 185, 129, 0.16)'; ctx.strokeStyle = '#10b981'; ctx.lineWidth = 2.6;
    ctx.beginPath();
    pts.forEach(([x, y], i) => i === 0 ? ctx.moveTo(g.toPxX(x), g.toPxY(y)) : ctx.lineTo(g.toPxX(x), g.toPxY(y)));
    ctx.closePath(); ctx.fill(); ctx.stroke();
    ctx.strokeStyle = '#fbbf24'; ctx.setLineDash([4, 4]); ctx.lineWidth = 1.6;
    ctx.beginPath(); ctx.moveTo(g.toPxX(2), g.toPxY(1)); ctx.lineTo(g.toPxX(-2), g.toPxY(-1)); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(g.toPxX(-1), g.toPxY(2)); ctx.lineTo(g.toPxX(1), g.toPxY(-2)); ctx.stroke();
    ctx.restore();
    drawCirclePoint(ctx, g.toPxX(2), g.toPxY(1), 'A(2,1)', '', '#10b981', t, 0);
    drawCirclePoint(ctx, g.toPxX(-1), g.toPxY(2), 'B(−1,2)', '', '#10b981', t, 0.5);
    drawCirclePoint(ctx, g.toPxX(-2), g.toPxY(-1), 'C(−2,−1)', '', '#10b981', t, 1.0);
    drawCirclePoint(ctx, g.toPxX(1), g.toPxY(-2), 'D(1,−2)', '', '#10b981', t, 1.5);
    ctx.save();
    ctx.fillStyle = '#94a3b8'; ctx.font = '600 12px "Kalam", cursive'; ctx.textAlign = 'center';
    ctx.fillText('All 4 sides = √10 | Diagonals AC = BD = √20 ⇒ Area = 10 sq.u ✔', vx + vw / 2, vy + vh - 8);
    ctx.restore();
  }

  window.MATHS9_CH1 = {
    draw: function (ctx, sceneName, vx, vy, vw, vh, prog, t, opts) {
      ctx.save();
      if (sceneName === 'intro_reallife') {
        drawIntroRealLife(ctx, vx, vy, vw, vh, prog, t);
      } else if (sceneName === 'history_timeline_3d') {
        drawHistoryTimeline3D(ctx, vx, vy, vw, vh, prog, t);
      } else if (sceneName === 'reiaan_room_3d') {
        drawReiaanRoom3D(ctx, vx, vy, vw, vh, prog, t);
      } else if (sceneName === 'cartesian_axes_fig12') {
        drawCartesianAxesFig12(ctx, vx, vy, vw, vh, prog, t);
      } else if (sceneName === 'exercise_1_1_fig13') {
        drawExercise11Fig13(ctx, vx, vy, vw, vh, prog, t);
      } else if (sceneName === 'quadrants_fig14') {
        drawQuadrantsFig14(ctx, vx, vy, vw, vh, prog, t);
      } else if (sceneName === 'ex_1_2_table_door') {
        drawEx12TableDoor(ctx, vx, vy, vw, vh, prog, t);
      } else if (sceneName === 'ex_1_2_bath_dining') {
        drawEx12BathDining(ctx, vx, vy, vw, vh, prog, t);
      } else if (sceneName === 'distance_adm_fig16_17') {
        drawDistanceAdmFig1617(ctx, vx, vy, vw, vh, prog, t);
      } else if (sceneName === 'distance_formula_fig18') {
        drawDistanceFormulaFig18(ctx, vx, vy, vw, vh, prog, t);
      } else if (sceneName === 'reflection_fig19') {
        drawReflectionFig19(ctx, vx, vy, vw, vh, prog, t);
      } else if (sceneName === 'ex_end_q3_ramp') {
        drawExEndQ3Ramp(ctx, vx, vy, vw, vh, prog, t);
      } else if (sceneName === 'ex_end_collinear') {
        drawExEndCollinear(ctx, vx, vy, vw, vh, prog, t);
      } else if (sceneName === 'ex_end_midpoint_trisect') {
        drawExEndMidpointTrisect(ctx, vx, vy, vw, vh, prog, t);
      } else if (sceneName === 'ex_end_circle_k') {
        drawExEndCircleK(ctx, vx, vy, vw, vh, prog, t);
      } else if (sceneName === 'ex_end_city_pixels_square') {
        drawExEndCityPixelsSquare(ctx, vx, vy, vw, vh, prog, t);
      } else {
        drawCartesianAxesFig12(ctx, vx, vy, vw, vh, prog, t);
      }
      ctx.restore();
    }
  };
})();
"""

out_js = ENGINE_JS.replace("__HIST_B64__", HIST_B64).replace("__ROOM_B64__", ROOM_B64)
out_path = os.path.join(OUT_DIR, "maths9_ch1_engine.js")
with open(out_path, "w") as f:
    f.write(out_js)

print(f"Wrote {out_path} ({os.path.getsize(out_path):,} bytes)")
