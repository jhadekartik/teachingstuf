#!/usr/bin/env python3
"""Shared 1920x1080 HTML5 Canvas Engine for Class 8 Maths • Chapter 5: Number Play.
Pure #000000 black screen — ZERO card boxes, ZERO blue/yellow/green enclosing boxes.
"""

from pathlib import Path


def make_story_js(slides: list, total_dur: float, part_title: str, part_num: int) -> str:
    import json
    slides_json = json.dumps(slides, ensure_ascii=False)
    return f"""// Auto-generated Chapter 5 Number Play Engine (Pure #000000, Zero Boxes)
const SLIDES = {slides_json};
const TOTAL_DUR = {total_dur:.3f};
const PART_TITLE = {json.dumps(part_title)};
const PART_NUM = {part_num};

(function() {{
  function clamp(v, a, b) {{ return Math.max(a, Math.min(b, v)); }}
  function easeOut(t) {{ t = clamp(t, 0, 1); return 1 - Math.pow(1 - t, 3); }}

  function txt(ctx, s, x, y, col, sz, align, wt, fam) {{
    ctx.save();
    ctx.fillStyle = col || '#f8fafc';
    ctx.font = (wt || '700') + ' ' + (sz || 16) + 'px ' + (fam || '"Inter", sans-serif');
    ctx.textAlign = align || 'left';
    ctx.textBaseline = 'middle';
    ctx.fillText(String(s || ''), x, y);
    ctx.restore();
  }}

  function wrapLines(ctx, text, maxW, sz, wt, fam) {{
    ctx.save();
    ctx.font = (wt || '700') + ' ' + (sz || 18) + 'px ' + (fam || '"Kalam", cursive');
    const words = String(text || '').split(/\\s+/);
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
    ctx.restore();
    return lines;
  }}

  function drawSeg(ctx, p1, p2, col, lw, dash) {{
    ctx.save();
    ctx.strokeStyle = col || '#f8fafc';
    ctx.lineWidth = lw || 2.2;
    if (dash) ctx.setLineDash(dash);
    ctx.lineCap = 'round';
    ctx.beginPath();
    ctx.moveTo(p1[0], p1[1]);
    ctx.lineTo(p2[0], p2[1]);
    ctx.stroke();
    ctx.restore();
  }}

  function modePalette(mode) {{
    if (mode === 'CONCEPT') return ['#10b981', 'rgba(16,185,129,0.16)', '#34d399'];
    if (mode === 'EXAMPLE') return ['#38bdf8', 'rgba(56,189,248,0.16)', '#7dd3fc'];
    if (mode === 'EXERCISE') return ['#f59e0b', 'rgba(245,158,11,0.16)', '#fbbf24'];
    if (mode === 'ACTIVITY') return ['#a855f7', 'rgba(168,85,247,0.16)', '#d8b4fe'];
    if (mode === 'SUMMARY') return ['#fbbf24', 'rgba(251,191,36,0.16)', '#fde047'];
    return ['#38bdf8', 'rgba(56,189,248,0.16)', '#7dd3fc'];
  }}

  function drawDiagram(ctx, sl, tLocal) {{
    const x0 = 742, y0 = 64, w = 514, h = 616, cx = x0 + w / 2;
    ctx.save();
    txt(ctx, sl.diag_title || '', cx, y0 + 16, '#38bdf8', 15, 'center', '800');
    const d = sl.diag;
    const dd = sl.diag_data || {{}};
    const p = easeOut(clamp(tLocal / 0.9, 0, 1));
    ctx.globalAlpha = p;

    if (d === 'tree_expr') {{
      const root = dd.root || '3';
      const ops = dd.levels || ['4', '5', '6'];
      const results = dd.results || [];
      const rx = x0 + 38, ry = y0 + 275;
      // 8 leaf positions
      const ys = [];
      for (let i = 0; i < 8; i++) ys.push(y0 + 78 + i * 54);
      const xs = [rx, rx + 92, rx + 188, rx + 284];

      // Draw edges level by level with animated progress
      const l1 = [ (ys[1]+ys[2])/2, (ys[5]+ys[6])/2 ];
      const l2 = [ (ys[0]+ys[1])/2, (ys[2]+ys[3])/2, (ys[4]+ys[5])/2, (ys[6]+ys[7])/2 ];

      // Level 0 -> 1
      for (let i = 0; i < 2; i++) {{
        drawSeg(ctx, [xs[0]+14, ry], [xs[1]-14, l1[i]], i===0?'#4ade80':'#fb7185', 2.2);
        txt(ctx, i===0?'+':'−', (xs[0]+xs[1])/2 - 4, (ry+l1[i])/2 - 10, i===0?'#4ade80':'#fb7185', 14, 'center', '800');
      }}
      txt(ctx, root, xs[0], ry, '#fbbf24', 18, 'center', '800');

      // Level 1 -> 2
      for (let i = 0; i < 4; i++) {{
        const pIdx = Math.floor(i / 2);
        const sign = (i % 2 === 0) ? '+' : '−';
        const col = (i % 2 === 0) ? '#4ade80' : '#fb7185';
        drawSeg(ctx, [xs[1]+14, l1[pIdx]], [xs[2]-14, l2[i]], col, 2.0);
        txt(ctx, sign, (xs[1]+xs[2])/2, (l1[pIdx]+l2[i])/2 - 9, col, 13, 'center', '800');
      }}
      for (let i = 0; i < 2; i++) txt(ctx, ops[0], xs[1], l1[i], '#f8fafc', 16, 'center', '800');

      // Level 2 -> 3
      for (let i = 0; i < 8; i++) {{
        const pIdx = Math.floor(i / 2);
        const sign = (i % 2 === 0) ? '+' : '−';
        const col = (i % 2 === 0) ? '#4ade80' : '#fb7185';
        drawSeg(ctx, [xs[2]+14, l2[pIdx]], [xs[3]-14, ys[i]], col, 1.8);
        txt(ctx, sign, (xs[2]+xs[3])/2, (l2[pIdx]+ys[i])/2 - 8, col, 12, 'center', '800');
      }}
      for (let i = 0; i < 4; i++) txt(ctx, ops[1], xs[2], l2[i], '#f8fafc', 15, 'center', '800');

      // Leaves + results
      for (let i = 0; i < 8; i++) {{
        const rp = easeOut(clamp((tLocal - 0.35 - i * 0.12) / 0.4, 0, 1));
        ctx.save(); ctx.globalAlpha = rp;
        txt(ctx, ops[2], xs[3], ys[i], '#f8fafc', 15, 'center', '800');
        if (results[i]) {{
          txt(ctx, '→  ' + results[i], xs[3] + 22, ys[i], '#38bdf8', 13, 'left', '700');
        }}
        ctx.restore();
      }}
    }}
    else if (d === 'dot_rows') {{
      // Animated dot-row groups directly on black screen
      const groups = dd.groups || [];
      let gy = y0 + 70;
      for (let gi = 0; gi < groups.length; gi++) {{
        const g = groups[gi];
        const gp = easeOut(clamp((tLocal - gi * 0.3) / 0.6, 0, 1));
        ctx.save(); ctx.globalAlpha = gp;
        if (g.label) {{
          txt(ctx, g.label, cx, gy, g.labelCol || '#fbbf24', 14, 'center', '800');
          gy += 24;
        }}
        const cols = g.cols || 4;
        const rows = g.rows || 3;
        const rem = g.rem || 0;
        const rDot = g.r || 9;
        const gapX = g.gapX || 26;
        const gapY = g.gapY || 24;
        const totalW = (cols - 1) * gapX;
        const sx = cx - totalW / 2;
        for (let r = 0; r < rows; r++) {{
          for (let c = 0; c < cols; c++) {{
            ctx.fillStyle = g.dotCol || '#38bdf8';
            ctx.beginPath();
            ctx.arc(sx + c * gapX, gy + r * gapY, rDot, 0, Math.PI * 2);
            ctx.fill();
            ctx.strokeStyle = '#ffffff';
            ctx.lineWidth = 1;
            ctx.stroke();
          }}
        }}
        if (g.rowNote) {{
          txt(ctx, g.rowNote, sx + totalW + 24, gy + ((rows - 1) * gapY) / 2, '#cbd5e1', 13, 'left', '700');
        }}
        gy += rows * gapY;
        if (rem > 0) {{
          for (let c = 0; c < rem; c++) {{
            ctx.fillStyle = g.remCol || '#fbbf24';
            ctx.beginPath();
            ctx.arc(sx + c * gapX, gy, rDot, 0, Math.PI * 2);
            ctx.fill();
            ctx.strokeStyle = '#ffffff';
            ctx.lineWidth = 1;
            ctx.stroke();
          }}
          if (g.remNote) {{
            txt(ctx, g.remNote, sx + rem * gapX + 14, gy, g.remCol || '#fbbf24', 13, 'left', '800');
          }}
          gy += gapY + 8;
        }}
        gy += (g.space || 24);
        ctx.restore();
      }}
    }}
    else if (d === 'place_blocks') {{
      // Place value 99+1 / 999+1 / 11*k+-1 decomposition directly on black screen
      const rows = dd.rows || [];
      let ry = y0 + 75;
      for (let i = 0; i < rows.length; i++) {{
        const row = rows[i];
        const rp = easeOut(clamp((tLocal - i * 0.25) / 0.5, 0, 1));
        ctx.save(); ctx.globalAlpha = rp;
        txt(ctx, row.left || '', x0 + 24, ry, row.leftCol || '#f8fafc', 16, 'left', '800');
        txt(ctx, '=', x0 + 145, ry, '#94a3b8', 16, 'center', '800');
        txt(ctx, row.mid || '', x0 + 165, ry, row.midCol || '#38bdf8', 16, 'left', '700');
        if (row.rem) {{
          txt(ctx, row.rem, x0 + w - 24, ry, row.remCol || '#fbbf24', 15, 'right', '800');
        }}
        if (row.sub) {{
          ry += 24;
          txt(ctx, row.sub, x0 + 165, ry, '#94a3b8', 13, 'left', '600');
        }}
        ctx.restore();
        ry += 44;
      }}
    }}
    else if (d === 'crypt_grid') {{
      // Animated vertical column cryptarithm(s) directly on black screen
      const items = dd.items || [];
      if (items.length >= 4) {{
        // 2x2 grid so 4 cryptarithms never overlap bottom notes
        for (let k = 0; k < items.length; k++) {{
          const it = items[k];
          const colIdx = k % 2, rowIdx = Math.floor(k / 2);
          const icx = x0 + (colIdx === 0 ? w * 0.25 : w * 0.75);
          let iy = y0 + 78 + rowIdx * 230;
          const ip = easeOut(clamp((tLocal - k * 0.35) / 0.55, 0, 1));
          ctx.save(); ctx.globalAlpha = ip;
          if (it.label) {{
            txt(ctx, it.label, icx, iy, '#fbbf24', 13, 'center', '800');
            iy += 24;
          }}
          const lines = it.lines || [];
          for (let li = 0; li < lines.length; li++) {{
            const isAns = (li === lines.length - 1);
            if (isAns) drawSeg(ctx, [icx - 65, iy - 10], [icx + 65, iy - 10], '#94a3b8', 1.6);
            txt(ctx, lines[li], icx, iy, isAns ? '#4ade80' : '#f8fafc', 19, 'center', '800', '"Courier New", monospace');
            iy += 24;
          }}
          if (it.sol) {{
            iy += 4;
            txt(ctx, it.sol, icx, iy, '#38bdf8', 12, 'center', '800');
          }}
          ctx.restore();
        }}
      }} else {{
        let iy = y0 + 68;
        for (let k = 0; k < items.length; k++) {{
          const it = items[k];
          const ip = easeOut(clamp((tLocal - k * 0.35) / 0.55, 0, 1));
          ctx.save(); ctx.globalAlpha = ip;
          if (it.label) {{
            txt(ctx, it.label, cx, iy, '#fbbf24', 15, 'center', '800');
            iy += 26;
          }}
          const lines = it.lines || [];
          for (let li = 0; li < lines.length; li++) {{
            const isAns = (li === lines.length - 1);
            if (isAns) {{
              drawSeg(ctx, [cx - 90, iy - 12], [cx + 90, iy - 12], '#94a3b8', 1.8);
            }}
            txt(ctx, lines[li], cx, iy, isAns ? '#4ade80' : '#f8fafc', 22, 'center', '800', '"Courier New", monospace');
            iy += 28;
          }}
          if (it.sol) {{
            iy += 4;
            txt(ctx, it.sol, cx, iy, '#38bdf8', 15, 'center', '800');
            iy += 24;
          }}
          ctx.restore();
          iy += 18;
        }}
      }}
    }}
    else if (d === 'table_clean') {{
      // Clean hairline table directly on #000000 (ZERO boxes/cards)
      const headers = dd.headers || [];
      const rows = dd.rows || [];
      const nCols = headers.length || 1;
      const colW = (w - 32) / nCols;
      const tx = x0 + 16;
      let ty = y0 + 66;
      for (let c = 0; c < nCols; c++) {{
        txt(ctx, headers[c], tx + c * colW + colW / 2, ty, '#fbbf24', 13, 'center', '800');
      }}
      drawSeg(ctx, [tx, ty + 16], [tx + w - 32, ty + 16], 'rgba(148,163,184,0.45)', 1.5);
      ty += 34;
      const rowH = Math.min(36, (440) / Math.max(1, rows.length));
      for (let r = 0; r < rows.length; r++) {{
        const rp = easeOut(clamp((tLocal - r * 0.12) / 0.4, 0, 1));
        ctx.save(); ctx.globalAlpha = rp;
        const row = rows[r];
        for (let c = 0; c < nCols; c++) {{
          const val = String(row[c] ?? '');
          const col = val === 'Yes' ? '#4ade80' : (val === 'No' ? '#fb7185' : (c === 0 ? '#38bdf8' : '#f8fafc'));
          txt(ctx, val, tx + c * colW + colW / 2, ty, col, 13, 'center', c === 0 ? '800' : '700');
        }}
        drawSeg(ctx, [tx, ty + rowH * 0.5], [tx + w - 32, ty + rowH * 0.5], 'rgba(148,163,184,0.14)', 1);
        ctx.restore();
        ty += rowH;
      }}
    }}
    else if (d === 'venn_mult') {{
      // Concentric circles for Multiples of 4, 8, 32 directly on black screen
      const vx = cx, vy = y0 + 280;
      const rings = dd.rings || [
        {{ r: 195, col: '#38bdf8', lbl: 'Multiples of 4  (4, 12, 20, ...)', ly: vy - 155 }},
        {{ r: 135, col: '#fbbf24', lbl: 'Multiples of 8  (8, 16, 24, ...)', ly: vy - 95 }},
        {{ r: 75,  col: '#4ade80', lbl: 'Multiples of 32 (32, 64, ...)',   ly: vy }}
      ];
      for (let i = 0; i < rings.length; i++) {{
        const rg = rings[i];
        const rp = easeOut(clamp((tLocal - i * 0.3) / 0.6, 0, 1));
        ctx.save(); ctx.globalAlpha = rp;
        ctx.strokeStyle = rg.col;
        ctx.lineWidth = 2.6;
        ctx.fillStyle = rg.col + '18';
        ctx.beginPath();
        ctx.arc(vx, vy + i * 16, rg.r, 0, Math.PI * 2);
        ctx.fill(); ctx.stroke();
        txt(ctx, rg.lbl, vx, rg.ly, rg.col, 14, 'center', '800');
        ctx.restore();
      }}
    }}
    else if (d === 'navakankari') {{
      // Traditional Navakankari (Nine Men's Morris) board directly on black screen
      const bx = cx, by = y0 + 275;
      const sizes = [175, 118, 60];
      ctx.strokeStyle = '#fbbf24'; ctx.lineWidth = 2.4;
      for (const s of sizes) {{
        ctx.strokeRect(bx - s, by - s, s * 2, s * 2);
      }}
      // Cross connectors (outer to inner square midpoints)
      drawSeg(ctx, [bx, by - 175], [bx, by - 60], '#fbbf24', 2.4);
      drawSeg(ctx, [bx, by + 60],  [bx, by + 175], '#fbbf24', 2.4);
      drawSeg(ctx, [bx - 175, by], [bx - 60, by], '#fbbf24', 2.4);
      drawSeg(ctx, [bx + 60, by],  [bx + 175, by], '#fbbf24', 2.4);
      // 24 intersection dots + sample pawns
      const pts = [];
      for (const s of sizes) {{
        pts.push([bx-s, by-s], [bx, by-s], [bx+s, by-s],
                 [bx+s, by],   [bx+s, by+s], [bx, by+s],
                 [bx-s, by+s], [bx-s, by]);
      }}
      for (let i = 0; i < pts.length; i++) {{
        const [px, py] = pts[i];
        ctx.fillStyle = (i === 0 || i === 1 || i === 2) ? '#38bdf8' : ((i === 12 || i === 13 || i === 14) ? '#4ade80' : '#f59e0b');
        ctx.beginPath(); ctx.arc(px, py, (i < 3 || (i >= 12 && i <= 14)) ? 8 : 5, 0, Math.PI * 2); ctx.fill();
      }}
      // Highlight a "mill" line of 3
      drawSeg(ctx, [bx - 175, by - 175], [bx + 175, by - 175], '#38bdf8', 4);
      txt(ctx, 'Line of 3 Pawns (Mill) → Remove 1 opponent pawn!', cx, by + 215, '#4ade80', 14, 'center', '800');
    }}
    else if (d === 'concept_steps') {{
      // Clean vertical visual callouts directly on #000000 (ZERO boxes)
      const items = dd.items || [];
      let iy = y0 + 70;
      const stepH = Math.min(82, 460 / Math.max(1, items.length));
      for (let i = 0; i < items.length; i++) {{
        const it = items[i];
        const ip = easeOut(clamp((tLocal - i * 0.25) / 0.5, 0, 1));
        ctx.save(); ctx.globalAlpha = ip;
        ctx.fillStyle = it.col || '#38bdf8';
        ctx.beginPath(); ctx.arc(x0 + 32, iy, 5, 0, Math.PI * 2); ctx.fill();
        txt(ctx, it.head || '', x0 + 48, iy, it.col || '#38bdf8', 15, 'left', '800');
        if (it.body) {{
          const bLines = wrapLines(ctx, it.body, w - 72, 14, '600', '"Inter", sans-serif');
          let by = iy + 22;
          for (const bl of bLines.slice(0, 2)) {{
            txt(ctx, bl, x0 + 48, by, '#e2e8f0', 14, 'left', '600');
            by += 19;
          }}
        }}
        ctx.restore();
        iy += stepH;
      }}
    }}

    // Bottom notes directly on black screen
    const notes = dd.notes || [];
    let ny = y0 + 538;
    for (let i = 0; i < notes.length; i++) {{
      const [lbl, col] = notes[i];
      const np = easeOut(clamp((tLocal - 0.35 - i * 0.22) / 0.45, 0, 1));
      ctx.save(); ctx.globalAlpha = np;
      txt(ctx, lbl, cx, ny, col || '#fde047', 14, 'center', '800');
      ctx.restore();
      ny += 24;
    }}
    ctx.restore();
  }}

  function renderSlide(ctx, sl, tLocal, t) {{
    ctx.fillStyle = '#000000';
    ctx.fillRect(0, 0, 1280, 720);

    // Subtle horizontal centered watermark (not diagonal)
    ctx.save();
    ctx.globalAlpha = 0.04;
    ctx.fillStyle = '#ffffff';
    ctx.font = '800 58px "Inter", sans-serif';
    ctx.textAlign = 'center';
    ctx.textBaseline = 'middle';
    ctx.fillText('jhadekartik', 640, 360);
    ctx.restore();

    // Top Header Bar (y=0..46)
    ctx.fillStyle = '#060c18';
    ctx.fillRect(0, 0, 1280, 46);
    ctx.fillStyle = 'rgba(56,189,248,0.22)';
    ctx.fillRect(0, 45.5, 1280, 1.5);
    txt(ctx, 'CLASS 8 MATHS • CH 5 (PART ' + PART_NUM + '): ' + PART_TITLE, 28, 23, '#cbd5e1', 13, 'left', '800');

    // Mode Pill + Section Badge
    const [mCol, mBg, mTxt] = modePalette(sl.mode || 'CONCEPT');
    ctx.save();
    ctx.fillStyle = mBg;
    ctx.strokeStyle = mCol;
    ctx.lineWidth = 1.4;
    ctx.beginPath(); ctx.roundRect(1020, 9, 108, 28, 6); ctx.fill(); ctx.stroke();
    txt(ctx, sl.mode || 'CONCEPT', 1074, 23, mTxt, 12, 'center', '800');

    ctx.fillStyle = 'rgba(148,163,184,0.10)';
    ctx.strokeStyle = 'rgba(148,163,184,0.35)';
    ctx.beginPath(); ctx.roundRect(1136, 9, 120, 28, 6); ctx.fill(); ctx.stroke();
    txt(ctx, sl.badge || '', 1196, 23, '#e2e8f0', 11, 'center', '700');
    ctx.restore();

    const hasDiag = Boolean(sl.diag);
    const maxW = hasDiag ? 678 : 1220;

    if (hasDiag) {{
      drawSeg(ctx, [724, 58], [724, 686], 'rgba(148,163,184,0.28)', 1.2, [5, 5]);
      drawDiagram(ctx, sl, tLocal);
    }}

    // Title + Subtitle
    let yCur = 66;
    txt(ctx, sl.title || '', 28, yCur, '#fbbf24', 22, 'left', '800', '"Kalam", cursive');
    yCur += 28;

    if (sl.sub) {{
      const subLines = wrapLines(ctx, sl.sub, maxW, 15, '600', '"Kalam", cursive');
      for (const ln of subLines) {{
        txt(ctx, ln, 28, yCur, '#94a3b8', 15, 'left', '600', '"Kalam", cursive');
        yCur += 20;
      }}
      yCur += 6;
    }}

    // Auto-fit body font size 20 -> 14
    const rows = sl.rows || [];
    let SZ = 20, LH = 27;
    for (let trySz = 20; trySz >= 14; trySz--) {{
      const tryLh = Math.round(trySz * 1.35);
      let estY = yCur;
      for (const r of rows) {{
        const tagW = r.tag ? 114 : 0;
        const lines = wrapLines(ctx, r.text, maxW - tagW, trySz, '700', '"Kalam", cursive');
        estY += lines.length * tryLh + 10;
      }}
      if (estY <= 684) {{ SZ = trySz; LH = tryLh; break; }}
      SZ = 14; LH = 19;
    }}

    // Live handwriting synced to voiceover
    for (const r of rows) {{
      if (t < r.t0) break;
      const dur = Math.max(0.45, (r.t1 - r.t0) * 0.92);
      const prog = clamp((t - r.t0) / dur, 0, 1);
      const tagW = r.tag ? 114 : 0;
      const textX = 28 + tagW;
      const lines = wrapLines(ctx, r.text, maxW - tagW, SZ, '700', '"Kalam", cursive');

      if (r.tag) {{
        ctx.save();
        ctx.globalAlpha = clamp(prog * 3, 0, 1);
        txt(ctx, r.tag, 28, yCur, r.tagCol || '#38bdf8', 12, 'left', '800', '"Inter", sans-serif');
        ctx.restore();
      }}

      const totalChars = lines.join('').length;
      const shownChars = Math.floor(totalChars * prog);
      let acc = 0;
      for (let li = 0; li < lines.length; li++) {{
        const ln = lines[li];
        const take = clamp(shownChars - acc, 0, ln.length);
        const partial = ln.slice(0, take);
        if (partial.length > 0) {{
          txt(ctx, partial, textX, yCur, r.col || '#f8fafc', SZ, 'left', '700', '"Kalam", cursive');
          if (prog < 0.99 && take < ln.length) {{
            ctx.save();
            ctx.font = '700 ' + SZ + 'px "Kalam", cursive';
            const pw = ctx.measureText(partial).width;
            ctx.fillStyle = '#fbbf24';
            ctx.beginPath(); ctx.arc(textX + pw + 4, yCur, 2.2, 0, Math.PI * 2); ctx.fill();
            ctx.restore();
          }}
        }}
        acc += ln.length;
        yCur += LH;
      }}
      yCur += 10;
    }}

    // Bottom-right watermark & progress bar
    ctx.save();
    ctx.globalAlpha = 0.20;
    txt(ctx, 'jhadekartik', 1256, 700, '#ffffff', 13, 'right', '700');
    ctx.restore();

    ctx.fillStyle = 'rgba(255,255,255,0.08)';
    ctx.fillRect(0, 715, 1280, 5);
    ctx.fillStyle = '#38bdf8';
    ctx.fillRect(0, 715, 1280 * clamp(t / TOTAL_DUR, 0, 1), 5);
  }}

  function renderFrame(ctx, t) {{
    ctx.save();
    let sl = SLIDES[0];
    for (const s of SLIDES) {{
      if (t >= s.t_start && t < s.t_end) {{ sl = s; break; }}
    }}
    if (t >= SLIDES[SLIDES.length - 1].t_end) sl = SLIDES[SLIDES.length - 1];
    renderSlide(ctx, sl, t - sl.t_start, t);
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
