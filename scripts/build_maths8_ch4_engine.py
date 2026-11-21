#!/usr/bin/env python3
"""
Class 8 Maths (Ganita Prakash) Chapter 4: Quadrilaterals — 1920x1080 Engine.
Every slide features a custom animated geometric vector diagram (polygons, diagonals,
congruent triangle fills, angle arcs, tick marks, parallel arrows, Venn diagrams,
geoboard grids, 3D property cards) on the right panel (x=748..1252) and live
voice-synced Kalam handwriting on the left panel (x=28..706).
- Pure #000000 black board, ZERO green/yellow boxes around text.
- Horizontal centered watermark ('jhadekartik', alpha 0.04, no rotation) + bottom-right (alpha 0.20, 13px).
"""
import json


def make_story_js(slides, total_dur, part_title, part_num):
    slides_json = json.dumps(slides, ensure_ascii=False)
    return f"""(function () {{
  const TOTAL_DUR = {total_dur:.3f};
  const PART_TITLE = {json.dumps(part_title)};
  const PART_NUM = {part_num};
  const SLIDES = {slides_json};

  function clamp(v, lo, hi) {{ return Math.max(lo, Math.min(hi, v)); }}
  function easeOut(t) {{ t = clamp(t, 0, 1); return 1 - Math.pow(1 - t, 3); }}
  function rRect(ctx, x, y, w, h, r) {{ ctx.beginPath(); ctx.roundRect(x, y, w, h, r); }}

  function txt(ctx, str, x, y, col, sz, al, wt, fam) {{
    ctx.save();
    ctx.fillStyle = col || '#f8fafc';
    ctx.font = (wt || '700') + ' ' + (sz || 18) + 'px ' + (fam || '"Inter", sans-serif');
    ctx.textAlign = al || 'left';
    ctx.textBaseline = 'middle';
    ctx.fillText(str, x, y);
    ctx.restore();
  }}

  function wrapLines(ctx, text, maxW, sz, wt, fam) {{
    ctx.save();
    ctx.font = (wt || '600') + ' ' + sz + 'px ' + (fam || '"Kalam", cursive');
    const words = String(text).split(' ');
    const lines = [];
    let cur = '';
    for (const w of words) {{
      const test = cur ? (cur + ' ' + w) : w;
      if (ctx.measureText(test).width > maxW && cur) {{
        lines.push(cur);
        cur = w;
      }} else {{
        cur = test;
      }}
    }}
    if (cur) lines.push(cur);
    ctx.restore();
    return lines;
  }}

  function draw3DCard(ctx, x, y, w, h, accent, prog, floatPhase) {{
    const p = easeOut(prog);
    const dy = (1 - p) * 20 + Math.sin(floatPhase || 0) * 2.5;
    const cx = x, cy = y + dy;
    ctx.save();
    ctx.globalAlpha = clamp(p * 1.15, 0, 1);
    ctx.fillStyle = 'rgba(2, 6, 23, 0.95)';
    rRect(ctx, cx + 8, cy + 10, w, h, 14); ctx.fill();
    ctx.fillStyle = accent || '#38bdf8';
    ctx.globalAlpha = 0.20 * clamp(p, 0, 1);
    rRect(ctx, cx + 5, cy + 6, w, h, 14); ctx.fill();
    ctx.globalAlpha = clamp(p, 0, 1);
    const grad = ctx.createLinearGradient(cx, cy, cx + w, cy + h);
    grad.addColorStop(0, '#0f172a');
    grad.addColorStop(1, '#1e293b');
    ctx.fillStyle = grad;
    rRect(ctx, cx, cy, w, h, 14); ctx.fill();
    ctx.strokeStyle = accent || '#38bdf8';
    ctx.lineWidth = 1.6;
    ctx.stroke();
    ctx.restore();
    return {{ x: cx, y: cy }};
  }}

  function drawSeg(ctx, p1, p2, col, lw, dash) {{
    ctx.save();
    ctx.strokeStyle = col || '#f8fafc';
    ctx.lineWidth = lw || 2.5;
    if (dash) ctx.setLineDash(dash);
    ctx.lineCap = 'round';
    ctx.beginPath();
    ctx.moveTo(p1[0], p1[1]);
    ctx.lineTo(p2[0], p2[1]);
    ctx.stroke();
    ctx.restore();
  }}

  function drawTick(ctx, p1, p2, count, col) {{
    const mx = (p1[0] + p2[0]) / 2, my = (p1[1] + p2[1]) / 2;
    const dx = p2[0] - p1[0], dy = p2[1] - p1[1];
    const len = Math.hypot(dx, dy) || 1;
    const nx = -dy / len, ny = dx / len;
    const tx = dx / len, ty = dy / len;
    ctx.save();
    ctx.strokeStyle = col || '#fbbf24';
    ctx.lineWidth = 2;
    for (let i = 0; i < count; i++) {{
      const off = (i - (count - 1) / 2) * 5;
      ctx.beginPath();
      ctx.moveTo(mx + tx * off - nx * 6, my + ty * off - ny * 6);
      ctx.lineTo(mx + tx * off + nx * 6, my + ty * off + ny * 6);
      ctx.stroke();
    }}
    ctx.restore();
  }}

  function drawArrow(ctx, p1, p2, col) {{
    const mx = (p1[0] + p2[0]) / 2, my = (p1[1] + p2[1]) / 2;
    const dx = p2[0] - p1[0], dy = p2[1] - p1[1];
    const ang = Math.atan2(dy, dx);
    ctx.save();
    ctx.translate(mx, my);
    ctx.rotate(ang);
    ctx.strokeStyle = col || '#34d399';
    ctx.lineWidth = 2;
    ctx.beginPath();
    ctx.moveTo(-6, -5); ctx.lineTo(4, 0); ctx.lineTo(-6, 5);
    ctx.stroke();
    ctx.restore();
  }}

  function drawRightMark(ctx, v, p1, p2, sz, col) {{
    const d1x = p1[0] - v[0], d1y = p1[1] - v[1];
    const d2x = p2[0] - v[0], d2y = p2[1] - v[1];
    const l1 = Math.hypot(d1x, d1y) || 1, l2 = Math.hypot(d2x, d2y) || 1;
    const u1 = [d1x / l1 * sz, d1y / l1 * sz];
    const u2 = [d2x / l2 * sz, d2y / l2 * sz];
    ctx.save();
    ctx.strokeStyle = col || '#4ade80';
    ctx.lineWidth = 1.8;
    ctx.beginPath();
    ctx.moveTo(v[0] + u1[0], v[1] + u1[1]);
    ctx.lineTo(v[0] + u1[0] + u2[0], v[1] + u1[1] + u2[1]);
    ctx.lineTo(v[0] + u2[0], v[1] + u2[1]);
    ctx.stroke();
    ctx.restore();
  }}

  function drawAngleArc(ctx, v, p1, p2, r, label, col) {{
    const a1 = Math.atan2(p1[1] - v[1], p1[0] - v[0]);
    const a2 = Math.atan2(p2[1] - v[1], p2[0] - v[0]);
    let diff = a2 - a1;
    while (diff > Math.PI) diff -= Math.PI * 2;
    while (diff < -Math.PI) diff += Math.PI * 2;
    ctx.save();
    ctx.strokeStyle = col || '#fbbf24';
    ctx.lineWidth = 2;
    ctx.beginPath();
    ctx.arc(v[0], v[1], r, a1, a1 + diff, diff < 0);
    ctx.stroke();
    if (label) {{
      const mid = a1 + diff / 2;
      txt(ctx, label, v[0] + Math.cos(mid) * (r + 16), v[1] + Math.sin(mid) * (r + 16), col || '#fde047', 13, 'center', '800');
    }}
    ctx.restore();
  }}

  function drawDiagram(ctx, sl, tLocal) {{
    const x0 = 748, y0 = 64, w = 504, h = 616, cx = x0 + w / 2;
    ctx.save();
    txt(ctx, sl.diag_title || '', cx, y0 + 16, '#38bdf8', 15, 'center', '800');
    const d = sl.diag;
    const dd = sl.diag_data || {{}};
    const p = easeOut(clamp(tLocal / 1.1, 0, 1));

    if (d === 'geom_scene') {{
      const ox = x0 + 36, oy = y0 + 62;
      ctx.save();
      ctx.globalAlpha = p;

      // Optional circle
      if (dd.circle) {{
        const c = dd.circle;
        ctx.strokeStyle = c.col || '#38bdf8'; ctx.lineWidth = 2;
        ctx.beginPath(); ctx.arc(ox + c.cx, oy + c.cy, c.r, 0, Math.PI * 2); ctx.stroke();
      }}

      // Optional shaded triangles
      if (dd.fills) {{
        for (const f of dd.fills) {{
          ctx.fillStyle = f.col || 'rgba(56,189,248,0.22)';
          ctx.beginPath();
          ctx.moveTo(ox + f.pts[0][0], oy + f.pts[0][1]);
          for (let i = 1; i < f.pts.length; i++) ctx.lineTo(ox + f.pts[i][0], oy + f.pts[i][1]);
          ctx.closePath(); ctx.fill();
        }}
      }}

      // Segments
      if (dd.segs) {{
        for (const s of dd.segs) {{
          const a = [ox + s.a[0], oy + s.a[1]], b = [ox + s.b[0], oy + s.b[1]];
          drawSeg(ctx, a, b, s.col || '#f8fafc', s.lw || 2.5, s.dash);
          if (s.tick) drawTick(ctx, a, b, s.tick, s.tickCol || '#fbbf24');
          if (s.arrow) drawArrow(ctx, a, b, s.arrowCol || '#34d399');
          if (s.len) {{
            const lx = (a[0] + b[0]) / 2 + (s.lx || 0);
            const ly = (a[1] + b[1]) / 2 + (s.ly || 0);
            txt(ctx, s.len, lx, ly, s.lenCol || '#cbd5e1', 13, 'center', '700');
          }}
        }}
      }}

      // Right-angle marks
      if (dd.rights) {{
        for (const r of dd.rights) {{
          drawRightMark(ctx, [ox + r.v[0], oy + r.v[1]], [ox + r.p1[0], oy + r.p1[1]], [ox + r.p2[0], oy + r.p2[1]], r.sz || 13, r.col || '#4ade80');
        }}
      }}

      // Angle arcs
      if (dd.arcs) {{
        for (const ar of dd.arcs) {{
          drawAngleArc(ctx, [ox + ar.v[0], oy + ar.v[1]], [ox + ar.p1[0], oy + ar.p1[1]], [ox + ar.p2[0], oy + ar.p2[1]], ar.r || 24, ar.lbl || '', ar.col || '#fbbf24');
        }}
      }}

      // Points & vertex labels
      if (dd.pts) {{
        for (const pt of dd.pts) {{
          const px = ox + pt.x, py = oy + pt.y;
          ctx.fillStyle = pt.col || '#fbbf24';
          ctx.beginPath(); ctx.arc(px, py, 4, 0, Math.PI * 2); ctx.fill();
          txt(ctx, pt.lbl, px + (pt.dx || 0), py + (pt.dy || 0), pt.col || '#f8fafc', 15, 'center', '800');
        }}
      }}
      ctx.restore();

      // Bottom summary notes below 3D card
      const notes = dd.notes || [];
      let ny = y0 + 492;
      for (let i = 0; i < notes.length; i++) {{
        const [lbl, col] = notes[i];
        const np = easeOut(clamp((tLocal - 0.3 - i * 0.25) / 0.5, 0, 1));
        ctx.save(); ctx.globalAlpha = np;
        txt(ctx, lbl, cx, ny, col || '#fde047', 14, 'center', '800');
        ctx.restore();
        ny += 28;
      }}
    }}
    else if (d === 'venn_quads') {{
      ctx.save(); ctx.globalAlpha = p;
      const vx = cx, vy = y0 + 283;
      // Trapezium outer
      ctx.strokeStyle = '#a855f7'; ctx.fillStyle = 'rgba(168,85,247,0.10)'; ctx.lineWidth = 2;
      ctx.beginPath(); ctx.ellipse(vx + 20, vy, 200, 175, 0, 0, Math.PI * 2); ctx.fill(); ctx.stroke();
      txt(ctx, 'Trapezium', vx + 80, vy - 145, '#d8b4fe', 14, 'center', '800');

      // Parallelogram inside Trapezium
      ctx.strokeStyle = '#38bdf8'; ctx.fillStyle = 'rgba(56,189,248,0.12)';
      ctx.beginPath(); ctx.ellipse(vx + 30, vy + 10, 155, 130, 0, 0, Math.PI * 2); ctx.fill(); ctx.stroke();
      txt(ctx, 'Parallelogram', vx + 95, vy - 80, '#7dd3fc', 14, 'center', '800');

      // Kite overlapping Rhombus
      ctx.strokeStyle = '#fbbf24'; ctx.fillStyle = 'rgba(251,191,36,0.12)';
      ctx.beginPath(); ctx.ellipse(vx - 115, vy + 15, 95, 80, 0, 0, Math.PI * 2); ctx.fill(); ctx.stroke();
      txt(ctx, 'Kite', vx - 165, vy + 15, '#fde047', 14, 'center', '800');

      // Rhombus inside Parallelogram & Kite
      ctx.strokeStyle = '#4ade80'; ctx.fillStyle = 'rgba(74,222,128,0.16)';
      ctx.beginPath(); ctx.ellipse(vx - 30, vy + 15, 78, 66, 0, 0, Math.PI * 2); ctx.fill(); ctx.stroke();
      txt(ctx, 'Rhombus', vx - 55, vy - 25, '#86efac', 13, 'center', '800');

      // Rectangle inside Parallelogram
      ctx.strokeStyle = '#fb7185'; ctx.fillStyle = 'rgba(251,113,133,0.16)';
      ctx.beginPath(); ctx.ellipse(vx + 35, vy + 25, 78, 66, 0, 0, Math.PI * 2); ctx.fill(); ctx.stroke();
      txt(ctx, 'Rectangle', vx + 68, vy + 62, '#fda4af', 13, 'center', '800');

      // Square = intersection of Rectangle & Rhombus
      txt(ctx, 'Square', vx + 2, vy + 22, '#ffffff', 14, 'center', '800');
      ctx.restore();
      txt(ctx, dd.footer || 'Square = Rectangle ∩ Rhombus ⊂ Parallelogram ⊂ Trapezium', cx, y0 + 566, '#fde047', 13, 'center', '800');
    }}
    else if (d === 'geoboard_grid') {{
      const pos = draw3DCard(ctx, x0 + 36, y0 + 48, w - 72, 430, '#fbbf24', p, tLocal * 0.7);
      ctx.save(); ctx.globalAlpha = p;
      const gx = pos.x + 66, gy = pos.y + 65, sp = 42;
      for (let r = 0; r < 8; r++) {{
        for (let c = 0; c < 8; c++) {{
          ctx.fillStyle = 'rgba(148,163,184,0.35)';
          ctx.beginPath(); ctx.arc(gx + c * sp, gy + r * sp, 2.8, 0, Math.PI * 2); ctx.fill();
        }}
      }}
      const ext = dd.extended ? 1 : 0;
      const top = [gx + 3.5 * sp, gy + (1 - ext) * sp];
      const bot = [gx + 3.5 * sp, gy + (5 + ext) * sp];
      const lft = [gx + 1.5 * sp, gy + 3 * sp];
      const rgt = [gx + 5.5 * sp, gy + 3 * sp];
      drawSeg(ctx, top, rgt, '#4ade80', 3);
      drawSeg(ctx, rgt, bot, '#4ade80', 3);
      drawSeg(ctx, bot, lft, '#4ade80', 3);
      drawSeg(ctx, lft, top, '#4ade80', 3);
      drawSeg(ctx, top, bot, '#fbbf24', 2, [5, 5]);
      drawSeg(ctx, lft, rgt, '#38bdf8', 2, [5, 5]);
      drawRightMark(ctx, [gx + 3.5 * sp, gy + 3 * sp], top, rgt, 12, '#fb7185');
      ctx.restore();
      txt(ctx, dd.footer || 'Equal ⊥ bisecting diagonals → Square; Unequal ⊥ → Rhombus!', cx, y0 + 530, '#fde047', 13, 'center', '800');
    }}
    else if (d === 'doc_3d_cards') {{
      const cards = dd.cards || [];
      const n = cards.length || 1;
      const gap = 14;
      const cardH = Math.min(130, (520 - gap * (n - 1)) / n);
      let cy = y0 + 50;
      for (let i = 0; i < n; i++) {{
        const c = cards[i];
        const cp = clamp((tLocal - i * 0.22) / 0.65, 0, 1);
        const pos = draw3DCard(ctx, x0 + 18, cy, w - 36, cardH, c.col || '#38bdf8', cp, tLocal * 1.2 + i);
        ctx.save(); ctx.globalAlpha = easeOut(cp);
        rRect(ctx, pos.x + 14, pos.y + 12, 110, 24, 6);
        ctx.fillStyle = (c.col || '#38bdf8') + '28'; ctx.fill();
        ctx.strokeStyle = c.col || '#38bdf8'; ctx.lineWidth = 1.2; ctx.stroke();
        txt(ctx, c.era || '', pos.x + 69, pos.y + 24, c.col || '#38bdf8', 11, 'center', '800');
        txt(ctx, c.title || '', pos.x + 136, pos.y + 24, '#f8fafc', 15, 'left', '800');
        const dLines = wrapLines(ctx, c.detail || '', w - 72, 14, '600', '"Inter", sans-serif');
        let dy = pos.y + 52;
        for (const ln of dLines.slice(0, 3)) {{
          txt(ctx, ln, pos.x + 16, dy, '#cbd5e1', 14, 'left', '600');
          dy += 20;
        }}
        ctx.restore();
        cy += cardH + gap;
      }}
      if (dd.footer) {{
        const fLines = wrapLines(ctx, dd.footer, w - 24, 13, '800', '"Inter", sans-serif');
        let fy = y0 + 584;
        for (const fl of fLines.slice(0, 2)) {{
          txt(ctx, fl, cx, fy, '#fde047', 13, 'center', '800');
          fy += 18;
        }}
      }}
    }}

    ctx.restore();
  }}

  function pillStyle(mode) {{
    if (mode === 'CONCEPT') return ['#10b981', 'rgba(16,185,129,0.16)', '#34d399'];
    if (mode === 'EXAMPLE') return ['#38bdf8', 'rgba(56,189,248,0.16)', '#7dd3fc'];
    if (mode === 'EXERCISE') return ['#f59e0b', 'rgba(245,158,11,0.16)', '#fbbf24'];
    if (mode === 'ACTIVITY') return ['#a855f7', 'rgba(168,85,247,0.16)', '#d8b4fe'];
    return ['#fbbf24', 'rgba(251,191,36,0.16)', '#fde047'];
  }}

  function renderFrame(ctx, t, W, H) {{
    ctx.save();
    ctx.scale(W / 1280, H / 720);

    let sl = SLIDES[SLIDES.length - 1];
    for (let i = 0; i < SLIDES.length; i++) {{
      if (t >= SLIDES[i].t0 && t < SLIDES[i].t1) {{ sl = SLIDES[i]; break; }}
    }}
    const tLocal = Math.max(0, t - sl.t0);

    // Pure black board
    ctx.fillStyle = '#000000';
    ctx.fillRect(0, 0, 1280, 720);

    // Horizontal centered watermark (alpha 0.04, NOT diagonal)
    ctx.save();
    ctx.fillStyle = 'rgba(255,255,255,0.04)';
    ctx.font = '800 68px "Inter", sans-serif';
    ctx.textAlign = 'center';
    ctx.textBaseline = 'middle';
    ctx.fillText('jhadekartik', 640, 360);
    ctx.restore();

    // Top bar (y = 0..46)
    ctx.fillStyle = '#071120';
    ctx.fillRect(0, 0, 1280, 46);
    ctx.fillStyle = 'rgba(56,189,248,0.28)';
    ctx.fillRect(0, 45.5, 1280, 1.5);
    txt(ctx, 'CLASS 8 MATHS • CH 4 (PART ' + PART_NUM + '): ' + PART_TITLE, 24, 23, '#cbd5e1', 14, 'left', '800');

    const [pStroke, pFill, pTxt] = pillStyle(sl.mode || 'CONCEPT');
    rRect(ctx, 1020, 8, 110, 30, 7);
    ctx.fillStyle = pFill; ctx.fill();
    ctx.strokeStyle = pStroke; ctx.lineWidth = 1.5; ctx.stroke();
    txt(ctx, sl.mode || 'CONCEPT', 1075, 23, pTxt, 12, 'center', '800');

    rRect(ctx, 1138, 8, 122, 30, 7);
    ctx.fillStyle = 'rgba(15,23,42,0.9)'; ctx.fill();
    ctx.strokeStyle = 'rgba(148,163,184,0.35)'; ctx.lineWidth = 1.2; ctx.stroke();
    txt(ctx, sl.badge || 'CH 4', 1199, 23, '#f8fafc', 12, 'center', '700');

    // Half-screen split
    const hasDiag = !!sl.diag;
    if (hasDiag) {{
      ctx.save();
      ctx.strokeStyle = 'rgba(148,163,184,0.22)';
      ctx.setLineDash([6, 6]);
      ctx.beginPath(); ctx.moveTo(724, 58); ctx.lineTo(724, 695); ctx.stroke();
      ctx.restore();
      drawDiagram(ctx, sl, tLocal);
    }}

    const leftW = hasDiag ? 678 : 1220;
    const textX = 28;
    const bodyX = 148;
    const bodyMaxW = leftW - 125;

    const titleLines = wrapLines(ctx, sl.title, leftW, 22, '700', '"Kalam", cursive');
    let yCur = 72;
    for (const tl of titleLines) {{
      txt(ctx, tl, textX, yCur, '#fbbf24', 22, 'left', '700', '"Kalam", cursive');
      yCur += 28;
    }}

    if (sl.sub) {{
      yCur += 2;
      const subLines = wrapLines(ctx, sl.sub, leftW, 16, '600', '"Kalam", cursive');
      for (const ln of subLines) {{
        txt(ctx, ln, textX, yCur, '#94a3b8', 16, 'left', '600', '"Kalam", cursive');
        yCur += 21;
      }}
      yCur += 10;
    }} else {{
      yCur += 10;
    }}

    // Auto-fit body handwriting size from 20px down to 14px
    let sz = 20;
    let lineH = 27;
    let rowGap = 11;
    while (sz > 14) {{
      lineH = sz + 7;
      rowGap = sz >= 18 ? 11 : 8;
      let testY = yCur;
      for (let i = 0; i < sl.rows.length; i++) {{
        const lines = wrapLines(ctx, sl.rows[i].text, bodyMaxW, sz, '600', '"Kalam", cursive');
        testY += lines.length * lineH + rowGap;
      }}
      if (testY <= 684) break;
      sz--;
    }}
    lineH = sz + 7;
    rowGap = sz >= 18 ? 11 : 8;

    for (let i = 0; i < sl.rows.length; i++) {{
      const r = sl.rows[i];
      if (t < r.t0) break;
      const dur = Math.max(0.45, (r.t1 - r.t0) * 0.92);
      const prog = clamp((t - r.t0) / dur, 0, 1);

      txt(ctx, r.tag, textX, yCur, r.tagCol || '#38bdf8', 12, 'left', '800', '"Inter", sans-serif');

      const lines = wrapLines(ctx, r.text, bodyMaxW, sz, '600', '"Kalam", cursive');
      const totalChars = r.text.length;
      const showChars = Math.floor(totalChars * prog);
      let rem = showChars;
      let dotX = null, dotY = null;

      ctx.save();
      ctx.font = '600 ' + sz + 'px "Kalam", cursive';
      ctx.fillStyle = r.col || '#f8fafc';
      ctx.textBaseline = 'middle';
      for (let li = 0; li < lines.length; li++) {{
        const ln = lines[li];
        const take = Math.max(0, Math.min(ln.length, rem));
        const vis = ln.slice(0, take);
        const ly = yCur + li * lineH;
        ctx.fillText(vis, bodyX, ly);
        if (prog < 1 && take > 0 && take <= ln.length) {{
          dotX = bodyX + ctx.measureText(vis).width + 4;
          dotY = ly;
        }}
        rem -= ln.length + 1;
      }}
      ctx.restore();

      if (dotX !== null) {{
        ctx.fillStyle = '#fbbf24';
        ctx.beginPath(); ctx.arc(dotX, dotY, 2.2, 0, Math.PI * 2); ctx.fill();
      }}
      yCur += lines.length * lineH + rowGap;
    }}

    // Bottom progress bar + bottom-right watermark (alpha 0.20, 13px)
    ctx.fillStyle = '#38bdf8';
    ctx.fillRect(0, 715, 1280 * clamp(t / TOTAL_DUR, 0, 1), 5);
    txt(ctx, 'jhadekartik', 1256, 700, 'rgba(255,255,255,0.20)', 13, 'right', '700');

    ctx.restore();
  }}

  window.EDIT = {{
    D: TOTAL_DUR,
    SPANS: [[0, TOTAL_DUR]],
    draw: renderFrame,
    score: function () {{ return 0; }}
  }};
}})();
"""
