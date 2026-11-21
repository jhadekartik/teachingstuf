"""
Direct-on-Black Handwriting Engine for Class 9 Maths Ch 8 (Exploring Sequences and Progressions, 3 Parts).
  - Pure #000000 black background, ZERO card boxes, ZERO green/yellow boxes (no drawPenBox!)
  - Prominent top-bar mode pill: CONCEPT / EXAMPLE / EXERCISE / ACTIVITY / SUMMARY
  - Crisp smaller handwriting & pen size (SZ=20 default, pen dot r=2.2)
  - Live voice-synced writing (dur = Math.max(0.45, (r.t1 - r.t0) * 0.92), no 3.0s cap!)
  - Real Graph Paper renderer for Fig 8.4 (AP line), Fig 8.9 (GP curve), Fig 8.10 (Sierpinski), Fig 8.11 (Bouncing ball)
  - Dedicated vector diagrams: Triangular dots (Fig 8.1), Odd-to-Square L-grid (Fig 8.2),
    Growing AP squares (Fig 8.3), 7x6 Zigzag dot array (Fig 8.5), Growing GP squares (Fig 8.6),
    Sierpinski Triangle (Fig 8.7), Sierpinski Square Carpet (Fig 8.12).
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

  function drawWatermark(ctx) {{
    ctx.save();
    ctx.globalAlpha = 0.04;
    txt(ctx, 'jhadekartik', 640, 360, '#ffffff', 64, 'center', '900');
    ctx.globalAlpha = 0.20;
    txt(ctx, 'jhadekartik', 1248, 698, '#94a3b8', 13, 'right', '700');
    ctx.restore();
  }}

  function drawRealGraphPaper(ctx, gx, gy, gw, gh, extra, dp) {{
    const xMin = (extra && extra.xMin !== undefined) ? extra.xMin : 0;
    const xMax = (extra && extra.xMax !== undefined) ? extra.xMax : 6;
    const yMin = (extra && extra.yMin !== undefined) ? extra.yMin : 0;
    const yMax = (extra && extra.yMax !== undefined) ? extra.yMax : 25;
    const pts = (extra && extra.pts) || [];
    const title = (extra && extra.gtitle) || 'REAL GRAPH PAPER';
    const xStep = (extra && extra.xStep) || 1;
    const yStep = (extra && extra.yStep) || 5;
    const curve = !!(extra && extra.curve);

    // Outer graph card
    ctx.save();
    ctx.fillStyle = '#041226';
    ctx.strokeStyle = '#38bdf8';
    ctx.lineWidth = 2;
    ctx.fillRect(gx, gy, gw, gh);
    ctx.strokeRect(gx, gy, gw, gh);

    txt(ctx, title, gx + gw / 2, gy + 16, '#fbbf24', 13, 'center', '900');

    const px = gx + 44, py = gy + 34, pw = gw - 62, ph = gh - 72;
    // Minor 10px grid
    ctx.strokeStyle = 'rgba(14, 165, 233, 0.14)';
    ctx.lineWidth = 0.8;
    ctx.beginPath();
    for (let x = px; x <= px + pw; x += 10) {{ ctx.moveTo(x, py); ctx.lineTo(x, py + ph); }}
    for (let y = py; y <= py + ph; y += 10) {{ ctx.moveTo(px, y); ctx.lineTo(px + pw, y); }}
    ctx.stroke();

    // Major 30px grid
    ctx.strokeStyle = 'rgba(14, 165, 233, 0.36)';
    ctx.lineWidth = 1.2;
    ctx.beginPath();
    for (let x = px; x <= px + pw; x += 30) {{ ctx.moveTo(x, py); ctx.lineTo(x, py + ph); }}
    for (let y = py; y <= py + ph; y += 30) {{ ctx.moveTo(px, y); ctx.lineTo(px + pw, y); }}
    ctx.stroke();

    const mapX = (vx) => px + ((vx - xMin) / (xMax - xMin)) * pw;
    const mapY = (vy) => py + ph - ((vy - yMin) / (yMax - yMin)) * ph;

    // Axes
    const ox = clamp(mapX(0), px, px + pw);
    const oy = clamp(mapY(0), py, py + ph);
    ctx.strokeStyle = '#ffffff';
    ctx.lineWidth = 2;
    ctx.beginPath();
    ctx.moveTo(px, oy); ctx.lineTo(px + pw, oy);
    ctx.moveTo(ox, py); ctx.lineTo(ox, py + ph);
    ctx.stroke();

    // Ticks & labels
    for (let xv = Math.ceil(xMin / xStep) * xStep; xv <= xMax + 1e-6; xv += xStep) {{
      const tx = mapX(xv);
      txt(ctx, String(Math.round(xv * 100) / 100), tx, oy + 14, '#94a3b8', 10, 'center', '700');
    }}
    for (let yv = Math.ceil(yMin / yStep) * yStep; yv <= yMax + 1e-6; yv += yStep) {{
      if (Math.abs(yv) < 1e-6) continue;
      const ty = mapY(yv);
      txt(ctx, String(Math.round(yv * 100) / 100), ox - 8, ty, '#94a3b8', 10, 'right', '700');
    }}

    // Clip & plot line/curve + points
    ctx.save();
    ctx.beginPath(); ctx.rect(px + 1, py + 1, pw - 2, ph - 2); ctx.clip();
    if (pts.length >= 2) {{
      ctx.strokeStyle = curve ? '#f87171' : '#34d399';
      ctx.lineWidth = 2.6;
      ctx.beginPath();
      const nDraw = Math.max(1, Math.floor(pts.length * dp));
      for (let i = 0; i < nDraw; i++) {{
        const sx = mapX(pts[i][0]), sy = mapY(pts[i][1]);
        if (i === 0) ctx.moveTo(sx, sy); else ctx.lineTo(sx, sy);
      }}
      ctx.stroke();
    }}
    pts.forEach(([vx, vy], idx) => {{
      if (idx / Math.max(1, pts.length) > dp) return;
      const sx = mapX(vx), sy = mapY(vy);
      ctx.fillStyle = '#fbbf24';
      ctx.beginPath(); ctx.arc(sx, sy, 4.2, 0, Math.PI * 2); ctx.fill();
      txt(ctx, '(' + vx + ',' + vy + ')', sx + 8, sy - 10, '#e2e8f0', 10, 'left', '700');
    }});
    ctx.restore();

    if (extra && extra.footer) {{
      hw(ctx, extra.footer, gx + gw / 2, gy + gh - 16, '#38bdf8', 15, '700', 'center');
    }}
    ctx.restore();
  }}

  function drawSierpinskiTri(ctx, x0, y0, size, depth) {{
    if (depth === 0) {{
      const h = size * Math.sqrt(3) / 2;
      ctx.beginPath();
      ctx.moveTo(x0, y0 - h * 0.55);
      ctx.lineTo(x0 - size / 2, y0 + h * 0.45);
      ctx.lineTo(x0 + size / 2, y0 + h * 0.45);
      ctx.closePath();
      ctx.fill();
      return;
    }}
    const half = size / 2;
    const h = size * Math.sqrt(3) / 2;
    drawSierpinskiTri(ctx, x0, y0 - h * 0.275, half, depth - 1);
    drawSierpinskiTri(ctx, x0 - size / 4, y0 + h * 0.225, half, depth - 1);
    drawSierpinskiTri(ctx, x0 + size / 4, y0 + h * 0.225, half, depth - 1);
  }}

  function drawCarpet(ctx, x, y, sz, depth) {{
    if (depth === 0) {{
      ctx.fillRect(x, y, sz, sz);
      return;
    }}
    const s3 = sz / 3;
    for (let r = 0; r < 3; r++) {{
      for (let c = 0; c < 3; c++) {{
        if (r === 1 && c === 1) continue;
        drawCarpet(ctx, x + c * s3, y + r * s3, s3, depth - 1);
      }}
    }}
  }}

  function drawDiagram(ctx, kind, x, y, w, h, p, elapsed, extra) {{
    ctx.save();
    const dp = easeOut(clamp(elapsed / 0.85, 0, 1));
    ctx.globalAlpha = dp;
    const cx = x + w / 2, cy = y + h / 2;

    if (kind === 'ch9_prop_flow') {{
      txt(ctx, 'Proposition vs Converse vs Counterexample', cx, y + 26, '#38bdf8', 14, 'center', '800');
      // P: X => Y
      ctx.strokeStyle = '#38bdf8'; ctx.lineWidth = 2.5;
      ctx.strokeRect(cx - 190, cy - 135, 380, 70);
      txt(ctx, 'PROPOSITION (P):  If X, then Y   (X => Y)', cx, cy - 100, '#38bdf8', 14, 'center', '700');
      // Arrow swap
      hw(ctx, 'Swap X and Y ↓', cx, cy - 35, '#fbbf24', 18, '700', 'center');
      // Q: Y => X
      ctx.strokeStyle = '#34d399'; ctx.lineWidth = 2.5;
      ctx.strokeRect(cx - 190, cy - 15, 380, 70);
      txt(ctx, 'CONVERSE (Q):  If Y, then X   (Y => X)', cx, cy + 20, '#34d399', 14, 'center', '700');
      // Counterexample note
      hw(ctx, '1 Counterexample proves a statement FALSE!', cx, cy + 115, '#f87171', 18, '700', 'center');

    }} else if (kind === 'ch9_ex5_triangles') {{
      txt(ctx, 'Example 5: ΔABC and Constructed Right ΔXYZ', cx, y + 26, '#38bdf8', 14, 'center', '800');
      // ΔABC (top)
      const C = [cx - 75, cy - 30], A = [cx + 85, cy - 30], B = [cx - 35, cy - 140];
      ctx.strokeStyle = '#38bdf8'; ctx.lineWidth = 3;
      ctx.beginPath(); ctx.moveTo(C[0], C[1]); ctx.lineTo(A[0], A[1]); ctx.lineTo(B[0], B[1]); ctx.closePath(); ctx.stroke();
      hw(ctx, 'C', C[0] - 18, C[1] + 4, '#f8fafc', 16, '700', 'center');
      hw(ctx, 'A', A[0] + 18, A[1] + 4, '#f8fafc', 16, '700', 'center');
      hw(ctx, 'B', B[0], B[1] - 12, '#f8fafc', 16, '700', 'center');
      hw(ctx, 'a', (B[0] + C[0]) / 2 - 18, (B[1] + C[1]) / 2, '#fbbf24', 16, '700', 'center');
      hw(ctx, 'b', (C[0] + A[0]) / 2, C[1] + 22, '#fbbf24', 16, '700', 'center');
      hw(ctx, 'c', (B[0] + A[0]) / 2 + 16, (B[1] + A[1]) / 2, '#34d399', 16, '700', 'center');

      // ΔXYZ (bottom, right-angled at Z)
      const Z = [cx - 75, cy + 145], X = [cx + 85, cy + 145], Y = [cx - 75, cy + 35];
      ctx.strokeStyle = '#34d399'; ctx.lineWidth = 3;
      ctx.beginPath(); ctx.moveTo(Z[0], Z[1]); ctx.lineTo(X[0], X[1]); ctx.lineTo(Y[0], Y[1]); ctx.closePath(); ctx.stroke();
      // Right angle square at Z
      ctx.strokeStyle = '#fbbf24'; ctx.lineWidth = 2;
      ctx.strokeRect(Z[0], Z[1] - 16, 16, 16);
      hw(ctx, 'Z (90°)', Z[0] - 28, Z[1] + 18, '#fbbf24', 15, '700', 'center');
      hw(ctx, 'X', X[0] + 18, X[1] + 4, '#f8fafc', 16, '700', 'center');
      hw(ctx, 'Y', Y[0], Y[1] - 12, '#f8fafc', 16, '700', 'center');
      hw(ctx, 'a', Z[0] - 18, (Z[1] + Y[1]) / 2, '#fbbf24', 16, '700', 'center');
      hw(ctx, 'b', (Z[0] + X[0]) / 2, Z[1] + 22, '#fbbf24', 16, '700', 'center');
      hw(ctx, 'XY = c', (Y[0] + X[0]) / 2 + 34, (Y[1] + X[1]) / 2 - 4, '#38bdf8', 16, '700', 'center');

    }} else if (kind === 'ch9_fig91_incentre') {{
      txt(ctx, 'Fig. 9.1: ΔABC with Angle Bisectors & Incentre I', cx, y + 26, '#38bdf8', 14, 'center', '800');
      const A = [cx, cy - 140], B = [cx - 135, cy + 100], C = [cx + 135, cy + 100];
      ctx.strokeStyle = '#f8fafc'; ctx.lineWidth = 3;
      ctx.beginPath(); ctx.moveTo(A[0], A[1]); ctx.lineTo(B[0], B[1]); ctx.lineTo(C[0], C[1]); ctx.closePath(); ctx.stroke();
      // Bisector points E on AC, F on AB, Incentre I
      const E = [cx + 76, cy - 8], F = [cx - 76, cy - 8], I = [cx, cy + 32];
      ctx.strokeStyle = '#34d399'; ctx.lineWidth = 2.6;
      ctx.beginPath(); ctx.moveTo(B[0], B[1]); ctx.lineTo(E[0], E[1]); ctx.stroke();
      ctx.strokeStyle = '#fbbf24'; ctx.lineWidth = 2.6;
      ctx.beginPath(); ctx.moveTo(C[0], C[1]); ctx.lineTo(F[0], F[1]); ctx.stroke();
      ctx.fillStyle = '#f87171';
      ctx.beginPath(); ctx.arc(I[0], I[1], 6, 0, Math.PI * 2); ctx.fill();
      hw(ctx, 'A', A[0], A[1] - 12, '#f8fafc', 17, '700', 'center');
      hw(ctx, 'B', B[0] - 16, B[1] + 12, '#f8fafc', 17, '700', 'center');
      hw(ctx, 'C', C[0] + 16, C[1] + 12, '#f8fafc', 17, '700', 'center');
      hw(ctx, 'E', E[0] + 16, E[1], '#34d399', 16, '700', 'center');
      hw(ctx, 'F', F[0] - 16, F[1], '#fbbf24', 16, '700', 'center');
      hw(ctx, 'I', I[0], I[1] + 24, '#f87171', 17, '700', 'center');
      hw(ctx, 'Wait: Is converse (IE = IF => AB = AC) true?', cx, y + h - 32, '#38bdf8', 16, '700', 'center');

    }} else if (kind === 'ch9_fig92_sticks') {{
      txt(ctx, 'Fig. 9.2: Two Sticks as Diagonals of Quadrilateral', cx, y + 26, '#38bdf8', 14, 'center', '800');
      const P1 = [cx - 140, cy - 80], P2 = [cx + 150, cy - 55], P3 = [cx + 100, cy + 95], P4 = [cx - 95, cy + 105];
      ctx.strokeStyle = '#f8fafc'; ctx.lineWidth = 2.6;
      ctx.beginPath();
      ctx.moveTo(P1[0], P1[1]); ctx.lineTo(P2[0], P2[1]);
      ctx.lineTo(P3[0], P3[1]); ctx.lineTo(P4[0], P4[1]);
      ctx.closePath(); ctx.stroke();
      // Sticks (diagonals)
      ctx.strokeStyle = '#fbbf24'; ctx.lineWidth = 5;
      ctx.beginPath(); ctx.moveTo(P1[0], P1[1]); ctx.lineTo(P3[0], P3[1]); ctx.stroke();
      ctx.strokeStyle = '#38bdf8'; ctx.lineWidth = 5;
      ctx.beginPath(); ctx.moveTo(P2[0], P2[1]); ctx.lineTo(P4[0], P4[1]); ctx.stroke();
      hw(ctx, 'Stick 1 = Stick 2 (Equal Diagonals)', cx, y + h - 34, '#34d399', 16, '700', 'center');

    }} else if (kind === 'tri_dots') {{
      // Fig 8.1: 1, 3, 6, 10, 15 triangular dots
      txt(ctx, 'Fig. 8.1: Triangular Numbers (1, 3, 6, 10, 15)', cx, y + 26, '#38bdf8', 14, 'center', '800');
      const ns = [1, 2, 3, 4, 5];
      const xs = [x + 56, x + 132, x + 220, x + 322, x + 440];
      ns.forEach((n, idx) => {{
        const bx = xs[idx], by = cy - 45;
        ctx.fillStyle = '#fbbf24';
        for (let r = 0; r < n; r++) {{
          for (let c = 0; c <= r; c++) {{
            const dx = bx + (c - r / 2) * 14;
            const dy = by + r * 14;
            ctx.beginPath(); ctx.arc(dx, dy, 4.5, 0, Math.PI * 2); ctx.fill();
          }}
        }}
        hw(ctx, String(n * (n + 1) / 2), bx, by + n * 14 + 18, '#34d399', 18, '700', 'center');
      }});
      hw(ctx, 't_n = 1 + 2 + ... + n = n(n+1)/2', cx, y + h - 34, '#fbbf24', 18, '700', 'center');

    }} else if (kind === 'square_odd_grid') {{
      // Fig 8.2: 6x6 dot array grouped by L-shapes (1 + 3 + 5 + 7 + 9 + 11 = 36)
      txt(ctx, 'Fig. 8.2: Sum of Odd Numbers = Square Numbers', cx, y + 26, '#38bdf8', 14, 'center', '800');
      const gsz = 36, gx0 = cx - 3 * gsz + gsz / 2, gy0 = cy - 3 * gsz - 10;
      const cols = ['#ef4444', '#fbbf24', '#34d399', '#38bdf8', '#a855f7', '#f97316'];
      for (let r = 0; r < 6; r++) {{
        for (let c = 0; c < 6; c++) {{
          const layer = Math.max(r, c);
          ctx.fillStyle = cols[layer];
          ctx.beginPath();
          ctx.arc(gx0 + c * gsz, gy0 + r * gsz, 9, 0, Math.PI * 2);
          ctx.fill();
        }}
      }}
      hw(ctx, '1 + 3 + 5 + 7 + 9 + 11 = 6² = 36', cx, y + h - 34, '#4ade80', 18, '700', 'center');

    }} else if (kind === 'ap_squares') {{
      // Fig 8.3: Stages 1..4 (1, 5, 9, 13)
      txt(ctx, 'Fig. 8.3: Growing Squares (+4 each stage)', cx, y + 26, '#38bdf8', 14, 'center', '800');
      const s = 14;
      const centers = [x + 70, x + 175, x + 295, x + 430];
      centers.forEach((scx, st) => {{
        const scy = cy - 20;
        ctx.fillStyle = '#ef4444';
        ctx.fillRect(scx - s / 2, scy - s / 2, s, s);
        ctx.fillStyle = '#22c55e';
        for (let k = 1; k <= st; k++) {{
          const d = k * s;
          ctx.fillRect(scx - s / 2 - d, scy - s / 2 - d, s, s);
          ctx.fillRect(scx - s / 2 + d, scy - s / 2 - d, s, s);
          ctx.fillRect(scx - s / 2 - d, scy - s / 2 + d, s, s);
          ctx.fillRect(scx - s / 2 + d, scy - s / 2 + d, s, s);
        }}
        hw(ctx, 'S' + (st + 1) + ': ' + (1 + 4 * st), scx, scy + 95, '#fbbf24', 16, '700', 'center');
      }});
      hw(ctx, 'Common difference d = +4  →  t_n = 4n - 3', cx, y + h - 34, '#34d399', 18, '700', 'center');

    }} else if (kind === 'zigzag_sum') {{
      // Fig 8.5: 7x6 rectangular array of dots
      txt(ctx, 'Fig. 8.5: 2 × (1 + 2 + 3 + 4 + 5 + 6) = 7 × 6', cx, y + 26, '#38bdf8', 14, 'center', '800');
      const rows = 6, cols = 7, sp = 32;
      const sx = cx - (cols - 1) * sp / 2, sy = cy - (rows - 1) * sp / 2 - 15;
      for (let r = 0; r < rows; r++) {{
        for (let c = 0; c < cols; c++) {{
          const isTop = c > r;
          ctx.fillStyle = isTop ? '#22c55e' : '#ef4444';
          ctx.beginPath(); ctx.arc(sx + c * sp, sy + r * sp, 9, 0, Math.PI * 2); ctx.fill();
        }}
      }}
      hw(ctx, 'S_n = n(n + 1) / 2', cx, y + h - 34, '#fbbf24', 20, '700', 'center');

    }} else if (kind === 'gp_squares') {{
      // Fig 8.6: Stages 1..4 (3, 6, 12, 24)
      txt(ctx, 'Fig. 8.6: Doubling Squares (×2 each stage)', cx, y + 26, '#38bdf8', 14, 'center', '800');
      const counts = [[3, 1, 3], [3, 2, 6], [3, 4, 12], [3, 8, 24]];
      const xs = [x + 65, x + 165, x + 285, x + 425];
      const cell = 13;
      counts.forEach(([cols, rows, tot], idx) => {{
        const gx0 = xs[idx] - (cols * cell) / 2;
        const gy0 = cy + 40 - rows * cell;
        for (let r = 0; r < rows; r++) {{
          for (let c = 0; c < cols; c++) {{
            ctx.fillStyle = 'rgba(34,197,94,0.75)';
            ctx.strokeStyle = '#f8fafc'; ctx.lineWidth = 1;
            ctx.fillRect(gx0 + c * cell, gy0 + r * cell, cell - 1, cell - 1);
          }}
        }}
        hw(ctx, 'S' + (idx + 1) + ': ' + tot, xs[idx], cy + 72, '#fbbf24', 16, '700', 'center');
      }});
      hw(ctx, 'Common ratio r = 2  →  t_n = 3 × 2^(n-1)', cx, y + h - 34, '#34d399', 18, '700', 'center');

    }} else if (kind === 'sierpinski_tri') {{
      txt(ctx, 'Fig. 8.7: Sierpiński Triangle (Stages 0 to 3)', cx, y + 26, '#38bdf8', 14, 'center', '800');
      const xs = [x + 75, x + 190, x + 315, x + 440];
      [0, 1, 2, 3].forEach((d, idx) => {{
        ctx.fillStyle = '#38bdf8';
        drawSierpinskiTri(ctx, xs[idx], cy - 20, 96, d);
        hw(ctx, 'S' + d + ': 3^' + d + '=' + Math.pow(3, d), xs[idx], cy + 68, '#fbbf24', 14, '700', 'center');
      }});
      hw(ctx, 'Triangles = 3^n  |  Area = (3/4)^n', cx, y + h - 34, '#4ade80', 18, '700', 'center');

    }} else if (kind === 'sierpinski_carpet') {{
      txt(ctx, 'Fig. 8.12: Sierpiński Square Carpet (Stages 0 to 3)', cx, y + 26, '#38bdf8', 14, 'center', '800');
      const xs = [x + 30, x + 145, x + 260, x + 375];
      [0, 1, 2, 3].forEach((d, idx) => {{
        ctx.fillStyle = '#f97316';
        drawCarpet(ctx, xs[idx], cy - 65, 92, d);
        hw(ctx, 'S' + d + ': ' + Math.pow(8, d), xs[idx] + 46, cy + 56, '#fbbf24', 14, '700', 'center');
      }});
      hw(ctx, 'Squares = 8^n  |  Area = (8/9)^n', cx, y + h - 34, '#4ade80', 18, '700', 'center');

    }} else if (kind === 'real_graph') {{
      drawRealGraphPaper(ctx, x + 10, y + 10, w - 20, h - 20, extra, dp);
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
