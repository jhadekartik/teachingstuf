"""
Direct-on-Black Handwriting Engine for Class 9 Maths Ch 10 (How Quantities Combine: Understanding Data, 5 Parts).
  - Pure #000000 black background, ZERO card boxes, ZERO green/yellow boxes (no drawPenBox!)
  - Prominent top-bar mode pill: CONCEPT / EXAMPLE / EXERCISE / ACTIVITY / SUMMARY
  - Crisp smaller handwriting & pen size (SZ=20 default, pen dot r=2.2)
  - Live voice-synced writing (dur = Math.max(0.45, (r.t1 - r.t0) * 0.92), no 3.0s cap!)
  - Data-driven vector visualisations for Ch 10:
      weighted_balance, mixture_beakers, cluster_bar, stacked_bar, stacked_100,
      pie_compare, number_line, table_card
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

  function drawLegend(ctx, legend, x, y, w) {{
    if (!legend || !legend.length) return y;
    const cols = Math.min(3, legend.length);
    const colW = w / cols;
    let curY = y;
    legend.forEach((it, idx) => {{
      const c = idx % cols;
      const r = Math.floor(idx / cols);
      const lx = x + c * colW;
      const ly = y + r * 22;
      ctx.fillStyle = it.col || '#38bdf8';
      ctx.fillRect(lx, ly - 6, 12, 12);
      txt(ctx, it.lbl, lx + 18, ly, '#e2e8f0', 11, 'left', '700');
      curY = ly + 18;
    }});
    return curY + 8;
  }}

  function drawStackedBar(ctx, x, y, w, h, p, extra, is100) {{
    const d = extra || {{}};
    const title = d.title || (is100 ? '100% Stacked Bar Chart' : 'Stacked Bar Chart');
    txt(ctx, title, x + w / 2, y + 14, '#fbbf24', 15, 'center', '900');
    let topY = y + 36;
    if (d.legend) topY = drawLegend(ctx, d.legend, x + 8, topY + 6, w - 16);

    const bars = d.bars || [];
    const maxVal = is100 ? 100 : (d.maxVal || 100);
    const lblW = d.lblW || 92;
    const chartX = x + lblW;
    const chartW = w - lblW - 22;
    const chartH = Math.max(120, y + h - topY - 40);
    const barGap = 14;
    const barH = Math.min(42, Math.max(20, (chartH - barGap * Math.max(1, bars.length - 1)) / Math.max(1, bars.length)));

    // Grid lines
    const ticks = d.ticks || (is100 ? [0, 25, 50, 75, 100] : [0, Math.round(maxVal * 0.25), Math.round(maxVal * 0.5), Math.round(maxVal * 0.75), maxVal]);
    ticks.forEach((tv) => {{
      const gx = chartX + (tv / maxVal) * chartW;
      ctx.strokeStyle = 'rgba(148,163,184,0.18)';
      ctx.lineWidth = 1;
      ctx.beginPath(); ctx.moveTo(gx, topY); ctx.lineTo(gx, topY + bars.length * (barH + barGap)); ctx.stroke();
      txt(ctx, is100 ? (tv + '%') : String(tv), gx, topY + bars.length * (barH + barGap) + 14, '#94a3b8', 11, 'center', '700');
    }});

    const prog = easeOut(clamp(p * 1.4, 0, 1));
    bars.forEach((b, bi) => {{
      const by = topY + bi * (barH + barGap);
      txt(ctx, b.lbl || '', chartX - 8, by + barH / 2, '#f8fafc', 12, 'right', '800');
      let curX = chartX;
      const total = (b.segs || []).reduce((acc, s) => acc + s.v, 0) || 1;
      (b.segs || []).forEach((s) => {{
        const val = is100 ? (s.v / total) * 100 : s.v;
        const sw = (val / maxVal) * chartW * prog;
        if (sw > 0.5) {{
          ctx.fillStyle = s.col || '#38bdf8';
          ctx.fillRect(curX, by, sw, barH);
          ctx.strokeStyle = '#000000';
          ctx.lineWidth = 1;
          ctx.strokeRect(curX, by, sw, barH);
          if (sw > 30 && s.txt !== false) {{
            const labelTxt = s.txt || (is100 ? Math.round(val) + '%' : String(s.v));
            txt(ctx, labelTxt, curX + sw / 2, by + barH / 2, '#040812', 11, 'center', '900');
          }}
        }}
        curX += sw;
      }});
      if (b.totalLbl && prog > 0.75) {{
        txt(ctx, b.totalLbl, curX + 6, by + barH / 2, '#fbbf24', 11, 'left', '800');
      }}
    }});
  }}

  function drawClusterBar(ctx, x, y, w, h, p, extra) {{
    const d = extra || {{}};
    txt(ctx, d.title || 'Cluster-Column Chart', x + w / 2, y + 14, '#fbbf24', 15, 'center', '900');
    let topY = y + 36;
    if (d.legend) topY = drawLegend(ctx, d.legend, x + 8, topY + 6, w - 16);

    const groups = d.groups || [];
    const maxVal = d.maxVal || 2000;
    const chartX = x + 46;
    const chartW = w - 60;
    const chartY = topY + 8;
    const chartH = Math.max(140, y + h - chartY - 46);
    const prog = easeOut(clamp(p * 1.4, 0, 1));

    // Horizontal grid
    [0, 0.25, 0.5, 0.75, 1].forEach((f) => {{
      const gy = chartY + chartH * (1 - f);
      ctx.strokeStyle = 'rgba(148,163,184,0.18)';
      ctx.lineWidth = 1;
      ctx.beginPath(); ctx.moveTo(chartX, gy); ctx.lineTo(chartX + chartW, gy); ctx.stroke();
      txt(ctx, String(Math.round(maxVal * f)), chartX - 8, gy, '#94a3b8', 11, 'right', '700');
    }});

    const gW = chartW / Math.max(1, groups.length);
    groups.forEach((g, gi) => {{
      const gx = chartX + gi * gW;
      const vals = g.vals || [];
      const bw = Math.min(20, (gW - 14) / Math.max(1, vals.length));
      const startX = gx + (gW - bw * vals.length) / 2;
      vals.forEach((v, vi) => {{
        const bh = (v.v / maxVal) * chartH * prog;
        ctx.fillStyle = v.col || '#38bdf8';
        ctx.fillRect(startX + vi * bw, chartY + chartH - bh, bw - 2, bh);
      }});
      txt(ctx, g.lbl || '', gx + gW / 2, chartY + chartH + 16, '#e2e8f0', 11, 'center', '700');
    }});
  }}

  function drawPieCompare(ctx, x, y, w, h, p, extra) {{
    const d = extra || {{}};
    txt(ctx, d.title || 'Pie Charts Comparison', x + w / 2, y + 14, '#fbbf24', 15, 'center', '900');
    let topY = y + 36;
    if (d.legend) topY = drawLegend(ctx, d.legend, x + 8, topY + 6, w - 16);

    const pies = d.pies || [];
    const prog = easeOut(clamp(p * 1.4, 0, 1));
    const n = pies.length || 1;
    const cols = n === 1 ? 1 : (n === 2 ? 2 : 2);
    const cellW = w / cols;
    const cellH = (y + h - topY - 12) / Math.ceil(n / cols);

    pies.forEach((pie, pi) => {{
      const col = pi % cols;
      const row = Math.floor(pi / cols);
      const cx = (n === 3 && pi === 2) ? (x + w / 2) : (x + col * cellW + cellW / 2);
      const cy = topY + row * cellH + cellH / 2 + 6;
      const r = Math.min(cellW, cellH) * 0.34;
      let ang = -Math.PI / 2;
      const tot = (pie.segs || []).reduce((a, s) => a + s.v, 0) || 1;
      (pie.segs || []).forEach((s) => {{
        const sweep = (s.v / tot) * Math.PI * 2 * prog;
        ctx.fillStyle = s.col || '#38bdf8';
        ctx.beginPath();
        ctx.moveTo(cx, cy);
        ctx.arc(cx, cy, r, ang, ang + sweep);
        ctx.closePath();
        ctx.fill();
        ctx.strokeStyle = '#000000';
        ctx.lineWidth = 1.5;
        ctx.stroke();
        ang += sweep;
      }});
      txt(ctx, pie.lbl || '', cx, cy + r + 16, '#fbbf24', 12, 'center', '800');
    }});
  }}

  function drawMixtureBeakers(ctx, x, y, w, h, p, extra) {{
    const d = extra || {{}};
    txt(ctx, d.title || 'Mixing Quantities', x + w / 2, y + 16, '#fbbf24', 15, 'center', '900');
    const items = d.items || [];
    const n = items.length || 1;
    const bw = Math.min(100, (w - 40) / Math.max(1, n) - 18);
    const gap = (w - n * bw) / (n + 1);
    const by = y + 70;
    const bh = 190;
    const prog = easeOut(clamp(p * 1.4, 0, 1));

    items.forEach((it, idx) => {{
      const bx = x + gap + idx * (bw + gap);
      const fillFrac = clamp(it.fill || 0.6, 0.15, 0.92) * prog;
      const fh = bh * fillFrac;
      ctx.fillStyle = it.col || 'rgba(56,189,248,0.45)';
      ctx.fillRect(bx + 3, by + bh - fh, bw - 6, fh);
      ctx.strokeStyle = '#e2e8f0';
      ctx.lineWidth = 2.5;
      ctx.beginPath();
      ctx.moveTo(bx, by);
      ctx.lineTo(bx, by + bh);
      ctx.lineTo(bx + bw, by + bh);
      ctx.lineTo(bx + bw, by);
      ctx.stroke();

      txt(ctx, it.lbl || '', bx + bw / 2, by + bh + 22, '#f8fafc', 12, 'center', '800');
      txt(ctx, it.vol || '', bx + bw / 2, by - 16, '#38bdf8', 12, 'center', '800');
      txt(ctx, it.conc || '', bx + bw / 2, by + bh - fh / 2, '#fde047', 13, 'center', '900');
    }});

    if (d.result) {{
      const ry = by + bh + 72;
      txt(ctx, d.result.title || 'Combined Mixture', x + w / 2, ry, '#34d399', 15, 'center', '900');
      txt(ctx, d.result.val || '', x + w / 2, ry + 28, '#4ade80', 18, 'center', '900');
    }}
  }}

  function drawWeightedBalance(ctx, x, y, w, h, p, extra) {{
    const d = extra || {{}};
    txt(ctx, d.title || 'Weighted Average Balance', x + w / 2, y + 16, '#fbbf24', 15, 'center', '900');
    const prog = easeOut(clamp(p * 1.4, 0, 1));
    const g1 = d.g1 || {{ lbl: 'Group 1', n: '8', avg: '165.5', col: '#38bdf8' }};
    const g2 = d.g2 || {{ lbl: 'Group 2', n: '3', avg: '149.33', col: '#fbbf24' }};

    // Draw two proportional dot clusters
    const cy1 = y + 120, cy2 = y + 250;
    txt(ctx, `${{g1.lbl}} (n=${{g1.n}}, avg=${{g1.avg}})`, x + 20, cy1 - 36, g1.col, 13, 'left', '800');
    const c1 = Math.min(12, Number(g1.n) || 5);
    for (let i = 0; i < c1; i++) {{
      if (i / c1 <= prog) {{
        ctx.fillStyle = g1.col;
        ctx.beginPath(); ctx.arc(x + 32 + i * 32, cy1, 10, 0, Math.PI * 2); ctx.fill();
      }}
    }}

    txt(ctx, `${{g2.lbl}} (n=${{g2.n}}, avg=${{g2.avg}})`, x + 20, cy2 - 36, g2.col, 13, 'left', '800');
    const c2 = Math.min(12, Number(g2.n) || 3);
    for (let i = 0; i < c2; i++) {{
      if (i / c2 <= prog) {{
        ctx.fillStyle = g2.col;
        ctx.beginPath(); ctx.arc(x + 32 + i * 32, cy2, 10, 0, Math.PI * 2); ctx.fill();
      }}
    }}

    // Combined pointer
    const ny = y + 360;
    ctx.strokeStyle = '#94a3b8';
    ctx.lineWidth = 2.5;
    ctx.beginPath(); ctx.moveTo(x + 28, ny); ctx.lineTo(x + w - 28, ny); ctx.stroke();
    const frac = clamp(d.frac || 0.27, 0.1, 0.9);
    const px = x + 28 + (w - 56) * frac * prog;
    ctx.fillStyle = '#34d399';
    ctx.beginPath(); ctx.arc(px, ny, 8, 0, Math.PI * 2); ctx.fill();
    txt(ctx, d.combLbl || 'Weighted Avg', px, ny - 22, '#4ade80', 13, 'center', '900');
    txt(ctx, g2.avg, x + 28, ny + 22, g2.col, 12, 'left', '700');
    txt(ctx, g1.avg, x + w - 28, ny + 22, g1.col, 12, 'right', '700');
  }}

  function drawNumberLine(ctx, x, y, w, h, p, extra) {{
    const d = extra || {{}};
    txt(ctx, d.title || 'Gold Price Number Line (in ₹k)', x + w / 2, y + 16, '#fbbf24', 15, 'center', '900');
    const ny = y + 130;
    const lx0 = x + 26, lx1 = x + w - 26;
    ctx.strokeStyle = '#e2e8f0';
    ctx.lineWidth = 2.5;
    ctx.beginPath(); ctx.moveTo(lx0, ny); ctx.lineTo(lx1, ny); ctx.stroke();

    const minV = d.minV || 0, maxV = d.maxV || 30;
    (d.ticks || [0, 5, 10, 15, 20, 25, 30]).forEach((tv) => {{
      const tx = lx0 + ((tv - minV) / (maxV - minV)) * (lx1 - lx0);
      ctx.beginPath(); ctx.moveTo(tx, ny - 8); ctx.lineTo(tx, ny + 8); ctx.stroke();
      txt(ctx, String(tv), tx, ny + 24, '#cbd5e1', 12, 'center', '700');
    }});

    const prog = easeOut(clamp(p * 1.4, 0, 1));
    (d.pts || []).forEach((pt, idx) => {{
      if (prog < idx * 0.12) return;
      const px = lx0 + ((pt.v - minV) / (maxV - minV)) * (lx1 - lx0);
      const py = ny - 26 - (idx % 3) * 32;
      ctx.strokeStyle = pt.col || '#38bdf8';
      ctx.setLineDash([4, 4]);
      ctx.beginPath(); ctx.moveTo(px, ny); ctx.lineTo(px, py + 8); ctx.stroke();
      ctx.setLineDash([]);
      ctx.fillStyle = pt.col || '#38bdf8';
      ctx.beginPath(); ctx.arc(px, ny, 5, 0, Math.PI * 2); ctx.fill();
      txt(ctx, pt.lbl, px, py, pt.col || '#38bdf8', 11, 'center', '900');
    }});
  }}

  function drawTableCard(ctx, x, y, w, h, p, extra) {{
    const d = extra || {{}};
    txt(ctx, d.title || 'Data Table', x + w / 2, y + 16, '#fbbf24', 15, 'center', '900');
    const headers = d.headers || [];
    const rows = d.rows || [];
    const cols = Math.max(1, headers.length);
    const colW = (w - 16) / cols;
    const rowH = Math.min(44, Math.max(26, (h - 70) / Math.max(1, rows.length + 1)));
    let curY = y + 48;

    headers.forEach((hd, ci) => {{
      txt(ctx, hd, x + 8 + ci * colW + colW / 2, curY + rowH / 2, '#38bdf8', 11, 'center', '900');
    }});
    ctx.strokeStyle = 'rgba(56,189,248,0.45)';
    ctx.lineWidth = 1.5;
    ctx.beginPath(); ctx.moveTo(x + 8, curY + rowH); ctx.lineTo(x + w - 8, curY + rowH); ctx.stroke();
    curY += rowH;

    const prog = easeOut(clamp(p * 1.3, 0, 1));
    rows.forEach((row, ri) => {{
      if (ri / Math.max(1, rows.length) > prog) return;
      row.forEach((cell, ci) => {{
        txt(ctx, cell, x + 8 + ci * colW + colW / 2, curY + rowH / 2, ci === 0 ? '#fbbf24' : '#f8fafc', 11, 'center', ci === 0 ? '800' : '600');
      }});
      ctx.strokeStyle = 'rgba(148,163,184,0.18)';
      ctx.lineWidth = 1;
      ctx.beginPath(); ctx.moveTo(x + 8, curY + rowH); ctx.lineTo(x + w - 8, curY + rowH); ctx.stroke();
      curY += rowH;
    }});
  }}

  function drawDiagram(ctx, name, x, y, w, h, p, elapsed, extra) {{
    if (!name || name === 'none') return;
    if (name === 'stacked_bar') return drawStackedBar(ctx, x, y, w, h, p, extra, false);
    if (name === 'stacked_100') return drawStackedBar(ctx, x, y, w, h, p, extra, true);
    if (name === 'cluster_bar') return drawClusterBar(ctx, x, y, w, h, p, extra);
    if (name === 'pie_compare') return drawPieCompare(ctx, x, y, w, h, p, extra);
    if (name === 'mixture_beakers') return drawMixtureBeakers(ctx, x, y, w, h, p, extra);
    if (name === 'weighted_balance') return drawWeightedBalance(ctx, x, y, w, h, p, extra);
    if (name === 'number_line') return drawNumberLine(ctx, x, y, w, h, p, extra);
    if (name === 'table_card') return drawTableCard(ctx, x, y, w, h, p, extra);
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
