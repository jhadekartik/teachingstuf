#!/usr/bin/env python3
"""
1920x1080 (1280x720 logical, 1.5x HiDPI) Smooth Multi-Color 2D + 3D Chalk-Talk Engine for
Class 8 Maths (Part-II) Chapter 6: Algebra Play.
- Pure #000000 black board, ZERO card/box borders.
- Full-Screen-to-Side Concept Diagram Animation on CONCEPT & SUMMARY slides.
- Exact textbook-style Number Pyramids with step-by-step pointing arrows & color-coded numbers.
- 33 unique story-matched 2D + 3D diagrams (0 template reuse, 0 useless bars).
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

  function drawArrow(ctx, x1, y1, x2, y2, col) {
    ctx.save();
    ctx.strokeStyle = col || '#fbbf24';
    ctx.fillStyle = col || '#fbbf24';
    ctx.lineWidth = 2.2;
    ctx.beginPath(); ctx.moveTo(x1, y1); ctx.lineTo(x2, y2); ctx.stroke();
    const ang = Math.atan2(y2 - y1, x2 - x1);
    ctx.beginPath();
    ctx.moveTo(x2, y2);
    ctx.lineTo(x2 - 9 * Math.cos(ang - 0.45), y2 - 9 * Math.sin(ang - 0.45));
    ctx.lineTo(x2 - 9 * Math.cos(ang + 0.45), y2 - 9 * Math.sin(ang + 0.45));
    ctx.closePath(); ctx.fill();
    ctx.restore();
  }

  function drawBrick(ctx, x, y, w, h, txt, txtCol, borderCol, fillCol) {
    ctx.save();
    ctx.fillStyle = fillCol || '#0b1220';
    ctx.fillRect(x, y, w, h);
    ctx.strokeStyle = borderCol || '#94a3b8';
    ctx.lineWidth = 2;
    ctx.strokeRect(x, y, w, h);
    if (txt !== null && txt !== undefined) {
      lbl(ctx, String(txt), x + w / 2, y + h / 2, txtCol || '#f8fafc', w > 75 ? 14 : 17);
    }
    ctx.restore();
  }

  function drawPyramid(ctx, cx, topY, rows, bw, bh, p) {
    // rows: array of arrays from top (len 1) to bottom (len N)
    // each cell: { t: '10', c: '#f8fafc', bc: '#94a3b8', delay: 0.0 }
    rows.forEach((row, r) => {
      const y = topY + r * bh;
      const startX = cx - (row.length * bw) / 2;
      row.forEach((cell, c) => {
        const delay = cell.delay || 0;
        const showTxt = p >= delay ? cell.t : '?';
        const tCol = p >= delay ? (cell.c || '#f8fafc') : '#64748b';
        drawBrick(ctx, startX + c * bw, y, bw, bh, showTxt, tCol, cell.bc || '#cbd5e1', cell.bg || '#0b1220');
      });
    });
  }

  function drawCoin3D(ctx, x, y, r, txt, c1, c2) {
    ctx.save();
    const g = ctx.createRadialGradient(x - r * 0.3, y - r * 0.3, 2, x, y, r);
    g.addColorStop(0, c1 || '#fde047'); g.addColorStop(1, c2 || '#b45309');
    ctx.fillStyle = g;
    ctx.beginPath(); ctx.arc(x, y, r, 0, Math.PI * 2); ctx.fill();
    ctx.strokeStyle = '#fef08a'; ctx.lineWidth = 2; ctx.stroke();
    if (txt) lbl(ctx, txt, x, y, '#04070d', 14);
    ctx.restore();
  }

  function drawTile(ctx, x, y, s, txt, bg, col) {
    ctx.save();
    ctx.fillStyle = bg || '#1e293b';
    ctx.beginPath(); ctx.roundRect(x, y, s, s, 8); ctx.fill();
    ctx.strokeStyle = col || '#38bdf8'; ctx.lineWidth = 2.2; ctx.stroke();
    lbl(ctx, txt, x + s / 2, y + s / 2, col || '#f8fafc', 22);
    ctx.restore();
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

    const p = easeOut(clamp((t - slide.t0) / 3.8, 0.05, 1));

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
      case 'p1_think_num_2': {
        const steps = ['1. Think: x', '2. × 2  ->  2x', '3. + 4  ->  2x + 4', '4. ÷ 2  ->  x + 2', '5. - x  ->  2!'];
        steps.forEach((st, i) => {
          const sp = clamp(p * 1.4 - i * 0.16, 0, 1);
          if (sp <= 0) return;
          const by = ry + 95 + i * 95;
          drawBrick(ctx, cx - 135, by, 270, 52, st, i === 4 ? '#4ade80' : '#f8fafc', i === 4 ? '#34d399' : '#38bdf8', '#0b1220');
          if (i < 4) drawArrow(ctx, cx, by + 54, cx, by + 90, '#fbbf24');
        });
        break;
      }
      case 'p1_modify_trick_3_5': {
        drawBrick(ctx, cx - 180, ry + 120, 360, 62, '(2x + k) / 2 - x = k / 2', '#fde047', '#fbbf24', '#0b1220');
        drawArrow(ctx, cx - 90, ry + 186, cx - 110, ry + 260, '#38bdf8');
        drawArrow(ctx, cx + 90, ry + 186, cx + 110, ry + 260, '#10b981');
        drawBrick(ctx, cx - 210, ry + 268, 200, 68, 'Add 6 -> 3', '#38bdf8', '#38bdf8', '#0b1220');
        drawBrick(ctx, cx + 10, ry + 268, 200, 68, 'Add 10 -> 5', '#34d399', '#10b981', '#0b1220');
        drawBrick(ctx, cx - 175, ry + 395, 350, 64, 'Custom: (3x + 12)/3 - x = 4', '#c084fc', '#a855f7', '#0b1220');
        break;
      }
      case 'p1_date_trick_flow': {
        const bubbles = ['Date: 26 / 01 (M=1, D=26)', '1 × 5 = 5', '5 + 6 = 11', '11 × 4 = 44', '44 + 9 = 53', '53 × 5 = 265', '265 + 26 = 291!'];
        bubbles.forEach((b, i) => {
          const sp = clamp(p * 1.4 - i * 0.12, 0, 1);
          if (sp <= 0) return;
          const by = ry + 70 + i * 68;
          drawBrick(ctx, cx - 165, by, 330, 44, b, i === 6 ? '#fde047' : '#e2e8f0', i === 6 ? '#fbbf24' : '#38bdf8');
          if (i < 6) drawArrow(ctx, cx, by + 45, cx, by + 66, '#64748b');
        });
        lbl(ctx, '291 - 165 = 126  ==>  01 / 26', cx, ry + 565, '#34d399', 15);
        break;
      }
      case 'p1_decode_three_dates': {
        const cases = [
          { ans: '1269 - 165 = 1104', date: '(i) 4th November (11/04)', c: '#38bdf8' },
          { ans: '394 - 165 = 229', date: '(ii) 29th February (02/29)', c: '#10b981' },
          { ans: '296 - 165 = 131', date: '(iii) 31st January (01/31)', c: '#fbbf24' },
        ];
        cases.forEach((cs, i) => {
          const by = ry + 120 + i * 145;
          drawBrick(ctx, cx - 190, by, 380, 48, cs.ans, '#f8fafc', cs.c);
          drawArrow(ctx, cx, by + 50, cx, by + 76, cs.c);
          drawBrick(ctx, cx - 190, by + 80, 380, 46, cs.date, cs.c, cs.c);
        });
        break;
      }
      case 'p1_custom_date_trick': {
        drawBrick(ctx, cx - 180, ry + 120, 360, 56, 'Month M × 2 = 2M', '#f8fafc', '#38bdf8');
        drawArrow(ctx, cx, ry + 178, cx, ry + 208, '#fbbf24');
        drawBrick(ctx, cx - 180, ry + 212, 360, 56, '(2M + 5) × 50 = 100M + 250', '#fde047', '#fbbf24');
        drawArrow(ctx, cx, ry + 270, cx, ry + 300, '#10b981');
        drawBrick(ctx, cx - 180, ry + 304, 360, 56, '+ D = 100M + 250 + D', '#f8fafc', '#10b981');
        lbl(ctx, 'Subtract 250 to decode 100M + D!', cx, ry + 420, '#34d399', 15);
        break;
      }
      case 'p1_pyramids_3_bottomup': {
        lbl(ctx, 'Pyramid 1 & 2', cx, ry + 85, '#fbbf24', 14);
        drawPyramid(ctx, cx - 125, ry + 110, [
          [{ t: '8', c: '#38bdf8', delay: 0.4 }],
          [{ t: '6' }, { t: '2' }],
        ], 54, 40, p);
        drawPyramid(ctx, cx + 105, ry + 110, [
          [{ t: '14', c: '#34d399', delay: 0.7 }],
          [{ t: '7', c: '#38bdf8', delay: 0.35 }, { t: '7', c: '#38bdf8', delay: 0.35 }],
          [{ t: '3' }, { t: '4' }, { t: '3' }],
        ], 52, 40, p);
        lbl(ctx, 'Pyramid 3: [5, 4, 5, 0]', cx, ry + 315, '#fbbf24', 14);
        drawPyramid(ctx, cx, ry + 340, [
          [{ t: '32', c: '#fbbf24', delay: 0.85 }],
          [{ t: '18', c: '#34d399', delay: 0.6 }, { t: '14', c: '#34d399', delay: 0.6 }],
          [{ t: '9', c: '#38bdf8', delay: 0.35 }, { t: '9', c: '#38bdf8', delay: 0.35 }, { t: '5', c: '#38bdf8', delay: 0.35 }],
          [{ t: '5' }, { t: '4' }, { t: '5' }, { t: '0' }],
        ], 60, 44, p);
        break;
      }
      case 'p1_pyramid_10_4_1_arrows': {
        drawPyramid(ctx, cx, ry + 185, [
          [{ t: '10' }],
          [{ t: '4' }, { t: '6', c: '#38bdf8', bc: '#38bdf8', delay: 0.3 }],
          [{ t: '1' }, { t: '3', c: '#38bdf8', bc: '#38bdf8', delay: 0.55 }, { t: '3', c: '#f43f5e', bc: '#f43f5e', delay: 0.8 }],
        ], 74, 56, p);
        if (p >= 0.25) {
          drawArrow(ctx, cx + 135, ry + 270, cx + 78, ry + 270, '#38bdf8');
          lbl(ctx, '10 - 4 = 6', cx + 145, ry + 270, '#38bdf8', 14, 'left');
        }
        if (p >= 0.5) {
          drawArrow(ctx, cx, ry + 410, cx, ry + 358, '#38bdf8');
          lbl(ctx, '4 - 1 = 3', cx, ry + 430, '#38bdf8', 14);
        }
        if (p >= 0.75) {
          drawArrow(ctx, cx + 125, ry + 400, cx + 82, ry + 356, '#f43f5e');
          lbl(ctx, '6 - 3 = 3', cx + 130, ry + 415, '#f43f5e', 14, 'left');
        }
        break;
      }
      case 'p1_pyramid_60_abc': {
        drawPyramid(ctx, cx, ry + 145, [
          [{ t: '60' }],
          [{ t: 'a -> 32', c: '#38bdf8', delay: 0.6 }, { t: 'b -> 28', c: '#10b981', delay: 0.7 }],
          [{ t: '12' }, { t: 'c -> 20', c: '#fbbf24', delay: 0.4 }, { t: '8' }],
        ], 92, 54, p);
        lbl(ctx, '(12 + c) + (c + 8) = 60  ==>  20 + 2c = 60  ==>  c = 20', cx, ry + 410, '#fbbf24', 14);
        break;
      }
      case 'p1_pyramids_p139_three': {
        lbl(ctx, 'P1 (Top 50)', cx - 125, ry + 95, '#38bdf8', 13);
        drawPyramid(ctx, cx - 125, ry + 118, [
          [{ t: '50' }],
          [{ t: '28', c: '#38bdf8', delay: 0.3 }, { t: '22' }],
          [{ t: '13', c: '#38bdf8', delay: 0.5 }, { t: '15', c: '#38bdf8', delay: 0.5 }, { t: '7', c: '#38bdf8', delay: 0.5 }],
          [{ t: '4' }, { t: '9', c: '#fbbf24', delay: 0.4 }, { t: '6' }, { t: '1', c: '#f43f5e', delay: 0.7 }],
        ], 46, 36, p);

        lbl(ctx, 'P2 (Mid 40)', cx + 125, ry + 95, '#10b981', 13);
        drawPyramid(ctx, cx + 125, ry + 118, [
          [{ t: '77', c: '#34d399', delay: 0.8 }],
          [{ t: '40' }, { t: '37', c: '#10b981', delay: 0.7 }],
          [{ t: '12', c: '#10b981', delay: 0.3 }, { t: '28', c: '#10b981', delay: 0.4 }, { t: '9' }],
          [{ t: '5' }, { t: '7' }, { t: '21', c: '#fbbf24', delay: 0.5 }, { t: '-12', c: '#f43f5e', delay: 0.6 }],
        ], 46, 36, p);

        lbl(ctx, 'P3 (Top 35)', cx, ry + 340, '#fbbf24', 13);
        drawPyramid(ctx, cx, ry + 365, [
          [{ t: '35' }],
          [{ t: '18', c: '#fbbf24', delay: 0.6 }, { t: '17', c: '#fbbf24', delay: 0.6 }],
          [{ t: '8', c: '#38bdf8', delay: 0.3 }, { t: '10', c: '#fbbf24', delay: 0.5 }, { t: '7' }],
          [{ t: '3' }, { t: '5' }, { t: '5', c: '#fbbf24', delay: 0.4 }, { t: '2', c: '#f43f5e', delay: 0.7 }],
        ], 52, 38, p);
        break;
      }
      case 'p1_pyramid_a2bc': {
        drawPyramid(ctx, cx, ry + 135, [
          [{ t: 'a + 2b + c', c: '#fbbf24', bc: '#fbbf24', delay: 0.3 }],
          [{ t: 'a + b', c: '#38bdf8' }, { t: 'b + c', c: '#38bdf8' }],
          [{ t: 'a' }, { t: 'b' }, { t: 'c' }],
        ], 108, 52, p);
        lbl(ctx, '[4, 13, 8] -> 38   |   [7, 11, 3] -> 32   |   [10, 14, 25] -> 63', cx, ry + 390, '#34d399', 14);
        break;
      }
      case 'p1_pyramid_4row_formula': {
        drawPyramid(ctx, cx, ry + 115, [
          [{ t: 'a+3b+3c+d', c: '#fbbf24', bc: '#fbbf24', delay: 0.4 }],
          [{ t: 'a+2b+c', c: '#38bdf8' }, { t: 'b+2c+d', c: '#38bdf8' }],
          [{ t: 'a+b' }, { t: 'b+c' }, { t: 'c+d' }],
          [{ t: 'a' }, { t: 'b' }, { t: 'c' }, { t: 'd' }],
        ], 96, 48, p);
        lbl(ctx, 'Coefficients: 1, 3, 3, 1  ==>  Tops: 141, 124, 56', cx, ry + 410, '#34d399', 14);
        break;
      }
      case 'p1_virahanka_pyramid': {
        drawPyramid(ctx, cx, ry + 115, [
          [{ t: '21 (F7)', c: '#fbbf24', bc: '#fbbf24', delay: 0.7 }],
          [{ t: '8 (F5)', c: '#34d399', delay: 0.5 }, { t: '13 (F6)', c: '#34d399', delay: 0.5 }],
          [{ t: '3', c: '#38bdf8', delay: 0.3 }, { t: '5', c: '#38bdf8', delay: 0.3 }, { t: '8', c: '#38bdf8', delay: 0.3 }],
          [{ t: '1' }, { t: '2' }, { t: '3' }, { t: '5' }],
        ], 86, 50, p);
        lbl(ctx, 'n rows -> Every cell is Virahāṅka! Top = F_(2n-1)', cx, ry + 415, '#c084fc', 14);
        break;
      }

      // ==================== PART 2 ====================
      case 'p2_calendar_2x2_magic': {
        const hdr = ['S', 'M', 'T', 'W', 'T', 'F', 'S'];
        const gx = rx + 65, gy = ry + 115, cw = 55, ch = 46;
        hdr.forEach((h, i) => drawBrick(ctx, gx + i * cw, gy, cw, 34, h, '#fbbf24', '#475569', '#1e293b'));
        let day = 1;
        for (let r = 0; r < 5; r++) {
          for (let c = 0; c < 7; c++) {
            const idx = r * 7 + c;
            const dNum = idx >= 5 && day <= 31 ? day++ : '';
            const hi = dNum === 5 || dNum === 6 || dNum === 12 || dNum === 13;
            drawBrick(ctx, gx + c * cw, gy + 36 + r * ch, cw, ch, dNum, hi ? '#4ade80' : '#cbd5e1', hi ? '#10b981' : '#334155', hi ? 'rgba(16,185,129,0.22)' : '#0b1220');
          }
        }
        lbl(ctx, '2×2 Sum = 4a + 16 = 36  ==>  {5, 6, 12, 13}', cx, ry + 465, '#34d399', 15);
        break;
      }
      case 'p2_custom_grids_10x10': {
        drawBrick(ctx, cx - 170, ry + 130, 150, 95, '3×3 = 9c', '#38bdf8', '#38bdf8');
        drawBrick(ctx, cx + 20, ry + 130, 150, 95, '+ Shape = 5c', '#10b981', '#10b981');
        drawBrick(ctx, cx - 170, ry + 275, 340, 85, '10×10 Grid 2×2: [a, a+1, a+10, a+11] = 4a + 22', '#fbbf24', '#fbbf24');
        break;
      }
      case 'p2_shape_grid_27_19': {
        const gx = cx - 160, gy = ry + 150, s = 76;
        for (let c = 0; c < 3; c++) {
          drawTile(ctx, gx + c * 82, gy, s, '□', '#1e3a8a', '#38bdf8');
          if (c < 2) {
            ctx.fillStyle = '#ef4444';
            ctx.beginPath(); ctx.arc(gx + c * 82 + s / 2, gy + 125, 28, 0, Math.PI * 2); ctx.fill();
          } else {
            drawTile(ctx, gx + c * 82, gy + 88, s, '□', '#1e3a8a', '#38bdf8');
          }
        }
        drawBrick(ctx, gx + 252, gy, 76, s, '27', '#fbbf24', '#fbbf24');
        drawBrick(ctx, gx + 252, gy + 88, 76, s, '19', '#fbbf24', '#fbbf24');
        lbl(ctx, '□ = 9   |   ○ = 5', cx, ry + 390, '#34d399', 20);
        break;
      }
      case 'p2_shape_grids_both': {
        drawBrick(ctx, cx - 200, ry + 140, 400, 95, 'Grid 1: □ = 11, ○ = 5 | R3=21 | Cols: 21, 27, 21', '#38bdf8', '#38bdf8');
        drawBrick(ctx, cx - 200, ry + 290, 400, 95, 'Grid 2: ◆ = 7, ○ = 4 | R3=15 | Cols: 18, 15, 15', '#c084fc', '#a855f7');
        break;
      }
      case 'p2_largest_product_235': {
        drawTile(ctx, cx - 150, ry + 180, 74, '3', '#0f172a', '#38bdf8');
        drawTile(ctx, cx - 64, ry + 180, 74, '2', '#0f172a', '#38bdf8');
        lbl(ctx, '×', cx + 30, ry + 217, '#fbbf24', 28);
        drawTile(ctx, cx + 55, ry + 180, 74, '5', '#0f172a', '#10b981');
        lbl(ctx, '= 160 (MAX!)', cx, ry + 315, '#34d399', 24);
        lbl(ctx, 'Rule (p < q < r): qp × r', cx, ry + 380, '#fbbf24', 16);
        break;
      }
      case 'p2_largest_prod_q1_q2': {
        drawTile(ctx, cx - 140, ry + 140, 64, '3', '#0f172a', '#38bdf8');
        drawTile(ctx, cx - 66, ry + 140, 64, '1', '#0f172a', '#38bdf8');
        lbl(ctx, '×', cx + 16, ry + 172, '#fbbf24', 22);
        drawTile(ctx, cx + 36, ry + 140, 64, '7', '#0f172a', '#38bdf8');
        lbl(ctx, 'Q1: 31 × 7 = 217', cx, ry + 238, '#38bdf8', 18);

        drawTile(ctx, cx - 140, ry + 305, 64, '5', '#0f172a', '#10b981');
        drawTile(ctx, cx - 66, ry + 305, 64, '3', '#0f172a', '#10b981');
        lbl(ctx, '×', cx + 16, ry + 337, '#fbbf24', 22);
        drawTile(ctx, cx + 36, ry + 305, 64, '9', '#0f172a', '#10b981');
        lbl(ctx, 'Q2: 53 × 9 = 477', cx, ry + 403, '#34d399', 18);
        break;
      }
      case 'p2_mukta_47_74': {
        drawTile(ctx, cx - 140, ry + 150, 70, '4', '#0f172a', '#38bdf8');
        drawTile(ctx, cx - 60, ry + 150, 70, '7', '#0f172a', '#fbbf24');
        drawArrow(ctx, cx + 25, ry + 185, cx + 65, ry + 185, '#10b981');
        drawTile(ctx, cx + 75, ry + 150, 70, '7', '#0f172a', '#fbbf24');
        drawTile(ctx, cx + 155, ry + 150, 70, '4', '#0f172a', '#38bdf8');
        lbl(ctx, '74 - 47 = 27 = 9 × 3', cx, ry + 300, '#fbbf24', 20);
        lbl(ctx, '|ba - ab| = 9|b - a|', cx, ry + 370, '#34d399', 22);
        break;
      }
      case 'p2_quotient_diff_9': {
        drawBrick(ctx, cx - 180, ry + 170, 360, 64, '9|a - b| ÷ 9 = |a - b|', '#fde047', '#fbbf24');
        lbl(ctx, '74 - 47 = 27 -> ÷ 9 = 3 = |7 - 4|', cx, ry + 300, '#38bdf8', 16);
        lbl(ctx, '82 - 28 = 54 -> ÷ 9 = 6 = |8 - 2|', cx, ry + 350, '#34d399', 16);
        break;
      }
      case 'p2_sum_11_ab': {
        drawBrick(ctx, cx - 170, ry + 140, 340, 56, '31 + 13 = 44 = 11 × 4', '#38bdf8', '#38bdf8');
        drawBrick(ctx, cx - 170, ry + 225, 340, 56, '28 + 82 = 110 = 11 × 10', '#10b981', '#10b981');
        drawBrick(ctx, cx - 170, ry + 310, 340, 56, '12 + 21 = 33 = 11 × 3', '#fbbf24', '#fbbf24');
        lbl(ctx, 'ab + ba = 11(a + b)', cx, ry + 430, '#34d399', 22);
        break;
      }
      case 'p2_cyclic_37_3': {
        drawBrick(ctx, cx - 110, ry + 120, 220, 50, 'a b c', '#38bdf8', '#38bdf8');
        drawBrick(ctx, cx - 110, ry + 185, 220, 50, '+ b c a', '#10b981', '#10b981');
        drawBrick(ctx, cx - 110, ry + 250, 220, 50, '+ c a b', '#a855f7', '#a855f7');
        drawBrick(ctx, cx - 170, ry + 340, 340, 64, '= 111(a+b+c) = 3 × 37 × (a+b+c)', '#fde047', '#fbbf24');
        break;
      }
      case 'p2_abcabc_1001': {
        '425425'.split('').forEach((ch, i) => {
          drawTile(ctx, cx - 180 + i * 62, ry + 150, 54, ch, '#0f172a', i < 3 ? '#38bdf8' : '#10b981');
        });
        lbl(ctx, 'abcabc = 1001 × abc', cx, ry + 275, '#fbbf24', 20);
        lbl(ctx, '7 × 11 × 13 = 1001', cx, ry + 335, '#c084fc', 20);
        lbl(ctx, '425425 ÷ 7 ÷ 11 ÷ 13 = 425!', cx, ry + 400, '#34d399', 18);
        break;
      }

      // ==================== PART 3 ====================
      case 'p3_three_shrines_ponds': {
        for (let i = 0; i < 3; i++) {
          const sx = rx + 60 + i * 145;
          ctx.fillStyle = '#0284c7';
          ctx.beginPath(); ctx.ellipse(sx + 40, ry + 220, 48, 22, 0, 0, Math.PI * 2); ctx.fill();
          lbl(ctx, `Pond ${i + 1} (×2)`, sx + 40, ry + 220, '#fff', 11);
          drawBrick(ctx, sx + 10, ry + 275, 60, 55, `-y`, '#fbbf24', '#fbbf24');
          lbl(ctx, `Shrine ${i + 1}`, sx + 40, ry + 350, '#e2e8f0', 12);
        }
        lbl(ctx, '8x = 7y  ==>  Start x = 7, Offer y = 8', cx, ry + 450, '#34d399', 18);
        break;
      }
      case 'p3_horses_hens_farm': {
        drawBrick(ctx, cx - 185, ry + 150, 170, 95, '20 Horses (×4)', '#fbbf24', '#fbbf24');
        drawBrick(ctx, cx + 15, ry + 150, 170, 95, '35 Hens (×2)', '#38bdf8', '#38bdf8');
        lbl(ctx, 'Heads: 20 + 35 = 55', cx, ry + 310, '#e2e8f0', 18);
        lbl(ctx, 'Legs: 80 + 70 = 150', cx, ry + 355, '#34d399', 18);
        break;
      }
      case 'p3_mother_daughter_age': {
        drawBrick(ctx, cx - 180, ry + 145, 360, 64, 'Now: Daughter = 6, Mother = 30 (5×)', '#38bdf8', '#38bdf8');
        drawArrow(ctx, cx, ry + 215, cx, ry + 265, '#fbbf24');
        lbl(ctx, '+ 6 Years', cx + 60, ry + 240, '#fbbf24', 14);
        drawBrick(ctx, cx - 180, ry + 272, 360, 64, 'Future: Daughter = 12, Mother = 36 (3×)', '#34d399', '#10b981');
        break;
      }
      case 'p3_gauri_naina_cows': {
        drawBrick(ctx, cx - 185, ry + 150, 165, 85, 'Gauri: 6 cows', '#38bdf8', '#38bdf8');
        drawBrick(ctx, cx + 20, ry + 150, 165, 85, 'Naina: 12 cows', '#fbbf24', '#fbbf24');
        drawArrow(ctx, cx + 20, ry + 265, cx - 20, ry + 265, '#10b981');
        lbl(ctx, 'Naina gives 3 cows -> Both have 9!', cx, ry + 320, '#34d399', 17);
        break;
      }
      case 'p3_dosa_cart_q9i': {
        drawBrick(ctx, cx - 170, ry + 140, 340, 56, 'Rent: ₹5000 + Making (100×₹10) = ₹6000', '#f43f5e', '#f43f5e');
        drawBrick(ctx, cx - 170, ry + 225, 340, 56, 'Target Profit: +₹2000  ==>  Need ₹8000', '#fbbf24', '#fbbf24');
        drawBrick(ctx, cx - 170, ry + 310, 340, 56, '100 Dosas -> Price = ₹8000 / 100 = ₹80!', '#34d399', '#10b981');
        break;
      }
      case 'p3_dosa_cart_q9ii': {
        drawBrick(ctx, cx - 170, ry + 140, 340, 56, 'Price ₹50 - Cost ₹10 = ₹40 Margin/Dosa', '#38bdf8', '#38bdf8');
        drawBrick(ctx, cx - 170, ry + 225, 340, 56, 'Need ₹5000 (Rent) + ₹2000 (Profit) = ₹7000', '#fbbf24', '#fbbf24');
        drawBrick(ctx, cx - 170, ry + 310, 340, 56, 'Dosas Needed = 7000 / 40 = 175 Dosas!', '#34d399', '#10b981');
        break;
      }
      case 'p3_odd_fraction_one_third': {
        // 2x2 grid -> n^2 = 4 vs 3n^2 = 12
        for (let r = 0; r < 4; r++) {
          for (let c = 0; c < 4; c++) {
            const isNum = r < 2 && c < 2;
            drawTile(ctx, cx - 120 + c * 62, ry + 140 + r * 62, 54, isNum ? 'n²' : '3n²', isNum ? '#0369a1' : '#0f172a', isNum ? '#38bdf8' : '#a855f7');
          }
        }
        lbl(ctx, 'n² / ((2n)² - n²) = n² / (3n²) = 1 / 3', cx, ry + 435, '#34d399', 18);
        break;
      }
      case 'p3_karim_genie_tree': {
        drawCoin3D(ctx, cx - 150, ry + 220, 34, '7', '#fde047', '#b45309');
        drawArrow(ctx, cx - 108, ry + 220, cx - 58, ry + 220, '#38bdf8');
        drawCoin3D(ctx, cx - 15, ry + 220, 34, '6', '#fde047', '#b45309');
        drawArrow(ctx, cx + 27, ry + 220, cx + 77, ry + 220, '#38bdf8');
        drawCoin3D(ctx, cx + 120, ry + 220, 34, '4', '#fde047', '#b45309');
        drawArrow(ctx, cx + 162, ry + 220, cx + 205, ry + 220, '#f43f5e');
        lbl(ctx, '0!', cx + 225, ry + 220, '#f43f5e', 24);
        lbl(ctx, '7 -> 14-8=6 -> 12-8=4 -> 8-8=0', cx, ry + 320, '#fbbf24', 16);
        break;
      }
      case 'p3_genie_fee_formula': {
        drawBrick(ctx, cx - 185, ry + 140, 370, 62, 'Karim Profits:  2x - c > x  ==>  c < x', '#34d399', '#10b981');
        drawBrick(ctx, cx - 185, ry + 240, 370, 62, 'Fixed Point:  c = x  (Coins Unchanged)', '#38bdf8', '#38bdf8');
        drawBrick(ctx, cx - 185, ry + 340, 370, 62, 'Genie Takes All (3 Rnds):  c = 8x / 7', '#fda4af', '#f43f5e');
        break;
      }
      case 'p3_ch6_summary_toolkit': {
        const gems = [
          { t: '1. Tricks: 100M + 165 + D', c: '#38bdf8' },
          { t: '2. Pyramids: a+2b+c & a+3b+3c+d', c: '#fbbf24' },
          { t: '3. Calendar 4a+16 & Prod qp × r', c: '#10b981' },
          { t: '4. Divisibility: 9, 11, 37, 1001', c: '#a855f7' },
          { t: '5. Word Models: Ponds, Ages, Dosa, Genie', c: '#34d399' },
        ];
        gems.forEach((g, i) => {
          const sp = clamp(p * 1.4 - i * 0.14, 0, 1);
          if (sp <= 0) return;
          drawBrick(ctx, rx + 40, ry + 115 + i * 85, 430 * sp, 56, sp > 0.4 ? g.t : '', '#f8fafc', g.c);
        });
        break;
      }
      default:
        drawCoin3D(ctx, cx, cy, 48, 'x', '#7dd3fc', '#0284c7');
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
