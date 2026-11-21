#!/usr/bin/env python3
"""
1920x1080 (1280x720 logical, 1.5x HiDPI) Pure Blackboard Geometry & Live Dissection Engine for
Class 8 Maths (Part-II) Chapter 7: Area.
- Pure #000000 black board, ZERO card/box borders around text.
- Full-Screen-to-Side Concept Diagram Animation on CONCEPT & SUMMARY slides.
- Live cutting, sliding, rotating & mirror-reflection animations directly on #000000.
- 40/40 unique geometry diagrams (0 template reuse, 0 useless bars).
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

  function drawPoly(ctx, pts, fillCol, strokeCol, lw, dash) {
    ctx.save();
    if (dash) ctx.setLineDash(dash);
    ctx.beginPath();
    pts.forEach((pt, i) => i === 0 ? ctx.moveTo(pt[0], pt[1]) : ctx.lineTo(pt[0], pt[1]));
    ctx.closePath();
    if (fillCol) { ctx.fillStyle = fillCol; ctx.fill(); }
    if (strokeCol) { ctx.strokeStyle = strokeCol; ctx.lineWidth = lw || 2.2; ctx.stroke(); }
    ctx.restore();
  }

  function drawSeg(ctx, x1, y1, x2, y2, col, lw, dash) {
    ctx.save();
    if (dash) ctx.setLineDash(dash);
    ctx.strokeStyle = col || '#fbbf24';
    ctx.lineWidth = lw || 2;
    ctx.beginPath(); ctx.moveTo(x1, y1); ctx.lineTo(x2, y2); ctx.stroke();
    ctx.restore();
  }

  function drawRightAngle(ctx, vx, vy, dx, dy, col) {
    ctx.save();
    ctx.strokeStyle = col || '#fbbf24'; ctx.lineWidth = 1.6;
    ctx.beginPath();
    ctx.moveTo(vx + dx, vy); ctx.lineTo(vx + dx, vy + dy); ctx.lineTo(vx, vy + dy);
    ctx.stroke();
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
      case 'p1_square_4_puzzle': {
        const s = 230, x0 = cx - s / 2, y0 = cy - s / 2 - 20;
        drawPoly(ctx, [[x0, y0], [x0 + s, y0], [x0 + s, y0 + s], [x0, y0 + s]], 'rgba(56,189,248,0.12)', '#38bdf8', 2.5);
        const tab = 28 * p;
        ctx.strokeStyle = '#fbbf24'; ctx.lineWidth = 2.5;
        ctx.beginPath();
        ctx.moveTo(x0 + s / 2, y0); ctx.lineTo(x0 + s / 2, y0 + s * 0.25);
        ctx.lineTo(x0 + s / 2 + tab, y0 + s * 0.25); ctx.lineTo(x0 + s / 2 + tab, y0 + s * 0.45);
        ctx.lineTo(x0 + s / 2, y0 + s * 0.45); ctx.lineTo(x0 + s / 2, y0 + s * 0.55);
        ctx.lineTo(x0 + s / 2 - tab, y0 + s * 0.55); ctx.lineTo(x0 + s / 2 - tab, y0 + s * 0.75);
        ctx.lineTo(x0 + s / 2, y0 + s * 0.75); ctx.lineTo(x0 + s / 2, y0 + s);
        ctx.moveTo(x0, y0 + s / 2); ctx.lineTo(x0 + s * 0.25, y0 + s / 2);
        ctx.lineTo(x0 + s * 0.25, y0 + s / 2 - tab); ctx.lineTo(x0 + s * 0.45, y0 + s / 2 - tab);
        ctx.lineTo(x0 + s * 0.45, y0 + s / 2); ctx.lineTo(x0 + s * 0.55, y0 + s / 2);
        ctx.lineTo(x0 + s * 0.55, y0 + s / 2 + tab); ctx.lineTo(x0 + s * 0.75, y0 + s / 2 + tab);
        ctx.lineTo(x0 + s * 0.75, y0 + s / 2); ctx.lineTo(x0 + s, y0 + s / 2);
        ctx.stroke();
        lbl(ctx, '4 Equal-Area Puzzle Quarters (Loss = Gain)', cx, y0 + s + 40, '#34d399', 15);
        break;
      }
      case 'p1_rangoli_unit_squares': {
        const u = 32;
        const r1x = rx + 65, r1y = ry + 135;
        for (let r = 0; r < 7; r++) for (let c = 0; c < 4; c++) {
          if ((r * 4 + c) / 28 <= p) drawPoly(ctx, [[r1x + c * u, r1y + r * u], [r1x + (c + 1) * u, r1y + r * u], [r1x + (c + 1) * u, r1y + (r + 1) * u], [r1x + c * u, r1y + (r + 1) * u]], 'rgba(236,72,153,0.35)', '#f472b6', 1.2);
        }
        drawSeg(ctx, r1x, r1y + 7 * u, r1x + 4 * u, r1y, '#fbbf24', 2.4);
        lbl(ctx, '4 × 7 = 28 cm² (∆ = 14)', r1x + 2 * u, r1y + 7 * u + 28, '#f472b6', 14);

        const r2x = rx + 280, r2y = ry + 120;
        for (let r = 0; r < 8; r++) for (let c = 0; c < 3; c++) {
          if ((r * 3 + c) / 24 <= p) drawPoly(ctx, [[r2x + c * u, r2y + r * u], [r2x + (c + 1) * u, r2y + r * u], [r2x + (c + 1) * u, r2y + (r + 1) * u], [r2x + c * u, r2y + (r + 1) * u]], 'rgba(16,185,129,0.35)', '#34d399', 1.2);
        }
        lbl(ctx, '3 × 8 = 24 cm²', r2x + 1.5 * u, r2y + 8 * u + 28, '#34d399', 14);
        break;
      }
      case 'p1_perim_vs_area_counter': {
        drawPoly(ctx, [[cx - 180, ry + 150], [cx + 180, ry + 150], [cx + 180, ry + 184], [cx - 180, ry + 184]], 'rgba(244,63,94,0.28)', '#f43f5e', 2.4);
        lbl(ctx, '12 × 1 Strip: P = 26 cm  |  Area = 12 cm²', cx, ry + 215, '#fda4af', 15);
        drawPoly(ctx, [[cx - 75, ry + 275], [cx + 75, ry + 275], [cx + 75, ry + 425], [cx - 75, ry + 425]], 'rgba(16,185,129,0.28)', '#10b981', 2.4);
        lbl(ctx, '4 × 4 Square: P = 16 cm  |  Area = 16 cm²', cx, ry + 455, '#34d399', 15);
        break;
      }
      case 'p1_fig71_q1_missing': {
        drawPoly(ctx, [[rx + 120, ry + 100], [rx + 185, ry + 100], [rx + 185, ry + 210], [rx + 120, ry + 210]], 'rgba(56,189,248,0.2)', '#38bdf8', 2);
        lbl(ctx, '28 in²', rx + 152, ry + 155, '#38bdf8', 13);
        drawPoly(ctx, [[rx + 185, ry + 160], [rx + 295, ry + 160], [rx + 295, ry + 210], [rx + 185, ry + 210]], 'rgba(16,185,129,0.2)', '#10b981', 2);
        lbl(ctx, '21 in² (7 in)', rx + 240, ry + 185, '#34d399', 12);
        drawPoly(ctx, [[rx + 75, ry + 210], [rx + 185, ry + 210], [rx + 185, ry + 290], [rx + 75, ry + 290]], 'rgba(251,191,36,0.2)', '#fbbf24', 2);
        lbl(ctx, '35 in²', rx + 130, ry + 250, '#fbbf24', 13);
        drawPoly(ctx, [[rx + 185, ry + 210], [rx + 220, ry + 210], [rx + 220, ry + 320], [rx + 185, ry + 320]], 'rgba(168,85,247,0.25)', '#a855f7', 2);
        lbl(ctx, '14', rx + 202, ry + 265, '#c084fc', 12);
        lbl(ctx, '(i) ? = 2 in   |   (ii) Bottom ? = 1 m (50 - 40 = 10 m²)', cx, ry + 420, '#34d399', 14);
        break;
      }
      case 'p1_park_path_shift': {
        const ox = cx - 170, oy = ry + 140, ow = 340, oh = 240;
        drawPoly(ctx, [[ox, oy], [ox + ow, oy], [ox + ow, oy + oh], [ox, oy + oh]], 'rgba(251,191,36,0.25)', '#fbbf24', 2.4);
        const shift = 35 * Math.sin(p * Math.PI);
        const ix = ox + 55 + shift, iy = oy + 45;
        drawPoly(ctx, [[ix, iy], [ix + 210, iy], [ix + 210, iy + 145], [ix, iy + 145]], '#052e16', '#34d399', 2.4);
        lbl(ctx, 'EFGH Park (Shifting)', ix + 105, iy + 72, '#34d399', 14);
        lbl(ctx, 'Path Area = Area(ABCD) - Area(EFGH) [UNCHANGED!]', cx, oy + oh + 45, '#fbbf24', 14);
        break;
      }
      case 'p1_crosspath_14_12': {
        const px = cx - 160, py = ry + 150, pw = 320, ph = 250;
        drawPoly(ctx, [[px, py], [px + pw, py], [px + pw, py + ph], [px, py + ph]], 'rgba(56,189,248,0.1)', '#38bdf8', 2.2);
        drawPoly(ctx, [[px, py + 105], [px + pw, py + 105], [px + pw, py + 145], [px, py + 145]], 'rgba(251,191,36,0.3)', '#fbbf24', 1.8);
        drawPoly(ctx, [[px + 140, py], [px + 180, py], [px + 180, py + ph], [px + 140, py + ph]], 'rgba(16,185,129,0.3)', '#10b981', 1.8);
        drawPoly(ctx, [[px + 140, py + 105], [px + 180, py + 105], [px + 180, py + 145], [px + 140, py + 145]], 'rgba(244,63,94,0.55)', '#f43f5e', 2.2);
        lbl(ctx, '14 m', cx, py - 18, '#38bdf8', 14);
        lbl(ctx, '12 m', px - 25, py + ph / 2, '#38bdf8', 14);
        lbl(ctx, 'Subtract red overlap w² once! -> 26w - w²', cx, py + ph + 40, '#fda4af', 14);
        break;
      }
      case 'p1_spiral_tube_20': {
        ctx.save();
        ctx.strokeStyle = '#f43f5e'; ctx.lineWidth = 14; ctx.lineCap = 'square';
        ctx.beginPath();
        const x = cx - 130, y = ry + 130;
        ctx.moveTo(x, y); ctx.lineTo(x + 260, y); ctx.lineTo(x + 260, y + 260);
        ctx.lineTo(x + 10, y + 260); ctx.lineTo(x + 10, y + 60);
        ctx.lineTo(x + 200, y + 60); ctx.lineTo(x + 200, y + 200);
        ctx.lineTo(x + 70, y + 200); ctx.lineTo(x + 70, y + 125); ctx.lineTo(x + 140, y + 125);
        ctx.stroke();
        ctx.restore();
        lbl(ctx, '100 - 7 corner overlaps = 93 sq. units', cx, ry + 465, '#34d399', 15);
        break;
      }
      case 'p1_q5_q6_square_hole': {
        const s = 140, x0 = cx - s / 2, y0 = ry + 170;
        const spread = 35 * p;
        drawPoly(ctx, [[x0 - spread, y0 - spread], [x0 + s / 2 - spread, y0 - spread], [x0 + s / 2 - spread, y0 + s / 2 - spread], [x0 - spread, y0 + s / 2 - spread]], 'rgba(56,189,248,0.35)', '#38bdf8', 2);
        drawPoly(ctx, [[x0 + s / 2 + spread, y0 - spread], [x0 + s + spread, y0 - spread], [x0 + s + spread, y0 + s / 2 - spread], [x0 + s / 2 + spread, y0 + s / 2 - spread]], 'rgba(16,185,129,0.35)', '#10b981', 2);
        drawPoly(ctx, [[x0 - spread, y0 + s / 2 + spread], [x0 + s / 2 - spread, y0 + s / 2 + spread], [x0 + s / 2 - spread, y0 + s + spread], [x0 - spread, y0 + s + spread]], 'rgba(251,191,36,0.35)', '#fbbf24', 2);
        drawPoly(ctx, [[x0 + s / 2 + spread, y0 + s / 2 + spread], [x0 + s + spread, y0 + s / 2 + spread], [x0 + s + spread, y0 + s + spread], [x0 + s / 2 + spread, y0 + s + spread]], 'rgba(168,85,247,0.35)', '#a855f7', 2);
        lbl(ctx, '4 Pieces Rearranged -> Larger Square with Hole!', cx, ry + 430, '#fbbf24', 14);
        break;
      }

      // ==================== PART 2 ====================
      case 'p2_triangles_in_rect': {
        const x0 = cx - 160, y0 = ry + 150, w = 320, h = 210;
        drawPoly(ctx, [[x0, y0], [x0 + w, y0], [x0 + w, y0 + h], [x0, y0 + h]], 'rgba(148,163,184,0.08)', '#94a3b8', 2);
        const px = x0 + 90 + 130 * Math.sin(p * Math.PI * 0.5);
        drawPoly(ctx, [[x0, y0 + h], [x0 + w, y0 + h], [px, y0]], 'rgba(56,189,248,0.3)', '#38bdf8', 2.6);
        drawSeg(ctx, px, y0, px, y0 + h, '#fbbf24', 2, [5, 4]);
        drawRightAngle(ctx, px, y0 + h, 12, -12, '#fbbf24');
        lbl(ctx, 'A', x0 - 14, y0 - 10, '#cbd5e1', 14); lbl(ctx, 'B', x0 + w + 14, y0 - 10, '#cbd5e1', 14);
        lbl(ctx, 'D', x0 - 14, y0 + h + 12, '#cbd5e1', 14); lbl(ctx, 'C', x0 + w + 14, y0 + h + 12, '#cbd5e1', 14);
        lbl(ctx, 'X', px, y0 - 16, '#fbbf24', 15);
        lbl(ctx, 'Area(∆XDC) = ½ × 5 × 4 = 10 sq. units', cx, y0 + h + 45, '#34d399', 15);
        break;
      }
      case 'p2_obtuse_triangle_proof': {
        const dx = rx + 95, dy = ry + 390, bx = rx + 220, cx2 = rx + 430, ax = rx + 110, ay = ry + 165;
        drawSeg(ctx, dx, dy, bx, dy, '#94a3b8', 2, [5, 4]);
        drawSeg(ctx, ax, ay, dx, dy, '#fbbf24', 2.4, [5, 4]);
        drawRightAngle(ctx, dx, dy, 12, -12, '#fbbf24');
        drawPoly(ctx, [[bx, dy], [cx2, dy], [ax, ay]], 'rgba(16,185,129,0.28)', '#10b981', 2.8);
        lbl(ctx, 'A', ax, ay - 16, '#34d399', 15); lbl(ctx, 'D', dx - 14, dy + 14, '#fbbf24', 14);
        lbl(ctx, 'B', bx, dy + 16, '#f8fafc', 14); lbl(ctx, 'C', cx2 + 12, dy + 14, '#f8fafc', 14);
        lbl(ctx, 'h', ax - 24, (ay + dy) / 2, '#fbbf24', 15);
        lbl(ctx, '½ h(DC - DB) = ½ h × BC (ALL Triangles!)', cx, ry + 465, '#34d399', 15);
        break;
      }
      case 'p2_double_altitude_by': {
        const bx = rx + 95, by = ry + 390, cx2 = rx + 415, ax = rx + 215, ay = ry + 160;
        drawPoly(ctx, [[bx, by], [cx2, by], [ax, ay]], 'rgba(56,189,248,0.22)', '#38bdf8', 2.6);
        drawSeg(ctx, ax, ay, ax, by, '#fbbf24', 2.2, [5, 4]);
        drawRightAngle(ctx, ax, by, 12, -12, '#fbbf24');
        drawSeg(ctx, bx, by, ax + 68, ay + 78, '#f43f5e', 2.4);
        lbl(ctx, 'BC = 5', (bx + cx2) / 2, by + 22, '#38bdf8', 14);
        lbl(ctx, 'AX = 3', ax - 32, (ay + by) / 2, '#fbbf24', 14);
        lbl(ctx, 'AC = 4', cx2 - 55, (ay + by) / 2 - 25, '#10b981', 14);
        lbl(ctx, 'BY = 3.75', (bx + ax + 68) / 2 - 10, (by + ay + 78) / 2 - 14, '#f43f5e', 14);
        break;
      }
      case 'p2_rect_diagonals_4': {
        const x0 = cx - 165, y0 = ry + 160, w = 330, h = 210;
        drawPoly(ctx, [[x0, y0], [x0 + w, y0], [x0 + w, y0 + h], [x0, y0 + h]], 'rgba(56,189,248,0.1)', '#38bdf8', 2.4);
        drawSeg(ctx, x0, y0, x0 + w, y0 + h, '#fbbf24', 2);
        drawSeg(ctx, x0 + w, y0, x0, y0 + h, '#fbbf24', 2);
        lbl(ctx, '1', x0 + 65, y0 + h / 2, '#38bdf8', 18);
        lbl(ctx, '2', x0 + w / 2, y0 + 48, '#10b981', 18);
        lbl(ctx, '3', x0 + w - 65, y0 + h / 2, '#38bdf8', 18);
        lbl(ctx, '4', x0 + w / 2, y0 + h - 48, '#10b981', 18);
        lbl(ctx, 'O', x0 + w / 2, y0 + h / 2 - 18, '#fbbf24', 14);
        lbl(ctx, 'All 4 Triangles = ¼ Area(ABCD) [Equal Areas!]', cx, y0 + h + 45, '#34d399', 15);
        break;
      }
      case 'p2_parallel_mirror_min_perim': {
        const ly = ry + 260, by = ry + 410, cy2 = ry + 110;
        const bx = cx - 120, cx3 = cx + 120;
        drawSeg(ctx, rx + 50, ly, rx + 460, ly, '#fbbf24', 2.4);
        lbl(ctx, 'Mirror Line l || BC', rx + 390, ly - 18, '#fbbf24', 13);
        drawPoly(ctx, [[bx, by], [cx3, by], [cx, ly]], 'rgba(16,185,129,0.28)', '#10b981', 2.6);
        drawSeg(ctx, cx, ly, cx3, cy2, '#38bdf8', 2.2, [5, 4]);
        drawSeg(ctx, cx3, by, cx3, cy2, '#94a3b8', 1.6, [4, 4]);
        lbl(ctx, 'B', bx - 14, by + 12, '#f8fafc', 14); lbl(ctx, 'C', cx3 + 14, by + 12, '#f8fafc', 14);
        lbl(ctx, "C'", cx3 + 14, cy2 - 8, '#38bdf8', 14); lbl(ctx, 'A', cx - 14, ly - 16, '#34d399', 15);
        lbl(ctx, 'Straight Line BC\' -> Minimum Perimeter!', cx, by + 45, '#34d399', 15);
        break;
      }
      case 'p2_fig72_q1_three_tri': {
        drawPoly(ctx, [[rx + 60, ry + 250], [rx + 180, ry + 250], [rx + 120, ry + 150]], 'rgba(56,189,248,0.25)', '#38bdf8', 2.2);
        lbl(ctx, '(i) ½×4×3 = 6 cm²', rx + 120, ry + 275, '#38bdf8', 13);
        drawPoly(ctx, [[rx + 260, ry + 250], [rx + 430, ry + 250], [rx + 310, ry + 145]], 'rgba(16,185,129,0.25)', '#10b981', 2.2);
        lbl(ctx, '(ii) ½×5×3.2 = 8 cm²', rx + 345, ry + 275, '#34d399', 13);
        drawPoly(ctx, [[cx - 60, ry + 480], [cx + 60, ry + 480], [cx - 60, ry + 340]], 'rgba(168,85,247,0.25)', '#a855f7', 2.2);
        drawRightAngle(ctx, cx - 60, ry + 480, 14, -14, '#fbbf24');
        lbl(ctx, '(iii) ½×3×4 = 6 cm²', cx, ry + 505, '#c084fc', 13);
        break;
      }
      case 'p2_fig72_q2_q3': {
        drawPoly(ctx, [[rx + 80, ry + 260], [rx + 250, ry + 260], [rx + 115, ry + 140]], 'rgba(56,189,248,0.22)', '#38bdf8', 2.4);
        lbl(ctx, 'Q2: BC=6, AX=4, AC=8 -> BY = 3', cx, ry + 290, '#38bdf8', 14);
        drawPoly(ctx, [[cx - 90, ry + 480], [cx + 90, ry + 480], [cx, ry + 340]], 'rgba(16,185,129,0.22)', '#10b981', 2.4);
        drawSeg(ctx, cx, ry + 340, cx, ry + 480, '#fbbf24', 2);
        lbl(ctx, '24', cx - 32, ry + 435, '#34d399', 15); lbl(ctx, '24', cx + 32, ry + 435, '#34d399', 15);
        lbl(ctx, 'Q3: Area(∆SUB) = 24 + 24 = 48 sq. units', cx, ry + 515, '#fbbf24', 14);
        break;
      }
      case 'p2_sulba_rect_tri': {
        drawPoly(ctx, [[rx + 70, ry + 160], [rx + 230, ry + 160], [rx + 230, ry + 250], [rx + 70, ry + 250]], 'rgba(56,189,248,0.22)', '#38bdf8', 2.2);
        drawArrow(ctx, rx + 250, ry + 205, rx + 300, ry + 205, '#fbbf24');
        drawPoly(ctx, [[rx + 320, ry + 250], [rx + 460, ry + 250], [rx + 390, ry + 110]], 'rgba(56,189,248,0.22)', '#38bdf8', 2.2);
        lbl(ctx, 'Q4: Rect l×b  -->  Triangle (base l, height 2b)', cx, ry + 290, '#38bdf8', 13);
        drawPoly(ctx, [[rx + 70, ry + 450], [rx + 230, ry + 450], [rx + 150, ry + 330]], 'rgba(16,185,129,0.22)', '#10b981', 2.2);
        drawArrow(ctx, rx + 250, ry + 390, rx + 300, ry + 390, '#fbbf24');
        drawPoly(ctx, [[rx + 320, ry + 390], [rx + 470, ry + 390], [rx + 470, ry + 450], [rx + 320, ry + 450]], 'rgba(16,185,129,0.22)', '#10b981', 2.2);
        lbl(ctx, 'Q5: Triangle (b, h)  -->  Rect b × (h/2)', cx, ry + 485, '#34d399', 13);
        break;
      }
      case 'p2_three_squares_red_blue': {
        const s = 125, x0 = cx - s, y0 = ry + 140;
        drawPoly(ctx, [[x0, y0 + s], [x0 + s, y0 + s], [x0 + s, y0 + 2 * s], [x0, y0 + 2 * s]], 'rgba(148,163,184,0.08)', '#cbd5e1', 2);
        drawPoly(ctx, [[x0 + s, y0 + s], [x0 + 2 * s, y0 + s], [x0 + 2 * s, y0 + 2 * s], [x0 + s, y0 + 2 * s]], 'rgba(148,163,184,0.08)', '#cbd5e1', 2);
        drawPoly(ctx, [[x0 + s, y0], [x0 + 2 * s, y0], [x0 + 2 * s, y0 + s], [x0 + s, y0 + s]], 'rgba(148,163,184,0.08)', '#cbd5e1', 2);
        drawPoly(ctx, [[x0, y0 + 2 * s], [x0 + s, y0 + 2 * s], [x0 + s, y0]], 'rgba(239,68,68,0.5)', '#ef4444', 2);
        drawPoly(ctx, [[x0, y0 + s], [x0 + s / 2, y0 + s], [x0, y0 + 2 * s]], 'rgba(59,130,246,0.55)', '#3b82f6', 2);
        lbl(ctx, 'Red = s² = 49  |  Blue = ¼ s² = 12.25', cx, y0 + 2 * s + 40, '#fbbf24', 15);
        break;
      }
      case 'p2_q7_q8_midpoint_gopal': {
        drawPoly(ctx, [[cx - 90, ry + 260], [cx + 90, ry + 260], [cx, ry + 115]], 'rgba(56,189,248,0.16)', '#38bdf8', 2.2);
        drawPoly(ctx, [[cx - 45, ry + 187], [cx + 45, ry + 187], [cx, ry + 115]], 'rgba(251,191,36,0.38)', '#fbbf24', 2.2);
        drawSeg(ctx, cx + 45, ry + 187, cx - 90, ry + 260, '#10b981', 1.8, [4, 4]);
        lbl(ctx, 'Q7: Area(∆XMN) = ¼ Area(∆XYZ)', cx, ry + 290, '#fbbf24', 14);
        drawSeg(ctx, rx + 70, ry + 390, rx + 440, ry + 390, '#38bdf8', 3);
        lbl(ctx, 'River', rx + 400, ry + 375, '#38bdf8', 13);
        drawSeg(ctx, rx + 120, ry + 480, rx + 340, ry + 340, '#34d399', 2.2, [5, 4]);
        drawSeg(ctx, rx + 120, ry + 480, rx + 265, ry + 390, '#fbbf24', 2.6);
        drawSeg(ctx, rx + 265, ry + 390, rx + 340, ry + 440, '#fbbf24', 2.6);
        lbl(ctx, 'H', rx + 108, ry + 485, '#f8fafc', 13); lbl(ctx, 'T', rx + 355, ry + 445, '#f8fafc', 13);
        lbl(ctx, "T'", rx + 355, ry + 335, '#34d399', 13);
        lbl(ctx, 'Q8: Shortest Path H -> P -> T', cx, ry + 520, '#34d399', 14);
        break;
      }

      // ==================== PART 3 ====================
      case 'p3_polygon_triangulation': {
        const pts = [[cx - 120, ry + 180], [cx + 80, ry + 145], [cx + 155, ry + 295], [cx + 30, ry + 415], [cx - 140, ry + 345]];
        drawPoly(ctx, pts, 'rgba(56,189,248,0.16)', '#38bdf8', 2.6);
        if (p > 0.3) drawSeg(ctx, pts[0][0], pts[0][1], pts[2][0], pts[2][1], '#fbbf24', 2.2, [5, 4]);
        if (p > 0.6) drawSeg(ctx, pts[0][0], pts[0][1], pts[3][0], pts[3][1], '#10b981', 2.2, [5, 4]);
        lbl(ctx, 'Pentagon -> 3 Triangles (n - 2)', cx, ry + 465, '#34d399', 15);
        break;
      }
      case 'p3_fig73_q1_q2': {
        drawPoly(ctx, [[rx + 70, ry + 190], [rx + 420, ry + 145], [rx + 440, ry + 190], [rx + 100, ry + 240]], 'rgba(56,189,248,0.2)', '#38bdf8', 2.2);
        drawSeg(ctx, rx + 70, ry + 190, rx + 440, ry + 190, '#fbbf24', 2);
        lbl(ctx, 'Q1: ½ × 22 × (3 + 3) = 66 cm²', cx, ry + 265, '#38bdf8', 14);
        const gx = cx - 135, gy = ry + 320, gw = 270, gh = 150;
        drawPoly(ctx, [[gx, gy], [gx + gw, gy], [gx + gw, gy + gh], [gx, gy + gh]], 'rgba(148,163,184,0.1)', '#cbd5e1', 2);
        drawPoly(ctx, [[gx, gy + 90], [gx + 150, gy], [gx + gw, gy + gh], [gx, gy + gh]], 'rgba(16,185,129,0.38)', '#10b981', 2.2);
        lbl(ctx, 'Q2: 180 - 106 = 74 cm²', cx, gy + gh + 32, '#34d399', 15);
        break;
      }
      case 'p3_fig73_q3_q4_q5': {
        const hx = cx, hy = ry + 205, hr = 90;
        const hpts = [];
        for (let k = 0; k < 6; k++) hpts.push([hx + hr * Math.cos(k * Math.PI / 3), hy + hr * Math.sin(k * Math.PI / 3)]);
        drawPoly(ctx, hpts, 'rgba(168,85,247,0.18)', '#a855f7', 2.4);
        hpts.forEach(pt => drawSeg(ctx, hx, hy, pt[0], pt[1], '#fbbf24', 1.5));
        lbl(ctx, 'Q3: 6 Equilateral ∆s', cx, hy + hr + 24, '#c084fc', 14);
        const bx = cx - 100, by = ry + 345, bw = 200, bh = 130;
        drawPoly(ctx, [[bx, by], [bx + bw, by], [bx + bw, by + bh], [bx, by + bh]], 'rgba(148,163,184,0.08)', '#cbd5e1', 2);
        drawPoly(ctx, [[bx, by], [bx + bw, by], [bx + 135, by + 75]], 'rgba(56,189,248,0.45)', '#38bdf8', 1.8);
        drawPoly(ctx, [[bx, by + bh], [bx + bw, by + bh], [bx + 135, by + 75]], 'rgba(56,189,248,0.45)', '#38bdf8', 1.8);
        lbl(ctx, 'Q4: Blue = ½ Rectangle  |  Q5: Midpoint Quad = ½', cx, by + bh + 32, '#34d399', 13);
        break;
      }
      case 'p3_parallelogram_dissection': {
        const x0 = cx - 150, y0 = ry + 180, b = 230, h = 150, tilt = 65;
        drawPoly(ctx, [[x0 + tilt, y0], [x0 + tilt + b, y0], [x0 + b, y0 + h], [x0, y0 + h]], 'rgba(56,189,248,0.12)', '#38bdf8', 2.2);
        const slide = b * p;
        drawPoly(ctx, [[x0 + tilt + slide, y0], [x0 + tilt + slide, y0 + h], [x0 + slide, y0 + h]], 'rgba(251,191,36,0.42)', '#fbbf24', 2.4);
        lbl(ctx, '∆AXD slides to ∆BYC (RHS) -> Rect = b × h', cx, y0 + h + 45, '#34d399', 14);
        break;
      }
      case 'p3_fig74_q1_seven_pgrams': {
        for (let i = 0; i < 4; i++) {
          const px = rx + 50 + i * 110, py = ry + 160, tlt = (i - 1) * 28;
          drawPoly(ctx, [[px + tlt, py], [px + tlt + 70, py], [px + 70, py + 75], [px, py + 75]], 'rgba(56,189,248,0.22)', i === 1 ? '#34d399' : '#38bdf8', 2);
        }
        drawPoly(ctx, [[cx - 120, ry + 320], [cx - 50, ry + 320], [cx + 80, ry + 395], [cx + 10, ry + 395]], 'rgba(244,63,94,0.25)', '#f43f5e', 2.2);
        lbl(ctx, 'All 7 Areas = 12  |  Min P = (d) Upright  |  Max P = (g)', cx, ry + 455, '#fbbf24', 14);
        break;
      }
      case 'p3_fig74_q2_four_pgrams': {
        const list = [
          { t: '(i) 7 × 4 = 28 cm²', x: rx + 130, y: ry + 200, c: '#38bdf8' },
          { t: '(ii) 5 × 3 = 15 cm²', x: rx + 370, y: ry + 200, c: '#10b981' },
          { t: '(iii) 4.8 × 5 = 24 cm²', x: rx + 130, y: ry + 390, c: '#fbbf24' },
          { t: '(iv) 4.4 × 2 = 8.8 cm²', x: rx + 370, y: ry + 390, c: '#a855f7' },
        ];
        list.forEach(it => {
          drawPoly(ctx, [[it.x - 65, it.y - 45], [it.x + 85, it.y - 45], [it.x + 55, it.y + 35], [it.x - 95, it.y + 35]], it.c + '33', it.c, 2.2);
          lbl(ctx, it.t, it.x, it.y + 62, it.c, 14);
        });
        break;
      }
      case 'p3_fig74_q3_q4': {
        drawPoly(ctx, [[cx - 90, ry + 135], [cx + 140, ry + 135], [cx + 80, ry + 265], [cx - 150, ry + 265]], 'rgba(56,189,248,0.2)', '#38bdf8', 2.4);
        drawSeg(ctx, cx + 60, ry + 135, cx + 60, ry + 265, '#fbbf24', 2, [4, 4]);
        lbl(ctx, 'Q3: Area = 12 × 6 = 72  ==>  QN = 72 / 7.6 ≈ 9.47 cm', cx, ry + 298, '#fbbf24', 14);
        drawPoly(ctx, [[cx - 100, ry + 350], [cx + 80, ry + 350], [cx + 80, ry + 480], [cx - 100, ry + 480]], 'rgba(16,185,129,0.2)', '#10b981', 2.2);
        drawPoly(ctx, [[cx - 100, ry + 480], [cx + 80, ry + 480], [cx + 140, ry + 375], [cx - 40, ry + 375]], 'rgba(244,63,94,0.2)', '#f43f5e', 2.2);
        lbl(ctx, 'Q4: Upright Rect (20 cm²) > Slanted ||gram', cx, ry + 515, '#34d399', 14);
        break;
      }
      case 'p3_fig74_q5_q8_dissect': {
        drawPoly(ctx, [[cx - 110, ry + 330], [cx + 110, ry + 330], [cx, ry + 150]], 'rgba(251,191,36,0.22)', '#fbbf24', 2.4);
        drawSeg(ctx, cx, ry + 150, cx, ry + 330, '#38bdf8', 2.2);
        drawRightAngle(ctx, cx, ry + 330, 12, -12, '#38bdf8');
        lbl(ctx, 'Cut Isosceles ∆ along Altitude -> Flip 180° -> Rectangle!', cx, ry + 385, '#34d399', 14);
        lbl(ctx, 'Width = b/2,  Height = h  ==>  Area = ½ bh', cx, ry + 425, '#fbbf24', 15);
        break;
      }
      case 'p3_fig74_q9_eq_vs_sq': {
        drawPoly(ctx, [[rx + 75, ry + 340], [rx + 215, ry + 340], [rx + 145, ry + 218]], 'rgba(56,189,248,0.25)', '#38bdf8', 2.4);
        drawPoly(ctx, [[rx + 145, ry + 218], [rx + 285, ry + 218], [rx + 215, ry + 340]], 'rgba(168,85,247,0.25)', '#a855f7', 2.4);
        lbl(ctx, '2 ∆s = s×h', rx + 175, ry + 375, '#38bdf8', 14);
        drawPoly(ctx, [[rx + 320, ry + 200], [rx + 460, ry + 200], [rx + 460, ry + 340], [rx + 320, ry + 340]], 'rgba(16,185,129,0.28)', '#10b981', 2.4);
        lbl(ctx, 'Square = s²', rx + 390, ry + 375, '#34d399', 14);
        lbl(ctx, 'Since h ≈ 0.866s < s,  Square > 2 Equilateral ∆s!', cx, ry + 445, '#fbbf24', 15);
        break;
      }

      // ==================== PART 4 ====================
      case 'p4_rhombus_dissect_wxyz': {
        const dx = 140, dy = 95;
        drawPoly(ctx, [[cx - 110, cy - 30], [cx - 110 + dx / 2, cy - 30 - dy], [cx - 110 + dx, cy - 30], [cx - 110 + dx / 2, cy - 30 + dy]], 'rgba(244,63,94,0.22)', '#f43f5e', 2.4);
        drawSeg(ctx, cx - 110, cy - 30, cx - 110 + dx, cy - 30, '#fbbf24', 1.8, [4, 4]);
        drawSeg(ctx, cx - 110 + dx / 2, cy - 30 - dy, cx - 110 + dx / 2, cy - 30 + dy, '#fbbf24', 1.8, [4, 4]);
        drawArrow(ctx, cx + 45, cy - 30, cx + 100, cy - 30, '#34d399');
        drawPoly(ctx, [[cx + 115, cy - 30 - dy], [cx + 115 + dx / 2, cy - 30 - dy], [cx + 115 + dx / 2, cy - 30 + dy], [cx + 115, cy - 30 + dy]], 'rgba(16,185,129,0.25)', '#10b981', 2.4);
        lbl(ctx, 'WXYZ: AC × (BD/2) = ½ × d1 × d2', cx, cy + 125, '#fbbf24', 15);
        break;
      }
      case 'p4_rhombus_proof2': {
        drawPoly(ctx, [[cx, ry + 150], [cx + 150, ry + 275], [cx, ry + 400], [cx - 150, ry + 275]], 'rgba(56,189,248,0.22)', '#38bdf8', 2.4);
        drawSeg(ctx, cx - 150, ry + 275, cx + 150, ry + 275, '#fbbf24', 2.2);
        drawSeg(ctx, cx, ry + 150, cx, ry + 400, '#10b981', 2.2);
        drawRightAngle(ctx, cx, ry + 275, 12, -12, '#fbbf24');
        lbl(ctx, '½ BD(AO + CO) = ½ BD × AC', cx, ry + 455, '#34d399', 16);
        break;
      }
      case 'p4_trapezium_rect_2tri': {
        const ax = cx - 90, bx = cx + 90, zx = cx - 175, yx = cx + 175, ty = ry + 185, by = ry + 365;
        drawPoly(ctx, [[ax, ty], [bx, ty], [bx, by], [ax, by]], 'rgba(56,189,248,0.22)', '#38bdf8', 2.2);
        drawPoly(ctx, [[zx, by], [ax, by], [ax, ty]], 'rgba(16,185,129,0.25)', '#10b981', 2.2);
        drawPoly(ctx, [[bx, by], [yx, by], [bx, ty]], 'rgba(251,191,36,0.25)', '#fbbf24', 2.2);
        lbl(ctx, 'a', cx, ty - 16, '#38bdf8', 15); lbl(ctx, 'b', cx, by + 22, '#f8fafc', 15);
        lbl(ctx, 'h', ax + 14, (ty + by) / 2, '#fbbf24', 15);
        lbl(ctx, 'Area = ½ × h × (a + b)', cx, by + 65, '#34d399', 17);
        break;
      }
      case 'p4_slanted_trapezium': {
        const ax = cx - 165, bx = cx - 25, dx = cx - 75, cx2 = cx + 175, ty = ry + 190, by = ry + 360;
        drawPoly(ctx, [[ax, ty], [bx, ty], [cx2, by], [dx, by]], 'rgba(168,85,247,0.22)', '#a855f7', 2.4);
        drawSeg(ctx, bx, ty, bx + (dx - ax), by, '#10b981', 2.2, [5, 4]);
        drawSeg(ctx, ax, ty, ax, by, '#fbbf24', 2, [4, 4]);
        drawSeg(ctx, ax, by, dx, by, '#fbbf24', 1.6, [4, 4]);
        lbl(ctx, 'BG || AD -> ||gram + ∆ = ½ h(a + b)', cx, by + 50, '#34d399', 15);
        break;
      }
      case 'p4_two_trapeziums_pgram': {
        const ty = ry + 190, by = ry + 345;
        drawPoly(ctx, [[cx - 170, ty], [cx - 40, ty], [cx + 20, by], [cx - 210, by]], 'rgba(56,189,248,0.28)', '#38bdf8', 2.4);
        drawPoly(ctx, [[cx - 40, ty], [cx + 150, ty], [cx + 110, by], [cx + 20, by]], 'rgba(251,191,36,0.28)', '#fbbf24', 2.4);
        lbl(ctx, 'a', cx - 105, ty - 16, '#38bdf8', 14); lbl(ctx, 'b', cx + 55, ty - 16, '#fbbf24', 14);
        lbl(ctx, 'b', cx - 95, by + 20, '#38bdf8', 14); lbl(ctx, 'a', cx + 65, by + 20, '#fbbf24', 14);
        lbl(ctx, '2 Copies = Parallelogram h(a+b)  ==>  1 Copy = ½ h(a+b)', cx, by + 65, '#34d399', 14);
        break;
      }
      case 'p4_fig75_q1_q2': {
        drawPoly(ctx, [[cx, ry + 140], [cx + 145, ry + 265], [cx, ry + 390], [cx - 145, ry + 265]], 'rgba(251,191,36,0.22)', '#fbbf24', 2.4);
        drawSeg(ctx, cx - 145, ry + 265, cx + 145, ry + 265, '#38bdf8', 2);
        drawSeg(ctx, cx, ry + 140, cx, ry + 390, '#10b981', 2);
        lbl(ctx, 'd1 = 20 cm', cx + 65, ry + 250, '#38bdf8', 14);
        lbl(ctx, 'd2 = 15 cm', cx - 45, ry + 200, '#10b981', 14);
        lbl(ctx, 'Q1: ½ × 20 × 15 = 150 cm²', cx, ry + 445, '#34d399', 16);
        break;
      }
      case 'p4_fig75_q3_four_figs': {
        lbl(ctx, '(i) ½ × 10 × (7+16) = 115 ft²', cx, ry + 160, '#38bdf8', 16);
        lbl(ctx, '(ii) ½ × 14 × (24+36) = 420 m²', cx, ry + 240, '#10b981', 16);
        lbl(ctx, '(iii) ½ × 10 × (6+14) = 100 in²', cx, ry + 320, '#fbbf24', 16);
        lbl(ctx, '(iv) ½ × 8 × (12+18) = 120 ft²', cx, ry + 400, '#a855f7', 16);
        break;
      }
      case 'p4_fig75_q4_q5_efgh': {
        const ty = ry + 185, by = ry + 365;
        drawPoly(ctx, [[cx - 95, ty], [cx + 95, ty], [cx + 165, by], [cx - 165, by]], 'rgba(56,189,248,0.2)', '#38bdf8', 2.4);
        drawPoly(ctx, [[cx - 130, ty], [cx + 130, ty], [cx + 130, by], [cx - 130, by]], 'rgba(251,191,36,0.12)', '#fbbf24', 2, [5, 4]);
        lbl(ctx, 'I', cx - 144, (ty + by) / 2, '#fbbf24', 15); lbl(ctx, 'J', cx + 144, (ty + by) / 2, '#fbbf24', 15);
        lbl(ctx, 'Rotate ∆DGI & ∆CFJ up -> Exact Rectangle EFGH!', cx, by + 50, '#34d399', 14);
        break;
      }
      case 'p4_fig75_q6_q7_q8': {
        const hx = cx, hy = ry + 235, hr = 115;
        const hpts = [];
        for (let k = 0; k < 6; k++) hpts.push([hx + hr * Math.cos(k * Math.PI / 3), hy + hr * Math.sin(k * Math.PI / 3)]);
        drawPoly(ctx, [hpts[0], hpts[1], hpts[2], hpts[3]], 'rgba(56,189,248,0.3)', '#38bdf8', 2.2);
        drawPoly(ctx, [hpts[3], hpts[4], [hx, hy]], 'rgba(251,191,36,0.35)', '#fbbf24', 2.2);
        drawPoly(ctx, [hpts[0], hpts[3], [hx, hy], hpts[5], hpts[4]], 'rgba(16,185,129,0.25)', '#10b981', 2.2);
        lbl(ctx, 'Q7 Hexagon Ratio:  3 : 1 : 2', cx, hy + hr + 45, '#fbbf24', 17);
        lbl(ctx, 'Q8: ∆ZAY ≅ ∆BAX -> Area(ZYXW) = Area(∆ZWB)', cx, hy + hr + 85, '#34d399', 14);
        break;
      }

      // ==================== PART 5 ====================
      case 'p5_a4_inches_cm': {
        drawPoly(ctx, [[cx - 95, ry + 130], [cx + 95, ry + 130], [cx + 95, ry + 395], [cx - 95, ry + 395]], 'rgba(56,189,248,0.18)', '#38bdf8', 2.4);
        lbl(ctx, '21 cm', cx, ry + 112, '#fbbf24', 15);
        lbl(ctx, '29.7 cm', cx + 135, ry + 262, '#fbbf24', 15);
        lbl(ctx, 'A4 = 623.7 cm²', cx, ry + 262, '#f8fafc', 16);
        lbl(ctx, '1 in = 2.54 cm   |   1 ft = 12 in', cx, ry + 455, '#34d399', 16);
        break;
      }
      case 'p5_sq_inch_to_cm2': {
        drawPoly(ctx, [[cx - 185, ry + 170], [cx - 45, ry + 170], [cx - 45, ry + 310], [cx - 185, ry + 310]], 'rgba(251,191,36,0.25)', '#fbbf24', 2.4);
        lbl(ctx, '1 in × 1 in', cx - 115, ry + 240, '#fde047', 15);
        lbl(ctx, '=', cx, ry + 240, '#f8fafc', 22);
        drawPoly(ctx, [[cx + 45, ry + 170], [cx + 185, ry + 170], [cx + 185, ry + 310], [cx + 45, ry + 310]], 'rgba(16,185,129,0.25)', '#10b981', 2.4);
        lbl(ctx, '2.54 × 2.54 cm', cx + 115, ry + 240, '#34d399', 14);
        lbl(ctx, '1 in² = 6.4516 cm²   |   161.29 cm² = 25 in²', cx, ry + 395, '#38bdf8', 15);
        break;
      }
      case 'p5_land_units_scale': {
        lbl(ctx, '1 ft² = 12 × 12 = 144 in²', cx, ry + 170, '#38bdf8', 18);
        lbl(ctx, '1 acre = 43,560 ft²', cx, ry + 250, '#10b981', 18);
        lbl(ctx, '1 km² = 1000 × 1000 = 1,000,000 m²', cx, ry + 330, '#fbbf24', 18);
        lbl(ctx, 'Regional: bigha, gaj, katha, dhur, cent, ankanam', cx, ry + 410, '#c084fc', 14);
        break;
      }
      case 'p5_ch7_summary_sheet': {
        lbl(ctx, '1. Triangle = ½ × base × height', cx, ry + 145, '#38bdf8', 16);
        lbl(ctx, '2. Any Polygon = Sum of Triangles', cx, ry + 215, '#10b981', 16);
        lbl(ctx, '3. Parallelogram = base × height', cx, ry + 285, '#fbbf24', 16);
        lbl(ctx, '4. Rhombus = ½ × d1 × d2', cx, ry + 355, '#c084fc', 16);
        lbl(ctx, '5. Trapezium = ½ × h × (a + b)', cx, ry + 425, '#34d399', 16);
        break;
      }
      default:
        drawPoly(ctx, [[cx - 60, cy - 60], [cx + 60, cy - 60], [cx + 60, cy + 60], [cx - 60, cy + 60]], 'rgba(56,189,248,0.2)', '#38bdf8', 2.4);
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
