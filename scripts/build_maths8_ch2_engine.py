#!/usr/bin/env python3
"""
Class 8 Maths (Ganita Prakash) Chapter 2: Power Play — 1920x1080 Engine.
Every slide features a custom animated vector diagram on the right panel (x=748..1252)
and live voice-synced Kalam handwriting on the left panel (x=28..706).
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

  function drawDiagram(ctx, sl, tLocal) {{
    const x0 = 748, y0 = 64, w = 504, h = 616, cx = x0 + w / 2;
    ctx.save();
    txt(ctx, sl.diag_title || '', cx, y0 + 16, '#38bdf8', 15, 'center', '800');
    const d = sl.diag;
    const dd = sl.diag_data || {{}};
    const p = easeOut(clamp(tLocal / 1.3, 0, 1));

    if (d === 'paper_fold_growth') {{
      const bars = [
        ['10 folds', '1.02 cm', 0.16, '#38bdf8'],
        ['17 folds', '≈ 131 cm', 0.30, '#38bdf8'],
        ['26 folds', '≈ 670 m', 0.46, '#a855f7'],
        ['30 folds', '≈ 10.7 km', 0.62, '#fbbf24'],
        ['40 folds', '10,995 km', 0.80, '#fb7185'],
        ['46 folds', '7.0×10⁵ km (Moon!)', 1.00, '#4ade80'],
      ];
      let by = y0 + 68;
      for (let i = 0; i < bars.length; i++) {{
        const [lbl, val, frac, col] = bars[i];
        const bp = easeOut(clamp((tLocal - i * 0.16) / 0.6, 0, 1));
        txt(ctx, lbl, x0 + 14, by + 18, '#e2e8f0', 14, 'left', '700');
        ctx.fillStyle = 'rgba(148,163,184,0.12)';
        rRect(ctx, x0 + 108, by + 4, 236, 28, 6); ctx.fill();
        ctx.fillStyle = col;
        rRect(ctx, x0 + 108, by + 4, Math.max(8, 236 * frac * bp), 28, 6); ctx.fill();
        txt(ctx, val, x0 + 354, by + 18, col, 13, 'left', '800');
        by += 68;
      }}
      ctx.fillStyle = 'rgba(251,191,36,0.18)';
      ctx.beginPath(); ctx.arc(cx, y0 + 528, 30 * p, 0, Math.PI * 2); ctx.fill();
      ctx.strokeStyle = '#fbbf24'; ctx.lineWidth = 2; ctx.stroke();
      txt(ctx, 'Earth → Moon = 3,84,400 km | 2⁴⁶ × 0.001 cm > Moon!', cx, y0 + 582, '#fde047', 14, 'center', '800');
    }}
    else if (d === 'fold_table_zoom') {{
      const items = [
        ['Fold 26', '≈ 670 m', 'Burj Khalifa: 830 m', '#38bdf8', 0.45],
        ['Fold 30', '≈ 10.7 km', 'Planes & Mariana (11 km)', '#fbbf24', 0.65],
        ['Fold 40', '≈ 10,995 km', 'Near Earth Diameter', '#a855f7', 0.84],
        ['Fold 45', '≈ 3.52×10⁵ km', 'Almost at the Moon!', '#4ade80', 0.96],
      ];
      let by = y0 + 85;
      for (let i = 0; i < items.length; i++) {{
        const [fLbl, val, ref, col, frac] = items[i];
        const bp = easeOut(clamp((tLocal - i * 0.2) / 0.6, 0, 1));
        txt(ctx, fLbl, x0 + 24, by, col, 15, 'left', '800');
        txt(ctx, val, x0 + 115, by, '#f8fafc', 15, 'left', '700');
        txt(ctx, ref, x0 + 245, by, '#94a3b8', 13, 'left', '600');
        ctx.fillStyle = 'rgba(148,163,184,0.14)';
        rRect(ctx, x0 + 24, by + 20, 440, 14, 5); ctx.fill();
        ctx.fillStyle = col;
        rRect(ctx, x0 + 24, by + 20, 440 * frac * bp, 14, 5); ctx.fill();
        by += 115;
      }}
      txt(ctx, 'Every 10 folds multiplies thickness by 2¹⁰ = 1024×!', cx, y0 + 560, '#fde047', 15, 'center', '800');
    }}
    else if (d === 'factor_tree') {{
      const items = dd.items || [
        ['32,400', '2⁴ × 5² × 3⁴', '#4ade80'],
        ['2 × 16200 → 2⁴ × 2025', 'Four 2s', '#38bdf8'],
        ['5 × 405 → 5² × 81', 'Two 5s', '#fbbf24'],
        ['3 × 27 → 3⁴ × 1', 'Four 3s', '#a855f7'],
      ];
      let iy = y0 + 95;
      for (let i = 0; i < items.length; i++) {{
        const [lhs, rhs, col] = items[i];
        const ip = easeOut(clamp((tLocal - i * 0.22) / 0.55, 0, 1));
        ctx.globalAlpha = ip;
        ctx.strokeStyle = col; ctx.lineWidth = 2;
        ctx.beginPath(); ctx.moveTo(x0 + 40, iy + 22); ctx.lineTo(x0 + w - 40, iy + 22); ctx.stroke();
        txt(ctx, lhs, x0 + 44, iy, '#f8fafc', 16, 'left', '700', '"Kalam", cursive');
        txt(ctx, rhs, x0 + w - 44, iy, col, 16, 'right', '800', '"Kalam", cursive');
        iy += 105;
      }}
      ctx.globalAlpha = 1;
    }}
    else if (d === 'exponent_blocks') {{
      const rows = dd.items || [
        ['Base (n) × ... (a times)', 'nᵃ', '#fde047'],
        ['(-1)^odd = -1', '(-1)^even = +1', '#38bdf8'],
        ['0ⁿ = 0 (n > 0)', 'x⁰ = 1 (x ≠ 0)', '#4ade80'],
        ['4+4+4 = 12', '4×4×4 = 4³ = 64', '#fb7185'],
      ];
      let ry = y0 + 95;
      for (let i = 0; i < rows.length; i++) {{
        const [a, b, col] = rows[i];
        const rp = easeOut(clamp((tLocal - i * 0.2) / 0.55, 0, 1));
        ctx.globalAlpha = rp;
        ctx.fillStyle = 'rgba(255,255,255,0.04)';
        rRect(ctx, x0 + 26, ry - 26, w - 52, 68, 10); ctx.fill();
        ctx.strokeStyle = col; ctx.lineWidth = 1.6; ctx.stroke();
        txt(ctx, a, x0 + 44, ry + 8, '#f8fafc', 15, 'left', '700');
        txt(ctx, b, x0 + w - 44, ry + 8, col, 16, 'right', '800');
        ry += 110;
      }}
      ctx.globalAlpha = 1;
    }}
    else if (d === 'exponent_tree_stones') {{
      const levels = [
        {{y: y0 + 80, count: 1, label: 'King: 1 = 3⁰'}},
        {{y: y0 + 185, count: 3, label: 'Daughters: 3 = 3¹'}},
        {{y: y0 + 295, count: 9, label: 'Baskets: 9 = 3²'}},
        {{y: y0 + 405, count: 27, label: 'Keys: 27 = 3³'}},
      ];
      for (let lv = 0; lv < levels.length; lv++) {{
        const L = levels[lv];
        const lp = easeOut(clamp((tLocal - lv * 0.25) / 0.6, 0, 1));
        const span = lv === 0 ? 0 : 410;
        for (let k = 0; k < L.count; k++) {{
          const nx = lv === 0 ? cx : (cx - span / 2 + (span * k) / (L.count - 1));
          if (lv > 0) {{
            const prevL = levels[lv - 1];
            const pk = Math.floor(k / 3);
            const px = prevL.count === 1 ? cx : (cx - span / 2 + (span * pk) / (prevL.count - 1));
            ctx.strokeStyle = 'rgba(56,189,248,0.35)';
            ctx.lineWidth = 1.4;
            ctx.beginPath(); ctx.moveTo(px, prevL.y); ctx.lineTo(nx, L.y); ctx.stroke();
          }}
          const rad = lv === 3 ? 4.5 : (lv === 2 ? 7 : 10);
          ctx.fillStyle = lv === 3 ? '#fbbf24' : '#38bdf8';
          ctx.beginPath(); ctx.arc(nx, L.y, rad * lp, 0, Math.PI * 2); ctx.fill();
        }}
        txt(ctx, L.label, cx, L.y + 28, '#cbd5e1', 13, 'center', '700');
      }}
      txt(ctx, 'Rooms: 3⁴ = 81  |  Tables: 3⁵ = 243', cx, y0 + 485, '#fde047', 16, 'center', '800');
      txt(ctx, 'Total Diamonds: 3⁷ = 3⁴ × 3³ = 2,187', cx, y0 + 520, '#4ade80', 17, 'center', '800');
    }}
    else if (d === 'law_regroup') {{
      const laws = dd.items || [
        ['Product (Same Base)', 'nᵃ × nᵇ = nᵃ⁺ᵇ', '#38bdf8'],
        ['Power of Power', '(nᵃ)ᵇ = nᵃᵇ', '#fde047'],
        ['Same Exponent (×)', 'mᵃ × nᵃ = (mn)ᵃ', '#a855f7'],
        ['Same Exponent (÷)', 'mᵃ / nᵃ = (m/n)ᵃ', '#4ade80'],
      ];
      let ly = y0 + 95;
      for (let i = 0; i < laws.length; i++) {{
        const [nm, eq, col] = laws[i];
        const lp = easeOut(clamp((tLocal - i * 0.2) / 0.55, 0, 1));
        ctx.globalAlpha = lp;
        ctx.fillStyle = 'rgba(15,23,42,0.85)';
        rRect(ctx, x0 + 30, ly - 24, w - 60, 72, 10); ctx.fill();
        ctx.strokeStyle = col; ctx.lineWidth = 1.8; ctx.stroke();
        txt(ctx, nm, x0 + 48, ly - 4, '#94a3b8', 13, 'left', '700');
        txt(ctx, eq, x0 + 48, ly + 22, col, 18, 'left', '800', '"Kalam", cursive');
        ly += 112;
      }}
      ctx.globalAlpha = 1;
    }}
    else if (d === 'pond_lotus') {{
      const px = cx, py = y0 + 245, R = 145;
      ctx.fillStyle = 'rgba(14,165,233,0.16)';
      ctx.beginPath(); ctx.arc(px, py, R, 0, Math.PI * 2); ctx.fill();
      ctx.strokeStyle = '#38bdf8'; ctx.lineWidth = 2.5; ctx.stroke();
      const fillFrac = clamp((tLocal % 4) / 2.2, 0.05, 1);
      const isFull = fillFrac > 0.72;
      ctx.fillStyle = isFull ? 'rgba(74,222,128,0.35)' : 'rgba(251,191,36,0.32)';
      ctx.beginPath();
      if (isFull) ctx.arc(px, py, R - 4, 0, Math.PI * 2);
      else {{ ctx.arc(px, py, R - 4, -Math.PI / 2, Math.PI / 2); ctx.closePath(); }}
      ctx.fill();
      txt(ctx, isFull ? 'Day 30: FULL (2³⁰)' : 'Day 29: HALF (2²⁹)', px, py, '#ffffff', 18, 'center', '800');
      txt(ctx, 'Doubles every day: 2¹ → 2² → ... → 2²⁹ → 2³⁰', cx, y0 + 440, '#fde047', 15, 'center', '800');
      txt(ctx, 'Half full on Day 29, then doubles on Day 30!', cx, y0 + 480, '#4ade80', 15, 'center', '800');
    }}
    else if (d === 'comb_lock') {{
      const slots = dd.slots || 5;
      const choice = dd.choice || '10';
      const eq = dd.eq || '10⁵ = 1,00,000 codes';
      const note = dd.note || 'Estu: 4×3=12 | Roxie: 7×2×3=42';
      const bw = Math.min(78, Math.floor((w - 80) / slots) - 10);
      const gap = 10;
      const totalW = slots * bw + (slots - 1) * gap;
      const sx = cx - totalW / 2, sy = y0 + 135, bh = 110;
      for (let i = 0; i < slots; i++) {{
        const dx = sx + i * (bw + gap);
        const dp = easeOut(clamp((tLocal - i * 0.14) / 0.5, 0, 1));
        ctx.fillStyle = 'rgba(56,189,248,0.14)';
        rRect(ctx, dx, sy, bw, bh * dp, 10); ctx.fill();
        ctx.strokeStyle = '#38bdf8'; ctx.lineWidth = 2; ctx.stroke();
        txt(ctx, choice, dx + bw / 2, sy + 44, '#fbbf24', 20, 'center', '800');
        txt(ctx, 'Slot ' + (i + 1), dx + bw / 2, sy + 82, '#cbd5e1', 11, 'center', '700');
      }}
      txt(ctx, eq, cx, y0 + 320, '#4ade80', 18, 'center', '800');
      txt(ctx, note, cx, y0 + 385, '#fde047', 15, 'center', '700');
    }}
    else if (d === 'power_line_4_7') {{
      const base = dd.base || 4;
      const ly = y0 + 210;
      ctx.strokeStyle = '#94a3b8'; ctx.lineWidth = 2;
      ctx.beginPath(); ctx.moveTo(x0 + 24, ly); ctx.lineTo(x0 + w - 24, ly); ctx.stroke();
      const exps = [-3, -2, -1, 0, 1, 2, 3];
      const vals = base === 7
        ? ['1/343', '1/49', '1/7', '1', '7', '49', '343']
        : ['1/64', '1/16', '1/4', '1', '4', '16', '64'];
      for (let i = 0; i < exps.length; i++) {{
        const tx = x0 + 54 + i * 66;
        const ep = easeOut(clamp((tLocal - i * 0.12) / 0.5, 0, 1));
        ctx.fillStyle = exps[i] === 0 ? '#4ade80' : (exps[i] < 0 ? '#fb7185' : '#38bdf8');
        ctx.beginPath(); ctx.arc(tx, ly, 7 * ep, 0, Math.PI * 2); ctx.fill();
        txt(ctx, base + '^' + exps[i], tx, ly - 30, '#fde047', 13, 'center', '800');
        txt(ctx, vals[i], tx, ly + 32, '#e2e8f0', 12, 'center', '700');
      }}
      txt(ctx, 'Right (×' + base + ')  →   |   ←  Left (÷' + base + ')', cx, y0 + 310, '#38bdf8', 15, 'center', '800');
      txt(ctx, 'n⁰ = 1  (n ≠ 0)   |   n⁻ᵃ = 1 / nᵃ', cx, y0 + 375, '#4ade80', 17, 'center', '800');
      txt(ctx, dd.note || 'nᵃ ÷ nᵇ = nᵃ⁻ᵇ', cx, y0 + 430, '#fbbf24', 15, 'center', '800');
    }}
    else if (d === 'decimal_shift') {{
      const rows = dd.items || [
        ['47561', '4×10⁴ + 7×10³ + 5×10² + 6×10¹ + 1×10⁰', '#38bdf8'],
        ['561.903', '... + 9×10⁻¹ + 0×10⁻² + 3×10⁻³', '#4ade80'],
      ];
      let ry = y0 + 100;
      for (let i = 0; i < rows.length; i++) {{
        const [num, exp, col] = rows[i];
        const rp = easeOut(clamp((tLocal - i * 0.22) / 0.55, 0, 1));
        ctx.globalAlpha = rp;
        txt(ctx, num, x0 + 32, ry, '#fde047', 17, 'left', '800');
        txt(ctx, '→  ' + exp, x0 + 32, ry + 28, col, 14, 'left', '700', '"Kalam", cursive');
        ry += 95;
      }}
      ctx.globalAlpha = 1;
    }}
    else if (d === 'sci_notation_line') {{
      const ly = y0 + 230;
      ctx.strokeStyle = '#38bdf8'; ctx.lineWidth = 2.5;
      ctx.beginPath(); ctx.moveTo(x0 + 30, ly); ctx.lineTo(x0 + w - 30, ly); ctx.stroke();
      const pts = [
        ['Sun (0)', '', 0.08, '#fbbf24'],
        ['Earth', '1.496×10¹¹', 0.22, '#4ade80'],
        ['Saturn', '1.4335×10¹²', 0.74, '#38bdf8'],
        ['Uranus', '2.87×10¹²', 0.92, '#a855f7'],
      ];
      for (let i = 0; i < pts.length; i++) {{
        const [lb1, lb2, f, col] = pts[i];
        const px = x0 + 30 + (w - 60) * f;
        ctx.fillStyle = col;
        ctx.beginPath(); ctx.arc(px, ly, 7 * p, 0, Math.PI * 2); ctx.fill();
        txt(ctx, lb1, px, ly - 32 - (lb2 ? 16 : 0), col, 13, 'center', '800');
        if (lb2) txt(ctx, lb2, px, ly - 24, '#f8fafc', 12, 'center', '700');
      }}
      txt(ctx, 'Standard Form: x × 10ʸ  where  1 ≤ x < 10', cx, y0 + 360, '#fde047', 16, 'center', '800');
      txt(ctx, 'Earth sits at ~1/10th of Sun–Saturn distance!', cx, y0 + 410, '#4ade80', 15, 'center', '700');
    }}
    else if (d === 'tulabhara_scale') {{
      // Balance scale beam
      const bx = cx, by = y0 + 185;
      ctx.strokeStyle = '#fbbf24'; ctx.lineWidth = 3;
      ctx.beginPath(); ctx.moveTo(bx, by - 45); ctx.lineTo(bx, by + 115); ctx.stroke();
      ctx.beginPath(); ctx.moveTo(bx - 140, by); ctx.lineTo(bx + 140, by); ctx.stroke();
      ctx.fillStyle = 'rgba(56,189,248,0.2)';
      ctx.beginPath(); ctx.arc(bx - 140, by + 55, 44 * p, 0, Math.PI * 2); ctx.fill();
      txt(ctx, 'Roxie (45 kg)', bx - 140, by + 55, '#38bdf8', 13, 'center', '800');
      ctx.fillStyle = 'rgba(74,222,128,0.2)';
      ctx.beginPath(); ctx.arc(bx + 140, by + 55, 44 * p, 0, Math.PI * 2); ctx.fill();
      txt(ctx, dd.rhs || '45 kg Jaggery', bx + 140, by + 55, '#4ade80', 13, 'center', '800');
      txt(ctx, dd.line1 || 'Jaggery: ₹3,150 | Wheat: ₹2,500', cx, y0 + 380, '#fde047', 16, 'center', '800');
      txt(ctx, dd.line2 || 'Guess → Relate → Assume → Compute', cx, y0 + 430, '#cbd5e1', 15, 'center', '700');
    }}
    else if (d === 'linear_vs_exp') {{
      const gx = x0 + 55, gy = y0 + 430, gw = 400, gh = 310;
      ctx.strokeStyle = '#64748b'; ctx.lineWidth = 2;
      ctx.beginPath(); ctx.moveTo(gx, gy - gh); ctx.lineTo(gx, gy); ctx.lineTo(gx + gw, gy); ctx.stroke();
      ctx.strokeStyle = '#38bdf8'; ctx.lineWidth = 3;
      ctx.beginPath(); ctx.moveTo(gx, gy); ctx.lineTo(gx + gw * p, gy - 95 * p); ctx.stroke();
      txt(ctx, 'Linear (+20 cm/step)', gx + 250, gy - 115, '#38bdf8', 13, 'center', '800');
      ctx.strokeStyle = '#4ade80'; ctx.lineWidth = 3.5;
      ctx.beginPath(); ctx.moveTo(gx, gy);
      for (let k = 1; k <= 24; k++) {{
        const fk = (k / 24) * p;
        ctx.lineTo(gx + gw * fk, gy - gh * Math.pow(fk, 3.2));
      }}
      ctx.stroke();
      txt(ctx, 'Exponential (×2 each fold)', gx + 305, gy - 275, '#4ade80', 13, 'center', '800');
      txt(ctx, 'Ladder: 1,92,20,00,000 steps vs Paper: 46 folds!', cx, y0 + 505, '#fde047', 15, 'center', '800');
    }}
    else if (d === 'scale_bars_10') {{
      const items = dd.items || [
        ['10⁰', '2 White Rhinos', '#94a3b8'],
        ['10⁵', '4.15 Lakh Elephants', '#38bdf8'],
        ['10⁹', '8.2 Billion Humans', '#fbbf24'],
        ['10¹⁶', '2×10¹⁶ Ants', '#a855f7'],
        ['10²³', '2×10²³ Stars', '#4ade80'],
      ];
      let ry = y0 + 95;
      for (let i = 0; i < items.length; i++) {{
        const [pw, desc, col] = items[i];
        const rp = easeOut(clamp((tLocal - i * 0.18) / 0.55, 0, 1));
        ctx.globalAlpha = rp;
        txt(ctx, pw, x0 + 44, ry, col, 18, 'left', '800');
        txt(ctx, desc, x0 + 125, ry, '#f8fafc', 15, 'left', '700');
        ry += 86;
      }}
      ctx.globalAlpha = 1;
    }}
    else if (d === 'time_scale_10') {{
      const rows = dd.items || [
        ['10⁰ s', '1 sec — Ball falls back', '#94a3b8'],
        ['10⁶ s', '≈ 11.6 days (1 million sec)', '#38bdf8'],
        ['10⁹ s', '≈ 31.7 years (1 billion sec)', '#fbbf24'],
        ['10¹² s', '≈ 31,700 yrs (Homo sapiens)', '#a855f7'],
        ['10¹⁷ s', 'Age of Universe (13.8 B yrs)', '#4ade80'],
      ];
      let ry = y0 + 95;
      for (let i = 0; i < rows.length; i++) {{
        const [pw, desc, col] = rows[i];
        const rp = easeOut(clamp((tLocal - i * 0.2) / 0.6, 0, 1));
        ctx.globalAlpha = rp;
        txt(ctx, pw, x0 + 44, ry, col, 18, 'left', '800');
        txt(ctx, desc, x0 + 128, ry, '#f8fafc', 15, 'left', '700');
        ry += 84;
      }}
      ctx.globalAlpha = 1;
    }}
    else if (d === 'history_systems') {{
      const rows = dd.items || [
        ['Lalitavistara', '10⁵³ (Tallakshana)', '#fde047'],
        ['Amalasiddhi', '10⁹⁶ (Dasha-ananta)', '#38bdf8'],
        ['Kāccāyana', '10¹⁴⁰ (Asaṅkhyeya)', '#a855f7'],
        ['Googol', '10¹⁰⁰  |  Googolplex: 10^googol', '#4ade80'],
      ];
      let ry = y0 + 100;
      for (let i = 0; i < rows.length; i++) {{
        const [nm, val, col] = rows[i];
        const rp = easeOut(clamp((tLocal - i * 0.2) / 0.55, 0, 1));
        ctx.globalAlpha = rp;
        ctx.fillStyle = 'rgba(255,255,255,0.04)';
        rRect(ctx, x0 + 30, ry - 24, w - 60, 68, 10); ctx.fill();
        ctx.strokeStyle = col; ctx.lineWidth = 1.6; ctx.stroke();
        txt(ctx, nm, x0 + 48, ry + 8, col, 16, 'left', '800');
        txt(ctx, val, x0 + w - 48, ry + 8, '#f8fafc', 14, 'right', '700');
        ry += 105;
      }}
      ctx.globalAlpha = 1;
    }}
    else if (d === 'units_cycle') {{
      const R = 115, cy = y0 + 245;
      ctx.strokeStyle = 'rgba(56,189,248,0.35)'; ctx.lineWidth = 3;
      ctx.beginPath(); ctx.arc(cx, cy, R, 0, Math.PI * 2); ctx.stroke();
      const nodes = [
        ['2¹ → 2', 0, -R, '#38bdf8'],
        ['2² → 4', R, 0, '#fbbf24'],
        ['2³ → 8', 0, R, '#a855f7'],
        ['2⁴ → 6', -R, 0, '#4ade80'],
      ];
      for (let i = 0; i < 4; i++) {{
        const [lb, dx, dy, col] = nodes[i];
        ctx.fillStyle = col;
        ctx.beginPath(); ctx.arc(cx + dx, cy + dy, 30 * p, 0, Math.PI * 2); ctx.fill();
        txt(ctx, lb, cx + dx, cy + dy, '#020617', 14, 'center', '800');
      }}
      txt(ctx, 'Cycle of 4: 160 = 4 × 40 (exact multiple!)', cx, y0 + 430, '#fde047', 16, 'center', '800');
      txt(ctx, '2¹⁶⁰ ends in same digit as 2⁴ → 6!', cx, y0 + 470, '#4ade80', 17, 'center', '800');
    }}
    else if (d === 'venn_sq_cube') {{
      const cy = y0 + 235, r = 115;
      ctx.fillStyle = 'rgba(56,189,248,0.16)';
      ctx.beginPath(); ctx.arc(cx - 65, cy, r, 0, Math.PI * 2); ctx.fill();
      ctx.strokeStyle = '#38bdf8'; ctx.lineWidth = 2.5; ctx.stroke();
      ctx.fillStyle = 'rgba(251,191,36,0.16)';
      ctx.beginPath(); ctx.arc(cx + 65, cy, r, 0, Math.PI * 2); ctx.fill();
      ctx.strokeStyle = '#fbbf24'; ctx.lineWidth = 2.5; ctx.stroke();
      txt(ctx, 'Squares', cx - 110, cy - 135, '#38bdf8', 15, 'center', '800');
      txt(ctx, 'n²', cx - 105, cy, '#f8fafc', 20, 'center', '800');
      txt(ctx, 'Cubes', cx + 110, cy - 135, '#fbbf24', 15, 'center', '800');
      txt(ctx, 'n³', cx + 105, cy, '#f8fafc', 20, 'center', '800');
      txt(ctx, 'Both:', cx, cy - 14, '#4ade80', 15, 'center', '800');
      txt(ctx, 'n⁶', cx, cy + 16, '#4ade80', 22, 'center', '800');
      txt(ctx, '1⁶=1 | 2⁶=64 | 3⁶=729 | 4⁶=4096', cx, y0 + 425, '#fde047', 15, 'center', '800');
    }}
    else if (d === 'puzzle_compare') {{
      const rows = dd.items || [
        ['Round 1', '10¹³  >  999999² (< 10¹²)', '#fde047'],
        ['Round 2', '10¹⁰⁰⁰⁰⁰⁰ × 9000  >>  4 × 10¹⁰⁰⁰', '#4ade80'],
      ];
      let ry = y0 + 135;
      for (let i = 0; i < rows.length; i++) {{
        const [rnd, eq, col] = rows[i];
        ctx.fillStyle = 'rgba(255,255,255,0.04)';
        rRect(ctx, x0 + 26, ry - 26, w - 52, 90, 12); ctx.fill();
        ctx.strokeStyle = col; ctx.lineWidth = 2; ctx.stroke();
        txt(ctx, rnd, x0 + 44, ry, col, 15, 'left', '800');
        txt(ctx, eq, cx, ry + 34, '#f8fafc', 16, 'center', '800');
        ry += 145;
      }}
      txt(ctx, 'Exponent size dominates multiplication!', cx, y0 + 470, '#38bdf8', 16, 'center', '800');
    }}
    ctx.restore();
  }}

  function pillStyle(mode) {{
    if (mode === 'EXAMPLE') return ['#38bdf8', 'rgba(56,189,248,0.16)', '#7dd3fc'];
    if (mode === 'EXERCISE') return ['#f59e0b', 'rgba(245,158,11,0.16)', '#fbbf24'];
    if (mode === 'PUZZLE') return ['#fb7185', 'rgba(251,113,133,0.16)', '#fda4af'];
    if (mode === 'SUMMARY') return ['#fbbf24', 'rgba(251,191,36,0.16)', '#fde047'];
    if (mode === 'ACTIVITY') return ['#a855f7', 'rgba(168,85,247,0.16)', '#c084fc'];
    return ['#10b981', 'rgba(16,185,129,0.16)', '#34d399'];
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
    txt(ctx, 'CLASS 8 MATHS • CH 2 (PART ' + PART_NUM + '): ' + PART_TITLE, 24, 23, '#cbd5e1', 14, 'left', '800');

    const [pStroke, pFill, pTxt] = pillStyle(sl.mode || 'CONCEPT');
    rRect(ctx, 1020, 8, 110, 30, 7);
    ctx.fillStyle = pFill; ctx.fill();
    ctx.strokeStyle = pStroke; ctx.lineWidth = 1.5; ctx.stroke();
    txt(ctx, sl.mode || 'CONCEPT', 1075, 23, pTxt, 12, 'center', '800');

    rRect(ctx, 1138, 8, 122, 30, 7);
    ctx.fillStyle = 'rgba(15,23,42,0.9)'; ctx.fill();
    ctx.strokeStyle = 'rgba(148,163,184,0.35)'; ctx.lineWidth = 1.2; ctx.stroke();
    txt(ctx, sl.badge || 'CH 2', 1199, 23, '#f8fafc', 12, 'center', '700');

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

    const rowCount = sl.rows.length;
    const sz = rowCount >= 6 ? 15 : (rowCount >= 5 ? 16 : 18);
    const lineH = sz + 7;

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
      yCur += lines.length * lineH + (rowCount >= 6 ? 8 : 12);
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
