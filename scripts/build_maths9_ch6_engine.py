"""
Direct-on-Black Handwriting Engine for Class 9 Maths Ch 6 (4 Parts).
  - Pure #000000 black background, ZERO card boxes
  - Animated pen-drawn boxes (drawPenBox) around key formulas & final answers
  - Auto-wrapped text with ctx.measureText so NOTHING ever overflows 1280x720
  - Snappy audio-locked handwriting (0.40s - 3.0s) so writing never lags voice
  - Documentary SFX on concept pages; calm silent vibe during problem solving
  - Dedicated geometric & real-life diagrams for Chapter 6 (Measuring Space)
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
    ctx.lineWidth = 2.6;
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
    ctx.globalAlpha = 0.05;
    txt(ctx, 'jhadekartik', 640, 360, '#ffffff', 68, 'center', '900');
    ctx.globalAlpha = 0.22;
    txt(ctx, 'jhadekartik', 1248, 696, '#94a3b8', 14, 'right', '700');
    ctx.restore();
  }}

  function drawDiagram(ctx, kind, x, y, w, h, p, elapsed, extra) {{
    ctx.save();
    const dp = easeOut(clamp(elapsed / 0.9, 0, 1));
    ctx.globalAlpha = dp;
    const cx = x + w / 2, cy = y + h / 2;

    if (kind === 'athletics_track') {{
      const tw = 240, r = 90;
      const sx = cx - tw / 2, ex = cx + tw / 2;
      for (let lane = 0; lane < 4; lane++) {{
        const lr = r + lane * 16;
        ctx.strokeStyle = lane === 0 ? '#38bdf8' : (lane === 1 ? '#fbbf24' : 'rgba(248,113,113,0.7)');
        ctx.lineWidth = 3;
        ctx.beginPath();
        ctx.moveTo(sx, cy - lr); ctx.lineTo(ex, cy - lr);
        ctx.arc(ex, cy, lr, -Math.PI / 2, Math.PI / 2);
        ctx.lineTo(sx, cy + lr);
        ctx.arc(sx, cy, lr, Math.PI / 2, 3 * Math.PI / 2);
        ctx.closePath(); ctx.stroke();
      }}
      ctx.fillStyle = '#34d399';
      ctx.beginPath(); ctx.arc(sx, cy - r, 5, 0, Math.PI * 2); ctx.fill();
      ctx.fillStyle = '#fbbf24';
      ctx.beginPath(); ctx.arc(sx + 22, cy - (r + 16), 5, 0, Math.PI * 2); ctx.fill();
      txt(ctx, '400 m TRACK', cx, cy - 10, '#f8fafc', 16, 'center', '900');
      txt(ctx, 'Straight = 84.39 m | r = 36.5 m', cx, cy + 16, '#94a3b8', 13, 'center', '700');
      hw(ctx, 'Stagger = 2π × 1.22 ≈ 7.67 m', cx, y + h - 24, '#fbbf24', 20, '700', 'center');
      drawPenBox(ctx, cx - 165, y + h - 44, 330, 40, '#fbbf24', dp);
    }} else if (kind === 'circle_cd') {{
      const rs = [32, 54, 80];
      const xs = [x + 85, x + 215, x + 385];
      const cols = ['#38bdf8', '#fbbf24', '#34d399'];
      rs.forEach((rad, i) => {{
        ctx.strokeStyle = cols[i]; ctx.lineWidth = 3;
        ctx.beginPath(); ctx.arc(xs[i], cy - 16, rad, 0, Math.PI * 2); ctx.stroke();
        ctx.setLineDash([4, 4]);
        ctx.beginPath(); ctx.moveTo(xs[i] - rad, cy - 16); ctx.lineTo(xs[i] + rad, cy - 16); ctx.stroke();
        ctx.setLineDash([]);
        hw(ctx, 'D', xs[i], cy + 2, cols[i], 16, '700', 'center');
        hw(ctx, 'C', xs[i], cy - rad - 32, cols[i], 16, '700', 'center');
      }});
      hw(ctx, 'C / D = π (Constant for ALL circles)', cx, y + h - 24, '#fbbf24', 20, '700', 'center');
      drawPenBox(ctx, cx - 205, y + h - 44, 410, 40, '#fbbf24', dp);
    }} else if (kind === 'archimedes_hex') {{
      const R = 115;
      // Circumscribed hexagon
      ctx.strokeStyle = '#fbbf24'; ctx.lineWidth = 2.5;
      ctx.beginPath();
      const Ro = R / Math.cos(Math.PI / 6);
      for (let i = 0; i < 6; i++) {{
        const a = (i * Math.PI) / 3;
        const px = cx + Ro * Math.cos(a), py = cy - 15 + Ro * Math.sin(a);
        if (i === 0) ctx.moveTo(px, py); else ctx.lineTo(px, py);
      }}
      ctx.closePath(); ctx.stroke();
      // Circle
      ctx.strokeStyle = '#38bdf8'; ctx.lineWidth = 3;
      ctx.beginPath(); ctx.arc(cx, cy - 15, R, 0, Math.PI * 2); ctx.stroke();
      // Inscribed hexagon
      ctx.strokeStyle = '#34d399'; ctx.lineWidth = 2.5;
      ctx.beginPath();
      for (let i = 0; i < 6; i++) {{
        const a = (i * Math.PI) / 3;
        const px = cx + R * Math.cos(a), py = cy - 15 + R * Math.sin(a);
        if (i === 0) ctx.moveTo(px, py); else ctx.lineTo(px, py);
      }}
      ctx.closePath(); ctx.stroke();
      txt(ctx, 'r = 1', cx, cy - 15, '#f8fafc', 16, 'center', '900');
      hw(ctx, '3 < π < 2√3  (96-gon: 3 10/71 < π < 3 1/7)', cx, y + h - 24, '#fbbf24', 18, '700', 'center');
      drawPenBox(ctx, cx - 220, y + h - 44, 440, 40, '#fbbf24', dp);
    }} else if (kind === 'arc_sector') {{
      const R = 128;
      ctx.strokeStyle = 'rgba(148,163,184,0.35)'; ctx.lineWidth = 2;
      ctx.beginPath(); ctx.arc(cx, cy - 20, R, 0, Math.PI * 2); ctx.stroke();
      ctx.fillStyle = 'rgba(251, 191, 36, 0.22)';
      ctx.beginPath(); ctx.moveTo(cx, cy - 20);
      ctx.arc(cx, cy - 20, R, -Math.PI / 3, 0); ctx.closePath(); ctx.fill();
      ctx.strokeStyle = '#fbbf24'; ctx.lineWidth = 4;
      ctx.beginPath(); ctx.arc(cx, cy - 20, R, -Math.PI / 3, 0); ctx.stroke();
      ctx.strokeStyle = '#38bdf8'; ctx.lineWidth = 2;
      ctx.beginPath(); ctx.moveTo(cx, cy - 20); ctx.lineTo(cx + R, cy - 20);
      ctx.moveTo(cx, cy - 20); ctx.lineTo(cx + R * Math.cos(-Math.PI / 3), cy - 20 + R * Math.sin(-Math.PI / 3));
      ctx.stroke();
      hw(ctx, 'θ°', cx + 38, cy - 38, '#fbbf24', 20, '700', 'center');
      hw(ctx, 'r', cx + R / 2, cy - 2, '#38bdf8', 18, '700', 'center');
      hw(ctx, 'Arc = 2πr × θ°/360°', cx, y + h - 24, '#34d399', 21, '700', 'center');
      drawPenBox(ctx, cx - 150, y + h - 44, 300, 40, '#34d399', dp);
    }} else if (kind === 'two_circles_overlap') {{
      const R = 86;
      const c1 = cx - R / 2, c2 = cx + R / 2;
      ctx.strokeStyle = '#f87171'; ctx.lineWidth = 3;
      ctx.beginPath(); ctx.arc(c1, cy - 20, R, Math.PI / 3, 5 * Math.PI / 3); ctx.stroke();
      ctx.beginPath(); ctx.arc(c2, cy - 20, R, -2 * Math.PI / 3, 2 * Math.PI / 3); ctx.stroke();
      ctx.setLineDash([5, 5]); ctx.strokeStyle = '#94a3b8'; ctx.lineWidth = 2;
      ctx.beginPath(); ctx.arc(c1, cy - 20, R, -Math.PI / 3, Math.PI / 3); ctx.stroke();
      ctx.beginPath(); ctx.arc(c2, cy - 20, R, 2 * Math.PI / 3, 4 * Math.PI / 3); ctx.stroke();
      ctx.setLineDash([]);
      ctx.fillStyle = '#38bdf8';
      ctx.beginPath(); ctx.arc(c1, cy - 20, 4, 0, Math.PI * 2); ctx.arc(c2, cy - 20, 4, 0, Math.PI * 2); ctx.fill();
      hw(ctx, 'A', c1 - 14, cy - 20, '#38bdf8', 18, '700', 'center');
      hw(ctx, 'B', c2 + 14, cy - 20, '#38bdf8', 18, '700', 'center');
      hw(ctx, 'Total Red Arc = (8/3)πr', cx, y + h - 24, '#34d399', 20, '700', 'center');
      drawPenBox(ctx, cx - 155, y + h - 44, 310, 40, '#34d399', dp);
    }} else if (kind === 'semicircle_paths') {{
      const R = 140;
      ctx.strokeStyle = '#94a3b8'; ctx.lineWidth = 2;
      ctx.beginPath(); ctx.moveTo(cx - R, cy - 10); ctx.lineTo(cx + R, cy - 10); ctx.stroke();
      ctx.strokeStyle = '#f87171'; ctx.lineWidth = 3.5;
      ctx.beginPath(); ctx.arc(cx, cy - 10, R, Math.PI, 0); ctx.stroke();
      ctx.strokeStyle = '#38bdf8'; ctx.lineWidth = 3.5;
      const rs = [55, 35, 50];
      let curX = cx - R;
      rs.forEach((rr, idx) => {{
        ctx.beginPath();
        ctx.arc(curX + rr, cy - 10, rr, idx % 2 === 0 ? 0 : Math.PI, idx % 2 === 0 ? Math.PI : 0);
        ctx.stroke();
        curX += 2 * rr;
      }});
      hw(ctx, "Path a = πa'", cx, cy - R - 28, '#f87171', 19, '700', 'center');
      hw(ctx, "Path (b+c+d) = π(b'+c'+d') = πa'", cx, y + h - 24, '#34d399', 19, '700', 'center');
      drawPenBox(ctx, cx - 185, y + h - 44, 370, 40, '#34d399', dp);
    }} else if (kind === 'parallelogram_rect') {{
      const bx = cx - 140, by = cy + 60, bw = 200, bh = 130, skew = 60;
      ctx.fillStyle = 'rgba(56, 189, 248, 0.25)';
      ctx.beginPath();
      ctx.moveTo(bx, by); ctx.lineTo(bx + bw, by);
      ctx.lineTo(bx + bw + skew, by - bh); ctx.lineTo(bx + skew, by - bh);
      ctx.closePath(); ctx.fill();
      ctx.strokeStyle = '#38bdf8'; ctx.lineWidth = 3; ctx.stroke();
      ctx.setLineDash([5, 5]); ctx.strokeStyle = '#fbbf24';
      ctx.beginPath();
      ctx.moveTo(bx + skew, by); ctx.lineTo(bx + skew, by - bh);
      ctx.moveTo(bx + bw, by); ctx.lineTo(bx + bw, by - bh);
      ctx.stroke(); ctx.setLineDash([]);
      hw(ctx, 'Base b', bx + bw / 2, by + 22, '#38bdf8', 20, '700', 'center');
      hw(ctx, 'h', bx + skew + 14, by - bh / 2, '#fbbf24', 20, '700', 'center');
      hw(ctx, 'Area = Base × Height = b × h', cx, y + h - 24, '#34d399', 20, '700', 'center');
      drawPenBox(ctx, cx - 165, y + h - 44, 330, 40, '#34d399', dp);
    }} else if (kind === 'triangle_median') {{
      const ax = cx - 35, ay = cy - 130, bx = cx - 150, by = cy + 80, cx2 = cx + 150, cy2 = cy + 80;
      const dx = (bx + cx2) / 2, dy = by;
      ctx.fillStyle = 'rgba(251, 191, 36, 0.25)';
      ctx.beginPath(); ctx.moveTo(ax, ay); ctx.lineTo(bx, by); ctx.lineTo(dx, dy); ctx.closePath(); ctx.fill();
      ctx.fillStyle = 'rgba(52, 211, 153, 0.25)';
      ctx.beginPath(); ctx.moveTo(ax, ay); ctx.lineTo(dx, dy); ctx.lineTo(cx2, cy2); ctx.closePath(); ctx.fill();
      ctx.strokeStyle = '#ffffff'; ctx.lineWidth = 2.5;
      ctx.beginPath(); ctx.moveTo(ax, ay); ctx.lineTo(bx, by); ctx.lineTo(cx2, cy2); ctx.closePath(); ctx.stroke();
      ctx.strokeStyle = '#fbbf24'; ctx.lineWidth = 2.5;
      ctx.beginPath(); ctx.moveTo(ax, ay); ctx.lineTo(dx, dy); ctx.stroke();
      hw(ctx, 'A', ax, ay - 18, '#f8fafc', 18, '700', 'center');
      hw(ctx, 'B', bx - 14, by + 12, '#f8fafc', 18, '700', 'center');
      hw(ctx, 'D', dx, dy + 18, '#fbbf24', 18, '700', 'center');
      hw(ctx, 'C', cx2 + 14, cy2 + 12, '#f8fafc', 18, '700', 'center');
      hw(ctx, 'Area(ΔABD) = Area(ΔACD) = ah / 2', cx, y + h - 24, '#34d399', 20, '700', 'center');
      drawPenBox(ctx, cx - 185, y + h - 44, 370, 40, '#34d399', dp);
    }} else if (kind === 'heron_tri') {{
      const R = 125;
      ctx.strokeStyle = '#38bdf8'; ctx.lineWidth = 2.5;
      ctx.beginPath(); ctx.arc(cx, cy - 20, R, 0, Math.PI * 2); ctx.stroke();
      const A = [cx - 25, cy - 20 - R], B = [cx - 108, cy + 44], C = [cx + 114, cy + 30];
      ctx.fillStyle = 'rgba(251, 191, 36, 0.2)';
      ctx.beginPath(); ctx.moveTo(A[0], A[1]); ctx.lineTo(B[0], B[1]); ctx.lineTo(C[0], C[1]); ctx.closePath(); ctx.fill();
      ctx.strokeStyle = '#fbbf24'; ctx.lineWidth = 3; ctx.stroke();
      ctx.strokeStyle = '#34d399'; ctx.lineWidth = 2.5;
      ctx.beginPath(); ctx.arc(cx - 5, cy - 2, 46, 0, Math.PI * 2); ctx.stroke();
      hw(ctx, 'Circumcircle R', cx + 80, cy - 110, '#38bdf8', 16, '700', 'left');
      hw(ctx, 'Incircle r', cx - 5, cy - 2, '#34d399', 15, '700', 'center');
      hw(ctx, 'Area = √[s(s−a)(s−b)(s−c)]', cx, y + h - 24, '#fbbf24', 20, '700', 'center');
      drawPenBox(ctx, cx - 165, y + h - 44, 330, 40, '#fbbf24', dp);
    }} else if (kind === 'cyclic_brahmagupta') {{
      const R = 122;
      ctx.strokeStyle = '#38bdf8'; ctx.lineWidth = 2.5;
      ctx.beginPath(); ctx.arc(cx, cy - 20, R, 0, Math.PI * 2); ctx.stroke();
      const pts = [
        [cx - 86, cy - 20 - 86],
        [cx + 60, cy - 20 - 106],
        [cx + 110, cy - 20 + 52],
        [cx - 95, cy - 20 + 76]
      ];
      ctx.fillStyle = 'rgba(167, 139, 250, 0.25)';
      ctx.beginPath();
      pts.forEach((pt, idx) => idx === 0 ? ctx.moveTo(pt[0], pt[1]) : ctx.lineTo(pt[0], pt[1]));
      ctx.closePath(); ctx.fill();
      ctx.strokeStyle = '#c4b5fd'; ctx.lineWidth = 3; ctx.stroke();
      hw(ctx, 'a', cx - 15, cy - 134, '#fbbf24', 18, '700', 'center');
      hw(ctx, 'b', cx + 102, cy - 45, '#fbbf24', 18, '700', 'center');
      hw(ctx, 'c', cx + 10, cy + 66, '#fbbf24', 18, '700', 'center');
      hw(ctx, 'd', cx - 108, cy - 20, '#fbbf24', 18, '700', 'center');
      hw(ctx, 'Area = √[(s−a)(s−b)(s−c)(s−d)]', cx, y + h - 24, '#34d399', 19, '700', 'center');
      drawPenBox(ctx, cx - 185, y + h - 44, 370, 40, '#34d399', dp);
    }} else if (kind === 'baudhayana_square') {{
      const sx = cx - 130, sy = cy + 80, a = 240, b = 120, af = (a + b) / 2;
      // Original rectangle ABCD
      ctx.fillStyle = 'rgba(248, 113, 113, 0.22)';
      ctx.fillRect(sx, sy - b, a, b);
      ctx.strokeStyle = '#f87171'; ctx.lineWidth = 2.5;
      ctx.strokeRect(sx, sy - b, a, b);
      // Square AFGH
      ctx.strokeStyle = '#38bdf8'; ctx.lineWidth = 2.5;
      ctx.strokeRect(sx, sy - af, af, af);
      // Constructed square HPQS
      const hp = Math.sqrt(a * b);
      ctx.fillStyle = 'rgba(52, 211, 153, 0.28)';
      ctx.fillRect(sx, sy - af, hp, hp);
      ctx.strokeStyle = '#34d399'; ctx.lineWidth = 3;
      ctx.strokeRect(sx, sy - af, hp, hp);
      hw(ctx, 'ABCD (a×b)', sx + a - 45, sy - 20, '#f87171', 15, '700', 'center');
      hw(ctx, 'Square HPQS', sx + hp / 2, sy - af + hp / 2, '#34d399', 16, '700', 'center');
      hw(ctx, '((a+b)/2)² − ((a−b)/2)² = ab', cx, y + h - 24, '#fbbf24', 19, '700', 'center');
      drawPenBox(ctx, cx - 175, y + h - 44, 350, 40, '#fbbf24', dp);
    }} else if (kind === 'somayaji_circle') {{
      const r = 68;
      // Circle with wedges on left
      const lx = x + 110, ly = cy - 25;
      for (let i = 0; i < 12; i++) {{
        ctx.fillStyle = i % 2 === 0 ? 'rgba(251, 191, 36, 0.85)' : 'rgba(249, 115, 22, 0.85)';
        ctx.beginPath(); ctx.moveTo(lx, ly);
        ctx.arc(lx, ly, r, (i * Math.PI) / 6, ((i + 1) * Math.PI) / 6);
        ctx.closePath(); ctx.fill();
        ctx.strokeStyle = '#0f172a'; ctx.lineWidth = 1.5; ctx.stroke();
      }}
      // Rearranged parallelogram on right
      const rx = x + 230, ry = cy - 55, wW = 24, hH = 68;
      for (let i = 0; i < 10; i++) {{
        ctx.fillStyle = i % 2 === 0 ? 'rgba(251, 191, 36, 0.85)' : 'rgba(249, 115, 22, 0.85)';
        ctx.beginPath();
        if (i % 2 === 0) {{
          ctx.moveTo(rx + (i / 2) * wW, ry + hH);
          ctx.lineTo(rx + (i / 2 + 1) * wW, ry + hH);
          ctx.lineTo(rx + (i / 2 + 0.5) * wW, ry);
        }} else {{
          ctx.moveTo(rx + ((i - 1) / 2 + 0.5) * wW, ry);
          ctx.lineTo(rx + ((i - 1) / 2 + 1.5) * wW, ry);
          ctx.lineTo(rx + ((i - 1) / 2 + 1) * wW, ry + hH);
        }}
        ctx.closePath(); ctx.fill(); ctx.stroke();
      }}
      hw(ctx, 'Base = πr, Height = r', x + 310, cy + 40, '#38bdf8', 17, '700', 'center');
      hw(ctx, 'Area = πr × r = πr²', cx, y + h - 24, '#34d399', 22, '700', 'center');
      drawPenBox(ctx, cx - 140, y + h - 44, 280, 40, '#34d399', dp);
    }} else if (kind === 'segment_chord') {{
      const R = 126;
      ctx.strokeStyle = '#38bdf8'; ctx.lineWidth = 2.5;
      ctx.beginPath(); ctx.arc(cx, cy - 20, R, 0, Math.PI * 2); ctx.stroke();
      ctx.fillStyle = 'rgba(251, 191, 36, 0.25)';
      ctx.beginPath(); ctx.moveTo(cx, cy - 20);
      ctx.arc(cx, cy - 20, R, Math.PI / 6, Math.PI / 2); ctx.closePath(); ctx.fill();
      ctx.fillStyle = 'rgba(52, 211, 153, 0.5)';
      ctx.beginPath();
      ctx.arc(cx, cy - 20, R, Math.PI / 6, Math.PI / 2);
      ctx.closePath(); ctx.fill();
      ctx.strokeStyle = '#fbbf24'; ctx.lineWidth = 2;
      ctx.beginPath();
      ctx.moveTo(cx, cy - 20); ctx.lineTo(cx + R * Math.cos(Math.PI / 6), cy - 20 + R * Math.sin(Math.PI / 6));
      ctx.moveTo(cx, cy - 20); ctx.lineTo(cx + R * Math.cos(Math.PI / 2), cy - 20 + R * Math.sin(Math.PI / 2));
      ctx.stroke();
      hw(ctx, 'Minor Segment = Sector − Δ', cx, y + h - 24, '#34d399', 19, '700', 'center');
      drawPenBox(ctx, cx - 165, y + h - 44, 330, 40, '#34d399', dp);
    }} else if (kind === 'num_box' && extra) {{
      txt(ctx, extra.title || 'KEY FORMULA / BREAKDOWN', cx, y + 26, '#38bdf8', 14, 'center', '900');
      let ry = y + 66;
      const items = [
        {{ text: extra.expr || '', col: '#ffffff', sz: 27 }},
        {{ text: extra.split || '', col: '#fbbf24', sz: 21 }},
        {{ text: extra.ab || '', col: '#94a3b8', sz: 19 }},
        {{ text: extra.terms || '', col: '#e2e8f0', sz: 20 }}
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
        const ansLines = wrapHW(ctx, extra.ans, w - 48, 23, '700');
        const boxH = ansLines.length * 33 + 18;
        const boxY = Math.min(ry + 6, y + h - boxH - 12);
        drawPenBox(ctx, x + 22, boxY, w - 44, boxH, '#34d399', dp);
        ansLines.forEach((ln, idx) => {{
          hw(ctx, ln, cx, boxY + 26 + idx * 33, '#34d399', 23, '700', 'center');
        }});
      }}
    }} else {{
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

    ctx.fillStyle = '#071324';
    ctx.fillRect(0, 0, 1280, 48);
    ctx.fillStyle = '#38bdf8';
    ctx.fillRect(0, 46, 1280, 2);
    txt(ctx, HEADER_TEXT, 24, 24, '#38bdf8', 14, 'left', '900');
    txt(ctx, pg.badge || '', 1256, 24, '#fbbf24', 14, 'right', '900');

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
