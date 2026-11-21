#!/usr/bin/env python3
"""
1920x1080 (1280x720 logical, 1.5x HiDPI) Smooth Multi-Color 2D + 3D Chalk-Talk Engine for
Class 8 Maths (Part-II) Chapter 5: Tales by Dots and Lines.
- Pure #000000 black board, ZERO card/box borders.
- Full-Screen-to-Side Concept Diagram Animation on CONCEPT & SUMMARY slides.
- 48 unique question-specific 2D + 3D diagrams (0 template reuse).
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
      else { if (cur) lines.push(cur); cur = w; }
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

  function lbl(ctx, txt, x, y, col, sz, align) {
    ctx.save();
    ctx.fillStyle = col || '#f8fafc';
    ctx.font = `700 ${sz || 14}px Inter, sans-serif`;
    ctx.textAlign = align || 'center';
    ctx.textBaseline = 'middle';
    ctx.fillText(txt, x, y);
    ctx.restore();
  }

  function smoothBox3D(ctx, x, y, w, h, d, c1, c2, strokeCol) {
    ctx.save();
    const dx = d * 0.6, dy = -d * 0.45;
    const gF = ctx.createLinearGradient(x, y, x, y + h);
    gF.addColorStop(0, c1); gF.addColorStop(1, c2);
    ctx.fillStyle = gF; ctx.fillRect(x, y, w, h);

    ctx.fillStyle = c1;
    ctx.beginPath();
    ctx.moveTo(x, y); ctx.lineTo(x + dx, y + dy);
    ctx.lineTo(x + w + dx, y + dy); ctx.lineTo(x + w, y);
    ctx.closePath(); ctx.fill();

    ctx.fillStyle = c2;
    ctx.beginPath();
    ctx.moveTo(x + w, y); ctx.lineTo(x + w + dx, y + dy);
    ctx.lineTo(x + w + dx, y + h + dy); ctx.lineTo(x + w, y + h);
    ctx.closePath(); ctx.fill();

    ctx.strokeStyle = strokeCol || 'rgba(255,255,255,0.75)';
    ctx.lineWidth = 1.4;
    ctx.strokeRect(x, y, w, h);
    ctx.restore();
  }

  function drawDot3D(ctx, x, y, r, cTop, cBot) {
    ctx.save();
    const g = ctx.createRadialGradient(x - r * 0.3, y - r * 0.3, r * 0.1, x, y, r);
    g.addColorStop(0, cTop || '#7dd3fc');
    g.addColorStop(1, cBot || '#0284c7');
    ctx.fillStyle = g;
    ctx.beginPath(); ctx.arc(x, y, r, 0, Math.PI * 2); ctx.fill();
    ctx.strokeStyle = 'rgba(255,255,255,0.45)';
    ctx.lineWidth = 1;
    ctx.stroke();
    ctx.restore();
  }

  function drawDotPlot(ctx, x0, y0, w, minV, maxV, step, dots, meanVal, colTop, colBot, p, title) {
    const scaleX = v => x0 + ((v - minV) / (maxV - minV)) * w;
    if (title) lbl(ctx, title, x0 + w / 2, y0 - 66, '#e2e8f0', 13);
    ctx.strokeStyle = '#64748b'; ctx.lineWidth = 2;
    ctx.beginPath(); ctx.moveTo(x0, y0); ctx.lineTo(x0 + w, y0); ctx.stroke();
    for (let v = minV; v <= maxV + 0.001; v += step) {
      const px = scaleX(v);
      ctx.strokeStyle = '#475569'; ctx.lineWidth = 1.2;
      ctx.beginPath(); ctx.moveTo(px, y0 - 4); ctx.lineTo(px, y0 + 5); ctx.stroke();
      lbl(ctx, Number.isInteger(v) ? String(v) : v.toFixed(1), px, y0 + 16, '#94a3b8', 11);
    }
    const counts = {};
    const visCount = Math.ceil(dots.length * clamp(p * 1.4, 0, 1));
    for (let i = 0; i < visCount; i++) {
      const v = dots[i];
      counts[v] = (counts[v] || 0) + 1;
      const px = scaleX(v);
      const py = y0 - 12 - (counts[v] - 1) * 16;
      drawDot3D(ctx, px, py, 6.5, colTop, colBot);
    }
    if (meanVal !== null && meanVal !== undefined && p > 0.35) {
      const mx = scaleX(meanVal);
      ctx.save();
      ctx.strokeStyle = '#fbbf24'; ctx.lineWidth = 2.4;
      ctx.beginPath(); ctx.moveTo(mx, y0 - 34); ctx.lineTo(mx, y0 + 4); ctx.stroke();
      ctx.fillStyle = '#fbbf24';
      ctx.beginPath(); ctx.moveTo(mx, y0 + 3); ctx.lineTo(mx - 8, y0 + 15); ctx.lineTo(mx + 8, y0 + 15); ctx.closePath(); ctx.fill();
      lbl(ctx, `Mean = ${meanVal}`, mx, y0 - 46, '#fbbf24', 12);
      ctx.restore();
    }
  }

  function drawLineChart(ctx, x0, y0, w, h, xLabels, yMin, yMax, seriesList, p, title) {
    if (title) lbl(ctx, title, x0 + w / 2, y0 - 18, '#fbbf24', 14);
    ctx.strokeStyle = 'rgba(148,163,184,0.18)'; ctx.lineWidth = 1;
    for (let k = 0; k <= 4; k++) {
      const gy = y0 + (h * k) / 4;
      ctx.beginPath(); ctx.moveTo(x0, gy); ctx.lineTo(x0 + w, gy); ctx.stroke();
      const val = yMax - ((yMax - yMin) * k) / 4;
      lbl(ctx, Number.isInteger(val) ? String(val) : val.toFixed(1), x0 - 10, gy, '#94a3b8', 11, 'right');
    }
    ctx.strokeStyle = '#94a3b8'; ctx.lineWidth = 2;
    ctx.beginPath(); ctx.moveTo(x0, y0); ctx.lineTo(x0, y0 + h); ctx.lineTo(x0 + w, y0 + h); ctx.stroke();
    const nX = xLabels.length;
    for (let i = 0; i < nX; i++) {
      const px = x0 + (i / Math.max(1, nX - 1)) * w;
      if (nX <= 8 || i % 2 === 0 || i === nX - 1) lbl(ctx, xLabels[i], px, y0 + h + 15, '#94a3b8', 10);
    }
    const drawN = clamp(p * 1.35, 0, 1);
    seriesList.forEach((s, si) => {
      const pts = s.vals.map((v, i) => ({
        x: x0 + (i / Math.max(1, nX - 1)) * w,
        y: y0 + h - ((v - yMin) / (yMax - yMin)) * h
      }));
      const maxIdx = Math.max(1, Math.floor((pts.length - 1) * drawN));
      ctx.save();
      ctx.strokeStyle = s.col; ctx.lineWidth = 3;
      ctx.beginPath();
      pts.forEach((pt, idx) => {
        if (idx > maxIdx) return;
        if (idx === 0) ctx.moveTo(pt.x, pt.y);
        else ctx.lineTo(pt.x, pt.y);
      });
      ctx.stroke();
      pts.forEach((pt, idx) => {
        if (idx > maxIdx) return;
        ctx.fillStyle = s.col;
        if (s.shape === 'sq') ctx.fillRect(pt.x - 4, pt.y - 4, 8, 8);
        else { ctx.beginPath(); ctx.arc(pt.x, pt.y, 4.5, 0, Math.PI * 2); ctx.fill(); }
      });
      lbl(ctx, s.name, x0 + 55 + si * 120, y0 + h + 38, s.col, 12);
      ctx.restore();
    });
  }

  function drawDiagram(ctx, slide, t, dockU) {
    const d = slide.diag;
    if (!d) return;
    const rx = 742, ry = 60, rw = 514, rh = 620;
    const cx = rx + rw / 2, cy = ry + rh / 2;

    if (dockU > 0.35) {
      ctx.save();
      ctx.globalAlpha = clamp((dockU - 0.35) / 0.65, 0, 1);
      ctx.strokeStyle = 'rgba(148,163,184,0.28)';
      ctx.lineWidth = 1.5;
      ctx.setLineDash([6, 6]);
      ctx.beginPath(); ctx.moveTo(724, 58); ctx.lineTo(724, H - 24); ctx.stroke();
      ctx.restore();
    }

    const p = easeOut(clamp((t - slide.t0) / 3.2, 0.08, 1));

    ctx.save();
    if (dockU < 0.999) {
      const tx = (640 - cx) * (1 - dockU);
      const ty = (380 - cy) * (1 - dockU);
      const sc = 1 + 0.38 * (1 - dockU);
      ctx.translate(cx + tx, cy + ty);
      ctx.scale(sc, sc);
      ctx.translate(-cx, -cy);
    }

    switch (d.type) {
      // ==================== PART 1 ====================
      case 'p1_seesaw_two_nums': {
        drawDotPlot(ctx, rx + 40, cy - 60, 430, 0, 10, 1, [3, 7], 5, '#7dd3fc', '#0284c7', p, 'Pair 1: {3, 7} -> Mean = 5 (Halfway)');
        drawDotPlot(ctx, rx + 40, cy + 100, 430, 6, 11, 1, [8, 9], 8.5, '#6ee7b7', '#059669', p, 'Pair 2: {8, 9} -> Mean = 8.5 (Halfway)');
        lbl(ctx, '2 units <-- [5] --> 2 units', cx, cy - 10, '#38bdf8', 13);
        break;
      }
      case 'p1_four_dotplots_3nums': {
        drawDotPlot(ctx, rx + 35, ry + 110, 440, 0, 10, 2, [6, 7, 8], 7, '#7dd3fc', '#0284c7', p, '1) {6, 7, 8}');
        drawDotPlot(ctx, rx + 35, ry + 245, 440, 0, 10, 2, [3, 6, 9], 6, '#6ee7b7', '#059669', p, '2) {3, 6, 9}');
        drawDotPlot(ctx, rx + 35, ry + 380, 440, 0, 10, 2, [2, 4, 9], 5, '#fde047', '#d97706', p, '3) {2, 4, 9}');
        drawDotPlot(ctx, rx + 35, ry + 515, 440, 3, 15, 2, [4, 11, 14], 9.67, '#f472b6', '#db2777', p, '4) {4, 11, 14}');
        break;
      }
      case 'p1_four_dotplots_4nums': {
        drawDotPlot(ctx, rx + 35, ry + 110, 440, 10, 20, 2, [11, 13, 17, 19], 15, '#fdba74', '#ea580c', p, 'A) {11, 13, 17, 19}');
        drawDotPlot(ctx, rx + 35, ry + 245, 440, 4, 16, 2, [5, 6, 15, 16], 10.5, '#fdba74', '#ea580c', p, 'B) {5, 6, 15, 16}');
        drawDotPlot(ctx, rx + 35, ry + 380, 440, 9, 17, 2, [10, 10, 11, 17], 12, '#86efac', '#16a34a', p, 'C) {10, 10, 11, 17}');
        drawDotPlot(ctx, rx + 35, ry + 515, 440, 0, 12, 2, [2, 4, 5, 11], 5.5, '#86efac', '#16a34a', p, 'D) {2, 4, 5, 11}');
        break;
      }
      case 'p1_lhs_rhs_balance': {
        drawDotPlot(ctx, rx + 40, cy - 30, 430, 9, 18, 1, [10, 10, 11, 17], 12, '#86efac', '#16a34a', p, 'Data {10, 10, 11, 17}  |  Mean = 12');
        const mx = rx + 40 + ((12 - 9) / 9) * 430;
        const x10 = rx + 40 + ((10 - 9) / 9) * 430;
        const x17 = rx + 40 + ((17 - 9) / 9) * 430;
        ctx.strokeStyle = '#38bdf8'; ctx.lineWidth = 2;
        ctx.beginPath(); ctx.moveTo(x10, cy - 95); ctx.lineTo(mx, cy - 95); ctx.stroke();
        ctx.strokeStyle = '#f43f5e';
        ctx.beginPath(); ctx.moveTo(mx, cy - 95); ctx.lineTo(x17, cy - 95); ctx.stroke();
        lbl(ctx, 'LHS = 2 + 2 + 1 = 5', (x10 + mx) / 2, cy - 112, '#38bdf8', 13);
        lbl(ctx, 'RHS = 5', (mx + x17) / 2, cy - 112, '#f43f5e', 13);
        lbl(ctx, 'LHS Distance Sum = RHS Distance Sum = 5', cx, cy + 55, '#34d399', 15);
        break;
      }
      case 'p1_uniqueness_tilt': {
        drawDotPlot(ctx, rx + 40, ry + 170, 430, 9, 18, 1, [10, 10, 11, 17], 12.5, '#fca5a5', '#dc2626', p, 'Try 12.5: LHS = 6.5  !=  RHS = 4.5 (Tilts Left!)');
        drawDotPlot(ctx, rx + 40, ry + 410, 430, 9, 18, 1, [10, 10, 11, 17], 11, '#fca5a5', '#dc2626', p, 'Try 11: LHS = 2  !=  RHS = 6 (Tilts Right!)');
        lbl(ctx, 'ONLY 12 gives LHS = RHS = 5!', cx, ry + 545, '#fbbf24', 15);
        break;
      }
      case 'p1_insert_remove_shift': {
        drawDotPlot(ctx, rx + 40, ry + 170, 430, 4, 24, 4, [5, 5, 10, 24], 11, '#fdba74', '#ea580c', p, 'Before: {5, 5, 10, 24} -> Mean = 11');
        drawDotPlot(ctx, rx + 40, ry + 390, 430, 4, 24, 4, [5, 5, 10, 17, 24], 12.2, '#6ee7b7', '#059669', p, 'Insert 17 (>11) -> Mean shifts right to 12.2!');
        lbl(ctx, 'Insert > Mean => Mean Rises | Insert < Mean => Mean Drops', cx, ry + 520, '#38bdf8', 13);
        break;
      }
      case 'p1_unchanging_mean_9': {
        drawDotPlot(ctx, rx + 40, cy - 20, 430, 2, 16, 2, [3, 5, 6, 7, 8, 8, 8, 9, 10, 11, 12, 12, 15], 9, '#fdba74', '#ea580c', p, 'Mean = 9: Add {7, 7, 13} -> LHS(2+2) = RHS(4)');
        drawDot3D(ctx, rx + 40 + ((7 - 2) / 14) * 430, cy - 72, 7, '#6ee7b7', '#059669');
        drawDot3D(ctx, rx + 40 + ((7 - 2) / 14) * 430, cy - 90, 7, '#6ee7b7', '#059669');
        drawDot3D(ctx, rx + 40 + ((13 - 2) / 14) * 430, cy - 34, 7, '#6ee7b7', '#059669');
        lbl(ctx, 'Green dots: -2, -2, +4 => Net Deviation = 0!', cx, cy + 55, '#34d399', 14);
        break;
      }

      // ==================== PART 2 ====================
      case 'p2_shift_dotplot_10': {
        drawDotPlot(ctx, rx + 35, ry + 170, 440, 0, 14, 2, [3, 4, 5, 6, 7, 7, 8, 8, 8, 10, 13], 7.18, '#c084fc', '#7e22ce', p, 'Original Data -> Mean = 7.18');
        drawDotPlot(ctx, rx + 35, ry + 390, 440, 10, 24, 2, [13, 14, 15, 16, 17, 17, 18, 18, 18, 20, 23], 17.18, '#7dd3fc', '#0284c7', p, 'Every Value +10 -> Mean = 17.18');
        lbl(ctx, 'Entire Dot Plot Slides Right by +10!', cx, ry + 510, '#fbbf24', 14);
        break;
      }
      case 'p2_scale_dotplot_2x': {
        drawDotPlot(ctx, rx + 35, ry + 170, 440, 0, 14, 2, [3, 4, 5, 6, 7, 7, 8, 8, 8, 10, 13], 7.18, '#fca5a5', '#dc2626', p, 'Original (×1) -> Mean = 7.18');
        drawDotPlot(ctx, rx + 35, ry + 390, 440, 0, 28, 4, [6, 8, 10, 12, 14, 14, 16, 16, 16, 20, 26], 14.36, '#fbbf24', '#d97706', p, 'Doubled (×2) -> Mean = 14.36');
        lbl(ctx, 'Multiply all values by k  ==>  Mean × k', cx, ry + 510, '#34d399', 14);
        break;
      }
      case 'p2_median_tinker': {
        drawDotPlot(ctx, rx + 40, ry + 170, 430, 3, 15, 2, [4, 5, 7, 8, 11, 13, 15], 8, '#7dd3fc', '#0284c7', p, '7 dots: Median = 4th dot = 8');
        drawDotPlot(ctx, rx + 40, ry + 390, 430, 3, 15, 2, [4, 5, 7, 8, 11, 11, 13, 15], 9.5, '#fde047', '#ca8a04', p, 'Insert 11 (8 dots): Avg(8, 11) = 9.5');
        lbl(ctx, 'Middle position shifts from 8 to (8+11)/2 = 9.5', cx, ry + 510, '#34d399', 14);
        break;
      }
      case 'p2_balwan_wrestler_scale': {
        const wts = [42, 40, 39, 33, 48, 38, 42, 35, 32, 43];
        wts.forEach((w, i) => {
          const bx = rx + 35 + i * 44;
          const bh = w * 5.2 * p;
          const isW = i === 9;
          smoothBox3D(ctx, bx, ry + 410 - bh, 28, bh, 8, isW ? '#fbbf24' : '#38bdf8', isW ? '#b45309' : '#0369a1');
          lbl(ctx, isW ? 'w=43' : String(w), bx + 14, ry + 430, isW ? '#fbbf24' : '#cbd5e1', 11);
        });
        lbl(ctx, '10 Wrestlers | Mean = 39.2 kg -> Missing w = 43 kg', cx, ry + 110, '#fbbf24', 14);
        break;
      }
      case 'p2_venkayya_coconut_trees': {
        for (let i = 0; i < 5; i++) {
          const tx = rx + 85 + i * 85;
          smoothBox3D(ctx, tx - 6, ry + 260, 12, 160, 5, '#92400e', '#451a03');
          drawDot3D(ctx, tx, ry + 245, 28, '#22c55e', '#15803d');
          drawDot3D(ctx, tx - 10, ry + 260, 7, '#a16207', '#713f12');
          drawDot3D(ctx, tx + 10, ry + 262, 7, '#a16207', '#713f12');
        }
        lbl(ctx, '15 Trees | Initial Total = 384 -> Subtract 3 -> 381', cx, ry + 150, '#fbbf24', 14);
        lbl(ctx, 'Correct Mean = 381 / 15 = 25.4 coconuts/tree', cx, ry + 475, '#34d399', 15);
        break;
      }
      case 'p2_freq_table_dotplot': {
        const vals = [3, 4, 5, 6, 7, 8, 9, 10];
        const freq = [3, 11, 9, 7, 3, 1, 1, 1];
        vals.forEach((v, i) => {
          const bx = rx + 65 + i * 50;
          const bh = freq[i] * 24 * p;
          smoothBox3D(ctx, bx, ry + 430 - bh, 32, bh, 8, '#f87171', '#b91c1c');
          lbl(ctx, String(v), bx + 16, ry + 450, '#e2e8f0', 13);
          if (p > 0.5) lbl(ctx, `f=${freq[i]}`, bx + 16, ry + 415 - bh, '#fbbf24', 11);
        });
        lbl(ctx, 'Family Size Frequency Towers (N=36, Mean=5.22)', cx, ry + 100, '#fbbf24', 14);
        break;
      }
      case 'p2_cumfreq_staircase': {
        const vals = [3, 4, 5, 6, 7, 8, 9, 10];
        const cf = [3, 14, 23, 30, 33, 34, 35, 36];
        vals.forEach((v, i) => {
          const bx = rx + 65 + i * 50;
          const bh = cf[i] * 7.5 * p;
          const hi = v === 5;
          smoothBox3D(ctx, bx, ry + 440 - bh, 32, bh, 8, hi ? '#34d399' : '#38bdf8', hi ? '#047857' : '#0369a1');
          lbl(ctx, String(v), bx + 16, ry + 460, hi ? '#34d399' : '#e2e8f0', 13);
          if (p > 0.5) lbl(ctx, String(cf[i]), bx + 16, ry + 425 - bh, '#fbbf24', 11);
        });
        ctx.strokeStyle = '#fbbf24'; ctx.setLineDash([5, 4]);
        const y18 = ry + 440 - 18.5 * 7.5;
        ctx.beginPath(); ctx.moveTo(rx + 50, y18); ctx.lineTo(rx + 470, y18); ctx.stroke();
        ctx.setLineDash([]);
        lbl(ctx, '18th & 19th rank -> Size 5!', cx, y18 - 14, '#fbbf24', 13);
        break;
      }

      // ==================== PART 3 ====================
      case 'p3_spreadsheet_grid': {
        const cols = ['A:Name', 'B:Odia', 'C:Tel', 'D:Eng', 'E:Math', 'F:Soc', 'G:Sci'];
        const rows = [
          ['Ratna', '25', '39', '29', '36', '34', '37'],
          ['Nagesh', '41', '43', '48', '39', '40', '39'],
          ['Ashwin', '29', '31', '33', '34', '30', '28'],
          ['Farooq', '47', '46', '38', '42', '49', '44'],
          ['Gowri', '27', '29', '34', '31', '32', '30'],
        ];
        const gx = rx + 25, gy = ry + 130, cw = 66, rh2 = 42;
        cols.forEach((c, ci) => {
          ctx.fillStyle = '#1e293b'; ctx.fillRect(gx + ci * cw, gy, cw - 2, rh2 - 2);
          lbl(ctx, c, gx + ci * cw + cw / 2, gy + rh2 / 2, '#fbbf24', 11);
        });
        rows.forEach((r, ri) => {
          r.forEach((val, ci) => {
            const hi = (ri === 3 && ci === 4) || (ri === 1 && ci >= 1);
            ctx.fillStyle = hi ? 'rgba(16,185,129,0.28)' : '#0f172a';
            ctx.fillRect(gx + ci * cw, gy + (ri + 1) * rh2, cw - 2, rh2 - 2);
            lbl(ctx, val, gx + ci * cw + cw / 2, gy + (ri + 1) * rh2 + rh2 / 2, '#e2e8f0', 12);
          });
        });
        lbl(ctx, 'E5 = 42 (Farooq Maths) | =SUM(B3:G3) | =AVERAGE(G2:G23)', cx, gy + 290, '#34d399', 13);
        break;
      }
      case 'p3_ap_natural_50': {
        for (let i = 0; i < 10; i++) {
          const bh = (15 + i * 22) * p;
          smoothBox3D(ctx, rx + 50 + i * 42, ry + 420 - bh, 26, bh, 7, '#38bdf8', '#0369a1');
        }
        lbl(ctx, '1, 2, 3, ..., 50  (50 Natural Numbers)', cx, ry + 110, '#38bdf8', 14);
        lbl(ctx, 'Mean = (1 + 50) / 2 = 25.5', cx, ry + 470, '#fbbf24', 16);
        break;
      }
      case 'p3_ap_odd_50': {
        for (let i = 0; i < 8; i++) {
          const s = (i + 1) * 26 * p;
          ctx.strokeStyle = '#fbbf24'; ctx.lineWidth = 2;
          ctx.strokeRect(cx - s / 2, cy - s / 2, s, s);
        }
        lbl(ctx, 'Sum of first n odd numbers = n²', cx, ry + 110, '#fbbf24', 15);
        lbl(ctx, '1 + 3 + ... + 99 = 50² = 2500 -> Mean = 50', cx, ry + 500, '#34d399', 14);
        break;
      }
      case 'p3_ap_mult4_50': {
        for (let i = 0; i < 10; i++) {
          const bh = (20 + i * 24) * p;
          smoothBox3D(ctx, rx + 50 + i * 42, ry + 420 - bh, 26, bh, 7, '#a855f7', '#6b21a8');
        }
        lbl(ctx, '4, 8, 12, ..., 200  (4 × Natural Numbers)', cx, ry + 110, '#c084fc', 14);
        lbl(ctx, 'Mean = 4 × 25.5 = 102', cx, ry + 470, '#34d399', 16);
        break;
      }
      case 'p3_missing_dot_16': {
        drawDotPlot(ctx, rx + 35, cy, 440, 0, 18, 2, [4, 7, 8, 8, 9, 9, 9, 9, 9, 11], 9, '#7dd3fc', '#0284c7', p, 'Find Missing Dot so Mean = 9');
        if (p > 0.5) drawDot3D(ctx, rx + 35 + (16 / 18) * 440, cy - 12, 8, '#fbbf24', '#d97706');
        lbl(ctx, 'LHS = 9  |  RHS = 2 + (16 - 9) = 9  ==>  x = 16!', cx, cy + 75, '#fbbf24', 14);
        break;
      }
      case 'p3_height_shoes_149': {
        smoothBox3D(ctx, cx - 120, ry + 180, 75, 220 * p, 14, '#38bdf8', '#0369a1');
        smoothBox3D(ctx, cx - 120, ry + 400, 75, 24, 14, '#f59e0b', '#b45309');
        lbl(ctx, '150.2 cm (with 1 cm shoes)', cx - 80, ry + 150, '#38bdf8', 13);
        smoothBox3D(ctx, cx + 45, ry + 204, 75, 220 * p, 14, '#34d399', '#047857');
        lbl(ctx, '149.2 cm (no shoes)', cx + 82, ry + 174, '#34d399', 13);
        break;
      }
      case 'p3_albums_abc_dots': {
        drawDotPlot(ctx, rx + 35, ry + 140, 440, 0, 7.5, 1.5, [5, 5, 5, 5.5, 5.5, 6, 6.5], 5.57, '#34d399', '#059669', p, 'Album A (5 to 6.5 min) -> Mean = 5.57!');
        drawDotPlot(ctx, rx + 35, ry + 300, 440, 0, 7.5, 1.5, [0.5, 1, 1.5, 1.5, 2, 3.5, 4, 5], null, '#64748b', '#334155', p, 'Album B (all <= 5 min)');
        drawDotPlot(ctx, rx + 35, ry + 460, 440, 0, 7.5, 1.5, [3.5, 3.5, 4, 4, 4, 4.5], null, '#64748b', '#334155', p, 'Album C (all <= 4.5 min)');
        break;
      }
      case 'p3_median_16_list': {
        const nums = [8, 10, 19, 23, 26, 34, 40, 41, 41, 48, 51, 55, 70, 84, 91, 92];
        nums.forEach((v, i) => {
          const row = Math.floor(i / 4), col = i % 4;
          const bx = rx + 65 + col * 100, by = ry + 150 + row * 70;
          const mid = i === 7 || i === 8;
          smoothBox3D(ctx, bx, by, 76, 44, 8, mid ? '#fbbf24' : '#1e293b', mid ? '#b45309' : '#0f172a', mid ? '#fbbf24' : '#475569');
          lbl(ctx, String(v), bx + 38, by + 22, mid ? '#000' : '#f8fafc', 15);
        });
        lbl(ctx, '8th & 9th are both 41 -> Median = 41', cx, ry + 490, '#34d399', 15);
        break;
      }
      case 'p3_truth_table_4': {
        const items = [
          { t: '(i) Remove < Med => Med Drops: NEVER', c: '#f43f5e' },
          { t: '(ii) Add < Mean => Mean Drops: ALWAYS', c: '#10b981' },
          { t: '(iii) Add 4 keeps Med same: SOMETIMES', c: '#38bdf8' },
          { t: '(iv) Add 4 < Med raises Med: NEVER', c: '#f43f5e' },
        ];
        items.forEach((it, i) => {
          const sp = clamp(p * 1.4 - i * 0.15, 0, 1);
          smoothBox3D(ctx, rx + 40, ry + 130 + i * 90, 430 * sp, 56, 10, it.c + '44', '#0f172a', it.c);
          if (sp > 0.5) lbl(ctx, it.t, rx + 58, ry + 158 + i * 90, '#f8fafc', 14, 'left');
        });
        break;
      }

      // ==================== PART 4 ====================
      case 'p4_find_y_10375': {
        const vals = [8, 13, 10, 4, 5, 20, 13, 10];
        vals.forEach((v, i) => {
          const bh = v * 12 * p;
          const hi = i === 6;
          smoothBox3D(ctx, rx + 55 + i * 52, ry + 410 - bh, 34, bh, 8, hi ? '#fbbf24' : '#38bdf8', hi ? '#b45309' : '#0369a1');
          lbl(ctx, hi ? 'y=13' : String(v), rx + 72 + i * 52, ry + 430, hi ? '#fbbf24' : '#e2e8f0', 12);
        });
        lbl(ctx, 'Sum = 8 × 10.375 = 83  ==>  y = 83 - 70 = 13', cx, ry + 120, '#fbbf24', 15);
        break;
      }
      case 'p4_sum_15_134': {
        for (let r = 0; r < 3; r++) {
          for (let c = 0; c < 5; c++) {
            smoothBox3D(ctx, rx + 65 + c * 78, ry + 160 + r * 72, 60, 48, 8, '#38bdf8', '#0369a1');
            lbl(ctx, '134', rx + 95 + c * 78, ry + 184 + r * 72, '#fff', 13);
          }
        }
        lbl(ctx, '15 × 134 = 2010', cx, ry + 450, '#34d399', 20);
        break;
      }
      case 'p4_q9_median_29': {
        const sorted = [8, 8, 12, 18, 25, 29, 35, 39, 47, 73];
        sorted.forEach((v, i) => {
          const bx = rx + 40 + (i % 5) * 88, by = ry + 160 + Math.floor(i / 5) * 75;
          const hi = v === 29;
          smoothBox3D(ctx, bx, by, 70, 46, 8, hi ? '#10b981' : '#1e293b', hi ? '#047857' : '#0f172a');
          lbl(ctx, String(v), bx + 35, by + 23, '#fff', 14);
        });
        lbl(ctx, 'For 29 to stay 6th of 11 values: p >= 29!', cx, ry + 370, '#fbbf24', 15);
        lbl(ctx, 'Valid: 29, 30, 40, 47, 100', cx, ry + 415, '#34d399', 15);
        break;
      }
      case 'p4_cycle_dotplot': {
        const cnt = [3, 1, 4, 7, 7, 5, 6, 6, 3, 0, 2];
        cnt.forEach((c, x) => {
          const px = rx + 50 + x * 40;
          lbl(ctx, String(x), px, ry + 440, '#94a3b8', 12);
          for (let k = 0; k < c; k++) drawDot3D(ctx, px, ry + 410 - k * 24, 8, '#5eead4', '#0d9488');
        });
        lbl(ctx, 'Cycle Rides (N = 44) | Mean = 4.66 | Med = 4.5', cx, ry + 120, '#fbbf24', 14);
        break;
      }
      case 'p4_cycle_shift_plus1': {
        smoothBox3D(ctx, rx + 70, ry + 200, 150, 90, 12, '#38bdf8', '#0369a1');
        lbl(ctx, 'This Week', rx + 145, ry + 225, '#fff', 14);
        lbl(ctx, 'Mean 4.66 | Med 4.5', rx + 145, ry + 255, '#fde047', 12);
        lbl(ctx, '--- (+1 ride each) --->', cx, ry + 325, '#fbbf24', 14);
        smoothBox3D(ctx, rx + 270, ry + 360, 160, 90, 12, '#10b981', '#047857');
        lbl(ctx, 'Next Week', rx + 350, ry + 385, '#fff', 14);
        lbl(ctx, 'Mean 5.66 | Med 5.5', rx + 350, ry + 415, '#4ade80', 12);
        break;
      }
      case 'p4_dart_bullseye_table': {
        const rings = [95, 72, 48, 24];
        const cols = ['#38bdf8', '#f8fafc', '#ef4444', '#fbbf24'];
        rings.forEach((r, i) => {
          ctx.fillStyle = cols[i];
          ctx.beginPath(); ctx.arc(cx, ry + 200, r, 0, Math.PI * 2); ctx.fill();
        });
        lbl(ctx, '62 Students | Min=1, Max=10', cx, ry + 345, '#e2e8f0', 14);
        lbl(ctx, 'Mean = 473/62 = 7.63 | Median = 8', cx, ry + 385, '#34d399', 15);
        break;
      }
      case 'p4_kerala_punjab_line': {
        const m = ['J','F','M','A','M','J','J','A','S','O','N','D'];
        const ker = [30,31,32,33,31,30,29,29,29.5,30,31,31];
        const pun = [19,26,29,34,37,38,34.5,35,35.5,33,28,23];
        drawLineChart(ctx, rx + 55, ry + 130, 420, 290, m, 0, 40, [
          { name: 'Kerala', vals: ker, col: '#38bdf8', shape: 'circ' },
          { name: 'Punjab', vals: pun, col: '#ef4444', shape: 'sq' },
        ], p, 'Monthly Max Temp (°C) — 2023');
        break;
      }
      case 'p4_space_jam_launches': {
        const yrs = ['12','14','16','18','20','22','24'];
        const wrl = [150,250,240,450,1300,2500,2800];
        const usa = [60,90,100,200,1000,1900,2250];
        const chn = [30,40,40,60,90,180,300];
        drawLineChart(ctx, rx + 55, ry + 130, 420, 290, yrs, 0, 3000, [
          { name: 'World', vals: wrl, col: '#10b981', shape: 'circ' },
          { name: 'USA', vals: usa, col: '#38bdf8', shape: 'circ' },
          { name: 'China', vals: chn, col: '#ef4444', shape: 'sq' },
        ], p, 'Annual Space Launches (2012–2024)');
        break;
      }
      case 'p4_monsoon_coasts_rain': {
        const m = ['J','F','M','A','M','J','J','A','S','O','N','D'];
        const udupi = [5,5,10,45,170,780,880,600,320,250,80,20];
        const ram = [40,25,20,60,55,10,15,20,35,210,350,200];
        drawLineChart(ctx, rx + 55, ry + 130, 420, 290, m, 0, 900, [
          { name: 'Udupi (West)', vals: udupi, col: '#ef4444', shape: 'sq' },
          { name: 'Rameswaram (East)', vals: ram, col: '#22d3ee', shape: 'circ' },
        ], p, 'West Coast (SW) vs East Coast (NE) Rain');
        break;
      }

      // ==================== PART 5 ====================
      case 'p5_shop_visiting_purchasing': {
        const days = ['Mon','Tue','Wed','Thu','Fri','Sat','Sun'];
        const vis = [16, 19, 10, 14, 20, 22, 35];
        const buy = [10, 8, 7, 11, 12, 16, 26];
        drawLineChart(ctx, rx + 55, ry + 130, 420, 290, days, 0, 40, [
          { name: 'Visiting', vals: vis, col: '#38bdf8', shape: 'circ' },
          { name: 'Purchasing', vals: buy, col: '#10b981', shape: 'sq' },
        ], p, 'Shop Customers: Visiting vs Purchasing');
        break;
      }
      case 'p5_rainfall_days_4cities': {
        const m = ['J','F','M','A','M','J','J','A','S','O','N','D'];
        const mang = [0,0,0,2,6,24,28,25,14,9,4,1];
        const port = [2,1,1,3,16,19,17,19,17,14,11,5];
        const del = [1.5,1.6,1.5,1.3,1.6,3.9,9.8,9.8,4,1.1,0.4,1.2];
        drawLineChart(ctx, rx + 55, ry + 130, 420, 290, m, 0, 30, [
          { name: 'Mangaluru', vals: mang, col: '#f59e0b', shape: 'sq' },
          { name: 'Port Blair', vals: port, col: '#10b981', shape: 'circ' },
          { name: 'New Delhi', vals: del, col: '#38bdf8', shape: 'circ' },
        ], p, 'Average Rainy Days per Month');
        break;
      }
      case 'p5_india_births_graph': {
        const pts = ['J17','O17','J18','J18','O18','J19','J19','O19','J20'];
        const vals = [1.65,1.88,1.65,1.5,1.86,1.68,1.58,1.89,1.72];
        drawLineChart(ctx, rx + 55, ry + 130, 420, 290, pts, 0.5, 2.0, [
          { name: 'Live Births (Millions)', vals: vals, col: '#f97316', shape: 'circ' },
        ], p, 'Monthly Live Births in India (2017–2020)');
        break;
      }
      case 'p5_wheat_rice_india_map': {
        const states = [
          { n: 'Rajasthan -93', c: '#eab308', x: cx - 120, y: ry + 200 },
          { n: 'Punjab -78', c: '#facc15', x: cx - 80, y: ry + 130 },
          { n: 'MP -60', c: '#fde047', x: cx - 30, y: ry + 250 },
          { n: 'Bihar +3', c: '#fdba74', x: cx + 70, y: ry + 210 },
          { n: 'Odisha +86', c: '#9333ea', x: cx + 70, y: ry + 310 },
          { n: 'Manipur +100', c: '#6b21a8', x: cx + 165, y: ry + 210 },
          { n: 'Karnataka ~+80', c: '#7e22ce', x: cx - 40, y: ry + 390 },
          { n: 'Tamil Nadu +85', c: '#7e22ce', x: cx + 20, y: ry + 450 },
        ];
        states.forEach((s, i) => {
          smoothBox3D(ctx, s.x - 52, s.y - 18, 104, 34, 6, s.c, '#0f172a');
          lbl(ctx, s.n, s.x, s.y, s.c.includes('e') || s.c.includes('f') ? '#000' : '#fff', 11);
        });
        lbl(ctx, 'National Preference: +13.48 (Rice Wins)', cx, ry + 520, '#c084fc', 14);
        break;
      }
      case 'p5_manoj_48box_strips': {
        const days = ['Strip 1: Friday', 'Strip 2: Saturday', 'Strip 3: Sunday'];
        const cols = ['#38bdf8','#a855f7','#10b981','#fbbf24','#f97316','#ef4444'];
        days.forEach((dn, di) => {
          const sx = rx + 65 + di * 145;
          lbl(ctx, dn, sx + 30, ry + 100, '#fbbf24', 12);
          for (let b = 0; b < 24; b++) {
            const ci = b < 6 + di ? 0 : (b < 8 + di ? 1 : (b < 14 && di === 0 ? 3 : (b < 18 ? 4 : 0)));
            ctx.fillStyle = cols[ci];
            ctx.fillRect(sx, ry + 120 + b * 17, 55, 14);
          }
        });
        lbl(ctx, 'Blue=Sleep | Yellow=School | Orange=Movie/Leisure', cx, ry + 555, '#e2e8f0', 12);
        break;
      }
      case 'p5_sleepy_deepy_curve': {
        const ages = ['6','15','25','35','45','55','65','75'];
        const hrs = [9.5, 8.6, 8.1, 8.0, 8.0, 8.15, 8.35, 8.5];
        drawLineChart(ctx, rx + 55, ry + 130, 420, 290, ages, 7.0, 10.5, [
          { name: 'Night Sleep (Hours/Day)', vals: hrs, col: '#38bdf8', shape: 'circ' },
        ], p, 'Night Sleep Across Ages (6 to 75 Years)');
        break;
      }

      // ==================== PART 6 ====================
      case 'p6_mean_grid_3x3': {
        const g = [[13, 6, 11], [8, 10, 12], [9, 14, 7]];
        for (let r = 0; r < 3; r++) {
          for (let c = 0; c < 3; c++) {
            const isC = r === 1 && c === 1;
            smoothBox3D(ctx, cx - 135 + c * 92, ry + 145 + r * 92, 80, 80, 10, isC ? '#fbbf24' : '#38bdf8', isC ? '#b45309' : '#0369a1');
            lbl(ctx, String(g[r][c]), cx - 95 + c * 92, ry + 185 + r * 92, isC ? '#000' : '#fff', 22);
          }
        }
        lbl(ctx, 'Every Row, Col & Diagonal Sum = 30 (Mean = 10)', cx, ry + 470, '#34d399', 14);
        break;
      }
      case 'p6_q2_construct_sets': {
        const sets = [
          '(i) {7, 8, 9} -> Mean = 8',
          '(ii) {10, 15, 16, 20} -> Med = 15.5',
          '(iii) {10, 12, 14, 16, 16} -> Mean = 13.6',
          '(iv) {2, 4, 6, 8, 10, 12} -> Mean = Med = 7',
          '(v) {1, 2, 3, 4, 5, 45} -> Mean 10 > Med 3.5',
        ];
        sets.forEach((s, i) => {
          smoothBox3D(ctx, rx + 40, ry + 120 + i * 82, 430 * p, 52, 8, '#1e293b', '#0f172a', '#38bdf8');
          if (p > 0.4) lbl(ctx, s, rx + 58, ry + 146 + i * 82, '#fbbf24', 13, 'left');
        });
        break;
      }
      case 'p6_q3_q4_blanks': {
        drawDotPlot(ctx, rx + 35, ry + 180, 440, 4, 26, 2, [5, 10, 12, 14, 21, 25], 13, '#6ee7b7', '#059669', p, 'Q3: {5, 10, 12, 14, 21, 25} -> Med = 13');
        drawDotPlot(ctx, rx + 35, ry + 400, 440, 0, 16, 2, [1, 3, 3, 6, 11, 15], 6.5, '#fde047', '#ca8a04', p, 'Q4: {3, 11, 1, 3, 15, 6} -> Mean = 6.5');
        break;
      }
      case 'p6_q5_algebra_proofs': {
        smoothBox3D(ctx, rx + 50, ry + 130, 410, 88, 10, '#f43f5e33', '#0f172a', '#f43f5e');
        lbl(ctx, '(i) Avg(2, 4) = 3 (ODD!) -> FALSE', cx, ry + 174, '#fda4af', 15);
        smoothBox3D(ctx, rx + 50, ry + 250, 410, 88, 10, '#f59e0b33', '#0f172a', '#f59e0b');
        lbl(ctx, '(ii) Avg(5, 10) = 7.5 -> FALSE', cx, ry + 294, '#fde047', 15);
        smoothBox3D(ctx, rx + 50, ry + 370, 410, 88, 10, '#ef444433', '#0f172a', '#ef4444');
        lbl(ctx, '(iii) Avg(5,5,5,5,10) = 6 -> FALSE!', cx, ry + 414, '#fca5a5', 15);
        break;
      }
      case 'p6_q6_new_admissions': {
        smoothBox3D(ctx, cx - 140, ry + 200, 80, 200 * p, 12, '#38bdf8', '#0369a1');
        lbl(ctx, 'Old Mean 150.2', cx - 100, ry + 175, '#38bdf8', 12);
        smoothBox3D(ctx, cx + 40, ry + 190, 80, 210 * p, 12, '#10b981', '#047857');
        lbl(ctx, 'New Pair Avg 150.5', cx + 80, ry + 165, '#34d399', 12);
        lbl(ctx, '150.5 > 150.2  ==>  Class Mean INCREASES!', cx, ry + 460, '#fbbf24', 15);
        break;
      }
      case 'p6_q7_q8_balance': {
        drawDotPlot(ctx, rx + 35, ry + 200, 440, 14, 23, 1, [14,14,15,15,16,16,16,17,17,17,17,18,18,18,19,19,19,20,20,21,23], 17.5, '#7dd3fc', '#0284c7', p, 'Q7: LHS from 17 = 13  !=  RHS from 17 = 25');
        lbl(ctx, 'Actual Mean = 17.5 (NOT 17!)', cx, ry + 295, '#f43f5e', 14);
        lbl(ctx, 'Q8: -2 + 1 + 1 = 0 kg -> Mean stays 65.3 kg!', cx, ry + 410, '#34d399', 15);
        break;
      }
      case 'p6_q9_q10_salt_lighting': {
        const yrs = ['16','18','20','22','24','25'];
        const wb = [9.5, 11.6, 11.1, 16.1, 21.7, 24.0];
        const guj = [16.5, 14.8, 13.0, 14.3, 14.8, 19.2];
        drawLineChart(ctx, rx + 55, ry + 130, 420, 290, yrs, 5, 28, [
          { name: 'West Bengal (+₹14.5)', vals: wb, col: '#f43f5e', shape: 'sq' },
          { name: 'Gujarat (Steady)', vals: guj, col: '#10b981', shape: 'circ' },
        ], p, 'Salt Price (₹) | Q10: Rural Electricity Rose 15%->98%');
        break;
      }
      case 'p6_q11_hobbies_age': {
        const ages = ['8', '10', '12', '15', '18', '20'];
        const urb = [2.4, 2.15, 1.8, 1.1, 0.6, 0.45];
        const rur = [2.5, 2.3, 1.9, 1.2, 0.65, 0.45];
        drawLineChart(ctx, rx + 55, ry + 130, 420, 290, ages, 0, 3.0, [
          { name: 'Urban', vals: urb, col: '#38bdf8', shape: 'circ' },
          { name: 'Rural', vals: rur, col: '#f97316', shape: 'sq' },
        ], p, 'Average Daily Hours on Hobbies & Games');
        break;
      }
      case 'p6_q14_q15_sun_moon': {
        const d = ['1','5','9','13','17','21','25','29'];
        const mr = [8, 11, 14, 18, 21, 1, 4, 7];
        drawLineChart(ctx, rx + 55, ry + 130, 420, 290, d, 0, 24, [
          { name: 'Moonrise Hour (0–24h)', vals: mr, col: '#fbbf24', shape: 'circ' },
        ], p, 'Moonrise (+50 min/day) | Purnima Day 12, Amavasya Day 27');
        break;
      }
      case 'p6_summary_hex_board': {
        for (let r = 0; r < 6; r++) {
          for (let c = 0; c < 6; c++) {
            const hx = rx + 100 + c * 44 + r * 22;
            const hy = ry + 150 + r * 38;
            ctx.fillStyle = (r === c) ? '#38bdf8' : (c === 2 && r >= 2 ? '#ef4444' : '#1e293b');
            ctx.beginPath();
            for (let k = 0; k < 6; k++) {
              const a = (Math.PI / 3) * k + Math.PI / 6;
              const px = hx + 18 * Math.cos(a), py = hy + 18 * Math.sin(a);
              if (k === 0) ctx.moveTo(px, py); else ctx.lineTo(px, py);
            }
            ctx.closePath(); ctx.fill();
            ctx.strokeStyle = '#64748b'; ctx.lineWidth = 1.2; ctx.stroke();
          }
        }
        lbl(ctx, 'Game of Hex (11×11): Unbroken Blue vs Red Chain!', cx, ry + 455, '#fbbf24', 14);
        break;
      }
      default:
        drawDot3D(ctx, cx, cy, 48, '#38bdf8', '#0284c7');
        break;
    }
    ctx.restore();
  }

  function drawSlide(ctx, slide, t) {
    ctx.fillStyle = '#000000';
    ctx.fillRect(0, 0, W, H);
    drawTopBar(ctx, slide);
    drawWatermarks(ctx);

    const hasDiag = Boolean(slide.diag);
    const isConcept = hasDiag && ((slide.mode || '').toUpperCase() === 'CONCEPT' || (slide.mode || '').toUpperCase() === 'SUMMARY');
    const dockU = isConcept ? easeOut(clamp((t - (slide.t0 + 2.4)) / 1.1, 0, 1)) : 1;

    if (!isConcept || dockU > 0.25) {
      ctx.save();
      if (isConcept) ctx.globalAlpha = clamp((dockU - 0.25) / 0.75, 0, 1);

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
      ctx.restore();
    }

    if (hasDiag) drawDiagram(ctx, slide, t, dockU);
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
