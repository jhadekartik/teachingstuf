"""
Direct-on-Black Handwriting Engine for Class 9 Maths Ch 7 (Introduction to Probability, 3 Parts).
  - Pure #000000 black background, ZERO card boxes
  - Prominent top-bar mode pill: CONCEPT / EXAMPLE / EXERCISE / ACTIVITY / SUMMARY
  - Reduced, crisp handwriting & pen size (SZ=20 default, pen dot r=2.2, box lineWidth=1.6)
  - Auto-wrapped text with ctx.measureText so NOTHING ever overflows 1920x1080
  - Snappy audio-locked handwriting (0.40s - 3.0s) so writing never lags voice
  - Dedicated vector diagrams for Chapter 7 (Probability Scale, Coin & Die, Word Cards,
    Fruit Survey, LLN Curve, Paper Cup, Two-Coins Grid, Tree Diagrams, Spinner Wheel, Area).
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

  function drawPenBox(ctx, x, y, w, h, col, prog) {{
    const p = clamp(prog, 0, 1);
    if (p <= 0) return;
    const perim = 2 * (w + h);
    let rem = perim * easeOut(p);
    ctx.save();
    ctx.strokeStyle = col || '#fbbf24';
    ctx.lineWidth = 1.6;
    ctx.lineCap = 'round';
    ctx.lineJoin = 'round';
    ctx.beginPath();
    ctx.moveTo(x, y);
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
    ctx.globalAlpha = 0.04;
    txt(ctx, 'jhadekartik', 640, 360, '#ffffff', 64, 'center', '900');
    ctx.globalAlpha = 0.20;
    txt(ctx, 'jhadekartik', 1248, 698, '#94a3b8', 13, 'right', '700');
    ctx.restore();
  }}

  function drawPipDie(ctx, dx, dy, sz, val, col) {{
    ctx.save();
    ctx.strokeStyle = col || '#38bdf8';
    ctx.fillStyle = 'rgba(56,189,248,0.08)';
    ctx.lineWidth = 2.2;
    ctx.beginPath();
    ctx.roundRect(dx, dy, sz, sz, 10);
    ctx.fill();
    ctx.stroke();
    const c = dx + sz / 2, cy = dy + sz / 2, off = sz * 0.26;
    const pips = {{
      1: [[c, cy]],
      2: [[c - off, cy - off], [c + off, cy + off]],
      3: [[c - off, cy - off], [c, cy], [c + off, cy + off]],
      4: [[c - off, cy - off], [c + off, cy - off], [c - off, cy + off], [c + off, cy + off]],
      5: [[c - off, cy - off], [c + off, cy - off], [c, cy], [c - off, cy + off], [c + off, cy + off]],
      6: [[c - off, cy - off], [c + off, cy - off], [c - off, cy], [c + off, cy], [c - off, cy + off], [c + off, cy + off]],
    }}[val] || [[c, cy]];
    ctx.fillStyle = '#fbbf24';
    pips.forEach(([px, py]) => {{
      ctx.beginPath(); ctx.arc(px, py, sz * 0.085, 0, Math.PI * 2); ctx.fill();
    }});
    ctx.restore();
  }}

  function drawDiagram(ctx, kind, x, y, w, h, p, elapsed, extra) {{
    ctx.save();
    const dp = easeOut(clamp(elapsed / 0.8, 0, 1));
    ctx.globalAlpha = dp;
    const cx = x + w / 2, cy = y + h / 2;

    if (kind === 'prob_scale') {{
      const sx = x + 36, ex = x + w - 36, sy = y + 125;
      const grad = ctx.createLinearGradient(sx, sy, ex, sy);
      grad.addColorStop(0, '#ef4444');
      grad.addColorStop(0.5, '#fbbf24');
      grad.addColorStop(1, '#10b981');
      ctx.strokeStyle = grad; ctx.lineWidth = 5;
      ctx.beginPath(); ctx.moveTo(sx, sy); ctx.lineTo(ex, sy); ctx.stroke();

      const ticks = [
        [0.0, '0', 'Impossible', '#ef4444'],
        [0.25, '0.25', 'Less likely', '#f97316'],
        [0.5, '0.5', 'Even chance', '#fbbf24'],
        [0.75, '0.75', 'More likely', '#38bdf8'],
        [1.0, '1', 'Certain', '#10b981'],
      ];
      ticks.forEach(([frac, num, lbl, col]) => {{
        const tx = sx + frac * (ex - sx);
        ctx.fillStyle = col;
        ctx.beginPath(); ctx.arc(tx, sy, 6, 0, Math.PI * 2); ctx.fill();
        txt(ctx, num, tx, sy - 24, col, 14, 'center', '900');
        hw(ctx, lbl, tx, sy + 26, col, 14, '700', 'center');
      }});

      // 6-card deck illustration (purple vs green)
      txt(ctx, 'Fig. 7.1: Picking a Purple Card from 6 Cards', cx, sy + 72, '#94a3b8', 13, 'center', '700');
      const cols = [0, 2, 3, 4, 6];
      cols.forEach((purpleCnt, gi) => {{
        const gx = sx + (gi / 4) * (ex - sx);
        for (let k = 0; k < 6; k++) {{
          const row = Math.floor(k / 2), colIdx = k % 2;
          const rx = gx - 20 + colIdx * 21, ry = sy + 96 + row * 28;
          ctx.fillStyle = k < purpleCnt ? '#a855f7' : '#22c55e';
          ctx.strokeStyle = '#e2e8f0'; ctx.lineWidth = 1;
          ctx.beginPath(); ctx.roundRect(rx, ry, 17, 23, 3); ctx.fill(); ctx.stroke();
        }}
        txt(ctx, purpleCnt + '/6', gx, sy + 194, '#cbd5e1', 12, 'center', '800');
      }});

      hw(ctx, '0 ≤ P(E) ≤ 1  (Always between 0 and 1)', cx, y + h - 30, '#fbbf24', 18, '700', 'center');
      drawPenBox(ctx, cx - 190, y + h - 50, 380, 40, '#fbbf24', dp);

    }} else if (kind === 'coin_die') {{
      // Coin H & T
      const c1x = cx - 125, c2x = cx - 40, coinY = cy - 80;
      [[c1x, 'H', '#fbbf24'], [c2x, 'T', '#38bdf8']].forEach(([px, ch, col]) => {{
        ctx.strokeStyle = col; ctx.lineWidth = 3;
        ctx.fillStyle = 'rgba(251,191,36,0.08)';
        ctx.beginPath(); ctx.arc(px, coinY, 34, 0, Math.PI * 2); ctx.fill(); ctx.stroke();
        hw(ctx, ch, px, coinY, col, 26, '700', 'center');
      }});
      txt(ctx, 'Fair Coin: S = {{H, T}}', cx - 82, coinY + 56, '#e2e8f0', 14, 'center', '800');

      // 6-sided Die
      drawPipDie(ctx, cx + 65, coinY - 40, 78, 5, '#34d399');
      txt(ctx, 'Standard Die: S = {{1,2,3,4,5,6}}', cx + 104, coinY + 56, '#e2e8f0', 14, 'center', '800');

      // Mini sample space list
      hw(ctx, 'Each outcome is equally likely!', cx, cy + 40, '#34d399', 18, '700', 'center');
      hw(ctx, 'P(Head) = 1/2   |   P(Rolling 4) = 1/6', cx, y + h - 30, '#fbbf24', 18, '700', 'center');
      drawPenBox(ctx, cx - 195, y + h - 50, 390, 40, '#fbbf24', dp);

    }} else if (kind === 'word_cards') {{
      const word = (extra && extra.word) || 'PROBABILITY';
      const target = (extra && extra.target) || ['B'];
      const letters = word.split('');
      const bw = Math.min(38, (w - 40) / letters.length - 4);
      const totalW = letters.length * (bw + 4) - 4;
      const sx = cx - totalW / 2;
      let matchCnt = 0;
      letters.forEach((ch, idx) => {{
        const hit = target.includes(ch);
        if (hit) matchCnt++;
        const bx = sx + idx * (bw + 4), by = cy - 45;
        ctx.fillStyle = hit ? 'rgba(52,211,153,0.22)' : 'rgba(56,189,248,0.08)';
        ctx.strokeStyle = hit ? '#34d399' : '#38bdf8';
        ctx.lineWidth = hit ? 2.4 : 1.5;
        ctx.beginPath(); ctx.roundRect(bx, by, bw, 46, 5); ctx.fill(); ctx.stroke();
        hw(ctx, ch, bx + bw / 2, by + 23, hit ? '#4ade80' : '#f8fafc', 18, '700', 'center');
        txt(ctx, String(idx + 1), bx + bw / 2, by + 58, '#64748b', 11, 'center', '700');
      }});
      txt(ctx, 'Total Letters = ' + letters.length + '  |  Highlighted = ' + matchCnt, cx, cy + 50, '#94a3b8', 14, 'center', '800');
      hw(ctx, 'P = ' + matchCnt + ' / ' + letters.length, cx, y + h - 30, '#4ade80', 20, '700', 'center');
      drawPenBox(ctx, cx - 110, y + h - 50, 220, 40, '#4ade80', dp);

    }} else if (kind === 'fruit_survey') {{
      const bars = [
        ['Mango', 20, '#fbbf24'],
        ['Apple', 15, '#ef4444'],
        ['Banana', 10, '#eab308'],
        ['Grapes', 5, '#a855f7'],
      ];
      const bx0 = x + 65, by0 = cy + 60, maxH = 160;
      ctx.strokeStyle = '#475569'; ctx.lineWidth = 2;
      ctx.beginPath(); ctx.moveTo(bx0, by0 - maxH - 10); ctx.lineTo(bx0, by0); ctx.lineTo(x + w - 40, by0); ctx.stroke();
      bars.forEach(([nm, val, col], i) => {{
        const rx = bx0 + 30 + i * 95, bh = (val / 20) * maxH;
        ctx.fillStyle = col;
        ctx.beginPath(); ctx.roundRect(rx, by0 - bh, 52, bh, [4, 4, 0, 0]); ctx.fill();
        txt(ctx, String(val), rx + 26, by0 - bh - 14, col, 14, 'center', '900');
        txt(ctx, nm, rx + 26, by0 + 18, '#cbd5e1', 12, 'center', '700');
      }});
      txt(ctx, 'Sample = 50 students  →  School Population = 1500', cx, y + 40, '#38bdf8', 14, 'center', '800');
      hw(ctx, '40% of 1500 = 600 Mangoes', cx, y + h - 30, '#fbbf24', 19, '700', 'center');
      drawPenBox(ctx, cx - 160, y + h - 50, 320, 40, '#fbbf24', dp);

    }} else if (kind === 'lln_curve') {{
      const gx = x + 65, gy = cy + 80, gw = w - 105, gh = 200;
      ctx.strokeStyle = '#475569'; ctx.lineWidth = 2;
      ctx.beginPath(); ctx.moveTo(gx, gy - gh); ctx.lineTo(gx, gy); ctx.lineTo(gx + gw, gy); ctx.stroke();
      // Theoretical 1/6 line
      const ty = gy - gh * 0.45;
      ctx.setLineDash([6, 6]); ctx.strokeStyle = '#34d399'; ctx.lineWidth = 2;
      ctx.beginPath(); ctx.moveTo(gx, ty); ctx.lineTo(gx + gw, ty); ctx.stroke();
      ctx.setLineDash([]);
      txt(ctx, 'Theoretical 1/6 ≈ 0.167', gx + gw - 10, ty - 14, '#34d399', 12, 'right', '800');
      // Curve converging
      const pts = [[0.05, 0.78], [0.22, 0.25], [0.42, 0.60], [0.62, 0.39], [0.80, 0.48], [0.96, 0.45]];
      ctx.strokeStyle = '#fbbf24'; ctx.lineWidth = 3;
      ctx.beginPath();
      pts.forEach(([fx, fy], idx) => {{
        const px = gx + fx * gw, py = gy - fy * gh;
        if (idx === 0) ctx.moveTo(px, py); else ctx.lineTo(px, py);
      }});
      ctx.stroke();
      txt(ctx, 'More Trials (12 → 60 → 600 → 6000)', gx + gw / 2, gy + 22, '#94a3b8', 13, 'center', '700');
      hw(ctx, 'Law of Large Numbers: Exp. P → Theo. P', cx, y + h - 30, '#fbbf24', 18, '700', 'center');
      drawPenBox(ctx, cx - 195, y + h - 50, 390, 40, '#fbbf24', dp);

    }} else if (kind === 'paper_cup') {{
      const positions = [
        [cx - 145, 'Bottom', 'bottom'],
        [cx, 'Top (Upside Down)', 'top'],
        [cx + 145, 'On its Side', 'side'],
      ];
      positions.forEach(([px, lbl, mode]) => {{
        ctx.strokeStyle = '#38bdf8'; ctx.lineWidth = 2.5;
        ctx.fillStyle = 'rgba(56,189,248,0.12)';
        ctx.beginPath();
        if (mode === 'bottom') {{
          ctx.moveTo(px - 24, cy + 20); ctx.lineTo(px + 24, cy + 20);
          ctx.lineTo(px + 34, cy - 50); ctx.lineTo(px - 34, cy - 50); ctx.closePath();
        }} else if (mode === 'top') {{
          ctx.moveTo(px - 34, cy + 20); ctx.lineTo(px + 34, cy + 20);
          ctx.lineTo(px + 24, cy - 50); ctx.lineTo(px - 24, cy - 50); ctx.closePath();
        }} else {{
          ctx.moveTo(px - 36, cy - 10); ctx.lineTo(px + 36, cy - 22);
          ctx.lineTo(px + 36, cy + 22); ctx.lineTo(px - 36, cy + 12); ctx.closePath();
        }}
        ctx.fill(); ctx.stroke();
        hw(ctx, lbl, px, cy + 52, '#f8fafc', 15, '700', 'center');
      }});
      ctx.strokeStyle = '#475569'; ctx.lineWidth = 2;
      ctx.beginPath(); ctx.moveTo(x + 40, cy + 24); ctx.lineTo(x + w - 40, cy + 24); ctx.stroke();
      hw(ctx, '100 Tosses → Experimental P = count / 100', cx, y + h - 30, '#34d399', 18, '700', 'center');
      drawPenBox(ctx, cx - 190, y + h - 50, 380, 40, '#34d399', dp);

    }} else if (kind === 'two_coins_grid') {{
      const cells = [['HH', '#34d399'], ['HT', '#34d399'], ['TH', '#34d399'], ['TT', '#94a3b8']];
      const gx = cx - 110, gy = cy - 120, cw = 105, ch = 66;
      txt(ctx, 'Coin 1 \\ Coin 2', gx - 10, gy - 20, '#94a3b8', 12, 'right', '700');
      txt(ctx, 'H', gx + cw * 0.5, gy - 20, '#38bdf8', 15, 'center', '900');
      txt(ctx, 'T', gx + cw * 1.5, gy - 20, '#38bdf8', 15, 'center', '900');
      txt(ctx, 'H', gx - 24, gy + ch * 0.5, '#38bdf8', 15, 'center', '900');
      txt(ctx, 'T', gx - 24, gy + ch * 1.5, '#38bdf8', 15, 'center', '900');
      cells.forEach(([lbl, col], i) => {{
        const r = Math.floor(i / 2), c = i % 2;
        const rx = gx + c * cw, ry = gy + r * ch;
        ctx.strokeStyle = col; ctx.lineWidth = 2;
        ctx.fillStyle = col === '#34d399' ? 'rgba(52,211,153,0.12)' : 'rgba(148,163,184,0.08)';
        ctx.fillRect(rx + 2, ry + 2, cw - 4, ch - 4);
        ctx.strokeRect(rx + 2, ry + 2, cw - 4, ch - 4);
        hw(ctx, lbl, rx + cw / 2, ry + ch / 2, col, 20, '700', 'center');
      }});
      hw(ctx, 'Sample Space S = {{HH, HT, TH, TT}}  n(S) = 4', cx, cy + 56, '#fbbf24', 17, '700', 'center');
      hw(ctx, 'Event E is a subset of S!', cx, y + h - 30, '#34d399', 18, '700', 'center');
      drawPenBox(ctx, cx - 150, y + h - 50, 300, 40, '#34d399', dp);

    }} else if (kind === 'tree_diagram') {{
      const l1 = (extra && extra.l1) || [
        {{ lbl: 'H', p: '1/2', col: '#38bdf8', kids: [{{ lbl: 'H', p: '1/2', out: 'HH', col: '#34d399' }}, {{ lbl: 'T', p: '1/2', out: 'HT', col: '#fbbf24' }}] }},
        {{ lbl: 'T', p: '1/2', col: '#fbbf24', kids: [{{ lbl: 'H', p: '1/2', out: 'TH', col: '#fbbf24' }}, {{ lbl: 'T', p: '1/2', out: 'TT', col: '#94a3b8' }}] }},
      ];
      const footer = (extra && extra.footer) || 'Each path = 1 complete outcome';
      const x0 = x + 48, x1 = x + 190, x2 = x + 345, x3 = x + 448;
      const totalLeaves = l1.reduce((acc, n) => acc + (n.kids ? n.kids.length : 1), 0);
      const topY = y + 58, botY = y + h - 78;
      const rootY = (topY + botY) / 2;

      ctx.fillStyle = '#f8fafc';
      ctx.beginPath(); ctx.arc(x0, rootY, 6, 0, Math.PI * 2); ctx.fill();
      txt(ctx, 'Start', x0, rootY + 18, '#94a3b8', 11, 'center', '700');

      let leafIdx = 0;
      l1.forEach((n1) => {{
        const kids = n1.kids || [];
        const firstLeaf = leafIdx;
        const lastLeaf = leafIdx + Math.max(1, kids.length) - 1;
        const y1 = topY + ((firstLeaf + lastLeaf) / 2) * ((botY - topY) / Math.max(1, totalLeaves - 1));

        ctx.strokeStyle = n1.col || '#38bdf8'; ctx.lineWidth = 2;
        ctx.beginPath(); ctx.moveTo(x0, rootY); ctx.lineTo(x1, y1); ctx.stroke();
        if (n1.p) txt(ctx, n1.p, (x0 + x1) / 2 - 4, (rootY + y1) / 2 - 12, '#cbd5e1', 11, 'center', '800');

        ctx.fillStyle = '#0f172a'; ctx.strokeStyle = n1.col || '#38bdf8'; ctx.lineWidth = 2;
        ctx.beginPath(); ctx.arc(x1, y1, 15, 0, Math.PI * 2); ctx.fill(); ctx.stroke();
        hw(ctx, n1.lbl, x1, y1, n1.col || '#38bdf8', 14, '700', 'center');

        kids.forEach((k2) => {{
          const y2 = totalLeaves === 1 ? rootY : topY + leafIdx * ((botY - topY) / (totalLeaves - 1));
          ctx.strokeStyle = k2.col || '#34d399'; ctx.lineWidth = 1.8;
          ctx.beginPath(); ctx.moveTo(x1 + 15, y1); ctx.lineTo(x2 - 15, y2); ctx.stroke();
          if (k2.p) txt(ctx, k2.p, (x1 + x2) / 2, (y1 + y2) / 2 - 10, '#cbd5e1', 11, 'center', '800');

          ctx.fillStyle = '#0f172a'; ctx.strokeStyle = k2.col || '#34d399'; ctx.lineWidth = 1.8;
          ctx.beginPath(); ctx.arc(x2, y2, 14, 0, Math.PI * 2); ctx.fill(); ctx.stroke();
          hw(ctx, k2.lbl, x2, y2, k2.col || '#34d399', 13, '700', 'center');
          hw(ctx, k2.out || '', x3, y2, k2.col || '#f8fafc', 15, '700', 'center');
          leafIdx++;
        }});
      }});
      hw(ctx, footer, cx, y + h - 26, '#fbbf24', 16, '700', 'center');
      drawPenBox(ctx, cx - 190, y + h - 46, 380, 38, '#fbbf24', dp);

    }} else if (kind === 'spinner_wheel') {{
      const R = 148, scy = cy - 28;
      const cols = ['#ef4444', '#f97316', '#eab308', '#22c55e', '#14b8a6', '#3b82f6', '#8b5cf6', '#ec4899'];
      for (let i = 0; i < 8; i++) {{
        const a0 = -Math.PI / 2 + (i * Math.PI) / 4;
        const a1 = a0 + Math.PI / 4;
        ctx.fillStyle = cols[i];
        ctx.globalAlpha = dp * 0.85;
        ctx.beginPath(); ctx.moveTo(cx, scy); ctx.arc(cx, scy, R, a0, a1); ctx.closePath(); ctx.fill();
        ctx.globalAlpha = dp;
        ctx.strokeStyle = '#0f172a'; ctx.lineWidth = 2.5; ctx.stroke();
        const am = (a0 + a1) / 2;
        hw(ctx, String(i + 1), cx + R * 0.68 * Math.cos(am), scy + R * 0.68 * Math.sin(am), '#ffffff', 20, '700', 'center');
      }}
      ctx.fillStyle = '#0f172a'; ctx.strokeStyle = '#fbbf24'; ctx.lineWidth = 3;
      ctx.beginPath(); ctx.arc(cx, scy, 20, 0, Math.PI * 2); ctx.fill(); ctx.stroke();
      // Pointer arrow
      ctx.strokeStyle = '#fbbf24'; ctx.lineWidth = 4;
      ctx.beginPath(); ctx.moveTo(cx, scy); ctx.lineTo(cx + 88, scy - 45); ctx.stroke();
      hw(ctx, '8 Equally Likely Sectors (1 to 8)', cx, y + h - 30, '#fbbf24', 18, '700', 'center');
      drawPenBox(ctx, cx - 175, y + h - 50, 350, 40, '#fbbf24', dp);

    }} else if (kind === 'rect_circle_area') {{
      const rw = 330, rh = 220;
      const rx = cx - rw / 2, ry = cy - rh / 2 - 20;
      ctx.fillStyle = 'rgba(56,189,248,0.14)';
      ctx.strokeStyle = '#38bdf8'; ctx.lineWidth = 3;
      ctx.fillRect(rx, ry, rw, rh); ctx.strokeRect(rx, ry, rw, rh);
      const rad = 55; // 0.5m scaled (1m = 110px)
      ctx.fillStyle = 'rgba(251,191,36,0.35)';
      ctx.strokeStyle = '#fbbf24'; ctx.lineWidth = 3;
      ctx.beginPath(); ctx.arc(cx, ry + rh / 2, rad, 0, Math.PI * 2); ctx.fill(); ctx.stroke();
      ctx.setLineDash([4, 4]);
      ctx.beginPath(); ctx.moveTo(cx - rad, ry + rh / 2); ctx.lineTo(cx + rad, ry + rh / 2); ctx.stroke();
      ctx.setLineDash([]);
      hw(ctx, '3 m', cx, ry - 18, '#38bdf8', 18, '700', 'center');
      hw(ctx, '2 m', rx + rw + 26, ry + rh / 2, '#38bdf8', 18, '700', 'center');
      hw(ctx, 'd = 1 m (r = 0.5 m)', cx, ry + rh / 2 - 20, '#fbbf24', 15, '700', 'center');
      hw(ctx, 'P = Area(Circle) / Area(Rect) = π / 24', cx, y + h - 30, '#4ade80', 18, '700', 'center');
      drawPenBox(ctx, cx - 195, y + h - 50, 390, 40, '#4ade80', dp);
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

    // Measure right badge so mode pill never collides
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

    // Title (smaller & cleaner)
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
    qLines.slice(0, 3).forEach((ln, i) => hw(ctx, ln, LX, y0 + i * 22, '#94a3b8', 16, '400'));
    y0 += Math.min(3, qLines.length) * 22 + (qLines.length ? 10 : 0);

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
      let maxW = 0;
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
        if (wdt > maxW) maxW = wdt;
        penX = LX + 14 + wdt; penY = yy;
      }});

      if ((isAns || isFormula) && maxW > 0) {{
        const boxProg = clamp((t - (r.t0 + dur * 0.65)) / 0.45, 0, 1);
        const bh = it.lines.length * it.lh + 6;
        drawPenBox(ctx, LX + 6, it.y - 3, Math.min(LW - 10, maxW + 18), bh, isAns ? '#4ade80' : '#fbbf24', boxProg);
      }}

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
