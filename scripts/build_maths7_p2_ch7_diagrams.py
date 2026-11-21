"""
PEAK Chapter 7 Manim-Grade 3D Visuals for Class 7 Maths (Part-II) Chapter 7: Finding the Unknown
102 unique diag.type cases — NO repeated bridge/scale templates!
Custom 3D mobiles, pulley scales, digital weighbridges, cargo crates, number-line rockets,
sub-zero thermometers, parallel train tracks, algebra tile mats, 3D area models, water tanks,
padlocks, nested brackets, train carriages, tug-of-war beams, mistake detectors, grill, maze & magic trick!
"""

DIAGRAM_JS = r"""
  const PAL = {
    sky: '#38bdf8', em: '#34d399', gold: '#fbbf24', amb: '#f59e0b',
    pink: '#f472b6', pur: '#a855f7', red: '#f87171', cyan: '#22d3ee',
    or: '#fb923c', wh: '#f8fafc', gr: '#94a3b8'
  };
  const clamp = (v, a, b) => Math.max(a, Math.min(b, v));
  const ez = t => { t = clamp(t, 0, 1); return t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2; };
  const seg = (t, t0, t1) => clamp((t - t0) / Math.max(0.01, t1 - t0), 0, 1);
  const L = (a, b, p) => a + (b - a) * p;
  function hexA(h, a) {
    const c = parseInt(h.slice(1), 16);
    return `rgba(${(c >> 16) & 255},${(c >> 8) & 255},${c & 255},${a})`;
  }
  function dot(ctx, p, col, r = 4.8) {
    ctx.save();
    const g = ctx.createRadialGradient(p[0] - r * 0.3, p[1] - r * 0.3, 0.5, p[0], p[1], r);
    g.addColorStop(0, '#ffffff'); g.addColorStop(0.5, col); g.addColorStop(1, hexA(col, 0.7));
    ctx.fillStyle = g; ctx.shadowColor = col; ctx.shadowBlur = 12;
    ctx.beginPath(); ctx.arc(p[0], p[1], r, 0, Math.PI * 2); ctx.fill(); ctx.restore();
  }
  function txt(ctx, s, x, y, col = '#f8fafc', sz = 13, al = 'center') {
    ctx.save(); ctx.font = `bold ${sz}px Inter, sans-serif`; ctx.fillStyle = col;
    ctx.textAlign = al; ctx.textBaseline = 'middle';
    ctx.shadowColor = '#000'; ctx.shadowBlur = 6;
    String(s).split('\n').forEach((ln, i, arr) => ctx.fillText(ln, x, y + (i - (arr.length - 1) / 2) * (sz + 3)));
    ctx.restore();
  }
  function hand(ctx, s, x, y, col = '#fbbf24', sz = 14, al = 'center') {
    ctx.save(); ctx.font = `bold ${sz}px Kalam, cursive, sans-serif`; ctx.fillStyle = col;
    ctx.textAlign = al; ctx.textBaseline = 'middle';
    ctx.shadowColor = '#000'; ctx.shadowBlur = 6; ctx.fillText(s, x, y); ctx.restore();
  }
  function lineP(ctx, a, b, p, col, w = 2.6, dash = null) {
    if (p <= 0.01) return;
    ctx.save(); ctx.strokeStyle = col; ctx.lineWidth = w; ctx.lineCap = 'round';
    ctx.shadowColor = col; ctx.shadowBlur = 9; if (dash) ctx.setLineDash(dash);
    ctx.beginPath(); ctx.moveTo(a[0], a[1]); ctx.lineTo(L(a[0], b[0], p), L(a[1], b[1], p)); ctx.stroke(); ctx.restore();
  }
  function arcAnim(ctx, cx, cy, r, a0, a1, p, col, w = 2.2, dash = null) {
    if (p <= 0.01) return;
    ctx.save(); ctx.strokeStyle = col; ctx.lineWidth = w; ctx.lineCap = 'round';
    ctx.shadowColor = col; ctx.shadowBlur = 10; if (dash) ctx.setLineDash(dash);
    ctx.beginPath(); ctx.arc(cx, cy, r, a0, L(a0, a1, p), a1 < a0); ctx.stroke(); ctx.restore();
  }
  function prism(ctx, pts, col, p = 1, depth = 12) {
    if (p <= 0.02 || pts.length < 3) return;
    ctx.save(); ctx.globalAlpha = clamp(p, 0, 1);
    const dx = depth * 0.55, dy = -depth * 0.45;
    const back = pts.map(pt => [pt[0] + dx, pt[1] + dy]);
    ctx.fillStyle = hexA(col, 0.14); ctx.strokeStyle = hexA(col, 0.42); ctx.lineWidth = 1.2;
    ctx.beginPath(); back.forEach((pt, i) => i ? ctx.lineTo(pt[0], pt[1]) : ctx.moveTo(pt[0], pt[1]));
    ctx.closePath(); ctx.fill(); ctx.stroke();
    for (let i = 0; i < pts.length; i++) {
      ctx.beginPath(); ctx.moveTo(pts[i][0], pts[i][1]); ctx.lineTo(back[i][0], back[i][1]); ctx.stroke();
    }
    const xs = pts.map(q => q[0]), ys = pts.map(q => q[1]);
    const g = ctx.createLinearGradient(Math.min(...xs), Math.min(...ys), Math.max(...xs), Math.max(...ys));
    g.addColorStop(0, hexA(col, 0.36)); g.addColorStop(1, hexA(col, 0.10));
    ctx.fillStyle = g; ctx.strokeStyle = col; ctx.lineWidth = 2.2; ctx.shadowColor = col; ctx.shadowBlur = 12;
    ctx.beginPath(); pts.forEach((pt, i) => i ? ctx.lineTo(pt[0], pt[1]) : ctx.moveTo(pt[0], pt[1]));
    ctx.closePath(); ctx.fill(); ctx.stroke();
    ctx.restore();
  }
  function boxPts(x, y, w, h) {
    return [[x, y], [x + w, y], [x + w, y + h], [x, y + h]];
  }
  function draw3DSphere(ctx, cx, cy, r, col, label = '', p = 1) {
    if (p <= 0.02) return;
    ctx.save(); ctx.globalAlpha = clamp(p, 0, 1);
    const g = ctx.createRadialGradient(cx - r * 0.32, cy - r * 0.32, r * 0.1, cx, cy, r);
    g.addColorStop(0, '#ffffff'); g.addColorStop(0.45, col); g.addColorStop(1, '#0f172a');
    ctx.fillStyle = g; ctx.shadowColor = col; ctx.shadowBlur = 12;
    ctx.beginPath(); ctx.arc(cx, cy, r, 0, Math.PI * 2); ctx.fill();
    if (label) txt(ctx, label, cx, cy, '#ffffff', Math.max(10, Math.round(r * 0.8)));
    ctx.restore();
  }
  function drawIcon3D(ctx, kind, cx, cy, sz, col, label = '', p = 1) {
    if (p <= 0.02) return;
    ctx.save(); ctx.globalAlpha = clamp(p, 0, 1);
    const r = sz * 0.5;
    if (kind === 'leaf') {
      ctx.fillStyle = hexA(PAL.em, 0.45); ctx.strokeStyle = PAL.em; ctx.lineWidth = 2;
      ctx.beginPath(); ctx.ellipse(cx, cy, r * 1.1, r * 0.55, -0.4, 0, Math.PI * 2); ctx.fill(); ctx.stroke();
      lineP(ctx, [cx - r * 0.7, cy + r * 0.3], [cx + r * 0.7, cy - r * 0.3], 1, PAL.wh, 1.5);
    } else if (kind === 'flower') {
      for (let k = 0; k < 5; k++) {
        const a = (k * Math.PI * 2) / 5;
        draw3DSphere(ctx, cx + Math.cos(a) * r * 0.52, cy + Math.sin(a) * r * 0.52, r * 0.42, PAL.pink, '', 1);
      }
      draw3DSphere(ctx, cx, cy, r * 0.36, PAL.gold, '', 1);
    } else if (kind === 'starfish' || kind === 'star') {
      const pts = [];
      for (let k = 0; k < 10; k++) {
        const a = -Math.PI / 2 + (k * Math.PI) / 5;
        const rr = k % 2 === 0 ? r : r * 0.44;
        pts.push([cx + Math.cos(a) * rr, cy + Math.sin(a) * rr]);
      }
      prism(ctx, pts, col || PAL.gold, 1, 8);
    } else if (kind === 'fish') {
      ctx.fillStyle = hexA(col, 0.42); ctx.strokeStyle = col; ctx.lineWidth = 2;
      ctx.beginPath(); ctx.ellipse(cx - r * 0.1, cy, r * 0.85, r * 0.52, 0, 0, Math.PI * 2); ctx.fill(); ctx.stroke();
      ctx.beginPath(); ctx.moveTo(cx + r * 0.65, cy); ctx.lineTo(cx + r * 1.15, cy - r * 0.45); ctx.lineTo(cx + r * 1.15, cy + r * 0.45); ctx.closePath(); ctx.fill(); ctx.stroke();
      dot(ctx, [cx - r * 0.55, cy - r * 0.1], PAL.wh, 2.5);
    } else if (kind === 'book') {
      prism(ctx, boxPts(cx - r * 0.75, cy - r * 0.85, r * 1.5, r * 1.7), PAL.sky, 1, 10);
      lineP(ctx, [cx - r * 0.45, cy - r * 0.4], [cx + r * 0.45, cy - r * 0.4], 1, PAL.wh, 2);
      lineP(ctx, [cx - r * 0.45, cy], [cx + r * 0.45, cy], 1, PAL.gold, 2);
    } else if (kind === 'jar') {
      prism(ctx, boxPts(cx - r * 0.55, cy - r * 0.65, r * 1.1, r * 1.35), PAL.amb, 1, 9);
      prism(ctx, boxPts(cx - r * 0.45, cy - r * 0.9, r * 0.9, r * 0.25), PAL.gold, 1, 6);
    } else if (kind === 'sun') {
      draw3DSphere(ctx, cx, cy, r * 0.62, PAL.gold, '', 1);
      for (let k = 0; k < 8; k++) {
        const a = (k * Math.PI) / 4;
        lineP(ctx, [cx + Math.cos(a) * r * 0.75, cy + Math.sin(a) * r * 0.75], [cx + Math.cos(a) * r * 1.05, cy + Math.sin(a) * r * 1.05], 1, PAL.gold, 2);
      }
    } else if (kind === 'cloud') {
      draw3DSphere(ctx, cx - r * 0.35, cy + r * 0.1, r * 0.44, PAL.sky, '', 1);
      draw3DSphere(ctx, cx + r * 0.35, cy + r * 0.1, r * 0.42, PAL.sky, '', 1);
      draw3DSphere(ctx, cx, cy - r * 0.15, r * 0.54, PAL.cyan, '', 1);
    } else if (kind === 'bolt') {
      const pts = [[cx + r * 0.2, cy - r], [cx - r * 0.4, cy + r * 0.08], [cx + r * 0.05, cy + r * 0.08], [cx - r * 0.25, cy + r], [cx + r * 0.45, cy - r * 0.1], [cx, cy - r * 0.1]];
      prism(ctx, pts, PAL.gold, 1, 7);
    } else if (kind === 'crown') {
      const pts = [[cx - r * 0.85, cy + r * 0.55], [cx - r * 0.85, cy - r * 0.45], [cx - r * 0.35, cy + r * 0.05], [cx, cy - r * 0.75], [cx + r * 0.35, cy + r * 0.05], [cx + r * 0.85, cy - r * 0.45], [cx + r * 0.85, cy + r * 0.55]];
      prism(ctx, pts, PAL.gold, 1, 8);
    } else if (kind === 'octagon') {
      const pts = [];
      for (let k = 0; k < 8; k++) {
        const a = Math.PI / 8 + (k * Math.PI) / 4;
        pts.push([cx + Math.cos(a) * r * 0.85, cy + Math.sin(a) * r * 0.85]);
      }
      prism(ctx, pts, PAL.pur, 1, 9);
    } else if (kind === 'sack') {
      prism(ctx, [[cx - r * 0.7, cy + r * 0.85], [cx - r * 0.55, cy - r * 0.35], [cx + r * 0.55, cy - r * 0.35], [cx + r * 0.7, cy + r * 0.85]], col || PAL.amb, 1, 10);
      prism(ctx, [[cx - r * 0.3, cy - r * 0.35], [cx - r * 0.45, cy - r * 0.85], [cx + r * 0.45, cy - r * 0.85], [cx + r * 0.3, cy - r * 0.35]], PAL.gold, 1, 7);
    } else if (kind === 'kg') {
      prism(ctx, boxPts(cx - r * 0.75, cy - r * 0.65, r * 1.5, r * 1.3), col || PAL.sky, 1, 10);
    } else if (kind === 'bread') {
      prism(ctx, boxPts(cx - r * 0.75, cy - r * 0.5, r * 1.5, r), PAL.or, 1, 10);
    } else if (kind === 'egg') {
      draw3DSphere(ctx, cx, cy, r * 0.68, PAL.wh, '', 1);
    } else if (kind === 'target') {
      draw3DSphere(ctx, cx, cy, r * 0.82, PAL.red, '', 1);
      draw3DSphere(ctx, cx, cy, r * 0.42, PAL.wh, '', 1);
      draw3DSphere(ctx, cx, cy, r * 0.18, PAL.red, '', 1);
    } else if (kind === 'apple') {
      draw3DSphere(ctx, cx, cy + r * 0.08, r * 0.72, PAL.red, '', 1);
      lineP(ctx, [cx, cy - r * 0.55], [cx + r * 0.15, cy - r * 0.9], 1, PAL.em, 2.5);
    } else if (kind === 'orange') {
      draw3DSphere(ctx, cx, cy, r * 0.72, PAL.or, '', 1);
    } else if (kind === 'banana') {
      arcAnim(ctx, cx, cy - r * 0.15, r * 0.78, 0.4, Math.PI - 0.4, 1, PAL.gold, 8);
    } else {
      prism(ctx, boxPts(cx - r * 0.65, cy - r * 0.65, r * 1.3, r * 1.3), col || PAL.sky, 1, 9);
    }
    if (label) txt(ctx, label, cx, cy + r * 1.28, '#f8fafc', 12);
    ctx.restore();
  }
  function drawMobile3D(ctx, B, topVal, leftSpec, rightSpec, p) {
    const cx = B.x + B.w * 0.5, topY = B.y + 38;
    const beamY = topY + 62;
    const lx = B.x + B.w * 0.25, rx = B.x + B.w * 0.75;
    lineP(ctx, [cx, B.y + 8], [cx, beamY], seg(p, 0, 0.25), PAL.gr, 3);
    draw3DSphere(ctx, cx, topY, 22, PAL.gold, String(topVal), seg(p, 0, 0.3));
    lineP(ctx, [lx, beamY], [rx, beamY], seg(p, 0.1, 0.45), PAL.sky, 5);
    dot(ctx, [cx, beamY], PAL.wh, 5.5);
    const drawBranch = (bx, spec, tOff) => {
      lineP(ctx, [bx, beamY], [bx, beamY + 46], seg(p, 0.25 + tOff, 0.55 + tOff), PAL.gr, 2.5);
      const n = spec.length;
      const spread = Math.min(B.w * 0.42, n * 56);
      spec.forEach((it, idx) => {
        const ix = n === 1 ? bx : bx - spread / 2 + (idx * spread) / (n - 1);
        const iy = beamY + 110;
        lineP(ctx, [bx, beamY + 46], [ix, iy - 28], seg(p, 0.3 + tOff, 0.65 + tOff), PAL.gr, 1.8, [4, 3]);
        drawIcon3D(ctx, it.kind, ix, iy, 40, it.col, it.lbl, seg(p, 0.35 + tOff, 0.8 + tOff));
      });
    };
    drawBranch(lx, leftSpec, 0);
    drawBranch(rx, rightSpec, 0.1);
  }
  function drawPanScale3D(ctx, B, leftSpec, rightSpec, p, ansTxt = '') {
    const cx = B.x + B.w * 0.5, baseY = B.y + B.h - 46;
    const fulcH = 110;
    const fulcTop = [cx, baseY - fulcH];
    prism(ctx, [fulcTop, [cx - 34, baseY], [cx + 34, baseY]], PAL.gold, seg(p, 0, 0.3), 12);
    const tilt = (1 - ez(seg(p, 0.1, 0.55))) * 0.08;
    const arm = B.w * 0.34;
    const lp = [cx - Math.cos(tilt) * arm, fulcTop[1] + Math.sin(tilt) * arm];
    const rp = [cx + Math.cos(tilt) * arm, fulcTop[1] - Math.sin(tilt) * arm];
    lineP(ctx, lp, rp, seg(p, 0.1, 0.45), PAL.sky, 6);
    dot(ctx, fulcTop, PAL.gold, 6);
    const drawPan = (pt, spec, sideCol) => {
      const py = pt[1] + 76;
      lineP(ctx, pt, [pt[0] - 42, py], seg(p, 0.2, 0.55), PAL.gr, 2);
      lineP(ctx, pt, [pt[0] + 42, py], seg(p, 0.2, 0.55), PAL.gr, 2);
      prism(ctx, boxPts(pt[0] - 58, py, 116, 12), sideCol, seg(p, 0.2, 0.55), 10);
      const n = spec.length;
      spec.forEach((it, idx) => {
        const ix = n === 1 ? pt[0] : pt[0] - 34 + (idx * 68) / (n - 1);
        const iy = py - 24 - (idx >= 3 ? 28 : 0);
        drawIcon3D(ctx, it.kind, ix, iy, 30, it.col, it.lbl, seg(p, 0.3, 0.85));
      });
    };
    drawPan(lp, leftSpec, PAL.sky);
    drawPan(rp, rightSpec, PAL.em);
    if (ansTxt && p > 0.65) {
      hand(ctx, ansTxt, cx, baseY - fulcH - 54, PAL.em, 18);
    }
  }
  function drawMatchstick(ctx, a, b, p) {
    if (p <= 0.02) return;
    lineP(ctx, a, b, p, PAL.gold, 4);
    if (p > 0.8) dot(ctx, b, PAL.red, 4.2);
  }
  function drawNumberLineJump3D(ctx, B, pts, jumps, col, ansTxt, p) {
    const cy = B.y + B.h * 0.54;
    const x0 = B.x + 36, x1 = B.x + B.w - 36;
    lineP(ctx, [x0, cy], [x1, cy], seg(p, 0, 0.3), PAL.gr, 3);
    const n = pts.length;
    const pos = i => x0 + 24 + (i * (x1 - x0 - 48)) / Math.max(1, n - 1);
    pts.forEach((lbl, i) => {
      const px = pos(i);
      lineP(ctx, [px, cy - 8], [px, cy + 8], seg(p, 0.1, 0.4), PAL.wh, 2);
      dot(ctx, [px, cy], i === n - 1 ? PAL.em : col, i === n - 1 ? 7 : 5);
      txt(ctx, String(lbl), px, cy + 26, i === n - 1 ? PAL.em : PAL.wh, 14);
    });
    jumps.forEach((jm, i) => {
      const ax = pos(jm.from), bx = pos(jm.to), mx = (ax + bx) / 2, r = Math.abs(bx - ax) / 2;
      arcAnim(ctx, mx, cy, r, Math.PI, Math.PI * 2, seg(p, 0.25 + i * 0.15, 0.75 + i * 0.15), jm.col || PAL.gold, 3);
      txt(ctx, jm.lbl, mx, cy - r - 16, jm.col || PAL.gold, 14);
    });
    if (ansTxt && p > 0.65) hand(ctx, ansTxt, B.x + B.w / 2, B.y + 38, PAL.em, 19);
  }
  function drawThermometer3D(ctx, B, ticks, valIdx, col, titleTxt, p) {
    const cx = B.x + B.w * 0.42, topY = B.y + 34, botY = B.y + B.h - 48;
    prism(ctx, boxPts(cx - 16, topY, 32, botY - topY), PAL.sky, seg(p, 0, 0.4), 10);
    const n = ticks.length;
    ticks.forEach((tk, i) => {
      const ty = topY + 18 + (i * (botY - topY - 36)) / Math.max(1, n - 1);
      lineP(ctx, [cx + 16, ty], [cx + 30, ty], seg(p, 0.15, 0.5), PAL.gr, 2);
      txt(ctx, String(tk), cx + 62, ty, i === valIdx ? PAL.em : (tk === 0 ? PAL.gold : PAL.wh), i === valIdx ? 17 : 13);
      if (i === valIdx) {
        draw3DSphere(ctx, cx, ty, 12, col, '', seg(p, 0.4, 0.85));
        lineP(ctx, [cx - 46, ty], [cx - 20, ty], seg(p, 0.45, 0.85), PAL.em, 3);
      }
    });
    if (titleTxt && p > 0.5) hand(ctx, titleTxt, B.x + B.w * 0.76, (topY + botY) / 2, PAL.gold, 16);
  }
  function drawTileMat3D(ctx, B, leftTiles, rightTiles, ansTxt, p) {
    const mx = B.x + B.w * 0.5;
    lineP(ctx, [mx, B.y + 26], [mx, B.y + B.h - 48], seg(p, 0, 0.35), PAL.gold, 2.5, [6, 5]);
    txt(ctx, '=', mx, B.y + B.h * 0.44, PAL.gold, 28);
    const drawSide = (sx, tiles, baseY) => {
      tiles.forEach((tl, i) => {
        const w = tl.w || 46, h = tl.h || 34;
        const px = sx - w / 2 + (tl.dx || 0), py = baseY + i * (h + 10);
        prism(ctx, boxPts(px, py, w, h), tl.col, seg(p, 0.1 + i * 0.08, 0.65), 9);
        txt(ctx, tl.lbl, px + w / 2, py + h / 2, PAL.wh, 13);
      });
    };
    drawSide(B.x + B.w * 0.24, leftTiles, B.y + 42);
    drawSide(B.x + B.w * 0.76, rightTiles, B.y + 42);
    if (ansTxt && p > 0.6) hand(ctx, ansTxt, mx, B.y + B.h - 24, PAL.em, 18);
  }
  function drawGridBlocks3D(ctx, B, cols, rows, cellLbl, col, titleTxt, p) {
    const cw = Math.min(62, (B.w - 40) / cols), ch = Math.min(46, (B.h - 90) / rows);
    const sx = B.x + (B.w - cols * cw) / 2, sy = B.y + 38;
    for (let r = 0; r < rows; r++) {
      for (let c = 0; c < cols; c++) {
        const x = sx + c * cw + 3, y = sy + r * ch + 3;
        prism(ctx, boxPts(x, y, cw - 6, ch - 6), col, seg(p, (r * cols + c) * 0.03, 0.7), 7);
        txt(ctx, cellLbl, x + (cw - 6) / 2, y + (ch - 6) / 2, PAL.wh, 12);
      }
    }
    if (titleTxt && p > 0.6) hand(ctx, titleTxt, B.x + B.w / 2, sy + rows * ch + 34, PAL.em, 17);
  }
  function drawBridgeSlide(ctx, B, lhsText, rhsText, movedTxt, ansText, p) {
    const cx = B.x + B.w * 0.5, cy = B.y + B.h * 0.48;
    lineP(ctx, [cx, B.y + 74], [cx, cy - 22], seg(p, 0, 0.35), PAL.gold, 3, [5, 5]);
    lineP(ctx, [cx, cy + 24], [cx, B.y + B.h - 68], seg(p, 0, 0.35), PAL.gold, 3, [5, 5]);
    txt(ctx, '=', cx, cy, PAL.gold, 34);
    txt(ctx, 'LHS', B.x + B.w * 0.24, B.y + 30, PAL.sky, 14);
    txt(ctx, 'RHS', B.x + B.w * 0.76, B.y + 30, PAL.em, 14);
    hand(ctx, lhsText, B.x + B.w * 0.24, cy - 10, PAL.wh, lhsText.length > 10 ? 18 : 22);
    hand(ctx, rhsText, B.x + B.w * 0.76, cy - 10, PAL.wh, rhsText.length > 10 ? 18 : 22);
    if (movedTxt) {
      arcAnim(ctx, cx, cy - 42, 74, Math.PI, Math.PI * 2, seg(p, 0.25, 0.75), PAL.pink, 2.5, [6, 4]);
      txt(ctx, movedTxt, cx, cy - 128, PAL.pink, 14);
    }
    if (ansText && p > 0.55) {
      hand(ctx, ansText, cx, cy + 78, PAL.em, 21);
      lineP(ctx, [cx - 90, cy + 96], [cx + 90, cy + 96], seg(p, 0.6, 0.95), PAL.em, 2.5);
    }
  }
  function drawMistakeSlide(ctx, B, wrongLines, rightLines, trapMsg, p) {
    const mx = B.x + B.w * 0.5;
    txt(ctx, 'STUDENT WORK (SPOT ERROR)', B.x + B.w * 0.24, B.y + 24, PAL.red, 12);
    txt(ctx, 'CORRECT SOLUTION', B.x + B.w * 0.76, B.y + 24, PAL.em, 12);
    lineP(ctx, [mx, B.y + 18], [mx, B.y + B.h - 54], seg(p, 0, 0.35), PAL.gr, 1.5, [5, 5]);
    wrongLines.forEach((ln, i) => {
      if (p > 0.1 + i * 0.1) hand(ctx, ln, B.x + B.w * 0.24, B.y + 66 + i * 38, i === 1 ? PAL.red : PAL.gr, 15);
    });
    if (p > 0.35 && trapMsg !== 'No Mistake Found!') lineP(ctx, [B.x + 28, B.y + 102], [mx - 22, B.y + 102], seg(p, 0.35, 0.6), PAL.red, 3);
    rightLines.forEach((ln, i) => {
      if (p > 0.3 + i * 0.12) hand(ctx, ln, B.x + B.w * 0.76, B.y + 66 + i * 38, i === rightLines.length - 1 ? PAL.em : PAL.wh, 15);
    });
    if (trapMsg && p > 0.6) txt(ctx, trapMsg, mx, B.y + B.h - 26, PAL.gold, 13);
  }
  function drawMachine3D(ctx, B, inLbl, ops, outLbl, p, reverseNote = '') {
    const cy = B.y + B.h * 0.44;
    const n = ops.length;
    const startX = B.x + 48, endX = B.x + B.w - 48;
    const stepW = (endX - startX) / (n + 1);
    const inSz = inLbl.length > 4 ? 11 : 14;
    const outSz = outLbl.length > 4 ? 11 : 14;
    draw3DSphere(ctx, startX, cy, 28, PAL.sky, '', seg(p, 0, 0.3));
    txt(ctx, inLbl, startX, cy, PAL.wh, inSz);
    ops.forEach((op, i) => {
      const ox = startX + (i + 1) * stepW;
      const bw = clamp(op.lbl.length * 10 + 18, 56, 92);
      lineP(ctx, [ox - stepW + (i === 0 ? 28 : bw * 0.5), cy], [ox - bw * 0.5, cy], seg(p, 0.15 + i * 0.12, 0.45 + i * 0.12), PAL.gold, 3);
      prism(ctx, boxPts(ox - bw * 0.5, cy - 26, bw, 52), op.col || PAL.pur, seg(p, 0.2 + i * 0.12, 0.55 + i * 0.12), 10);
      txt(ctx, op.lbl, ox, cy, PAL.wh, op.lbl.length > 6 ? 12 : 14);
    });
    lineP(ctx, [endX - stepW + 30, cy], [endX - 28, cy], seg(p, 0.5, 0.8), PAL.gold, 3);
    draw3DSphere(ctx, endX, cy, 28, PAL.em, '', seg(p, 0.55, 0.9));
    txt(ctx, outLbl, endX, cy, PAL.wh, outSz);
    if (reverseNote && p > 0.6) hand(ctx, reverseNote, B.x + B.w * 0.5, cy + 78, PAL.gold, 16);
  }
  function renderDiagram(ctx, s, rx, ry, rw, rh, t, hookEnd) {
    const d = s.diag || {};
    const T = (title, col = PAL.sky) => BOARD_LAYOUT.drawDiagramTitle(ctx, title, rx, ry, rw, col);
    const BX = (y0, pad = 34) => ({ x: rx + 10, y: y0 + 6, w: rw - 20, h: Math.max(120, ry + rh - y0 - pad) });
    const foot = (msg, col = PAL.gold, sz = 13) => hand(ctx, msg, rx + rw / 2, ry + rh - 14, col, sz);
    const p = ez(clamp(t / 3.2, 0, 1));
    switch (d.type) {
      case 'ch7_s01_intro_balance': {
        const y0 = T('Balanced Hanger = Equal Left & Right Arms', PAL.gold);
        drawMobile3D(ctx, BX(y0), 'T', [{kind:'crown',col:PAL.gold,lbl:'T/2'}], [{kind:'crown',col:PAL.sky,lbl:'T/2'}], p);
        foot(d.caption); break;
      }
      case 'ch7_s02_fig71': {
        const y0 = T('Fig. 7.1: Leaf (3) + Flower = 8', PAL.pink);
        drawMobile3D(ctx, BX(y0), 16, [{kind:'leaf',col:PAL.em,lbl:'3'},{kind:'flower',col:PAL.pink,lbl:'f=5'}], [{kind:'leaf',col:PAL.em,lbl:'3'},{kind:'flower',col:PAL.pink,lbl:'f=5'}], p);
        foot(d.caption); break;
      }
      case 'ch7_s03_fig72': {
        const y0 = T('Fig. 7.2: Starfish (2) & Ocean Fish', PAL.cyan);
        drawMobile3D(ctx, BX(y0), 24, [{kind:'starfish',col:PAL.or,lbl:'2'},{kind:'starfish',col:PAL.or,lbl:'2'},{kind:'fish',col:PAL.sky,lbl:'8'}], [{kind:'fish',col:PAL.sky,lbl:'8'},{kind:'fish',col:PAL.gr,lbl:'4'}], p);
        foot(d.caption); break;
      }
      case 'ch7_s04_fig73': {
        const y0 = T('Fig. 7.3: Book & Honey Jars', PAL.amb);
        drawMobile3D(ctx, BX(y0), 8, [{kind:'book',col:PAL.sky,lbl:'4'}], [{kind:'jar',col:PAL.amb,lbl:'2'},{kind:'jar',col:PAL.amb,lbl:'2'}], p);
        foot(d.caption); break;
      }
      case 'ch7_s05_fig74': {
        const y0 = T('Fig. 7.4: Sun (5), Cloud & Bolts', PAL.gold);
        drawMobile3D(ctx, BX(y0), 18, [{kind:'sun',col:PAL.gold,lbl:'5'},{kind:'cloud',col:PAL.sky,lbl:'4'}], [{kind:'bolt',col:PAL.gold,lbl:'3'},{kind:'bolt',col:PAL.gold,lbl:'3'},{kind:'bolt',col:PAL.gold,lbl:'3'}], p);
        foot(d.caption); break;
      }
      case 'ch7_s06_fig75': {
        const y0 = T('Fig. 7.5: Crowns & Octagons', PAL.pur);
        drawMobile3D(ctx, BX(y0), 40, [{kind:'crown',col:PAL.gold,lbl:'5'},{kind:'octagon',col:PAL.pur,lbl:'5'},{kind:'octagon',col:PAL.pur,lbl:'5'},{kind:'octagon',col:PAL.pur,lbl:'5'}], [{kind:'crown',col:PAL.gold,lbl:'5'},{kind:'crown',col:PAL.gold,lbl:'5'},{kind:'crown',col:PAL.gold,lbl:'5'},{kind:'crown',col:PAL.gold,lbl:'5'}], p);
        foot(d.caption); break;
      }
      case 'ch7_s07_fig76': {
        const y0 = T('Fig. 7.6: 3 Bread Loaves = 2 Eggs', PAL.or);
        drawPanScale3D(ctx, BX(y0), [{kind:'bread',col:PAL.or,lbl:'2'},{kind:'bread',col:PAL.or,lbl:'2'},{kind:'bread',col:PAL.or,lbl:'2'}], [{kind:'egg',col:PAL.wh,lbl:'3'},{kind:'egg',col:PAL.wh,lbl:'3'}], p, 'Egg = 3');
        foot(d.caption); break;
      }
      case 'ch7_s08_fig77': {
        const y0 = T('Fig. 7.7: 4 Stars = 1 Star + 2 Targets', PAL.red);
        drawPanScale3D(ctx, BX(y0), [{kind:'star',col:PAL.gold,lbl:'4'},{kind:'star',col:PAL.gold,lbl:'4'},{kind:'star',col:PAL.gold,lbl:'4'},{kind:'star',col:PAL.gold,lbl:'4'}], [{kind:'star',col:PAL.gold,lbl:'4'},{kind:'target',col:PAL.red,lbl:'6'},{kind:'target',col:PAL.red,lbl:'6'}], p, 'y = 6');
        foot(d.caption); break;
      }
      case 'ch7_s09_fig78': {
        const y0 = T('Fig. 7.8: Apples, Orange & Bananas', PAL.em);
        drawPanScale3D(ctx, BX(y0), [{kind:'apple',col:PAL.red,lbl:'10'},{kind:'apple',col:PAL.red,lbl:'10'}], [{kind:'orange',col:PAL.or,lbl:'4'},{kind:'banana',col:PAL.gold,lbl:'8'},{kind:'banana',col:PAL.gold,lbl:'8'}], p, 'Banana = 8');
        foot(d.caption); break;
      }
      case 'ch7_s10_p1_recap': {
        const y0 = T('Part 1 Recap: Mobile & Scale Rules', PAL.gold);
        drawTileMat3D(ctx, BX(y0), [{lbl:'Mobile: T/2',col:PAL.gold,w:130},{lbl:'Cancel Equal',col:PAL.sky,w:130}], [{lbl:'Pan: LHS=RHS',col:PAL.em,w:130},{lbl:'Always Check',col:PAL.pur,w:130}], 'Balance = Equality!', p);
        foot(d.caption); break;
      }
      case 'ch7_s11_eq_concept': {
        const y0 = T('Linear Equation: LHS = RHS', PAL.sky);
        drawPanScale3D(ctx, BX(y0), [{kind:'sack',col:PAL.amb,lbl:'x'},{kind:'kg',col:PAL.sky,lbl:'+2'}], [{kind:'kg',col:PAL.em,lbl:'12'}], p, 'Same Move Both Sides');
        foot(d.caption); break;
      }
      case 'ch7_s12_fig79': {
        const y0 = T('Fig. 7.9: x + 2 = 12', PAL.amb);
        drawPanScale3D(ctx, BX(y0), [{kind:'sack',col:PAL.amb,lbl:'x'},{kind:'kg',col:PAL.sky,lbl:'2 kg'}], [{kind:'kg',col:PAL.em,lbl:'10 kg'},{kind:'kg',col:PAL.sky,lbl:'2 kg'}], p, 'x = 10 kg');
        foot(d.caption); break;
      }
      case 'ch7_s13_fig710': {
        const y0 = T('Fig. 7.10: Dual Pulley 2s = s + 14', PAL.sky);
        const B = BX(y0);
        draw3DSphere(ctx, B.x + B.w * 0.5, B.y + 42, 18, PAL.gold, 'PULLEY', seg(p, 0, 0.35));
        lineP(ctx, [B.x + B.w * 0.28, B.y + 42], [B.x + B.w * 0.72, B.y + 42], seg(p, 0, 0.35), PAL.sky, 4);
        lineP(ctx, [B.x + B.w * 0.28, B.y + 42], [B.x + B.w * 0.28, B.y + 125], seg(p, 0.2, 0.5), PAL.gr, 2.5);
        lineP(ctx, [B.x + B.w * 0.72, B.y + 42], [B.x + B.w * 0.72, B.y + 125], seg(p, 0.2, 0.5), PAL.gr, 2.5);
        drawIcon3D(ctx, 'sack', B.x + B.w * 0.22, B.y + 150, 38, PAL.amb, 's', seg(p, 0.3, 0.7));
        drawIcon3D(ctx, 'sack', B.x + B.w * 0.34, B.y + 150, 38, PAL.amb, 's', seg(p, 0.3, 0.7));
        drawIcon3D(ctx, 'sack', B.x + B.w * 0.64, B.y + 150, 38, PAL.amb, 's', seg(p, 0.3, 0.7));
        drawIcon3D(ctx, 'kg', B.x + B.w * 0.80, B.y + 150, 38, PAL.em, '14 kg', seg(p, 0.3, 0.7));
        hand(ctx, 'Cancel 1 sack -> s = 14 kg', B.x + B.w / 2, B.y + 220, PAL.em, 18);
        foot(d.caption); break;
      }
      case 'ch7_s14_fig711': {
        const y0 = T('Fig. 7.11: Digital Weighbridge 4w = 2w + 21', PAL.pur);
        const B = BX(y0);
        prism(ctx, boxPts(B.x + 28, B.y + 72, 180, 76), PAL.pur, seg(p, 0, 0.5), 10);
        txt(ctx, '4 Sacks (4w)\n= 42.0 kg', B.x + 118, B.y + 110, PAL.wh, 14);
        prism(ctx, boxPts(B.x + 245, B.y + 72, 195, 76), PAL.em, seg(p, 0.2, 0.7), 10);
        txt(ctx, '2 Sacks + 21 kg\n2w = 21 kg', B.x + 342, B.y + 110, PAL.wh, 14);
        hand(ctx, 'w = 21 / 2 = 10.5 kg', B.x + B.w / 2, B.y + 195, PAL.gold, 19);
        foot(d.caption); break;
      }
      case 'ch7_s15_fig712': {
        const y0 = T('Fig. 7.12: Warehouse Crates 90y + 50 = 60y + 500', PAL.em);
        const B = BX(y0);
        prism(ctx, boxPts(B.x + 30, B.y + 48, 175, 110), PAL.amb, seg(p, 0, 0.5), 14);
        txt(ctx, '90 Sacks\n+ 50 kg', B.x + 117, B.y + 103, PAL.wh, 15);
        prism(ctx, boxPts(B.x + 255, B.y + 48, 175, 110), PAL.sky, seg(p, 0.2, 0.7), 14);
        txt(ctx, '60 Sacks\n+ 500 kg', B.x + 342, B.y + 103, PAL.wh, 15);
        hand(ctx, '30y = 450  ->  y = 15 kg', B.x + B.w / 2, B.y + 200, PAL.em, 19);
        foot(d.caption); break;
      }
      case 'ch7_s16_match99': {
        const y0 = T('Matchstick Triangles: 2n + 1 = 99', PAL.gold);
        const B = BX(y0);
        const bx = B.x + 48, by = B.y + B.h * 0.62, sz = 78;
        for (let k = 0; k < 4; k++) {
          const x0 = bx + k * sz, x1 = x0 + sz, xm = (x0 + x1) / 2, ym = by - sz * 0.86;
          if (k === 0) drawMatchstick(ctx, [x0, by], [xm, ym], seg(p, 0, 0.4));
          drawMatchstick(ctx, [xm, ym], [x1, by], seg(p, 0.1 + k * 0.12, 0.5 + k * 0.12));
          drawMatchstick(ctx, [x0, by], [x1, by], seg(p, 0.15 + k * 0.12, 0.55 + k * 0.12));
        }
        hand(ctx, '3 + 2 + 2 + ... = 2n + 1 = 99  ->  n = 49', B.x + B.w * 0.5, B.y + 42, PAL.em, 17);
        foot(d.caption); break;
      }
      case 'ch7_s17_match200': {
        const y0 = T('Can 2n + 1 Equal 200?', PAL.red);
        const B = BX(y0);
        prism(ctx, boxPts(B.x + 32, B.y + 56, 175, 92), PAL.gold, seg(p, 0, 0.5), 10);
        txt(ctx, '2n + 1\nALWAYS ODD', B.x + 119, B.y + 102, PAL.wh, 15);
        prism(ctx, boxPts(B.x + 255, B.y + 56, 175, 92), PAL.sky, seg(p, 0.2, 0.7), 10);
        txt(ctx, '200\nEVEN!', B.x + 342, B.y + 102, PAL.wh, 15);
        hand(ctx, 'n = 99.5 (Not Whole) -> IMPOSSIBLE!', B.x + B.w / 2, B.y + 195, PAL.red, 17);
        foot(d.caption); break;
      }
      case 'ch7_s18_p172_q1a': {
        const y0 = T('p. 172 Q1(a): Number-Line Jump x - 4 = 11', PAL.sky);
        drawNumberLineJump3D(ctx, BX(y0), [11, 12, 13, 14, 15], [{from:0,to:4,lbl:'+4',col:PAL.gold}], PAL.sky, 'x = 11 + 4 = 15', p);
        foot(d.caption); break;
      }
      case 'ch7_s19_p172_q1b': {
        const y0 = T('p. 172 Q1(b): Elevator Floor Gauge 4 + s = 4', PAL.em);
        drawThermometer3D(ctx, BX(y0), [6, 5, 4, 3, 2, 0], 2, PAL.em, 'Zero Move!\ns = 0', p);
        foot(d.caption); break;
      }
      case 'ch7_s20_p172_q1c': {
        const y0 = T('p. 172 Q1(c): Split 70 Into 7 Equal Cubes', PAL.gold);
        drawGridBlocks3D(ctx, BX(y0), 7, 1, '10', PAL.gold, '7 * u = 70  ->  u = 10', p);
        foot(d.caption); break;
      }
      case 'ch7_s21_p172_q1d': {
        const y0 = T('p. 172 Q1(d): Sub-Zero Thermometer m + 15 = 5', PAL.pink);
        drawThermometer3D(ctx, BX(y0), [10, 5, 0, -5, -10, -15], 4, PAL.pink, '5 - 15 = -10\nm = -10', p);
        foot(d.caption); break;
      }
      case 'ch7_s22_p172_q1e': {
        const y0 = T('p. 172 Q1(e): 15-Slot Crate (6 Each) = 90', PAL.cyan);
        drawGridBlocks3D(ctx, BX(y0), 5, 3, '6', PAL.cyan, '15 * 6 = 90  ->  u = 90', p);
        foot(d.caption); break;
      }
      case 'ch7_s23_p172_q2': {
        const y0 = T('p. 172 Q2: Parallel Tracks x + 4 vs x + 5', PAL.red);
        const B = BX(y0);
        lineP(ctx, [B.x + 48, B.y + 82], [B.x + B.w - 48, B.y + 82], seg(p, 0, 0.5), PAL.sky, 4);
        lineP(ctx, [B.x + 48, B.y + 132], [B.x + B.w - 48, B.y + 132], seg(p, 0.2, 0.7), PAL.pink, 4);
        txt(ctx, 'y = x + 4', B.x + B.w / 2, B.y + 62, PAL.sky, 14);
        txt(ctx, 'y = x + 5 (Never Intersect!)', B.x + B.w / 2, B.y + 154, PAL.pink, 14);
        hand(ctx, '4 = 5 (False!)  ->  NO SOLUTION', B.x + B.w / 2, B.y + 205, PAL.red, 18);
        foot(d.caption); break;
      }
      case 'ch7_s24_p2_recap': {
        const y0 = T('Part 2 Recap: Inverse Operations', PAL.gold);
        drawMachine3D(ctx, BX(y0), 'LHS', [{lbl:'+ <-> -',col:PAL.sky},{lbl:'* <-> /',col:PAL.pur}], 'RHS', p, 'Equal Moves Both Sides!');
        foot(d.caption); break;
      }
      case 'ch7_s25_word_concept': {
        const y0 = T('Word Story -> Equation Pipeline', PAL.em);
        drawMachine3D(ctx, BX(y0), 'Story', [{lbl:'Let x',col:PAL.sky},{lbl:'LHS=RHS',col:PAL.gold},{lbl:'Solve',col:PAL.pur}], 'Answer', p, 'Always Write Units & Check!');
        foot(d.caption); break;
      }
      case 'ch7_s26_ex7': {
        const y0 = T('Ex 7: 3k + 1 = 100', PAL.gold);
        const B = BX(y0);
        const bx = B.x + 55, by = B.y + B.h * 0.65, sz = 74;
        for (let k = 0; k < 3; k++) {
          const x0 = bx + k * (sz + 14), x1 = x0 + sz, xm = (x0 + x1) / 2, ym = by - sz * 0.86;
          drawMatchstick(ctx, [x0, by], [xm, ym], seg(p, 0, 0.5));
          drawMatchstick(ctx, [xm, ym], [x1, by], seg(p, 0.1, 0.6));
          drawMatchstick(ctx, [x0, by], [x1, by], seg(p, 0.2, 0.7));
        }
        hand(ctx, 'k = 33rd Position -> 3(33) + 1 = 100', B.x + B.w * 0.5, B.y + 42, PAL.em, 17);
        foot(d.caption); break;
      }
      case 'ch7_s27_ex8': {
        const y0 = T('Ex 8: Cake Rs 50 + Rs 25/plate = Rs 500', PAL.pink);
        const B = BX(y0);
        prism(ctx, boxPts(B.x + 30, B.y + 60, 120, 72), PAL.pink, seg(p, 0, 0.5), 10);
        txt(ctx, 'Cake\nRs 50', B.x + 90, B.y + 96, PAL.wh, 14);
        prism(ctx, boxPts(B.x + 175, B.y + 60, 250, 72), PAL.sky, seg(p, 0.2, 0.7), 10);
        txt(ctx, '18 Plates x Rs 25 = Rs 450\n(5 Family + 13 Friends)', B.x + 300, B.y + 96, PAL.wh, 13);
        hand(ctx, 'Friends = 18 - 5 = 13!', B.x + B.w * 0.5, B.y + 185, PAL.em, 20);
        foot(d.caption); break;
      }
      case 'ch7_s28_ex9': {
        const y0 = T('Ex 9: Madhu vs Sujatha Savings', PAL.em);
        const B = BX(y0);
        const ox = B.x + 56, oy = B.y + B.h - 52, w = B.w - 92, h = B.h - 90;
        lineP(ctx, [ox, oy], [ox + w, oy], seg(p, 0, 0.3), PAL.gr, 2);
        lineP(ctx, [ox, oy], [ox, oy - h], seg(p, 0, 0.3), PAL.gr, 2);
        lineP(ctx, [ox, oy - 35], [ox + w * 0.85, oy - h * 0.85], seg(p, 0.2, 0.7), PAL.sky, 3);
        lineP(ctx, [ox, oy - 62], [ox + w * 0.85, oy - h * 0.76], seg(p, 0.25, 0.75), PAL.pink, 3);
        const ix = ox + w * 0.52, iy = oy - h * 0.58;
        dot(ctx, [ix, iy], PAL.gold, 6.5);
        txt(ctx, 'Tie at m = 7 mo\n(Rs 8,550)', ix + 10, iy - 30, PAL.gold, 13);
        foot(d.caption); break;
      }
      case 'ch7_s29_ex10': {
        const y0 = T('Ex 10: Algebra Tile Mat 4x + 5 = 3x + 26', PAL.sky);
        drawTileMat3D(ctx, BX(y0), [{lbl:'x',col:PAL.sky,w:65},{lbl:'x',col:PAL.sky,w:65},{lbl:'x + x + 5',col:PAL.gold,w:120}], [{lbl:'x',col:PAL.sky,w:65},{lbl:'x + x',col:PAL.sky,w:95},{lbl:'+ 26',col:PAL.em,w:80}], 'Cancel 3x -> x + 5 = 26 -> x = 21', p);
        foot(d.caption); break;
      }
      case 'ch7_s30_ex11': {
        const y0 = T('Ex 11: Garden Perimeter = 24 m', PAL.em);
        const B = BX(y0);
        const rx0 = B.x + 85, ry0 = B.y + 52, rw0 = B.w - 170, rh0 = 150;
        prism(ctx, boxPts(rx0, ry0, rw0, rh0), PAL.em, seg(p, 0, 0.6), 12);
        txt(ctx, 'Length = x = 7 m', rx0 + rw0 / 2, ry0 - 18, PAL.gold, 15);
        txt(ctx, 'W = x - 2\n= 5 m', rx0 + rw0 / 2, ry0 + rh0 / 2, PAL.wh, 15);
        hand(ctx, '2(x + x - 2) = 24  ->  x = 7 m', B.x + B.w / 2, ry0 + rh0 + 46, PAL.sky, 17);
        foot(d.caption); break;
      }
      case 'ch7_s31_ex12': {
        const y0 = T('Ex 12: y + 3y = 60', PAL.pur);
        const B = BX(y0);
        prism(ctx, boxPts(B.x + 40, B.y + 68, 95, 56), PAL.sky, seg(p, 0, 0.4), 10);
        txt(ctx, 'y = 15', B.x + 87, B.y + 96, PAL.wh, 15);
        for (let k = 0; k < 3; k++) {
          prism(ctx, boxPts(B.x + 150 + k * 98, B.y + 68, 90, 56), PAL.pur, seg(p, 0.2 + k * 0.1, 0.7), 10);
          txt(ctx, 'y = 15', B.x + 195 + k * 98, B.y + 96, PAL.wh, 14);
        }
        hand(ctx, '4y = 60  ->  15 and 45', B.x + B.w / 2, B.y + 175, PAL.em, 19);
        foot(d.caption); break;
      }
      case 'ch7_s32_ex13': {
        const y0 = T('Ex 13: Decimal Slider 100x + 75 = 250', PAL.gold);
        drawNumberLineJump3D(ctx, BX(y0), ['0', '1.0', '1.75', '2.0'], [{from:0,to:2,lbl:'175/100',col:PAL.gold}], PAL.gold, 'x = 7/4 = 1.75', p);
        foot(d.caption); break;
      }
      case 'ch7_s33_transposition': {
        const y0 = T('Transposition: Cross the "=" Bridge', PAL.pink);
        drawBridgeSlide(ctx, BX(y0), '+ a   or   * a', '- a   or   / a', 'SIGN FLIPS!', '+ <-> -  |  * <-> /', p);
        foot(d.caption); break;
      }
      case 'ch7_s34_ex14': {
        const y0 = T('Ex 14: Sub-Zero Line 11y + 13 = 4y - 8', PAL.cyan);
        drawNumberLineJump3D(ctx, BX(y0), [-4, -3, -2, -1, 0], [{from:4,to:1,lbl:'-21/7 = -3',col:PAL.pink}], PAL.cyan, 'y = -3', p);
        foot(d.caption); break;
      }
      case 'ch7_s35_ex15': {
        const y0 = T('Ex 15: 3D Area Model 2(u + 4) = 15 - 3u', PAL.or);
        drawGridBlocks3D(ctx, BX(y0), 2, 2, 'u | 4', PAL.or, '2u + 8 = 15 - 3u  ->  u = 7/5', p);
        foot(d.caption); break;
      }
      case 'ch7_s36_p181_q1': {
        const y0 = T('p. 181 Q1: Build 5 Equations for x = -2', PAL.sky);
        drawMachine3D(ctx, BX(y0), 'x=-2', [{lbl:'+5',col:PAL.sky},{lbl:'*3',col:PAL.gold},{lbl:'4(x+3)',col:PAL.pur}], '5 Eqns', p, 'Infinitely Many Solutions!');
        foot(d.caption); break;
      }
      case 'ch7_s37_p181_q2a': {
        const y0 = T('Q2(a): Twin 30L Water Tanks (2y = 60)', PAL.sky);
        drawTileMat3D(ctx, BX(y0), [{lbl:'Tank 1: y',col:PAL.sky,w:125},{lbl:'Tank 2: y',col:PAL.sky,w:125}], [{lbl:'Total = 60 L',col:PAL.em,w:135}], 'Each Tank y = 30', p);
        foot(d.caption); break;
      }
      case 'ch7_s38_p181_q2b': {
        const y0 = T('Q2(b): Vertical Gauge -8 = 5x - 3', PAL.pink);
        drawThermometer3D(ctx, BX(y0), [2, 0, -1, -3, -5, -8], 2, PAL.pink, '5x = -5\nx = -1', p);
        foot(d.caption); break;
      }
      case 'ch7_s39_p181_q2c': {
        const y0 = T('Q2(c): Sign-Flipper -53w = -15', PAL.pur);
        drawBridgeSlide(ctx, BX(y0), '-53w', '-15', '(-)/(-) = (+)', 'w = 15/53', p);
        foot(d.caption); break;
      }
      case 'ch7_s40_p181_q2d': {
        const y0 = T('Q2(d): Take-Away Stack 13 - z = 8', PAL.em);
        drawNumberLineJump3D(ctx, BX(y0), [8, 9, 10, 11, 12, 13], [{from:5,to:0,lbl:'-5',col:PAL.red}], PAL.em, '13 - 5 = 8  ->  z = 5', p);
        foot(d.caption); break;
      }
      case 'ch7_s41_p181_q2e': {
        const y0 = T('Q2(e): Meeting Point k + 8 = 12 - k', PAL.gold);
        drawNumberLineJump3D(ctx, BX(y0), [0, 1, 2, 3, 4], [{from:0,to:2,lbl:'k=2',col:PAL.gold}], PAL.gold, 'Both Sides = 10 at k = 2', p);
        foot(d.caption); break;
      }
      case 'ch7_s42_p181_q2f': {
        const y0 = T('Q2(f): 6-Segment Bar 7m = m - 3', PAL.cyan);
        drawGridBlocks3D(ctx, BX(y0), 6, 1, '-1/2', PAL.cyan, '6m = -3  ->  m = -1/2', p);
        foot(d.caption); break;
      }
      case 'ch7_s43_p181_q2g': {
        const y0 = T('Q2(g): 3 Towers vs 1 Tower + 10', PAL.or);
        drawTileMat3D(ctx, BX(y0), [{lbl:'n = 5',col:PAL.or,w:95},{lbl:'n = 5',col:PAL.or,w:95},{lbl:'n = 5',col:PAL.or,w:95}], [{lbl:'n = 5',col:PAL.sky,w:95},{lbl:'+ 10',col:PAL.em,w:95}], '2n = 10  ->  n = 5', p);
        foot(d.caption); break;
      }
      case 'ch7_s44_p181_q3': {
        const y0 = T('Q3: 3-Digit Number Place Values', PAL.gold);
        const B = BX(y0);
        const cards = [{t:'HUNDREDS',v:'u - 6 = 2',c:PAL.sky},{t:'TENS',v:'u - 3 = 5',c:PAL.pur},{t:'UNITS',v:'u = 8',c:PAL.em}];
        cards.forEach((cd, i) => {
          const cx0 = B.x + 30 + i * 150;
          prism(ctx, boxPts(cx0, B.y + 62, 130, 95), cd.c, seg(p, i * 0.12, 0.6 + i * 0.12), 12);
          txt(ctx, cd.t, cx0 + 65, B.y + 88, cd.c, 12);
          hand(ctx, cd.v, cx0 + 65, B.y + 125, PAL.wh, 17);
        });
        hand(ctx, 'Number = 258 (2 + 5 + 8 = 15)', B.x + B.w / 2, B.y + 205, PAL.gold, 19);
        foot(d.caption); break;
      }
      case 'ch7_s45_p181_q4': {
        const y0 = T('Q4: Brick = 1/2 Brick + 1 kg', PAL.red);
        drawPanScale3D(ctx, BX(y0), [{kind:'kg',col:PAL.red,lbl:'1 Brick (b)'}], [{kind:'kg',col:PAL.amb,lbl:'1/2 Brick'},{kind:'kg',col:PAL.sky,lbl:'1 kg'}], p, 'b = 2 kg');
        foot(d.caption); break;
      }
      case 'ch7_s46_p181_q5': {
        const y0 = T('Q5: x/4 + 9 = x', PAL.sky);
        const B = BX(y0);
        for (let k = 0; k < 4; k++) {
          prism(ctx, boxPts(B.x + 42 + k * 102, B.y + 74, 92, 62), k === 0 ? PAL.sky : PAL.em, seg(p, k * 0.1, 0.7), 10);
          txt(ctx, k === 0 ? 'x/4 = 3' : '3', B.x + 88 + k * 102, B.y + 105, PAL.wh, 14);
        }
        hand(ctx, '3 Quarters = 9  ->  Whole x = 12', B.x + B.w / 2, B.y + 185, PAL.gold, 18);
        foot(d.caption); break;
      }
      case 'ch7_s47_p181_q6a': { const y0 = T('Q6(a): Doubler Lens (* 2)', PAL.em); drawMachine3D(ctx, BX(y0), '13', [{lbl:'* 2',col:PAL.gold}], '26', p, '8k + 2 = 2(4k + 1) = 26'); foot(d.caption); break; }
      case 'ch7_s48_p181_q6b': { const y0 = T('Q6(b): Number-Line Shift (- 1)', PAL.sky); drawNumberLineJump3D(ctx, BX(y0), [11, 12, 13, 14], [{from:2,to:1,lbl:'-1',col:PAL.sky}], PAL.sky, '4k = 13 - 1 = 12', p); foot(d.caption); break; }
      case 'ch7_s49_p181_q6c': { const y0 = T('Q6(c): 4-Cube Split (4k = 12)', PAL.gold); drawGridBlocks3D(ctx, BX(y0), 4, 1, 'k = 3', PAL.gold, 'k = 12 / 4 = 3', p); foot(d.caption); break; }
      case 'ch7_s50_p181_q6d': { const y0 = T('Q6(d): Double Shift (- 2)', PAL.pink); drawNumberLineJump3D(ctx, BX(y0), [10, 11, 12, 13], [{from:3,to:1,lbl:'-2',col:PAL.pink}], PAL.pink, '4k - 1 = 13 - 2 = 11', p); foot(d.caption); break; }
      case 'ch7_s51_p181_q6e': { const y0 = T('Q6(e): Sub-Zero Gauge (-k - 2)', PAL.red); drawThermometer3D(ctx, BX(y0), [3, 0, -3, -5], 3, PAL.red, '-3 - 2 = -5', p); foot(d.caption); break; }
      case 'ch7_s52_mm_concept': {
        const y0 = T('5 Deadly Algebra Traps to Avoid!', PAL.red);
        drawMistakeSlide(ctx, BX(y0), ['1. Wrong Sign', '2. Partial Divide', '3. Bracket Sign'], ['1. Flip +/-', '2. Divide ALL', '3. Check LHS=RHS'], 'Always Verify Your Solution!', p);
        foot(d.caption); break;
      }
      case 'ch7_s53_mm_c1': { const y0 = T('Card 1: 4x + 6 = 10', PAL.red); drawMistakeSlide(ctx, BX(y0), ['4x = 10 + 6', 'x = 4'], ['4x = 10 - 6', '4x = 4 -> x = 1'], 'Trap: +6 becomes -6!', p); foot(d.caption); break; }
      case 'ch7_s54_mm_c2': { const y0 = T('Card 2: 7 - 8z = 5', PAL.red); drawMistakeSlide(ctx, BX(y0), ['8z = 2', 'z = 4'], ['8z = 2', 'z = 2/8 = 1/4'], 'Trap: Divide 2 by 8, NOT 8 by 2!', p); foot(d.caption); break; }
      case 'ch7_s55_mm_c3': { const y0 = T('Card 3: 2v - 4 = 6', PAL.red); drawMistakeSlide(ctx, BX(y0), ['v - 4 = 6 - 2', 'v = 8'], ['2v = 6 + 4 = 10', 'v = 10/2 = 5'], 'Trap: 2v is 2 * v, not 2 + v!', p); foot(d.caption); break; }
      case 'ch7_s56_mm_c4': { const y0 = T('Card 4: 5z + 2 = 3z - 4', PAL.red); drawMistakeSlide(ctx, BX(y0), ['5z + 3z = -4 + 2', 'z = -2/8'], ['5z - 3z = -4 - 2', '2z = -6 -> z = -3'], 'Trap: Flip BOTH signs!', p); foot(d.caption); break; }
      case 'ch7_s57_mm_c5': { const y0 = T('Card 5: 15w - 4w = 26', PAL.red); drawMistakeSlide(ctx, BX(y0), ['15w = 26 + 4w', '15w = 30 -> w = 2'], ['11w = 26', 'w = 26/11'], 'Trap: Cannot add unlike terms!', p); foot(d.caption); break; }
      case 'ch7_s58_mm_c6': { const y0 = T('Card 6: 3x + 1 = -12', PAL.red); drawMistakeSlide(ctx, BX(y0), ['x + 1 = -12/3', 'x = -5'], ['3x = -12 - 1 = -13', 'x = -13/3'], 'Trap: Divide EVERY term!', p); foot(d.caption); break; }
      case 'ch7_s59_mm_c7': { const y0 = T('Card 7: 4(4q + 2) = 50', PAL.red); drawMistakeSlide(ctx, BX(y0), ['4(4q) = 50 - 2', 'q = 3'], ['16q + 8 = 50', '16q = 42 -> q = 21/8'], 'Trap: Expand brackets FIRST!', p); foot(d.caption); break; }
      case 'ch7_s60_mm_c8': { const y0 = T('Card 8: -2(3 - 4x) = 14', PAL.red); drawMistakeSlide(ctx, BX(y0), ['-6 - 8x = 14', 'x = -20/8'], ['-6 + 8x = 14', '8x = 20 -> x = 5/2'], 'Trap: (-2)*(-4x) = +8x!', p); foot(d.caption); break; }
      case 'ch7_s61_mm_c9': { const y0 = T('Card 9: 3(7y + 4) = 9 + 5y', PAL.red); drawMistakeSlide(ctx, BX(y0), ['7y + 4 = 3 + 5y', '2y = 4 - 3 -> y = 1/2'], ['21y + 12 = 9 + 5y', '16y = -3 -> y = -3/16'], 'Trap: Expand first & watch signs!', p); foot(d.caption); break; }
      case 'ch7_s62_history_concept': {
        const y0 = T('History: Bijaganita to Algebra', PAL.gold);
        const B = BX(y0);
        const eras = [{t:'628 CE',n:'Brahmagupta\n(Bijaganita)',c:PAL.gold},{t:'825 CE',n:'Al-Khwarizmi\n(Al-Jabr)',c:PAL.sky},{t:'1150 CE',n:'Bhaskara\n(ya & ru)',c:PAL.em}];
        eras.forEach((er, i) => {
          const ex = B.x + 28 + i * 155;
          prism(ctx, boxPts(ex, B.y + 62, 135, 110), er.c, seg(p, i * 0.15, 0.7 + i * 0.1), 10);
          txt(ctx, er.t, ex + 67, B.y + 88, er.c, 13);
          txt(ctx, er.n, ex + 67, B.y + 130, PAL.wh, 12);
        });
        foot(d.caption); break;
      }
      case 'ch7_s63_ex16_horses': {
        const y0 = T("Ex 16: Bhaskara's Horses (1150 CE)", PAL.gold);
        drawPanScale3D(ctx, BX(y0), [{kind:'kg',col:PAL.em,lbl:'Rs 300'},{kind:'crown',col:PAL.gold,lbl:'6 Horses'}], [{kind:'crown',col:PAL.sky,lbl:'10 Horses'},{kind:'kg',col:PAL.red,lbl:'-Rs 100'}], p, '1 Horse = Rs 100');
        foot(d.caption); break;
      }
      case 'ch7_s64_brahmagupta': {
        const y0 = T("Brahmagupta's Formula: Ax + B = Cx + D", PAL.pur);
        drawMachine3D(ctx, BX(y0), 'A,B,C,D', [{lbl:'D - B',col:PAL.gold},{lbl:'/(A-C)',col:PAL.pur}], 'x = -1', p, 'x = (5 - 3)/(2 - 4) = -1');
        foot(d.caption); break;
      }
      case 'ch7_s65_q1a': { const y0 = T('p. 185 Q1(a): Padlock 5 * ___ - 8 = 37', PAL.sky); drawMachine3D(ctx, BX(y0), '9', [{lbl:'* 5',col:PAL.sky},{lbl:'- 8',col:PAL.or}], '37', p, 'Reverse: 37 + 8 = 45 -> 45/5 = 9'); foot(d.caption); break; }
      case 'ch7_s66_q1b': { const y0 = T('p. 185 Q1(b): Nested Brackets 37-(33-x)=35', PAL.em); drawTileMat3D(ctx, BX(y0), [{lbl:'37 - [2]',col:PAL.em,w:140}], [{lbl:'33 - x = 2',col:PAL.gold,w:140}], 'x = 33 - 2 = 31', p); foot(d.caption); break; }
      case 'ch7_s67_q1c': { const y0 = T('p. 185 Q1(c): -3(-11 + ___) = 45', PAL.pink); drawThermometer3D(ctx, BX(y0), [0, -4, -11, -15], 1, PAL.pink, '-11 + (-4) = -15\nx = -4', p); foot(d.caption); break; }
      case 'ch7_s68_q2': {
        const y0 = T('p. 185 Q2: Equal Rs 50 & Rs 100 Notes', PAL.em);
        const B = BX(y0);
        for (let k = 0; k < 5; k++) {
          prism(ctx, boxPts(B.x + 42 + k * 84, B.y + 58, 72, 42), PAL.sky, seg(p, 0, 0.5), 7);
          txt(ctx, 'Rs 50', B.x + 78 + k * 84, B.y + 79, PAL.wh, 11);
          prism(ctx, boxPts(B.x + 42 + k * 84, B.y + 120, 72, 42), PAL.em, seg(p, 0.2, 0.7), 7);
          txt(ctx, 'Rs 100', B.x + 78 + k * 84, B.y + 141, PAL.wh, 11);
        }
        hand(ctx, '5(50) + 5(100) = 250 + 500 = Rs 750', B.x + B.w / 2, B.y + 204, PAL.gold, 17);
        foot(d.caption); break;
      }
      case 'ch7_s69_q3': {
        const y0 = T('p. 185 Q3: 3 Blobs + 7 Dots = 25', PAL.sky);
        const B = BX(y0);
        for (let k = 0; k < 3; k++) {
          draw3DSphere(ctx, B.x + 110 + k * 130, B.y + 92, 34, '#334155', 'b=6', seg(p, k * 0.12, 0.7));
        }
        for (let j = 0; j < 7; j++) {
          dot(ctx, [B.x + 95 + j * 48, B.y + 165], PAL.sky, 6);
        }
        hand(ctx, '3b + 7 = 25  ->  b = 6 dots each', B.x + B.w / 2, B.y + 215, PAL.em, 17);
        foot(d.caption); break;
      }
      case 'ch7_s70_q4a': { const y0 = T('p. 185 Q4(a): Machine (+3, *4, -5)', PAL.or); drawMachine3D(ctx, BX(y0), '9 / 17', [{lbl:'+3',col:PAL.sky},{lbl:'*4',col:PAL.or},{lbl:'-5',col:PAL.em}], '43 / 75', p, '43->9   |   75->17'); foot(d.caption); break; }
      case 'ch7_s71_q4b': { const y0 = T('p. 186 Q4(b): Split Machine 3x-(x+3)', PAL.pur); drawMachine3D(ctx, BX(y0), '33/115', [{lbl:'3x',col:PAL.or},{lbl:'-(x+3)',col:PAL.sky}], '63/227', p, '2x - 3 = Out -> 33 & 115'); foot(d.caption); break; }
      case 'ch7_s72_q5a': { const y0 = T('p. 186 Q5(i): ? -> /3 -> /3 = +5', PAL.pink); drawMachine3D(ctx, BX(y0), '45', [{lbl:'/ 3',col:PAL.pink},{lbl:'/ 3',col:PAL.pink}], '+5', p, 'Reverse: 5 * 3 * 3 = 45'); foot(d.caption); break; }
      case 'ch7_s73_q5b': { const y0 = T('p. 186 Q5(ii): ? -> -4 -> -4 = -11', PAL.em); drawMachine3D(ctx, BX(y0), '-3', [{lbl:'- 4',col:PAL.em},{lbl:'- 4',col:PAL.em}], '-11', p, 'Reverse: -11 + 4 + 4 = -3'); foot(d.caption); break; }
      case 'ch7_s74_q6': {
        const y0 = T('p. 186 Q6: Taxi Fare = 800 + 20k', PAL.gold);
        const B = BX(y0);
        prism(ctx, boxPts(B.x + 36, B.y + 72, 130, 62), PAL.sky, seg(p, 0, 0.4), 10);
        txt(ctx, 'Fixed\nRs 800', B.x + 101, B.y + 103, PAL.wh, 14);
        prism(ctx, boxPts(B.x + 185, B.y + 72, 240, 62), PAL.gold, seg(p, 0.2, 0.7), 10);
        txt(ctx, '20 * 70 km = Rs 1400', B.x + 305, B.y + 103, PAL.wh, 15);
        hand(ctx, '800 + 20k = 2200  ->  k = 70 km', B.x + B.w / 2, B.y + 182, PAL.em, 19);
        foot(d.caption); break;
      }
      case 'ch7_s75_q7': { const y0 = T('p. 187 Q7: 4-Carriage Split (x + 3x = 76)', PAL.sky); drawGridBlocks3D(ctx, BX(y0), 4, 1, '19', PAL.sky, '4x = 76  ->  19 & 57', p); foot(d.caption); break; }
      case 'ch7_s76_q8': {
        const y0 = T('p. 187 Q8: Window Grill (34 cm)', PAL.cyan);
        const B = BX(y0);
        const wx = B.x + 130, wy = B.y + 22, ww = B.w - 260, wh = B.h - 60;
        prism(ctx, boxPts(wx, wy, ww, wh), PAL.sky, seg(p, 0, 0.4), 10);
        for (let k = 0; k < 4; k++) {
          const ry1 = wy + 34 + k * ((wh - 68) / 4);
          prism(ctx, boxPts(wx + 12, ry1, ww - 24, 10), PAL.gr, seg(p, 0.2 + k * 0.08, 0.75), 5);
        }
        txt(ctx, '34 cm', wx - 34, wy + wh / 2, PAL.gold, 14);
        txt(ctx, 'Gap g = 4 cm', wx + ww + 58, wy + wh / 2, PAL.em, 13);
        foot(d.caption); break;
      }
      case 'ch7_s77_q9': {
        const y0 = T('p. 187 Q9: 4 Juices + 7 Milkshakes = Rs 600', PAL.pink);
        drawPanScale3D(ctx, BX(y0), [{kind:'jar',col:PAL.pink,lbl:'4(m-15)'},{kind:'jar',col:PAL.amb,lbl:'7m'}], [{kind:'kg',col:PAL.em,lbl:'Rs 600'}], p, 'm=60, Juice=45');
        foot(d.caption); break;
      }
      case 'ch7_s78_q10': { const y0 = T('p. 187 Q10: 28p - 36 = 98', PAL.gold); drawMachine3D(ctx, BX(y0), '98', [{lbl:'-2 -> 96',col:PAL.sky},{lbl:'/2 -> 48',col:PAL.em}], '96 & 48', p, '28p-38=96  |  14p-19=48'); foot(d.caption); break; }
      case 'ch7_s79_q11a': { const y0 = T('Q11(a): 6x + 9 = 66', PAL.red); drawMistakeSlide(ctx, BX(y0), ['x + 9 = 11', 'x = 2'], ['6x = 66 - 9 = 57', 'x = 57/6 = 19/2'], 'Divide ALL terms, or subtract 9 first!', p); foot(d.caption); break; }
      case 'ch7_s80_q11b': { const y0 = T('Q11(b): 14y + 24 = 36', PAL.em); drawMistakeSlide(ctx, BX(y0), ['7y + 12 = 18', '7y = 6 -> y = 6/7'], ['All divided by 2!', '100% CORRECT!'], 'No Mistake Found!', p); foot(d.caption); break; }
      case 'ch7_s81_q11c': { const y0 = T('Q11(c): 4x - 5 = 9x + 8', PAL.red); drawMistakeSlide(ctx, BX(y0), ['4x = 9x + 8 - 5', 'x = -5/3'], ['4x = 9x + 8 + 5', '-5x = 13 -> x = -13/5'], 'Fix -5 -> +5 AND final ratio!', p); foot(d.caption); break; }
      case 'ch7_s82_q12a': {
        const y0 = T('Q12(i): Triangle Angles (y)', PAL.sky);
        const B = BX(y0);
        const A = [B.x + B.w * 0.5, B.y + 38], C = [B.x + 85, B.y + B.h - 46], D = [B.x + B.w - 85, B.y + B.h - 46];
        prism(ctx, [A, C, D], PAL.sky, seg(p, 0, 0.6), 12);
        txt(ctx, 'y = 50°', A[0], A[1] + 42, PAL.gold, 14);
        txt(ctx, 'y+15 = 65°', C[0] + 54, C[1] - 18, PAL.em, 13);
        txt(ctx, 'y+15 = 65°', D[0] - 54, D[1] - 18, PAL.em, 13);
        foot(d.caption); break;
      }
      case 'ch7_s83_q12b': {
        const y0 = T('Q12(ii): Triangle Angles (x)', PAL.pur);
        const B = BX(y0);
        const A = [B.x + B.w * 0.5, B.y + 38], C = [B.x + 80, B.y + B.h - 46], D = [B.x + B.w - 70, B.y + B.h - 46];
        prism(ctx, [A, C, D], PAL.pur, seg(p, 0, 0.6), 12);
        txt(ctx, 'x = 60°', A[0], A[1] + 42, PAL.gold, 14);
        txt(ctx, 'x-10 = 50°', C[0] + 56, C[1] - 18, PAL.sky, 13);
        txt(ctx, 'x+10 = 70°', D[0] - 56, D[1] - 18, PAL.em, 13);
        foot(d.caption); break;
      }
      case 'ch7_s84_q13': { const y0 = T('Q13: Build 4 Equations for u = 6', PAL.gold); drawMachine3D(ctx, BX(y0), 'u = 6', [{lbl:'u+4=10',col:PAL.sky},{lbl:'3u-2=16',col:PAL.em}], '4 Eqns', p, 'Also: u/2+5=8 & 5(u-4)=10'); foot(d.caption); break; }
      case 'ch7_s85_q14': {
        const y0 = T('Q14: Bakhshali Manuscript (300 CE)', PAL.amb);
        const B = BX(y0);
        const vals = ['x=4', '2x=8', '6x=24', '24x=96'];
        vals.forEach((v, i) => {
          const cx0 = B.x + 22 + i * 114;
          prism(ctx, boxPts(cx0, B.y + 72, 98, 76), PAL.amb, seg(p, i * 0.1, 0.7), 10);
          txt(ctx, `P${i + 1}`, cx0 + 49, B.y + 92, PAL.gold, 12);
          hand(ctx, v, cx0 + 49, B.y + 124, PAL.wh, 15);
        });
        hand(ctx, '33x = 132  ->  First Share = 4', B.x + B.w / 2, B.y + 195, PAL.em, 18);
        foot(d.caption); break;
      }
      case 'ch7_s86_q15': {
        const y0 = T('Q15: Giraffe Height = h/2 + 2.5 m', PAL.gold);
        const B = BX(y0);
        const gx = B.x + B.w * 0.36;
        prism(ctx, boxPts(gx, B.y + 38, 48, 86), PAL.gold, seg(p, 0, 0.5), 10);
        prism(ctx, boxPts(gx, B.y + 128, 48, 86), PAL.em, seg(p, 0.2, 0.7), 10);
        txt(ctx, 'h/2 = 2.5 m', gx + 120, B.y + 82, PAL.gold, 15);
        txt(ctx, '2.5 m', gx + 120, B.y + 170, PAL.em, 15);
        foot(d.caption); break;
      }
      case 'ch7_s87_q16a': {
        const y0 = T('Q16 Fig 1: 3n + 3 Sticks', PAL.gold);
        const B = BX(y0);
        const bx = B.x + 70, by = B.y + 120, sz = 54;
        for (let k = 0; k < 3; k++) {
          const x0 = bx + k * sz, x1 = x0 + sz, yt = by - sz / 2, yb = by + sz / 2;
          if (k === 0) drawMatchstick(ctx, [x0, yt], [x0, yb], seg(p, 0, 0.4));
          drawMatchstick(ctx, [x0, yt], [x1, yt], seg(p, k * 0.1, 0.5));
          drawMatchstick(ctx, [x0, yb], [x1, yb], seg(p, k * 0.1, 0.5));
          drawMatchstick(ctx, [x1, yt], [x1, yb], seg(p, k * 0.12, 0.6));
        }
        const tx = bx + 3 * sz;
        drawMatchstick(ctx, [tx, by - sz / 2], [tx + 42, by], seg(p, 0.3, 0.7));
        drawMatchstick(ctx, [tx, by + sz / 2], [tx + 42, by], seg(p, 0.3, 0.7));
        hand(ctx, 'Pos 11: 11 sq, 36 sticks | 150 -> Pos 49', B.x + B.w / 2, B.y + 195, PAL.em, 16);
        foot(d.caption); break;
      }
      case 'ch7_s88_q16b': {
        const y0 = T('Q16 Fig 2: 6n + 1 Sticks (2n Squares)', PAL.cyan);
        const B = BX(y0);
        const bx = B.x + 95, by = B.y + 42, sz = 38;
        for (let col = 0; col < 3; col++) {
          for (let row = 0; row < 2; row++) {
            const x0 = bx + col * sz, y1 = by + (col + row) * sz;
            drawMatchstick(ctx, [x0, y1], [x0 + sz, y1], seg(p, col * 0.1, 0.6));
            drawMatchstick(ctx, [x0, y1 + sz], [x0 + sz, y1 + sz], seg(p, col * 0.1, 0.6));
            drawMatchstick(ctx, [x0, y1], [x0, y1 + sz], seg(p, col * 0.1, 0.6));
            drawMatchstick(ctx, [x0 + sz, y1], [x0 + sz, y1 + sz], seg(p, col * 0.1, 0.6));
          }
        }
        hand(ctx, 'Pos 11: 22 sq, 67 sticks | 85 -> Pos 14', B.x + B.w / 2, B.y + 225, PAL.em, 16);
        foot(d.caption); break;
      }
      case 'ch7_s89_q17': { const y0 = T('Q17: 9 Equal Cubes = 36 (n + 36 = 10n)', PAL.sky); drawGridBlocks3D(ctx, BX(y0), 3, 3, '4', PAL.sky, '9n = 36  ->  n = 4', p); foot(d.caption); break; }
      case 'ch7_s90_q18a': { const y0 = T('Q18(a): 5-Slice Split 5(r + 2) = 10', PAL.em); drawGridBlocks3D(ctx, BX(y0), 5, 1, 'r+2=2', PAL.em, 'r + 2 = 2  ->  r = 0', p); foot(d.caption); break; }
      case 'ch7_s91_q18b': { const y0 = T('Q18(b): Dual Expansion -3(u+2) = 2(u-1)', PAL.pink); drawTileMat3D(ctx, BX(y0), [{lbl:'-3u - 6',col:PAL.pink,w:125}], [{lbl:'2u - 2',col:PAL.sky,w:125}], '-5u = 4  ->  u = -4/5', p); foot(d.caption); break; }
      case 'ch7_s92_q18c': { const y0 = T('Q18(c): Number-Line 2(7 - 2n) = -6', PAL.gold); drawNumberLineJump3D(ctx, BX(y0), [0, 1, 2, 3, 4, 5], [{from:0,to:5,lbl:'n=5',col:PAL.gold}], PAL.gold, '7 - 2n = -3  ->  n = 5', p); foot(d.caption); break; }
      case 'ch7_s93_q18d': { const y0 = T('Q18(d): Depth Gauge 2(x - 4) = -16', PAL.pur); drawThermometer3D(ctx, BX(y0), [0, -4, -8, -16], 1, PAL.pur, 'x - 4 = -8\nx = -4', p); foot(d.caption); break; }
      case 'ch7_s94_q18e': { const y0 = T('Q18(e): Zero-Point Balance 6(x-1)=2(x-1)-4', PAL.cyan); drawPanScale3D(ctx, BX(y0), [{kind:'kg',col:PAL.cyan,lbl:'6x - 6'}], [{kind:'kg',col:PAL.em,lbl:'2x - 6'}], p, '4x = 0 -> x = 0'); foot(d.caption); break; }
      case 'ch7_s95_q18f': { const y0 = T('Q18(f): Sub-Zero Tug-of-War 3-7s = 7-3s', PAL.or); drawThermometer3D(ctx, BX(y0), [3, 0, -1, -4], 2, PAL.or, '4s = -4\ns = -1', p); foot(d.caption); break; }
      case 'ch7_s96_q18g': { const y0 = T('Q18(g): Minus-Bracket Flip 2x+1 = 6-(2x-3)', PAL.sky); drawTileMat3D(ctx, BX(y0), [{lbl:'2x + 1',col:PAL.sky,w:125}], [{lbl:'6 - 2x + 3',col:PAL.pink,w:125}], '4x = 8  ->  x = 2', p); foot(d.caption); break; }
      case 'ch7_s97_q18h': { const y0 = T('Q18(h): 2-Bracket Expand 10-5x = x+2', PAL.red); drawNumberLineJump3D(ctx, BX(y0), ['0', '1', '4/3', '2'], [{from:0,to:2,lbl:'x=4/3',col:PAL.red}], PAL.red, '8 = 6x  ->  x = 4/3', p); foot(d.caption); break; }
      case 'ch7_s98_q19': {
        const y0 = T('Q19: Equation Maze Path (Start -> End)', PAL.em);
        const B = BX(y0);
        const nodes = [{l:'4',c:PAL.em},{l:'3',c:PAL.sky},{l:'21',c:PAL.gold},{l:'2',c:PAL.pur},{l:'8',c:PAL.pink},{l:'4 -> END',c:PAL.em}];
        nodes.forEach((nd, i) => {
          const nx = B.x + 56 + (i % 3) * 165, ny = B.y + 68 + Math.floor(i / 3) * 105;
          draw3DSphere(ctx, nx, ny, 28, nd.c, nd.l, seg(p, i * 0.1, 0.7));
          if (i < nodes.length - 1 && i !== 2) lineP(ctx, [nx + 28, ny], [nx + 137, ny], seg(p, 0.2 + i * 0.1, 0.8), PAL.gold, 2.5);
        });
        foot(d.caption); break;
      }
      case 'ch7_s99_q20': {
        const y0 = T('Q20: 28 Heads & 80 Feet on Beach', PAL.gold);
        const B = BX(y0);
        prism(ctx, boxPts(B.x + 36, B.y + 66, 185, 92), PAL.amb, seg(p, 0, 0.5), 10);
        txt(ctx, '12 Donkeys\n12 * 4 = 48 feet', B.x + 128, B.y + 112, PAL.wh, 14);
        prism(ctx, boxPts(B.x + 250, B.y + 66, 185, 92), PAL.sky, seg(p, 0.2, 0.7), 10);
        txt(ctx, '16 Children\n16 * 2 = 32 feet', B.x + 342, B.y + 112, PAL.wh, 14);
        hand(ctx, 'Total = 28 Heads & 80 Feet!', B.x + B.w / 2, B.y + 205, PAL.em, 18);
        foot(d.caption); break;
      }
      case 'ch7_s100_magic_trick': {
        const y0 = T('p. 190: Magic Trick Proof', PAL.pur);
        drawMachine3D(ctx, BX(y0), 'x', [{lbl:'*2+10',col:PAL.sky},{lbl:'/2',col:PAL.gold},{lbl:'-x+3',col:PAL.pink}], '8', p, 'x cancels out -> ALWAYS 8!');
        foot(d.caption); break;
      }
      case 'ch7_s101_pyq': {
        const y0 = T('CBSE PYQ: Clear Fractions with LCM = 6', PAL.gold);
        drawMachine3D(ctx, BX(y0), 'LCM 6', [{lbl:'2(2x-1)+6',col:PAL.sky},{lbl:'3(x+2)',col:PAL.em}], 'x = 2', p, '4x + 4 = 3x + 6  ->  x = 2');
        foot(d.caption); break;
      }
      case 'ch7_s102_summary': {
        const y0 = T('Chapter 7 Complete Mastery Map', PAL.em);
        drawMachine3D(ctx, BX(y0), 'LHS=RHS', [{lbl:'Balance',col:PAL.sky},{lbl:'Transpose',col:PAL.gold},{lbl:'Brackets',col:PAL.pur}], '100%', p, 'Always Check Your Solution!');
        foot(d.caption); break;
      }
      default: {
        const y0 = T('Finding the Unknown', PAL.sky);
        drawBridgeSlide(ctx, BX(y0), 'LHS', 'RHS', '=', 'Solved!', p);
        foot(d.caption || '');
      }
    }
  }
"""
