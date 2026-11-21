"""
Direct-on-Black Handwriting Engine for Class 9 Maths Ch 11 (The World of Algorithms, 2 Parts).
  - Pure #000000 black background, ZERO card boxes, ZERO green/yellow boxes (no drawPenBox!)
  - Prominent top-bar mode pill: CONCEPT / EXAMPLE / EXERCISE / ACTIVITY / SUMMARY
  - Crisp smaller handwriting & pen size (SZ=20 default, pen dot r=2.2)
  - Live voice-synced writing (dur = Math.max(0.45, (r.t1 - r.t0) * 0.92), no 3.0s cap!)
  - Dedicated Ch 11 diagrams:
      addition_trace, divisor_trace, euclid_tiling, long_div_gcd, algo_flow
"""
import json


def make_story_js(pages, dur, header_text):
    pages_json = json.dumps(pages, ensure_ascii=False)
    return f"""(function () {{
  const TOTAL_DUR = {dur:.3f};
  const PAGES = {pages_json};
  const HEADER_TEXT = {json.dumps(header_text)};

  const CUES = [];
  PAGES.forEach((pg) => {{
    const isConcept = (pg.mood || 'solve') === 'concept' || pg.mood === 'summary';
    CUES.push({{ t: pg.t0, kind: isConcept ? 'whoosh' : 'soft_whoosh' }});
    if (isConcept) {{
      (pg.rows || []).forEach((r, ri) => {{
        if (ri > 0 && (r.kind === 'ans' || r.kind === 'formula')) {{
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
    ctx.font = (wt || '700') + ' ' + (sz || 18) + 'px "Inter", sans-serif';
    ctx.textAlign = al || 'left';
    ctx.textBaseline = 'middle';
    ctx.fillText(String(str || ''), x, y);
    ctx.restore();
  }}

  function hw(ctx, str, x, y, col, sz, wt, al) {{
    ctx.save();
    ctx.fillStyle = col || '#f8fafc';
    ctx.font = (wt || '700') + ' ' + (sz || 20) + 'px ' + HW;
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
        if (ctx.measureText(w).width > maxW) {{
          let chunk = '';
          for (const ch of w) {{
            if (ctx.measureText(chunk + ch).width <= maxW) chunk += ch;
            else {{ out.push(chunk); chunk = ch; }}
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

  function drawWatermark(ctx) {{
    ctx.save();
    ctx.globalAlpha = 0.04;
    ctx.fillStyle = '#ffffff';
    ctx.font = '800 44px "Inter", sans-serif';
    ctx.textAlign = 'center';
    ctx.textBaseline = 'middle';
    ctx.translate(640, 380);
    ctx.rotate(-0.22);
    ctx.fillText('jhadekartik', 0, 0);
    ctx.restore();

    ctx.save();
    ctx.globalAlpha = 0.20;
    ctx.fillStyle = '#94a3b8';
    ctx.font = '700 13px "Inter", sans-serif';
    ctx.textAlign = 'right';
    ctx.textBaseline = 'middle';
    ctx.fillText('jhadekartik', 1258, 704);
    ctx.restore();
  }}

  function drawAdditionTrace(ctx, x, y, w, h, p) {{
    txt(ctx, '473 + 695: Place-Value Addition', x + w / 2, y + 18, '#fbbf24', 15, 'center', '900');
    const prog = easeOut(clamp(p * 1.25, 0, 1));
    // Dots visual at top
    txt(ctx, 'Counting Dots (5 + 7 = 12):', x + 28, y + 58, '#94a3b8', 12, 'left', '700');
    for (let i = 0; i < 5; i++) {{
      ctx.fillStyle = '#fbbf24';
      ctx.beginPath(); ctx.arc(x + 42 + i * 24, y + 84, 7, 0, Math.PI * 2); ctx.fill();
    }}
    for (let i = 0; i < 7; i++) {{
      ctx.fillStyle = '#38bdf8';
      ctx.beginPath(); ctx.arc(x + 42 + i * 24, y + 108, 7, 0, Math.PI * 2); ctx.fill();
    }}

    // Column addition stages
    const stages = [
      {{ lbl: 'Step 2 (Units)', carry: '   ', ans: '   8' }},
      {{ lbl: 'Step 3 (Tens)',  carry: '1  ', ans: '  68' }},
      {{ lbl: 'Step 3+5 (Hundreds)', carry: '11 ', ans: '1168' }},
    ];
    const st = prog < 0.35 ? 0 : (prog < 0.7 ? 1 : 2);
    const s = stages[st];
    const cx = x + w / 2, cy = y + 230;
    txt(ctx, s.lbl, cx, cy - 68, '#38bdf8', 13, 'center', '800');
    hw(ctx, s.carry, cx + 12, cy - 38, '#f43f5e', 20, '700', 'center');
    hw(ctx, '  4 7 3', cx, cy, '#f8fafc', 30, '700', 'center');
    hw(ctx, '+ 6 9 5', cx, cy + 40, '#f8fafc', 30, '700', 'center');
    ctx.strokeStyle = '#fbbf24';
    ctx.lineWidth = 2.5;
    ctx.beginPath(); ctx.moveTo(cx - 95, cy + 64); ctx.lineTo(cx + 95, cy + 64); ctx.stroke();
    hw(ctx, s.ans, cx + 8, cy + 92, '#4ade80', 32, '700', 'center');

    txt(ctx, '3-digit -> 5-digit: 100x dots vs only +2 columns!', x + w / 2, y + 400, '#34d399', 13, 'center', '800');
  }}

  function drawDivisorTrace(ctx, x, y, w, h, p, extra) {{
    const d = extra || {{}};
    txt(ctx, d.title || 'Executing divisors(18)', x + w / 2, y + 18, '#fbbf24', 15, 'center', '900');
    const steps = d.steps || [
      ['Start', '[]'],
      ['j = 1 divides 18', '[1]'],
      ['j = 2 divides 18', '[1, 2]'],
      ['j = 3 divides 18', '[1, 2, 3]'],
      ['j = 4, 5 skip', '[1, 2, 3]'],
      ['j = 6 divides 18', '[1, 2, 3, 6]'],
      ['j = 9 divides 18', '[1, 2, 3, 6, 9]'],
      ['j = 18 divides 18', '[1, 2, 3, 6, 9, 18]'],
    ];
    const prog = easeOut(clamp(p * 1.2, 0, 1));
    steps.forEach((st, idx) => {{
      if (idx / steps.length > prog) return;
      const sy = y + 62 + idx * 48;
      txt(ctx, st[0], x + 20, sy, '#38bdf8', 13, 'left', '800');
      hw(ctx, st[1], x + w - 18, sy, idx === steps.length - 1 ? '#4ade80' : '#f8fafc', 17, '700', 'right');
      ctx.strokeStyle = 'rgba(148,163,184,0.16)';
      ctx.beginPath(); ctx.moveTo(x + 18, sy + 22); ctx.lineTo(x + w - 18, sy + 22); ctx.stroke();
    }});
  }}

  function drawEuclidTiling(ctx, x, y, w, h, p) {{
    txt(ctx, 'Fig 11.1: Tiling Proof — gcd(m, n) = gcd(n, m - n)', x + w / 2, y + 18, '#fbbf24', 15, 'center', '900');
    const prog = easeOut(clamp(p * 1.3, 0, 1));
    const bx = x + 28, bw = w - 56;
    const tileW = bw / 11;
    // Top bar: m = 11d
    txt(ctx, 'm (tiled by blocks of size d)', bx + bw / 2, y + 72, '#38bdf8', 13, 'center', '800');
    const n1 = Math.round(11 * prog);
    for (let i = 0; i < n1; i++) {{
      ctx.fillStyle = 'rgba(56,189,248,0.22)';
      ctx.strokeStyle = '#38bdf8';
      ctx.lineWidth = 1.6;
      ctx.fillRect(bx + i * tileW, y + 92, tileW - 3, 38);
      ctx.strokeRect(bx + i * tileW, y + 92, tileW - 3, 38);
      txt(ctx, 'd', bx + i * tileW + tileW / 2 - 1, y + 111, '#f8fafc', 12, 'center', '800');
    }}

    // Bottom bar: n = 7d, m - n = 4d
    const n2 = Math.round(7 * prog);
    for (let i = 0; i < n2; i++) {{
      ctx.fillStyle = 'rgba(251,191,36,0.22)';
      ctx.strokeStyle = '#fbbf24';
      ctx.fillRect(bx + i * tileW, y + 166, tileW - 3, 38);
      ctx.strokeRect(bx + i * tileW, y + 166, tileW - 3, 38);
      txt(ctx, 'd', bx + i * tileW + tileW / 2 - 1, y + 185, '#f8fafc', 12, 'center', '800');
    }}
    const n3 = Math.round(4 * prog);
    for (let i = 0; i < n3; i++) {{
      const tx = bx + (7 + i) * tileW;
      ctx.fillStyle = 'rgba(16,185,129,0.25)';
      ctx.strokeStyle = '#34d399';
      ctx.fillRect(tx, y + 166, tileW - 3, 38);
      ctx.strokeRect(tx, y + 166, tileW - 3, 38);
      txt(ctx, 'd', tx + tileW / 2 - 1, y + 185, '#f8fafc', 12, 'center', '800');
    }}
    txt(ctx, 'n', bx + 3.5 * tileW, y + 224, '#fbbf24', 14, 'center', '900');
    txt(ctx, 'm - n', bx + 9 * tileW, y + 224, '#34d399', 14, 'center', '900');

    // Vertical split line
    ctx.strokeStyle = '#f43f5e';
    ctx.setLineDash([5, 5]);
    ctx.beginPath(); ctx.moveTo(bx + 7 * tileW - 1, y + 84); ctx.lineTo(bx + 7 * tileW - 1, y + 232); ctx.stroke();
    ctx.setLineDash([]);

    txt(ctx, 'Every common divisor d of m and n', x + w / 2, y + 290, '#e2e8f0', 14, 'center', '700');
    txt(ctx, 'also tiles (m - n), and vice versa!', x + w / 2, y + 318, '#4ade80', 15, 'center', '900');
  }}

  function drawLongDivGcd(ctx, x, y, w, h, p, extra) {{
    const d = extra || {{}};
    txt(ctx, d.title || 'Aryabhata Long Division GCD', x + w / 2, y + 18, '#fbbf24', 15, 'center', '900');
    const lines = d.lines || [];
    const prog = easeOut(clamp(p * 1.25, 0, 1));
    lines.forEach((ln, idx) => {{
      if (idx / Math.max(1, lines.length) > prog) return;
      const ly = y + 66 + idx * 42;
      const isFinal = ln.final;
      txt(ctx, ln.left || '', x + 22, ly, '#38bdf8', 14, 'left', '800');
      hw(ctx, ln.right || '', x + w - 20, ly, isFinal ? '#4ade80' : '#f8fafc', 18, '700', 'right');
      ctx.strokeStyle = 'rgba(148,163,184,0.14)';
      ctx.beginPath(); ctx.moveTo(x + 20, ly + 18); ctx.lineTo(x + w - 20, ly + 18); ctx.stroke();
    }});
  }}

  function drawAlgoFlow(ctx, x, y, w, h, p, extra) {{
    const d = extra || {{}};
    txt(ctx, d.title || 'Algorithm Pipeline', x + w / 2, y + 18, '#fbbf24', 15, 'center', '900');
    const nodes = d.nodes || [];
    const prog = easeOut(clamp(p * 1.25, 0, 1));
    const stepH = Math.min(82, (h - 70) / Math.max(1, nodes.length));
    nodes.forEach((nd, idx) => {{
      if (idx / Math.max(1, nodes.length) > prog) return;
      const ny = y + 64 + idx * stepH;
      ctx.fillStyle = nd.col || '#38bdf8';
      ctx.beginPath(); ctx.arc(x + 36, ny, 12, 0, Math.PI * 2); ctx.fill();
      txt(ctx, String(idx + 1), x + 36, ny, '#040812', 12, 'center', '900');
      txt(ctx, nd.lbl || '', x + 60, ny - 8, nd.col || '#38bdf8', 13, 'left', '900');
      hw(ctx, nd.sub || '', x + 60, ny + 14, '#e2e8f0', 15, '400', 'left');
      if (idx < nodes.length - 1) {{
        ctx.strokeStyle = 'rgba(148,163,184,0.4)';
        ctx.lineWidth = 2;
        ctx.beginPath(); ctx.moveTo(x + 36, ny + 14); ctx.lineTo(x + 36, ny + stepH - 14); ctx.stroke();
      }}
    }});
  }}

  function drawDiagram(ctx, name, x, y, w, h, p, elapsed, extra) {{
    if (!name || name === 'none') return;
    if (name === 'addition_trace') return drawAdditionTrace(ctx, x, y, w, h, p);
    if (name === 'divisor_trace') return drawDivisorTrace(ctx, x, y, w, h, p, extra);
    if (name === 'euclid_tiling') return drawEuclidTiling(ctx, x, y, w, h, p);
    if (name === 'long_div_gcd') return drawLongDivGcd(ctx, x, y, w, h, p, extra);
    if (name === 'algo_flow') return drawAlgoFlow(ctx, x, y, w, h, p, extra);
  }}

  function drawFrame(ctx, t) {{
    ctx.save();
    ctx.fillStyle = '#000000';
    ctx.fillRect(0, 0, 1280, 720);

    let pg = PAGES[PAGES.length - 1];
    for (let i = 0; i < PAGES.length; i++) {{
      if (t < PAGES[i].t1 || i === PAGES.length - 1) {{ pg = PAGES[i]; break; }}
    }}
    const elapsed = Math.max(0, t - pg.t0);
    const p = clamp(elapsed / Math.max(0.1, pg.t1 - pg.t0), 0, 1);

    const mood = pg.mood || 'solve';
    const moodMeta = {{
      concept:  {{ lbl: 'CONCEPT',  col: '#10b981', bg: 'rgba(16,185,129,0.18)' }},
      example:  {{ lbl: 'EXAMPLE',  col: '#38bdf8', bg: 'rgba(56,189,248,0.18)' }},
      solve:    {{ lbl: 'EXERCISE', col: '#f59e0b', bg: 'rgba(245,158,11,0.18)' }},
      activity: {{ lbl: 'ACTIVITY', col: '#a855f7', bg: 'rgba(168,85,247,0.18)' }},
      summary:  {{ lbl: 'SUMMARY',  col: '#fbbf24', bg: 'rgba(251,191,36,0.18)' }},
    }}[mood] || {{ lbl: 'EXERCISE', col: '#f59e0b', bg: 'rgba(245,158,11,0.18)' }};

    // Top bar
    ctx.fillStyle = '#071324';
    ctx.fillRect(0, 0, 1280, 46);
    ctx.fillStyle = mood === 'concept' ? '#10b981' : '#38bdf8';
    ctx.fillRect(0, 44, 1280, 2);
    txt(ctx, HEADER_TEXT, 22, 23, '#38bdf8', 13, 'left', '900');

    ctx.save();
    ctx.font = '900 13px "Inter", sans-serif';
    const badgeStr = pg.badge || '';
    const badgeW = badgeStr ? ctx.measureText(badgeStr).width : 0;
    const pillW = 104, pillH = 26;
    const pillX = badgeStr ? (1256 - badgeW - 16 - pillW) : (1256 - pillW);
    ctx.fillStyle = moodMeta.bg;
    ctx.strokeStyle = moodMeta.col;
    ctx.lineWidth = 1.6;
    ctx.beginPath(); ctx.roundRect(pillX, 10, pillW, pillH, 13); ctx.fill(); ctx.stroke();
    ctx.restore();
    txt(ctx, moodMeta.lbl, pillX + pillW / 2, 23, moodMeta.col, 12, 'center', '900');
    if (badgeStr) txt(ctx, badgeStr, 1256, 23, '#fbbf24', 13, 'right', '900');

    const titleLines = wrapHW(ctx, pg.title || '', 1220, 22, '700');
    titleLines.slice(0, 2).forEach((ln, i) => hw(ctx, ln, 26, 70 + i * 28, '#fbbf24', 22, '700'));
    let y0 = 70 + Math.min(2, titleLines.length) * 28 + 6;

    const hasRight = !!(pg.diagram && pg.diagram !== 'none');
    if (hasRight) {{
      ctx.strokeStyle = 'rgba(148, 163, 184, 0.16)';
      ctx.setLineDash([6, 6]);
      ctx.beginPath(); ctx.moveTo(724, y0); ctx.lineTo(724, 696); ctx.stroke();
      ctx.setLineDash([]);
    }}

    const LX = 28, LW = hasRight ? 678 : 1220;
    const qLines = wrapHW(ctx, pg.question || pg.subtitle || '', LW, 16, '400');
    qLines.slice(0, 4).forEach((ln, i) => hw(ctx, ln, LX, y0 + i * 22, '#e2e8f0', 16, '400'));
    y0 += Math.min(4, qLines.length) * 22 + (qLines.length ? 10 : 0);

    const rows = pg.rows || [];
    function layout(sz) {{
      const lh = Math.round(sz * 1.40);
      let y = y0;
      const items = [];
      rows.forEach((r) => {{
        const src = (r.lines && r.lines.length) ? r.lines : [r.txt || ''];
        const lines = [];
        src.forEach((s) => wrapHW(ctx, s, LW - 20, sz, '700').forEach((w) => lines.push(w)));
        const hasLbl = !!r.lbl;
        const ly = y;
        if (hasLbl) y += Math.round(sz * 0.92);
        items.push({{ r, lines, ly, y, lh, hasLbl }});
        y += lines.length * lh + Math.round(sz * 0.42);
      }});
      return {{ items, bottom: y }};
    }}
    let SZ = 20, L = layout(SZ);
    while (L.bottom > 688 && SZ > 14) {{ SZ -= 1; L = layout(SZ); }}

    L.items.forEach((it) => {{
      const r = it.r;
      if (t < r.t0 - 0.03) return;
      const isAns = r.kind === 'ans';
      const isFormula = r.kind === 'formula';
      // Live voice-synced writing (NO 3.0s cap!)
      const dur = Math.max(0.45, (r.t1 - r.t0) * 0.92);
      const prog = clamp((t - r.t0) / dur, 0, 1);
      const total = it.lines.reduce((a, s) => a + s.length, 0);
      let remain = Math.floor(total * prog + 0.0001);

      if (it.hasLbl) {{
        ctx.save();
        ctx.font = '900 ' + Math.max(11, Math.round(SZ * 0.56)) + 'px "Inter", sans-serif';
        ctx.fillStyle = isAns ? '#34d399' : (isFormula ? '#fbbf24' : '#38bdf8');
        ctx.textBaseline = 'middle';
        ctx.fillText(String(r.lbl).toUpperCase(), LX, it.ly + Math.round(SZ * 0.36));
        ctx.restore();
      }}

      let penX = null, penY = null;
      it.lines.forEach((ln, li) => {{
        if (remain <= 0) return;
        const show = ln.slice(0, remain);
        remain -= ln.length;
        const yy = it.y + li * it.lh + Math.round(it.lh * 0.46);
        const col = isAns ? '#4ade80' : (isFormula ? '#fde047' : '#f8fafc');
        hw(ctx, show, LX + 14, yy, col, SZ, '700');
        ctx.save();
        ctx.font = '700 ' + SZ + 'px ' + HW;
        const wdt = ctx.measureText(show).width;
        ctx.restore();
        penX = LX + 14 + wdt; penY = yy;
      }});

      if (prog < 1 && penX !== null) {{
        ctx.save();
        ctx.fillStyle = '#fbbf24';
        ctx.beginPath(); ctx.arc(penX + 3, penY + 3, 2.2, 0, Math.PI * 2); ctx.fill();
        ctx.restore();
      }}
    }});

    if (hasRight) {{
      drawDiagram(ctx, pg.diagram, 742, 118, 514, 552, p, elapsed, pg.extra);
    }}

    drawWatermark(ctx);
    ctx.restore();
  }}
}})();
"""
