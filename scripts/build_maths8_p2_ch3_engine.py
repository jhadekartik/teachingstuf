#!/usr/bin/env python3
"""
1920x1080 (1280x720 logical, 1.5x HiDPI) 2D + 3D Chalk-Talk Engine for
Class 8 Maths (Part-II) Chapter 3: Proportional Reasoning-2.
- Pure #000000 black board, ZERO card/box borders.
- Dynamic tagW label measurement (never touches Kalam text).
- 57 unique question-specific 2D + 3D diagrams (0 template reuse).
"""

ENGINE_JS_TEMPLATE = r"""(function () {
  const W = 1280, H = 720;
  const PART_LABEL = __PART_LABEL__;
  const SLIDES = __SLIDES__;
  const TOTAL_DUR = __TOTAL_DUR__;

  function clamp(v, a, b) { return v < a ? a : (v > b ? b : v); }
  function easeOut(x) { x = clamp(x, 0, 1); return 1 - Math.pow(1 - x, 3); }

  function pillColor(mode) {
    switch ((mode || '').toUpperCase()) {
      case 'CONCEPT':  return '#10b981';
      case 'EXAMPLE':  return '#38bdf8';
      case 'EXERCISE': return '#f59e0b';
      case 'ACTIVITY': return '#a855f7';
      case 'SUMMARY':  return '#fbbf24';
      default:         return '#10b981';
    }
  }

  function wrapLines(ctx, text, maxW) {
    const words = String(text || '').split(/\s+/);
    const lines = [];
    let cur = '';
    for (const w of words) {
      if (!w) continue;
      const test = cur ? cur + ' ' + w : w;
      if (ctx.measureText(test).width <= maxW) cur = test;
      else {
        if (cur) lines.push(cur);
        cur = w;
      }
    }
    if (cur) lines.push(cur);
    return lines;
  }

  function drawTopBar(ctx, slide) {
    ctx.fillStyle = '#070b14';
    ctx.fillRect(0, 0, W, 46);
    ctx.strokeStyle = 'rgba(255,255,255,0.12)';
    ctx.lineWidth = 1;
    ctx.beginPath(); ctx.moveTo(0, 46); ctx.lineTo(W, 46); ctx.stroke();

    ctx.fillStyle = '#e2e8f0';
    ctx.font = '700 15px Inter, sans-serif';
    ctx.textAlign = 'left'; ctx.textBaseline = 'middle';
    ctx.fillText(PART_LABEL, 22, 23);

    const mode = (slide.mode || 'CONCEPT').toUpperCase();
    const col = pillColor(mode);
    ctx.font = '800 13px Inter, sans-serif';
    const mw = ctx.measureText(mode).width + 24;
    const mx = W - 22 - mw;
    ctx.fillStyle = col;
    ctx.beginPath(); ctx.roundRect(mx, 10, mw, 26, 6); ctx.fill();
    ctx.fillStyle = '#04070d';
    ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
    ctx.fillText(mode, mx + mw / 2, 23);

    if (slide.section) {
      ctx.font = '600 13px Inter, sans-serif';
      const isStar = slide.section.includes('★') || (slide.title && slide.title.includes('★'));
      ctx.fillStyle = isStar ? '#fbbf24' : '#94a3b8';
      ctx.textAlign = 'right';
      ctx.fillText(slide.section, mx - 14, 23);
    }
  }

  function drawWatermarks(ctx) {
    ctx.save();
    ctx.fillStyle = 'rgba(255,255,255,0.04)';
    ctx.font = '800 64px Inter, sans-serif';
    ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
    ctx.fillText('jhadekartik', W / 2, H / 2);

    ctx.fillStyle = 'rgba(255,255,255,0.20)';
    ctx.font = '600 13px Inter, sans-serif';
    ctx.textAlign = 'right'; ctx.textBaseline = 'bottom';
    ctx.fillText('jhadekartik', W - 18, H - 12);
    ctx.restore();
  }

  // ---- 3D & 2D PRIMITIVES (PURE #000000 BLACKBOARD) ----
  function box3D(ctx, x, y, w, h, d, cFront, cTop, cSide, strokeCol) {
    ctx.save();
    const dx = d * 0.65, dy = -d * 0.5;
    ctx.fillStyle = cFront;
    ctx.fillRect(x, y, w, h);
    ctx.fillStyle = cTop;
    ctx.beginPath();
    ctx.moveTo(x, y); ctx.lineTo(x + dx, y + dy);
    ctx.lineTo(x + w + dx, y + dy); ctx.lineTo(x + w, y);
    ctx.closePath(); ctx.fill();
    ctx.fillStyle = cSide;
    ctx.beginPath();
    ctx.moveTo(x + w, y); ctx.lineTo(x + w + dx, y + dy);
    ctx.lineTo(x + w + dx, y + h + dy); ctx.lineTo(x + w, y + h);
    ctx.closePath(); ctx.fill();
    if (strokeCol) {
      ctx.strokeStyle = strokeCol; ctx.lineWidth = 1.6;
      ctx.strokeRect(x, y, w, h);
      ctx.beginPath();
      ctx.moveTo(x, y); ctx.lineTo(x + dx, y + dy); ctx.lineTo(x + w + dx, y + dy);
      ctx.lineTo(x + w + dx, y + h + dy); ctx.lineTo(x + w, y + h);
      ctx.moveTo(x + w, y); ctx.lineTo(x + w + dx, y + dy);
      ctx.stroke();
    }
    ctx.restore();
  }

  function cyl3D(ctx, cx, yBot, r, h, fillCol, topCol, strokeCol) {
    ctx.save();
    const ry = r * 0.32;
    const yTop = yBot - h;
    ctx.fillStyle = fillCol;
    ctx.beginPath();
    ctx.moveTo(cx - r, yTop); ctx.lineTo(cx - r, yBot);
    ctx.ellipse(cx, yBot, r, ry, 0, Math.PI, 0, true);
    ctx.lineTo(cx + r, yTop);
    ctx.closePath(); ctx.fill();
    ctx.strokeStyle = strokeCol; ctx.lineWidth = 1.8; ctx.stroke();

    ctx.fillStyle = topCol;
    ctx.beginPath(); ctx.ellipse(cx, yTop, r, ry, 0, 0, Math.PI * 2); ctx.fill();
    ctx.stroke();
    ctx.restore();
  }

  function pieChart(ctx, cx, cy, R, slices, prog, isDonut) {
    ctx.save();
    let ang = -Math.PI / 2;
    const total = slices.reduce((s, x) => s + x.v, 0) || 1;
    const sweepTotal = Math.PI * 2 * easeOut(prog);
    let used = 0;
    slices.forEach((sl) => {
      const full = (sl.v / total) * Math.PI * 2;
      const drawA = Math.min(full, Math.max(0, sweepTotal - used));
      if (drawA > 0.005) {
        ctx.fillStyle = sl.c;
        ctx.beginPath(); ctx.moveTo(cx, cy);
        ctx.arc(cx, cy, R, ang, ang + drawA);
        ctx.closePath(); ctx.fill();
        ctx.strokeStyle = '#000000'; ctx.lineWidth = 2.2; ctx.stroke();
        if (drawA > 0.28 && sl.lbl) {
          const mid = ang + drawA / 2;
          const lr = isDonut ? R * 0.72 : R * 0.62;
          ctx.fillStyle = '#ffffff'; ctx.font = '800 13px Inter, sans-serif';
          ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
          ctx.fillText(sl.lbl, cx + Math.cos(mid) * lr, cy + Math.sin(mid) * lr);
        }
      }
      ang += full;
      used += full;
    });
    if (isDonut) {
      ctx.fillStyle = '#000000';
      ctx.beginPath(); ctx.arc(cx, cy, R * 0.42, 0, Math.PI * 2); ctx.fill();
    }
    ctx.restore();
  }

  function drawLabel(ctx, txt, x, y, col, sz, align) {
    ctx.save();
    ctx.fillStyle = col || '#f8fafc';
    ctx.font = `800 ${sz || 16}px Inter, sans-serif`;
    ctx.textAlign = align || 'center'; ctx.textBaseline = 'middle';
    ctx.fillText(txt, x, y);
    ctx.restore();
  }

  function drawTable(ctx, rx, ry, rw, headers, rowsData, prog, footerTxt) {
    const p = easeOut(prog);
    const cols = headers.length;
    const cw = Math.min(100, (rw - 40) / cols);
    const x0 = rx + (rw - cw * cols) / 2;
    const y0 = ry + 135;
    const rh = 48;
    // Header
    for (let c = 0; c < cols; c++) {
      box3D(ctx, x0 + c * cw, y0, cw - 4, rh, 6, 'rgba(56,189,248,0.28)', '#0369a1', '#0c4a6e', '#38bdf8');
      drawLabel(ctx, headers[c], x0 + c * cw + (cw - 4) / 2, y0 + rh / 2, '#f8fafc', 15);
    }
    rowsData.forEach((row, r) => {
      const sp = clamp(p * 1.4 - r * 0.15, 0, 1);
      if (sp <= 0) return;
      const y = y0 + (r + 1) * (rh + 8);
      row.forEach((cell, c) => {
        const bad = String(cell).includes('≠') || String(cell) === '?';
        const fc = bad ? 'rgba(239,68,68,0.28)' : 'rgba(16,185,129,0.22)';
        const sc = bad ? '#f87171' : '#34d399';
        box3D(ctx, x0 + c * cw, y, (cw - 4) * sp, rh, 6, fc, '#0f172a', '#020617', sc);
        if (sp > 0.5) drawLabel(ctx, String(cell), x0 + c * cw + (cw - 4) / 2, y + rh / 2, '#ffffff', 15);
      });
    });
    if (footerTxt && p > 0.6) {
      drawLabel(ctx, footerTxt, rx + rw / 2, y0 + (rowsData.length + 1) * (rh + 14) + 24, '#fde047', 17);
    }
  }

  function drawCompareBars(ctx, rx, ry, rw, bars, titleTxt, subTxt, prog) {
    const p = easeOut(prog);
    const maxV = Math.max(...bars.map(b => b.v), 1);
    const bw = Math.min(72, (rw - 90) / bars.length - 16);
    const gap = 18;
    const totalW = bars.length * bw + (bars.length - 1) * gap;
    const x0 = rx + (rw - totalW) / 2;
    const yBase = ry + 410;
    bars.forEach((b, i) => {
      const sp = clamp(p * 1.3 - i * 0.1, 0, 1);
      const bh = Math.max(24, (b.v / maxV) * 230 * sp);
      box3D(ctx, x0 + i * (bw + gap), yBase - bh, bw, bh, 12, b.c + '66', b.c, '#0f172a', b.c);
      if (sp > 0.4) {
        drawLabel(ctx, b.valLbl || String(b.v), x0 + i * (bw + gap) + bw / 2, yBase - bh - 22, '#fde047', 15);
        drawLabel(ctx, b.lbl, x0 + i * (bw + gap) + bw / 2, yBase + 22, '#f8fafc', 13);
      }
    });
    if (titleTxt) drawLabel(ctx, titleTxt, rx + rw / 2, ry + 86, '#38bdf8', 18);
    if (subTxt) drawLabel(ctx, subTxt, rx + rw / 2, ry + 478, '#4ade80', 17);
  }

  function drawInverseCurve(ctx, rx, ry, rw, pts, eqTxt, prog) {
    const p = easeOut(prog);
    const x0 = rx + 65, y0 = ry + 410, gw = rw - 110, gh = 260;
    ctx.strokeStyle = '#94a3b8'; ctx.lineWidth = 2;
    ctx.beginPath(); ctx.moveTo(x0, y0 - gh); ctx.lineTo(x0, y0); ctx.lineTo(x0 + gw, y0); ctx.stroke();
    const maxX = Math.max(...pts.map(t => t[0]), 1);
    const maxY = Math.max(...pts.map(t => t[1]), 1);
    ctx.strokeStyle = '#38bdf8'; ctx.lineWidth = 3;
    ctx.beginPath();
    pts.forEach((pt, i) => {
      const px = x0 + (pt[0] / maxX) * (gw - 25);
      const py = y0 - (pt[1] / maxY) * (gh - 25);
      if (i === 0) ctx.moveTo(px, py);
      else if (i / pts.length <= p) ctx.lineTo(px, py);
    });
    ctx.stroke();
    pts.forEach((pt, i) => {
      if (i / pts.length > p) return;
      const px = x0 + (pt[0] / maxX) * (gw - 25);
      const py = y0 - (pt[1] / maxY) * (gh - 25);
      ctx.fillStyle = '#fbbf24';
      ctx.beginPath(); ctx.arc(px, py, 6, 0, Math.PI * 2); ctx.fill();
      drawLabel(ctx, `(${pt[0]}, ${pt[1]})`, px + 8, py - 16, '#f8fafc', 12);
    });
    drawLabel(ctx, eqTxt, rx + rw / 2, ry + 475, '#4ade80', 18);
  }

  // ---- 57 QUESTION-SPECIFIC DIAGRAM RENDERER ----
  function drawDiagram(ctx, slide, t) {
    const d = slide.diag;
    if (!d) return;
    const rx = 742, ry = 60, rw = 514, rh = 635;
    const cx = rx + rw / 2, cy = ry + rh / 2 - 20;
    ctx.strokeStyle = 'rgba(255,255,255,0.16)';
    ctx.setLineDash([6, 6]); ctx.lineWidth = 1.5;
    ctx.beginPath(); ctx.moveTo(724, 60); ctx.lineTo(724, H - 28); ctx.stroke();
    ctx.setLineDash([]);

    const dur = Math.max(1.5, (slide.t1 - slide.t0) * 0.55);
    const prog = clamp((t - slide.t0) / dur, 0, 1);
    const p = easeOut(prog);

    switch (d.type) {
      // --- PART 1 ---
      case 'ch3_idli_bowls': {
        cyl3D(ctx, cx - 115, cy + 40, 72, 60 * p, 'rgba(56,189,248,0.35)', '#38bdf8', '#7dd3fc');
        cyl3D(ctx, cx + 115, cy + 40, 58, 48 * p, 'rgba(16,185,129,0.35)', '#10b981', '#34d399');
        drawLabel(ctx, 'Viswanath: 6 : 3', cx - 115, cy + 75, '#7dd3fc', 16);
        drawLabel(ctx, 'Puneet: 4 : 2', cx + 115, cy + 75, '#34d399', 16);
        if (p > 0.4) {
          ctx.strokeStyle = '#fbbf24'; ctx.lineWidth = 2.5;
          ctx.beginPath(); ctx.arc(cx, cy - 35, 115, Math.PI, 0); ctx.stroke();
          ctx.beginPath(); ctx.arc(cx, cy + 125, 90, 0, Math.PI); ctx.stroke();
          drawLabel(ctx, '6 × 2 = 12', cx, cy - 165, '#fde047', 17);
          drawLabel(ctx, '3 × 4 = 12', cx, cy + 230, '#fde047', 17);
        }
        break;
      }
      case 'ch3_rf_map_zoom': {
        box3D(ctx, cx - 140, cy - 110, 280 * p, 190, 10, 'rgba(30,58,138,0.45)', '#1d4ed8', '#172554', '#60a5fa');
        ctx.strokeStyle = '#fbbf24'; ctx.lineWidth = 3;
        ctx.beginPath(); ctx.moveTo(cx - 80, cy - 30); ctx.lineTo(cx + 80 * p, cy - 30); ctx.stroke();
        drawLabel(ctx, '1 cm on Map', cx, cy - 52, '#fde047', 15);
        drawLabel(ctx, 'RF = 1 : 60,00,000', cx + 15, cy + 50, '#34d399', 16);
        drawLabel(ctx, '1 cm = 60,00,000 cm (Straight Line!)', cx, cy + 135, '#f8fafc', 16);
        break;
      }
      case 'ch3_unit_km_scale': {
        const steps = ['60,00,000 cm', '÷ 100  →  60,000 m', '÷ 1,000  →  60 km'];
        steps.forEach((st, i) => {
          const sp = clamp(p * 1.4 - i * 0.25, 0, 1);
          if (sp <= 0) return;
          box3D(ctx, rx + 70, ry + 130 + i * 115, 360 * sp, 66, 12, 'rgba(16,185,129,0.25)', '#059669', '#064e3b', '#34d399');
          if (sp > 0.4) drawLabel(ctx, st, cx, ry + 163 + i * 115, '#ffffff', 18);
        });
        break;
      }
      case 'ch3_south_india_map': {
        // Stylized South India Coastline + BLR, CHE, MNG
        ctx.strokeStyle = '#38bdf8'; ctx.lineWidth = 2.5;
        ctx.beginPath();
        ctx.moveTo(cx - 120, cy - 140); ctx.lineTo(cx - 80, cy + 120);
        ctx.lineTo(cx - 10, cy + 160); ctx.lineTo(cx + 90, cy + 20);
        ctx.lineTo(cx + 120, cy - 140); ctx.stroke();
        const mng = [cx - 100, cy - 15], blr = [cx - 10, cy - 25], che = [cx + 95, cy - 35];
        ctx.strokeStyle = '#fbbf24'; ctx.lineWidth = 3;
        ctx.beginPath(); ctx.moveTo(blr[0], blr[1]); ctx.lineTo(che[0], che[1]); ctx.stroke();
        ctx.strokeStyle = '#a855f7'; ctx.setLineDash([5, 5]);
        ctx.beginPath(); ctx.moveTo(mng[0], mng[1]); ctx.lineTo(che[0], che[1]); ctx.stroke();
        ctx.setLineDash([]);
        [mng, blr, che].forEach(pt => { ctx.fillStyle = '#ef4444'; ctx.beginPath(); ctx.arc(pt[0], pt[1], 6, 0, Math.PI * 2); ctx.fill(); });
        drawLabel(ctx, 'Mangaluru', mng[0] - 10, mng[1] + 22, '#e9d5ff', 13);
        drawLabel(ctx, 'Bengaluru', blr[0], blr[1] + 22, '#fde047', 13);
        drawLabel(ctx, 'Chennai', che[0] + 10, che[1] + 22, '#7dd3fc', 13);
        drawLabel(ctx, 'BLR–CHE ≈ 290 km | MNG–CHE ≈ 580 km', cx, cy + 200, '#4ade80', 15);
        break;
      }
      case 'ch3_classroom_1_50': {
        box3D(ctx, cx - 150, cy - 110, 300 * p, 220, 10, 'rgba(30,41,59,0.5)', '#334155', '#0f172a', '#94a3b8');
        box3D(ctx, cx - 80, cy - 95, 160, 22, 6, '#10b981', '#34d399', '#065f46'); // Board
        box3D(ctx, cx + 60, cy - 55, 65, 36, 6, '#f59e0b', '#fbbf24', '#92400e'); // Teacher Desk
        drawLabel(ctx, 'Blackboard', cx, cy - 84, '#000000', 12);
        drawLabel(ctx, 'Desk', cx + 92, cy - 37, '#000000', 12);
        drawLabel(ctx, 'Scale 1 : 50  (8m × 6m → 16cm × 12cm)', cx, cy + 150, '#fde047', 15);
        break;
      }
      case 'ch3_spice_spoons': {
        drawCompareBars(ctx, rx, ry, rw, [
          { lbl: 'Coriander', v: 8, valLbl: '8 → 4', c: '#fbbf24' },
          { lbl: 'Chillies', v: 4, valLbl: '4 → 2', c: '#ef4444' },
          { lbl: 'Toor Dal', v: 2, valLbl: '2 → 1', c: '#38bdf8' },
          { lbl: 'Methi', v: 1, valLbl: '1 → 0.5', c: '#10b981' },
        ], 'Viswanath (8:4:2:1) ÷ 2 = Puneet (4:2:1:0.5)', 'Every term scaled by × 1/2!', prog);
        break;
      }
      case 'ch3_purple_beakers': {
        cyl3D(ctx, cx - 125, cy + 55, 34, 65 * p, 'rgba(239,68,68,0.6)', '#f87171', '#fca5a5');
        cyl3D(ctx, cx, cy + 55, 34, 95 * p, 'rgba(56,189,248,0.6)', '#38bdf8', '#7dd3fc');
        cyl3D(ctx, cx + 125, cy + 55, 34, 155 * p, 'rgba(248,250,252,0.6)', '#ffffff', '#cbd5e1');
        drawLabel(ctx, 'Red: 4 L', cx - 125, cy + 88, '#fca5a5', 15);
        drawLabel(ctx, 'Blue: 6 L', cx, cy + 88, '#7dd3fc', 15);
        drawLabel(ctx, 'White: 10 L', cx + 125, cy + 88, '#ffffff', 15);
        drawLabel(ctx, 'Total Purple Paint = 20 Litres', cx, cy + 140, '#e9d5ff', 18);
        break;
      }
      case 'ch3_concrete_bags': {
        drawCompareBars(ctx, rx, ry, rw, [
          { lbl: 'Cement', v: 3, valLbl: '3 bags', c: '#94a3b8' },
          { lbl: 'Sand', v: 4.5, valLbl: '4.5 bags', c: '#fbbf24' },
          { lbl: 'Gravel', v: 9, valLbl: '9 bags', c: '#38bdf8' },
        ], 'Concrete Ratio 1 : 1.5 : 3 (× 3)', 'Total Concrete = 16.5 bags', prog);
        break;
      }
      case 'ch3_lcm_fraction_bars': {
        drawCompareBars(ctx, rx, ry, rw, [
          { lbl: 'A (1/3×12=4)', v: 4, valLbl: '₹1,656', c: '#38bdf8' },
          { lbl: 'B (1/4×12=3)', v: 3, valLbl: '₹1,242', c: '#a855f7' },
          { lbl: 'C (1/6×12=2)', v: 2, valLbl: '₹828', c: '#10b981' },
        ], 'LCM(3, 4, 6) = 12  →  4 : 3 : 2', 'Total = ₹3,726', prog);
        break;
      }

      // --- PART 2 ---
      case 'ch3_divide_whole_blocks': {
        box3D(ctx, cx - 160, cy - 40, 210 * p, 70, 14, 'rgba(56,189,248,0.45)', '#38bdf8', '#0369a1', '#7dd3fc');
        box3D(ctx, cx + 60, cy - 40, 105 * p, 70, 14, 'rgba(168,85,247,0.45)', '#a855f7', '#6b21a8', '#e9d5ff');
        drawLabel(ctx, '2 parts = 8', cx - 55, cy + 65, '#7dd3fc', 16);
        drawLabel(ctx, '1 part = 4', cx + 112, cy + 65, '#e9d5ff', 16);
        drawLabel(ctx, '12 split in 2 : 1  →  8 : 4', cx, cy - 95, '#fde047', 18);
        break;
      }
      case 'ch3_concrete_110_heap': {
        drawCompareBars(ctx, rx, ry, rw, [
          { lbl: 'Cement (1)', v: 20, c: '#94a3b8' },
          { lbl: 'Sand (1.5)', v: 30, c: '#f59e0b' },
          { lbl: 'Gravel (3)', v: 60, c: '#38bdf8' },
        ], '110 Units ÷ 5.5 = 20 Batches', '20 + 30 + 60 = 110 Units', prog);
        break;
      }
      case 'ch3_paint_50ml_cylinder': {
        cyl3D(ctx, cx, cy + 95, 65, 220, 'rgba(15,23,42,0.4)', '#1e293b', '#94a3b8');
        cyl3D(ctx, cx, cy + 95, 62, 44 * p, 'rgba(239,68,68,0.7)', '#f87171', '#fca5a5');
        cyl3D(ctx, cx, cy + 51, 62, 66 * p, 'rgba(56,189,248,0.7)', '#38bdf8', '#7dd3fc');
        cyl3D(ctx, cx, cy - 15, 62, 110 * p, 'rgba(248,250,252,0.75)', '#ffffff', '#e2e8f0');
        drawLabel(ctx, '10 ml Red', cx + 125, cy + 75, '#fca5a5', 14);
        drawLabel(ctx, '15 ml Blue', cx + 125, cy + 20, '#7dd3fc', 14);
        drawLabel(ctx, '25 ml White', cx + 125, cy - 65, '#ffffff', 14);
        drawLabel(ctx, 'Total = 50 ml Purple', cx, cy + 145, '#e9d5ff', 17);
        break;
      }
      case 'ch3_triangle_20_60_100': {
        const A = [cx - 160, cy + 75], B = [cx + 150, cy + 75], C = [cx + 60, cy - 95];
        ctx.fillStyle = 'rgba(56,189,248,0.22)'; ctx.strokeStyle = '#38bdf8'; ctx.lineWidth = 3;
        ctx.beginPath(); ctx.moveTo(A[0], A[1]); ctx.lineTo(B[0], B[1]); ctx.lineTo(C[0], C[1]); ctx.closePath(); ctx.fill(); ctx.stroke();
        drawLabel(ctx, '20°', A[0] + 45, A[1] - 18, '#fde047', 16);
        drawLabel(ctx, '60°', B[0] - 40, B[1] - 24, '#fde047', 16);
        drawLabel(ctx, '100°', C[0] - 5, C[1] + 35, '#fde047', 16);
        drawLabel(ctx, '20° + 60° + 100° = 180°', cx, cy + 135, '#4ade80', 18);
        break;
      }
      case 'ch3_cricket_timeline_150': {
        drawCompareBars(ctx, rx, ry, rw, [
          { lbl: 'Warm-up', v: 30, valLbl: '30m', c: '#38bdf8' },
          { lbl: 'Batting', v: 40, valLbl: '40m', c: '#10b981' },
          { lbl: 'Bowling', v: 30, valLbl: '30m', c: '#f59e0b' },
          { lbl: 'Fielding', v: 50, valLbl: '50m', c: '#a855f7' },
        ], '150 Min Session (Ratio 3:4:3:5)', '30 + 40 + 30 + 50 = 150 min', prog);
        break;
      }
      case 'ch3_library_bookshelves': {
        drawCompareBars(ctx, rx, ry, rw, [
          { lbl: 'Odiya (3)', v: 288, c: '#f59e0b' },
          { lbl: 'Hindi (2)', v: 192, c: '#38bdf8' },
          { lbl: 'English (1)', v: 96, c: '#10b981' },
        ], '1 Part = 288 ÷ 3 = 96 Books', 'Hindi = 192 | English = 96', prog);
        break;
      }
      case 'ch3_coin_stacks_100': {
        drawCompareBars(ctx, rx, ry, rw, [
          { lbl: '₹10 (×40)', v: 400, valLbl: '₹400', c: '#fbbf24' },
          { lbl: '₹5 (×30)', v: 150, valLbl: '₹150', c: '#38bdf8' },
          { lbl: '₹2 (×20)', v: 40, valLbl: '₹40', c: '#a855f7' },
          { lbl: '₹1 (×10)', v: 10, valLbl: '₹10', c: '#10b981' },
        ], '100 Coins -> Counts 40, 30, 20, 10', 'Total Value = ₹600', prog);
        break;
      }
      case 'ch3_similar_345_zoom': {
        ctx.strokeStyle = '#38bdf8'; ctx.lineWidth = 2.5;
        ctx.beginPath(); ctx.moveTo(cx - 165, cy + 60); ctx.lineTo(cx - 85, cy + 60); ctx.lineTo(cx - 165, cy); ctx.closePath(); ctx.stroke();
        ctx.strokeStyle = '#10b981'; ctx.lineWidth = 3;
        ctx.beginPath(); ctx.moveTo(cx + 10, cy + 80); ctx.lineTo(cx + 170, cy + 80); ctx.lineTo(cx + 10, cy - 40); ctx.closePath(); ctx.stroke();
        drawLabel(ctx, '3-4-5', cx - 125, cy + 90, '#7dd3fc', 15);
        drawLabel(ctx, '6-8-10', cx + 90, cy + 105, '#34d399', 15);
        drawLabel(ctx, 'SIMILAR (Same Ratio), NOT Congruent!', cx, cy + 150, '#f87171', 16);
        break;
      }
      case 'ch3_triangle_135_collapse': {
        ctx.strokeStyle = '#fbbf24'; ctx.lineWidth = 4;
        ctx.beginPath(); ctx.moveTo(cx - 160, cy + 30); ctx.lineTo(cx + 160, cy + 30); ctx.stroke(); // 5k
        ctx.strokeStyle = '#ef4444';
        ctx.beginPath(); ctx.moveTo(cx - 160, cy + 30); ctx.lineTo(cx - 95, cy - 5); ctx.stroke(); // 1k
        ctx.beginPath(); ctx.moveTo(cx + 160, cy + 30); ctx.lineTo(cx - 30, cy - 5); ctx.stroke(); // 3k
        drawLabel(ctx, '1k', cx - 135, cy - 15, '#f87171', 15);
        drawLabel(ctx, '3k', cx + 70, cy - 15, '#f87171', 15);
        drawLabel(ctx, '5k (Base)', cx, cy + 55, '#fde047', 15);
        drawLabel(ctx, 'GAP!  1k + 3k = 4k < 5k (Cannot Close!)', cx, cy + 120, '#f87171', 16);
        break;
      }
      case 'ch3_purse_420_balance': {
        drawCompareBars(ctx, rx, ry, rw, [
          { lbl: '₹1 (5x=210)', v: 210, valLbl: '₹210', c: '#fbbf24' },
          { lbl: '50p (6x=252)', v: 126, valLbl: '₹126', c: '#38bdf8' },
          { lbl: '25p (8x=336)', v: 84, valLbl: '₹84', c: '#10b981' },
        ], '5x(1) + 6x(0.5) + 8x(0.25) = 10x = ₹420', 'x = 42  ⇒  210, 252, 336 Coins', prog);
        break;
      }

      // --- PART 3 ---
      case 'ch3_pie_concept_360': {
        pieChart(ctx, cx, cy - 15, 135, [
          { v: 120, c: '#10b981', lbl: '120°' },
          { v: 90, c: '#38bdf8', lbl: '90°' },
          { v: 90, c: '#f59e0b', lbl: '90°' },
          { v: 60, c: '#a855f7', lbl: '60°' },
        ], p, false);
        drawLabel(ctx, 'θ = (Value ÷ Total) × 360°  |  Sum = 360°', cx, cy + 165, '#fde047', 16);
        break;
      }
      case 'ch3_grades_40_pie': {
        pieChart(ctx, cx, cy - 15, 140, [
          { v: 108, c: '#10b981', lbl: 'A 108°' },
          { v: 90, c: '#f59e0b', lbl: 'B 90°' },
          { v: 72, c: '#38bdf8', lbl: 'C 72°' },
          { v: 54, c: '#ec4899', lbl: 'D 54°' },
          { v: 36, c: '#ef4444', lbl: 'E 36°' },
        ], p, false);
        drawLabel(ctx, '40 Students -> 18° per reduced part', cx, cy + 165, '#f8fafc', 16);
        break;
      }
      case 'ch3_pie_protractor_steps': {
        const R = 135;
        ctx.strokeStyle = '#94a3b8'; ctx.lineWidth = 2.5;
        ctx.beginPath(); ctx.arc(cx, cy - 15, R, 0, Math.PI * 2); ctx.stroke();
        const rads = [0, 108, 198, 270, 324];
        const names = ['B', 'C (108°)', 'D (90°)', 'E (72°)', 'F (54°)'];
        rads.forEach((deg, i) => {
          if (i / rads.length > p) return;
          const a = (-deg * Math.PI) / 180;
          ctx.strokeStyle = i === 0 ? '#fbbf24' : '#38bdf8';
          ctx.beginPath(); ctx.moveTo(cx, cy - 15); ctx.lineTo(cx + Math.cos(a) * R, cy - 15 + Math.sin(a) * R); ctx.stroke();
          drawLabel(ctx, names[i], cx + Math.cos(a) * (R + 30), cy - 15 + Math.sin(a) * (R + 25), '#fde047', 13);
        });
        drawLabel(ctx, 'Measure anti-clockwise from AB!', cx, cy + 175, '#4ade80', 16);
        break;
      }
      case 'ch3_seasons_360_pie': {
        pieChart(ctx, cx, cy - 15, 138, [
          { v: 90, c: '#f59e0b', lbl: 'Summer 90°' },
          { v: 120, c: '#38bdf8', lbl: 'Rainy 120°' },
          { v: 150, c: '#a855f7', lbl: 'Winter 150°' },
        ], p, false);
        drawLabel(ctx, '360 People -> 1° per person!', cx, cy + 165, '#fde047', 16);
        break;
      }
      case 'ch3_tv_channels_pie': {
        pieChart(ctx, cx, cy - 15, 138, [
          { v: 50, c: '#38bdf8', lbl: 'Ent 180°' },
          { v: 25, c: '#10b981', lbl: 'Sports 90°' },
          { v: 15, c: '#f59e0b', lbl: 'News 54°' },
          { v: 10, c: '#ec4899', lbl: 'Info 36°' },
        ], p, false);
        drawLabel(ctx, '50% + 25% + 15% + 10% = 100% = 360°', cx, cy + 165, '#4ade80', 16);
        break;
      }
      case 'ch3_subjects_7slice_pie': {
        pieChart(ctx, cx, cy - 15, 138, [
          { v: 54, c: '#38bdf8', lbl: 'Lang 54°' },
          { v: 45, c: '#ec4899', lbl: 'Arts' },
          { v: 36, c: '#94a3b8', lbl: 'Voc' },
          { v: 45, c: '#f59e0b', lbl: 'Soc' },
          { v: 72, c: '#10b981', lbl: 'PE 72°' },
          { v: 63, c: '#a855f7', lbl: 'Math 63°' },
          { v: 45, c: '#ef4444', lbl: 'Sci' },
        ], p, false);
        drawLabel(ctx, 'Sample 40-Student Class Survey (9°/student)', cx, cy + 165, '#fde047', 15);
        break;
      }
      case 'ch3_reverse_pie_720': {
        pieChart(ctx, cx, cy - 15, 138, [
          { v: 120, c: '#10b981', lbl: 'Cricket 120°' },
          { v: 90, c: '#38bdf8', lbl: 'Football 90°' },
          { v: 150, c: '#334155', lbl: 'Others 150°' },
        ], p, false);
        drawLabel(ctx, 'Diff = (120°−90°)/360° × 720 = 60 Students', cx, cy + 165, '#fde047', 15);
        break;
      }

      // --- PART 4 ---
      case 'ch3_bricks_4500_pallets': {
        box3D(ctx, cx - 150, cy, 80, 60 * p, 14, '#ef4444', '#f87171', '#991b1b');
        box3D(ctx, cx + 30, cy - 60, 120, 120 * p, 18, '#ef4444', '#f87171', '#991b1b');
        drawLabel(ctx, '5 Workers -> 4,500', cx - 110, cy + 95, '#7dd3fc', 15);
        drawLabel(ctx, '20 Workers -> 18,000', cx + 90, cy + 95, '#4ade80', 15);
        drawLabel(ctx, '4× Bricks = 4× Workers (Direct)', cx, cy + 150, '#fde047', 16);
        break;
      }
      case 'ch3_lucknow_kanpur_curve': {
        drawInverseCurve(ctx, rx, ry, rw, [[5, 18], [15, 6], [30, 3], [60, 1.5]], 'Speed × Time = 90 km (xy = k)', prog);
        break;
      }
      case 'ch3_table_check_800': {
        drawTable(ctx, rx, ry, rw, ['x', '40', '80', '25', '16'], [['y', '20', '10', '32', '50'], ['x·y', '800', '800', '800', '800']], prog, 'Constant k = 800  ⇒  INVERSE YES!');
        break;
      }
      case 'ch3_table_broken_312': {
        drawTable(ctx, rx, ry, rw, ['x', '40', '80', '25', '16'], [['y', '20', '10', '12.5', '8'], ['x·y', '800', '800', '≠312.5', '≠128']], prog, 'Products differ  ⇒  NOT Inverse!');
        break;
      }
      case 'ch3_table_check_450': {
        drawTable(ctx, rx, ry, rw, ['x', '30', '90', '150', '10'], [['y', '15', '5', '3', '45'], ['x·y', '450', '450', '450', '450']], prog, 'Constant k = 450  ⇒  INVERSE YES!');
        break;
      }
      case 'ch3_table_fill_144': {
        drawTable(ctx, rx, ry, rw, ['x', '16', '12', '3', '36'], [['y', '9', '12', '48', '4'], ['x·y', '144', '144', '144', '144']], prog, 'k = 16 × 9 = 144  ⇒  12, 3, 4!');
        break;
      }
      case 'ch3_road_workers_20_10': {
        drawCompareBars(ctx, rx, ry, rw, [
          { lbl: '20 Workers', v: 4, valLbl: '4 days', c: '#38bdf8' },
          { lbl: '10 Workers', v: 8, valLbl: '8 days', c: '#10b981' },
        ], 'Workers ÷ 2  ⇒  Days × 2', '20 × 4 = 10 × 8 = 80 worker-days', prog);
        break;
      }
      case 'ch3_pumps_2_to_4_tank': {
        cyl3D(ctx, cx, cy + 50, 90, 140 * p, 'rgba(56,189,248,0.4)', '#38bdf8', '#7dd3fc');
        drawLabel(ctx, '2 Pumps: 18 hrs', cx - 105, cy - 125, '#fbbf24', 15);
        drawLabel(ctx, '4 Pumps: 9 hrs', cx + 105, cy - 125, '#4ade80', 15);
        drawLabel(ctx, '2 × 18 = 4 × 9 = 36 pump-hours', cx, cy + 125, '#f8fafc', 16);
        break;
      }
      case 'ch3_hostel_80_100_food': {
        drawCompareBars(ctx, rx, ry, rw, [
          { lbl: '80 Students', v: 15, valLbl: '15 days', c: '#38bdf8' },
          { lbl: '100 Students', v: 12, valLbl: '12 days', c: '#f59e0b' },
        ], '80 + 20 = 100 Students', '80 × 15 = 100 × 12 = 1,200', prog);
        break;
      }
      case 'ch3_ram_shyam_workbars': {
        box3D(ctx, rx + 70, ry + 145, 220 * p, 52, 10, '#38bdf8', '#7dd3fc', '#0369a1');
        box3D(ctx, rx + 70, ry + 225, 146 * p, 52, 10, '#a855f7', '#e9d5ff', '#6b21a8');
        box3D(ctx, rx + 70, ry + 315, 366 * p, 56, 10, '#10b981', '#34d399', '#065f46');
        drawLabel(ctx, 'Ram: 1 unit/hr', rx + 365, ry + 170, '#7dd3fc', 15);
        drawLabel(ctx, 'Shyam: 2/3 unit/hr', rx + 315, ry + 250, '#e9d5ff', 15);
        drawLabel(ctx, 'Together: 5/3 unit/hr  →  3/5 hr (36 min)', cx, ry + 425, '#fde047', 16);
        break;
      }

      // --- PART 5 ---
      case 'ch3_q1i_taps_tank': {
        drawCompareBars(ctx, rx, ry, rw, [{ lbl: '1 Tap', v: 60, valLbl: '60m', c: '#38bdf8' }, { lbl: '2 Taps', v: 30, valLbl: '30m', c: '#10b981' }, { lbl: '4 Taps', v: 15, valLbl: '15m', c: '#a855f7' }], 'Taps ↑  ⇒  Time ↓ (Inverse YES)', 'Taps × Time = Constant', prog);
        break;
      }
      case 'ch3_q1ii_painters_wall': {
        drawCompareBars(ctx, rx, ry, rw, [{ lbl: '2 Painters', v: 12, valLbl: '12d', c: '#f59e0b' }, { lbl: '4 Painters', v: 6, valLbl: '6d', c: '#10b981' }, { lbl: '6 Painters', v: 4, valLbl: '4d', c: '#38bdf8' }], 'Painters ↑  ⇒  Days ↓ (Inverse YES)', 'Painter-Days = Constant', prog);
        break;
      }
      case 'ch3_q1iii_car_petrol': {
        drawCompareBars(ctx, rx, ry, rw, [{ lbl: '5 L', v: 75, valLbl: '75 km', c: '#38bdf8' }, { lbl: '10 L', v: 150, valLbl: '150 km', c: '#10b981' }, { lbl: '20 L', v: 300, valLbl: '300 km', c: '#fbbf24' }], 'Petrol ↑  ⇒  Distance ↑ (DIRECT!)', 'Not Inverse Proportion', prog);
        break;
      }
      case 'ch3_q1iv_cyclist_timer': {
        drawInverseCurve(ctx, rx, ry, rw, [[10, 6], [15, 4], [20, 3], [30, 2]], 'Speed ↑  ⇒  Time ↓ (Inverse YES!)', prog);
        break;
      }
      case 'ch3_q1v_cloth_rupees': {
        drawCompareBars(ctx, rx, ry, rw, [{ lbl: '1 m', v: 80, valLbl: '₹80', c: '#ec4899' }, { lbl: '2 m', v: 160, valLbl: '₹160', c: '#a855f7' }, { lbl: '3 m', v: 240, valLbl: '₹240', c: '#38bdf8' }], 'Length ↑  ⇒  Price ↑ (DIRECT!)', 'Not Inverse Proportion', prog);
        break;
      }
      case 'ch3_q1vi_book_clock': {
        drawCompareBars(ctx, rx, ry, rw, [{ lbl: '30 pg', v: 1, valLbl: '1 h', c: '#38bdf8' }, { lbl: '60 pg', v: 2, valLbl: '2 h', c: '#10b981' }, { lbl: '90 pg', v: 3, valLbl: '3 h', c: '#f59e0b' }], 'Pages ↑  ⇒  Time ↑ (DIRECT!)', 'Not Inverse Proportion', prog);
        break;
      }
      case 'ch3_pencils_24_20': {
        drawCompareBars(ctx, rx, ry, rw, [{ lbl: '24 Pencils', v: 120, valLbl: '₹120', c: '#38bdf8' }, { lbl: '20 Pencils', v: 100, valLbl: '₹100', c: '#10b981' }], '1 Pencil = ₹5 (Direct Proportion)', '20 × ₹5 = ₹100', prog);
        break;
      }
      case 'ch3_building_tank_20_30': {
        cyl3D(ctx, cx, cy + 50, 95, 150 * p, 'rgba(16,185,129,0.35)', '#10b981', '#34d399');
        drawLabel(ctx, '20 Families: 6 days', cx - 105, cy - 135, '#7dd3fc', 15);
        drawLabel(ctx, '30 Families: 4 days', cx + 105, cy - 135, '#fde047', 15);
        drawLabel(ctx, '20 × 6 = 30 × 4 = 120 family-days', cx, cy + 130, '#4ade80', 16);
        break;
      }
      case 'ch3_sleep_8_donuts': {
        const animals = [
          { lbl: '15h', h: 15 }, { lbl: '2.5h', h: 2.5 }, { lbl: '8h', h: 8 }, { lbl: '10.5h', h: 10.5 },
          { lbl: '13h', h: 13 }, { lbl: '3.5h', h: 3.5 }, { lbl: '18h', h: 18 }, { lbl: '20h', h: 20 },
        ];
        animals.forEach((an, i) => {
          const col = i % 4, row = Math.floor(i / 4);
          const ax = rx + 82 + col * 116, ay = ry + 190 + row * 175;
          pieChart(ctx, ax, ay, 42, [{ v: an.h, c: '#fbbf24' }, { v: 24 - an.h, c: '#1e3a8a' }], p, true);
          drawLabel(ctx, an.lbl, ax, ay + 62, '#fde047', 14);
        });
        drawLabel(ctx, 'Yellow Arc = Sleep Hours out of 24h', cx, ry + 485, '#4ade80', 15);
        break;
      }
      case 'ch3_fence_painters_3_4': {
        drawCompareBars(ctx, rx, ry, rw, [{ lbl: '3 Painters', v: 4, valLbl: '4 days', c: '#38bdf8' }, { lbl: '4 Painters', v: 3, valLbl: '3 days', c: '#10b981' }], '3 + 1 = 4 Workers', '3 × 4 = 4 × 3 = 12', prog);
        break;
      }
      case 'ch3_tanks_2_vs_5_pump': {
        drawCompareBars(ctx, rx, ry, rw, [{ lbl: '2 Tanks', v: 6, valLbl: '6 hrs', c: '#38bdf8' }, { lbl: '5 Tanks', v: 15, valLbl: '15 hrs', c: '#f59e0b' }], 'Same Pump -> 3 hrs/tank (DIRECT!)', '5 × 3 = 15 Hours', prog);
        break;
      }

      // --- PART 6 ---
      case 'ch3_transport_pie_bus': {
        pieChart(ctx, cx, cy - 15, 138, [{ v: 120, c: '#10b981', lbl: 'Bus 120°' }, { v: 90, c: '#38bdf8', lbl: 'Walk 90°' }, { v: 60, c: '#f59e0b', lbl: 'Cycle' }, { v: 60, c: '#a855f7', lbl: '2-Wh' }, { v: 30, c: '#ef4444', lbl: 'Car' }], p, false);
        drawLabel(ctx, 'Largest Angle = BUS (120°)', cx, cy + 165, '#4ade80', 17);
        break;
      }
      case 'ch3_transport_pie_car_frac': {
        pieChart(ctx, cx, cy - 15, 138, [{ v: 30, c: '#ef4444', lbl: 'Car 30°' }, { v: 330, c: '#1e293b', lbl: 'Others 330°' }], p, false);
        drawLabel(ctx, 'Car Fraction = 30° / 360° = 1 / 12', cx, cy + 165, '#f87171', 17);
        break;
      }
      case 'ch3_transport_pie_total216': {
        pieChart(ctx, cx, cy - 15, 138, [{ v: 30, c: '#fbbf24', lbl: '18 (1/12)' }, { v: 330, c: '#0369a1', lbl: '198 (11/12)' }], p, false);
        drawLabel(ctx, '1/12 of N = 18  ⇒  Total N = 216', cx, cy + 165, '#fde047', 17);
        break;
      }
      case 'ch3_transport_pie_equal60': {
        pieChart(ctx, cx, cy - 15, 138, [{ v: 60, c: '#f59e0b', lbl: 'Cycle 60°' }, { v: 60, c: '#a855f7', lbl: '2-Wh 60°' }, { v: 240, c: '#1e293b', lbl: 'Others' }], p, false);
        drawLabel(ctx, 'Cycle (60°) = Two-wheeler (60°)', cx, cy + 165, '#e9d5ff', 17);
        break;
      }
      case 'ch3_chairs_25x12_grid': {
        drawCompareBars(ctx, rx, ry, rw, [{ lbl: '12/row', v: 25, valLbl: '25 rows', c: '#38bdf8' }, { lbl: '20/row', v: 15, valLbl: '15 rows', c: '#10b981' }], 'Total Chairs = 25 × 12 = 300', '300 ÷ 20 = 15 Rows', prog);
        break;
      }
      case 'ch3_school_bell_periods': {
        drawCompareBars(ctx, rx, ry, rw, [{ lbl: '8 Periods', v: 45, valLbl: '45 min', c: '#a855f7' }, { lbl: '9 Periods', v: 40, valLbl: '40 min', c: '#10b981' }], 'Total School Time = 8 × 45 = 360 min', '360 ÷ 9 = 40 Minutes', prog);
        break;
      }
      case 'ch3_dual_pump_3h_2h': {
        box3D(ctx, rx + 70, ry + 150, 120 * p, 50, 10, '#38bdf8', '#7dd3fc', '#0369a1');
        box3D(ctx, rx + 70, ry + 230, 180 * p, 50, 10, '#a855f7', '#e9d5ff', '#6b21a8');
        box3D(ctx, rx + 70, ry + 320, 300 * p, 56, 10, '#10b981', '#34d399', '#065f46');
        drawLabel(ctx, 'Small: 1/3 per hr', rx + 275, ry + 175, '#7dd3fc', 15);
        drawLabel(ctx, 'Large: 1/2 per hr', rx + 335, ry + 255, '#e9d5ff', 15);
        drawLabel(ctx, 'Together: 5/6 per hr  →  6/5 h = 1h 12m', cx, ry + 430, '#fde047', 16);
        break;
      }
      case 'ch3_toy_factory_42_49': {
        drawCompareBars(ctx, rx, ry, rw, [{ lbl: '63 Days', v: 42, valLbl: '42 mach', c: '#38bdf8' }, { lbl: '54 Days', v: 49, valLbl: '49 mach', c: '#f59e0b' }], 'Fewer Days -> More Machines', '(42 × 63) ÷ 54 = 49 Machines', prog);
        break;
      }
      case 'ch3_car_speed_60_80': {
        drawInverseCurve(ctx, rx, ry, rw, [[40, 3], [60, 2], [80, 1.5], [120, 1]], '60 × 2 = 120 km  ⇒  120 ÷ 80 = 1.5 h', prog);
        break;
      }
      case 'ch3_summary_4_pillars': {
        const pillars = [
          { t: '1. Multi-Term', s: 'a:b:c:d scales equally', c: '#38bdf8' },
          { t: '2. Divide Whole', s: 'x × term / sum', c: '#a855f7' },
          { t: '3. Direct & Pie', s: 'x₁/y₁ = x₂/y₂ | θ=(v/T)×360°', c: '#10b981' },
          { t: '4. Inverse', s: 'x₁y₁ = x₂y₂ = k', c: '#fbbf24' },
        ];
        pillars.forEach((pl, i) => {
          const sp = clamp(p * 1.4 - i * 0.16, 0, 1);
          if (sp <= 0) return;
          box3D(ctx, rx + 50, ry + 110 + i * 95, 410 * sp, 66, 10, pl.c + '28', pl.c, '#0f172a', pl.c);
          if (sp > 0.4) {
            drawLabel(ctx, pl.t, rx + 72, ry + 132 + i * 95, '#ffffff', 16, 'left');
            drawLabel(ctx, pl.s, rx + 72, ry + 158 + i * 95, '#fde047', 14, 'left');
          }
        });
        break;
      }
      default:
        drawCompareBars(ctx, rx, ry, rw, [{ lbl: 'A', v: 3, c: '#38bdf8' }, { lbl: 'B', v: 5, c: '#10b981' }], '', '', prog);
        break;
    }
  }

  function drawSlide(ctx, slide, t) {
    ctx.fillStyle = '#000000';
    ctx.fillRect(0, 0, W, H);
    drawTopBar(ctx, slide);
    drawWatermarks(ctx);

    const hasDiag = Boolean(slide.diag);
    const leftW = hasDiag ? 678 : 1220;
    const leftX = 28;
    let y = 62;

    ctx.font = '700 22px Kalam, cursive';
    ctx.fillStyle = '#fbbf24';
    ctx.textAlign = 'left'; ctx.textBaseline = 'top';
    const titleLines = wrapLines(ctx, slide.title || '', leftW);
    for (const ln of titleLines) { ctx.fillText(ln, leftX, y); y += 30; }

    const qTxt = slide.q || slide.subtitle;
    if (qTxt) {
      ctx.font = '700 16px Kalam, cursive';
      ctx.fillStyle = '#94a3b8';
      const qLines = wrapLines(ctx, qTxt, leftW);
      for (const ln of qLines) { ctx.fillText(ln, leftX, y); y += 23; }
      y += 8;
    } else {
      y += 6;
    }

    const rows = slide.rows || [];
    const availH = H - y - 24;
    let SZ = 21;
    let wrapped = [];
    while (SZ >= 15) {
      ctx.font = `700 ${SZ}px Kalam, cursive`;
      let totalH = 0;
      wrapped = [];
      for (const r of rows) {
        let tagW = 0;
        if (r.tag) {
          ctx.font = '800 12px Inter, sans-serif';
          tagW = Math.max(105, Math.ceil(ctx.measureText(r.tag).width) + 16);
          ctx.font = `700 ${SZ}px Kalam, cursive`;
        }
        const lines = wrapLines(ctx, r.text, leftW - tagW);
        wrapped.push({ r, lines, tagW });
        totalH += lines.length * (SZ + 9) + 10;
      }
      if (totalH <= availH || SZ === 15) break;
      SZ -= 1;
    }

    let ry = y;
    for (const item of wrapped) {
      const r = item.r;
      const lines = item.lines;
      const tagW = item.tagW;
      const dur = Math.max(0.45, (r.t1 - r.t0) * 0.92);
      const prog = clamp((t - r.t0) / dur, 0, 1);

      if (prog > 0 && r.tag) {
        ctx.font = '800 12px Inter, sans-serif';
        ctx.fillStyle = r.tagCol || '#38bdf8';
        ctx.textAlign = 'left'; ctx.textBaseline = 'top';
        ctx.fillText(r.tag, leftX, ry + 5);
      }

      if (prog > 0) {
        ctx.font = `700 ${SZ}px Kalam, cursive`;
        ctx.fillStyle = r.col || '#f8fafc';
        ctx.textAlign = 'left'; ctx.textBaseline = 'top';
        const totalChars = lines.join('').length;
        const visChars = Math.floor(totalChars * prog);
        let acc = 0;
        let dotX = -1, dotY = -1;
        for (let li = 0; li < lines.length; li++) {
          const ln = lines[li];
          const ly = ry + li * (SZ + 9);
          if (acc >= visChars) break;
          const take = Math.min(ln.length, visChars - acc);
          const sub = ln.slice(0, take);
          ctx.fillText(sub, leftX + tagW, ly);
          if (prog < 1 && acc + take === visChars) {
            dotX = leftX + tagW + ctx.measureText(sub).width + 4;
            dotY = ly + SZ * 0.55;
          }
          acc += ln.length;
        }
        if (dotX >= 0) {
          ctx.fillStyle = '#fbbf24';
          ctx.beginPath(); ctx.arc(dotX, dotY, 2.2, 0, Math.PI * 2); ctx.fill();
        }
      }
      ry += lines.length * (SZ + 9) + 10;
    }

    if (hasDiag) drawDiagram(ctx, slide, t);
  }

  function renderFrame(ctx, t) {
    let cur = SLIDES[0];
    for (const s of SLIDES) {
      if (t >= s.t0 && t <= s.t1) { cur = s; break; }
      if (t > s.t1) cur = s;
    }
    drawSlide(ctx, cur, t);
  }

  window.EDIT = {
    D: TOTAL_DUR,
    SPANS: [[0, TOTAL_DUR]],
    draw: renderFrame,
    score: function (sfx, d) {
      if (sfx && typeof sfx.whoosh === 'function') {
        for (const s of SLIDES) {
          if (s.t0 > 0.5) sfx.whoosh(s.t0, 0.25, 0.12);
        }
      }
    }
  };
})();
"""
