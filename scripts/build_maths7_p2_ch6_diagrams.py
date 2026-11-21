"""
PEAK Chapter 7 Manim-Grade 3D Visuals for Class 7 Maths (Part-II) Chapter 6: Constructions and Tilings
44 unique diag.type cases — 3D extruded prisms, metallic animated compass, golden bevelled ruler,
neon radial-halo arcs, Tangram dissections, checkerboard parity grids & plane tilings!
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
  function drawCompass3D(ctx, cx, cy, px, py, col = PAL.gold, alpha = 1) {
    if (alpha <= 0.02) return;
    ctx.save(); ctx.globalAlpha = clamp(alpha, 0, 1);
    const mx = (cx + px) / 2, my = (cy + py) / 2;
    const dist = Math.hypot(px - cx, py - cy);
    const hx = mx, hy = Math.min(cy, py) - Math.max(48, dist * 0.52);
    ctx.strokeStyle = '#cbd5e1'; ctx.lineWidth = 3.2; ctx.lineCap = 'round'; ctx.shadowColor = col; ctx.shadowBlur = 8;
    ctx.beginPath(); ctx.moveTo(hx, hy); ctx.lineTo(cx, cy); ctx.stroke();
    ctx.strokeStyle = col; ctx.beginPath(); ctx.moveTo(hx, hy); ctx.lineTo(px, py); ctx.stroke();
    dot(ctx, [hx, hy], PAL.gold, 5.5);
    dot(ctx, [cx, cy], PAL.wh, 3.2);
    dot(ctx, [px, py], col, 3.5);
    ctx.restore();
  }
  function drawRuler3D(ctx, x1, y1, x2, y2, p = 1) {
    if (p <= 0.02) return;
    ctx.save(); ctx.globalAlpha = clamp(p, 0, 1);
    const ang = Math.atan2(y2 - y1, x2 - x1), len = Math.hypot(x2 - x1, y2 - y1);
    ctx.translate(x1, y1); ctx.rotate(ang);
    const g = ctx.createLinearGradient(0, 0, 0, 14);
    g.addColorStop(0, 'rgba(251, 191, 36, 0.35)'); g.addColorStop(1, 'rgba(180, 83, 9, 0.22)');
    ctx.fillStyle = g; ctx.strokeStyle = PAL.gold; ctx.lineWidth = 1.6;
    ctx.fillRect(0, 3, len, 13); ctx.strokeRect(0, 3, len, 13);
    ctx.restore();
  }
  function drawRightAngle(ctx, ox, oy, sz = 14, col = PAL.em) {
    ctx.save(); ctx.strokeStyle = col; ctx.lineWidth = 2; ctx.shadowColor = col; ctx.shadowBlur = 8;
    ctx.beginPath(); ctx.moveTo(ox + sz, oy); ctx.lineTo(ox + sz, oy - sz); ctx.lineTo(ox, oy - sz); ctx.stroke();
    ctx.restore();
  }
  function drawGrid(ctx, ox, oy, rows, cols, cs, opts = {}) {
    const missing = opts.missing || [];
    const bw = opts.checker || false;
    const dominoes = opts.dominoes || [];
    const skipSet = new Set(missing.map(([r, c]) => `${r},${c}`));
    for (let r = 0; r < rows; r++) for (let c = 0; c < cols; c++) {
      if (skipSet.has(`${r},${c}`)) continue;
      const x = ox + c * cs, y = oy + r * cs;
      const isDark = (r + c) % 2 === 1;
      const fillCol = bw ? (isDark ? '#1e293b' : '#e2e8f0') : hexA(opts.col || PAL.sky, 0.16);
      const edgeCol = bw ? (isDark ? PAL.sky : PAL.wh) : (opts.col || PAL.sky);
      ctx.save();
      ctx.fillStyle = fillCol; ctx.strokeStyle = edgeCol; ctx.lineWidth = 1.6;
      ctx.fillRect(x + 1, y + 1, cs - 2, cs - 2); ctx.strokeRect(x + 1, y + 1, cs - 2, cs - 2);
      ctx.restore();
    }
    dominoes.forEach(([r, c, dir, dcol], idx) => {
      const x = ox + c * cs + 3, y = oy + r * cs + 3;
      const w = dir === 'H' ? cs * 2 - 6 : cs - 6;
      const h = dir === 'V' ? cs * 2 - 6 : cs - 6;
      prism(ctx, [[x, y], [x + w, y], [x + w, y + h], [x, y + h]], dcol || PAL.em, 1, 5);
    });
  }
  function drawPoly(ctx, cx, cy, r, sides, rot = 0, col = PAL.sky, depth = 10) {
    const pts = [];
    for (let i = 0; i < sides; i++) {
      const a = rot + (i * Math.PI * 2) / sides;
      pts.push([cx + r * Math.cos(a), cy + r * Math.sin(a)]);
    }
    prism(ctx, pts, col, 1, depth);
    return pts;
  }

  function renderDiagram(ctx, s, rx, ry, rw, rh, t, hookEnd) {
    const d = s.diag || {};
    const T = (title, col = PAL.sky) => BOARD_LAYOUT.drawDiagramTitle(ctx, title, rx, ry, rw, col);
    const BX = (y0, pad = 34) => ({ x: rx + 10, y: y0 + 6, w: rw - 20, h: Math.max(120, ry + rh - y0 - pad) });
    const foot = (msg, col = PAL.gold, sz = 13) => hand(ctx, msg, rx + rw / 2, ry + rh - 14, col, sz);

    switch (d.type) {
      case 'ch6_s01_eyes_sym': {
        const y0 = T('Symmetrical Eyes: AX = AY = BX = BY', PAL.sky);
        const bx = BX(y0); const cx = bx.x + bx.w / 2, cy = bx.y + bx.h * 0.50;
        const X = [cx - 115, cy], Y = [cx + 115, cy], A = [cx, cy - 115], B = [cx, cy + 115];
        lineP(ctx, X, Y, 1, PAL.gr, 1.8, [6, 4]);
        arcAnim(ctx, B[0], B[1], Math.hypot(X[0]-B[0], X[1]-B[1]), -Math.PI*0.75, -Math.PI*0.25, ez(seg(t,0.1,0.7)), PAL.sky, 3);
        arcAnim(ctx, A[0], A[1], Math.hypot(X[0]-A[0], X[1]-A[1]), Math.PI*0.25, Math.PI*0.75, ez(seg(t,0.3,0.9)), PAL.em, 3);
        dot(ctx, [cx, cy], PAL.wh, 12); dot(ctx, X, PAL.gold, 4.5); dot(ctx, Y, PAL.gold, 4.5);
        dot(ctx, A, PAL.em, 5); dot(ctx, B, PAL.sky, 5);
        txt(ctx, 'X', X[0]-14, X[1], PAL.gold); txt(ctx, 'Y', Y[0]+14, Y[1], PAL.gold);
        txt(ctx, 'A', A[0], A[1]-14, PAL.em); txt(ctx, 'B', B[0], B[1]+14, PAL.sky);
        drawCompass3D(ctx, A[0], A[1], Y[0], Y[1], PAL.em, 0.85);
        foot('AX = AY = BX = BY -> Perfect Eye Symmetry!', PAL.gold); break;
      }
      case 'ch6_s02_perp_proof': {
        const y0 = T('Fig. 6.1: ΔABX ≅ ΔABY (SSS) -> ΔAOX ≅ ΔAOY (SAS)', PAL.em);
        const bx = BX(y0); const cx = bx.x + bx.w / 2, cy = bx.y + bx.h * 0.50;
        const X = [cx - 115, cy], Y = [cx + 115, cy], A = [cx, cy - 110], B = [cx, cy + 110], O = [cx, cy];
        prism(ctx, [A, X, O], PAL.em, 1, 10); prism(ctx, [A, O, Y], PAL.gold, 1, 10);
        lineP(ctx, A, B, 1, PAL.wh, 2.4); lineP(ctx, X, Y, 1, PAL.wh, 2.4);
        lineP(ctx, X, B, 1, PAL.sky, 1.8, [5, 4]); lineP(ctx, Y, B, 1, PAL.sky, 1.8, [5, 4]);
        drawRightAngle(ctx, O[0], O[1], 14, PAL.em);
        [X, Y, A, B, O].forEach((p, i) => dot(ctx, p, PAL.gold, 4.5));
        txt(ctx, 'X', X[0]-14, X[1]); txt(ctx, 'Y', Y[0]+14, Y[1]); txt(ctx, 'A', A[0], A[1]-14, PAL.em); txt(ctx, 'B', B[0], B[1]+14, PAL.sky); txt(ctx, 'O', O[0]-12, O[1]+14, PAL.wh);
        foot('OX = OY & ∠AOX = ∠AOY = 90°!', PAL.em); break;
      }
      case 'ch6_s03_eye_shapes': {
        const y0 = T('Different Eye Shapes Share Line AB', PAL.pur);
        const bx = BX(y0); const cx = bx.x + bx.w / 2, cy = bx.y + bx.h * 0.50;
        const X = [cx - 110, cy], Y = [cx + 110, cy];
        lineP(ctx, [cx, cy - 145], [cx, cy + 145], 1, PAL.gold, 2.2, [5, 4]);
        lineP(ctx, X, Y, 1, PAL.gr, 1.8);
        arcAnim(ctx, cx, cy+135, 175, -Math.PI*0.72, -Math.PI*0.28, 1, PAL.sky, 2.4);
        arcAnim(ctx, cx, cy-135, 175, Math.PI*0.28, Math.PI*0.72, 1, PAL.sky, 2.4);
        arcAnim(ctx, cx, cy+75, 134, -Math.PI*0.80, -Math.PI*0.20, 1, PAL.pink, 2.4);
        arcAnim(ctx, cx, cy-75, 134, Math.PI*0.20, Math.PI*0.80, 1, PAL.pink, 2.4);
        dot(ctx, [cx, cy-135], PAL.sky, 5); dot(ctx, [cx, cy-75], PAL.pink, 5); dot(ctx, [cx, cy+75], PAL.pink, 5); dot(ctx, [cx, cy+135], PAL.sky, 5);
        txt(ctx, 'C', cx+14, cy-135, PAL.sky); txt(ctx, 'A', cx+14, cy-75, PAL.pink); txt(ctx, 'B', cx+14, cy+75, PAL.pink); txt(ctx, 'D', cx+14, cy+135, PAL.sky);
        foot('All Equidistant Centres (C, A, B, D) Lie on AB!', PAL.gold); break;
      }
      case 'ch6_s04_compass_pb': {
        const y0 = T('Compass & Unmarked Ruler Perp. Bisector', PAL.sky);
        const bx = BX(y0); const cx = bx.x + bx.w / 2, cy = bx.y + bx.h * 0.50;
        const X = [cx - 115, cy], Y = [cx + 115, cy], A = [cx, cy - 105], B = [cx, cy + 105];
        drawRuler3D(ctx, X[0]-10, cy+10, Y[0]+10, cy+10, 0.8);
        lineP(ctx, X, Y, 1, PAL.wh, 2.8);
        arcAnim(ctx, X[0], X[1], 155, -0.95, 0.95, ez(seg(t, 0.1, 0.7)), PAL.sky, 2.2);
        arcAnim(ctx, Y[0], Y[1], 155, Math.PI-0.95, Math.PI+0.95, ez(seg(t, 0.2, 0.8)), PAL.em, 2.2);
        lineP(ctx, A, B, ez(seg(t, 0.5, 1.0)), PAL.gold, 2.6);
        drawRightAngle(ctx, cx, cy, 13, PAL.gold);
        drawCompass3D(ctx, X[0], X[1], A[0], A[1], PAL.sky, 0.9);
        txt(ctx, 'X', X[0]-14, cy); txt(ctx, 'Y', Y[0]+14, cy); txt(ctx, 'A', A[0]+14, A[1]); txt(ctx, 'B', B[0]+14, B[1]);
        foot('Radius > (1/2)XY -> Arcs Meet at A & B -> Join AB!', PAL.em); break;
      }
      case 'ch6_s05_q1_unequal_tb': {
        const y0 = T('p. 140 Q1: Top Radius r1 ≠ Bottom Radius r2', PAL.gold);
        const bx = BX(y0); const cx = bx.x + bx.w / 2, cy = bx.y + bx.h * 0.48;
        const X = [cx - 100, cy], Y = [cx + 100, cy], A = [cx, cy - 75], B = [cx, cy + 125];
        lineP(ctx, X, Y, 1, PAL.wh, 2.6);
        arcAnim(ctx, X[0], cy, 125, -0.9, -0.3, 1, PAL.sky, 2.2);
        arcAnim(ctx, Y[0], cy, 125, Math.PI+0.3, Math.PI+0.9, 1, PAL.sky, 2.2);
        arcAnim(ctx, X[0], cy, 160, 0.4, 1.1, 1, PAL.pink, 2.2);
        arcAnim(ctx, Y[0], cy, 160, Math.PI-1.1, Math.PI-0.4, 1, PAL.pink, 2.2);
        lineP(ctx, A, B, 1, PAL.em, 2.6); drawRightAngle(ctx, cx, cy, 13, PAL.em);
        txt(ctx, 'A (r1)', A[0]+28, A[1], PAL.sky); txt(ctx, 'B (r2)', B[0]+28, B[1], PAL.pink);
        foot('AX=AY & BX=BY -> Still Exact Perp. Bisector!', PAL.em); break;
      }
      case 'ch6_s06_q2_sameside': {
        const y0 = T('p. 140 Q2: Both Pairs A & B Above XY', PAL.cyan);
        const bx = BX(y0); const cx = bx.x + bx.w / 2, cy = bx.y + bx.h * 0.72;
        const X = [cx - 105, cy], Y = [cx + 105, cy], A = [cx, cy - 70], B = [cx, cy - 145];
        lineP(ctx, X, Y, 1, PAL.wh, 2.6);
        arcAnim(ctx, X[0], cy, 126, -0.8, -0.35, 1, PAL.sky, 2); arcAnim(ctx, Y[0], cy, 126, Math.PI+0.35, Math.PI+0.8, 1, PAL.sky, 2);
        arcAnim(ctx, X[0], cy, 179, -1.1, -0.65, 1, PAL.gold, 2); arcAnim(ctx, Y[0], cy, 179, Math.PI+0.65, Math.PI+1.1, 1, PAL.gold, 2);
        lineP(ctx, [cx, cy - 165], [cx, cy + 20], 1, PAL.em, 2.5); drawRightAngle(ctx, cx, cy, 13, PAL.em);
        dot(ctx, A, PAL.sky, 4.5); dot(ctx, B, PAL.gold, 4.5);
        txt(ctx, 'A', A[0]+14, A[1], PAL.sky); txt(ctx, 'B', B[0]+14, B[1], PAL.gold);
        foot('Extend AB Down to XY -> Exact Perp. Bisector!', PAL.gold); break;
      }
      case 'ch6_s07_q3_samelr': {
        const y0 = T('p. 140 Q3 Trap: Unequal Left & Right Radii!', PAL.red);
        const bx = BX(y0); const cx = bx.x + bx.w / 2, cy = bx.y + bx.h * 0.54;
        const X = [cx - 110, cy], Y = [cx + 110, cy], A = [cx - 42, cy - 92], B = [cx - 42, cy + 92];
        lineP(ctx, X, Y, 1, PAL.wh, 2.6);
        arcAnim(ctx, X[0], cy, 114, -1.1, 1.1, 1, PAL.red, 2.2);
        arcAnim(ctx, Y[0], cy, 178, Math.PI-0.7, Math.PI+0.7, 1, PAL.or, 2.2);
        lineP(ctx, A, B, 1, PAL.red, 2.5, [5, 4]);
        dot(ctx, A, PAL.red, 4.5); dot(ctx, B, PAL.red, 4.5);
        txt(ctx, 'rX ≠ rY -> SLANTED!', cx, cy - 125, PAL.red, 12);
        foot('AX ≠ AY Fails! Same Radius Mandatory Per Pair!', PAL.gold); break;
      }
      case 'ch6_s08_q4_4petal': {
        const y0 = T('p. 140 Q4: 4-Petal Compass Design', PAL.pink);
        const bx = BX(y0); const cx = bx.x + bx.w / 2, cy = bx.y + bx.h * 0.50;
        lineP(ctx, [cx-130, cy], [cx+130, cy], 1, PAL.gr, 1.4, [4, 4]);
        lineP(ctx, [cx, cy-130], [cx, cy+130], 1, PAL.gr, 1.4, [4, 4]);
        const dirs = [[1,0],[0,1],[-1,0],[0,-1]];
        dirs.forEach(([dx, dy], i) => {
          const ex = cx + dx * 110, ey = cy + dy * 110;
          const ang = Math.atan2(dy, dx);
          arcAnim(ctx, cx + dx*55 - dy*55, cy + dy*55 + dx*55, 78, ang - Math.PI*0.75, ang - Math.PI*0.25, 1, PAL.pink, 2.6);
          arcAnim(ctx, cx + dx*55 + dy*55, cy + dy*55 - dx*55, 78, ang + Math.PI*0.25, ang + Math.PI*0.75, 1, PAL.sky, 2.6);
        });
        dot(ctx, [cx, cy], PAL.gold, 5);
        foot('4 Symmetrical Petals Built on Perp. Bisector Axes!', PAL.em); break;
      }
      case 'ch6_s09_90_at_o': {
        const y0 = T('Figs. 6.2-6.3: Constructing 90° at Point O', PAL.em);
        const bx = BX(y0); const cx = bx.x + bx.w / 2, cy = bx.y + bx.h * 0.72;
        const X = [cx - 85, cy], Y = [cx + 85, cy], A = [cx, cy - 125];
        lineP(ctx, [cx - 145, cy], [cx + 145, cy], 1, PAL.wh, 2.6);
        arcAnim(ctx, cx, cy, 85, -0.25, 0.25, 1, PAL.sky, 2.2);
        arcAnim(ctx, cx, cy, 85, Math.PI-0.25, Math.PI+0.25, 1, PAL.sky, 2.2);
        arcAnim(ctx, X[0], cy, 151, -1.1, -0.7, 1, PAL.gold, 2.2);
        arcAnim(ctx, Y[0], cy, 151, Math.PI+0.7, Math.PI+1.1, 1, PAL.gold, 2.2);
        lineP(ctx, [cx, cy], A, 1, PAL.em, 2.8); drawRightAngle(ctx, cx, cy, 15, PAL.em);
        dot(ctx, [cx, cy], PAL.wh, 4.5); dot(ctx, X, PAL.sky, 4); dot(ctx, Y, PAL.sky, 4); dot(ctx, A, PAL.gold, 5);
        txt(ctx, 'X', X[0], cy+16); txt(ctx, 'O', cx, cy+16); txt(ctx, 'Y', Y[0], cy+16); txt(ctx, 'A', A[0]+14, A[1]);
        foot('O Already on Bisector -> Only 1 Arc Pair Needed!', PAL.gold); break;
      }
      case 'ch6_s10_sulba_rope': {
        const y0 = T('Katyayana-Sulbasutra 1.2: Rope Bisector', PAL.amb);
        const bx = BX(y0); const cx = bx.x + bx.w / 2, cy = bx.y + bx.h * 0.50;
        const X = [cx - 110, cy], Y = [cx + 110, cy], A = [cx, cy - 105], B = [cx, cy + 105];
        prism(ctx, [X, A, Y], PAL.amb, 1, 8);
        lineP(ctx, X, Y, 1, PAL.wh, 2.6); lineP(ctx, A, B, 1, PAL.em, 2.4, [5, 4]);
        lineP(ctx, X, B, 1, PAL.gr, 1.8, [4, 4]); lineP(ctx, Y, B, 1, PAL.gr, 1.8, [4, 4]);
        dot(ctx, X, PAL.gold, 5); dot(ctx, Y, PAL.gold, 5); dot(ctx, A, PAL.em, 5); dot(ctx, B, PAL.sky, 5);
        txt(ctx, 'Peg X', X[0]-26, cy); txt(ctx, 'Peg Y', Y[0]+26, cy); txt(ctx, 'Midpoint A', A[0], A[1]-15, PAL.em); txt(ctx, 'Midpoint B', B[0], B[1]+15, PAL.sky);
        foot('Folded Rope Midpoint Guarantees AX=AY & BX=BY!', PAL.gold); break;
      }
      case 'ch6_s11_angle_bisect': {
        const y0 = T('Angle Bisection: ΔOBC ≅ ΔOAC (SSS)', PAL.sky);
        const bx = BX(y0); const O = [bx.x + 55, bx.y + bx.h * 0.72];
        const X = [O[0] + 240, O[1] - 180], Y = [O[0] + 290, O[1]];
        const A = [O[0] + 130, O[1]], B = [O[0] + 104, O[1] - 78], C = [O[0] + 215, O[1] - 74];
        prism(ctx, [O, B, C], PAL.sky, 1, 8); prism(ctx, [O, A, C], PAL.em, 1, 8);
        lineP(ctx, O, X, 1, PAL.wh, 2.6); lineP(ctx, O, Y, 1, PAL.wh, 2.6); lineP(ctx, O, C, 1, PAL.gold, 2.8);
        arcAnim(ctx, O[0], O[1], 130, -0.72, 0.08, 1, PAL.cyan, 2);
        dot(ctx, O, PAL.wh, 4.5); dot(ctx, A, PAL.em, 4.5); dot(ctx, B, PAL.sky, 4.5); dot(ctx, C, PAL.gold, 5);
        txt(ctx, 'O', O[0]-14, O[1]); txt(ctx, 'A', A[0], A[1]+15); txt(ctx, 'B', B[0]-12, B[1]-12); txt(ctx, 'C', C[0]+14, C[1]);
        foot('OB=OA, BC=AC, OC=OC -> ∠BOC = ∠AOC!', PAL.gold); break;
      }
      case 'ch6_s12_q1_4angles': {
        const y0 = T('p. 144 Q1: Bisecting 4 Angle Types', PAL.cyan);
        const bx = BX(y0);
        const specs = [
          [bx.x+95, bx.y+105, -0.85, PAL.sky, 'Acute ~50°'],
          [bx.x+305, bx.y+105, -Math.PI/2, PAL.em, 'Right 90°'],
          [bx.x+115, bx.y+260, -2.2, PAL.pink, 'Obtuse ~126°'],
          [bx.x+325, bx.y+260, -Math.PI, PAL.gold, 'Straight 180°']
        ];
        specs.forEach(([ox, oy, ang, col, lbl]) => {
          lineP(ctx, [ox, oy], [ox+72, oy], 1, PAL.wh, 2);
          lineP(ctx, [ox, oy], [ox+72*Math.cos(ang), oy+72*Math.sin(ang)], 1, PAL.wh, 2);
          lineP(ctx, [ox, oy], [ox+78*Math.cos(ang/2), oy+78*Math.sin(ang/2)], 1, col, 2.4, [4,3]);
          txt(ctx, lbl, ox+18, oy+22, col, 11);
        });
        foot('One 3-Step SSS Method Bisects Every Angle Type!', PAL.gold); break;
      }
      case 'ch6_s13_q2_8petal': {
        const y0 = T('p. 144 Q2: 8-Petalled Fig. 6.5 (45° Sectors)', PAL.pink);
        const bx = BX(y0); const cx = bx.x + bx.w / 2, cy = bx.y + bx.h * 0.50;
        for (let k = 0; k < 8; k++) {
          const a = k * Math.PI / 4;
          lineP(ctx, [cx, cy], [cx + 125 * Math.cos(a), cy + 125 * Math.sin(a)], 1, PAL.gr, 1.2, [4, 4]);
          const px = cx + 115 * Math.cos(a), py = cy + 115 * Math.sin(a);
          const nx = -Math.sin(a), ny = Math.cos(a);
          ctx.save(); ctx.strokeStyle = k % 2 ? PAL.sky : PAL.pink; ctx.lineWidth = 2.4; ctx.shadowColor = ctx.strokeStyle; ctx.shadowBlur = 8;
          ctx.beginPath(); ctx.moveTo(cx, cy); ctx.quadraticCurveTo(cx + 58*Math.cos(a) + 22*nx, cy + 58*Math.sin(a) + 22*ny, px, py);
          ctx.quadraticCurveTo(cx + 58*Math.cos(a) - 22*nx, cy + 58*Math.sin(a) - 22*ny, cx, cy); ctx.stroke(); ctx.restore();
        }
        dot(ctx, [cx, cy], PAL.gold, 5);
        foot('360° ÷ 8 = 45° -> Bisect 90° for 8 Equal Petals!', PAL.gold); break;
      }
      case 'ch6_s14_q3_otherside': {
        const y0 = T('p. 144 Q3: Arcs Behind O -> OC Still Bisects!', PAL.em);
        const bx = BX(y0); const O = [bx.x + bx.w * 0.48, bx.y + bx.h * 0.54];
        lineP(ctx, [O[0]-130, O[1]+60], [O[0]+145, O[1]-68], 1, PAL.gold, 2.5);
        lineP(ctx, O, [O[0]+140, O[1]], 1, PAL.wh, 2.6);
        lineP(ctx, O, [O[0]+110, O[1]-110], 1, PAL.wh, 2.6);
        dot(ctx, [O[0]-95, O[1]+44], PAL.pink, 5);
        txt(ctx, 'C (Other Side)', O[0]-95, O[1]+64, PAL.pink, 11);
        txt(ctx, 'O', O[0], O[1]+16, PAL.wh);
        foot('ΔOAC ≅ ΔOBC (SSS) -> Extended Ray Bisects ∠XOY!', PAL.gold); break;
      }
      case 'ch6_s15_q4_655_trap': {
        const y0 = T('p. 144 Q4 Trap: Why 65.5° Fails Bisection', PAL.red);
        const bx = BX(y0); const O = [bx.x + 115, bx.y + bx.h * 0.80], R = 195;
        lineP(ctx, O, [O[0] + R + 30, O[1]], 1, PAL.wh, 2.4);
        arcAnim(ctx, O[0], O[1], R, -Math.PI/2 - 0.1, 0.05, 1, PAL.gr, 1.6, [4, 4]);
        [[15, PAL.sky], [22.5, PAL.cyan], [30, PAL.sky], [45, PAL.em], [60, PAL.sky], [67.5, PAL.em], [75, PAL.sky], [90, PAL.gold]].forEach(([deg, col]) => {
          const rad = -deg * Math.PI / 180;
          lineP(ctx, O, [O[0] + R*Math.cos(rad), O[1] + R*Math.sin(rad)], 1, col, 1.8);
          txt(ctx, `${deg}°`, O[0] + (R+20)*Math.cos(rad), O[1] + (R+20)*Math.sin(rad), col, 10);
        });
        const r65 = -65.5 * Math.PI / 180;
        lineP(ctx, O, [O[0] + (R+18)*Math.cos(r65), O[1] + (R+18)*Math.sin(r65)], 1, PAL.red, 3, [6, 4]);
        txt(ctx, '65.5° (NO!)', O[0] + 150, O[1] - 185, PAL.red, 12);
        foot('Only Dyadic Fractions of Constructible Angles Work!', PAL.gold); break;
      }
      case 'ch6_s16_q5_q6_square': {
        const y0 = T('p. 145 Q6: Max 4 Petals Inside a Square (r = s/2)', PAL.pur);
        const bx = BX(y0); const cx = bx.x + bx.w / 2, cy = bx.y + bx.h * 0.50, hs = 105;
        prism(ctx, [[cx-hs,cy-hs],[cx+hs,cy-hs],[cx+hs,cy+hs],[cx-hs,cy+hs]], PAL.sky, 1, 10);
        arcAnim(ctx, cx, cy-hs, hs, 0, Math.PI, 1, PAL.pink, 2.4);
        arcAnim(ctx, cx, cy+hs, hs, Math.PI, Math.PI*2, 1, PAL.pink, 2.4);
        arcAnim(ctx, cx-hs, cy, hs, -Math.PI/2, Math.PI/2, 1, PAL.em, 2.4);
        arcAnim(ctx, cx+hs, cy, hs, Math.PI/2, Math.PI*1.5, 1, PAL.em, 2.4);
        foot('4 Semicircles Centred at Side Midpoints (r = s/2)!', PAL.gold); break;
      }
      case 'ch6_s17_copy_angle': {
        const y0 = T('Copying ∠A -> ∠X via ΔABC ≅ ΔXYZ (SSS)', PAL.sky);
        const bx = BX(y0);
        const A = [bx.x+45, bx.y+140], X = [bx.x+45, bx.y+295];
        lineP(ctx, A, [A[0]+190, A[1]], 1, PAL.wh, 2.5); lineP(ctx, A, [A[0]+150, A[1]-105], 1, PAL.wh, 2.5);
        arcAnim(ctx, A[0], A[1], 85, -0.7, 0.1, 1, PAL.sky, 2.2);
        lineP(ctx, X, [X[0]+190, X[1]], 1, PAL.wh, 2.5); lineP(ctx, X, [X[0]+150, X[1]-105], 1, PAL.gold, 2.5);
        arcAnim(ctx, X[0], X[1], 85, -0.7, 0.1, 1, PAL.em, 2.2);
        txt(ctx, 'A', A[0]-14, A[1]); txt(ctx, 'B', A[0]+75, A[1]-65, PAL.sky); txt(ctx, 'C', A[0]+88, A[1]+14, PAL.sky);
        txt(ctx, 'X', X[0]-14, X[1]); txt(ctx, 'Y', X[0]+75, X[1]-65, PAL.em); txt(ctx, 'Z', X[0]+88, X[1]+14, PAL.em);
        drawCompass3D(ctx, X[0]+85, X[1], X[0]+69, X[1]-49, PAL.gold, 0.9);
        foot('Measure Chord BC -> Cut YZ = BC -> ∠X = ∠A!', PAL.gold); break;
      }
      case 'ch6_s18_parallel_lines': {
        const y0 = T('Figs. 6.7-6.10: Parallel Lines (m || n)', PAL.em);
        const bx = BX(y0); const A = [bx.x+125, bx.y+230], B = [bx.x+245, bx.y+110];
        lineP(ctx, [bx.x+30, A[1]], [bx.x+420, A[1]], 1, PAL.sky, 2.8);
        lineP(ctx, [bx.x+30, B[1]], [bx.x+420, B[1]], 1, PAL.em, 2.8);
        lineP(ctx, [bx.x+60, A[1]+65], [bx.x+330, B[1]-85], 1, PAL.gold, 2.4);
        arcAnim(ctx, A[0], A[1], 55, -0.9, 0.1, 1, PAL.pink, 2.2);
        arcAnim(ctx, B[0], B[1], 55, -0.9, 0.1, 1, PAL.pink, 2.2);
        txt(ctx, 'm', bx.x+432, A[1], PAL.sky); txt(ctx, 'n', bx.x+432, B[1], PAL.em);
        txt(ctx, 'A', A[0]-14, A[1]+14); txt(ctx, 'B', B[0]-14, B[1]+14);
        foot('Equal Corresponding Angles -> Line n || Line m!', PAL.gold); break;
      }
      case 'ch6_s19_q2_8star': {
        const y0 = T('p. 148 Q2: 8-Pointed Star (S-T-U-V-W-X-Y-Z)', PAL.gold);
        const bx = BX(y0); const cx = bx.x + bx.w / 2, cy = bx.y + bx.h * 0.50;
        const pts = [];
        for (let k = 0; k < 16; k++) {
          const r = k % 2 === 0 ? 128 : 54;
          const a = -Math.PI/2 + k * Math.PI / 8;
          pts.push([cx + r * Math.cos(a), cy + r * Math.sin(a)]);
        }
        prism(ctx, pts, PAL.gold, 1, 10);
        for (let k = 0; k < 16; k += 2) lineP(ctx, [cx, cy], pts[k], 1, PAL.sky, 1.4);
        foot('45° Rays + 2 Concentric Circles -> 8-Pointed Star!', PAL.em); break;
      }
      case 'ch6_s20_trefoil_arch': {
        const y0 = T('Trefoil Arch: AB = CD & ∠BAD = ∠CDA (p. 149)', PAL.amb);
        const bx = BX(y0); const cx = bx.x + bx.w / 2, by = bx.y + bx.h * 0.78;
        const A = [cx - 125, by], D = [cx + 125, by], B = [cx - 75, by - 95], C = [cx + 75, by - 95];
        lineP(ctx, A, D, 1, PAL.gr, 2); lineP(ctx, A, B, 1, PAL.sky, 2, [4,4]); lineP(ctx, D, C, 1, PAL.sky, 2, [4,4]);
        arcAnim(ctx, (A[0]+B[0])/2, (A[1]+B[1])/2, 54, Math.PI*0.75, Math.PI*1.85, 1, PAL.amb, 3);
        arcAnim(ctx, cx, by - 105, 78, Math.PI, Math.PI*2, 1, PAL.gold, 3);
        arcAnim(ctx, (C[0]+D[0])/2, (C[1]+D[1])/2, 54, -Math.PI*0.85, Math.PI*0.25, 1, PAL.amb, 3);
        dot(ctx, A, PAL.wh, 4); dot(ctx, B, PAL.sky, 4); dot(ctx, C, PAL.sky, 4); dot(ctx, D, PAL.wh, 4);
        foot('Symmetrical Base Angles -> Grand Mughal Trefoil Arch!', PAL.gold); break;
      }
      case 'ch6_s21_pointed_arch': {
        const y0 = T('Fig. 6.11: Pointed Arch (Midpoint S-Curves)', PAL.pink);
        const bx = BX(y0); const cx = bx.x + bx.w / 2, by = bx.y + bx.h * 0.80, top = [cx, by - 210];
        const Lpt = [cx - 125, by], Rpt = [cx + 125, by];
        lineP(ctx, Lpt, top, 1, PAL.sky, 1.8, [5,4]); lineP(ctx, Rpt, top, 1, PAL.sky, 1.8, [5,4]);
        dot(ctx, [(Lpt[0]+top[0])/2, (Lpt[1]+top[1])/2], PAL.gold, 5);
        dot(ctx, [(Rpt[0]+top[0])/2, (Rpt[1]+top[1])/2], PAL.gold, 5);
        ctx.save(); ctx.strokeStyle = PAL.pink; ctx.lineWidth = 3; ctx.shadowColor = PAL.pink; ctx.shadowBlur = 10;
        ctx.beginPath(); ctx.moveTo(Lpt[0], Lpt[1]);
        ctx.bezierCurveTo(Lpt[0]+5, by-90, cx-20, by-100, top[0], top[1]);
        ctx.bezierCurveTo(cx+20, by-100, Rpt[0]-5, by-90, Rpt[0], Rpt[1]); ctx.stroke(); ctx.restore();
        foot('2 Equal Arms + Midpoints -> Smooth Pointed Arch!', PAL.gold); break;
      }
      case 'ch6_s22_hex_triangles': {
        const y0 = T('Fig. 6.12: 6 Equilateral Triangles = Regular Hexagon', PAL.em);
        const bx = BX(y0); const cx = bx.x + bx.w / 2, cy = bx.y + bx.h * 0.50;
        const pts = drawPoly(ctx, cx, cy, 122, 6, -Math.PI/2, PAL.em, 12);
        pts.forEach((p, i) => {
          lineP(ctx, [cx, cy], p, 1, PAL.gold, 2);
          txt(ctx, 'ABCDEF'[i], cx + 140*Math.cos(-Math.PI/2 + i*Math.PI/3), cy + 140*Math.sin(-Math.PI/2 + i*Math.PI/3), PAL.wh, 12);
        });
        txt(ctx, '60°', cx+22, cy-14, PAL.gold, 11); dot(ctx, [cx, cy], PAL.wh, 5);
        foot('6 x 60° = 360° Around O | Interior = 120°!', PAL.gold); break;
      }
      case 'ch6_s23_gap_puzzle': {
        const y0 = T('p. 152 Gap Puzzle: ∠AOI = 360° - 310° = 50°', PAL.red);
        const bx = BX(y0); const cx = bx.x + bx.w / 2, cy = bx.y + bx.h * 0.50;
        const angs = [40, 60, 50, 30, 40, 90];
        const cols = [PAL.sky, PAL.em, PAL.gold, PAL.pur, PAL.pink, PAL.cyan];
        let curA = -Math.PI / 2;
        angs.forEach((deg, i) => {
          const rad = deg * Math.PI / 180;
          const p1 = [cx + 115*Math.cos(curA), cy + 115*Math.sin(curA)];
          const p2 = [cx + 115*Math.cos(curA+rad), cy + 115*Math.sin(curA+rad)];
          prism(ctx, [[cx, cy], p1, p2], cols[i], 1, 6);
          txt(ctx, `${deg}°`, cx + 72*Math.cos(curA+rad/2), cy + 72*Math.sin(curA+rad/2), PAL.wh, 11);
          curA += rad;
        });
        txt(ctx, '50° Gap!', cx - 65, cy - 85, PAL.red, 12);
        foot('Gap = 50° -> 70° Wedge Does NOT Fit!', PAL.gold); break;
      }
      case 'ch6_s24_60_120_hex': {
        const y0 = T('Constructing 60° (Equilateral Δ) & 120° Supplement', PAL.sky);
        const bx = BX(y0); const A = [bx.x+160, bx.y+bx.h*0.74], B = [A[0]+105, A[1]];
        const C = [A[0]+105*Math.cos(-Math.PI/3), A[1]+105*Math.sin(-Math.PI/3)];
        prism(ctx, [A, B, C], PAL.sky, 1, 10);
        lineP(ctx, [A[0]-120, A[1]], [B[0]+75, A[1]], 1, PAL.wh, 2.6);
        arcAnim(ctx, A[0], A[1], 105, -1.25, 0.1, 1, PAL.gold, 2);
        arcAnim(ctx, B[0], B[1], 105, -2.3, -1.8, 1, PAL.em, 2);
        txt(ctx, '60°', A[0]+34, A[1]-18, PAL.gold, 12); txt(ctx, '120°', A[0]-38, A[1]-18, PAL.pink, 12);
        foot('ΔABC Equilateral -> ∠CAX = 60° & Supplement = 120°!', PAL.em); break;
      }
      case 'ch6_s25_30_15_6star': {
        const y0 = T('p. 154: 6-Pointed Star (All 6 Tips Equilateral!)', PAL.gold);
        const bx = BX(y0); const cx = bx.x + bx.w / 2, cy = bx.y + bx.h * 0.50;
        drawPoly(ctx, cx, cy, 122, 3, -Math.PI/2, PAL.sky, 8);
        drawPoly(ctx, cx, cy, 122, 3, Math.PI/2, PAL.gold, 8);
        txt(ctx, '120°', cx+38, cy-30, PAL.em, 11); txt(ctx, '60°', cx, cy-96, PAL.wh, 11);
        foot('Inner Hexagon 120° -> Base = 60° -> Equilateral Tips!', PAL.em); break;
      }
      case 'ch6_s26_q1ab_inflexed': {
        const y0 = T('p. 154 Q1(a) Inflexed Arch & Q1(b) Compass Daisy', PAL.pink);
        const bx = BX(y0);
        const ax = bx.x + 95, ay = bx.y + 230;
        lineP(ctx, [ax-55, ay], [ax-55, ay-110], 1, PAL.sky, 2.5);
        lineP(ctx, [ax+55, ay], [ax+55, ay-110], 1, PAL.sky, 2.5);
        arcAnim(ctx, ax-55, ay-165, 55, 0, Math.PI/2, 1, PAL.gold, 2.5);
        arcAnim(ctx, ax+55, ay-165, 55, Math.PI/2, Math.PI, 1, PAL.gold, 2.5);
        const cx = bx.x + 335, cy = bx.y + 160;
        for (let k = 0; k < 6; k++) {
          const a = k * Math.PI / 3;
          arcAnim(ctx, cx + 48*Math.cos(a), cy + 48*Math.sin(a), 36, 0, Math.PI*2, 1, PAL.pink, 2);
        }
        arcAnim(ctx, cx, cy, 48, 0, Math.PI*2, 1, PAL.em, 2.2);
        foot('Q1(b) Uses ONLY a Compass (6 x 60° Stepping)!', PAL.gold); break;
      }
      case 'ch6_s27_q1cde_hex_art': {
        const y0 = T('p. 155 Q1(c)-(e): Hexagon, 6-Ring & Isometric Star', PAL.cyan);
        const bx = BX(y0); const cx = bx.x + bx.w / 2, cy = bx.y + bx.h * 0.50;
        arcAnim(ctx, cx, cy, 125, 0, Math.PI*2, 1, PAL.gr, 1.5, [4,4]);
        const pts = drawPoly(ctx, cx, cy, 125, 6, -Math.PI/2, PAL.cyan, 10);
        pts.forEach(p => { lineP(ctx, [cx, cy], p, 1, PAL.gold, 1.6); arcAnim(ctx, p[0], p[1], 32, 0, Math.PI*2, 1, PAL.pink, 1.6); });
        foot('6-Step Circle Division Powers All 3 Designs!', PAL.gold); break;
      }
      case 'ch6_s28_q4_perp_p': {
        const y0 = T('p. 155 Q4 (Try This): Perpendicular From External P', PAL.em);
        const bx = BX(y0); const cy = bx.y + bx.h * 0.52, cx = bx.x + bx.w / 2;
        const P = [cx, cy - 105], Q = [cx, cy + 105], A = [cx - 85, cy], B = [cx + 85, cy];
        lineP(ctx, [cx - 150, cy], [cx + 150, cy], 1, PAL.wh, 2.6);
        arcAnim(ctx, P[0], P[1], 135, 0.7, Math.PI - 0.7, 1, PAL.sky, 2.2);
        arcAnim(ctx, A[0], cy, 135, 0.5, 1.2, 1, PAL.gold, 2.2);
        arcAnim(ctx, B[0], cy, 135, Math.PI-1.2, Math.PI-0.5, 1, PAL.gold, 2.2);
        lineP(ctx, P, Q, 1, PAL.em, 2.6); drawRightAngle(ctx, cx, cy, 13, PAL.em);
        dot(ctx, P, PAL.sky, 5); dot(ctx, Q, PAL.gold, 5); dot(ctx, A, PAL.wh, 4); dot(ctx, B, PAL.wh, 4);
        txt(ctx, 'P', P[0]+14, P[1], PAL.sky); txt(ctx, 'Q', Q[0]+14, Q[1], PAL.gold);
        txt(ctx, 'A', A[0]-12, cy-14); txt(ctx, 'B', B[0]+12, cy-14);
        foot('PA=PB & QA=QB -> PQ ⊥ Line l!', PAL.gold); break;
      }
      case 'ch6_s29_tangram_intro': {
        const y0 = T('7 Tangram Pieces (A-G) Cut From 1 Square', PAL.gold);
        const bx = BX(y0); const s0 = 210, ox = bx.x + (bx.w - s0) / 2, oy = bx.y + 38;
        const m = s0/2, q = s0/4;
        prism(ctx, [[ox,oy],[ox+s0,oy],[ox+m,oy+m]], PAL.sky, 1, 8);
        prism(ctx, [[ox,oy],[ox+m,oy+m],[ox,oy+s0]], PAL.em, 1, 8);
        prism(ctx, [[ox+s0,oy],[ox+s0,oy+m],[ox+s0-q,oy+q]], PAL.pink, 1, 8);
        prism(ctx, [[ox+m,oy+m],[ox+s0-q,oy+q],[ox+s0,oy+m],[ox+s0-q,oy+s0-q]], PAL.gold, 1, 8);
        prism(ctx, [[ox+m,oy+m],[ox+s0-q,oy+s0-q],[ox+q,oy+s0-q]], PAL.pur, 1, 8);
        prism(ctx, [[ox,oy+s0],[ox+q,oy+s0-q],[ox+s0-q,oy+s0-q],[ox+m,oy+s0]], PAL.or, 1, 8);
        prism(ctx, [[ox+s0,oy+m],[ox+s0,oy+s0],[ox+m,oy+s0]], PAL.cyan, 1, 8);
        txt(ctx, 'B', ox+m, oy+38); txt(ctx, 'A', ox+38, oy+m); txt(ctx, 'D', ox+s0-q, oy+m);
        foot('All 7 Pieces Rearrange With Equal Total Area!', PAL.em); break;
      }
      case 'ch6_s30_tangram_silh': {
        const y0 = T('p. 156: Tangram Arrow & Silhouettes', PAL.cyan);
        const bx = BX(y0); const cx = bx.x + bx.w / 2, cy = bx.y + bx.h * 0.48;
        prism(ctx, [[cx-130,cy-35],[cx+35,cy-35],[cx+35,cy+35],[cx-130,cy+35]], PAL.sky, 1, 10);
        prism(ctx, [[cx+35,cy-85],[cx+135,cy],[cx+35,cy+85]], PAL.gold, 1, 10);
        txt(ctx, 'Shaft: C, D, E, F, G', cx - 45, cy, PAL.wh, 12);
        txt(ctx, 'Head: A & B', cx + 70, cy, PAL.wh, 12);
        foot('Place Largest Δs (A, B) First -> Flip F If Needed!', PAL.gold); break;
      }
      case 'ch6_s31_domino_4x7_5x7': {
        const y0 = T('2x1 Domino Tiling: 4x7 (Works) vs 5x7 (Impossible)', PAL.em);
        const bx = BX(y0);
        txt(ctx, '4 x 7 = 28 Sq (14 Vertical Tiles)', bx.x + bx.w/2, bx.y + 12, PAL.em, 12);
        const doms = [];
        for (let c = 0; c < 7; c++) { doms.push([0, c, 'V', PAL.em]); doms.push([2, c, 'V', PAL.sky]); }
        drawGrid(ctx, bx.x + 80, bx.y + 26, 4, 7, 34, { dominoes: doms });
        txt(ctx, '5 x 7 = 35 Sq (ODD -> IMPOSSIBLE!)', bx.x + bx.w/2, bx.y + 185, PAL.red, 12);
        drawGrid(ctx, bx.x + 115, bx.y + 200, 5, 7, 26, { col: PAL.red });
        foot('Each Tile = 2 Sq -> 2k Can Never Equal 35!', PAL.gold); break;
      }
      case 'ch6_s32_mxn_rules': {
        const y0 = T('General m x n Grid Tiling Rules (p. 158)', PAL.sky);
        const bx = BX(y0);
        txt(ctx, 'Both Even (2x4=8)', bx.x + 115, bx.y + 18, PAL.em, 11);
        drawGrid(ctx, bx.x + 48, bx.y + 34, 2, 4, 34, { dominoes: [[0,0,'V',PAL.em],[0,1,'V',PAL.em],[0,2,'V',PAL.em],[0,3,'V',PAL.em]] });
        txt(ctx, 'One Even (3x4=12)', bx.x + 365, bx.y + 18, PAL.sky, 11);
        drawGrid(ctx, bx.x + 298, bx.y + 34, 3, 4, 34, { dominoes: [[0,0,'H',PAL.sky],[0,2,'H',PAL.sky],[1,0,'H',PAL.sky],[1,2,'H',PAL.sky],[2,0,'H',PAL.sky],[2,2,'H',PAL.sky]] });
        txt(ctx, 'Both Odd (3x3=9 -> Stranded!)', bx.x + bx.w/2, bx.y + 170, PAL.red, 12);
        drawGrid(ctx, bx.x + 190, bx.y + 188, 3, 3, 36, { dominoes: [[0,0,'H',PAL.or],[0,2,'V',PAL.or],[1,0,'V',PAL.or],[2,1,'H',PAL.or]], col: PAL.red });
        foot('Tileable IF AND ONLY IF At Least One Side Is Even!', PAL.gold); break;
      }
      case 'ch6_s33_5x3_corner': {
        const y0 = T('p. 158 Math Talk 1: 5x3 Minus 1 Corner (14 Sq)', PAL.em);
        const bx = BX(y0);
        const doms = [[0,0,'H',PAL.gold], [1,0,'V',PAL.sky],[1,1,'V',PAL.em],[1,2,'V',PAL.sky],[3,0,'V',PAL.em],[3,1,'V',PAL.sky],[3,2,'V',PAL.em]];
        drawGrid(ctx, bx.x + 165, bx.y + 25, 5, 3, 52, { missing: [[0,2]], dominoes: doms });
        foot('1 Top Horizontal + 6 Bottom Vertical = 7 Dominoes!', PAL.gold); break;
      }
      case 'ch6_s34_5x3_midtop': {
        const y0 = T('Fig. 6.13: 5x3 Minus Top-Middle (14 Sq -> Fails!)', PAL.red);
        const bx = BX(y0);
        const doms = [[0,0,'V',PAL.red], [0,2,'V',PAL.red], [1,1,'V',PAL.or]];
        drawGrid(ctx, bx.x + 165, bx.y + 25, 5, 3, 52, { missing: [[0,1]], dominoes: doms, col: PAL.gr });
        foot('Forced Moves Always Strand 2 Isolated Cells!', PAL.gold); break;
      }
      case 'ch6_s35_checkerboard_614': {
        const y0 = T('Fig. 6.14: Black & White Colouring Proof!', PAL.pur);
        const bx = BX(y0);
        drawGrid(ctx, bx.x + 165, bx.y + 20, 5, 3, 50, { missing: [[0,1]], checker: true });
        txt(ctx, '8 White vs 6 Black!', bx.x + bx.w/2, bx.y + 292, PAL.red, 14);
        foot('Each Domino = 1B + 1W -> 8W != 6B -> IMPOSSIBLE!', PAL.gold); break;
      }
      case 'ch6_s36_5x3_all_removals': {
        const y0 = T('p. 160 Math Talk: 7 Minority-Colour Removals', PAL.amb);
        const bx = BX(y0);
        drawGrid(ctx, bx.x + 165, bx.y + 20, 5, 3, 50, { checker: true });
        [[0,1],[1,0],[1,2],[2,1],[3,0],[3,2],[4,1]].forEach(([r, c]) => {
          dot(ctx, [bx.x + 165 + c*50 + 25, bx.y + 20 + r*50 + 25], PAL.red, 7);
        });
        foot('Removing ANY Red-Dot Cell Leaves 8 vs 6 -> Fails!', PAL.gold); break;
      }
      case 'ch6_s37_q1_ltromino': {
        const y0 = T('p. 160 Q1: 12-Square Region With L-Trominoes', PAL.em);
        const bx = BX(y0); const ox = bx.x + 135, oy = bx.y + 28, cs = 52;
        drawGrid(ctx, ox, oy, 4, 4, cs, { missing: [[0,2],[0,3],[1,2],[1,3]], col: PAL.gr });
        prism(ctx, [[ox+cs,oy+cs],[ox+cs*2,oy+cs],[ox+cs*2,oy+cs*2],[ox+cs*3,oy+cs*2],[ox+cs*3,oy+cs*3],[ox+cs,oy+cs*3]], PAL.gold, 0.9, 6);
        txt(ctx, '4 L-Trominoes Fit Cleanly!', bx.x + bx.w/2, oy + 235, PAL.em, 13);
        foot('Center Elbow + 3 Outer Corners = 4 Tiles!', PAL.gold); break;
      }
      case 'ch6_s38_q2_7x7_corner': {
        const y0 = T('p. 160 Q2: 7x7 Minus 1 Corner (48 Sq -> 24 Tiles!)', PAL.sky);
        const bx = BX(y0);
        const doms = [[0,0,'H',PAL.gold],[0,2,'H',PAL.gold],[0,4,'H',PAL.gold]];
        for (let c = 0; c < 7; c++) { doms.push([1,c,'V',PAL.sky]); doms.push([3,c,'V',PAL.em]); doms.push([5,c,'V',PAL.sky]); }
        drawGrid(ctx, bx.x + 115, bx.y + 20, 7, 7, 36, { missing: [[0,6]], dominoes: doms });
        foot('6x7 Rectangle (21 Tiles) + 6x1 Strip (3 Tiles) = 24!', PAL.gold); break;
      }
      case 'ch6_s39_plane_3_4_6': {
        const y0 = T('Only Regular n=3, 4, 6 Tile the Plane (360° Rule)', PAL.gold);
        const bx = BX(y0);
        drawPoly(ctx, bx.x + 90, bx.y + 95, 55, 3, -Math.PI/2, PAL.sky, 8);
        txt(ctx, 'n=3 (60°)\n6 x 60° = 360°', bx.x + 90, bx.y + 175, PAL.sky, 11);
        drawPoly(ctx, bx.x + 245, bx.y + 95, 52, 4, Math.PI/4, PAL.em, 8);
        txt(ctx, 'n=4 (90°)\n4 x 90° = 360°', bx.x + 245, bx.y + 175, PAL.em, 11);
        drawPoly(ctx, bx.x + 400, bx.y + 95, 54, 6, 0, PAL.gold, 8);
        txt(ctx, 'n=6 (120°)\n3 x 120° = 360°', bx.x + 400, bx.y + 175, PAL.gold, 11);
        txt(ctx, 'Pentagon (108°): 324° Gap / 432° Overlap | n>6: 120° < θ < 180° Fails!', bx.x + bx.w/2, bx.y + 255, PAL.red, 11);
        foot('Only Triangles, Squares & Hexagons Divide 360°!', PAL.em); break;
      }
      case 'ch6_s40_escher_honeycomb': {
        const y0 = T('Hexagonal Honeycombs in Nature & 2023 Tilings', PAL.amb);
        const bx = BX(y0); const cx = bx.x + bx.w / 2, cy = bx.y + bx.h * 0.48, r = 46;
        const dirs = [[0,0],[Math.sqrt(3)*r,0],[-Math.sqrt(3)*r,0],[Math.sqrt(3)*r/2,1.5*r],[-Math.sqrt(3)*r/2,1.5*r],[Math.sqrt(3)*r/2,-1.5*r],[-Math.sqrt(3)*r/2,-1.5*r]];
        dirs.forEach(([dx, dy], i) => drawPoly(ctx, cx + dx, cy + dy, r - 2, 6, Math.PI/6, i === 0 ? PAL.gold : PAL.amb, 8));
        foot('Zero Wasted Space + Minimum Wax Perimeter!', PAL.gold); break;
      }
      case 'ch6_s41_pyq1_75_105': {
        const y0 = T('PYQ 1: 75° (60°+15°) & 105° (90°+15°)', PAL.sky);
        const bx = BX(y0); const O = [bx.x + 165, bx.y + bx.h * 0.78], R = 165;
        lineP(ctx, [O[0] - 110, O[1]], [O[0] + 210, O[1]], 1, PAL.wh, 2.5);
        arcAnim(ctx, O[0], O[1], R, -Math.PI, 0, 1, PAL.gr, 1.8, [4, 4]);
        [[60, PAL.gr, '60°'], [75, PAL.em, '75°'], [90, PAL.sky, '90°'], [105, PAL.gold, '105°'], [120, PAL.gr, '120°']].forEach(([deg, col, lbl]) => {
          const rad = -deg * Math.PI / 180;
          lineP(ctx, O, [O[0] + R*Math.cos(rad), O[1] + R*Math.sin(rad)], 1, col, deg === 75 || deg === 105 ? 2.8 : 1.6);
          txt(ctx, lbl, O[0] + (R+22)*Math.cos(rad), O[1] + (R+22)*Math.sin(rad), col, 11);
        });
        foot('Bisect 60°-90° -> 75° | Bisect 90°-120° -> 105°!', PAL.gold); break;
      }
      case 'ch6_s42_pyq2_parallel_alg': {
        const y0 = T('PYQ 2: Parallel Line + (3x+10°) = (5x-30°)', PAL.cyan);
        const bx = BX(y0); const y1 = bx.y + 185, y2 = bx.y + 90;
        lineP(ctx, [bx.x+40, y1], [bx.x+430, y1], 1, PAL.sky, 2.6);
        lineP(ctx, [bx.x+40, y2], [bx.x+430, y2], 1, PAL.em, 2.6);
        lineP(ctx, [bx.x+110, y1+55], [bx.x+320, y2-55], 1, PAL.gold, 2.4);
        txt(ctx, '3x + 10° = 70°', bx.x + 255, y1 - 18, PAL.sky, 12);
        txt(ctx, '5x - 30° = 70°', bx.x + 335, y2 - 18, PAL.em, 12);
        foot('Corresponding Angles Equal -> x = 20° (70°)!', PAL.gold); break;
      }
      case 'ch6_s43_pyq3_chessboard': {
        const y0 = T('PYQ 3: Mutilated 8x8 Chessboard (62 Sq)', PAL.red);
        const bx = BX(y0);
        drawGrid(ctx, bx.x + 105, bx.y + 18, 8, 8, 34, { missing: [[0,7],[7,0]], checker: true });
        txt(ctx, 'Removed: 2 White Corners!', bx.x + bx.w/2, bx.y + 305, PAL.red, 12);
        foot('30 White ≠ 32 Black -> 31 Dominoes IMPOSSIBLE!', PAL.gold); break;
      }
      case 'ch6_s44_summary_map': {
        const y0 = T('Chapter 6 Mastery Map: Constructions & Tilings', PAL.gold);
        const bx = BX(y0);
        const cx1 = bx.x + bx.w * 0.27, cx2 = bx.x + bx.w * 0.73, cy1 = bx.y + 78, cy2 = bx.y + 225;
        lineP(ctx, [cx1-55, cy1], [cx1+55, cy1], 1, PAL.wh, 2); lineP(ctx, [cx1, cy1-45], [cx1, cy1+45], 1, PAL.sky, 2);
        txt(ctx, 'Perp. Bisector (90°)', cx1, cy1 + 60, PAL.sky, 11);
        lineP(ctx, [cx2-55, cy1-20], [cx2+55, cy1-20], 1, PAL.em, 2); lineP(ctx, [cx2-55, cy1+20], [cx2+55, cy1+20], 1, PAL.em, 2);
        lineP(ctx, [cx2-35, cy1+38], [cx2+35, cy1-38], 1, PAL.gold, 2);
        txt(ctx, 'Parallels (m || n)', cx2, cy1 + 60, PAL.em, 11);
        drawPoly(ctx, cx1, cy2, 46, 6, 0, PAL.gold, 8);
        txt(ctx, '6 x 60° Hexagon', cx1, cy2 + 62, PAL.gold, 11);
        drawGrid(ctx, cx2 - 42, cy2 - 42, 3, 3, 28, { checker: true });
        txt(ctx, 'Domino & Plane Tiling', cx2, cy2 + 62, PAL.pink, 11);
        foot('Pure Compass + Congruence + Parity = Full Marks!', PAL.em); break;
      }
      default: { const y0 = T('Constructions and Tilings', PAL.sky); drawPoly(ctx, rx+rw/2, ry+rh/2, 90, 6, 0, PAL.sky, 10); break; }
    }
  }
"""
