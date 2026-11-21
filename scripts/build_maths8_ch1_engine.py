#!/usr/bin/env python3
"""
Class 8 Maths (Ganita Prakash) Chapter 1: A Square and A Cube — 1920x1080 Engine.
Features:
- Pure #000000 black board, ZERO green/yellow boxes around text.
- Live voice-synced Kalam handwriting + small #fbbf24 pointer dot (r=2.2).
- Rich animated 3D isometric Cubes & Cuboids (layer-by-layer build, subtle 3D rotation,
  unit-cube grid lines), Locker toggle grid, Inverted-L squares, Triangular->Square merge,
  Prime factor pairing/triplets, Interval estimation, and Exam-Trick callouts.
- Scales cleanly from 1280x720 logical canvas to 1920x1080 via ctx.scale(W/1280, H/720).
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

  function wrapLines(ctx, text, maxW, sz) {{
    ctx.save();
    ctx.font = '600 ' + sz + 'px "Kalam", cursive';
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

  // Isometric 3D unit cube helper
  function drawIsoCube(ctx, cx, cy, s, colTop, colLeft, colRight, strokeCol, alpha) {{
    const dx = s * 0.866, dy = s * 0.5;
    ctx.save();
    ctx.globalAlpha = alpha === undefined ? 1 : alpha;
    ctx.lineJoin = 'round';
    ctx.lineWidth = 1.4;
    ctx.strokeStyle = strokeCol || '#0f172a';

    // Top face
    ctx.beginPath();
    ctx.moveTo(cx, cy - s);
    ctx.lineTo(cx + dx, cy - dy);
    ctx.lineTo(cx, cy);
    ctx.lineTo(cx - dx, cy - dy);
    ctx.closePath();
    ctx.fillStyle = colTop; ctx.fill(); ctx.stroke();

    // Left face
    ctx.beginPath();
    ctx.moveTo(cx - dx, cy - dy);
    ctx.lineTo(cx, cy);
    ctx.lineTo(cx, cy + s);
    ctx.lineTo(cx - dx, cy + dy);
    ctx.closePath();
    ctx.fillStyle = colLeft; ctx.fill(); ctx.stroke();

    // Right face
    ctx.beginPath();
    ctx.moveTo(cx + dx, cy - dy);
    ctx.lineTo(cx, cy);
    ctx.lineTo(cx, cy + s);
    ctx.lineTo(cx + dx, cy + dy);
    ctx.closePath();
    ctx.fillStyle = colRight; ctx.fill(); ctx.stroke();
    ctx.restore();
  }}

  // Animated 3D block of nx * ny * nz unit cubes (painter's algorithm back-to-front, bottom-to-top)
  function draw3DCubeBlock(ctx, ox, oy, nx, ny, nz, s, tLocal, pal) {{
    const total = nx * ny * nz;
    const prog = easeOut(clamp(tLocal / 1.4, 0, 1));
    const showCount = Math.max(1, Math.ceil(total * prog));
    const dx = s * 0.866, dy = s * 0.5;
    let idx = 0;
    for (let z = 0; z < nz; z++) {{
      for (let y = 0; y < ny; y++) {{
        for (let x = 0; x < nx; x++) {{
          idx++;
          if (idx > showCount) continue;
          const fade = idx === showCount ? clamp(total * prog - (idx - 1), 0.25, 1) : 1;
          const px = ox + (x - y) * dx;
          const py = oy + (x + y) * dy - z * s;
          const lift = (1 - fade) * 14;
          drawIsoCube(ctx, px, py - lift, s * 0.96, pal[0], pal[1], pal[2], pal[3], fade);
        }}
      }}
    }}
  }}

  function drawDiagram(ctx, sl, tLocal) {{
    const d = sl.diag;
    if (!d) return;
    const rx = 742, rw = 514, cx = rx + rw / 2, cy = 365;
    const p = easeOut(clamp(tLocal / 0.65, 0, 1));
    ctx.save();
    ctx.globalAlpha = p;
    if (sl.diag_title) {{
      txt(ctx, sl.diag_title, cx, 94, '#fbbf24', 18, 'center', '700');
    }}

    if (d === 'lockers_100') {{
      const sx = cx - 200, sy = 145, cell = 38;
      const squares = new Set([1,4,9,16,25,36,49,64,81,100]);
      const rev = Math.floor(easeOut(clamp(tLocal / 1.8, 0, 1)) * 100);
      for (let i = 1; i <= 100; i++) {{
        const r = Math.floor((i - 1) / 10), c = (i - 1) % 10;
        const x = sx + c * (cell + 2), y = sy + r * (cell + 2);
        const isOpen = squares.has(i) && i <= rev;
        ctx.fillStyle = isOpen ? 'rgba(16,185,129,0.28)' : 'rgba(30,41,59,0.55)';
        ctx.strokeStyle = isOpen ? '#34d399' : '#334155';
        ctx.lineWidth = isOpen ? 2 : 1;
        ctx.fillRect(x, y, cell, cell);
        ctx.strokeRect(x, y, cell, cell);
        txt(ctx, String(i), x + cell/2, y + cell/2, isOpen ? '#4ade80' : '#64748b', 13, 'center', isOpen ? '800' : '600');
      }}
      txt(ctx, 'Green = Open Lockers (Odd Factors = Perfect Squares)', cx, 575, '#34d399', 15, 'center', '700');
    }} else if (d === 'unit_squares') {{
      // 1x1, 2x2, 3x3, 4x4, 5x5 grids
      const sizes = [1, 2, 3, 4, 5];
      const cols = ['#38bdf8', '#10b981', '#fbbf24', '#a855f7', '#fb7185'];
      const pos = [[845, 190], [975, 190], [1120, 190], [880, 380], [1075, 380]];
      const cell = 24;
      sizes.forEach((n, idx) => {{
        const [bx, by] = pos[idx];
        const w = n * cell;
        const ox = bx - w/2, oy = by - w/2;
        ctx.strokeStyle = cols[idx]; ctx.fillStyle = 'rgba(255,255,255,0.06)';
        ctx.lineWidth = 1.6;
        for (let r=0; r<n; r++) for (let c=0; c<n; c++) {{
          ctx.fillRect(ox+c*cell, oy+r*cell, cell, cell);
          ctx.strokeRect(ox+c*cell, oy+r*cell, cell, cell);
        }}
        txt(ctx, n + '×' + n + ' = ' + (n*n), bx, oy + w + 20, cols[idx], 15, 'center', '800');
      }});
    }} else if (d === 'inverted_l') {{
      // 5x5 dot grid with L-shaped layers
      const ox = cx - 105, oy = 185, sp = 52;
      const cols = ['#38bdf8', '#10b981', '#fbbf24', '#a855f7', '#fb7185'];
      const layers = clamp(Math.floor(tLocal / 0.45) + 1, 1, 5);
      for (let r = 0; r < 5; r++) {{
        for (let c = 0; c < 5; c++) {{
          const layer = Math.max(r, c) + 1;
          if (layer > layers) continue;
          ctx.fillStyle = cols[layer - 1];
          ctx.beginPath();
          ctx.arc(ox + c * sp, oy + r * sp, 13, 0, Math.PI * 2);
          ctx.fill();
        }}
      }}
      txt(ctx, '1 + 3 + 5 + 7 + 9 = 5² = 25', cx, 470, '#fde047', 19, 'center', '800');
      txt(ctx, 'Each inverted-L adds the next odd number!', cx, 505, '#94a3b8', 15, 'center', '600');
    }} else if (d === 'tri_to_sq') {{
      // 3x3 + 4x4 example: 6 + 10 = 16 = 4^2
      const ox = cx - 90, oy = 210, sp = 56;
      for (let r=0;r<4;r++) for (let c=0;c<4;c++) {{
        const isT1 = (r + c) < 3;
        ctx.fillStyle = isT1 ? '#38bdf8' : '#fbbf24';
        ctx.beginPath(); ctx.arc(ox + c*sp, oy + r*sp, 14, 0, Math.PI*2); ctx.fill();
      }}
      txt(ctx, 'Blue T₃ = 6   +   Gold T₄ = 10   =   4² = 16', cx, 465, '#4ade80', 17, 'center', '800');
    }} else if (d === 'interval_est') {{
      // Number line 40^2=1600, 44^2=1936, 45^2=2025, 50^2=2500
      ctx.strokeStyle = '#64748b'; ctx.lineWidth = 2.5;
      ctx.beginPath(); ctx.moveTo(790, 340); ctx.lineTo(1210, 340); ctx.stroke();
      const pts = [[800,'40²=1600','#38bdf8'], [965,'1936 (44²)','#4ade80'], [1025,'45²=2025','#fbbf24'], [1200,'50²=2500','#38bdf8']];
      pts.forEach(([x,lbl,col]) => {{
        ctx.fillStyle = col; ctx.beginPath(); ctx.arc(x, 340, 7, 0, Math.PI*2); ctx.fill();
        txt(ctx, lbl, x, x===965?302:378, col, 14, 'center', '800');
      }});
      txt(ctx, 'Halve [40, 50] using 45² = 2025', cx, 445, '#fde047', 17, 'center', '700');
    }} else if (d === 'cubes_3d_compare') {{
      // 2x2x2 Cube vs 3x2x2 Cuboid vs 3x3x3 Cube!
      const palCube = ['#38bdf8', '#0284c7', '#0369a1', '#0c4a6e'];
      const palCuboid = ['#fb7185', '#e11d48', '#be123c', '#881337'];
      const palBig = ['#34d399', '#10b981', '#059669', '#064e3b'];
      draw3DCubeBlock(ctx, 845, 250, 2, 2, 2, 22, tLocal, palCube);
      txt(ctx, '2×2×2 Cube = 8', 845, 320, '#38bdf8', 15, 'center', '800');

      draw3DCubeBlock(ctx, 1110, 255, 3, 2, 2, 20, tLocal, palCuboid);
      txt(ctx, '3×2×2 Cuboid = 12 (NOT Cube!)', 1110, 330, '#fb7185', 14, 'center', '800');

      draw3DCubeBlock(ctx, cx, 495, 3, 3, 3, 21, tLocal, palBig);
      txt(ctx, '3×3×3 Cube = 27 unit cubes (3 layers of 9)', cx, 585, '#34d399', 16, 'center', '800');
    }} else if (d === 'cube_4x4x4') {{
      const pal = ['#fbbf24', '#d97706', '#b45309', '#78350f'];
      draw3DCubeBlock(ctx, cx, 445, 4, 4, 4, 24, tLocal, pal);
      txt(ctx, '4×4×4 = 64 unit cubes (4 layers × 16 cubes)', cx, 570, '#fde047', 17, 'center', '800');
    }} else if (d === 'cuboid_to_cube') {{
      // For Q2 p.16 (1323 = 3^3 * 7^2 -> multiply by 7)
      const palCuboid = ['#fbbf24', '#d97706', '#b45309', '#78350f'];
      const palCube = ['#34d399', '#10b981', '#059669', '#064e3b'];
      draw3DCubeBlock(ctx, 875, 360, 3, 2, 2, 24, tLocal, palCuboid);
      txt(ctx, 'Unequal factors (Cuboid)', 875, 455, '#fbbf24', 15, 'center', '700');
      txt(ctx, '× 7  →', 1000, 330, '#fff', 22, 'center', '800');
      draw3DCubeBlock(ctx, 1135, 375, 3, 3, 3, 22, tLocal, palCube);
      txt(ctx, 'Equal Triplets (Perfect Cube!)', 1135, 470, '#34d399', 15, 'center', '700');
    }} else if (d === 'taxicab_1729') {{
      const palA = ['#38bdf8', '#0284c7', '#0369a1', '#0c4a6e'];
      const palB = ['#a855f7', '#7e22ce', '#6b21a8', '#3b0764'];
      draw3DCubeBlock(ctx, 875, 340, 1, 1, 1, 24, tLocal, palA);
      txt(ctx, '1³ + 12³ = 1 + 1728', 875, 415, '#38bdf8', 16, 'center', '800');
      txt(ctx, '=', 1000, 315, '#fbbf24', 28, 'center', '800');
      draw3DCubeBlock(ctx, 1125, 355, 3, 3, 3, 18, tLocal, palB);
      txt(ctx, '9³ + 10³ = 729 + 1000', 1125, 435, '#c084fc', 16, 'center', '800');
      txt(ctx, '1729 = Hardy–Ramanujan Taxicab Number', cx, 520, '#4ade80', 18, 'center', '800');
    }} else if (d === 'diff_levels') {{
      txt(ctx, 'Squares:   1   4   9   16   25   36', cx, 230, '#38bdf8', 18, 'center', '700');
      txt(ctx, 'Level 1:     3   5   7    9    11', cx, 275, '#94a3b8', 17, 'center', '700');
      txt(ctx, 'Level 2:       2   2   2    2  (Constant!)', cx, 320, '#4ade80', 18, 'center', '800');
      txt(ctx, 'Cubes:   1   8   27   64   125   216', cx, 405, '#fbbf24', 18, 'center', '700');
      txt(ctx, 'Level 1:    7   19   37   61    91', cx, 448, '#94a3b8', 17, 'center', '700');
      txt(ctx, 'Level 2:      12   18   24   30', cx, 488, '#94a3b8', 17, 'center', '700');
      txt(ctx, 'Level 3:         6    6    6   (Constant = 3!)', cx, 530, '#34d399', 18, 'center', '800');
    }} else if (d === 'exam_trick_cube') {{
      // Visual 5-sec cube root trick: e.g. cbrt(32768) = 32
      txt(ctx, 'Split 32 | 768  (Last 3 digits separate)', cx, 240, '#38bdf8', 20, 'center', '800');
      txt(ctx, '1) Ends in 8  →  Units digit = 2  (2³=8)', cx, 315, '#fde047', 19, 'center', '700');
      txt(ctx, '2) Front block 32:  3³=27 < 32 < 64=4³', cx, 385, '#f8fafc', 19, 'center', '700');
      txt(ctx, '→  Tens digit = 3', cx, 430, '#34d399', 20, 'center', '800');
      txt(ctx, '∛32768 = 32  (Instant 5-sec Answer!)', cx, 505, '#4ade80', 22, 'center', '800');
    }} else if (d === 'checker_10x10') {{
      const sx = cx - 150, sy = 165, cell = 30;
      for (let r=0; r<10; r++) for (let c=0; c<10; c++) {{
        const isStraight = (r + c) % 2 === 0;
        ctx.fillStyle = isStraight ? 'rgba(56,189,248,0.22)' : 'rgba(251,191,36,0.22)';
        ctx.strokeStyle = isStraight ? '#38bdf8' : '#fbbf24';
        ctx.lineWidth = 1.2;
        ctx.fillRect(sx+c*cell, sy+r*cell, cell-2, cell-2);
        ctx.strokeRect(sx+c*cell, sy+r*cell, cell-2, cell-2);
      }}
      txt(ctx, '10×10 Grid: 50 Straight (3×3=9) + 50 Tilted (4×4=16)', cx, 505, '#fde047', 15, 'center', '800');
      txt(ctx, 'Total = 450 + 800 = 1250 = 2 × 5⁴', cx, 540, '#4ade80', 17, 'center', '800');
    }}
    ctx.restore();
  }}

  function pillStyle(mode) {{
    if (mode === 'TRICK') return ['#a855f7', 'rgba(168,85,247,0.16)', '#c084fc'];
    if (mode === 'EXAMPLE') return ['#38bdf8', 'rgba(56,189,248,0.16)', '#7dd3fc'];
    if (mode === 'EXERCISE') return ['#f59e0b', 'rgba(245,158,11,0.16)', '#fbbf24'];
    if (mode === 'PUZZLE') return ['#fb7185', 'rgba(251,113,133,0.16)', '#fda4af'];
    if (mode === 'SUMMARY') return ['#fbbf24', 'rgba(251,191,36,0.16)', '#fde047'];
    return ['#10b981', 'rgba(16,185,129,0.16)', '#34d399'];
  }}

  function renderFrame(ctx, t, W, H) {{
    ctx.save();
    ctx.scale(W / 1280, H / 720);

    // Find active slide
    let sl = SLIDES[SLIDES.length - 1];
    for (let i = 0; i < SLIDES.length; i++) {{
      if (t >= SLIDES[i].t0 && t < SLIDES[i].t1) {{ sl = SLIDES[i]; break; }}
    }}
    const tLocal = Math.max(0, t - sl.t0);

    // Pure black board
    ctx.fillStyle = '#000000';
    ctx.fillRect(0, 0, 1280, 720);

    // Center watermark (alpha 0.04)
    ctx.save();
    ctx.translate(640, 360);
    ctx.rotate(-0.32);
    ctx.fillStyle = 'rgba(255,255,255,0.04)';
    ctx.font = '800 68px "Inter", sans-serif';
    ctx.textAlign = 'center';
    ctx.fillText('jhadekartik', 0, 0);
    ctx.restore();

    // Top bar (y = 0..46)
    ctx.fillStyle = '#071120';
    ctx.fillRect(0, 0, 1280, 46);
    ctx.fillStyle = 'rgba(56,189,248,0.28)';
    ctx.fillRect(0, 45.5, 1280, 1.5);
    txt(ctx, 'CLASS 8 MATHS • CH 1 (PART ' + PART_NUM + '): ' + PART_TITLE, 24, 23, '#cbd5e1', 14, 'left', '800');

    const [pStroke, pFill, pTxt] = pillStyle(sl.mode || 'CONCEPT');
    rRect(ctx, 1020, 8, 110, 30, 7);
    ctx.fillStyle = pFill; ctx.fill();
    ctx.strokeStyle = pStroke; ctx.lineWidth = 1.5; ctx.stroke();
    txt(ctx, sl.mode || 'CONCEPT', 1075, 23, pTxt, 12, 'center', '800');

    rRect(ctx, 1138, 8, 122, 30, 7);
    ctx.fillStyle = 'rgba(15,23,42,0.9)'; ctx.fill();
    ctx.strokeStyle = 'rgba(148,163,184,0.35)'; ctx.lineWidth = 1.2; ctx.stroke();
    txt(ctx, sl.badge || 'CH 1', 1199, 23, '#f8fafc', 12, 'center', '700');

    // Half-screen split if diagram exists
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

    // Slide Title & Subtitle (Question verbatim)
    txt(ctx, sl.title, textX, 74, '#fbbf24', 22, 'left', '700', '"Kalam", cursive');
    let yCur = 104;
    if (sl.sub) {{
      const subLines = wrapLines(ctx, sl.sub, leftW, 16);
      for (const ln of subLines) {{
        txt(ctx, ln, textX, yCur, '#94a3b8', 16, 'left', '600', '"Kalam", cursive');
        yCur += 22;
      }}
      yCur += 8;
    }} else {{
      yCur = 112;
    }}

    // Auto-shrink SZ from 20 down to 14 if many rows
    const rowCount = sl.rows.length;
    const sz = rowCount >= 7 ? 15 : (rowCount >= 5 ? 17 : 19);
    const lineH = sz + 7;

    // Live Voice-Synced Handwriting Rows (NO boxes!)
    for (let i = 0; i < sl.rows.length; i++) {{
      const r = sl.rows[i];
      if (t < r.t0) break;
      const dur = Math.max(0.45, (r.t1 - r.t0) * 0.92);
      const prog = clamp((t - r.t0) / dur, 0, 1);

      txt(ctx, r.tag, textX, yCur, r.tagCol || '#38bdf8', 12, 'left', '800', '"Inter", sans-serif');

      const lines = wrapLines(ctx, r.text, bodyMaxW, sz);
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
      yCur += lines.length * lineH + (rowCount >= 6 ? 10 : 14);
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
