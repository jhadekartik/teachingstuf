"""
Upgraded Direct-on-Black Handwriting Engine for Class 9 Maths Ch 4 (2 Parts).
  - Pure #000000 black background, ZERO card boxes
  - Animated pen-drawn boxes (drawPenBox) around key formulas & final answers
  - Auto-wrapped text with ctx.measureText so NOTHING ever overflows 1280x720
  - Snappy audio-locked handwriting (0.40s - 3.0s) so writing never lags voice
  - Documentary SFX on concept pages; calm silent vibe during problem solving
"""
import json


def make_story_js(pages, dur, header_text):
    pages_json = json.dumps(pages, ensure_ascii=False)
    return f"""(function () {{
  const TOTAL_DUR = {dur:.3f};
  const PAGES = {pages_json};
  const HEADER_TEXT = {json.dumps(header_text)};

  // Documentary SFX only on concept/intro pages; silent teaching vibe on solve pages
  const CUES = [];
  PAGES.forEach((pg) => {{
    const isConcept = (pg.mood || 'solve') === 'concept';
    CUES.push({{ t: pg.t0, kind: isConcept ? 'whoosh' : 'soft_whoosh' }});
    if (isConcept) {{
      (pg.rows || []).forEach((r, ri) => {{
        if (ri > 0 && r.kind === 'ans') {{
          CUES.push({{ t: r.t0, kind: 'chime' }});
        }}
      }});
    }}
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
          k.hiss(c.t, {{ color: 'pink', dur: 0.22, filter: 'bandpass', ff: [[0, 380], [0.11, 1180], [0.22, 460]], q: 1.0, gain: 0.11, a: 0.03, soft: true }});
        }} else if (c.kind === 'soft_whoosh') {{
          k.hiss(c.t, {{ color: 'pink', dur: 0.14, filter: 'bandpass', ff: [[0, 320], [0.07, 740], [0.14, 380]], q: 1.1, gain: 0.045, a: 0.02, soft: true }});
        }} else if (c.kind === 'chime') {{
          k.voice(c.t, {{ f: k.hz('E5'), dur: 0.36, gain: 0.06, a: 0.004, verb: 0.18, soft: true }});
          k.voice(c.t + 0.06, {{ f: k.hz('B5'), dur: 0.42, gain: 0.05, a: 0.004, verb: 0.18, soft: true }});
        }}
      }}
    }}
  }};

  const HW = '"Kalam", cursive';

  function clamp(v, lo, hi) {{ return Math.max(lo, Math.min(hi, v)); }}
  function easeOut(t) {{ t = clamp(t, 0, 1); return 1 - Math.pow(1 - t, 3); }}

  function txt(ctx, str, x, y, col, sz, al, wt) {{
    ctx.save();
    ctx.fillStyle = col || '#f8fafc';
    ctx.font = (wt || '700') + ' ' + (sz || 22) + 'px "Inter", sans-serif';
    ctx.textAlign = al || 'left';
    ctx.textBaseline = 'middle';
    ctx.fillText(String(str || ''), x, y);
    ctx.restore();
  }}

  function hw(ctx, str, x, y, col, sz, wt, al) {{
    ctx.save();
    ctx.fillStyle = col || '#f8fafc';
    ctx.font = (wt || '700') + ' ' + (sz || 24) + 'px ' + HW;
    ctx.textAlign = al || 'left';
    ctx.textBaseline = 'middle';
    ctx.fillText(String(str || ''), x, y);
    ctx.restore();
  }}

  function wrapHW(ctx, str, maxW, sz, wt) {{
    ctx.save();
    ctx.font = (wt || '700') + ' ' + sz + 'px ' + HW;
    const words = String(str || '').split(' ');
    const out = [];
    let cur = '';
    for (const w of words) {{
      const test = cur ? (cur + ' ' + w) : w;
      if (ctx.measureText(test).width <= maxW) {{
        cur = test;
      }} else {{
        if (cur) out.push(cur);
        // If single token is wider than maxW, hard-split cleanly
        if (ctx.measureText(w).width > maxW) {{
          let chunk = '';
          for (const ch of w) {{
            if (ctx.measureText(chunk + ch).width <= maxW) chunk += ch;
            else {{ if (chunk) out.push(chunk); chunk = ch; }}
          }}
          cur = chunk;
        }} else {{
          cur = w;
        }}
      }}
    }}
    if (cur) out.push(cur);
    ctx.restore();
    return out;
  }}

  // Fast animated pen-drawn rectangle (no filled card!) around key formulas/answers
  function drawPenBox(ctx, x, y, w, h, col, prog) {{
    const p = clamp(prog, 0, 1);
    if (p <= 0) return;
    const perim = 2 * (w + h);
    let rem = perim * easeOut(p);
    ctx.save();
    ctx.strokeStyle = col || '#fbbf24';
    ctx.lineWidth = 2.6;
    ctx.lineCap = 'round';
    ctx.lineJoin = 'round';
    ctx.beginPath();
    ctx.moveTo(x, y);
    // Top edge
    const s1 = Math.min(rem, w);
    ctx.lineTo(x + s1, y);
    rem -= s1;
    if (rem > 0) {{
      const s2 = Math.min(rem, h);
      ctx.lineTo(x + w, y + s2);
      rem -= s2;
    }}
    if (rem > 0) {{
      const s3 = Math.min(rem, w);
      ctx.lineTo(x + w - s3, y + h);
      rem -= s3;
    }}
    if (rem > 0) {{
      const s4 = Math.min(rem, h);
      ctx.lineTo(x, y + h - s4);
    }}
    ctx.stroke();
    ctx.restore();
  }}

  function drawWatermark(ctx) {{
    ctx.save();
    ctx.globalAlpha = 0.05;
    txt(ctx, 'jhadekartik', 640, 360, '#ffffff', 68, 'center', '900');
    ctx.globalAlpha = 0.22;
    txt(ctx, 'jhadekartik', 1248, 696, '#94a3b8', 14, 'right', '700');
    ctx.restore();
  }}

  function drawIsoCube(ctx, x, y, s, colTop, colLeft, colRight, lbl) {{
    const dx = s * 0.65, dy = s * 0.35;
    ctx.save();
    ctx.fillStyle = colLeft; ctx.strokeStyle = '#0f172a'; ctx.lineWidth = 2;
    ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x + s, y); ctx.lineTo(x + s, y + s); ctx.lineTo(x, y + s); ctx.closePath();
    ctx.fill(); ctx.stroke();
    ctx.fillStyle = colTop;
    ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x + dx, y - dy); ctx.lineTo(x + s + dx, y - dy); ctx.lineTo(x + s, y); ctx.closePath();
    ctx.fill(); ctx.stroke();
    ctx.fillStyle = colRight;
    ctx.beginPath(); ctx.moveTo(x + s, y); ctx.lineTo(x + s + dx, y - dy); ctx.lineTo(x + s + dx, y + s - dy); ctx.lineTo(x + s, y + s); ctx.closePath();
    ctx.fill(); ctx.stroke();
    if (lbl) txt(ctx, lbl, x + s * 0.5, y + s * 0.5, '#020617', 16, 'center', '900');
    ctx.restore();
  }}

  function drawDiagram(ctx, kind, x, y, w, h, p, elapsed, extra) {{
    ctx.save();
    // Fast 0.9s reveal for diagrams
    const dp = easeOut(clamp(elapsed / 0.9, 0, 1));
    ctx.globalAlpha = dp;
    const cx = x + w / 2, cy = y + h / 2;

    if (kind === 'square_ab_plus') {{
      const s = Math.min(w, h) * 0.66;
      const sx = cx - s / 2, sy = cy - s / 2 + 8;
      const a = s * 0.68, b = s * 0.32;
      ctx.fillStyle = 'rgba(250, 204, 21, 0.85)'; ctx.fillRect(sx, sy, a, a);
      ctx.fillStyle = 'rgba(52, 211, 153, 0.85)'; ctx.fillRect(sx + a, sy, b, a);
      ctx.fillStyle = 'rgba(52, 211, 153, 0.85)'; ctx.fillRect(sx, sy + a, a, b);
      ctx.fillStyle = 'rgba(167, 139, 250, 0.85)'; ctx.fillRect(sx + a, sy + a, b, b);
      ctx.strokeStyle = '#ffffff'; ctx.lineWidth = 2.5; ctx.strokeRect(sx, sy, s, s);
      ctx.beginPath(); ctx.moveTo(sx + a, sy); ctx.lineTo(sx + a, sy + s);
      ctx.moveTo(sx, sy + a); ctx.lineTo(sx + s, sy + a); ctx.stroke();
      hw(ctx, 'a', sx + a / 2, sy - 18, '#fbbf24', 20, '700', 'center');
      hw(ctx, 'b', sx + a + b / 2, sy - 18, '#34d399', 20, '700', 'center');
      hw(ctx, 'a', sx - 18, sy + a / 2, '#fbbf24', 20, '700', 'center');
      hw(ctx, 'b', sx - 18, sy + a + b / 2, '#34d399', 20, '700', 'center');
      txt(ctx, 'a²', sx + a / 2, sy + a / 2, '#020617', 24, 'center', '900');
      txt(ctx, 'ab', sx + a + b / 2, sy + a / 2, '#020617', 18, 'center', '900');
      txt(ctx, 'ab', sx + a / 2, sy + a + b / 2, '#020617', 18, 'center', '900');
      txt(ctx, 'b²', sx + a + b / 2, sy + a + b / 2, '#020617', 18, 'center', '900');
      hw(ctx, '(a + b)² = a² + 2ab + b²', cx, y + h - 24, '#fbbf24', 22, '700', 'center');
      drawPenBox(ctx, cx - 155, y + h - 44, 310, 40, '#fbbf24', dp);
    }} else if (kind === 'square_ab_minus') {{
      const s = Math.min(w, h) * 0.66;
      const sx = cx - s / 2, sy = cy - s / 2 + 8;
      const ab = s * 0.66, b = s * 0.34;
      ctx.fillStyle = 'rgba(226, 232, 240, 0.9)'; ctx.fillRect(sx, sy, ab, ab);
      ctx.fillStyle = 'rgba(251, 191, 36, 0.85)'; ctx.fillRect(sx, sy + ab, ab, b);
      ctx.fillStyle = 'rgba(239, 68, 68, 0.82)'; ctx.fillRect(sx + ab, sy, b, s);
      ctx.strokeStyle = '#ffffff'; ctx.lineWidth = 2.5; ctx.strokeRect(sx, sy, s, s);
      ctx.beginPath(); ctx.moveTo(sx + ab, sy); ctx.lineTo(sx + ab, sy + s);
      ctx.moveTo(sx, sy + ab); ctx.lineTo(sx + ab, sy + ab); ctx.stroke();
      hw(ctx, 'a − b', sx + ab / 2, sy - 18, '#e2e8f0', 18, '700', 'center');
      hw(ctx, 'b', sx + ab + b / 2, sy - 18, '#f87171', 18, '700', 'center');
      txt(ctx, '(a − b)²', sx + ab / 2, sy + ab / 2, '#020617', 20, 'center', '900');
      txt(ctx, 'b(a − b)', sx + ab / 2, sy + ab + b / 2, '#020617', 15, 'center', '900');
      txt(ctx, 'ab', sx + ab + b / 2, sy + s / 2, '#ffffff', 18, 'center', '900');
      hw(ctx, '(a − b)² = a² − 2ab + b²', cx, y + h - 24, '#38bdf8', 22, '700', 'center');
      drawPenBox(ctx, cx - 155, y + h - 44, 310, 40, '#38bdf8', dp);
    }} else if (kind === 'square_abc') {{
      const s = Math.min(w, h) * 0.66;
      const sx = cx - s / 2, sy = cy - s / 2 + 8;
      const da = s * 0.48, db = s * 0.32, dc = s * 0.20;
      const lens = [da, db, dc], names = ['a', 'b', 'c'];
      const cols = [
        ['#ef4444', '#fb923c', '#818cf8'],
        ['#fb923c', '#facc15', '#34d399'],
        ['#818cf8', '#34d399', '#38bdf8']
      ];
      let yy = sy;
      for (let r = 0; r < 3; r++) {{
        let xx = sx;
        for (let c = 0; c < 3; c++) {{
          ctx.fillStyle = cols[r][c]; ctx.globalAlpha = 0.85 * dp;
          ctx.fillRect(xx, yy, lens[c], lens[r]);
          ctx.globalAlpha = dp;
          ctx.strokeStyle = '#ffffff'; ctx.lineWidth = 1.5;
          ctx.strokeRect(xx, yy, lens[c], lens[r]);
          const lbl = r === c ? names[r] + '²' : names[Math.min(r, c)] + names[Math.max(r, c)];
          txt(ctx, lbl, xx + lens[c] / 2, yy + lens[r] / 2, '#020617', 14, 'center', '900');
          xx += lens[c];
        }}
        yy += lens[r];
      }}
      hw(ctx, '(a+b+c)² = a²+b²+c²+2ab+2bc+2ca', cx, y + h - 24, '#fbbf24', 19, '700', 'center');
      drawPenBox(ctx, cx - 195, y + h - 44, 390, 40, '#fbbf24', dp);
    }} else if (kind === 'diff_squares') {{
      const s = Math.min(w, h) * 0.64;
      const sx = cx - s / 2, sy = cy - s / 2 + 8;
      const ab = s * 0.72, b = s * 0.28;
      ctx.fillStyle = 'rgba(52, 211, 153, 0.8)'; ctx.fillRect(sx, sy, ab, ab);
      ctx.fillStyle = 'rgba(244, 114, 182, 0.8)'; ctx.fillRect(sx + ab, sy, b, ab);
      ctx.fillStyle = 'rgba(244, 114, 182, 0.45)'; ctx.fillRect(sx, sy + ab, ab, b);
      ctx.strokeStyle = '#ffffff'; ctx.lineWidth = 2; ctx.strokeRect(sx, sy, s, s);
      txt(ctx, '(a − b)²', sx + ab / 2, sy + ab / 2, '#020617', 18, 'center', '900');
      txt(ctx, 'b(a−b)', sx + ab + b / 2, sy + ab / 2, '#020617', 13, 'center', '900');
      txt(ctx, 'b²', sx + ab + b / 2, sy + ab + b / 2, '#ffffff', 16, 'center', '900');
      hw(ctx, 'a² = (a + b)(a − b) + b²', cx, y + h - 24, '#34d399', 21, '700', 'center');
      drawPenBox(ctx, cx - 150, y + h - 44, 300, 40, '#34d399', dp);
    }} else if (kind === 'algebra_tiles_1') {{
      const s = Math.min(w, h) * 0.62;
      const sx = cx - s / 2, sy = cy - s / 2 + 8;
      const xw = s * 0.52, tw = (s - xw) / 3, th = (s - xw) / 4;
      ctx.fillStyle = '#facc15'; ctx.fillRect(sx, sy, xw, xw);
      ctx.strokeStyle = '#020617'; ctx.lineWidth = 2; ctx.strokeRect(sx, sy, xw, xw);
      txt(ctx, 'x²', sx + xw / 2, sy + xw / 2, '#020617', 24, 'center', '900');
      for (let i = 0; i < 3; i++) {{
        ctx.fillStyle = '#38bdf8'; ctx.fillRect(sx + xw + i * tw, sy, tw, xw);
        ctx.strokeRect(sx + xw + i * tw, sy, tw, xw);
        txt(ctx, 'x', sx + xw + (i + 0.5) * tw, sy + xw / 2, '#020617', 15, 'center', '900');
      }}
      for (let j = 0; j < 4; j++) {{
        ctx.fillStyle = '#38bdf8'; ctx.fillRect(sx, sy + xw + j * th, xw, th);
        ctx.strokeRect(sx, sy + xw + j * th, xw, th);
        txt(ctx, 'x', sx + xw / 2, sy + xw + (j + 0.5) * th, '#020617', 14, 'center', '900');
      }}
      for (let i = 0; i < 3; i++) for (let j = 0; j < 4; j++) {{
        ctx.fillStyle = '#f87171'; ctx.fillRect(sx + xw + i * tw, sy + xw + j * th, tw, th);
        ctx.strokeRect(sx + xw + i * tw, sy + xw + j * th, tw, th);
        txt(ctx, '1', sx + xw + (i + 0.5) * tw, sy + xw + (j + 0.5) * th, '#ffffff', 12, 'center', '900');
      }}
      hw(ctx, 'x + 3', sx + s / 2, sy - 18, '#fbbf24', 19, '700', 'center');
      hw(ctx, 'x + 4', sx - 32, sy + s / 2, '#38bdf8', 19, '700', 'center');
      hw(ctx, 'x² + 7x + 12 = (x + 3)(x + 4)', cx, y + h - 24, '#34d399', 20, '700', 'center');
      drawPenBox(ctx, cx - 175, y + h - 44, 350, 40, '#34d399', dp);
    }} else if (kind === 'cube_ab_plus') {{
      drawIsoCube(ctx, x + 40, cy - 35, 68, '#93c5fd', '#60a5fa', '#3b82f6', 'a³');
      txt(ctx, '+', x + 168, cy, '#ffffff', 26, 'center', '900');
      drawIsoCube(ctx, x + 195, cy - 25, 54, '#fde047', '#facc15', '#eab308', '3a²b');
      txt(ctx, '+', x + 300, cy, '#ffffff', 26, 'center', '900');
      drawIsoCube(ctx, x + 328, cy - 18, 44, '#6ee7b7', '#34d399', '#10b981', '3ab²');
      txt(ctx, '+', x + 416, cy, '#ffffff', 26, 'center', '900');
      drawIsoCube(ctx, x + 440, cy - 10, 34, '#c4b5fd', '#a78bfa', '#8b5cf6', 'b³');
      hw(ctx, '(a + b)³ = a³ + 3a²b + 3ab² + b³', cx, y + h - 24, '#fbbf24', 20, '700', 'center');
      drawPenBox(ctx, cx - 185, y + h - 44, 370, 40, '#fbbf24', dp);
    }} else if (kind === 'num_box' && extra) {{
      // Pure handwriting breakdown with pen-drawn box ONLY around final answer (NO card boxes!)
      txt(ctx, 'KEY FORMULA / BREAKDOWN', cx, y + 26, '#38bdf8', 14, 'center', '900');
      let ry = y + 66;
      const items = [
        {{ text: extra.expr || '', col: '#ffffff', sz: 28 }},
        {{ text: extra.split || '', col: '#fbbf24', sz: 22 }},
        {{ text: extra.ab || '', col: '#94a3b8', sz: 19 }},
        {{ text: extra.terms || '', col: '#e2e8f0', sz: 21 }}
      ];
      items.forEach((it) => {{
        if (!it.text) return;
        const wLines = wrapHW(ctx, it.text, w - 32, it.sz, '700');
        wLines.forEach((ln) => {{
          hw(ctx, ln, cx, ry, it.col, it.sz, '700', 'center');
          ry += Math.round(it.sz * 1.38);
        }});
        ry += 8;
      }});
      if (extra.ans) {{
        const ansLines = wrapHW(ctx, extra.ans, w - 48, 24, '700');
        const boxH = ansLines.length * 34 + 18;
        const boxY = Math.min(ry + 6, y + h - boxH - 12);
        drawPenBox(ctx, x + 22, boxY, w - 44, boxH, '#34d399', dp);
        ansLines.forEach((ln, idx) => {{
          hw(ctx, ln, cx, boxY + 26 + idx * 34, '#34d399', 24, '700', 'center');
        }});
      }}
    }} else if (kind === 'identities_map') {{
      const ids = [
        '(x+y)² = x² + 2xy + y²',
        '(x−y)² = x² − 2xy + y²',
        '(x+y+z)² = x²+y²+z² + 2(xy+yz+zx)',
        '(x+y)(x−y) = x² − y²',
        '(x+a)(x+b) = x² + (a+b)x + ab',
        '(ax+b)(cx+d) = acx² + (ad+bc)x + bd',
        'x³ − y³ = (x−y)(x² + xy + y²)',
        'x³ + y³ = (x+y)(x² − xy + y²)',
        '(x+y)³ = x³ + 3x²y + 3xy² + y³',
        '(x−y)³ = x³ − 3x²y + 3xy² − y³',
        'x³+y³+z³−3xyz = (x+y+z)(x²+y²+z²−xy−yz−zx)'
      ];
      txt(ctx, 'ALL 11 ALGEBRAIC IDENTITIES', cx, y + 24, '#fbbf24', 15, 'center', '900');
      ids.forEach((line, idx) => {{
        const rowY = y + 56 + idx * 34;
        const wLines = wrapHW(ctx, (idx + 1) + '. ' + line, w - 24, 17, '700');
        hw(ctx, wLines[0], x + 16, rowY, idx % 2 === 0 ? '#e2e8f0' : '#7dd3fc', 17, '700', 'left');
      }});
    }} else {{
      // Generic pure handwriting highlight with pen-drawn box on final line
      txt(ctx, (extra && extra.title) || 'KEY STEPS', cx, y + 26, '#38bdf8', 14, 'center', '900');
      const lines = (extra && extra.lines) || [];
      let ry = y + 72;
      lines.forEach((ln, idx) => {{
        const isLast = idx === lines.length - 1;
        const sz = isLast ? 22 : 20;
        const wLines = wrapHW(ctx, ln, w - 40, sz, '700');
        if (isLast && wLines.length) {{
          const bh = wLines.length * 32 + 16;
          drawPenBox(ctx, x + 18, ry - 18, w - 36, bh, '#34d399', dp);
        }}
        wLines.forEach((wl) => {{
          hw(ctx, wl, cx, ry, isLast ? '#34d399' : '#f8fafc', sz, '700', 'center');
          ry += 32;
        }});
        ry += 10;
      }});
    }}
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
    const elapsed = Math.max(0, t - pg.t0);
    const p = clamp(elapsed / Math.max(0.1, pg.t1 - pg.t0), 0, 1);

    // Top Header Bar (clean, zero page numbers!)
    ctx.fillStyle = '#071324';
    ctx.fillRect(0, 0, 1280, 48);
    ctx.fillStyle = '#38bdf8';
    ctx.fillRect(0, 46, 1280, 2);
    txt(ctx, HEADER_TEXT, 24, 24, '#38bdf8', 14, 'left', '900');
    txt(ctx, pg.badge || '', 1256, 24, '#fbbf24', 14, 'right', '900');

    // Page Title wrapped safely inside 1280px
    const titleLines = wrapHW(ctx, pg.title || '', 1220, 27, '700');
    titleLines.slice(0, 2).forEach((ln, i) => hw(ctx, ln, 28, 76 + i * 32, '#fbbf24', 27, '700'));
    let y0 = 76 + Math.min(2, titleLines.length) * 32 + 8;

    const hasRight = !!(pg.diagram && pg.diagram !== 'none');
    if (hasRight) {{
      ctx.strokeStyle = 'rgba(148, 163, 184, 0.16)';
      ctx.setLineDash([6, 6]);
      ctx.beginPath(); ctx.moveTo(724, y0); ctx.lineTo(724, 696); ctx.stroke();
      ctx.setLineDash([]);
    }}

    const LX = 30, LW = hasRight ? 676 : 1216;
    const qLines = wrapHW(ctx, pg.question || pg.subtitle || '', LW, 19, '400');
    qLines.slice(0, 3).forEach((ln, i) => hw(ctx, ln, LX, y0 + i * 26, '#94a3b8', 19, '400'));
    y0 += Math.min(3, qLines.length) * 26 + (qLines.length ? 12 : 0);

    // Spacious step-by-step layout (26px target, scales cleanly only if needed)
    const rows = pg.rows || [];
    function layout(sz) {{
      const lh = Math.round(sz * 1.44);
      let y = y0;
      const items = [];
      rows.forEach((r) => {{
        const src = (r.lines && r.lines.length) ? r.lines : [r.txt || ''];
        const lines = [];
        src.forEach((s) => wrapHW(ctx, s, LW - 24, sz, '700').forEach((w) => lines.push(w)));
        const hasLbl = !!r.lbl;
        const ly = y;
        if (hasLbl) y += Math.round(sz * 0.98);
        items.push({{ r, lines, ly, y, lh, hasLbl }});
        y += lines.length * lh + Math.round(sz * 0.48);
      }});
      return {{ items, bottom: y }};
    }}
    let SZ = 26, L = layout(SZ);
    while (L.bottom > 688 && SZ > 17) {{ SZ -= 1; L = layout(SZ); }}

    L.items.forEach((it) => {{
      const r = it.r;
      if (t < r.t0 - 0.03) return;
      const isAns = r.kind === 'ans';
      const isFormula = r.kind === 'formula';
      // Snappy writing: finishes in 60% of clip duration (capped at 3.0s) so voice NEVER outruns pen!
      const dur = clamp((r.t1 - r.t0) * 0.60, 0.40, 3.0);
      const prog = clamp((t - r.t0) / dur, 0, 1);
      const total = it.lines.reduce((a, s) => a + s.length, 0);
      let remain = Math.floor(total * prog + 0.0001);

      if (it.hasLbl) {{
        ctx.save();
        ctx.font = '900 ' + Math.max(12, Math.round(SZ * 0.56)) + 'px "Inter", sans-serif';
        ctx.fillStyle = isAns ? '#34d399' : (isFormula ? '#fbbf24' : '#38bdf8');
        ctx.textBaseline = 'middle';
        ctx.fillText(String(r.lbl).toUpperCase(), LX, it.ly + Math.round(SZ * 0.4));
        ctx.restore();
      }}

      let penX = null, penY = null;
      let maxW = 0;
      it.lines.forEach((ln, li) => {{
        if (remain <= 0) return;
        const show = ln.slice(0, remain);
        remain -= ln.length;
        const yy = it.y + li * it.lh + Math.round(it.lh * 0.46);
        const col = isAns ? '#4ade80' : (isFormula ? '#fde047' : '#f8fafc');
        hw(ctx, show, LX + 16, yy, col, SZ, '700');
        ctx.save();
        ctx.font = '700 ' + SZ + 'px ' + HW;
        const wdt = ctx.measureText(show).width;
        ctx.restore();
        if (wdt > maxW) maxW = wdt;
        penX = LX + 16 + wdt; penY = yy;
      }});

      // Pen-drawn box around final answers & key formulas!
      if ((isAns || isFormula) && maxW > 0) {{
        const boxProg = clamp((t - (r.t0 + dur * 0.65)) / 0.45, 0, 1);
        const bh = it.lines.length * it.lh + 8;
        drawPenBox(ctx, LX + 8, it.y - 4, Math.min(LW - 12, maxW + 20), bh, isAns ? '#4ade80' : '#fbbf24', boxProg);
      }}

      if (prog < 1 && penX !== null) {{
        ctx.save();
        ctx.fillStyle = '#fbbf24';
        ctx.beginPath(); ctx.arc(penX + 4, penY + 4, 3.6, 0, Math.PI * 2); ctx.fill();
        ctx.restore();
      }}
    }});

    if (hasRight) {{
      drawDiagram(ctx, pg.diagram, 742, 128, 514, 540, p, elapsed, pg.extra);
    }}

    drawWatermark(ctx);
    ctx.restore();
  }}
}})();
"""
