# Class 7 Maths Ch 8: Working with Fractions — Chapter-7-Standard Manim 3D Visual Engine
# Deep 3D extruded crystal prisms/tiles, neon radial-halo glows, Fig. 8.1 Unit-Square Hatching,
# Fig. 8.2 Improper-Fraction 'whole' Box, Multiplier->Multiplicand Curved-Arrow Flow,
# 3D Reciprocal Flip & Apavartana Cancellation, Nested Shaded Squares, Ant Colony Tree & 3D Chess Queens.
# Every case draws strictly inside (rx, ry, rw, rh) and uses BOARD_LAYOUT.drawDiagramTitle.

DIAGRAM_JS = r"""
  const PAL = { sky: '#38bdf8', em: '#34d399', amb: '#fbbf24', pur: '#a855f7', pink: '#f472b6', red: '#fb7185',
                wh: '#f8fafc', gr: '#94a3b8', lime: '#a3e635', or: '#fb923c', gold: '#fde047', cyan: '#22d3ee' };

  function L(a, b, p) { return a + (b - a) * p; }
  function seg(t, a, b) { return Math.max(0, Math.min(1, (t - a) / (b - a))); }
  function ez(p) { p = Math.max(0, Math.min(1, p)); return 1 - Math.pow(1 - p, 3); }
  function hexA(hex, a) { const n = parseInt(hex.slice(1), 16); return `rgba(${(n >> 16) & 255},${(n >> 8) & 255},${n & 255},${a})`; }

  function txt(ctx, s, x, y, col, size, align, font) {
    ctx.save(); ctx.font = `bold ${size || 14}px ${font || 'Inter, sans-serif'}`;
    ctx.textAlign = align || 'center'; ctx.textBaseline = 'middle';
    ctx.lineWidth = 4; ctx.strokeStyle = 'rgba(0,0,0,0.92)'; ctx.strokeText(s, x, y);
    ctx.fillStyle = col; ctx.fillText(s, x, y); ctx.restore();
  }
  function hand(ctx, s, x, y, col, size, align) { txt(ctx, s, x, y, col, size || 16, align, 'Kalam, cursive'); }
  function poly(ctx, pts) { ctx.beginPath(); ctx.moveTo(pts[0][0], pts[0][1]); for (let i = 1; i < pts.length; i++) ctx.lineTo(pts[i][0], pts[i][1]); ctx.closePath(); }

  function dot(ctx, x, y, col, r) {
    r = r || 5; ctx.save();
    const g = ctx.createRadialGradient(x - r * 0.35, y - r * 0.35, 0.5, x, y, r);
    g.addColorStop(0, '#ffffff'); g.addColorStop(0.45, col); g.addColorStop(1, '#0f172a');
    ctx.fillStyle = g; ctx.beginPath(); ctx.arc(x, y, r, 0, Math.PI * 2); ctx.fill(); ctx.restore();
  }
  function sparkle(ctx, x, y, t, col) {
    ctx.save(); ctx.translate(x, y); ctx.rotate(t * 1.6); const s = 7 + 2 * Math.sin(t * 5);
    ctx.fillStyle = col || PAL.gold; ctx.beginPath();
    for (let i = 0; i < 8; i++) { const r = i % 2 ? s * 0.35 : s; const a = i * Math.PI / 4; ctx.lineTo(Math.cos(a) * r, Math.sin(a) * r); }
    ctx.closePath(); ctx.fill(); ctx.restore();
  }
  function frac(ctx, num, den, x, y, col, sz) {
    sz = sz || 18; const w = Math.max(String(num).length, String(den).length) * sz * 0.65 + 10;
    txt(ctx, String(num), x, y - sz * 0.62, col || PAL.wh, sz);
    ctx.save(); ctx.strokeStyle = col || PAL.wh; ctx.lineWidth = 2.4; ctx.lineCap = 'round';
    ctx.beginPath(); ctx.moveTo(x - w / 2, y); ctx.lineTo(x + w / 2, y); ctx.stroke(); ctx.restore();
    txt(ctx, String(den), x, y + sz * 0.68, col || PAL.wh, sz);
  }
  function braceV(ctx, x, y0, y1, col, dir) {
    dir = dir || 1; const ym = (y0 + y1) / 2, d = 10 * dir;
    ctx.save(); ctx.strokeStyle = col || PAL.em; ctx.lineWidth = 2.4; ctx.lineCap = 'round';
    ctx.beginPath(); ctx.moveTo(x, y0); ctx.quadraticCurveTo(x + d, y0, x + d * 0.5, ym - 4);
    ctx.lineTo(x + d * 1.2, ym); ctx.lineTo(x + d * 0.5, ym + 4);
    ctx.quadraticCurveTo(x + d, y1, x, y1); ctx.stroke(); ctx.restore();
  }
  function curveArrow(ctx, x0, y0, cx, cy, x1, y1, col, p) {
    if (p <= 0) return; ctx.save();
    ctx.strokeStyle = col; ctx.lineWidth = 2.8; ctx.lineCap = 'round'; ctx.shadowColor = col; ctx.shadowBlur = 8;
    const steps = 24, n = Math.max(1, Math.floor(steps * p));
    ctx.beginPath(); ctx.moveTo(x0, y0);
    let lx = x0, ly = y0, px = x0, py = y0;
    for (let i = 1; i <= n; i++) {
      const u = i / steps; const xx = (1 - u) * (1 - u) * x0 + 2 * (1 - u) * u * cx + u * u * x1;
      const yy = (1 - u) * (1 - u) * y0 + 2 * (1 - u) * u * cy + u * u * y1;
      px = lx; py = ly; lx = xx; ly = yy; ctx.lineTo(xx, yy);
    }
    ctx.stroke();
    const ang = Math.atan2(ly - py, lx - px);
    ctx.fillStyle = col; ctx.beginPath(); ctx.moveTo(lx, ly);
    ctx.lineTo(lx - 11 * Math.cos(ang - 0.42), ly - 11 * Math.sin(ang - 0.42));
    ctx.lineTo(lx - 11 * Math.cos(ang + 0.42), ly - 11 * Math.sin(ang + 0.42)); ctx.closePath(); ctx.fill();
    ctx.restore();
  }
  function pill3D(ctx, x, y, w, h, label, col) {
    ctx.save(); const r = h / 2;
    const g = ctx.createLinearGradient(x, y - h / 2, x, y + h / 2);
    g.addColorStop(0, hexA(col, 0.95)); g.addColorStop(1, hexA(col, 0.45));
    ctx.shadowColor = col; ctx.shadowBlur = 12;
    ctx.beginPath(); ctx.roundRect(x - w / 2, y - h / 2, w, h, r); ctx.fillStyle = g; ctx.fill();
    ctx.strokeStyle = '#ffffff'; ctx.lineWidth = 1.6; ctx.stroke(); ctx.restore();
    txt(ctx, label, x, y, '#ffffff', 14);
  }

  // Deep 3D extruded crystal prism / tile (Chapter 7 Manim standard!)
  function prism(ctx, pts, col, p, depth) {
    if (p <= 0) return; const d = (depth || 16) * p, dx = d, dy = -d * 0.65;
    const back = pts.map(q => [q[0] + dx, q[1] + dy]);
    ctx.save(); ctx.globalAlpha = Math.min(1, p * 1.2); ctx.lineJoin = 'round';
    poly(ctx, back); ctx.fillStyle = hexA(col, 0.10); ctx.fill(); ctx.strokeStyle = hexA(col, 0.38); ctx.lineWidth = 1.3; ctx.stroke();
    for (let i = 0; i < pts.length; i++) { const j = (i + 1) % pts.length;
      poly(ctx, [pts[i], pts[j], back[j], back[i]]); ctx.fillStyle = hexA(col, 0.14 + 0.07 * i); ctx.fill();
      ctx.strokeStyle = hexA(col, 0.48); ctx.lineWidth = 1.1; ctx.stroke(); }
    let ymin = 1e9, ymax = -1e9; for (const q of pts) { ymin = Math.min(ymin, q[1]); ymax = Math.max(ymax, q[1]); }
    const g = ctx.createLinearGradient(0, ymin, 0, ymax + 1);
    g.addColorStop(0, hexA(col, 0.56)); g.addColorStop(0.55, hexA(col, 0.24)); g.addColorStop(1, hexA(col, 0.10));
    poly(ctx, pts); ctx.fillStyle = g; ctx.fill();
    ctx.shadowColor = col; ctx.shadowBlur = 10; ctx.strokeStyle = col; ctx.lineWidth = 2.8; ctx.stroke();
    ctx.shadowBlur = 0;
    ctx.strokeStyle = 'rgba(255,255,255,0.42)'; ctx.lineWidth = 1.4; ctx.beginPath();
    ctx.moveTo(L(pts[0][0], pts[pts.length - 1][0], 0.15), L(pts[0][1], pts[pts.length - 1][1], 0.15));
    ctx.lineTo(L(pts[1][0], pts[pts.length - 1][0], 0.15), L(pts[1][1], pts[pts.length - 1][1], 0.15)); ctx.stroke();
    ctx.restore();
  }
  function box3D(ctx, x, y, w, h, col, p, depth) {
    prism(ctx, [[x, y], [x + w, y], [x + w, y + h], [x, y + h]], col, p === undefined ? 1 : p, depth || 12);
  }
  function hatchRect(ctx, x, y, w, h, col, step) {
    ctx.save(); ctx.beginPath(); ctx.rect(x, y, w, h); ctx.clip();
    ctx.strokeStyle = col || PAL.sky; ctx.lineWidth = 2.4; step = step || 10;
    for (let d = -h; d < w + h; d += step) {
      ctx.beginPath(); ctx.moveTo(x + d, y + h); ctx.lineTo(x + d + h, y); ctx.stroke();
    }
    ctx.restore();
  }

  // ========== 1. USER'S HIGHLIGHTED FORMAT: FIG. 8.1 UNIT-SQUARE HATCHING ==========
  // Multiplies (mNum/mDen) x (fNum/fDen) on a 3D extruded unit square (fDen rows x mDen cols)
  function unitGrid3D(ctx, box, mNum, mDen, fNum, fDen, t, o) {
    o = o || {}; const compact = box.w < 300;
    const sz = Math.min(box.w - (compact ? 96 : 130), box.h - 110, compact ? 155 : 276);
    const gx = box.x + (box.w - sz) / 2 - (compact ? 18 : 14), gy = box.y + (box.h - sz) / 2 - 10;
    const cw = sz / mDen, ch = sz / fDen;
    const pSq = ez(seg(t, 0.2, 1.4)), pRow = ez(seg(t, 1.5, 3.0)), pCol = ez(seg(t, 3.2, 4.8)), pHat = ez(seg(t, 5.0, 6.8));

    // 3D extruded outer unit-square slab
    box3D(ctx, gx, gy, sz, sz, PAL.wh, pSq, 16);

    // Yellow shaded rows (fNum / fDen)
    if (pRow > 0) {
      const shH = ch * fNum * pRow;
      ctx.save();
      const yg = ctx.createLinearGradient(gx, gy, gx, gy + shH);
      yg.addColorStop(0, 'rgba(253,224,71,0.88)'); yg.addColorStop(1, 'rgba(245,158,11,0.68)');
      ctx.fillStyle = yg; ctx.fillRect(gx + 1, gy + 1, sz - 2, shH - 2); ctx.restore();
    }

    // Double-hatched cells (mNum cols x fNum rows) — exact Fig. 8.1 blue-over-yellow hatching!
    if (pHat > 0) {
      const hw = cw * mNum * pHat, hh = ch * fNum;
      ctx.save();
      ctx.fillStyle = 'rgba(56,189,248,0.18)'; ctx.fillRect(gx + 1, gy + 1, hw - 2, hh - 2);
      hatchRect(ctx, gx + 1, gy + 1, hw - 2, hh - 2, '#0ea5e9', 9);
      ctx.shadowColor = PAL.cyan; ctx.shadowBlur = 12;
      ctx.strokeStyle = PAL.cyan; ctx.lineWidth = 3.2; ctx.strokeRect(gx, gy, hw, hh);
      ctx.restore();
    }

    // Grid lines (rows & cols)
    ctx.save();
    ctx.strokeStyle = 'rgba(248,250,252,0.75)'; ctx.lineWidth = 1.6;
    for (let r = 1; r < fDen; r++) {
      const yy = gy + r * ch; ctx.beginPath(); ctx.moveTo(gx, yy); ctx.lineTo(gx + sz * pRow, yy); ctx.stroke();
    }
    if (pCol > 0) {
      for (let c = 1; c < mDen; c++) {
        const xx = gx + c * cw; ctx.beginPath(); ctx.moveTo(xx, gy); ctx.lineTo(xx, gy + sz * pCol); ctx.stroke();
      }
    }
    // Bold border around yellow fNum/fDen block (just like Fig. 8.1!)
    if (pRow >= 1) { ctx.strokeStyle = PAL.gold; ctx.lineWidth = 3; ctx.strokeRect(gx, gy, sz, ch * fNum); }
    ctx.restore();

    // Right curly brace for fNum/fDen + 'whole' pointer at top
    if (pRow >= 1) {
      braceV(ctx, gx + sz + 12, gy + 2, gy + ch * fNum - 2, PAL.em, 1);
      frac(ctx, fNum, fDen, gx + sz + 44, gy + (ch * fNum) / 2, PAL.gold, 16);
      txt(ctx, `${fDen} rows`, gx + sz + 44, gy + sz * 0.78, PAL.gr, 12);
    }
    if (pCol >= 1) {
      txt(ctx, `${mDen} columns  (${fDen} x ${mDen} = ${fDen * mDen} equal parts)`, gx + sz / 2, gy + sz + 22, PAL.sky, 13);
    }
    if (pSq >= 1) {
      curveArrow(ctx, gx + sz * 0.5, gy - 2, gx + sz * 0.55, gy - 16, gx + sz * 0.62, gy - 24, PAL.or, 1);
      hand(ctx, 'whole (1)', gx + sz * 0.74, gy - 28, PAL.or, 14);
    }
    if (pHat >= 1) {
      sparkle(ctx, gx + cw * mNum + 10, gy + ch * fNum - 8, t, PAL.gold);
      hand(ctx, `${mNum}/${mDen} x ${fNum}/${fDen} = ${mNum * fNum}/${mDen * fDen}`, gx + sz / 2, gy + sz + 46, PAL.em, 17);
    }
  }

  // ========== 2. USER'S HIGHLIGHTED FORMAT: FIG. 8.2 IMPROPER FRACTION 'WHOLE' BOX ==========
  function improperGrid3D(ctx, box, t) {
    const gw = Math.min(box.w - 170, 230), rh = 56;
    const gx = box.x + (box.w - gw) / 2 - 22, gy = box.y + 44;
    const cw = gw / 4;
    const p1 = ez(seg(t, 0.3, 1.6)), p2 = ez(seg(t, 1.8, 3.4)), p3 = ez(seg(t, 3.6, 5.4));

    // Top 2 rows = 1 whole (inside green dashed 'whole' box!)
    box3D(ctx, gx, gy, gw, rh * 2, PAL.wh, p1, 14);
    // Bottom extra half row (gap of 22px, just like Fig. 8.2!)
    const gy2 = gy + rh * 2 + 24;
    box3D(ctx, gx, gy2, gw, rh, PAL.wh, p1, 14);

    // Green dashed 'whole' enclosure around top 2 rows
    if (p1 >= 0.8) {
      ctx.save(); ctx.strokeStyle = PAL.em; ctx.lineWidth = 3; ctx.setLineDash([9, 6]);
      ctx.shadowColor = PAL.em; ctx.shadowBlur = 10;
      ctx.beginPath(); ctx.roundRect(gx - 12, gy - 12, gw + 24, rh * 2 + 24, 14); ctx.stroke();
      ctx.restore();
      txt(ctx, 'whole (8 parts)', gx + gw / 2, gy - 22, PAL.em, 14);
    }

    // Yellow + diagonal blue hatching on 1st column across ALL 3 rows (= 3/8!)
    if (p3 > 0) {
      const h1 = rh * 2 * p3, h2 = rh * p3;
      ctx.save();
      ctx.fillStyle = 'rgba(253,224,71,0.86)';
      ctx.fillRect(gx + 1, gy + 1, cw - 2, h1 - 2);
      ctx.fillRect(gx + 1, gy2 + 1, cw - 2, h2 - 2);
      hatchRect(ctx, gx + 1, gy + 1, cw - 2, h1 - 2, '#0284c7', 9);
      hatchRect(ctx, gx + 1, gy2 + 1, cw - 2, h2 - 2, '#0284c7', 9);
      ctx.strokeStyle = PAL.cyan; ctx.lineWidth = 3;
      ctx.strokeRect(gx, gy, cw, h1); ctx.strokeRect(gx, gy2, cw, h2);
      ctx.restore();
    }

    // Internal row + 4 column lines
    ctx.save(); ctx.strokeStyle = 'rgba(248,250,252,0.75)'; ctx.lineWidth = 1.6;
    ctx.beginPath(); ctx.moveTo(gx, gy + rh); ctx.lineTo(gx + gw, gy + rh); ctx.stroke();
    if (p2 > 0) {
      for (let c = 1; c < 4; c++) {
        const xx = gx + c * cw;
        ctx.beginPath(); ctx.moveTo(xx, gy); ctx.lineTo(xx, gy + rh * 2 * p2); ctx.stroke();
        ctx.beginPath(); ctx.moveTo(xx, gy2); ctx.lineTo(xx, gy2 + rh * p2); ctx.stroke();
      }
    }
    ctx.restore();

    // Right curly brace for 3/2
    braceV(ctx, gx + gw + 22, gy, gy2 + rh, PAL.em, 1);
    frac(ctx, 3, 2, gx + gw + 56, (gy + gy2 + rh) / 2, PAL.gold, 18);
    if (p3 >= 1) {
      sparkle(ctx, gx + cw + 14, gy2 + rh / 2, t, PAL.gold);
      hand(ctx, '1 column = 3/8   |   5 x (3/8) = 15/8!', box.x + box.w / 2, gy2 + rh + 38, PAL.gold, 17);
    }
  }

  // ========== 3. USER'S HIGHLIGHTED FORMAT: MULTIPLIER -> MULTIPLICAND FLOW ==========
  function multFlow3D(ctx, box, mN, mD, mcStr, step1Res, finalRes, t) {
    const cx = box.x + box.w / 2, yTop = box.y + 30;
    const p1 = ez(seg(t, 0.3, 1.5)), p2 = ez(seg(t, 1.8, 3.6)), p3 = ez(seg(t, 3.8, 5.6));

    // Top 3D Speech Pills: Multiplier & Multiplicand
    pill3D(ctx, cx - 115, yTop, 130, 34, 'Multiplier', '#dc2626');
    pill3D(ctx, cx + 115, yTop, 146, 34, 'Multiplicand', '#dc2626');

    // Expression in center-top
    const ey = yTop + 62;
    frac(ctx, mN, mD, cx - 34, ey, PAL.sky, 19);
    txt(ctx, 'x', cx + 4, ey, PAL.wh, 20);
    txt(ctx, mcStr, cx + 40, ey, PAL.gold, 22);

    // Arrows from pills to Multiplier & Multiplicand
    curveArrow(ctx, cx - 90, yTop + 18, cx - 64, yTop + 34, cx - 44, ey - 18, PAL.pink, p1);
    curveArrow(ctx, cx + 90, yTop + 18, cx + 64, yTop + 34, cx + 44, ey - 16, PAL.pink, p1);

    // Step 1 row: Circle denominator -> Divide multiplicand by mD
    const y1 = ey + 92;
    if (p2 > 0) {
      frac(ctx, mN, mD, cx - 135, y1, PAL.wh, 18);
      ctx.save(); ctx.strokeStyle = PAL.red; ctx.lineWidth = 3; ctx.shadowColor = PAL.red; ctx.shadowBlur = 10;
      ctx.beginPath(); ctx.arc(cx - 135, y1 + 12, 16, 0, Math.PI * 2); ctx.stroke(); ctx.restore();
      curveArrow(ctx, cx - 115, y1 + 14, cx - 50, y1 + 30, cx - 8, y1 + 6, PAL.sky, p2);
      hand(ctx, `${mcStr} ÷ ${mD} = ${step1Res}`, cx + 6, y1, PAL.sky, 17, 'left');
      txt(ctx, `Step 1: Divide by ${mD}`, cx + 85, y1 - 26, PAL.gr, 12);
    }

    // Step 2 row: Circle numerator -> Multiply result by mN
    const y2 = y1 + 98;
    if (p3 > 0) {
      frac(ctx, mN, mD, cx - 135, y2, PAL.wh, 18);
      ctx.save(); ctx.strokeStyle = PAL.em; ctx.lineWidth = 3; ctx.shadowColor = PAL.em; ctx.shadowBlur = 10;
      ctx.beginPath(); ctx.arc(cx - 135, y2 - 12, 16, 0, Math.PI * 2); ctx.stroke(); ctx.restore();
      curveArrow(ctx, cx - 115, y2 - 12, cx - 50, y2 - 24, cx - 8, y2 - 4, PAL.em, p3);
      curveArrow(ctx, cx + 95, y1 + 20, cx + 80, y1 + 52, cx + 65, y2 - 22, PAL.gold, p3);
      hand(ctx, `${mN} x ${step1Res} = ${finalRes}`, cx + 6, y2, PAL.em, 17, 'left');
      txt(ctx, `Step 2: Multiply by ${mN}`, cx + 85, y2 + 26, PAL.gr, 12);
      sparkle(ctx, cx + 195, y2 - 14, t, PAL.gold);
    }
  }

  // ========== 4. 3D RECIPROCAL FLIP & APAVARTANA DIVISION CARD ==========
  function divFlip3D(ctx, box, a, b, c, d, ansStr, cancelNote, t) {
    const cx = box.x + box.w / 2, y1 = box.y + 62, y2 = box.y + 188, y3 = box.y + 296;
    const p1 = ez(seg(t, 0.2, 1.5)), p2 = ez(seg(t, 1.7, 3.5)), p3 = ez(seg(t, 3.7, 5.2));

    // Top row: Dividend ÷ Divisor
    pill3D(ctx, cx - 95, y1 - 36, 108, 26, 'Dividend', PAL.sky);
    pill3D(ctx, cx + 95, y1 - 36, 108, 26, 'Divisor', PAL.pink);
    box3D(ctx, cx - 140, y1 - 16, 90, 56, PAL.sky, p1, 10);
    frac(ctx, a, b, cx - 95, y1 + 12, PAL.wh, 18);
    txt(ctx, '÷', cx, y1 + 12, PAL.gold, 26);
    box3D(ctx, cx + 50, y1 - 16, 90, 56, PAL.pink, p1, 10);
    frac(ctx, c, d, cx + 95, y1 + 12, PAL.wh, 18);

    // Animated Flip Arrow
    if (p2 > 0) {
      curveArrow(ctx, cx + 95, y1 + 46, cx + 150, (y1 + y2) / 2, cx + 95, y2 - 22, PAL.gold, p2);
      txt(ctx, 'FLIP (Reciprocal!)', cx + 178, (y1 + y2) / 2, PAL.gold, 12);
      box3D(ctx, cx - 140, y2 - 16, 90, 56, PAL.sky, p2, 10);
      frac(ctx, a, b, cx - 95, y2 + 12, PAL.wh, 18);
      txt(ctx, 'x', cx, y2 + 12, PAL.em, 26);
      box3D(ctx, cx + 50, y2 - 16, 90, 56, PAL.em, p2, 10);
      frac(ctx, d, c, cx + 95, y2 + 12, PAL.gold, 18);
      if (cancelNote) hand(ctx, cancelNote, cx, y2 + 64, PAL.amb, 15);
    }

    // Final Answer 3D Crystal Pill
    if (p3 > 0) {
      box3D(ctx, cx - 125, y3 - 22, 250, 48, PAL.em, p3, 14);
      hand(ctx, `= ${ansStr}`, cx, y3 + 2, PAL.gold, 22);
      sparkle(ctx, cx + 132, y3 - 18, t, PAL.gold);
    }
  }

  // ========== 5. 3D WATER TANK WITH ANIMATED FILL LEVEL ==========
  function waterTank3D(ctx, box, fillFrac, label, sub, t) {
    const tw = 170, th = 210, tx = box.x + (box.w - tw) / 2, ty = box.y + 62;
    const p = ez(seg(t, 0.5, 4.2));
    // Tap pipe on top
    ctx.save();
    ctx.strokeStyle = '#94a3b8'; ctx.lineWidth = 10; ctx.lineCap = 'round';
    ctx.beginPath(); ctx.moveTo(tx - 40, ty - 28); ctx.lineTo(tx + tw / 2, ty - 28); ctx.lineTo(tx + tw / 2, ty - 8); ctx.stroke();
    // Water stream
    ctx.strokeStyle = PAL.cyan; ctx.lineWidth = 4; ctx.setLineDash([8, 6]); ctx.lineDashOffset = -t * 40;
    ctx.beginPath(); ctx.moveTo(tx + tw / 2, ty - 6); ctx.lineTo(tx + tw / 2, ty + th - 6); ctx.stroke();
    ctx.restore();

    // 3D Glass Tank
    box3D(ctx, tx, ty, tw, th, PAL.wh, 1, 18);
    const fh = Math.min(1, fillFrac) * th * p;
    if (fh > 2) {
      box3D(ctx, tx + 3, ty + th - fh, tw - 6, fh, PAL.sky, 1, 14);
    }
    // 10-tick gauge on right
    for (let i = 0; i <= 10; i++) {
      const yy = ty + th - (i / 10) * th;
      ctx.save(); ctx.strokeStyle = i === 7 ? PAL.amb : PAL.gr; ctx.lineWidth = i % 5 === 0 ? 2.2 : 1.2;
      ctx.beginPath(); ctx.moveTo(tx + tw + 16, yy); ctx.lineTo(tx + tw + (i % 5 === 0 ? 30 : 24), yy); ctx.stroke(); ctx.restore();
    }
    txt(ctx, '1 FULL', tx + tw + 54, ty, PAL.em, 12);
    txt(ctx, '7/10 (1 hr)', tx + tw + 64, ty + th * 0.3, PAL.amb, 12);
    hand(ctx, label, box.x + box.w / 2, ty + th + 34, PAL.gold, 19);
    if (sub) hand(ctx, sub, box.x + box.w / 2, ty + th + 60, PAL.sky, 14);
  }

  // ========== 6. NUMBER LINE / DISTANCE BAR ==========
  function distTrack(ctx, box, segs, highlightSegs, unitLabel, totalLabel, t) {
    const x0 = box.x + 42, x1 = box.x + box.w - 42, y = box.y + box.h * 0.48;
    const p = ez(seg(t, 0.4, 3.2)), w = (x1 - x0) / segs;
    ctx.save(); ctx.strokeStyle = PAL.wh; ctx.lineWidth = 3;
    ctx.beginPath(); ctx.moveTo(x0, y); ctx.lineTo(x1, y); ctx.stroke();
    for (let i = 0; i <= segs; i++) {
      const xx = x0 + i * w;
      ctx.beginPath(); ctx.moveTo(xx, y - 14); ctx.lineTo(xx, y + 14); ctx.stroke();
      dot(ctx, xx, y, i <= highlightSegs ? PAL.gold : PAL.gr, 4.5);
    }
    ctx.restore();
    for (let i = 0; i < highlightSegs; i++) {
      const fracP = Math.max(0, Math.min(1, p * highlightSegs - i));
      if (fracP > 0) box3D(ctx, x0 + i * w + 2, y - 34, (w - 4) * fracP, 22, PAL.em, 1, 8);
    }
    txt(ctx, '0', x0, y + 28, PAL.gr, 13);
    txt(ctx, totalLabel, x1, y + 28, PAL.wh, 14);
    const lx = Math.max(box.x + box.w * 0.45, Math.min(box.x + box.w * 0.55, x0 + (highlightSegs * w) / 2));
    hand(ctx, unitLabel, lx, y - 54, PAL.gold, 17);
  }

  // ========== 7. NESTED GEOMETRIC SHADED SQUARE PUZZLES ==========
  function shadedSquare(ctx, box, mode, t) {
    const sz = Math.min(box.w - 90, box.h - 110, 270);
    const x = box.x + (box.w - sz) / 2, y = box.y + 34, h = sz / 2, q = sz / 4;
    const p1 = ez(seg(t, 0.3, 1.6)), p2 = ez(seg(t, 1.8, 3.4)), p3 = ez(seg(t, 3.6, 5.4));
    box3D(ctx, x, y, sz, sz, PAL.wh, p1, 14);

    ctx.save(); ctx.strokeStyle = PAL.wh; ctx.lineWidth = 2;
    if (mode === 'fig8_4') {
      // Main lines: vertical & horizontal midlines + diagonals
      ctx.beginPath();
      ctx.moveTo(x + h, y); ctx.lineTo(x + h, y + h); ctx.lineTo(x + sz, y + h);
      ctx.moveTo(x, y); ctx.lineTo(x + sz, y + sz);
      ctx.moveTo(x, y + sz); ctx.lineTo(x + sz, y);
      ctx.moveTo(x, y + h); ctx.lineTo(x + h, y + sz);
      ctx.moveTo(x + h + q, y); ctx.lineTo(x + h + q, y + h);
      ctx.moveTo(x + h, y + q); ctx.lineTo(x + sz, y + q);
      ctx.stroke();
      // Highlight red top-right square (1/4)
      if (p2 > 0) { ctx.strokeStyle = PAL.red; ctx.lineWidth = 3.5; ctx.strokeRect(x + h, y, h, h); }
      // Highlight yellow triangle (1/8)
      if (p2 > 0.5) {
        poly(ctx, [[x + h, y + h], [x + sz, y], [x + sz, y + h]]);
        ctx.fillStyle = 'rgba(253,224,71,0.35)'; ctx.fill();
      }
      // Shaded 3/4 of yellow triangle = 3/32
      if (p3 > 0) {
        ctx.save(); poly(ctx, [[x + h + q, y + q], [x + sz, y], [x + sz, y + h], [x + h + q, y + h]]); ctx.clip();
        ctx.fillStyle = 'rgba(251,146,60,0.45)'; ctx.fillRect(x + h, y, h, h);
        hatchRect(ctx, x + h, y, h, h, PAL.or, 9); ctx.restore();
        hand(ctx, '1/4 x 1/2 x 3/4 = 3/32', x + sz / 2, y + sz + 32, PAL.gold, 18);
      }
    } else if (mode === 'p193_a') {
      // Diagonal band = 1/2 - 1/8 = 3/8
      ctx.beginPath();
      ctx.moveTo(x, y); ctx.lineTo(x + sz, y + sz);
      ctx.moveTo(x, y + h); ctx.lineTo(x + h, y + sz);
      ctx.moveTo(x, y + sz); ctx.lineTo(x + sz, y);
      ctx.moveTo(x + h, y); ctx.lineTo(x + h, y + h); ctx.lineTo(x + sz, y + h);
      ctx.moveTo(x + h + q, y); ctx.lineTo(x + h + q, y + h);
      ctx.moveTo(x + h, y + q); ctx.lineTo(x + sz, y + q);
      ctx.stroke();
      if (p2 > 0) {
        ctx.save(); poly(ctx, [[x, y], [x + sz, y + sz], [x + h, y + sz], [x, y + h]]); ctx.clip();
        ctx.fillStyle = 'rgba(251,146,60,0.45)'; ctx.fillRect(x, y, sz, sz);
        hatchRect(ctx, x, y, sz, sz, PAL.or, 10); ctx.restore();
        hand(ctx, '1/2 (half) - 1/8 (corner) = 3/8!', x + sz / 2, y + sz + 32, PAL.gold, 18);
      }
    } else if (mode === 'p193_b') {
      // Top-left 1/4 square with inscribed diamond, 2 corner triangles shaded = 1/16
      ctx.beginPath();
      ctx.moveTo(x + h, y); ctx.lineTo(x + h, y + h); ctx.moveTo(x, y + h); ctx.lineTo(x + sz, y + h);
      ctx.moveTo(x + q, y); ctx.lineTo(x + h, y + q); ctx.lineTo(x + q, y + h); ctx.lineTo(x, y + q); ctx.closePath();
      ctx.stroke();
      if (p2 > 0) {
        const tris = [[[x + q, y], [x + h, y], [x + h, y + q]], [[x + h, y + q], [x + h, y + h], [x + q, y + h]]];
        tris.forEach(tr => { ctx.save(); poly(ctx, tr); ctx.clip(); ctx.fillStyle = 'rgba(251,146,60,0.5)'; ctx.fillRect(x, y, h, h); hatchRect(ctx, x, y, h, h, PAL.or, 8); ctx.restore(); });
        hand(ctx, '2 corners of 1/4 = (1/4) x (1/4) = 1/16!', x + sz / 2, y + sz + 32, PAL.gold, 17);
      }
    } else if (mode === 'q10') {
      // 4 quarters; bottom-right quarter has Y-split -> 3/8 of 1/4 = 3/32
      ctx.beginPath();
      ctx.moveTo(x + h, y); ctx.lineTo(x + h, y + sz);
      ctx.moveTo(x, y + h); ctx.lineTo(x + sz, y + h);
      ctx.moveTo(x + h, y + h); ctx.lineTo(x + h + q, y + h + q);
      ctx.moveTo(x + sz, y + h); ctx.lineTo(x + h + q, y + h + q);
      ctx.moveTo(x + h + q, y + h + q); ctx.lineTo(x + h + q, y + sz);
      ctx.stroke();
      if (p2 > 0) {
        ctx.save(); poly(ctx, [[x + h, y + h], [x + h + q, y + h + q], [x + h + q, y + sz], [x + h, y + sz]]); ctx.clip();
        ctx.fillStyle = 'rgba(251,146,60,0.5)'; ctx.fillRect(x + h, y + h, h, h);
        hatchRect(ctx, x + h, y + h, h, h, PAL.or, 9); ctx.restore();
        hand(ctx, '3/8 of bottom-right 1/4 = 3/32!', x + sz / 2, y + sz + 32, PAL.gold, 18);
      }
    }
    ctx.restore();
  }

  function renderDiagram(ctx, s, rx, ry, rw, rh, t, hookEnd) {
    const type = (s.diag && s.diag.type) || '';
    const T = (title, col) => BOARD_LAYOUT.drawDiagramTitle(ctx, title, rx, ry, rw, col);
    const BX = (y0, cut) => ({ x: rx, y: y0, w: rw, h: rh - (y0 - ry) - (cut || 0) });
    const foot = (str, col, sz) => hand(ctx, str, rx + rw / 2, ry + rh - 16, col || PAL.em, sz || 16);

    switch (type) {
      // ================= PART 1 =================
      case 'ch8_p1_s1_aaron_tortoise': {
        const y0 = T('Aaron (5 x 3 = 15 km) & Tortoise (3 x 1/4 = 3/4 km)', PAL.sky);
        distTrack(ctx, BX(y0, 44), 4, 3, '3 x (1/4 km) = 3/4 km in 3 hours', '1 km', t);
        foot('Repeated addition of 1/4 three times = 3/4 km!', PAL.em);
        break;
      }
      case 'ch8_p1_s2_mult_flow_2_5_x_3': {
        const y0 = T('Multiplier -> Multiplicand Curved-Arrow Method (2/5 x 3)', PAL.amb);
        multFlow3D(ctx, BX(y0, 32), 2, 5, '3', '3/5', '6/5', t);
        foot('Circle denominator (÷ 5) -> then circle numerator (x 2)!', PAL.gold);
        break;
      }
      case 'ch8_p1_s3_ex1_farmer_land': {
        const y0 = T('Ex. 1: 5 Grandchildren x (2/3 acre Each)', PAL.em);
        const bx = BX(y0, 42); const pw = 76, ph = 54; const sx = bx.x + (bx.w - 5 * 86) / 2;
        const p = ez(seg(t, 0.3, 3.8));
        for (let i = 0; i < 5; i++) {
          const pp = Math.max(0, Math.min(1, p * 5 - i));
          const x = sx + i * 86, y = bx.y + 72;
          box3D(ctx, x, y, pw, ph, PAL.gr, pp, 10);
          box3D(ctx, x, y, pw * 0.67, ph, PAL.em, pp, 10);
          txt(ctx, '2/3', x + pw * 0.34, y + ph / 2, PAL.gold, 15);
          txt(ctx, `#${i + 1}`, x + pw / 2, y + ph + 18, PAL.sky, 12);
        }
        hand(ctx, '5 x (2/3) = 10/3 = 3 1/3 acres!', bx.x + bx.w / 2, bx.y + 205, PAL.gold, 20);
        foot('5 equal plots of 2/3 acre each', PAL.em);
        break;
      }
      case 'ch8_p1_s4_ex2_internet_cost': {
        const y0 = T('Ex. 2: Internet Cost — 1 1/4 hrs (= 5/4) x ₹8', PAL.pur);
        multFlow3D(ctx, BX(y0, 32), 5, 4, '₹8', '₹2', '₹10', t);
        foot('Convert 1 1/4 -> 5/4 first, then 8 ÷ 4 = 2, 5 x 2 = ₹10!', PAL.gold);
        break;
      }
      case 'ch8_p1_s5_q1_tenzin_milk': {
        const y0 = T('Q1: Tenzin Drinks 1/2 Glass Daily (7 Days & 31 Days)', PAL.sky);
        const bx = BX(y0, 42); const p = ez(seg(t, 0.3, 3.5));
        const sx = bx.x + (bx.w - 7 * 58) / 2, y = bx.y + 64;
        for (let i = 0; i < 7; i++) {
          const pp = Math.max(0, Math.min(1, p * 7 - i));
          box3D(ctx, sx + i * 58, y, 42, 68, PAL.wh, pp, 8);
          box3D(ctx, sx + i * 58 + 2, y + 34, 38, 32, PAL.sky, pp, 6);
          txt(ctx, '1/2', sx + i * 58 + 21, y + 50, PAL.gold, 12);
          txt(ctx, `D${i + 1}`, sx + i * 58 + 21, y + 84, PAL.gr, 11);
        }
        hand(ctx, '1 Week (7 days) = 7 x 1/2 = 7/2 = 3 1/2 glasses', bx.x + bx.w / 2, y + 130, PAL.em, 16);
        hand(ctx, 'January (31 days) = 31 x 1/2 = 31/2 = 15 1/2 glasses', bx.x + bx.w / 2, y + 168, PAL.gold, 16);
        foot('Always check days in month: January = 31 days!', PAL.amb);
        break;
      }
      case 'ch8_p1_s6_q2_water_canal': {
        const y0 = T('Q2: 1 km Water Canal in 8 Days -> 5 Days = 5/8 km', PAL.cyan);
        distTrack(ctx, BX(y0, 44), 8, 5, '5 working days = 5/8 km', '1 km (8 days)', t);
        foot('1 day = 1/8 km   |   5 days = 5 x (1/8) = 5/8 km', PAL.em);
        break;
      }
      case 'ch8_p1_s7_q3_oil_sharing': {
        const y0 = T('Q3: 5 Litres Oil Shared by 3 Families (1 wk & 4 wks)', PAL.amb);
        const bx = BX(y0, 42); const p = ez(seg(t, 0.4, 3.6));
        const sx = bx.x + (bx.w - 3 * 124) / 2, y = bx.y + 62;
        ['Manju', 'Neigh. 1', 'Neigh. 2'].forEach((nm, i) => {
          const pp = Math.max(0, Math.min(1, p * 3 - i));
          box3D(ctx, sx + i * 124, y, 96, 86, PAL.amb, pp, 12);
          txt(ctx, '5/3 L', sx + i * 124 + 48, y + 36, PAL.wh, 18);
          txt(ctx, nm, sx + i * 124 + 48, y + 66, PAL.gold, 13);
        });
        hand(ctx, '4 Weeks for 1 Family = 4 x (5/3) = 20/3 = 6 2/3 L', bx.x + bx.w / 2, y + 148, PAL.em, 17);
        foot('1 + 2 neighbours = 3 families total!', PAL.sky);
        break;
      }
      case 'ch8_p1_s8_q4_moon_setting': {
        const y0 = T('Q4: Moon Sets 5/6 hr Later Each Day (Mon -> Thu)', PAL.pur);
        const bx = BX(y0, 42); const cx = bx.x + bx.w / 2, cy = bx.y + 135, r = 82;
        const p = ez(seg(t, 0.4, 4.0));
        ctx.save(); ctx.strokeStyle = PAL.pur; ctx.lineWidth = 4; ctx.shadowColor = PAL.pur; ctx.shadowBlur = 12;
        ctx.beginPath(); ctx.arc(cx, cy, r, 0, Math.PI * 2); ctx.stroke();
        // Sweeping arc from 10:00 (-150 deg) to 12:30 (-75 deg)
        const a0 = -Math.PI * 5 / 6, a1 = a0 + (2.5 / 12) * Math.PI * 2 * p;
        ctx.fillStyle = 'rgba(250,204,21,0.32)'; ctx.beginPath(); ctx.moveTo(cx, cy); ctx.arc(cx, cy, r - 4, a0, a1); ctx.closePath(); ctx.fill();
        ctx.strokeStyle = PAL.gold; ctx.lineWidth = 4; ctx.beginPath(); ctx.moveTo(cx, cy); ctx.lineTo(cx + Math.cos(a1) * (r - 12), cy + Math.sin(a1) * (r - 12)); ctx.stroke();
        ctx.restore();
        txt(ctx, '10 pm (Mon)', cx - r - 48, cy - 36, PAL.sky, 13);
        txt(ctx, '12:30 am (Thu)', cx + r + 52, cy - 58, PAL.gold, 13);
        hand(ctx, '3 days x (5/6 hr) = 15/6 = 2 1/2 hrs!', cx, cy + r + 32, PAL.em, 18);
        foot('Mon -> Tue (1) -> Wed (2) -> Thu (3 days!)', PAL.amb);
        break;
      }
      case 'ch8_p1_s9_q5a_7_x_3_5': {
        const y0 = T('Q5(a): 7 x (3/5) = 21/5 = 4 1/5', PAL.sky);
        multFlow3D(ctx, BX(y0, 32), 3, 5, '7', '7/5', '21/5 = 4 1/5', t);
        foot('21 ÷ 5 -> Quotient 4, Remainder 1 => 4 1/5', PAL.em);
        break;
      }
      case 'ch8_p1_s10_q5b_4_x_1_3': {
        const y0 = T('Q5(b): 4 x (1/3) = 4/3 = 1 1/3', PAL.em);
        const bx = BX(y0, 42); const p = ez(seg(t, 0.3, 3.6));
        const sx = bx.x + (bx.w - 4 * 90) / 2, y = bx.y + 84;
        for (let i = 0; i < 4; i++) {
          const pp = Math.max(0, Math.min(1, p * 4 - i));
          box3D(ctx, sx + i * 90, y, 72, 72, i < 3 ? PAL.em : PAL.gold, pp, 12);
          txt(ctx, '1/3', sx + i * 90 + 36, y + 36, PAL.wh, 18);
        }
        hand(ctx, '3 thirds = 1 WHOLE  +  1/3 extra  =  1 1/3!', bx.x + bx.w / 2, y + 126, PAL.gold, 18);
        foot('4 x (1/3) = 4/3 = 1 1/3', PAL.sky);
        break;
      }
      case 'ch8_p1_s11_q5c_9_7_x_6': {
        const y0 = T('Q5(c): (9/7) x 6 = 54/7 = 7 5/7', PAL.or);
        multFlow3D(ctx, BX(y0, 32), 9, 7, '6', '6/7', '54/7 = 7 5/7', t);
        foot('54 ÷ 7 = 7 remainder 5  =>  7 5/7', PAL.gold);
        break;
      }
      case 'ch8_p1_s12_q5d_13_11_x_6': {
        const y0 = T('Q5(d): (13/11) x 6 = 78/11 = 7 1/11', PAL.pink);
        multFlow3D(ctx, BX(y0, 32), 13, 11, '6', '6/11', '78/11 = 7 1/11', t);
        foot('78 ÷ 11 = 7 remainder 1  =>  7 1/11', PAL.em);
        break;
      }

      // ================= PART 2 =================
      case 'ch8_p2_s1_unit_sq_half_quarter': {
        const y0 = T('Unit Square: (1/2) x (1/4) = 1/8 km', PAL.sky);
        unitGrid3D(ctx, BX(y0, 16), 1, 2, 1, 4, t);
        break;
      }
      case 'ch8_p2_s2_fig8_1_3_4_x_2_5': {
        const y0 = T('Fig. 8.1: (3/4) x (2/5) = 6/20 = 3/10', PAL.gold);
        unitGrid3D(ctx, BX(y0, 16), 3, 4, 2, 5, t);
        break;
      }
      case 'ch8_p2_s3_fig8_2_5_4_x_3_2': {
        const y0 = T('Fig. 8.2: (5/4) x (3/2) — Dashed "whole" Box!', PAL.em);
        improperGrid3D(ctx, BX(y0, 16), t);
        break;
      }
      case 'ch8_p2_s4_fig8_3_area_1_12_18': {
        const y0 = T('Fig. 8.3: Area = L x B  ->  1/(12 x 18) = 1/216', PAL.pur);
        unitGrid3D(ctx, BX(y0, 16), 1, 2, 1, 4, t);
        break;
      }
      case 'ch8_p2_s5_q1a_1_3_x_1_5': { const y0 = T('Q1(a): Unit Square (1/3) x (1/5) = 1/15', PAL.sky); unitGrid3D(ctx, BX(y0, 16), 1, 3, 1, 5, t); break; }
      case 'ch8_p2_s6_q1b_1_4_x_1_3': { const y0 = T('Q1(b): Unit Square (1/4) x (1/3) = 1/12', PAL.em); unitGrid3D(ctx, BX(y0, 16), 1, 4, 1, 3, t); break; }
      case 'ch8_p2_s7_q1c_1_5_x_1_2': { const y0 = T('Q1(c): Unit Square (1/5) x (1/2) = 1/10', PAL.amb); unitGrid3D(ctx, BX(y0, 16), 1, 5, 1, 2, t); break; }
      case 'ch8_p2_s8_q1d_1_6_x_1_5': { const y0 = T('Q1(d): Unit Square (1/6) x (1/5) = 1/30', PAL.pink); unitGrid3D(ctx, BX(y0, 16), 1, 6, 1, 5, t); break; }
      case 'ch8_p2_s9_q2a_2_3_x_4_5': { const y0 = T('Q2(a): Unit Square (2/3) x (4/5) = 8/15', PAL.sky); unitGrid3D(ctx, BX(y0, 16), 2, 3, 4, 5, t); break; }
      case 'ch8_p2_s10_q2b_1_4_x_2_3': { const y0 = T('Q2(b): Unit Square (1/4) x (2/3) = 2/12 = 1/6', PAL.em); unitGrid3D(ctx, BX(y0, 16), 1, 4, 2, 3, t); break; }
      case 'ch8_p2_s11_q2c_3_5_x_1_2': { const y0 = T('Q2(c): Unit Square (3/5) x (1/2) = 3/10', PAL.or); unitGrid3D(ctx, BX(y0, 16), 3, 5, 1, 2, t); break; }
      case 'ch8_p2_s12_q2d_4_6_x_3_5': { const y0 = T('Q2(d): Unit Square (4/6) x (3/5) = 12/30 = 2/5', PAL.pur); unitGrid3D(ctx, BX(y0, 16), 4, 6, 3, 5, t); break; }
      case 'ch8_p2_s13_brahmagupta_5_12_7_18': {
        const y0 = T('Brahmagupta (628 CE): (5/12) x (7/18) = 35/216', PAL.gold);
        unitGrid3D(ctx, BX(y0, 16), 5, 12, 7, 18, t);
        break;
      }

      // ================= PART 3 =================
      case 'ch8_p3_s1_apavartana_cancel': {
        const y0 = T('Apavartana: Cancel Common Factors BEFORE Multiplying!', PAL.gold);
        const bx = BX(y0, 36); const cx = bx.x + bx.w / 2, p1 = ez(seg(t, 0.3, 2.5)), p2 = ez(seg(t, 2.8, 5.2));
        box3D(ctx, cx - 190, bx.y + 30, 380, 96, PAL.sky, p1, 12);
        hand(ctx, '(12/7) x (5/24)  ->  cancel 12 & 24 (1, 2)', cx, bx.y + 62, PAL.wh, 16);
        hand(ctx, '= (1 x 5) / (7 x 2) = 5/14!', cx, bx.y + 98, PAL.gold, 19);
        if (p2 > 0) {
          box3D(ctx, cx - 190, bx.y + 158, 380, 96, PAL.em, p2, 12);
          hand(ctx, '(14/15) x (25/42)  ->  14/42 (1,3) & 25/15 (5,3)', cx, bx.y + 190, PAL.wh, 15);
          hand(ctx, '= (1 x 5) / (3 x 3) = 5/9!', cx, bx.y + 226, PAL.gold, 19);
        }
        foot('Umasvati (c. 150 CE) — Apavartana saves huge work!', PAL.amb);
        break;
      }
      case 'ch8_p3_s2_q1a_tank_1_3': { const y0 = T('Q1(a): Water Tank — Open 1/3 Hour', PAL.sky); waterTank3D(ctx, BX(y0, 16), 7 / 30, 'Filled = 7/30 of tank', '(1/3) x (7/10) = 7/30', t); break; }
      case 'ch8_p3_s3_q1b_tank_2_3': { const y0 = T('Q1(b): Water Tank — Open 2/3 Hour', PAL.cyan); waterTank3D(ctx, BX(y0, 16), 14 / 30, 'Filled = 14/30 (= 7/15)', '(2/3) x (7/10) = 7/15', t); break; }
      case 'ch8_p3_s4_q1c_tank_3_4': { const y0 = T('Q1(c): Water Tank — Open 3/4 Hour', PAL.em); waterTank3D(ctx, BX(y0, 16), 21 / 40, 'Filled = 21/40 of tank', '(3/4) x (7/10) = 21/40', t); break; }
      case 'ch8_p3_s5_q1d_tank_7_10': { const y0 = T('Q1(d): Water Tank — Open 7/10 Hour', PAL.pur); waterTank3D(ctx, BX(y0, 16), 49 / 100, 'Filled = 49/100 of tank', '(7/10) x (7/10) = 49/100', t); break; }
      case 'ch8_p3_s6_q1e_tank_full': { const y0 = T('Q1(e) Try This: Time to Fill 100% FULL Tank!', PAL.gold); waterTank3D(ctx, BX(y0, 16), 1.0, 'Time = 10/7 hrs (1 3/7 hrs)', '(10/7) x (7/10) = 1 FULL tank!', t); break; }
      case 'ch8_p3_s7_q2a_somu_krishna': {
        const y0 = T('Q2(a): Somu Land — Road (1/6) & Krishna (5/12)', PAL.em);
        const bx = BX(y0, 42); const w = 360, h = 150, x = bx.x + (bx.w - w) / 2, y = bx.y + 52;
        box3D(ctx, x, y, w / 6, h, PAL.gr, 1, 12); txt(ctx, 'Road\n1/6', x + w / 12, y + h / 2, PAL.wh, 12);
        box3D(ctx, x + w / 6, y, (w * 5 / 6) * 0.5, h, PAL.sky, ez(seg(t, 1, 3)), 14);
        txt(ctx, 'Krishna = 5/12', x + w / 6 + (w * 5 / 12) / 2, y + h / 2, PAL.gold, 15);
        box3D(ctx, x + w / 6 + w * 5 / 12, y, w * 5 / 12, h, PAL.wh, 0.5, 10);
        foot('Remaining = 5/6   |   Krishna = 1/2 of 5/6 = 5/12', PAL.em);
        break;
      }
      case 'ch8_p3_s8_q2b_somu_bora': {
        const y0 = T('Q2(b): Somu Land — Bora Gets 1/3 of 5/6 = 5/18', PAL.pink);
        const bx = BX(y0, 42); const w = 360, h = 150, x = bx.x + (bx.w - w) / 2, y = bx.y + 52;
        box3D(ctx, x, y, w / 6, h, PAL.gr, 1, 10);
        box3D(ctx, x + w / 6, y, w * 5 / 12, h, PAL.sky, 0.7, 10);
        box3D(ctx, x + w * 7 / 12, y, w * 5 / 18, h, PAL.pink, ez(seg(t, 0.8, 3)), 16);
        txt(ctx, 'Bora\n5/18', x + w * 7 / 12 + w * 5 / 36, y + h / 2, PAL.gold, 15);
        box3D(ctx, x + w * 31 / 36, y, w * 5 / 36, h, PAL.wh, 0.4, 8);
        foot('Bora = (1/3) x (5/6) = 5/18 of original land!', PAL.pink);
        break;
      }
      case 'ch8_p3_s9_q2c_somu_keeps': {
        const y0 = T('Q2(c): Somu Keeps 5/36 of Original Land!', PAL.gold);
        const bx = BX(y0, 42); const w = 360, h = 150, x = bx.x + (bx.w - w) / 2, y = bx.y + 52;
        box3D(ctx, x, y, w / 6, h, PAL.gr, 1, 10); txt(ctx, '1/6', x + w / 12, y + h / 2, PAL.wh, 12);
        box3D(ctx, x + w / 6, y, w * 5 / 12, h, PAL.sky, 0.8, 10); txt(ctx, '5/12', x + w / 6 + w * 5 / 24, y + h / 2, PAL.wh, 14);
        box3D(ctx, x + w * 7 / 12, y, w * 5 / 18, h, PAL.pink, 0.8, 10); txt(ctx, '5/18', x + w * 7 / 12 + w * 5 / 36, y + h / 2, PAL.wh, 14);
        box3D(ctx, x + w * 31 / 36, y, w * 5 / 36, h, PAL.gold, ez(seg(t, 0.8, 3)), 18);
        txt(ctx, '5/36', x + w * 31 / 36 + w * 5 / 72, y + h / 2, '#0f172a', 13);
        foot('Check: 6/36 + 15/36 + 10/36 + 5/36 = 36/36 = 1!', PAL.em);
        break;
      }
      case 'ch8_p3_s10_q3_rect_area_36': {
        const y0 = T('Q3: 3D Rectangle Area = (15/4) x (48/5) = 36 sq. ft', PAL.em);
        const bx = BX(y0, 42); const rw2 = 290, rh2 = 135, x = bx.x + (bx.w - rw2) / 2, y = bx.y + 62;
        box3D(ctx, x, y, rw2, rh2, PAL.em, ez(seg(t, 0.3, 2.2)), 18);
        hand(ctx, 'Length = 9 3/5 ft = 48/5 ft', x + rw2 / 2, y + rh2 + 26, PAL.sky, 16);
        hand(ctx, '3 3/4 ft\n(15/4)', x - 44, y + rh2 / 2, PAL.pink, 14);
        hand(ctx, 'Area = 36 sq. ft!', x + rw2 / 2, y + rh2 / 2, PAL.gold, 24);
        foot('Cancel 15/5 = 3 and 48/4 = 12  ->  3 x 12 = 36 sq. ft!', PAL.gold);
        break;
      }
      case 'ch8_p3_s11_q4_four_saplings': {
        const y0 = T('Q4: 4 Saplings = ONLY 3 Gaps (3 x 3/4 = 2 1/4 m!)', PAL.lime);
        const bx = BX(y0, 42); const x0 = bx.x + 65, x1 = bx.x + bx.w - 65, gy = bx.y + 185, step = (x1 - x0) / 3;
        ctx.save(); ctx.strokeStyle = PAL.amb; ctx.lineWidth = 4; ctx.beginPath(); ctx.moveTo(x0 - 20, gy); ctx.lineTo(x1 + 20, gy); ctx.stroke(); ctx.restore();
        for (let i = 0; i < 4; i++) {
          const sx = x0 + i * step;
          ctx.save(); ctx.strokeStyle = '#92400e'; ctx.lineWidth = 6; ctx.beginPath(); ctx.moveTo(sx, gy); ctx.lineTo(sx, gy - 44); ctx.stroke();
          dot(ctx, sx, gy - 58, PAL.em, 20); ctx.restore();
          txt(ctx, `S${i + 1}`, sx, gy + 20, PAL.wh, 13);
          if (i < 3) {
            curveArrow(ctx, sx + 8, gy - 14, sx + step / 2, gy - 34, sx + step - 8, gy - 14, PAL.sky, ez(seg(t, 0.8 + i * 0.7, 1.8 + i * 0.7)));
            hand(ctx, '3/4 m', sx + step / 2, gy - 40, PAL.gold, 14);
          }
        }
        foot('Total = 3 gaps x (3/4 m) = 9/4 m = 2 1/4 m!', PAL.gold);
        break;
      }
      case 'ch8_p3_s12_q5_heavier_balance': {
        const y0 = T('Q5: 3D Pan Balance — 400 g vs 600 g!', PAL.amb);
        const bx = BX(y0, 42); const cx = bx.x + bx.w / 2, py = bx.y + 165, tilt = 0.22 * ez(seg(t, 1.2, 3.6));
        ctx.save(); ctx.translate(cx, py); ctx.rotate(tilt);
        box3D(ctx, -145, -6, 290, 12, PAL.amb, 1, 6);
        box3D(ctx, -155, -52, 86, 44, PAL.sky, 1, 10); txt(ctx, '400 g', -112, -30, PAL.wh, 16);
        box3D(ctx, 69, -68, 86, 60, PAL.em, 1, 12); txt(ctx, '600 g', 112, -38, PAL.gold, 17);
        ctx.restore();
        prism(ctx, [[cx - 26, py + 58], [cx + 26, py + 58], [cx, py + 4]], PAL.gr, 1, 10);
        foot('3/20 of 4 kg (600 g) is HEAVIER than 12/15 of 500 g (400 g)!', PAL.em);
        break;
      }
      case 'ch8_p3_s13_product_size_3cases': {
        const y0 = T('3 Situations: Does Multiplication Grow or Shrink?', PAL.pur);
        const bx = BX(y0, 36); const x = bx.x + 28, w = bx.w - 56;
        const rows = [
          ['Both > 1:  (4/3) x 4 = 16/3', 'GREATER than both!', PAL.em],
          ['Both in (0,1):  (3/4) x (2/5) = 6/20', 'LESS than both!', PAL.red],
          ['One (0,1), One > 1:  (3/4) x 5 = 15/4', 'BETWEEN them!', PAL.gold],
        ];
        rows.forEach((r, i) => {
          const yy = bx.y + 22 + i * 86;
          box3D(ctx, x, yy, w, 66, r[2], ez(seg(t, 0.4 + i * 1.1, 1.4 + i * 1.1)), 10);
          hand(ctx, r[0], x + w / 2, yy + 22, PAL.wh, 15);
          txt(ctx, r[1], x + w / 2, yy + 48, r[2], 14);
        });
        foot('Multiply by (0,1) -> LESS  |  Multiply by > 1 -> GREATER', PAL.sky);
        break;
      }
      case 'ch8_p3_s14_order_commutativity': {
        const y0 = T('Order of Multiplication: (1/2)x(1/4) = (1/4)x(1/2) = 1/8', PAL.sky);
        const bx = BX(y0, 40);
        unitGrid3D(ctx, { x: bx.x, y: bx.y, w: bx.w * 0.5, h: bx.h }, 1, 2, 1, 4, t);
        unitGrid3D(ctx, { x: bx.x + bx.w * 0.5, y: bx.y, w: bx.w * 0.5, h: bx.h }, 1, 4, 1, 2, t);
        foot('Same rectangle rotated 90° -> Area is STILL 1/8!', PAL.gold);
        break;
      }

      // ================= PART 4 =================
      case 'ch8_p4_s1_div_missing_factor': {
        const y0 = T('8.2 Division = Missing-Factor Multiplication!', PAL.sky);
        divFlip3D(ctx, BX(y0, 24), 3, 1, 2, 3, '9/2 (= 4 1/2)', '(2/3) x (3/2) = 1  ->  times 3 = 3!', t);
        break;
      }
      case 'ch8_p4_s2_reciprocal_brahmagupta': {
        const y0 = T('Brahmagupta (628 CE): (2/3) ÷ (3/5) = (2/3) x (5/3)', PAL.gold);
        divFlip3D(ctx, BX(y0, 24), 2, 3, 3, 5, '10/9 (= 1 1/9)', 'Reciprocal of Divisor 3/5 is 5/3!', t);
        break;
      }
      case 'ch8_p4_s3_quotient_size_rules': {
        const y0 = T('Divisor < 1 Makes Quotient BIGGER Than Dividend!', PAL.pink);
        const bx = BX(y0, 36); const x = bx.x + 28, w = bx.w - 56;
        const cases = [
          ['6 ÷ 3 = 2', 'Divisor 3 > 1  ->  Quotient 2 < 6 (SHRINKS)', PAL.sky],
          ['6 ÷ (1/4) = 24', 'Divisor 1/4 < 1  ->  Quotient 24 > 6 (GROWS!)', PAL.em],
          ['(1/8) ÷ (1/4) = 1/2', 'Divisor 1/4 < 1  ->  1/2 > 1/8 (GROWS!)', PAL.gold],
        ];
        cases.forEach((c, i) => {
          const yy = bx.y + 22 + i * 86;
          box3D(ctx, x, yy, w, 66, c[2], ez(seg(t, 0.4 + i * 1.1, 1.4 + i * 1.1)), 10);
          hand(ctx, c[0], x + w / 2, yy + 22, PAL.wh, 18);
          txt(ctx, c[1], x + w / 2, yy + 48, c[2], 13);
        });
        foot('Dividing by (0,1) = Multiplying by reciprocal > 1!', PAL.em);
        break;
      }
      case 'ch8_p4_s4_ex3_leena_tea': {
        const y0 = T('Ex. 3: Leena Shares 1/4 L Milk Equally in 5 Cups', PAL.amb);
        const bx = BX(y0, 42); const sx = bx.x + (bx.w - 5 * 78) / 2, y = bx.y + 84;
        const p = ez(seg(t, 0.3, 3.6));
        for (let i = 0; i < 5; i++) {
          const pp = Math.max(0, Math.min(1, p * 5 - i));
          box3D(ctx, sx + i * 78, y, 56, 66, PAL.amb, pp, 10);
          txt(ctx, '1/20 L', sx + i * 78 + 28, y + 34, PAL.wh, 13);
          txt(ctx, `Cup ${i + 1}`, sx + i * 78 + 28, y + 84, PAL.sky, 11);
        }
        hand(ctx, '(1/4) ÷ 5 = (1/4) x (1/5) = 1/20 L per cup!', bx.x + bx.w / 2, y + 138, PAL.gold, 18);
        foot('Reciprocal of 5 is 1/5', PAL.em);
        break;
      }
      case 'ch8_p4_s5_ex4_shulbasutra_bricks': {
        const y0 = T('Ex. 4: Shulbasutra (800 BCE) — 1/5 x 1/5 Bricks', PAL.or);
        const bx = BX(y0, 42); const x = bx.x + 56, y = bx.y + 42, w = bx.w - 112, h = 155;
        box3D(ctx, x, y, w, h, PAL.or, 1, 14);
        for (let r = 0; r < 5; r++) for (let c = 0; c < 10; c++) {
          ctx.save(); ctx.strokeStyle = 'rgba(255,255,255,0.28)'; ctx.strokeRect(x + c * (w / 10), y + r * (h / 5), w / 10, h / 5); ctx.restore();
        }
        box3D(ctx, x + 2, y + 2, w / 10, h / 5, PAL.gold, ez(seg(t, 1, 2.5)), 8);
        hand(ctx, '1 brick = 1/25 sq. unit  |  Total = 15/2 sq. units', bx.x + bx.w / 2, y + h + 32, PAL.sky, 15);
        hand(ctx, 'Bricks = (15/2) ÷ (1/25) = 375/2 = 187 1/2!', bx.x + bx.w / 2, y + h + 60, PAL.gold, 17);
        foot('Baudhayana Shulbasutra (c. 800 BCE)', PAL.em);
        break;
      }
      case 'ch8_p4_s6_ex5_four_fountains': {
        const y0 = T('Ex. 5: 4 Fountains Together = 12 Cisterns / Day!', PAL.cyan);
        const bx = BX(y0, 42); const sx = bx.x + 42, w = (bx.w - 84) / 4, y = bx.y + 62;
        const fs = [['F1 (1 d)', '1/day', PAL.sky, 1], ['F2 (1/2 d)', '2/day', PAL.em, 2], ['F3 (1/4 d)', '4/day', PAL.amb, 4], ['F4 (1/5 d)', '5/day', PAL.pink, 5]];
        fs.forEach((f, i) => {
          const bh = 22 * f[3];
          box3D(ctx, sx + i * w + 8, y + 120 - bh, w - 24, bh, f[2], ez(seg(t, 0.3 + i * 0.7, 1.3 + i * 0.7)), 10);
          txt(ctx, f[1], sx + i * w + w / 2 - 4, y + 106 - bh, PAL.gold, 14);
          txt(ctx, f[0], sx + i * w + w / 2 - 4, y + 138, PAL.wh, 12);
        });
        hand(ctx, '1 + 2 + 4 + 5 = 12 cisterns/day  ->  Time = 1/12 day!', bx.x + bx.w / 2, y + 186, PAL.gold, 17);
        foot('Chaturveda Prithudakasvami (c. 860 CE)', PAL.em);
        break;
      }
      case 'ch8_p4_s7_fig8_4_shaded_3_32': { const y0 = T('Fig. 8.4-8.6: Nested Square -> 3/4 x 1/2 x 1/4 = 3/32', PAL.or); shadedSquare(ctx, BX(y0, 16), 'fig8_4', t); break; }
      case 'ch8_p4_s8_p193_puzzle_a_3_8': { const y0 = T('p. 193 Puzzle (a): Diagonal Band = 3/8 of Square', PAL.amb); shadedSquare(ctx, BX(y0, 16), 'p193_a', t); break; }
      case 'ch8_p4_s9_p193_puzzle_b_1_16': { const y0 = T('p. 193 Puzzle (b): 2 Corner Triangles = 1/16', PAL.pink); shadedSquare(ctx, BX(y0, 16), 'p193_b', t); break; }
      case 'ch8_p4_s10_lilavati_dramma_cowrie': {
        const y0 = T('Bhaskara II (1150 CE): 1/1280 of 1280 Cowries = 1!', PAL.gold);
        const bx = BX(y0, 40); const cx = bx.x + bx.w / 2;
        box3D(ctx, cx - 190, bx.y + 34, 380, 68, PAL.pur, ez(seg(t, 0.3, 1.8)), 12);
        hand(ctx, '(1/5) x (1/16) x (1/4) x (1/2) x (2/3) x (3/4)', cx, bx.y + 68, PAL.wh, 16);
        curveArrow(ctx, cx, bx.y + 108, cx, bx.y + 132, cx, bx.y + 150, PAL.gold, ez(seg(t, 1.8, 3.0)));
        box3D(ctx, cx - 155, bx.y + 156, 310, 74, PAL.em, ez(seg(t, 2.8, 4.4)), 14);
        hand(ctx, '= 1/1280 dramma = 1 COWRIE!', cx, bx.y + 193, PAL.gold, 19);
        foot('2 cancels 2, 3 cancels 3 -> 1/(5x16x4x4) = 1/1280!', PAL.em);
        break;
      }
      case 'ch8_p4_s11_medieval_coins_ladder': {
        const y0 = T('Medieval Indian Coin Ladder (Gold -> Cowrie)', PAL.amb);
        const bx = BX(y0, 36); const cx = bx.x + bx.w / 2;
        const coins = [
          ['1 Gold Dinar = 12 Silver Drammas', PAL.gold],
          ['1 Silver Dramma = 4 Copper Panas (1/48 dinar)', PAL.wh],
          ['1 Copper Pana = 30 Cowries  ->  1 cowrie = 1/30 pana', PAL.or],
          ['1 Cowrie = (1/30) x (1/48) = 1/1440 Gold Dinar!', PAL.em],
        ];
        coins.forEach((c, i) => {
          box3D(ctx, cx - 195, bx.y + 16 + i * 68, 390, 50, c[1], ez(seg(t, 0.3 + i * 0.9, 1.2 + i * 0.9)), 10);
          hand(ctx, c[0], cx, bx.y + 41 + i * 68, '#ffffff', 14);
        });
        foot('Multiply reciprocals down the coin ladder!', PAL.sky);
        break;
      }
      case 'ch8_p4_s12_history_bhaskara_grid': {
        const y0 = T('Bhaskara I (629 CE): Visual Grid (1/5) x (1/4) = 1/20', PAL.em);
        unitGrid3D(ctx, BX(y0, 16), 1, 5, 1, 4, t);
        break;
      }

      // ================= PART 5 (ALL 10 Q1 + Q2a-c) =================
      case 'ch8_p5_s1_q1_1_div': { const y0 = T('Q1(1): 3 ÷ (7/9) = 3 x (9/7) = 27/7', PAL.sky); divFlip3D(ctx, BX(y0, 20), 3, 1, 7, 9, '27/7 (= 3 6/7)', 'Reciprocal of 7/9 is 9/7', t); break; }
      case 'ch8_p5_s2_q1_2_div': { const y0 = T('Q1(2): (14/4) ÷ 2 = (14/4) x (1/2) = 7/4', PAL.em); divFlip3D(ctx, BX(y0, 20), 14, 4, 2, 1, '7/4 (= 1 3/4)', 'Cancel 14 & 2 -> 7/4!', t); break; }
      case 'ch8_p5_s3_q1_3_div': { const y0 = T('Q1(3): (2/3) ÷ (2/3) = (2/3) x (3/2) = 1', PAL.gold); divFlip3D(ctx, BX(y0, 20), 2, 3, 2, 3, '1', 'Cancel 2 with 2 & 3 with 3 -> 1!', t); break; }
      case 'ch8_p5_s4_q1_4_div': { const y0 = T('Q1(4): (14/6) ÷ (7/3) = (14/6) x (3/7) = 1', PAL.cyan); divFlip3D(ctx, BX(y0, 20), 14, 6, 7, 3, '1', '14/7 = 2 and 3/6 = 1/2 -> 2/2 = 1!', t); break; }
      case 'ch8_p5_s5_q1_5_div': { const y0 = T('Q1(5): (4/3) ÷ (3/4) = (4/3) x (4/3) = 16/9', PAL.red); divFlip3D(ctx, BX(y0, 20), 4, 3, 3, 4, '16/9 (= 1 7/9)', 'TRAP: Do NOT cancel before flipping!', t); break; }
      case 'ch8_p5_s6_q1_6_div': { const y0 = T('Q1(6): (7/4) ÷ (1/7) = (7/4) x 7 = 49/4', PAL.or); divFlip3D(ctx, BX(y0, 20), 7, 4, 1, 7, '49/4 (= 12 1/4)', 'Both 7s on top -> 7 x 7 = 49!', t); break; }
      case 'ch8_p5_s7_q1_7_div': { const y0 = T('Q1(7): (8/2) ÷ (4/15) = 4 x (15/4) = 15', PAL.pur); divFlip3D(ctx, BX(y0, 20), 8, 2, 4, 15, '15', '8/2 = 4, cancel 4 with 4 -> 15!', t); break; }
      case 'ch8_p5_s8_q1_8_div': { const y0 = T('Q1(8): (1/5) ÷ (1/9) = (1/5) x 9 = 9/5', PAL.pink); divFlip3D(ctx, BX(y0, 20), 1, 5, 1, 9, '9/5 (= 1 4/5)', 'Reciprocal of 1/9 is 9!', t); break; }
      case 'ch8_p5_s9_q1_9_div': { const y0 = T('Q1(9): (1/6) ÷ (11/12) = (1/6) x (12/11) = 2/11', PAL.lime); divFlip3D(ctx, BX(y0, 20), 1, 6, 11, 12, '2/11', 'Cancel 12 & 6 -> 2/11!', t); break; }
      case 'ch8_p5_s10_q1_10_mixed_div': { const y0 = T('Q1(10): 3 2/3 ÷ 1 3/8 = (11/3) x (8/11) = 8/3', PAL.gold); divFlip3D(ctx, BX(y0, 20), 11, 3, 11, 8, '8/3 (= 2 2/3)', 'Convert mixed first, cancel 11 with 11!', t); break; }
      case 'ch8_p5_s11_q2a_maria_lace': {
        const y0 = T('Q2(a): 8 m Lace ÷ (1/4 m per Bag) = 32 Bags!', PAL.pink);
        distTrack(ctx, BX(y0, 44), 8, 8, 'Each 1 m makes 4 bags -> 8 x 4 = 32 bags!', '8 m lace', t);
        foot('Correct Option: (iii) 8 ÷ (1/4) = 32 bags!', PAL.gold);
        break;
      }
      case 'ch8_p5_s12_q2b_ribbon_badges': {
        const y0 = T('Q2(b): (1/2 m) Ribbon ÷ 8 Badges = 1/16 m Each', PAL.sky);
        distTrack(ctx, BX(y0, 44), 8, 1, '1 badge = (1/2) ÷ 8 = 1/16 m!', '1/2 m ribbon', t);
        foot('Correct Option: (iv) (1/2) ÷ 8 = 1/16 m!', PAL.em);
        break;
      }
      case 'ch8_p5_s13_q2c_baker_loaves': {
        const y0 = T('Q2(c): 5 kg Flour ÷ (1/6 kg/Loaf) = 30 Loaves!', PAL.amb);
        const bx = BX(y0, 42); const sx = bx.x + (bx.w - 5 * 78) / 2, y = bx.y + 76;
        for (let i = 0; i < 5; i++) {
          box3D(ctx, sx + i * 78, y, 60, 74, PAL.amb, ez(seg(t, 0.3 + i * 0.4, 1.2 + i * 0.4)), 10);
          txt(ctx, '1 kg\n6 loaves', sx + i * 78 + 30, y + 38, '#0f172a', 11);
        }
        hand(ctx, '5 ÷ (1/6) = 5 x 6 = 30 loaves!', bx.x + bx.w / 2, y + 128, PAL.gold, 20);
        foot('Correct Option: (iii) 5 ÷ (1/6) = 30 loaves!', PAL.em);
        break;
      }

      // ================= PART 6 =================
      case 'ch8_p6_s1_q3_roti_flour': {
        const y0 = T('Q3: 12 Rotis (1/4 kg) -> 6 Rotis = Half = 1/8 kg', PAL.amb);
        const bx = BX(y0, 42); const cx = bx.x + bx.w / 2;
        box3D(ctx, cx - 156, bx.y + 42, 132, 110, PAL.sky, 1, 12);
        txt(ctx, '12 Rotis', cx - 90, bx.y + 78, PAL.wh, 17); txt(ctx, '1/4 kg', cx - 90, bx.y + 114, PAL.gold, 20);
        curveArrow(ctx, cx - 18, bx.y + 96, cx, bx.y + 78, cx + 18, bx.y + 96, PAL.gold, ez(seg(t, 1, 2.5)));
        txt(ctx, '÷ 2', cx, bx.y + 68, PAL.gold, 15);
        box3D(ctx, cx + 24, bx.y + 42, 132, 110, PAL.em, ez(seg(t, 1.5, 3.2)), 12);
        txt(ctx, '6 Rotis', cx + 90, bx.y + 78, PAL.wh, 17); txt(ctx, '1/8 kg!', cx + 90, bx.y + 114, PAL.gold, 20);
        foot('(1/2) x (1/4 kg) = 1/8 kg (= 125 grams)!', PAL.em);
        break;
      }
      case 'ch8_p6_s2_q4_patiganita_40': {
        const y0 = T('Q4: Sridharacharya Patiganita — Sum = 40!', PAL.gold);
        const bx = BX(y0, 42); const sx = bx.x + 28, w = (bx.w - 56) / 5, y = bx.y + 56;
        [[6, PAL.sky], [10, PAL.em], [13, PAL.amb], [9, PAL.pink], [2, PAL.pur]].forEach((it, i) => {
          const pp = ez(seg(t, 0.3 + i * 0.5, 1.2 + i * 0.5));
          box3D(ctx, sx + i * w + 4, y, w - 12, 82, it[1], pp, 10);
          txt(ctx, `1÷1/${it[0]}`, sx + i * w + w / 2 - 2, y + 24, PAL.wh, 12);
          txt(ctx, `= ${it[0]}`, sx + i * w + w / 2 - 2, y + 58, PAL.gold, 18);
        });
        hand(ctx, '6 + 10 + 13 + 9 + 2 = 40!', bx.x + bx.w / 2, y + 148, PAL.gold, 22);
        foot('Shortcut: 1 ÷ (1/n) = n!', PAL.em);
        break;
      }
      case 'ch8_p6_s3_q5_mira_novel': {
        const y0 = T('Q5: Mira 400-Page Novel — 200 Read, 200 Left!', PAL.sky);
        const bx = BX(y0, 42); const x = bx.x + 42, w = bx.w - 84, y = bx.y + 84, h = 92;
        box3D(ctx, x, y, w * 0.2, h, PAL.sky, ez(seg(t, 0.3, 1.5)), 12); txt(ctx, '1/5\n80 p', x + w * 0.1, y + h / 2, PAL.wh, 13);
        box3D(ctx, x + w * 0.2, y, w * 0.3, h, PAL.pur, ez(seg(t, 1.5, 2.8)), 12); txt(ctx, '3/10\n120 p', x + w * 0.35, y + h / 2, PAL.wh, 14);
        box3D(ctx, x + w * 0.5, y, w * 0.5, h, PAL.em, ez(seg(t, 2.8, 4.2)), 16); txt(ctx, 'LEFT = 1/2\n200 pages!', x + w * 0.75, y + h / 2, PAL.gold, 17);
        foot('80 + 120 = 200 read  ->  400 - 200 = 200 pages left!', PAL.gold);
        break;
      }
      case 'ch8_p6_s4_q6_car_petrol': {
        const y0 = T('Q6: Car Mileage — 16 km/L x (11/4 L) = 44 km!', PAL.em);
        distTrack(ctx, BX(y0, 44), 11, 11, '11 quarter-litres x 4 km = 44 km!', '2 3/4 L (44 km)', t);
        foot('(11/4) x 16 = 11 x 4 = 44 km!', PAL.gold);
        break;
      }
      case 'ch8_p6_s5_q7_train_plane': {
        const y0 = T('Q7: Train (5 1/6 hr) vs Plane (1/2 hr) -> Saves 4 2/3 hr', PAL.cyan);
        const bx = BX(y0, 42); const x = bx.x + 46, w = bx.w - 92;
        box3D(ctx, x, bx.y + 48, w, 46, PAL.or, ez(seg(t, 0.3, 1.8)), 12);
        txt(ctx, 'Train: 5 1/6 hrs (= 31/6 hrs)', x + w / 2, bx.y + 71, PAL.wh, 15);
        box3D(ctx, x, bx.y + 122, w * (3 / 31), 46, PAL.sky, ez(seg(t, 1.5, 2.8)), 12);
        txt(ctx, 'Plane: 1/2 hr (3/6)', x + 70, bx.y + 188, PAL.sky, 14);
        box3D(ctx, x + w * (3 / 31), bx.y + 122, w * (28 / 31), 46, PAL.em, ez(seg(t, 2.6, 4.2)), 14);
        txt(ctx, 'SAVED = 28/6 = 4 2/3 hrs!', x + w * 0.56, bx.y + 145, PAL.gold, 16);
        foot('31/6 - 3/6 = 28/6 = 14/3 = 4 2/3 hours!', PAL.em);
        break;
      }
      case 'ch8_p6_s6_q8_mariam_cake': {
        const y0 = T('Q8: Mariam Cake — 1/5 Left ÷ 3 Friends = 1/15 Each', PAL.pink);
        const bx = BX(y0, 42); const cx = bx.x + bx.w / 2, cy = bx.y + 142, r = 95;
        for (let i = 0; i < 5; i++) {
          const a0 = -Math.PI / 2 + i * (Math.PI * 2 / 5), a1 = a0 + (Math.PI * 2 / 5);
          ctx.save(); ctx.beginPath(); ctx.moveTo(cx, cy); ctx.arc(cx, cy, r, a0, a1); ctx.closePath();
          ctx.fillStyle = i < 4 ? 'rgba(148,163,184,0.22)' : 'rgba(244,114,182,0.55)'; ctx.fill();
          ctx.strokeStyle = i < 4 ? PAL.gr : PAL.gold; ctx.lineWidth = 2.4; ctx.stroke(); ctx.restore();
        }
        // Split the 5th slice (1/5) into 3 mini-slices (1/15 each!)
        const s0 = -Math.PI / 2 + 4 * (Math.PI * 2 / 5);
        for (let k = 1; k < 3; k++) {
          const ak = s0 + k * (Math.PI * 2 / 15);
          ctx.save(); ctx.strokeStyle = PAL.gold; ctx.lineWidth = 2.2;
          ctx.beginPath(); ctx.moveTo(cx, cy); ctx.lineTo(cx + Math.cos(ak) * r, cy + Math.sin(ak) * r); ctx.stroke(); ctx.restore();
        }
        txt(ctx, '4/5 Eaten', cx + 18, cy + 28, PAL.gr, 15);
        txt(ctx, '1/5 ÷ 3 = 1/15!', cx - 78, cy - 86, PAL.gold, 16);
        foot('Each of the 3 friends gets 1/15 of the whole cake!', PAL.em);
        break;
      }
      case 'ch8_p6_s7_q9_compare_improper': {
        const y0 = T('Q9: (565/465) x (707/676) — Both > 1!', PAL.em);
        const bx = BX(y0, 42); const x0 = bx.x + 48, x1 = bx.x + bx.w - 48, y = bx.y + 145;
        ctx.save(); ctx.strokeStyle = PAL.wh; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(x0, y); ctx.lineTo(x1, y); ctx.stroke(); ctx.restore();
        const pts = [[0.08, '0', PAL.gr], [0.35, '1', PAL.wh], [0.55, '707/676', PAL.sky], [0.72, '565/465', PAL.pink], [0.92, 'PRODUCT!', PAL.gold]];
        pts.forEach((pt, i) => {
          const xx = L(x0, x1, pt[0]); dot(ctx, xx, y, pt[2], i === 4 ? 8 : 6);
          txt(ctx, pt[1], xx, y + (i % 2 ? -26 : 28), pt[2], i === 4 ? 15 : 13);
        });
        foot('Product > 1, > 565/465, AND > 707/676 -> (a), (c), (e)!', PAL.gold);
        break;
      }
      case 'ch8_p6_s8_q10_shaded_3_32': { const y0 = T('Q10: Shaded Trapezoid = (3/8) x (1/4) = 3/32!', PAL.or); shadedSquare(ctx, BX(y0, 16), 'q10', t); break; }
      case 'ch8_p6_s9_q11_ant_colony': {
        const y0 = T('Q11 (Fig. 8.7): Ant Colony Splits — 29/32 vs 3/32!', PAL.lime);
        const bx = BX(y0, 40); const x = bx.x + 24, w = bx.w - 48, yTop = bx.y + 34, yBot = bx.y + bx.h - 24;
        // Top food bars
        box3D(ctx, x, yTop - 16, w * 0.56, 26, PAL.em, 1, 6); txt(ctx, 'MANGO TREE (29/32)', x + w * 0.28, yTop - 3, '#0f172a', 12);
        box3D(ctx, x + w * 0.60, yTop - 16, w * 0.40, 26, PAL.red, 1, 6); txt(ctx, 'SUGARCANE (3/32)', x + w * 0.80, yTop - 3, '#ffffff', 12);
        // 5 binary split nodes
        const N1 = [x + w * 0.45, yBot - 38], N2 = [x + w * 0.55, yBot - 92], N3 = [x + w * 0.63, yBot - 142], N4 = [x + w * 0.68, yBot - 188], N5 = [x + w * 0.62, yBot - 224];
        const segs = [
          [[N1[0], yBot], N1, PAL.wh, '1'],
          [N1, [x + w * 0.14, yTop + 14], PAL.em, '1/2'], [N1, N2, PAL.gold, '1/2'],
          [N2, [x + w * 0.28, yTop + 14], PAL.em, '1/4'], [N2, N3, PAL.gold, '1/4'],
          [N3, [x + w * 0.40, yTop + 14], PAL.em, '1/8'], [N3, N4, PAL.gold, '1/8'],
          [N4, [x + w * 0.84, yTop + 14], PAL.red, '1/16'], [N4, N5, PAL.gold, '1/16'],
          [N5, [x + w * 0.50, yTop + 14], PAL.em, '1/32'], [N5, [x + w * 0.68, yTop + 14], PAL.red, '1/32'],
        ];
        segs.forEach(([A, B, col, lb]) => {
          ctx.save(); ctx.strokeStyle = col; ctx.lineWidth = 3.2; ctx.beginPath(); ctx.moveTo(A[0], A[1]); ctx.lineTo(B[0], B[1]); ctx.stroke(); ctx.restore();
          txt(ctx, lb, (A[0] + B[0]) / 2 - 12, (A[1] + B[1]) / 2, col, 11);
        });
        [N1, N2, N3, N4, N5].forEach(P => dot(ctx, P[0], P[1], PAL.red, 6.5));
        foot('Mango = 1/2+1/4+1/8+1/32 = 29/32  |  Sugarcane = 1/16+1/32 = 3/32', PAL.gold, 14);
        break;
      }
      case 'ch8_p6_s10_q12_telescoping': {
        const y0 = T('Q12: Telescoping Domino Cancel -> Always 1/n!', PAL.pur);
        const bx = BX(y0, 42); const sx = bx.x + 36, y = bx.y + 115, sp = 74;
        const frs = [['1', '2'], ['2', '3'], ['3', '4'], ['4', '5'], ['...', '...'], ['9', '10']];
        frs.forEach((f, i) => {
          const xx = sx + i * sp + 20;
          if (f[0] === '...') { txt(ctx, '···', xx, y, PAL.gr, 22); return; }
          box3D(ctx, xx - 22, y - 34, 44, 68, i === 0 || i === 5 ? PAL.gold : PAL.sky, 1, 8);
          frac(ctx, f[0], f[1], xx, y, PAL.wh, 16);
          if (i < 5) txt(ctx, 'x', xx + sp / 2, y, PAL.gr, 16);
        });
        // Diagonal cancel slashes
        const p = ez(seg(t, 1.2, 4.2));
        if (p > 0) {
          ctx.save(); ctx.strokeStyle = PAL.red; ctx.lineWidth = 3;
          for (let i = 0; i < 3; i++) {
            const x1 = sx + i * sp + 20, x2 = sx + (i + 1) * sp + 20;
            ctx.beginPath(); ctx.moveTo(x1 - 10, y + 22); ctx.lineTo(L(x1 - 10, x2 + 10, p), L(y + 22, y - 22, p)); ctx.stroke();
          }
          ctx.restore();
        }
        hand(ctx, 'All middle numbers cancel -> ONLY 1/10 (or 1/n) survives!', bx.x + bx.w / 2, y + 92, PAL.gold, 16);
        foot('(1-1/2)(1-1/3)...(1-1/n) = 1/n!', PAL.em);
        break;
      }
      case 'ch8_p6_s11_master_summary': {
        const y0 = T('Chapter 8 in 5 Glowing Rules', PAL.gold);
        const bx = BX(y0, 24); const x = bx.x + 26, w = bx.w - 52;
        const items = [
          ['1. Multiply:  (a/b) x (c/d) = (ac)/(bd)', PAL.sky],
          ['2. Apavartana:  Cancel common factors FIRST!', PAL.em],
          ['3. Scale:  x (0,1) SHRINKS  |  x (>1) GROWS', PAL.amb],
          ['4. Reciprocal:  (a/b) -> (b/a), Product = 1', PAL.pink],
          ['5. Divide:  (a/b) ÷ (c/d) = (a/b) x (d/c)', PAL.pur],
        ];
        items.forEach((it, i) => {
          const yy = bx.y + 12 + i * 58;
          box3D(ctx, x, yy, w, 44, it[1], ez(seg(t, 0.2 + i * 0.5, 0.9 + i * 0.5)), 8);
          hand(ctx, it[0], x + w / 2, yy + 22, PAL.wh, 15);
        });
        break;
      }
      case 'ch8_p6_s12_puzzle_chess_queens': {
        const y0 = T('Puzzle Time: Non-Attacking 4-Queens & 8-Queens!', PAL.gold);
        const bx = BX(y0, 38);
        // Left: 4x4 solved [2,4,1,3] (0-indexed: [1,3,0,2])
        const drawBoard = (ox, oy, n, sol, title) => {
          const cs = Math.floor((n === 4 ? 132 : 216) / n), sz = cs * n;
          box3D(ctx, ox, oy, sz, sz, PAL.gold, 1, 10);
          for (let r = 0; r < n; r++) for (let c = 0; c < n; c++) {
            ctx.fillStyle = (r + c) % 2 === 0 ? '#e2e8f0' : '#1e293b';
            ctx.fillRect(ox + c * cs, oy + r * cs, cs, cs);
            if (sol[r] === c) {
              dot(ctx, ox + c * cs + cs / 2, oy + r * cs + cs / 2, PAL.gold, cs * 0.36);
              txt(ctx, 'Q', ox + c * cs + cs / 2, oy + r * cs + cs / 2, '#0f172a', n === 4 ? 16 : 13);
            }
          }
          txt(ctx, title, ox + sz / 2, oy + sz + 20, PAL.sky, 13);
        };
        drawBoard(bx.x + 28, bx.y + 68, 4, [1, 3, 0, 2], '4x4: [2, 4, 1, 3]');
        drawBoard(bx.x + 205, bx.y + 26, 8, [0, 4, 7, 5, 2, 6, 1, 3], '8x8: [1,5,8,6,3,7,2,4]');
        foot('Zero row, column, or diagonal attacks!', PAL.em);
        break;
      }
      default: {
        const y0 = T('Working with Fractions', PAL.sky);
        box3D(ctx, rx + 80, y0 + 40, rw - 160, rh - 140, PAL.sky, 1, 14);
        break;
      }
    }
  }
"""
