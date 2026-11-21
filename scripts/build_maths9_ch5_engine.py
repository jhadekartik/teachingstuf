"""
Direct-on-Black-Board + Live Geometry Canvas Engine for Class 9 Maths Ch 5 (Circles).
Rules enforced:
  - Pure #000000 black background (NO card boxes around text points!)
  - Direct chalk/marker typography written DOWN BY DOWN (one step per line)
  - One question/topic per screen; board clears cleanly for the next question
  - Live fast animated compass/ruler/circle/angle constructions on the right (or full-screen for concepts)
  - Clean centered + corner 'jhadekartik' watermark
  - Built-in subtle SFX cues via window.EDIT.score(k)
"""
import json


def make_story_js(pages, dur, header_text, footer_text):
    pages_json = json.dumps(pages, ensure_ascii=False)
    return f"""(function () {{
  const TOTAL_DUR = {dur:.3f};
  const PAGES = {pages_json};
  const HEADER_TEXT = {json.dumps(header_text)};
  const FOOTER_TEXT = {json.dumps(footer_text)};

  // Collect SFX cue timestamps at each step start & page transition
  const CUES = [];
  PAGES.forEach((pg, pi) => {{
    CUES.push({{ t: pg.t0, kind: 'whoosh' }});
    (pg.rows || []).forEach((r, ri) => {{
      if (ri > 0) {{
        const isAns = r.kind === 'ans' || r.kind === 'theorem' || r.kind === 'takeaway';
        CUES.push({{ t: r.t0, kind: isAns ? 'chime' : 'tick' }});
      }}
    }});
  }});

  window.EDIT = {{
    D: TOTAL_DUR,
    SPANS: [[0, TOTAL_DUR]],
    draw: drawFrame,
    score: function (k) {{
      if (!k || typeof k.voice !== 'function') return;
      for (const c of CUES) {{
        if (c.t < 0 || c.t >= TOTAL_DUR - 0.1) continue;
        if (c.kind === 'whoosh') {{
          k.hiss(c.t, {{ color: 'pink', dur: 0.24, filter: 'bandpass', ff: [[0, 380], [0.12, 1150], [0.24, 480]], q: 1.0, gain: 0.13, a: 0.04, soft: true }});
        }} else if (c.kind === 'tick') {{
          k.hiss(c.t, {{ dur: 0.018, filter: 'bandpass', ff: 2600, q: 2.0, gain: 0.13, a: 0.002, soft: true }});
          k.voice(c.t, {{ f: [[0, 920], [0.018, 520]], dur: 0.025, gain: 0.04, soft: true }});
        }} else if (c.kind === 'chime') {{
          k.voice(c.t, {{ f: k.hz('E5'), dur: 0.42, gain: 0.08, a: 0.004, verb: 0.2, soft: true }});
          k.voice(c.t + 0.07, {{ f: k.hz('B5'), dur: 0.48, gain: 0.07, a: 0.004, verb: 0.2, soft: true }});
        }}
      }}
    }}
  }};

  function clamp(v, lo, hi) {{ return Math.max(lo, Math.min(hi, v)); }}
  function easeOut(t) {{ t = clamp(t, 0, 1); return 1 - Math.pow(1 - t, 3); }}
  function txt(ctx, str, x, y, col, sz, al, wt) {{
    ctx.save();
    ctx.fillStyle = col || '#f8fafc';
    ctx.font = (wt || '700') + ' ' + (sz || 22) + 'px "Inter", sans-serif';
    ctx.textAlign = al || 'left';
    ctx.textBaseline = 'middle';
    ctx.fillText(str, x, y);
    ctx.restore();
  }}

  function drawLineAnim(ctx, x1, y1, x2, y2, p, col, lw, dash) {{
    if (p <= 0) return;
    const ep = easeOut(p);
    ctx.save();
    ctx.strokeStyle = col || '#ffffff';
    ctx.lineWidth = lw || 2.5;
    if (dash) ctx.setLineDash(dash);
    ctx.beginPath();
    ctx.moveTo(x1, y1);
    ctx.lineTo(x1 + (x2 - x1) * ep, y1 + (y2 - y1) * ep);
    ctx.stroke();
    ctx.restore();
  }}

  function drawCircleAnim(ctx, cx, cy, r, p, col, lw, startAng) {{
    if (p <= 0) return;
    const ep = easeOut(p);
    const a0 = startAng || -Math.PI / 2;
    ctx.save();
    ctx.strokeStyle = col || '#38bdf8';
    ctx.lineWidth = lw || 3;
    ctx.beginPath();
    ctx.arc(cx, cy, r, a0, a0 + Math.PI * 2 * ep);
    ctx.stroke();
    ctx.restore();
  }}

  function drawDot(ctx, x, y, r, col, lbl, lx, ly) {{
    ctx.save();
    ctx.fillStyle = col || '#fbbf24';
    ctx.beginPath(); ctx.arc(x, y, r || 5, 0, Math.PI * 2); ctx.fill();
    if (lbl) txt(ctx, lbl, x + (lx || 10), y + (ly || -10), col || '#ffffff', 16, 'center', '900');
    ctx.restore();
  }}

  function drawGeometry(ctx, diag, x, y, w, h, p) {{
    const cx = x + w / 2, cy = y + h / 2;
    const R = Math.min(w, h) * 0.36;
    const kind = (diag && diag.kind) || 'circle_basic';

    // Subtle blueprint grid on black background (no heavy box!)
    ctx.save();
    ctx.strokeStyle = 'rgba(56, 189, 248, 0.08)';
    ctx.lineWidth = 1;
    for (let gx = x; gx <= x + w; gx += 32) {{
      ctx.beginPath(); ctx.moveTo(gx, y); ctx.lineTo(gx, y + h); ctx.stroke();
    }}
    for (let gy = y; gy <= y + h; gy += 32) {{
      ctx.beginPath(); ctx.moveTo(x, gy); ctx.lineTo(x + w, gy); ctx.stroke();
    }}
    ctx.restore();

    if (kind === 'circle_basic') {{
      drawDot(ctx, cx, cy, 6, '#fbbf24', 'A (Centre)', 0, 22);
      drawCircleAnim(ctx, cx, cy, R, clamp(p * 3.0, 0, 1), '#38bdf8', 3.5);
      const ax = cx + R * Math.cos(-0.4), ay = cy + R * Math.sin(-0.4);
      const bx = cx + R * Math.cos(2.6), by = cy + R * Math.sin(2.6);
      const cx2 = cx + R * Math.cos(-1.6), cy2 = cy + R * Math.sin(-1.6);
      drawLineAnim(ctx, cx, cy, bx, by, clamp((p - 0.15) * 3, 0, 1), '#34d399', 3);
      drawLineAnim(ctx, bx, by, cx2, cy2, clamp((p - 0.30) * 3, 0, 1), '#f472b6', 3);
      drawLineAnim(ctx, ax, ay, cx - R * Math.cos(-0.4), cy - R * Math.sin(-0.4), clamp((p - 0.45) * 3, 0, 1), '#fbbf24', 2.5, [6, 5]);
      if (p > 0.35) {{
        drawDot(ctx, bx, by, 5, '#ffffff', 'B', -16, 0);
        drawDot(ctx, cx2, cy2, 5, '#ffffff', 'C', 0, -16);
        txt(ctx, 'Radius', (cx + bx) / 2 - 12, (cy + by) / 2 + 16, '#34d399', 14, 'center', '800');
        txt(ctx, 'Chord BC', (bx + cx2) / 2 - 26, (by + cy2) / 2 - 14, '#f472b6', 14, 'center', '800');
      }}
      if (p > 0.55) txt(ctx, 'Diameter (Longest Chord)', cx + 10, cy - 16, '#fbbf24', 14, 'center', '800');
    }} else if (kind === 'two_points_circles') {{
      const ax = cx - 75, ay = cy + 20, bx = cx + 75, by = cy + 20;
      drawDot(ctx, ax, ay, 6, '#fbbf24', 'A', -18, 0);
      drawDot(ctx, bx, by, 6, '#fbbf24', 'B', 18, 0);
      drawLineAnim(ctx, ax, ay, bx, by, clamp(p * 3, 0, 1), '#ffffff', 2.5);
      // Perpendicular bisector
      drawLineAnim(ctx, cx, cy - R * 1.25, cx, cy + R * 1.1, clamp((p - 0.15) * 3, 0, 1), '#34d399', 2, [6, 5]);
      // 3 circles through A & B
      const r1 = 75;
      drawCircleAnim(ctx, cx, ay, r1, clamp((p - 0.25) * 3, 0, 1), '#38bdf8', 2.5);
      const oy2 = ay - 55, r2 = Math.hypot(75, 55);
      drawCircleAnim(ctx, cx, oy2, r2, clamp((p - 0.4) * 3, 0, 1), '#a78bfa', 2.5);
      drawDot(ctx, cx, oy2, 5, '#a78bfa', 'K', 14, 0);
      const oy3 = ay + 55, r3 = Math.hypot(75, 55);
      drawCircleAnim(ctx, cx, oy3, r3, clamp((p - 0.55) * 3, 0, 1), '#f472b6', 2.5);
      drawDot(ctx, cx, oy3, 5, '#f472b6', 'L', 14, 0);
      if (p > 0.65) txt(ctx, 'Centres lie on ⊥ bisector of AB', cx, y + h - 18, '#34d399', 15, 'center', '800');
    }} else if (kind === 'circumcircle') {{
      const ax = cx - 10, ay = cy - R * 0.85;
      const bx = cx - R * 0.85, by = cy + R * 0.55;
      const cx2 = cx + R * 0.85, cy2 = cy + R * 0.55;
      drawLineAnim(ctx, ax, ay, bx, by, clamp(p * 3, 0, 1), '#ffffff', 3);
      drawLineAnim(ctx, bx, by, cx2, cy2, clamp((p - 0.1) * 3, 0, 1), '#ffffff', 3);
      drawLineAnim(ctx, cx2, cy2, ax, ay, clamp((p - 0.2) * 3, 0, 1), '#ffffff', 3);
      drawDot(ctx, ax, ay, 5, '#fbbf24', 'A', 0, -16);
      drawDot(ctx, bx, by, 5, '#fbbf24', 'B', -16, 10);
      drawDot(ctx, cx2, cy2, 5, '#fbbf24', 'C', 16, 10);
      // Bisectors
      drawLineAnim(ctx, cx, cy + R * 0.9, cx, cy - R * 0.4, clamp((p - 0.35) * 3, 0, 1), '#34d399', 2, [5, 5]);
      drawLineAnim(ctx, cx - R * 0.9, cy - 20, cx + R * 0.5, cy + 40, clamp((p - 0.45) * 3, 0, 1), '#34d399', 2, [5, 5]);
      drawDot(ctx, cx, cy + 5, 6, '#fbbf24', 'O (Circumcentre)', 0, 22);
      drawCircleAnim(ctx, cx, cy + 5, R * 0.95, clamp((p - 0.6) * 2.8, 0, 1), '#38bdf8', 3.5);
    }} else if (kind === 'equal_chords') {{
      drawCircleAnim(ctx, cx, cy, R, clamp(p * 3, 0, 1), '#38bdf8', 3);
      drawDot(ctx, cx, cy, 6, '#fbbf24', 'O', 0, 18);
      const a1 = -2.5, a2 = -1.3, b1 = 0.2, b2 = 1.4;
      const ax = cx + R * Math.cos(a1), ay = cy + R * Math.sin(a1);
      const bx = cx + R * Math.cos(a2), by = cy + R * Math.sin(a2);
      const dx = cx + R * Math.cos(b1), dy = cy + R * Math.sin(b1);
      const ex = cx + R * Math.cos(b2), ey = cy + R * Math.sin(b2);
      drawLineAnim(ctx, ax, ay, bx, by, clamp((p - 0.15) * 3, 0, 1), '#34d399', 3.5);
      drawLineAnim(ctx, dx, dy, ex, ey, clamp((p - 0.25) * 3, 0, 1), '#34d399', 3.5);
      drawLineAnim(ctx, cx, cy, ax, ay, clamp((p - 0.35) * 3, 0, 1), '#94a3b8', 2);
      drawLineAnim(ctx, cx, cy, bx, by, clamp((p - 0.35) * 3, 0, 1), '#94a3b8', 2);
      drawLineAnim(ctx, cx, cy, dx, dy, clamp((p - 0.45) * 3, 0, 1), '#94a3b8', 2);
      drawLineAnim(ctx, cx, cy, ex, ey, clamp((p - 0.45) * 3, 0, 1), '#94a3b8', 2);
      drawDot(ctx, ax, ay, 5, '#fff', 'A', -12, -10);
      drawDot(ctx, bx, by, 5, '#fff', 'B', 10, -14);
      drawDot(ctx, dx, dy, 5, '#fff', 'D', 14, 0);
      drawDot(ctx, ex, ey, 5, '#fff', 'E', 0, 16);
      if (p > 0.6) txt(ctx, 'AB = DE  ⇔  ∠AOB = ∠DOE', cx, y + h - 18, '#fbbf24', 16, 'center', '900');
    }} else if (kind === 'chord_perp') {{
      drawCircleAnim(ctx, cx, cy, R, clamp(p * 3, 0, 1), '#38bdf8', 3);
      drawDot(ctx, cx, cy, 6, '#fbbf24', 'O', -16, -8);
      const chordY = cy + R * 0.52;
      const half = Math.sqrt(R * R - (R * 0.52) * (R * 0.52));
      drawLineAnim(ctx, cx - half, chordY, cx + half, chordY, clamp((p - 0.15) * 3, 0, 1), '#34d399', 3.5);
      drawLineAnim(ctx, cx, cy, cx, chordY, clamp((p - 0.3) * 3, 0, 1), '#f472b6', 3);
      drawLineAnim(ctx, cx, cy, cx - half, chordY, clamp((p - 0.4) * 3, 0, 1), '#fbbf24', 2.5);
      drawDot(ctx, cx - half, chordY, 5, '#fff', 'A', -14, 12);
      drawDot(ctx, cx + half, chordY, 5, '#fff', 'B', 14, 12);
      drawDot(ctx, cx, chordY, 5, '#f472b6', 'M', 12, 14);
      if (p > 0.45) {{
        ctx.strokeStyle = '#f472b6'; ctx.lineWidth = 2;
        ctx.strokeRect(cx, chordY - 14, 14, 14);
        txt(ctx, (diag && diag.note) || 'OM ⊥ AB  ⇔  AM = BM', cx, y + h - 18, '#34d399', 15, 'center', '900');
      }}
    }} else if (kind === 'arc_double_angle') {{
      drawCircleAnim(ctx, cx, cy, R, clamp(p * 3, 0, 1), '#38bdf8', 3);
      drawDot(ctx, cx, cy, 6, '#fbbf24', 'O', 14, 4);
      const ax = cx + R * Math.cos(2.3), ay = cy + R * Math.sin(2.3);
      const bx = cx + R * Math.cos(0.8), by = cy + R * Math.sin(0.8);
      const dx = cx + R * Math.cos(-1.4), dy = cy + R * Math.sin(-1.4);
      drawLineAnim(ctx, cx, cy, ax, ay, clamp((p - 0.15) * 3, 0, 1), '#fbbf24', 3);
      drawLineAnim(ctx, cx, cy, bx, by, clamp((p - 0.15) * 3, 0, 1), '#fbbf24', 3);
      drawLineAnim(ctx, dx, dy, ax, ay, clamp((p - 0.35) * 3, 0, 1), '#34d399', 3);
      drawLineAnim(ctx, dx, dy, bx, by, clamp((p - 0.35) * 3, 0, 1), '#34d399', 3);
      drawDot(ctx, ax, ay, 5, '#fff', 'A', -16, 10);
      drawDot(ctx, bx, by, 5, '#fff', 'B', 16, 10);
      drawDot(ctx, dx, dy, 5, '#34d399', 'D', 0, -16);
      if (p > 0.55) {{
        txt(ctx, '2θ', cx, cy + 28, '#fbbf24', 18, 'center', '900');
        txt(ctx, 'θ', dx + 2, dy + 32, '#34d399', 18, 'center', '900');
        txt(ctx, '∠AOB = 2 × ∠ADB', cx, y + h - 18, '#fbbf24', 16, 'center', '900');
      }}
    }} else if (kind === 'cyclic_quad') {{
      drawCircleAnim(ctx, cx, cy, R, clamp(p * 3, 0, 1), '#38bdf8', 3);
      const pts = [
        [cx + R * Math.cos(-2.4), cy + R * Math.sin(-2.4), 'A', -14, -12],
        [cx + R * Math.cos(-0.6), cy + R * Math.sin(-0.6), 'B', 14, -12],
        [cx + R * Math.cos(0.7), cy + R * Math.sin(0.7), 'C', 16, 10],
        [cx + R * Math.cos(2.3), cy + R * Math.sin(2.3), 'D', -16, 10],
      ];
      for (let i = 0; i < 4; i++) {{
        const p1 = pts[i], p2 = pts[(i + 1) % 4];
        drawLineAnim(ctx, p1[0], p1[1], p2[0], p2[1], clamp((p - 0.15 - i * 0.08) * 3, 0, 1), '#34d399', 3);
        drawDot(ctx, p1[0], p1[1], 5, '#fbbf24', p1[2], p1[3], p1[4]);
      }}
      if (p > 0.55) txt(ctx, (diag && diag.note) || '∠A + ∠C = 180°  &  ∠B + ∠D = 180°', cx, y + h - 18, '#fbbf24', 15, 'center', '900');
    }}
  }}

  function drawWatermark(ctx) {{
    ctx.save();
    ctx.globalAlpha = 0.055;
    txt(ctx, 'jhadekartik', 640, 360, '#ffffff', 68, 'center', '900');
    ctx.globalAlpha = 0.22;
    txt(ctx, 'jhadekartik', 1244, 696, '#94a3b8', 14, 'right', '700');
    ctx.restore();
  }}

  function drawFrame(ctx, t) {{
    ctx.save();
    ctx.fillStyle = '#000000';
    ctx.fillRect(0, 0, 1280, 720);

    let pg = PAGES[PAGES.length - 1];
    for (let i = 0; i < PAGES.length; i++) {{
      if (t >= PAGES[i].t0 && t < PAGES[i].t1) {{ pg = PAGES[i]; break; }}
    }}
    const p = clamp((t - pg.t0) / Math.max(0.1, pg.t1 - pg.t0), 0, 1);

    // Top bar
    ctx.fillStyle = '#071324';
    ctx.fillRect(0, 0, 1280, 46);
    ctx.fillStyle = '#38bdf8';
    ctx.fillRect(0, 44, 1280, 2);
    txt(ctx, HEADER_TEXT, 24, 23, '#38bdf8', 14, 'left', '900');
    txt(ctx, pg.badge || '', 1256, 23, '#fbbf24', 14, 'right', '900');

    // Question / Topic Heading directly on black (handwriting)
    const HW = '"Kalam", cursive';
    function hw(str, x, y, col, sz, wt, al) {{
      ctx.save();
      ctx.fillStyle = col;
      ctx.font = (wt || '700') + ' ' + sz + 'px ' + HW;
      ctx.textAlign = al || 'left';
      ctx.textBaseline = 'middle';
      ctx.fillText(str, x, y);
      ctx.restore();
    }}
    function wrapHW(str, maxW, sz, wt) {{
      ctx.save();
      ctx.font = (wt || '700') + ' ' + sz + 'px ' + HW;
      const words = String(str || '').split(' ');
      const out = [];
      let cur = '';
      for (const w of words) {{
        const test = cur ? (cur + ' ' + w) : w;
        if (ctx.measureText(test).width <= maxW) cur = test;
        else {{ if (cur) out.push(cur); cur = w; }}
      }}
      if (cur) out.push(cur);
      ctx.restore();
      return out;
    }}
    hw(pg.title || '', 28, 76, '#fbbf24', 26, '700');

    // Divider between solution half and diagram half
    ctx.strokeStyle = 'rgba(148, 163, 184, 0.18)';
    ctx.setLineDash([6, 6]);
    ctx.beginPath(); ctx.moveTo(712, 104); ctx.lineTo(712, 696); ctx.stroke();
    ctx.setLineDash([]);

    // Question text (wrapped, grey handwriting) under title
    const LX = 30, LW = 668;
    let y0 = 114;
    const qLines = wrapHW(pg.question || pg.subtitle || '', LW, 18, '400');
    qLines.slice(0, 4).forEach((ln, i) => hw(ln, LX, y0 + i * 25, '#94a3b8', 18, '400'));
    y0 += Math.min(4, qLines.length) * 25 + (qLines.length ? 12 : 0);

    // Step layout: each row = small label + its lines written DOWN BY DOWN
    const rows = pg.rows || [];
    function layout(sz) {{
      const lh = Math.round(sz * 1.42);
      let y = y0;
      const items = [];
      rows.forEach((r) => {{
        const src = (r.lines && r.lines.length) ? r.lines : [r.txt || ''];
        const lines = [];
        src.forEach((s) => wrapHW(s, LW - 14, sz, '700').forEach((w) => lines.push(w)));
        const hasLbl = !!r.lbl;
        const ly = y;
        if (hasLbl) y += Math.round(sz * 1.0);
        items.push({{ r, lines, ly, y, lh, hasLbl }});
        y += lines.length * lh + Math.round(sz * 0.45);
      }});
      return {{ items, bottom: y }};
    }}
    let SZ = 22, L = layout(SZ);
    while (L.bottom > 696 && SZ > 14) {{ SZ -= 1; L = layout(SZ); }}

    L.items.forEach((it) => {{
      const r = it.r;
      if (t < r.t0 - 0.05) return; // appears only when narrated
      const isAns = r.kind === 'ans';
      const dur = Math.max(0.6, (r.t1 - r.t0) * 0.82);
      const prog = clamp((t - r.t0) / dur, 0, 1);
      const total = it.lines.reduce((a, s) => a + s.length, 0);
      let remain = Math.floor(total * prog + 0.0001);
      if (it.hasLbl) {{
        ctx.save();
        ctx.font = '900 ' + Math.max(11, Math.round(SZ * 0.58)) + 'px "Inter", sans-serif';
        ctx.fillStyle = isAns ? '#34d399' : '#38bdf8';
        ctx.textBaseline = 'middle';
        ctx.fillText(String(r.lbl).toUpperCase(), LX, it.ly + Math.round(SZ * 0.4));
        ctx.restore();
      }}
      let penX = null, penY = null;
      it.lines.forEach((ln, li) => {{
        if (remain <= 0) return;
        const show = ln.slice(0, remain);
        remain -= ln.length;
        const yy = it.y + li * it.lh + Math.round(it.lh * 0.45);
        const col = isAns ? '#4ade80' : '#f8fafc';
        hw(show, LX + 14, yy, col, SZ, '700');
        ctx.save();
        ctx.font = '700 ' + SZ + 'px ' + HW;
        const wdt = ctx.measureText(show).width;
        ctx.restore();
        penX = LX + 14 + wdt; penY = yy;
        if (isAns && prog >= 1) {{
          ctx.save();
          ctx.strokeStyle = '#4ade80'; ctx.lineWidth = 2;
          ctx.beginPath(); ctx.moveTo(LX + 12, yy + SZ * 0.62); ctx.lineTo(LX + 16 + wdt, yy + SZ * 0.62); ctx.stroke();
          ctx.restore();
        }}
      }});
      if (prog < 1 && penX !== null) {{
        ctx.save();
        ctx.fillStyle = '#fbbf24';
        ctx.beginPath(); ctx.arc(penX + 4, penY + 4, 3.2, 0, Math.PI * 2); ctx.fill();
        ctx.restore();
      }}
    }});

    // Live animated geometry on right
    drawGeometry(ctx, pg.diagram, 730, 126, 520, 540, p);

    drawWatermark(ctx);

    ctx.restore();
  }}
}})();
"""
