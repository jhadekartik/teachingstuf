#!/usr/bin/env python3
"""
Class 8 Maths (Ganita Prakash) Chapter 3: A Story of Numbers — 1920x1080 Engine.
Every slide features a custom animated 3D documentary card or vector diagram on the
right panel (x=748..1252) and live voice-synced Kalam handwriting on the left (x=28..706).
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

  // 3D Perspective Card helper with extruded depth, top sheen, and subtle float
  function draw3DCard(ctx, x, y, w, h, accent, prog, floatPhase) {{
    const p = easeOut(prog);
    const dy = (1 - p) * 24 + Math.sin(floatPhase || 0) * 3;
    const cx = x, cy = y + dy;
    ctx.save();
    ctx.globalAlpha = clamp(p * 1.15, 0, 1);
    // 3D extruded depth layers (bottom-right)
    ctx.fillStyle = 'rgba(2, 6, 23, 0.95)';
    rRect(ctx, cx + 10, cy + 12, w, h, 14); ctx.fill();
    ctx.fillStyle = accent || '#38bdf8';
    ctx.globalAlpha = 0.22 * clamp(p, 0, 1);
    rRect(ctx, cx + 6, cy + 7, w, h, 14); ctx.fill();

    // Main card face
    ctx.globalAlpha = clamp(p, 0, 1);
    const grad = ctx.createLinearGradient(cx, cy, cx + w, cy + h);
    grad.addColorStop(0, '#0f172a');
    grad.addColorStop(1, '#1e293b');
    ctx.fillStyle = grad;
    rRect(ctx, cx, cy, w, h, 14); ctx.fill();

    // 3D rim highlight
    ctx.strokeStyle = accent || '#38bdf8';
    ctx.lineWidth = 1.8;
    ctx.stroke();

    // Top-edge specular sheen
    ctx.fillStyle = 'rgba(255,255,255,0.06)';
    rRect(ctx, cx + 2, cy + 2, w - 4, Math.min(26, h * 0.28), 12); ctx.fill();
    ctx.restore();
    return {{ x: cx, y: cy }};
  }}

  // Vector Egyptian symbols
  function drawEgyptSym(ctx, idx, x, y, s, col) {{
    ctx.save();
    ctx.strokeStyle = col || '#fde047';
    ctx.fillStyle = col || '#fde047';
    ctx.lineWidth = 2.2;
    ctx.lineCap = 'round';
    ctx.lineJoin = 'round';
    if (idx === 0) {{ // 1: vertical stroke
      ctx.beginPath(); ctx.moveTo(x, y - s * 0.7); ctx.lineTo(x, y + s * 0.7); ctx.stroke();
    }} else if (idx === 1) {{ // 10: heel bone arch
      ctx.beginPath();
      ctx.moveTo(x - s * 0.45, y + s * 0.65);
      ctx.lineTo(x - s * 0.45, y - s * 0.1);
      ctx.arc(x, y - s * 0.1, s * 0.45, Math.PI, 0, false);
      ctx.lineTo(x + s * 0.45, y + s * 0.65);
      ctx.stroke();
    }} else if (idx === 2) {{ // 100: coil of rope
      ctx.beginPath();
      ctx.arc(x, y - s * 0.2, s * 0.36, Math.PI * 0.8, Math.PI * 2.3, false);
      ctx.quadraticCurveTo(x + s * 0.4, y + s * 0.5, x - s * 0.3, y + s * 0.65);
      ctx.stroke();
    }} else if (idx === 3) {{ // 1000: lotus flower
      ctx.beginPath();
      ctx.moveTo(x, y + s * 0.7); ctx.lineTo(x, y - s * 0.15);
      ctx.moveTo(x - s * 0.5, y - s * 0.15); ctx.lineTo(x + s * 0.5, y - s * 0.15);
      ctx.lineTo(x + s * 0.35, y - s * 0.65); ctx.lineTo(x, y - s * 0.4);
      ctx.lineTo(x - s * 0.35, y - s * 0.65); ctx.closePath(); ctx.stroke();
    }} else if (idx === 4) {{ // 10^4: bent finger
      ctx.beginPath();
      ctx.moveTo(x - s * 0.2, y + s * 0.7);
      ctx.lineTo(x - s * 0.2, y - s * 0.35);
      ctx.quadraticCurveTo(x + s * 0.35, y - s * 0.75, x + s * 0.4, y - s * 0.2);
      ctx.lineTo(x + s * 0.15, y + s * 0.7);
      ctx.stroke();
    }} else if (idx === 5) {{ // 10^5: tadpole
      ctx.beginPath();
      ctx.ellipse(x - s * 0.15, y - s * 0.2, s * 0.35, s * 0.25, -0.4, 0, Math.PI * 2);
      ctx.stroke();
      ctx.beginPath(); ctx.moveTo(x + s * 0.1, y); ctx.quadraticCurveTo(x + s * 0.5, y + s * 0.3, x + s * 0.3, y + s * 0.7); ctx.stroke();
    }} else if (idx === 6) {{ // 10^6: astonished person
      ctx.beginPath(); ctx.arc(x, y - s * 0.45, s * 0.2, 0, Math.PI * 2); ctx.stroke();
      ctx.beginPath();
      ctx.moveTo(x, y - s * 0.25); ctx.lineTo(x, y + s * 0.35);
      ctx.moveTo(x - s * 0.45, y - s * 0.5); ctx.lineTo(x - s * 0.35, y - s * 0.05); ctx.lineTo(x + s * 0.35, y - s * 0.05); ctx.lineTo(x + s * 0.45, y - s * 0.5);
      ctx.moveTo(x - s * 0.3, y + s * 0.7); ctx.lineTo(x, y + s * 0.35); ctx.lineTo(x + s * 0.3, y + s * 0.7);
      ctx.stroke();
    }} else {{ // 10^7: rising sun
      ctx.beginPath(); ctx.arc(x, y, s * 0.32, 0, Math.PI * 2); ctx.stroke();
      for (let a = 0; a < 8; a++) {{
        const ang = a * Math.PI / 4;
        ctx.beginPath();
        ctx.moveTo(x + Math.cos(ang) * s * 0.45, y + Math.sin(ang) * s * 0.45);
        ctx.lineTo(x + Math.cos(ang) * s * 0.68, y + Math.sin(ang) * s * 0.68);
        ctx.stroke();
      }}
    }}
    ctx.restore();
  }}

  // Vector Cuneiform symbols: 1 (wedge), 10 (chevron)
  function drawWedge(ctx, x, y, s, col) {{
    ctx.save();
    ctx.fillStyle = col || '#fbbf24';
    ctx.beginPath();
    ctx.moveTo(x - s * 0.35, y - s * 0.65);
    ctx.lineTo(x + s * 0.35, y - s * 0.65);
    ctx.lineTo(x, y - s * 0.2);
    ctx.closePath();
    ctx.fill();
    ctx.strokeStyle = col || '#fbbf24';
    ctx.lineWidth = 2.2;
    ctx.beginPath(); ctx.moveTo(x, y - s * 0.25); ctx.lineTo(x, y + s * 0.7); ctx.stroke();
    ctx.restore();
  }}
  function drawChevron(ctx, x, y, s, col) {{
    ctx.save();
    ctx.strokeStyle = col || '#38bdf8';
    ctx.lineWidth = 3;
    ctx.lineCap = 'round';
    ctx.beginPath();
    ctx.moveTo(x + s * 0.35, y - s * 0.45);
    ctx.lineTo(x - s * 0.3, y);
    ctx.lineTo(x + s * 0.35, y + s * 0.45);
    ctx.stroke();
    ctx.restore();
  }}

  // Vector Mayan shell (0)
  function drawMayanShell(ctx, x, y, s, col) {{
    ctx.save();
    ctx.strokeStyle = col || '#4ade80';
    ctx.lineWidth = 2;
    ctx.beginPath(); ctx.ellipse(x, y, s * 0.85, s * 0.45, 0, 0, Math.PI * 2); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(x - s * 0.75, y); ctx.lineTo(x + s * 0.75, y); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(x - s * 0.3, y); ctx.lineTo(x - s * 0.3, y - s * 0.4);
    ctx.moveTo(x + s * 0.3, y); ctx.lineTo(x + s * 0.3, y - s * 0.4); ctx.stroke();
    ctx.restore();
  }}

  function drawDiagram(ctx, sl, tLocal) {{
    const x0 = 748, y0 = 64, w = 504, h = 616, cx = x0 + w / 2;
    ctx.save();
    txt(ctx, sl.diag_title || '', cx, y0 + 16, '#38bdf8', 15, 'center', '800');
    const d = sl.diag;
    const dd = sl.diag_data || {{}};
    const p = easeOut(clamp(tLocal / 1.2, 0, 1));

    if (d === 'doc_3d_cards') {{
      const cards = dd.cards || [];
      const n = cards.length || 1;
      const gap = 14;
      const cardH = Math.min(126, (530 - gap * (n - 1)) / n);
      let cy = y0 + 50;
      for (let i = 0; i < n; i++) {{
        const c = cards[i];
        const cp = clamp((tLocal - i * 0.25) / 0.7, 0, 1);
        const pos = draw3DCard(ctx, x0 + 18, cy, w - 36, cardH, c.col || '#38bdf8', cp, tLocal * 1.4 + i);
        ctx.save();
        ctx.globalAlpha = easeOut(cp);
        // Era pill
        rRect(ctx, pos.x + 14, pos.y + 12, 118, 24, 6);
        ctx.fillStyle = (c.col || '#38bdf8') + '28'; ctx.fill();
        ctx.strokeStyle = c.col || '#38bdf8'; ctx.lineWidth = 1.2; ctx.stroke();
        txt(ctx, c.era || '', pos.x + 73, pos.y + 24, c.col || '#38bdf8', 11, 'center', '800');
        // Title & detail
        txt(ctx, c.title || '', pos.x + 144, pos.y + 24, '#f8fafc', 15, 'left', '800');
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
        txt(ctx, dd.footer, cx, y0 + 594, '#fde047', 13, 'center', '800');
      }}
    }}
    else if (d === 'digit_evolution_3d') {{
      const stages = [
        ['~300 BCE', 'Brahmi', 'Horizontal dashes & curves', '#38bdf8'],
        ['~9th c. CE', 'Hindu (Gwalior)', 'Earliest 0 dot + 1–9 shapes', '#a855f7'],
        ['Medieval', 'Devanagari & Arabic', 'West (Gubar) & East Arabic', '#fbbf24'],
        ['11th–16th c.', 'Apices → Modern 0–9', 'Dürer & Renaissance print', '#4ade80'],
      ];
      let cy = y0 + 54;
      for (let i = 0; i < stages.length; i++) {{
        const [yr, name, desc, col] = stages[i];
        const cp = clamp((tLocal - i * 0.25) / 0.65, 0, 1);
        const pos = draw3DCard(ctx, x0 + 26, cy, w - 52, 102, col, cp, tLocal * 1.2 + i);
        ctx.save();
        ctx.globalAlpha = easeOut(cp);
        txt(ctx, yr, pos.x + 18, pos.y + 26, col, 13, 'left', '800');
        txt(ctx, name, pos.x + 125, pos.y + 26, '#f8fafc', 16, 'left', '800');
        txt(ctx, desc, pos.x + 18, pos.y + 60, '#cbd5e1', 14, 'left', '600');
        ctx.restore();
        if (i < stages.length - 1) {{
          ctx.save();
          ctx.globalAlpha = easeOut(cp);
          ctx.strokeStyle = col; ctx.lineWidth = 2.5;
          ctx.beginPath(); ctx.moveTo(cx, cy + 104); ctx.lineTo(cx, cy + 128); ctx.stroke();
          ctx.fillStyle = col;
          ctx.beginPath(); ctx.moveTo(cx - 6, cy + 122); ctx.lineTo(cx + 6, cy + 122); ctx.lineTo(cx, cy + 131); ctx.fill();
          ctx.restore();
        }}
        cy += 132;
      }}
    }}
    else if (d === 'one_to_one_map') {{
      const pairs = dd.pairs || [
        ['Cow 1', 'Stick |'], ['Cow 2', 'Stick |'], ['Cow 3', 'Stick |'],
        ['Cow 4', 'Stick |'], ['Cow 5', 'Stick |'],
      ];
      const pos = draw3DCard(ctx, x0 + 20, y0 + 48, w - 40, 480, '#10b981', p, tLocal * 1.1);
      let ry = pos.y + 42;
      const step = Math.min(72, 400 / Math.max(1, pairs.length));
      for (let i = 0; i < pairs.length; i++) {{
        const [lhs, rhs] = pairs[i];
        const ip = easeOut(clamp((tLocal - i * 0.2) / 0.55, 0, 1));
        ctx.save();
        ctx.globalAlpha = ip;
        rRect(ctx, pos.x + 20, ry - 18, 165, 36, 8);
        ctx.fillStyle = 'rgba(56,189,248,0.16)'; ctx.fill();
        ctx.strokeStyle = '#38bdf8'; ctx.lineWidth = 1.4; ctx.stroke();
        txt(ctx, lhs, pos.x + 102, ry, '#f8fafc', 15, 'center', '700');

        ctx.strokeStyle = '#fbbf24'; ctx.lineWidth = 2.2;
        ctx.beginPath();
        ctx.moveTo(pos.x + 190, ry);
        ctx.lineTo(pos.x + 190 + 70 * ip, ry);
        ctx.stroke();

        rRect(ctx, pos.x + 266, ry - 18, 175, 36, 8);
        ctx.fillStyle = 'rgba(74,222,128,0.16)'; ctx.fill();
        ctx.strokeStyle = '#4ade80'; ctx.lineWidth = 1.4; ctx.stroke();
        txt(ctx, rhs, pos.x + 353, ry, '#4ade80', 15, 'center', '800');
        ctx.restore();
        ry += step;
      }}
      if (dd.footer) txt(ctx, dd.footer, cx, y0 + 572, '#fde047', 14, 'center', '800');
    }}
    else if (d === 'roman_table_3d') {{
      const landmarks = [
        ['I', '1'], ['V', '5'], ['X', '10'], ['L', '50'],
        ['C', '100'], ['D', '500'], ['M', '1000'],
      ];
      let kx = x0 + 18;
      for (let i = 0; i < landmarks.length; i++) {{
        const [sym, val] = landmarks[i];
        const cp = clamp((tLocal - i * 0.1) / 0.45, 0, 1);
        const pos = draw3DCard(ctx, kx, y0 + 48, 62, 82, '#fbbf24', cp, tLocal * 1.5 + i * 0.5);
        ctx.save(); ctx.globalAlpha = easeOut(cp);
        txt(ctx, sym, pos.x + 31, pos.y + 30, '#fde047', 22, 'center', '800');
        txt(ctx, val, pos.x + 31, pos.y + 62, '#cbd5e1', 13, 'center', '700');
        ctx.restore();
        kx += 68;
      }}
      const rows = dd.items || [];
      let ry = y0 + 160;
      for (let i = 0; i < rows.length; i++) {{
        const [lhs, rhs, col] = rows[i];
        const cp = clamp((tLocal - 0.5 - i * 0.22) / 0.55, 0, 1);
        const pos = draw3DCard(ctx, x0 + 22, ry, w - 44, 78, col || '#38bdf8', cp, tLocal + i);
        ctx.save(); ctx.globalAlpha = easeOut(cp);
        txt(ctx, lhs, pos.x + 18, pos.y + 26, '#f8fafc', 15, 'left', '700');
        txt(ctx, rhs, pos.x + 18, pos.y + 54, col || '#4ade80', 17, 'left', '800');
        ctx.restore();
        ry += 92;
      }}
    }}
    else if (d === 'gumulgal_map_3d') {{
      const tribes = dd.tribes || [
        ['Gumulgal (Australia)', '1: urapon | 2: ukasar | >6: ras', '#fbbf24'],
        ['Bakairi (South America)', '1: tokale | 2: ahage | 3: ahage tokale', '#38bdf8'],
        ['Bushmen (South Africa)', "1: xa | 2: t'oa | 4: t'oa-t'oa", '#4ade80'],
      ];
      let cy = y0 + 56;
      for (let i = 0; i < tribes.length; i++) {{
        const [name, rule, col] = tribes[i];
        const cp = clamp((tLocal - i * 0.25) / 0.65, 0, 1);
        const pos = draw3DCard(ctx, x0 + 20, cy, w - 40, 134, col, cp, tLocal * 1.2 + i);
        ctx.save(); ctx.globalAlpha = easeOut(cp);
        txt(ctx, name, pos.x + 20, pos.y + 34, col, 17, 'left', '800');
        txt(ctx, rule, pos.x + 20, pos.y + 74, '#f8fafc', 15, 'left', '700');
        txt(ctx, 'All three count by pairing in 2s!', pos.x + 20, pos.y + 106, '#94a3b8', 13, 'left', '600');
        ctx.restore();
        cy += 156;
      }}
      txt(ctx, dd.footer || 'Common ancestral counting in 2s across continents', cx, y0 + 575, '#fde047', 13, 'center', '800');
    }}
    else if (d === 'subitize_grid') {{
      const groups = [
        [2, 'Hens (Instant!)', '#4ade80'],
        [3, 'Dolls (Instant!)', '#4ade80'],
        [4, 'Apples (Instant!)', '#4ade80'],
        [5, 'Pyramids (Harder)', '#fbbf24'],
        [9, 'Sticks (Need Counting)', '#fb7185'],
        [15, 'Grapes (Need Groups)', '#fb7185'],
      ];
      let gy = y0 + 54;
      for (let i = 0; i < groups.length; i++) {{
        const [cnt, lbl, col] = groups[i];
        const cp = clamp((tLocal - i * 0.16) / 0.5, 0, 1);
        const pos = draw3DCard(ctx, x0 + 20, gy, w - 40, 74, col, cp, tLocal + i * 0.4);
        ctx.save(); ctx.globalAlpha = easeOut(cp);
        txt(ctx, lbl, pos.x + 18, pos.y + 24, col, 15, 'left', '800');
        for (let k = 0; k < Math.min(cnt, 15); k++) {{
          ctx.fillStyle = col;
          ctx.beginPath(); ctx.arc(pos.x + 26 + k * 24, pos.y + 52, 6, 0, Math.PI * 2); ctx.fill();
        }}
        ctx.restore();
        gy += 86;
      }}
      txt(ctx, 'Human eye subitizes ≤ 4 items at a glance → led to grouping!', cx, y0 + 590, '#fde047', 13, 'center', '800');
    }}
    else if (d === 'egyptian_cards') {{
      // Top strip: all 8 landmark symbols
      const vals = ['1', '10', '10²', '10³', '10⁴', '10⁵', '10⁶', '10⁷'];
      let sx = x0 + 14;
      for (let i = 0; i < 8; i++) {{
        const cp = clamp((tLocal - i * 0.08) / 0.4, 0, 1);
        const pos = draw3DCard(ctx, sx, y0 + 46, 56, 76, '#fbbf24', cp, tLocal + i * 0.3);
        ctx.save(); ctx.globalAlpha = easeOut(cp);
        drawEgyptSym(ctx, i, pos.x + 28, pos.y + 30, 15, '#fde047');
        txt(ctx, vals[i], pos.x + 28, pos.y + 60, '#cbd5e1', 12, 'center', '700');
        ctx.restore();
        sx += 60;
      }}
      const rows = dd.items || [];
      let ry = y0 + 148;
      for (let i = 0; i < rows.length; i++) {{
        const [lhs, rhs, col] = rows[i];
        const cp = clamp((tLocal - 0.4 - i * 0.2) / 0.55, 0, 1);
        const pos = draw3DCard(ctx, x0 + 18, ry, w - 36, 72, col || '#38bdf8', cp, tLocal + i);
        ctx.save(); ctx.globalAlpha = easeOut(cp);
        txt(ctx, lhs, pos.x + 16, pos.y + 24, '#f8fafc', 15, 'left', '700');
        txt(ctx, rhs, pos.x + 16, pos.y + 50, col || '#4ade80', 15, 'left', '800');
        ctx.restore();
        ry += 84;
      }}
    }}
    else if (d === 'base_n_blocks') {{
      const base = dd.base || 5;
      const powers = dd.powers || [
        ['1', '△', '#4ade80'], ['5', '□', '#38bdf8'],
        ['25', '⬡', '#fbbf24'], ['125', '○', '#a855f7'], ['625', '~', '#fb7185'],
      ];
      let px = x0 + 18;
      const bw = Math.floor((w - 36 - 10 * (powers.length - 1)) / powers.length);
      for (let i = 0; i < powers.length; i++) {{
        const [val, sym, col] = powers[i];
        const cp = clamp((tLocal - i * 0.12) / 0.45, 0, 1);
        const pos = draw3DCard(ctx, px, y0 + 48, bw, 86, col, cp, tLocal + i * 0.4);
        ctx.save(); ctx.globalAlpha = easeOut(cp);
        txt(ctx, sym, pos.x + bw / 2, pos.y + 32, col, 24, 'center', '800');
        txt(ctx, val, pos.x + bw / 2, pos.y + 66, '#f8fafc', 13, 'center', '700');
        ctx.restore();
        px += bw + 10;
      }}
      const rows = dd.items || [];
      let ry = y0 + 160;
      for (let i = 0; i < rows.length; i++) {{
        const [lhs, rhs, col] = rows[i];
        const cp = clamp((tLocal - 0.4 - i * 0.2) / 0.55, 0, 1);
        const pos = draw3DCard(ctx, x0 + 18, ry, w - 36, 72, col || '#38bdf8', cp, tLocal + i);
        ctx.save(); ctx.globalAlpha = easeOut(cp);
        txt(ctx, lhs, pos.x + 16, pos.y + 24, '#f8fafc', 14, 'left', '700');
        txt(ctx, rhs, pos.x + 16, pos.y + 50, col || '#4ade80', 15, 'left', '800');
        ctx.restore();
        ry += 84;
      }}
    }}
    else if (d === 'decimal_abacus') {{
      const pos = draw3DCard(ctx, x0 + 22, y0 + 50, w - 44, 430, '#fbbf24', p, tLocal * 0.8);
      const lines = ['1000', '100', '10', '1'];
      const counts = dd.counts || [3, 4, 2, 6]; // [1000s, 100s, 10s, 1s]
      ctx.save();
      ctx.globalAlpha = p;
      for (let i = 0; i < 4; i++) {{
        const ly = pos.y + 85 + i * 90;
        ctx.strokeStyle = 'rgba(251,191,36,0.55)'; ctx.lineWidth = 2.5;
        ctx.beginPath(); ctx.moveTo(pos.x + 28, ly); ctx.lineTo(pos.x + w - 72, ly); ctx.stroke();
        txt(ctx, lines[i], pos.x + w - 85, ly - 16, '#fbbf24', 14, 'right', '800');
        const c = counts[i];
        const has5 = c >= 5;
        const ones = has5 ? c - 5 : c;
        if (has5) {{
          ctx.fillStyle = '#fb7185';
          ctx.beginPath(); ctx.arc(pos.x + 75, ly - 24, 11, 0, Math.PI * 2); ctx.fill();
          txt(ctx, '5', pos.x + 75, ly - 24, '#0f172a', 11, 'center', '800');
        }}
        for (let k = 0; k < ones; k++) {{
          ctx.fillStyle = '#38bdf8';
          ctx.beginPath(); ctx.arc(pos.x + 75 + k * 34, ly, 11, 0, Math.PI * 2); ctx.fill();
        }}
      }}
      ctx.restore();
      txt(ctx, dd.footer || 'Counter above line = 5; on line = 1', cx, y0 + 530, '#4ade80', 14, 'center', '800');
    }}
    else if (d === 'mesopotamian_tablet') {{
      const pos = draw3DCard(ctx, x0 + 20, y0 + 48, w - 40, 480, '#d97706', p, tLocal * 0.9);
      ctx.save(); ctx.globalAlpha = p;
      txt(ctx, 'Base-60 (Sexagesimal) Cuneiform', cx, pos.y + 30, '#fbbf24', 16, 'center', '800');
      drawWedge(ctx, pos.x + 120, pos.y + 86, 22, '#fbbf24');
      txt(ctx, '= 1 (Wedge)', pos.x + 145, pos.y + 86, '#f8fafc', 15, 'left', '700');
      drawChevron(ctx, pos.x + 290, pos.y + 86, 22, '#38bdf8');
      txt(ctx, '= 10 (Chevron)', pos.x + 315, pos.y + 86, '#f8fafc', 15, 'left', '700');

      const rows = dd.items || [];
      let ry = pos.y + 150;
      for (let i = 0; i < rows.length; i++) {{
        const [lhs, rhs, col] = rows[i];
        const ip = easeOut(clamp((tLocal - 0.3 - i * 0.22) / 0.5, 0, 1));
        ctx.save(); ctx.globalAlpha = ip;
        rRect(ctx, pos.x + 20, ry - 22, w - 80, 56, 8);
        ctx.fillStyle = 'rgba(15,23,42,0.75)'; ctx.fill();
        ctx.strokeStyle = col || '#fbbf24'; ctx.lineWidth = 1.2; ctx.stroke();
        txt(ctx, lhs, pos.x + 34, ry - 4, '#f8fafc', 14, 'left', '700');
        txt(ctx, rhs, pos.x + 34, ry + 18, col || '#4ade80', 14, 'left', '800');
        ctx.restore();
        ry += 72;
      }}
      ctx.restore();
      txt(ctx, dd.footer || 'Rightmost = 1s | Next = 60s | Next = 3600s', cx, y0 + 572, '#fde047', 13, 'center', '800');
    }}
    else if (d === 'mayan_stele') {{
      const pos = draw3DCard(ctx, x0 + 28, y0 + 48, w - 56, 480, '#10b981', p, tLocal * 0.9);
      ctx.save(); ctx.globalAlpha = p;
      txt(ctx, 'Mayan Vertical Place Value', cx, pos.y + 30, '#4ade80', 16, 'center', '800');
      const tiers = dd.tiers || [
        ['360s', 4, '#fbbf24'],
        ['20s', 11, '#38bdf8'],
        ['1s', 0, '#4ade80'],
      ];
      let ty = pos.y + 85;
      for (let i = 0; i < tiers.length; i++) {{
        const [place, val, col] = tiers[i];
        rRect(ctx, pos.x + 28, ty, w - 112, 95, 10);
        ctx.fillStyle = 'rgba(15,23,42,0.8)'; ctx.fill();
        ctx.strokeStyle = col; ctx.lineWidth = 1.4; ctx.stroke();
        txt(ctx, place, pos.x + 56, ty + 47, col, 16, 'left', '800');
        txt(ctx, '= ' + val, pos.x + w - 110, ty + 47, '#f8fafc', 18, 'right', '800');

        // Draw dots, bars, or shell
        const sx = cx + 10;
        if (val === 0) {{
          drawMayanShell(ctx, sx, ty + 48, 22, '#4ade80');
        }} else {{
          const bars = Math.floor(val / 5);
          const dots = val % 5;
          const dotY = ty + 32 - bars * 6;
          for (let dIdx = 0; dIdx < dots; dIdx++) {{
            ctx.fillStyle = col;
            ctx.beginPath(); ctx.arc(sx - (dots - 1) * 11 + dIdx * 22, dotY, 6, 0, Math.PI * 2); ctx.fill();
          }}
          for (let bIdx = 0; bIdx < bars; bIdx++) {{
            ctx.fillStyle = col;
            rRect(ctx, sx - 38, ty + 48 + bIdx * 14, 76, 7, 3); ctx.fill();
          }}
        }}
        ty += 116;
      }}
      ctx.restore();
      txt(ctx, dd.footer || 'Dot = 1 | Bar = 5 | Seashell = 0', cx, y0 + 572, '#fde047', 14, 'center', '800');
    }}
    else if (d === 'chinese_rods') {{
      const pos = draw3DCard(ctx, x0 + 20, y0 + 48, w - 40, 480, '#fb7185', p, tLocal * 0.9);
      ctx.save(); ctx.globalAlpha = p;
      txt(ctx, 'Chinese Rod Numerals (Zongs & Hengs)', cx, pos.y + 30, '#fb7185', 16, 'center', '800');
      const places = dd.places || [
        ['10³ (Heng)', 2, true, '#38bdf8'],
        ['10² (Zong)', 6, false, '#fbbf24'],
        ['10¹ (Heng)', 3, true, '#a855f7'],
        ['1 (Zong)', 4, false, '#4ade80'],
      ];
      let px = pos.x + 20;
      const cw = (w - 80 - 24) / Math.max(1, places.length);
      for (let i = 0; i < places.length; i++) {{
        const [lbl, dig, isHeng, col] = places[i];
        rRect(ctx, px, pos.y + 70, cw, 220, 10);
        ctx.fillStyle = 'rgba(15,23,42,0.85)'; ctx.fill();
        ctx.strokeStyle = col; ctx.lineWidth = 1.4; ctx.stroke();
        txt(ctx, lbl, px + cw / 2, pos.y + 96, col, 12, 'center', '800');
        txt(ctx, String(dig), px + cw / 2, pos.y + 258, '#f8fafc', 18, 'center', '800');

        const rx = px + cw / 2, ry = pos.y + 175;
        ctx.strokeStyle = col; ctx.lineWidth = 3.2; ctx.lineCap = 'round';
        const has5 = dig >= 5;
        const rem = has5 ? dig - 5 : dig;
        if (!isHeng) {{ // Zong (vertical)
          if (has5) {{
            ctx.beginPath(); ctx.moveTo(rx - 22, ry - 26); ctx.lineTo(rx + 22, ry - 26); ctx.stroke();
          }}
          for (let k = 0; k < rem; k++) {{
            const ox = rx - (rem - 1) * 5 + k * 10;
            ctx.beginPath(); ctx.moveTo(ox, ry - 16); ctx.lineTo(ox, ry + 24); ctx.stroke();
          }}
        }} else {{ // Heng (horizontal)
          if (has5) {{
            ctx.beginPath(); ctx.moveTo(rx, ry - 26); ctx.lineTo(rx, ry - 6); ctx.stroke();
          }}
          for (let k = 0; k < rem; k++) {{
            const oy = ry - 2 + k * 10;
            ctx.beginPath(); ctx.moveTo(rx - 20, oy); ctx.lineTo(rx + 20, oy); ctx.stroke();
          }}
        }}
        px += cw + 8;
      }}
      txt(ctx, dd.footer || 'Alternating orientation prevents place ambiguity!', cx, pos.y + 350, '#fde047', 14, 'center', '800');
      ctx.restore();
    }}
    else if (d === 'hindu_place_value') {{
      const pos = draw3DCard(ctx, x0 + 20, y0 + 48, w - 40, 480, '#4ade80', p, tLocal * 0.9);
      ctx.save(); ctx.globalAlpha = p;
      txt(ctx, dd.headline || 'Hindu Positional System (Base 10)', cx, pos.y + 32, '#4ade80', 16, 'center', '800');
      const rows = dd.items || [];
      let ry = pos.y + 84;
      for (let i = 0; i < rows.length; i++) {{
        const [lhs, rhs, col] = rows[i];
        const ip = easeOut(clamp((tLocal - 0.2 - i * 0.22) / 0.5, 0, 1));
        ctx.save(); ctx.globalAlpha = ip;
        rRect(ctx, pos.x + 20, ry - 18, w - 80, 68, 10);
        ctx.fillStyle = 'rgba(15,23,42,0.85)'; ctx.fill();
        ctx.strokeStyle = col || '#38bdf8'; ctx.lineWidth = 1.4; ctx.stroke();
        txt(ctx, lhs, pos.x + 36, ry + 2, col || '#38bdf8', 15, 'left', '800');
        txt(ctx, rhs, pos.x + 36, ry + 28, '#f8fafc', 14, 'left', '600');
        ctx.restore();
        ry += 82;
      }}
      ctx.restore();
      txt(ctx, dd.footer || 'Zero (0) = Placeholder + Full Arithmetic Number!', cx, y0 + 572, '#fde047', 14, 'center', '800');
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
    txt(ctx, 'CLASS 8 MATHS • CH 3 (PART ' + PART_NUM + '): ' + PART_TITLE, 24, 23, '#cbd5e1', 14, 'left', '800');

    const [pStroke, pFill, pTxt] = pillStyle(sl.mode || 'CONCEPT');
    rRect(ctx, 1020, 8, 110, 30, 7);
    ctx.fillStyle = pFill; ctx.fill();
    ctx.strokeStyle = pStroke; ctx.lineWidth = 1.5; ctx.stroke();
    txt(ctx, sl.mode || 'CONCEPT', 1075, 23, pTxt, 12, 'center', '800');

    rRect(ctx, 1138, 8, 122, 30, 7);
    ctx.fillStyle = 'rgba(15,23,42,0.9)'; ctx.fill();
    ctx.strokeStyle = 'rgba(148,163,184,0.35)'; ctx.lineWidth = 1.2; ctx.stroke();
    txt(ctx, sl.badge || 'CH 3', 1199, 23, '#f8fafc', 12, 'center', '700');

    // Half-screen split (every slide has custom diagram/3D card)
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

    // Title (22px Kalam #fbbf24, wrapped safely inside leftW)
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

    // Auto-fit body handwriting size from 20px down to 14px to fit y <= 684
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
