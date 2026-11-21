# Class 7 Maths (Ganita Prakash Part-II) — Chapter 1: Geometric Twins
# Exact Chapter 7 Part 1 Pro-Level Manim 3D Geometry Engine:
# Deep 3D extruded crystal prisms, neon radial-halo circles, metallic 3D compass, live rotating/flipping
# superimposition, organic 3D Bezier shapes (droplets, clouds, starbursts, veined leaves), and 5x5 6-L-tetromino puzzle!
# Every case draws strictly inside (rx, ry, rw, rh) and uses BOARD_LAYOUT.drawDiagramTitle.

DIAGRAM_JS = r"""
  const D2R = Math.PI / 180;
  const PAL = { sky: '#38bdf8', em: '#34d399', amb: '#fbbf24', pur: '#a855f7', pink: '#f472b6', red: '#fb7185',
                wh: '#f8fafc', gr: '#94a3b8', lime: '#a3e635', or: '#fb923c', gold: '#fde047', cyan: '#22d3ee' };

  function L(a, b, p) { return a + (b - a) * p; }
  function seg(t, a, b) { return Math.max(0, Math.min(1, (t - a) / (b - a))); }
  function ez(p) { p = Math.max(0, Math.min(1, p)); return 1 - Math.pow(1 - p, 3); }
  function hexA(hex, a) { const n = parseInt(hex.slice(1), 16); return `rgba(${(n >> 16) & 255},${(n >> 8) & 255},${n & 255},${a})`; }
  function norm(P, V) { const dx = P[0] - V[0], dy = P[1] - V[1]; const l = Math.hypot(dx, dy) || 1; return [dx / l, dy / l]; }

  function makeFit(pts, bx, by, bw, bh, pad) {
    let x0 = Infinity, x1 = -Infinity, y0 = Infinity, y1 = -Infinity;
    for (const p of pts) { x0 = Math.min(x0, p[0]); x1 = Math.max(x1, p[0]); y0 = Math.min(y0, p[1]); y1 = Math.max(y1, p[1]); }
    const pw = Math.max(1e-6, x1 - x0), ph = Math.max(1e-6, y1 - y0);
    const s = Math.min((bw - 2 * pad) / pw, (bh - 2 * pad) / ph);
    const ox = bx + bw / 2 - (x0 + x1) / 2 * s, oy = by + bh / 2 + (y0 + y1) / 2 * s;
    const M = (p) => [ox + p[0] * s, oy - p[1] * s];
    M.s = s; return M;
  }

  function txt(ctx, s, x, y, col, size, align, font) {
    ctx.save(); ctx.font = `bold ${size || 14}px ${font || 'Inter, sans-serif'}`;
    ctx.textAlign = align || 'center'; ctx.textBaseline = 'middle';
    ctx.lineWidth = 4; ctx.strokeStyle = 'rgba(0,0,0,0.92)'; ctx.strokeText(s, x, y);
    ctx.fillStyle = col; ctx.fillText(s, x, y); ctx.restore();
  }
  function hand(ctx, s, x, y, col, size, align) { txt(ctx, s, x, y, col, size || 16, align, 'Kalam, cursive'); }
  function poly(ctx, pts) { ctx.beginPath(); ctx.moveTo(pts[0][0], pts[0][1]); for (let i = 1; i < pts.length; i++) ctx.lineTo(pts[i][0], pts[i][1]); ctx.closePath(); }

  function dot(ctx, P, col, r) {
    r = r || 5; ctx.save();
    const g = ctx.createRadialGradient(P[0] - r * 0.4, P[1] - r * 0.4, 0.5, P[0], P[1], r);
    g.addColorStop(0, '#ffffff'); g.addColorStop(0.45, col); g.addColorStop(1, '#0f172a');
    ctx.fillStyle = g; ctx.beginPath(); ctx.arc(P[0], P[1], r, 0, Math.PI * 2); ctx.fill(); ctx.restore();
  }
  function vLabel(ctx, P, G, name, col) {
    const dx = P[0] - G[0], dy = P[1] - G[1], l = Math.hypot(dx, dy) || 1;
    txt(ctx, name, P[0] + dx / l * 20, P[1] + dy / l * 20, col || PAL.wh, 15);
  }
  function sLabel(ctx, P, Q, G, s, col, size, off) {
    const mx = (P[0] + Q[0]) / 2, my = (P[1] + Q[1]) / 2;
    let nx = -(Q[1] - P[1]), ny = Q[0] - P[0]; const l = Math.hypot(nx, ny) || 1; nx /= l; ny /= l;
    if ((mx - G[0]) * nx + (my - G[1]) * ny < 0) { nx = -nx; ny = -ny; }
    hand(ctx, s, mx + nx * (off || 22), my + ny * (off || 22), col || PAL.amb, size || 14);
  }
  function lineP(ctx, P, Q, p, col, w, dash) {
    if (p <= 0) return; ctx.save(); ctx.strokeStyle = col; ctx.lineWidth = w || 3; ctx.lineCap = 'round';
    if (dash) ctx.setLineDash(dash);
    ctx.beginPath(); ctx.moveTo(P[0], P[1]); ctx.lineTo(L(P[0], Q[0], p), L(P[1], Q[1], p)); ctx.stroke(); ctx.restore();
  }
  function tick(ctx, P, Q, n, col) {
    const mx = (P[0] + Q[0]) / 2, my = (P[1] + Q[1]) / 2; const u = norm(Q, P); const nx = -u[1], ny = u[0];
    ctx.save(); ctx.strokeStyle = col || PAL.gold; ctx.lineWidth = 2.4;
    for (let i = 0; i < n; i++) { const o = (i - (n - 1) / 2) * 6; const cx = mx + u[0] * o, cy = my + u[1] * o;
      ctx.beginPath(); ctx.moveTo(cx - nx * 7, cy - ny * 7); ctx.lineTo(cx + nx * 7, cy + ny * 7); ctx.stroke(); }
    ctx.restore();
  }
  function rightMark(ctx, V, P, Q, sz, col) {
    const u = norm(P, V), v = norm(Q, V); ctx.save(); ctx.strokeStyle = col || PAL.amb; ctx.lineWidth = 2.2;
    ctx.beginPath(); ctx.moveTo(V[0] + u[0] * sz, V[1] + u[1] * sz);
    ctx.lineTo(V[0] + u[0] * sz + v[0] * sz, V[1] + u[1] * sz + v[1] * sz); ctx.lineTo(V[0] + v[0] * sz, V[1] + v[1] * sz);
    ctx.stroke(); ctx.restore();
  }
  function sparkle(ctx, x, y, t, col) {
    ctx.save(); ctx.translate(x, y); ctx.rotate(t * 1.5); const s = 7 + 2 * Math.sin(t * 5);
    ctx.fillStyle = col || PAL.gold; ctx.beginPath();
    for (let i = 0; i < 8; i++) { const r = i % 2 ? s * 0.35 : s; const a = i * Math.PI / 4; ctx.lineTo(Math.cos(a) * r, Math.sin(a) * r); }
    ctx.closePath(); ctx.fill(); ctx.restore();
  }
  function glowRing(ctx, P, t, col) {
    const pulse = 0.5 + 0.5 * Math.sin(t * 4); ctx.save(); ctx.strokeStyle = hexA(col || PAL.amb, 0.35 + 0.45 * pulse);
    ctx.lineWidth = 2.4; ctx.beginPath(); ctx.arc(P[0], P[1], 10 + 5 * pulse, 0, Math.PI * 2); ctx.stroke(); ctx.restore();
  }

  // Exact Chapter 7 Part 1 Deep 3D Extruded Crystal Prism!
  function prism(ctx, pts, col, p, depth) {
    if (p <= 0) return; const d = (depth || 18) * p, dx = d, dy = -d * 0.68;
    const back = pts.map(q => [q[0] + dx, q[1] + dy]);
    ctx.save(); ctx.globalAlpha = Math.min(1, p * 1.2); ctx.lineJoin = 'round';
    poly(ctx, back); ctx.fillStyle = hexA(col, 0.11); ctx.fill(); ctx.strokeStyle = hexA(col, 0.42); ctx.lineWidth = 1.5; ctx.stroke();
    for (let i = 0; i < pts.length; i++) { const j = (i + 1) % pts.length;
      poly(ctx, [pts[i], pts[j], back[j], back[i]]); ctx.fillStyle = hexA(col, 0.14 + 0.08 * i); ctx.fill();
      ctx.strokeStyle = hexA(col, 0.55); ctx.lineWidth = 1.3; ctx.stroke(); }
    let ymin = 1e9, ymax = -1e9; for (const q of pts) { ymin = Math.min(ymin, q[1]); ymax = Math.max(ymax, q[1]); }
    const g = ctx.createLinearGradient(0, ymin, 0, ymax + 1);
    g.addColorStop(0, hexA(col, 0.54)); g.addColorStop(0.55, hexA(col, 0.24)); g.addColorStop(1, hexA(col, 0.10));
    poly(ctx, pts); ctx.fillStyle = g; ctx.fill();
    ctx.shadowColor = col; ctx.shadowBlur = 12; ctx.strokeStyle = col; ctx.lineWidth = 3.2; ctx.stroke();
    ctx.shadowBlur = 0;
    const k = pts.length > 2 ? 2 : 1;
    ctx.strokeStyle = 'rgba(255,255,255,0.45)'; ctx.lineWidth = 1.5; ctx.beginPath();
    ctx.moveTo(L(pts[0][0], pts[k][0], 0.16), L(pts[0][1], pts[k][1], 0.16));
    ctx.lineTo(L(pts[1][0], pts[k][0], 0.16), L(pts[1][1], pts[k][1], 0.16)); ctx.stroke();
    ctx.restore();
  }
  function box3D(ctx, x, y, w, h, col, p, depth) {
    prism(ctx, [[x, y], [x + w, y], [x + w, y + h], [x, y + h]], col, p === undefined ? 1 : p, depth || 12);
  }

  // Exact Chapter 7 Part 1 Metallic Compass & Neon Radial-Halo Circles!
  function compass(ctx, C, ang, r) {
    const pen = [C[0] + Math.cos(ang) * r, C[1] + Math.sin(ang) * r];
    const mx = (C[0] + pen[0]) / 2, my = (C[1] + pen[1]) / 2;
    const leg = Math.max(r * 0.62, 55); const h = Math.sqrt(Math.max(16, leg * leg - (r / 2) * (r / 2)));
    const H = [mx, my - h];
    ctx.save(); ctx.lineCap = 'round';
    ctx.strokeStyle = 'rgba(0,0,0,0.5)'; ctx.lineWidth = 7; ctx.beginPath();
    ctx.moveTo(C[0] + 2, C[1] + 3); ctx.lineTo(H[0] + 2, H[1] + 3); ctx.lineTo(pen[0] + 2, pen[1] + 3); ctx.stroke();
    const g = ctx.createLinearGradient(H[0], H[1], C[0], C[1]); g.addColorStop(0, '#64748b'); g.addColorStop(1, '#e2e8f0');
    ctx.strokeStyle = g; ctx.lineWidth = 5; ctx.beginPath(); ctx.moveTo(C[0], C[1]); ctx.lineTo(H[0], H[1]); ctx.lineTo(pen[0], pen[1]); ctx.stroke();
    const u = norm(pen, H); ctx.strokeStyle = PAL.amb; ctx.lineWidth = 5; ctx.beginPath();
    ctx.moveTo(pen[0] - u[0] * 14, pen[1] - u[1] * 14); ctx.lineTo(pen[0], pen[1]); ctx.stroke();
    const hg = ctx.createRadialGradient(H[0] - 2, H[1] - 2, 1, H[0], H[1], 7); hg.addColorStop(0, '#fff7d6'); hg.addColorStop(1, '#b45309');
    ctx.fillStyle = hg; ctx.beginPath(); ctx.arc(H[0], H[1], 7, 0, 7); ctx.fill();
    ctx.restore();
  }
  function arcAnim(ctx, C, r, a0, a1, p, col, dash, tool) {
    if (p <= 0 || r <= 0) return; const ae = a0 + (a1 - a0) * p;
    ctx.save();
    if (Math.abs(a1 - a0) > 6) {
      const rg = ctx.createRadialGradient(C[0], C[1], r * 0.15, C[0], C[1], r);
      rg.addColorStop(0, hexA(col, 0.02)); rg.addColorStop(0.84, hexA(col, 0.08 * p)); rg.addColorStop(1, hexA(col, 0.15 * p));
      ctx.fillStyle = rg; ctx.beginPath(); ctx.moveTo(C[0], C[1]); ctx.arc(C[0], C[1], r, Math.min(a0, ae), Math.max(a0, ae)); ctx.closePath(); ctx.fill();
    }
    ctx.shadowColor = col; ctx.shadowBlur = 10; ctx.strokeStyle = col; ctx.lineWidth = 2.6;
    if (dash) ctx.setLineDash(dash);
    ctx.beginPath(); ctx.arc(C[0], C[1], r, Math.min(a0, ae), Math.max(a0, ae)); ctx.stroke(); ctx.restore();
    if (tool && p < 1) compass(ctx, C, ae, r);
  }
  function angArc(ctx, V, P, Q, r, col, label, p) {
    const pp = p === undefined ? 1 : p; if (pp <= 0) return;
    const a1 = Math.atan2(P[1] - V[1], P[0] - V[0]), a2 = Math.atan2(Q[1] - V[1], Q[0] - V[0]);
    let d = a2 - a1; while (d > Math.PI) d -= 2 * Math.PI; while (d < -Math.PI) d += 2 * Math.PI;
    ctx.save(); ctx.beginPath(); ctx.moveTo(V[0], V[1]); ctx.arc(V[0], V[1], r, a1, a1 + d * pp, d < 0); ctx.closePath();
    ctx.fillStyle = hexA(col, 0.25); ctx.fill();
    ctx.beginPath(); ctx.arc(V[0], V[1], r, a1, a1 + d * pp, d < 0); ctx.strokeStyle = col; ctx.lineWidth = 2.4; ctx.stroke(); ctx.restore();
    if (label && pp > 0.6) { const am = a1 + d / 2; txt(ctx, label, V[0] + Math.cos(am) * (r + 17), V[1] + Math.sin(am) * (r + 17), col, 13); }
  }

  // Organic 3D Bezier shapes for p. 3 Q2 (Water Droplet, Fluffy Cloud, Neon Starburst, Veined Twin Leaves!)
  function drawDroplet3D(ctx, x, y, sc, rot, col) {
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(sc, sc);
    ctx.shadowColor = col; ctx.shadowBlur = 12;
    const g = ctx.createRadialGradient(-8, 6, 3, 0, 8, 34);
    g.addColorStop(0, '#ffffff'); g.addColorStop(0.35, col); g.addColorStop(1, '#0369a1');
    ctx.fillStyle = g; ctx.strokeStyle = '#e0f2fe'; ctx.lineWidth = 2.4;
    ctx.beginPath(); ctx.moveTo(0, -32);
    ctx.bezierCurveTo(22, -4, 28, 22, 0, 28);
    ctx.bezierCurveTo(-28, 22, -22, -4, 0, -32);
    ctx.closePath(); ctx.fill(); ctx.stroke();
    ctx.fillStyle = 'rgba(255,255,255,0.65)'; ctx.beginPath(); ctx.ellipse(-7, 6, 4, 9, -0.3, 0, Math.PI * 2); ctx.fill();
    ctx.restore();
  }
  function drawCloud3D(ctx, x, y, sc, col) {
    ctx.save(); ctx.translate(x, y); ctx.scale(sc, sc);
    ctx.shadowColor = col; ctx.shadowBlur = 10;
    const g = ctx.createLinearGradient(0, -24, 0, 24); g.addColorStop(0, '#f8fafc'); g.addColorStop(1, hexA(col, 0.55));
    ctx.fillStyle = g; ctx.strokeStyle = col; ctx.lineWidth = 2.4;
    ctx.beginPath(); ctx.arc(-22, 6, 15, Math.PI * 0.5, Math.PI * 1.5);
    ctx.arc(-8, -10, 18, Math.PI, Math.PI * 1.9); ctx.arc(14, -6, 16, Math.PI * 1.2, Math.PI * 2.1);
    ctx.arc(24, 8, 13, Math.PI * 1.5, Math.PI * 0.5); ctx.closePath(); ctx.fill(); ctx.stroke();
    ctx.restore();
  }
  function drawStarburst3D(ctx, x, y, sc, col) {
    ctx.save(); ctx.translate(x, y); ctx.scale(sc, sc);
    ctx.shadowColor = col; ctx.shadowBlur = 12;
    const g = ctx.createRadialGradient(0, 0, 4, 0, 0, 34); g.addColorStop(0, '#fef9c3'); g.addColorStop(0.55, col); g.addColorStop(1, '#9a3412');
    ctx.fillStyle = g; ctx.strokeStyle = '#ffffff'; ctx.lineWidth = 2;
    ctx.beginPath();
    for (let i = 0; i < 18; i++) { const r = i % 2 ? 14 : 30 + (i % 4 === 0 ? 6 : 0); const a = i * Math.PI / 9; ctx.lineTo(Math.cos(a) * r, Math.sin(a) * r); }
    ctx.closePath(); ctx.fill(); ctx.stroke(); ctx.restore();
  }
  function drawTwinLeaves3D(ctx, x, y, sc, flipX, col) {
    ctx.save(); ctx.translate(x, y); ctx.scale(flipX * sc, sc);
    const leaf = (rot) => {
      ctx.save(); ctx.rotate(rot);
      const g = ctx.createLinearGradient(0, 0, 0, -44); g.addColorStop(0, '#047857'); g.addColorStop(1, col);
      ctx.fillStyle = g; ctx.strokeStyle = '#a7f3d0'; ctx.lineWidth = 2.2; ctx.shadowColor = col; ctx.shadowBlur = 10;
      ctx.beginPath(); ctx.moveTo(0, 0); ctx.bezierCurveTo(14, -14, 14, -32, 0, -44);
      ctx.bezierCurveTo(-14, -32, -14, -14, 0, 0); ctx.closePath(); ctx.fill(); ctx.stroke();
      ctx.strokeStyle = 'rgba(255,255,255,0.5)'; ctx.lineWidth = 1.3; ctx.beginPath(); ctx.moveTo(0, -2); ctx.lineTo(0, -38); ctx.stroke();
      ctx.restore();
    };
    leaf(-0.15); leaf(-1.25);
    ctx.restore();
  }

  // Dual triangle comparison helper (side by side, 3D prisms + ticks + angle arcs)
  function pairTris(ctx, box, pts1, pts2, o, t) {
    o = o || {};
    const b1 = { x: box.x + 8, y: box.y + 12, w: box.w * 0.48 - 10, h: box.h - 54 };
    const b2 = { x: box.x + box.w * 0.52 + 2, y: box.y + 12, w: box.w * 0.48 - 10, h: box.h - 54 };
    const M1 = makeFit(pts1, b1.x, b1.y, b1.w, b1.h, 30), M2 = makeFit(pts2, b2.x, b2.y, b2.w, b2.h, 30);
    const A = pts1.map(M1), B = pts2.map(M2);
    const G1 = [(A[0][0] + A[1][0] + A[2][0]) / 3, (A[0][1] + A[1][1] + A[2][1]) / 3];
    const G2 = [(B[0][0] + B[1][0] + B[2][0]) / 3, (B[0][1] + B[1][1] + B[2][1]) / 3];
    const p1 = ez(seg(t, 0.2, 1.8)), p2 = ez(seg(t, 1.4, 3.0));
    prism(ctx, A, o.c1 || PAL.sky, p1, 16);
    prism(ctx, B, o.c2 || PAL.em, p2, 16);
    A.forEach((P, i) => { dot(ctx, P, PAL.wh, 5); if (o.n1) vLabel(ctx, P, G1, o.n1[i], PAL.wh); });
    B.forEach((P, i) => { dot(ctx, P, PAL.wh, 5); if (o.n2) vLabel(ctx, P, G2, o.n2[i], PAL.wh); });
    if (o.s1) { if (o.s1[0]) sLabel(ctx, A[0], A[1], G1, o.s1[0], PAL.gold, 13, 18); if (o.s1[1]) sLabel(ctx, A[1], A[2], G1, o.s1[1], PAL.sky, 13, 18); if (o.s1[2]) sLabel(ctx, A[2], A[0], G1, o.s1[2], PAL.pink, 13, 18); }
    if (o.s2) { if (o.s2[0]) sLabel(ctx, B[0], B[1], G2, o.s2[0], PAL.gold, 13, 18); if (o.s2[1]) sLabel(ctx, B[1], B[2], G2, o.s2[1], PAL.sky, 13, 18); if (o.s2[2]) sLabel(ctx, B[2], B[0], G2, o.s2[2], PAL.pink, 13, 18); }
    if (o.t1) { o.t1.forEach(([i, j, n]) => tick(ctx, A[i], A[j], n)); }
    if (o.t2) { o.t2.forEach(([i, j, n]) => tick(ctx, B[i], B[j], n)); }
    if (o.a1) { o.a1.forEach(([v, p, q, col, lb]) => angArc(ctx, A[v], A[p], A[q], 22, col, lb)); }
    if (o.a2) { o.a2.forEach(([v, p, q, col, lb]) => angArc(ctx, B[v], B[p], B[q], 22, col, lb)); }
    if (o.r1 !== undefined) rightMark(ctx, A[o.r1], A[(o.r1 + 1) % 3], A[(o.r1 + 2) % 3], 13, PAL.amb);
    if (o.r2 !== undefined) rightMark(ctx, B[o.r2], B[(o.r2 + 1) % 3], B[(o.r2 + 2) % 3], 13, PAL.amb);
    txt(ctx, o.sym || '≅', box.x + box.w / 2, box.y + box.h * 0.45, o.symCol || PAL.gold, 28);
    return { A, B, G1, G2 };
  }

  function renderDiagram(ctx, s, rx, ry, rw, rh, t, hookEnd) {
    const type = (s.diag && s.diag.type) || '';
    const T = (title, col) => BOARD_LAYOUT.drawDiagramTitle(ctx, title, rx, ry, rw, col);
    const BX = (y0, cut) => ({ x: rx, y: y0, w: rw, h: rh - (y0 - ry) - (cut || 0) });
    const foot = (str, col, sz) => hand(ctx, str, rx + rw / 2, ry + rh - 16, col || PAL.em, sz || 16);

    switch (type) {
      // ================= PART 1 =================
      case 'p2c1_p1_s1_signboard_tick': {
        const y0 = T('1.1 Signboard Tick: AB = 4 cm, BC = 8 cm & ∠ABC = 80°', PAL.sky);
        const bx = BX(y0, 42); const B = [bx.x + bx.w * 0.36, bx.y + bx.h * 0.72];
        const ang = t < 4 ? (50 + 50 * (0.5 + 0.5 * Math.sin(t * 2.2))) : 80;
        const aA = -120 * D2R, aC = aA + ang * D2R;
        const A = [B[0] + Math.cos(aA) * 95, B[1] + Math.sin(aA) * 95];
        const C = [B[0] + Math.cos(aC) * 185, B[1] + Math.sin(aC) * 185];
        lineP(ctx, B, A, 1, PAL.sky, 6); lineP(ctx, B, C, 1, PAL.gold, 6);
        angArc(ctx, B, A, C, 32, ang === 80 ? PAL.em : PAL.pink, `${Math.round(ang)}°`, 1);
        [A, B, C].forEach((P, i) => dot(ctx, P, i === 1 ? PAL.gold : PAL.wh, 6));
        txt(ctx, 'A', A[0] - 16, A[1] - 12, PAL.wh, 15); txt(ctx, 'B', B[0], B[1] + 22, PAL.gold, 15); txt(ctx, 'C', C[0] + 16, C[1] - 10, PAL.wh, 15);
        hand(ctx, '4 cm', (A[0] + B[0]) / 2 - 26, (A[1] + B[1]) / 2, PAL.sky, 15);
        hand(ctx, '8 cm', (B[0] + C[0]) / 2 + 12, (B[1] + C[1]) / 2 + 22, PAL.gold, 15);
        if (t >= 4) sparkle(ctx, B[0] + 24, B[1] - 28, t, PAL.em);
        foot(t >= 4 ? 'LOCKED at 80° -> Exact Congruent Twin!' : 'Without ∠ABC, the arms swing open or shut!', t >= 4 ? PAL.em : PAL.pink);
        break;
      }
      case 'p2c1_p1_s2_rotate_flip_superimpose': {
        const y0 = T('Superimposition: Slide, Rotate OR Flip -> STILL Congruent!', PAL.em);
        const bx = BX(y0, 42); const p = ez(seg(t, 1.5, 4.8));
        // Top pair: rotating L-frame
        const lx1 = bx.x + bx.w * 0.28, ly1 = bx.y + 82, lx2 = L(bx.x + bx.w * 0.72, lx1, p);
        const drawL = (cx, cy, rot, col) => {
          ctx.save(); ctx.translate(cx, cy); ctx.rotate(rot);
          prism(ctx, [[-34, -34], [34, -34], [34, -14], [-14, -14], [-14, 34], [-34, 34]], col, 1, 10); ctx.restore();
        };
        drawL(lx1, ly1, 0, PAL.sky); drawL(lx2, ly1, L(Math.PI, 0, p), PAL.em);
        // Bottom pair: flipping semicircle
        const sx1 = bx.x + bx.w * 0.28, sy1 = bx.y + 205, sx2 = L(bx.x + bx.w * 0.72, sx1, p);
        const drawSemi = (cx, cy, flip, col) => {
          ctx.save(); ctx.translate(cx, cy); ctx.scale(flip, 1);
          ctx.fillStyle = hexA(col, 0.35); ctx.strokeStyle = col; ctx.lineWidth = 3; ctx.shadowColor = col; ctx.shadowBlur = 10;
          ctx.beginPath(); ctx.arc(0, 0, 44, Math.PI / 2, Math.PI * 1.5); ctx.closePath(); ctx.fill(); ctx.stroke(); ctx.restore();
        };
        drawSemi(sx1, sy1, 1, PAL.amb); drawSemi(sx2, sy1, L(-1, 1, p), PAL.pink);
        foot('Rotate 180° or Flip Mirror-Wise -> 100% Exact Cover!', PAL.gold);
        break;
      }
      case 'p2c1_p1_s3_q1_two_ticks': {
        const y0 = T('Q1: Compare Arm Lengths & Included Angle of Both Ticks', PAL.red);
        const bx = BX(y0, 42);
        const B1 = [bx.x + bx.w * 0.22, bx.y + bx.h * 0.68], A1 = [B1[0] - 42, B1[1] - 78], C1 = [B1[0] + 102, B1[1] - 52];
        const B2 = [bx.x + bx.w * 0.62, bx.y + bx.h * 0.68], A2 = [B2[0] - 32, B2[1] - 92], C2 = [B2[0] + 135, B2[1] - 88];
        lineP(ctx, B1, A1, 1, PAL.sky, 5); lineP(ctx, B1, C1, 1, PAL.sky, 5); angArc(ctx, B1, A1, C1, 24, PAL.sky, '88°');
        lineP(ctx, B2, A2, 1, PAL.red, 5); lineP(ctx, B2, C2, 1, PAL.red, 5); angArc(ctx, B2, A2, C2, 24, PAL.red, '72°');
        txt(ctx, '≠', bx.x + bx.w * 0.48, bx.y + bx.h * 0.5, PAL.red, 30);
        foot('Different arm lengths & sharper angle -> NOT Congruent!', PAL.red);
        break;
      }
      case 'p2c1_p1_s4_q2_four_pairs': {
        const y0 = T('Q2: 3D Organic Pairs — Which Two Are Congruent Twins?', PAL.gold);
        const bx = BX(y0, 38); const xL = bx.x + bx.w * 0.25, xR = bx.x + bx.w * 0.75, yT = bx.y + 84, yB = bx.y + 216;
        // 1. Droplets (CONGRUENT - rotated!)
        drawDroplet3D(ctx, xL - 36, yT, 0.95, 0.35, PAL.cyan);
        drawDroplet3D(ctx, xL + 38, yT, 0.95, -1.15, PAL.cyan);
        ctx.save(); ctx.strokeStyle = PAL.em; ctx.lineWidth = 3; ctx.shadowColor = PAL.em; ctx.shadowBlur = 10;
        ctx.beginPath(); ctx.ellipse(xL, yT, 96, 48, 0, 0, Math.PI * 2); ctx.stroke(); ctx.restore();
        txt(ctx, '✓ CONGRUENT (Rotated)', xL, yT + 60, PAL.em, 12);
        // 2. Clouds (NOT congruent - different sizes)
        drawCloud3D(ctx, xR - 42, yT, 1.05, PAL.gr); drawCloud3D(ctx, xR + 46, yT + 6, 0.68, PAL.gr);
        txt(ctx, '✗ Different Sizes', xR, yT + 60, PAL.red, 12);
        // 3. Starbursts (NOT congruent - small vs big)
        drawStarburst3D(ctx, xL - 44, yB + 8, 0.68, PAL.or); drawStarburst3D(ctx, xL + 36, yB, 1.12, PAL.or);
        txt(ctx, '✗ Different Sizes', xL, yB + 58, PAL.red, 12);
        // 4. Twin Leaves (CONGRUENT - mirror flip!)
        drawTwinLeaves3D(ctx, xR - 26, yB + 20, 0.95, 1, PAL.em);
        drawTwinLeaves3D(ctx, xR + 26, yB + 20, 0.95, -1, PAL.em);
        ctx.save(); ctx.strokeStyle = PAL.em; ctx.lineWidth = 3; ctx.shadowColor = PAL.em; ctx.shadowBlur = 10;
        ctx.beginPath(); ctx.ellipse(xR, yB, 96, 48, 0, 0, Math.PI * 2); ctx.stroke(); ctx.restore();
        txt(ctx, '✓ CONGRUENT (Flipped)', xR, yB + 58, PAL.em, 12);
        foot('Circle Droplets & Twin Leaves — exact geometric twins!', PAL.gold);
        break;
      }
      case 'p2c1_p1_s5_q3a_congruent_circles': {
        const y0 = T('Q3(a): Two Circles Are Congruent <==> Equal Radii!', PAL.sky);
        const bx = BX(y0, 42); const cy = bx.y + bx.h * 0.48, r = 74;
        const c1 = [bx.x + bx.w * 0.28, cy], c2 = [bx.x + bx.w * 0.72, cy];
        arcAnim(ctx, c1, r, 0, Math.PI * 2, ez(seg(t, 0.3, 2.2)), PAL.sky, [7, 5], true);
        arcAnim(ctx, c2, r, 0, Math.PI * 2, ez(seg(t, 1.8, 3.8)), PAL.em, [7, 5], true);
        lineP(ctx, c1, [c1[0] + r, cy], 1, PAL.gold, 3); lineP(ctx, c2, [c2[0] + r, cy], 1, PAL.gold, 3);
        dot(ctx, c1, PAL.wh, 5); dot(ctx, c2, PAL.wh, 5);
        hand(ctx, 'r1 = 4 cm', c1[0] + 36, cy - 16, PAL.gold, 15);
        hand(ctx, 'r2 = 4 cm', c2[0] + 36, cy - 16, PAL.gold, 15);
        txt(ctx, '≅', bx.x + bx.w / 2, cy, PAL.gold, 28);
        foot('Equal Radius (r1 = r2) => 100% Congruent Circles!', PAL.em);
        break;
      }
      case 'p2c1_p1_s6_q3b_congruent_rects': {
        const y0 = T('Q3(b): Congruent Rectangles -> Same Length & Breadth!', PAL.pur);
        const bx = BX(y0, 42); const cy = bx.y + bx.h * 0.46;
        box3D(ctx, bx.x + 36, cy - 42, 140, 84, PAL.sky, ez(seg(t, 0.3, 1.8)), 14);
        hand(ctx, 'l = 6 cm', bx.x + 106, cy + 62, PAL.gold, 15); hand(ctx, 'b=3', bx.x + 18, cy, PAL.sky, 13);
        txt(ctx, '≅', bx.x + bx.w * 0.52, cy, PAL.gold, 28);
        box3D(ctx, bx.x + bx.w * 0.65, cy - 70, 84, 140, PAL.em, ez(seg(t, 1.6, 3.2)), 14);
        hand(ctx, 'b = 3 cm', bx.x + bx.w * 0.65 + 42, cy + 88, PAL.sky, 14); hand(ctx, 'l=6', bx.x + bx.w * 0.65 + 108, cy, PAL.gold, 14);
        foot('Same Length & Breadth (even rotated 90°) => Congruent!', PAL.em);
        break;
      }
      case 'p2c1_p1_s7_q4_y_method': {
        const y0 = T('Q4 (Part 1): Measure All 3 Branch Lengths + Junction Angles!', PAL.amb);
        const bx = BX(y0, 42); const O = [bx.x + bx.w / 2, bx.y + bx.h * 0.52];
        const P = [O[0] - 45, O[1] + 82], Q = [O[0] - 92, O[1] - 78], R = [O[0] + 62, O[1] - 88];
        lineP(ctx, O, P, 1, PAL.sky, 5); lineP(ctx, O, Q, 1, PAL.em, 5); lineP(ctx, O, R, 1, PAL.pink, 5);
        angArc(ctx, O, Q, R, 28, PAL.gold, '∠QOR'); angArc(ctx, O, P, Q, 24, PAL.sky, '∠POQ');
        [O, P, Q, R].forEach((pt, i) => dot(ctx, pt, i === 0 ? PAL.gold : PAL.wh, 6));
        txt(ctx, 'O', O[0] + 18, O[1] + 6, PAL.gold, 15);
        hand(ctx, 'stem OP', (O[0] + P[0]) / 2 - 34, (O[1] + P[1]) / 2 + 8, PAL.sky, 14);
        hand(ctx, 'arm OQ', (O[0] + Q[0]) / 2 - 36, (O[1] + Q[1]) / 2, PAL.em, 14);
        hand(ctx, 'arm OR', (O[0] + R[0]) / 2 + 36, (O[1] + R[1]) / 2, PAL.pink, 14);
        foot('Check OP, OQ, OR AND angles at O!', PAL.gold);
        break;
      }
      case 'p2c1_p1_s8_q4_y_pairs': {
        const y0 = T('Q4 (Part 2): Top Y-Pair = Congruent | Bottom = NOT!', PAL.em);
        const bx = BX(y0, 38);
        const drawY = (ox, oy, sc, sLen, col) => {
          const O = [ox, oy], P = [ox - 24 * sc, oy + sLen * sc], Q = [ox - 54 * sc, oy - 42 * sc], R = [ox + 34 * sc, oy - 48 * sc];
          lineP(ctx, O, P, 1, col, 4); lineP(ctx, O, Q, 1, col, 4); lineP(ctx, O, R, 1, col, 4); dot(ctx, O, PAL.gold, 4.5);
        };
        drawY(bx.x + bx.w * 0.28, bx.y + 88, 1, 48, PAL.em);
        drawY(bx.x + bx.w * 0.72, bx.y + 88, 1, 48, PAL.em);
        txt(ctx, '≅  (Top Pair: MATCH!)', bx.x + bx.w / 2, bx.y + 88, PAL.em, 15);
        drawY(bx.x + bx.w * 0.28, bx.y + 216, 1, 42, PAL.red);
        drawY(bx.x + bx.w * 0.72, bx.y + 206, 1, 74, PAL.red);
        txt(ctx, '≠  (Bottom: Stem Longer!)', bx.x + bx.w / 2, bx.y + 216, PAL.red, 15);
        foot('Top Pair = CONGRUENT  |  Bottom Pair = NOT Congruent!', PAL.gold);
        break;
      }

      // ================= PART 2 (EXACT CH 7 PART 1 COMPASS MAGIC!) =================
      case 'p2c1_p2_s1_sss_circles_abe_abf': {
        const y0 = T('1.2 SSS: Compass Circles (4, 6, 8 cm) -> ΔABE ≅ ΔABF!', PAL.gold);
        const bx = BX(y0, 38);
        // AB = 6, rA = 4, rB = 8 -> x = (16 - 64 + 36)/12 = -1, y = sqrt(15) = 3.873
        const AB = 6, rA = 4, rB = 8, x = -1, y = Math.sqrt(15);
        const M = makeFit([[-rA, -rA], [-rA, rA], [AB + rB, -rB], [AB + rB, rB]], bx.x, bx.y, bx.w, bx.h, 24);
        const s = M.s, a = M([0, 0]), b = M([AB, 0]), e = M([x, y]), f = M([x, -y]);
        const pA = ez(seg(t, 0.5, 2.8)), pB = ez(seg(t, 2.8, 5.2)), p3 = ez(seg(t, 5.2, 6.8));
        arcAnim(ctx, a, rA * s, 0, Math.PI * 2, pA, PAL.sky, [7, 5], true);
        arcAnim(ctx, b, rB * s, 0, Math.PI * 2, pB, PAL.pink, [7, 5], true);
        prism(ctx, [a, b, e], PAL.gold, p3, 16);
        prism(ctx, [a, b, f], PAL.sky, p3, 14);
        lineP(ctx, a, b, 1, PAL.wh, 3.6);
        [a, b, e, f].forEach((P, i) => dot(ctx, P, i >= 2 ? PAL.gold : PAL.wh, 5.5));
        if (pB >= 1) { glowRing(ctx, e, t, PAL.gold); glowRing(ctx, f, t, PAL.sky); }
        txt(ctx, 'A', a[0] - 14, a[1], PAL.wh, 14); txt(ctx, 'B', b[0] + 14, b[1], PAL.wh, 14);
        txt(ctx, 'E', e[0] - 10, e[1] - 18, PAL.gold, 15); txt(ctx, 'F', f[0] - 10, f[1] + 18, PAL.sky, 15);
        hand(ctx, 'AB = 6 cm', (a[0] + b[0]) / 2, a[1] + 15, PAL.wh, 13);
        foot('Mirror symmetry across AB -> ΔABE ≅ ΔABF (SSS)!', PAL.em);
        break;
      }
      case 'p2c1_p2_s2_vertex_correspondence': {
        const y0 = T('Vertex Correspondence: ΔABC ≅ ΔXYZ (1st<->1st, 2nd<->2nd, 3rd<->3rd)', PAL.sky);
        pairTris(ctx, BX(y0, 34), [[0, 0], [5, 0], [-1.2, 4.2]], [[0, 0], [4.5, 2.2], [1.4, 4.4]], {
          n1: ['A', 'B', 'C'], n2: ['Y', 'Z', 'X'], t1: [[0, 2, 1], [0, 1, 2], [1, 2, 3]], t2: [[2, 1, 1], [0, 2, 2], [0, 1, 3]],
          c1: PAL.sky, c2: PAL.em
        }, t);
        foot('A<->X, B<->Y, C<->Z  =>  ΔABC ≅ ΔXYZ (ΔACB ≅ ΔXYZ is WRONG!)', PAL.gold, 14);
        break;
      }
      case 'p2c1_p2_s3_fig1_1_rect_cutout': {
        const y0 = T('Fig. 1.1: Rectangle Cutout -> Rotate 180° -> ΔABD ≅ ΔCDB!', PAL.amb);
        const bx = BX(y0, 42); const w = 240, h = 140, x = bx.x + (bx.w - w) / 2, y = bx.y + 52;
        const gap = 16 * ez(seg(t, 1.5, 3.8));
        const A = [x, y], B = [x + w, y], C = [x + w + gap, y + h + gap], D1 = [x, y + h], D2 = [x + gap, y + h + gap], B2 = [x + w + gap, y + gap];
        prism(ctx, [A, B, D1], PAL.sky, 1, 14);
        prism(ctx, [B2, C, D2], PAL.em, 1, 14);
        txt(ctx, 'A', A[0] - 14, A[1] - 10, PAL.gold, 15); txt(ctx, 'B', B[0] + 12, B[1] - 10, PAL.wh, 15);
        txt(ctx, 'D', D1[0] - 14, D1[1] + 10, PAL.wh, 15); txt(ctx, 'C', C[0] + 14, C[1] + 12, PAL.gold, 15);
        foot('Rotate bottom half 180°: A<->C, B<->D, D<->B => ΔABD ≅ ΔCDB!', PAL.gold, 14);
        break;
      }
      case 'p2c1_p2_s4_q1_hen_big_6ways': {
        const y0 = T('Q1: ΔHEN ≅ ΔBIG — Matching Vertices & All 6 Ways!', PAL.pur);
        const bx = BX(y0, 32);
        const tBx = { x: bx.x, y: bx.y, w: bx.w, h: bx.h * 0.50 };
        pairTris(ctx, tBx, [[0, 0], [4.5, 0], [1.6, 3.2]], [[0, 0], [4.5, 0], [1.6, 3.2]], {
          n1: ['E', 'N', 'H'], n2: ['I', 'G', 'B'],
          t1: [[2, 0, 1], [0, 1, 2], [2, 1, 3]], t2: [[2, 0, 1], [0, 1, 2], [2, 1, 3]],
          c1: PAL.sky, c2: PAL.pur
        }, t);
        // Clean direct-on-blackboard 2-column permutation table (zero card boxes!)
        const ways = ['1. ΔHEN ≅ ΔBIG', '2. ΔHNE ≅ ΔBGI', '3. ΔEHN ≅ ΔIBG', '4. ΔENH ≅ ΔIGB', '5. ΔNHE ≅ ΔGBI', '6. ΔNEH ≅ ΔGIB'];
        txt(ctx, 'H ↔ B   |   E ↔ I   |   N ↔ G', bx.x + bx.w / 2, bx.y + bx.h * 0.56, PAL.gold, 14);
        ways.forEach((s0, i) => {
          const colX = i < 3 ? bx.x + bx.w * 0.28 : bx.x + bx.w * 0.72;
          const rowY = bx.y + bx.h * 0.67 + (i % 3) * 30;
          const a = ez(seg(t, 0.4 + i * 0.35, 1.0 + i * 0.35));
          ctx.save(); ctx.globalAlpha = a;
          hand(ctx, s0, colX, rowY, i === 0 ? PAL.gold : PAL.wh, 16);
          ctx.restore();
        });
        foot('Permute H-E-N in 6 orders -> match B-I-G in the exact same order!', PAL.em, 13);
        break;
      }
      case 'p2c1_p2_s5_q2_red_jam': {
        const y0 = T('Q2: ΔRED ≅ ΔJAM (3.5 cm, 5 cm, 6 cm — SSS!)', PAL.em);
        pairTris(ctx, BX(y0, 34), [[0, 0], [5, 0], [0, 3.5]], [[0, 0], [3.5, 0], [3.5, 5]], {
          n1: ['E', 'D', 'R'], n2: ['J', 'A', 'M'], s1: ['5 cm', '6 cm', '3.5 cm'], s2: ['3.5 cm', '5 cm', '6 cm'],
          c1: PAL.sky, c2: PAL.em
        }, t);
        foot('RE=JA (3.5), ED=AM (5), RD=JM (6)  =>  ΔRED ≅ ΔJAM (SSS)!', PAL.gold, 14);
        break;
      }
      case 'p2c1_p2_s6_q3_kite_bisector': {
        const y0 = T('Q3: Kite Proof (AB = AD, CB = CD) -> ΔABC ≅ ΔADC (SSS)', PAL.gold);
        const bx = BX(y0, 42); const M = makeFit([[0, 3.4], [-1.7, 0], [0, -2.1], [1.7, 0]], bx.x, bx.y, bx.w, bx.h, 30);
        const A = M([0, 3.4]), B = M([-1.7, 0]), C = M([0, -2.1]), D = M([1.7, 0]);
        prism(ctx, [A, B, C], PAL.sky, ez(seg(t, 0.3, 2.0)), 14);
        prism(ctx, [A, D, C], PAL.em, ez(seg(t, 1.5, 3.2)), 14);
        lineP(ctx, A, C, 1, PAL.gold, 3, [6, 5]);
        tick(ctx, A, B, 1); tick(ctx, A, D, 1); tick(ctx, B, C, 2); tick(ctx, D, C, 2);
        angArc(ctx, A, B, C, 24, PAL.pink); angArc(ctx, A, C, D, 24, PAL.pink);
        [A, B, C, D].forEach(P => dot(ctx, P, PAL.wh, 5));
        txt(ctx, 'A', A[0], A[1] - 18, PAL.wh, 15); txt(ctx, 'B', B[0] - 18, B[1], PAL.wh, 15);
        txt(ctx, 'C', C[0], C[1] + 18, PAL.wh, 15); txt(ctx, 'D', D[0] + 18, D[1], PAL.wh, 15);
        foot('By CPCT: ∠BAC = ∠DAC & ∠BCA = ∠DCA -> AC bisects BOTH!', PAL.em, 14);
        break;
      }
      case 'p2c1_p2_s7_q4_arrowhead_trap': {
        const y0 = T('Q4: Arrowhead Trap — ΔDFE ≅ ΔDGE (NOT ΔGED!)', PAL.red);
        const bx = BX(y0, 42); const M = makeFit([[0, 3.6], [-2.2, -1], [0, 0.5], [2.2, -1]], bx.x, bx.y, bx.w, bx.h, 30);
        const D = M([0, 3.6]), F = M([-2.2, -1]), E = M([0, 0.5]), G = M([2.2, -1]);
        prism(ctx, [D, F, E], PAL.sky, 1, 14); prism(ctx, [D, G, E], PAL.pink, 1, 14);
        tick(ctx, D, F, 1); tick(ctx, D, G, 1); tick(ctx, F, E, 2); tick(ctx, G, E, 2);
        [D, F, E, G].forEach(P => dot(ctx, P, PAL.wh, 5));
        txt(ctx, 'D', D[0], D[1] - 18, PAL.gold, 15); txt(ctx, 'F', F[0] - 16, F[1] + 10, PAL.wh, 15);
        txt(ctx, 'E', E[0], E[1] + 20, PAL.gold, 15); txt(ctx, 'G', G[0] + 16, G[1] + 10, PAL.wh, 15);
        foot('D<->D, F<->G, E<->E => ΔDFE ≅ ΔDGE (ΔGED has wrong order!)', PAL.gold, 14);
        break;
      }
      case 'p2c1_p2_s8_why_aaa_fails': {
        const y0 = T('Why AAA Fails: Same 30°-70°-80° Angles, DIFFERENT Sizes!', PAL.red);
        const bx = BX(y0, 42);
        const tri = (cx, cy, sc, col) => {
          const A = [cx, cy - 52 * sc], B = [cx - 72 * sc, cy + 36 * sc], C = [cx + 42 * sc, cy + 36 * sc];
          prism(ctx, [A, B, C], col, 1, 12);
          angArc(ctx, B, C, A, 16 * sc, PAL.gold, '30°'); angArc(ctx, C, A, B, 14 * sc, PAL.pink, '70°'); angArc(ctx, A, B, C, 14 * sc, PAL.sky, '80°');
        };
        tri(bx.x + bx.w * 0.22, bx.y + bx.h * 0.52, 0.65, PAL.sky);
        tri(bx.x + bx.w * 0.68, bx.y + bx.h * 0.50, 1.35, PAL.pink);
        txt(ctx, '≇', bx.x + bx.w * 0.41, bx.y + bx.h * 0.5, PAL.red, 30);
        foot('AAA = Similar (Same Shape), NOT Congruent (Different Sizes)!', PAL.red, 14);
        break;
      }
      case 'p2c1_p2_s9_pyq_cpct_xy': {
        const y0 = T('PYQ: ΔABC ≅ ΔPQR -> Find x & y by CPCT!', PAL.gold);
        pairTris(ctx, BX(y0, 34), [[0, 0], [5, 0], [1.4, 3.6]], [[0, 0], [5, 0], [1.4, 3.6]], {
          n1: ['B', 'C', 'A'], n2: ['Q', 'R', 'P'], s1: ['', '3y-2', ''], s2: ['', '13 cm', ''],
          a1: [[0, 1, 2, PAL.gold, '60+x']], a2: [[0, 1, 2, PAL.gold, '100°']], c1: PAL.sky, c2: PAL.pur
        }, t);
        foot('60° + x = 100° -> x = 40°   |   3y - 2 = 13 -> y = 5!', PAL.em);
        break;
      }

      // ================= PART 3 =================
      case 'p2c1_p3_s1_sas_6_5_30': {
        const y0 = T('SAS: 2 Sides (6 cm, 5 cm) & Included ∠30° -> UNIQUE!', PAL.em);
        pairTris(ctx, BX(y0, 34), [[0, 0], [6, 0], [5 * Math.cos(30 * D2R), 5 * Math.sin(30 * D2R)]],
          [[0, 0], [6, 0], [5 * Math.cos(30 * D2R), 5 * Math.sin(30 * D2R)]], {
          n1: ['A', 'B', 'C'], n2: ['X', 'Y', 'Z'], s1: ['6 cm', '', '5 cm'], s2: ['6 cm', '', '5 cm'],
          a1: [[0, 1, 2, PAL.gold, '30°']], a2: [[0, 1, 2, PAL.gold, '30°']], c1: PAL.sky, c2: PAL.em
        }, t);
        foot('Angle sandwiched between 2 equal sides -> ΔABC ≅ ΔXYZ (SAS)!', PAL.gold, 14);
        break;
      }
      case 'p2c1_p3_s2_ssa_fails_r_s': {
        const y0 = T('Why SSA Fails: 4 cm Arc Cuts 30° Ray at TWO Points R & S!', PAL.red);
        const bx = BX(y0, 42);
        // PQ = 6, ray at 30 deg, circle at Q radius 4 -> cuts ray at d = 6*cos30 +/- sqrt(16 - 9) = 5.196 +/- 2.646 = 2.55 and 7.84
        const PQ = 6, r = 4, d1 = 6 * Math.cos(30 * D2R) - Math.sqrt(7), d2 = 6 * Math.cos(30 * D2R) + Math.sqrt(7);
        const P = [0, 0], Q = [PQ, 0], R = [d1 * Math.cos(30 * D2R), d1 * Math.sin(30 * D2R)], S = [d2 * Math.cos(30 * D2R), d2 * Math.sin(30 * D2R)];
        const M = makeFit([P, Q, R, S, [8.6, 5.2]], bx.x, bx.y, bx.w, bx.h, 30);
        const p = M(P), q = M(Q), rP = M(R), sP = M(S);
        lineP(ctx, p, q, 1, PAL.wh, 3.4);
        lineP(ctx, p, M([8.4, 8.4 * Math.tan(30 * D2R)]), 1, PAL.sky, 2.4, [6, 5]);
        arcAnim(ctx, q, r * M.s, -Math.PI * 0.92, -Math.PI * 0.25, ez(seg(t, 0.8, 3.2)), PAL.pink, [6, 5], true);
        prism(ctx, [p, q, sP], PAL.pur, ez(seg(t, 3.4, 4.8)), 10);
        prism(ctx, [p, q, rP], PAL.amb, ez(seg(t, 3.8, 5.2)), 14);
        angArc(ctx, p, q, sP, 26, PAL.gold, '30°');
        [p, q, rP, sP].forEach((pt, i) => dot(ctx, pt, i >= 2 ? PAL.red : PAL.wh, 5.5));
        txt(ctx, 'P', p[0] - 14, p[1] + 10, PAL.wh, 14); txt(ctx, 'Q', q[0] + 14, q[1] + 10, PAL.wh, 14);
        txt(ctx, 'R', rP[0] - 14, rP[1] - 14, PAL.gold, 15); txt(ctx, 'S', sP[0] + 12, sP[1] - 14, PAL.pink, 15);
        foot('ΔPQR ≠ ΔPQS! SSA gives 2 different triangles -> FAILS!', PAL.red, 14);
        break;
      }
      case 'p2c1_p3_s3_asa_5_50_30': {
        const y0 = T('ASA: 2 Angles (50°, 30°) & Included Side 5 cm -> UNIQUE!', PAL.sky);
        const AC = 5 * Math.sin(30 * D2R) / Math.sin(100 * D2R);
        const pts = [[0, 0], [5, 0], [AC * Math.cos(50 * D2R), AC * Math.sin(50 * D2R)]];
        pairTris(ctx, BX(y0, 34), pts, pts, {
          n1: ['B', 'C', 'A'], n2: ['Y', 'Z', 'X'], s1: ['5 cm', '', ''], s2: ['5 cm', '', ''],
          a1: [[0, 1, 2, PAL.gold, '50°'], [1, 2, 0, PAL.pink, '30°']], a2: [[0, 1, 2, PAL.gold, '50°'], [1, 2, 0, PAL.pink, '30°']],
          c1: PAL.sky, c2: PAL.em
        }, t);
        foot('Rays intersect at 1 unique vertex -> ΔABC ≅ ΔXYZ (ASA)!', PAL.em, 14);
        break;
      }
      case 'p2c1_p3_s4_bowtie_midpoint_sas': {
        const y0 = T('Midpoint Bowtie: AO=OD, BO=OC & VOA -> ΔAOB ≅ ΔDOC (SAS)', PAL.gold);
        const bx = BX(y0, 42); const M = makeFit([[-2.2, 2], [-2.8, -1.8], [2.2, -2], [2.8, 1.8]], bx.x, bx.y, bx.w, bx.h, 30);
        const O = M([0, 0]), A = M([-2.2, 2]), B = M([-2.8, -1.8]), D = M([2.2, -2]), C = M([2.8, 1.8]);
        prism(ctx, [A, O, B], PAL.sky, 1, 14); prism(ctx, [D, O, C], PAL.em, 1, 14);
        tick(ctx, A, O, 1); tick(ctx, D, O, 1); tick(ctx, B, O, 2); tick(ctx, C, O, 2);
        angArc(ctx, O, A, B, 22, PAL.gold, 'VOA'); angArc(ctx, O, D, C, 22, PAL.gold, 'VOA');
        [A, B, C, D, O].forEach(P => dot(ctx, P, PAL.wh, 5));
        txt(ctx, 'A', A[0] - 12, A[1] - 14, PAL.wh, 14); txt(ctx, 'B', B[0] - 14, B[1] + 12, PAL.wh, 14);
        txt(ctx, 'C', C[0] + 14, C[1] - 12, PAL.wh, 14); txt(ctx, 'D', D[0] + 12, D[1] + 14, PAL.wh, 14); txt(ctx, 'O', O[0], O[1] - 18, PAL.gold, 14);
        foot('ΔAOB ≅ ΔDOC (by SAS)  =>  AB = DC (by CPCT)!', PAL.em);
        break;
      }
      case 'p2c1_p3_s5_q1_7_5_47_sas': {
        const y0 = T('Q1: 7 cm, 5 cm & Included 47° -> ΔABC ≅ ΔXZY (SAS!)', PAL.pur);
        pairTris(ctx, BX(y0, 34), [[0, 0], [5, -0.8], [4.6, 5.2]], [[0, 0], [5, 0.8], [0.4, 5.2]], {
          n1: ['B', 'C', 'A'], n2: ['Y', 'Z', 'X'], s1: ['5 cm', '', '7 cm'], s2: ['5 cm', '7 cm', ''],
          a1: [[0, 1, 2, PAL.gold, '47°']], a2: [[1, 2, 0, PAL.gold, '47°']], c1: PAL.sky, c2: PAL.pur
        }, t);
        foot('B<->Z (47°), A<->X (7 cm), C<->Y (5 cm) => ΔABC ≅ ΔXZY!', PAL.gold, 14);
        break;
      }
      case 'p2c1_p3_s6_q2_parallel_bowtie_asa': {
        const y0 = T('Q2: CD || AB & AB = CD -> Alternate ∠s -> ΔAOB ≅ ΔDOC (ASA)', PAL.cyan);
        const bx = BX(y0, 42); const M = makeFit([[-2, -2.5], [2, -2.5], [-2, 2.5], [2, 2.5]], bx.x, bx.y, bx.w, bx.h, 30);
        const O = M([0, 0]), A = M([-2, -2.5]), B = M([2, -2.5]), C = M([2, 2.5]), D = M([-2, 2.5]);
        prism(ctx, [A, B, O], PAL.sky, 1, 14); prism(ctx, [D, C, O], PAL.em, 1, 14);
        tick(ctx, A, B, 1); tick(ctx, D, C, 1);
        angArc(ctx, A, B, O, 22, PAL.gold); angArc(ctx, C, D, O, 22, PAL.gold);
        angArc(ctx, B, O, A, 22, PAL.pink); angArc(ctx, D, O, C, 22, PAL.pink);
        [A, B, C, D, O].forEach(P => dot(ctx, P, PAL.wh, 5));
        txt(ctx, 'A', A[0] - 14, A[1] + 10, PAL.wh, 14); txt(ctx, 'B', B[0] + 14, B[1] + 10, PAL.wh, 14);
        txt(ctx, 'C', C[0] + 14, C[1] - 10, PAL.wh, 14); txt(ctx, 'D', D[0] - 14, D[1] - 10, PAL.wh, 14); txt(ctx, 'O', O[0] + 16, O[1], PAL.gold, 14);
        foot('Alt. Int. ∠s + AB = CD => ΔAOB ≅ ΔDOC (ASA) => OA=OD, OB=OC!', PAL.gold, 13);
        break;
      }
      case 'p2c1_p3_s7_q3_kite_asa': {
        const y0 = T('Q3: Shared Base BC + 2 Equal Angles -> ΔABC ≅ ΔDBC (ASA)', PAL.em);
        const bx = BX(y0, 42); const M = makeFit([[-3, 0], [3, 0], [0.4, 2.2], [0.4, -2.2]], bx.x, bx.y, bx.w, bx.h, 30);
        const B = M([-3, 0]), C = M([3, 0]), A = M([0.4, 2.2]), D = M([0.4, -2.2]);
        prism(ctx, [A, B, C], PAL.sky, 1, 14); prism(ctx, [D, B, C], PAL.em, 1, 14);
        angArc(ctx, B, C, A, 28, PAL.gold); angArc(ctx, B, D, C, 28, PAL.gold);
        angArc(ctx, C, A, B, 28, PAL.pink); angArc(ctx, C, B, D, 28, PAL.pink);
        [A, B, C, D].forEach(P => dot(ctx, P, PAL.wh, 5));
        txt(ctx, 'A', A[0], A[1] - 18, PAL.wh, 14); txt(ctx, 'D', D[0], D[1] + 18, PAL.wh, 14);
        txt(ctx, 'B', B[0] - 16, B[1], PAL.wh, 14); txt(ctx, 'C', C[0] + 16, C[1], PAL.wh, 14);
        foot('ΔABC ≅ ΔDBC (ASA)  =>  ∠BAC = ∠BDC (by CPCT)!', PAL.gold);
        break;
      }
      case 'p2c1_p3_s8_q4_overlapping_asa': {
        const y0 = T('Q4: Overlapping Triangles -> Angle Addition + ASA!', PAL.pink);
        const bx = BX(y0, 42); const M = makeFit([[-2.4, 0], [2.4, 0], [-3.0, 2.8], [3.0, 2.8]], bx.x, bx.y, bx.w, bx.h, 30);
        const B = M([-2.4, 0]), C = M([2.4, 0]), A = M([-3.0, 2.8]), D = M([3.0, 2.8]);
        prism(ctx, [A, B, C], PAL.sky, 0.9, 12); prism(ctx, [D, C, B], PAL.pink, 0.9, 12);
        angArc(ctx, B, D, A, 24, PAL.gold); angArc(ctx, C, D, A, 24, PAL.gold);
        angArc(ctx, B, C, D, 32, PAL.em); angArc(ctx, C, A, B, 32, PAL.em);
        [A, B, C, D].forEach(P => dot(ctx, P, PAL.wh, 5));
        txt(ctx, 'A', A[0] - 12, A[1] - 14, PAL.wh, 14); txt(ctx, 'D', D[0] + 12, D[1] - 14, PAL.wh, 14);
        txt(ctx, 'B', B[0] - 14, B[1] + 14, PAL.wh, 14); txt(ctx, 'C', C[0] + 14, C[1] + 14, PAL.wh, 14);
        foot('Full ∠ABC = Full ∠DCB + BC Common => ΔABC ≅ ΔDCB (ASA)!', PAL.gold, 13);
        break;
      }

      // ================= PART 4 =================
      case 'p2c1_p4_s1_aas_fig1_2': {
        const y0 = T('Fig. 1.2 AAS: 35° & 75° -> 3rd ∠ = 70° -> ASA Holds!', PAL.sky);
        const pts = [[0, 0], [4, 0], [2.1, 5.2]];
        pairTris(ctx, BX(y0, 34), pts, pts, {
          n1: ['B', 'C', 'A'], n2: ['Y', 'Z', 'X'], s1: ['4 cm', '', ''], s2: ['4 cm', '', ''],
          a1: [[2, 0, 1, PAL.sky, '35°'], [1, 2, 0, PAL.pink, '75°'], [0, 1, 2, PAL.gold, '70°']],
          a2: [[2, 0, 1, PAL.sky, '35°'], [1, 2, 0, PAL.pink, '75°'], [0, 1, 2, PAL.gold, '70°']], c1: PAL.sky, c2: PAL.em
        }, t);
        foot('Angle Sum 180° unlocks 70° -> ΔABC ≅ ΔXYZ (AAS / ASA)!', PAL.em, 14);
        break;
      }
      case 'p2c1_p4_s2_rhs_4_5_90': {
        const y0 = T('RHS: 90° + Hypotenuse 5 cm + Base 4 cm -> UNIQUE Twin!', PAL.gold);
        const bx = BX(y0, 44); const M = makeFit([[-0.4, -3.5], [4.6, 0], [-0.4, 3.5], [4.6, 3.5]], bx.x, bx.y, bx.w, bx.h, 30);
        const Q = M([0, 0]), R = M([4, 0]), P = M([0, 3]), P2 = M([0, -3]);
        lineP(ctx, M([0, -3.3]), M([0, 3.3]), 1, PAL.gr, 2, [6, 5]);
        arcAnim(ctx, R, 5 * M.s, Math.PI * 0.72, Math.PI * 1.28, ez(seg(t, 0.6, 3.0)), PAL.pink, [6, 5], true);
        prism(ctx, [Q, R, P], PAL.em, ez(seg(t, 3.0, 4.4)), 14);
        prism(ctx, [Q, R, P2], PAL.sky, ez(seg(t, 3.6, 5.0)), 12);
        rightMark(ctx, Q, R, P, 14, PAL.gold);
        [Q, R, P, P2].forEach(pt => dot(ctx, pt, PAL.wh, 5));
        txt(ctx, 'Q', Q[0] - 16, Q[1], PAL.wh, 14); txt(ctx, 'R', R[0] + 16, R[1], PAL.wh, 14);
        txt(ctx, 'P', P[0] - 16, P[1] - 10, PAL.gold, 14); txt(ctx, "P'", P2[0] - 16, P2[1] + 10, PAL.sky, 14);
        hand(ctx, '4 cm', (Q[0] + R[0]) / 2, Q[1] + 16, PAL.wh, 13);
        hand(ctx, 'Hyp = 5 cm', (R[0] + P[0]) / 2 + 46, (R[1] + P[1]) / 2 - 18, PAL.gold, 13);
        foot('Upper ΔPQR & lower mirror ΔP\'QR are congruent -> RHS!', PAL.em, 14);
        break;
      }
      case 'p2c1_p4_s3_5valid_vs_2invalid': {
        const y0 = T('Master Scorecard: 5 Guaranteed Rules vs 2 Fake Traps!', PAL.gold);
        const bx = BX(y0, 36);
        // Top row: 5 mini 3D glowing crystal triangles for SSS, SAS, ASA, AAS, RHS (zero card boxes!)
        const valid = [
          ['SSS', '3 Sides', PAL.em], ['SAS', 'Incl. ∠', PAL.sky], ['ASA', 'Incl. Side', PAL.cyan],
          ['AAS', '2∠ + Side', PAL.pur], ['RHS', '90°+Hyp', PAL.gold]
        ];
        valid.forEach((v, i) => {
          const cx = bx.x + bx.w * (0.12 + i * 0.19), cy = bx.y + 72;
          const a = ez(seg(t, 0.2 + i * 0.35, 0.9 + i * 0.35));
          prism(ctx, [[cx - 28, cy + 22], [cx + 28, cy + 22], [cx - 4, cy - 26]], v[2], a, 9);
          txt(ctx, '✓ ' + v[0], cx, cy + 42, v[2], 14);
          hand(ctx, v[1], cx, cy + 60, PAL.gr, 12);
        });
        // Bottom row: 2 crimson traps (AAA = small vs big, SSA = 2 ambiguous shapes)
        const y2 = bx.y + 210;
        const xA = bx.x + bx.w * 0.27, xS = bx.x + bx.w * 0.73;
        prism(ctx, [[xA - 52, y2 + 18], [xA - 18, y2 + 18], [xA - 36, y2 - 12]], PAL.red, 1, 7);
        prism(ctx, [[xA + 2, y2 + 24], [xA + 58, y2 + 24], [xA + 28, y2 - 26]], PAL.red, 1, 9);
        txt(ctx, '✗ AAA (Different Sizes!)', xA, y2 + 46, PAL.red, 14);
        prism(ctx, [[xS - 54, y2 + 22], [xS + 16, y2 + 22], [xS - 12, y2 - 22]], PAL.red, 0.85, 8);
        prism(ctx, [[xS - 54, y2 + 22], [xS + 16, y2 + 22], [xS + 44, y2 - 24]], PAL.pink, 0.75, 8);
        txt(ctx, '✗ SSA (2 Different Δs!)', xS, y2 + 46, PAL.red, 14);
        foot('YES = {SSS, SAS, ASA, AAS, RHS}  |  NO = {AAA, SSA}!', PAL.gold, 14);
        break;
      }
      case 'p2c1_p4_s4_isosceles_rhs_proof': {
        const y0 = T('1.3 Isosceles Proof: Altitude AD -> ΔADB ≅ ΔADC (RHS!)', PAL.em);
        const bx = BX(y0, 40); const M = makeFit([[-2.6, 0], [2.6, 0], [0, 3.6]], bx.x, bx.y, bx.w, bx.h, 30);
        const B = M([-2.6, 0]), C = M([2.6, 0]), A = M([0, 3.6]), D = M([0, 0]);
        prism(ctx, [A, B, D], PAL.sky, ez(seg(t, 0.3, 2.0)), 14);
        prism(ctx, [A, D, C], PAL.em, ez(seg(t, 1.4, 3.0)), 14);
        lineP(ctx, A, D, 1, PAL.gold, 3, [6, 5]); rightMark(ctx, D, C, A, 13, PAL.gold);
        tick(ctx, A, B, 1); tick(ctx, A, C, 1);
        angArc(ctx, A, B, C, 24, PAL.gold, ''); angArc(ctx, B, C, A, 24, PAL.pink, '50°'); angArc(ctx, C, A, B, 24, PAL.pink, '50°');
        hand(ctx, '∠A = 80°', A[0] + 54, A[1] - 12, PAL.gold, 14);
        [A, B, C, D].forEach(P => dot(ctx, P, PAL.wh, 5));
        txt(ctx, 'A', A[0], A[1] - 18, PAL.wh, 15); txt(ctx, 'B', B[0] - 16, B[1] + 10, PAL.wh, 15);
        txt(ctx, 'C', C[0] + 16, C[1] + 10, PAL.wh, 15); txt(ctx, 'D', D[0], D[1] + 18, PAL.gold, 14);
        foot('By CPCT: ∠B = ∠C = (180° - 80°)/2 = 50°!', PAL.gold);
        break;
      }
      case 'p2c1_p4_s5_equilateral_60_proof': {
        const y0 = T('Equilateral Proof: All 3 Sides Equal -> 60° = 60° = 60°!', PAL.gold);
        const bx = BX(y0, 40); const M = makeFit([[-2, 0], [2, 0], [0, 3.464]], bx.x, bx.y, bx.w, bx.h, 34);
        const B = M([-2, 0]), C = M([2, 0]), A = M([0, 3.464]);
        prism(ctx, [A, B, C], PAL.gold, ez(seg(t, 0.3, 2.0)), 18);
        tick(ctx, A, B, 1); tick(ctx, B, C, 1); tick(ctx, C, A, 1);
        angArc(ctx, A, B, C, 26, PAL.sky, '60°'); angArc(ctx, B, C, A, 26, PAL.em, '60°'); angArc(ctx, C, A, B, 26, PAL.pink, '60°');
        [A, B, C].forEach(P => dot(ctx, P, PAL.wh, 5.5));
        txt(ctx, 'A', A[0], A[1] - 18, PAL.wh, 15); txt(ctx, 'B', B[0] - 16, B[1] + 10, PAL.wh, 15); txt(ctx, 'C', C[0] + 16, C[1] + 10, PAL.wh, 15);
        foot('∠A = ∠B = ∠C = x  =>  3x = 180°  =>  x = 60°!', PAL.em);
        break;
      }
      case 'p2c1_p4_s6_real_life_truss_pyramid': {
        const y0 = T('Real Life: 3D Louvre Pyramid & Howrah Bridge Steel Truss!', PAL.cyan);
        const bx = BX(y0, 40);
        // Top: 3D Glass Pyramid
        const px = bx.x + bx.w / 2, py = bx.y + 32;
        prism(ctx, [[px, py], [px - 88, py + 95], [px + 12, py + 115]], PAL.gold, 1, 8);
        prism(ctx, [[px, py], [px + 12, py + 115], [px + 96, py + 86]], PAL.amb, 1, 8);
        txt(ctx, 'Louvre / Giza Pyramid (4 Congruent Faces)', px, py + 132, PAL.gold, 13);
        // Bottom: Steel Bridge Truss (5 congruent triangles!)
        const ty = bx.y + 245, x0 = bx.x + 48, step = (bx.w - 96) / 5;
        for (let i = 0; i < 5; i++) {
          const p1 = [x0 + i * step, ty], p2 = [x0 + (i + 1) * step, ty], p3 = [x0 + (i + 0.5) * step, ty - 58];
          prism(ctx, [p1, p2, p3], i % 2 ? PAL.sky : PAL.cyan, 1, 6);
        }
        txt(ctx, 'Howrah Bridge Steel Truss (Rigid SSS Triangles)', px, ty + 20, PAL.sky, 13);
        foot('SSS Congruence = Unbreakable Structural Strength!', PAL.em);
        break;
      }
      case 'p2c1_p4_s7_trap_sas_vs_rhs': {
        const y0 = T('EXAM TRAP: 2 Legs + 90° = SAS (NOT RHS!)', PAL.red);
        pairTris(ctx, BX(y0, 34), [[0, 0], [4, 0], [0, 3]], [[0, 0], [4, 0], [0, 3]], {
          n1: ['B', 'C', 'A'], n2: ['E', 'F', 'D'], s1: ['4 cm', '?', '3 cm'], s2: ['4 cm', '?', '3 cm'],
          r1: 0, r2: 0, c1: PAL.sky, c2: PAL.amb
        }, t);
        foot('Hypotenuse NOT given -> Rule is SAS, NOT RHS!', PAL.red);
        break;
      }

      // ================= PART 5 =================
      case 'p2c1_p5_s1_q1_air_fly': {
        const y0 = T('Q1: ΔAIR ≅ ΔFLY — 3 Vertices, 3 Sides, 3 Angles!', PAL.sky);
        pairTris(ctx, BX(y0, 34), [[0, 0], [5, 0], [1.6, 3.8]], [[0, 0], [5, 0], [1.6, 3.8]], {
          n1: ['I', 'R', 'A'], n2: ['L', 'Y', 'F'], t1: [[2, 0, 1], [0, 1, 2], [2, 1, 3]], t2: [[2, 0, 1], [0, 1, 2], [2, 1, 3]],
          c1: PAL.sky, c2: PAL.em
        }, t);
        foot('A<->F, I<->L, R<->Y  |  AI=FL, IR=LY, AR=FY!', PAL.gold);
        break;
      }
      case 'p2c1_p5_s2_q2a_sss': {
        const y0 = T('Q2(a): AB=DE, BC=EF, CA=DF -> ΔABC ≅ ΔDEF (SSS)', PAL.em);
        pairTris(ctx, BX(y0, 34), [[0, 0], [5, 0], [1.8, 3.6]], [[0, 0], [5, 0], [1.8, 3.6]], {
          n1: ['B', 'C', 'A'], n2: ['E', 'F', 'D'], t1: [[2, 0, 1], [0, 1, 2], [2, 1, 3]], t2: [[2, 0, 1], [0, 1, 2], [2, 1, 3]],
          c1: PAL.sky, c2: PAL.em
        }, t);
        foot('All 3 corresponding sides equal -> SSS!', PAL.em);
        break;
      }
      case 'p2c1_p5_s3_q2b_sas': {
        const y0 = T('Q2(b): AB=EF, ∠A=∠E, AC=ED -> ΔABC ≅ ΔEFD (SAS)', PAL.pur);
        pairTris(ctx, BX(y0, 34), [[0, 0], [5, 0], [2.2, 3.8]], [[0, 0], [5, 0], [2.2, 3.8]], {
          n1: ['A', 'B', 'C'], n2: ['E', 'F', 'D'], t1: [[0, 1, 1], [0, 2, 2]], t2: [[0, 1, 1], [0, 2, 2]],
          a1: [[0, 1, 2, PAL.gold, '∠A']], a2: [[0, 1, 2, PAL.gold, '∠E']], c1: PAL.sky, c2: PAL.pur
        }, t);
        foot('Watch order: ΔABC ≅ ΔEFD (by SAS)!', PAL.gold);
        break;
      }
      case 'p2c1_p5_s4_q2c_rhs': {
        const y0 = T('Q2(c): ∠B=∠D=90°, Hyp AC=FE, AB=DF -> ΔABC ≅ ΔFDE (RHS)', PAL.gold);
        pairTris(ctx, BX(y0, 34), [[0, 0], [4, 0], [0, 3]], [[0, 0], [4, 0], [0, 3]], {
          n1: ['B', 'C', 'A'], n2: ['D', 'E', 'F'], t1: [[2, 0, 1], [2, 1, 2]], t2: [[2, 0, 1], [2, 1, 2]],
          r1: 0, r2: 0, c1: PAL.sky, c2: PAL.gold
        }, t);
        foot('Right Angle + Hypotenuse + Side -> ΔABC ≅ ΔFDE (RHS)!', PAL.em, 14);
        break;
      }
      case 'p2c1_p5_s5_q2d_aas': {
        const y0 = T('Q2(d): ∠A=∠D, ∠B=∠E, AC=DF -> ΔABC ≅ ΔDEF (AAS)', PAL.cyan);
        pairTris(ctx, BX(y0, 34), [[0, 0], [5, 0], [2.0, 3.8]], [[0, 0], [5, 0], [2.0, 3.8]], {
          n1: ['A', 'B', 'C'], n2: ['D', 'E', 'F'], t1: [[0, 2, 1]], t2: [[0, 2, 1]],
          a1: [[0, 1, 2, PAL.gold, '∠A'], [1, 2, 0, PAL.pink, '∠B']], a2: [[0, 1, 2, PAL.gold, '∠D'], [1, 2, 0, PAL.pink, '∠E']],
          c1: PAL.sky, c2: PAL.cyan
        }, t);
        foot('2 Angles + Corresponding Non-Included Side -> ΔABC ≅ ΔDEF (AAS)!', PAL.gold, 13);
        break;
      }
      case 'p2c1_p5_s6_q2e_ssa_trap': {
        const y0 = T('Q2(e): AB=DF, AC=DE, Non-Included ∠B=∠F -> SSA TRAP!', PAL.red);
        pairTris(ctx, BX(y0, 34), [[0, 0], [5, 0], [2.4, 3.6]], [[0, 0], [5, 0], [3.8, 3.6]], {
          n1: ['B', 'C', 'A'], n2: ['F', 'E', 'D'], t1: [[0, 2, 1], [1, 2, 2]], t2: [[0, 2, 1], [1, 2, 2]],
          a1: [[0, 1, 2, PAL.red, '∠B']], a2: [[0, 1, 2, PAL.red, '∠F']], sym: '≇', symCol: PAL.red, c1: PAL.sky, c2: PAL.red
        }, t);
        foot('SSA (Non-Included Angle) -> NOT Guaranteed Congruent!', PAL.red);
        break;
      }
      case 'p2c1_p5_s7_q3_prove_parallel': {
        const y0 = T('Q3: OA=OD, OB=OC -> ΔAOB ≅ ΔDOC (SAS) -> AB || CD!', PAL.em);
        const bx = BX(y0, 42); const M = makeFit([[-2.2, 2], [-2.8, -1.8], [2.2, -2], [2.8, 1.8]], bx.x, bx.y, bx.w, bx.h, 30);
        const O = M([0, 0]), A = M([-2.2, 2]), B = M([-2.8, -1.8]), D = M([2.2, -2]), C = M([2.8, 1.8]);
        prism(ctx, [A, O, B], PAL.sky, 1, 14); prism(ctx, [D, O, C], PAL.em, 1, 14);
        tick(ctx, A, O, 1); tick(ctx, D, O, 1); tick(ctx, B, O, 2); tick(ctx, C, O, 2);
        angArc(ctx, A, B, O, 22, PAL.gold, 'Z'); angArc(ctx, D, C, O, 22, PAL.gold, 'Z');
        [A, B, C, D, O].forEach(P => dot(ctx, P, PAL.wh, 5));
        txt(ctx, 'A', A[0] - 12, A[1] - 14, PAL.wh, 14); txt(ctx, 'B', B[0] - 14, B[1] + 12, PAL.wh, 14);
        txt(ctx, 'C', C[0] + 14, C[1] - 12, PAL.wh, 14); txt(ctx, 'D', D[0] + 12, D[1] + 14, PAL.wh, 14); txt(ctx, 'O', O[0], O[1] - 18, PAL.gold, 14);
        foot('Equal Alternate Interior ∠s (∠OAB = ∠ODC) => AB || CD!', PAL.gold, 14);
        break;
      }

      // ================= PART 6 =================
      case 'p2c1_p6_s1_q4_square_2ways': {
        const y0 = T('Q4 (Part 1): Square ABCD -> ΔABC ≅ ΔADC AND ΔCDA!', PAL.sky);
        const bx = BX(y0, 42); const sz = 185, x = bx.x + (bx.w - sz) / 2, y = bx.y + 38;
        const A = [x, y], B = [x + sz, y], C = [x + sz, y + sz], D = [x, y + sz];
        prism(ctx, [A, B, C], PAL.sky, 1, 14); prism(ctx, [A, D, C], PAL.em, 1, 14);
        tick(ctx, A, B, 1); tick(ctx, B, C, 1); tick(ctx, C, D, 1); tick(ctx, D, A, 1);
        rightMark(ctx, B, A, C, 14, PAL.gold); rightMark(ctx, D, C, A, 14, PAL.gold);
        [A, B, C, D].forEach(P => dot(ctx, P, PAL.wh, 5));
        txt(ctx, 'A', A[0] - 14, A[1] - 10, PAL.gold, 15); txt(ctx, 'B', B[0] + 14, B[1] - 10, PAL.wh, 15);
        txt(ctx, 'C', C[0] + 14, C[1] + 12, PAL.gold, 15); txt(ctx, 'D', D[0] - 14, D[1] + 12, PAL.wh, 15);
        foot('Both Flip (ΔADC) & 180° Rotate (ΔCDA) Fit 100%!', PAL.gold);
        break;
      }
      case 'p2c1_p6_s2_q4_2ways_6ways': {
        const y0 = T('Q4 (Part 2): Isosceles = 2 Ways | Equilateral = 6 Ways!', PAL.gold);
        pairTris(ctx, BX(y0, 34), [[0, 0], [4, 0], [2, 3.6]], [[0, 0], [4, 0], [2, 3.464]], {
          n1: ['B', 'C', 'A'], n2: ['Q', 'R', 'P'], s1: ['6', '5', '5'], s2: ['4', '4', '4'],
          t1: [[0, 2, 1], [1, 2, 1]], t2: [[0, 1, 1], [1, 2, 1], [2, 0, 1]], sym: '|', c1: PAL.sky, c2: PAL.gold
        }, t);
        foot('Isosceles = 2 Ways (Swap Base)  |  Equilateral = 6 Ways (3!)', PAL.em, 14);
        break;
      }
      case 'p2c1_p6_s3_q5_circle_120': {
        const y0 = T('Q5: Circle Centre A (120°) -> Radii AB = AC -> 30°, 30°!', PAL.pink);
        const bx = BX(y0, 40); const A = [bx.x + bx.w / 2, bx.y + bx.h * 0.46], r = 100;
        arcAnim(ctx, A, r, 0, Math.PI * 2, ez(seg(t, 0.2, 2.0)), PAL.sky, [7, 5], false);
        const B = [A[0] + Math.cos(150 * D2R) * r, A[1] + Math.sin(150 * D2R) * r];
        const C = [A[0] + Math.cos(30 * D2R) * r, A[1] + Math.sin(30 * D2R) * r];
        prism(ctx, [A, B, C], PAL.pink, ez(seg(t, 1.5, 3.2)), 14);
        tick(ctx, A, B, 1); tick(ctx, A, C, 1);
        angArc(ctx, A, C, B, 26, PAL.gold, '120°'); angArc(ctx, B, C, A, 24, PAL.em, '30°'); angArc(ctx, C, A, B, 24, PAL.em, '30°');
        [A, B, C].forEach(P => dot(ctx, P, PAL.wh, 5.5));
        txt(ctx, 'A', A[0], A[1] - 18, PAL.gold, 15); txt(ctx, 'B', B[0] - 16, B[1] + 10, PAL.wh, 15); txt(ctx, 'C', C[0] + 16, C[1] + 10, PAL.wh, 15);
        foot('AB = AC (Radii)  =>  ∠B = ∠C = (180° - 120°)/2 = 30°!', PAL.gold);
        break;
      }
      case 'p2c1_p6_s4_q6_grid_part1': {
        const y0 = T('Q6 (Part 1): Top & Left Congruent Triangles (45°, 102°, 56°)', PAL.sky);
        const bx = BX(y0, 40);
        // 3 separate clear 3D crystal triangles from the Top & Left half of p.21 Q6
        const c1 = [bx.x + bx.w * 0.24, bx.y + 82];
        prism(ctx, [[c1[0] - 52, c1[1] - 42], [c1[0] + 52, c1[1] - 42], [c1[0] - 52, c1[1] + 56]], PAL.sky, 1, 10);
        rightMark(ctx, [c1[0] - 52, c1[1] - 42], [c1[0] + 52, c1[1] - 42], [c1[0] - 52, c1[1] + 56], 12, PAL.gold);
        txt(ctx, '45°', c1[0] + 14, c1[1] - 24, PAL.gold, 13); txt(ctx, '45°', c1[0] - 32, c1[1] + 24, PAL.gold, 13);
        txt(ctx, 'Corner ΔCUR', c1[0], c1[1] + 72, PAL.sky, 12);

        const c2 = [bx.x + bx.w * 0.74, bx.y + 82];
        prism(ctx, [[c2[0] - 54, c2[1] - 42], [c2[0] + 54, c2[1] - 42], [c2[0], c2[1] + 56]], PAL.em, 1, 10);
        txt(ctx, '68°', c2[0], c2[1] + 26, PAL.wh, 13); txt(ctx, '56°', c2[0] - 30, c2[1] - 24, PAL.gold, 13); txt(ctx, '56°', c2[0] + 30, c2[1] - 24, PAL.gold, 13);
        txt(ctx, 'Top V-Isosceles', c2[0], c2[1] + 72, PAL.em, 12);

        const c3 = [bx.x + bx.w * 0.50, bx.y + 225];
        prism(ctx, [[c3[0] - 96, c3[1] + 24], [c3[0], c3[1] - 36], [c3[0] + 96, c3[1] + 24]], PAL.pur, 1, 10);
        txt(ctx, '102°', c3[0], c3[1] - 10, PAL.gold, 14);
        txt(ctx, '34°', c3[0] - 58, c3[1] + 12, PAL.wh, 13); txt(ctx, '44°', c3[0] + 58, c3[1] + 12, PAL.wh, 13);
        txt(ctx, 'Left Twin Δs (34° + 44° + 102° = 180°)', c3[0], c3[1] + 44, PAL.pur, 12);
        foot('Single-tick twins -> 45°-45°-90°, 68°-56°-56°, 34°-44°-102°!', PAL.em, 14);
        break;
      }
      case 'p2c1_p6_s5_q6_grid_part2': {
        const y0 = T('Q6 (Part 2): Right & Bottom Triangles (44°, 94°, 30°-60°-90°)', PAL.amb);
        const bx = BX(y0, 40);
        // Top: Centre 90-46-44 & Adjacent 56-30-94
        const c1 = [bx.x + bx.w * 0.27, bx.y + 88];
        prism(ctx, [[c1[0] - 58, c1[1] + 36], [c1[0] + 58, c1[1] + 36], [c1[0] - 58, c1[1] - 46]], PAL.pink, 1, 10);
        rightMark(ctx, [c1[0] - 58, c1[1] + 36], [c1[0] + 58, c1[1] + 36], [c1[0] - 58, c1[1] - 46], 12, PAL.gold);
        txt(ctx, '46°', c1[0] - 36, c1[1] - 12, PAL.wh, 13); txt(ctx, '44°', c1[0] + 24, c1[1] + 20, PAL.gold, 13);
        txt(ctx, 'Centre Right Δ', c1[0], c1[1] + 56, PAL.pink, 12);

        const c2 = [bx.x + bx.w * 0.74, bx.y + 88];
        prism(ctx, [[c2[0] - 64, c2[1] + 36], [c2[0] + 64, c2[1] + 36], [c2[0] - 10, c2[1] - 42]], PAL.amb, 1, 10);
        txt(ctx, '94°', c2[0] - 8, c2[1] - 14, PAL.gold, 14);
        txt(ctx, '56°', c2[0] - 38, c2[1] + 22, PAL.wh, 12); txt(ctx, '30°', c2[0] + 34, c2[1] + 22, PAL.wh, 12);
        txt(ctx, 'Adjacent (56°+30°+94°)', c2[0], c2[1] + 56, PAL.amb, 12);

        // Bottom: Twin 30-60-90 congruent triangles sharing perpendicular at L!
        const c3 = [bx.x + bx.w * 0.50, bx.y + 224];
        prism(ctx, [[c3[0] - 92, c3[1] + 28], [c3[0], c3[1] + 28], [c3[0], c3[1] - 44]], PAL.em, 1, 10);
        prism(ctx, [[c3[0], c3[1] + 28], [c3[0] + 92, c3[1] + 28], [c3[0], c3[1] - 44]], PAL.gold, 1, 10);
        rightMark(ctx, [c3[0], c3[1] + 28], [c3[0] + 92, c3[1] + 28], [c3[0], c3[1] - 44], 12, PAL.wh);
        txt(ctx, '30°', c3[0] - 58, c3[1] + 14, PAL.wh, 12); txt(ctx, '30°', c3[0] + 58, c3[1] + 14, PAL.wh, 12);
        txt(ctx, 'L', c3[0], c3[1] + 44, PAL.gold, 14);
        foot('Triple-tick legs KL = LB + 90° at L => Congruent Twins (SAS)!', PAL.gold, 14);
        break;
      }
      case 'p2c1_p6_s6_master_summary': {
        const y0 = T('Chapter 1 Geometric Twins — Master Visual Mindmap', PAL.gold);
        const bx = BX(y0, 34);
        const cx = bx.x + bx.w / 2, cy = bx.y + bx.h * 0.48;
        // Central Twin 3D Crystal Prisms with ≅ symbol (zero card boxes!)
        prism(ctx, [[cx - 66, cy + 28], [cx - 12, cy + 28], [cx - 42, cy - 28]], PAL.sky, 1, 12);
        prism(ctx, [[cx + 12, cy + 28], [cx + 66, cy + 28], [cx + 36, cy - 28]], PAL.em, 1, 12);
        txt(ctx, '≅', cx, cy + 4, PAL.gold, 26);
        const spokes = [
          [-155, -108, '1. Slide / Rotate / Flip', PAL.sky],
          [155, -108, '2. SSS • SAS • ASA', PAL.em],
          [175, 2, '3. AAS • RHS (90°)', PAL.gold],
          [-175, 2, '4. Traps: ✗ AAA & ✗ SSA', PAL.red],
          [-145, 118, '5. Isosceles Base ∠s =', PAL.amb],
          [145, 118, '6. Equilateral = 60°!', PAL.pur],
        ];
        spokes.forEach(([dx, dy, label, col], i) => {
          const p = ez(seg(t, 0.25 + i * 0.35, 0.9 + i * 0.35));
          const sx1 = cx + dx * 0.38, sy1 = cy + dy * 0.38;
          const sx2 = cx + dx * 0.62, sy2 = cy + dy * 0.68;
          lineP(ctx, [sx1, sy1], [sx2, sy2], p, col, 2.2, [5, 4]);
          dot(ctx, [sx2, sy2], col, 4);
          ctx.save(); ctx.globalAlpha = p;
          const ly = dy === 2 ? cy + dy + 22 : cy + dy;
          hand(ctx, label, cx + dx, ly, col, 13);
          ctx.restore();
        });
        foot('Master these 6 pillars -> 100% Marks in Geometric Twins!', PAL.gold);
        break;
      }
      case 'p2c1_p6_s7_puzzle_6_congruent': {
        const y0 = T('Puzzle Time: 6 Congruent L-Tetrominoes (4 Squares Each)!', PAL.gold);
        const bx = BX(y0, 38); const cs = 46, sz = cs * 5, ox = bx.x + (bx.w - sz) / 2, oy = bx.y + 24;
        // 100% verified 6 congruent L-tetromino tiling around centre green square (-1):
        const grid = [
          [1, 1, 1, 2, 2],
          [3, 3, 1, 4, 2],
          [5, 3, 0, 4, 2],
          [5, 3, 4, 4, 6],
          [5, 5, 6, 6, 6]
        ];
        const cols = ['#16a34a', PAL.sky, PAL.amb, PAL.pink, PAL.pur, PAL.cyan, PAL.or];
        const p = ez(seg(t, 0.3, 4.2));
        box3D(ctx, ox, oy, sz, sz, PAL.wh, 1, 14);
        for (let r = 0; r < 5; r++) for (let c = 0; c < 5; c++) {
          const id = grid[r][c];
          const show = id === 0 ? 1 : Math.max(0, Math.min(1, p * 6 - (id - 1)));
          const xx = ox + c * cs, yy = oy + r * cs;
          ctx.fillStyle = id === 0 ? '#16a34a' : hexA(cols[id], 0.55 * show);
          ctx.fillRect(xx + 1, yy + 1, cs - 2, cs - 2);
          ctx.strokeStyle = 'rgba(248,250,252,0.35)'; ctx.lineWidth = 1; ctx.strokeRect(xx, yy, cs, cs);
          if (show > 0.5 && id > 0) txt(ctx, String(id), xx + cs / 2, yy + cs / 2, '#ffffff', 14);
        }
        // Bold boundaries between different pieces
        ctx.save(); ctx.strokeStyle = '#ffffff'; ctx.lineWidth = 3;
        for (let r = 0; r < 5; r++) for (let c = 0; c < 5; c++) {
          if (c < 4 && grid[r][c] !== grid[r][c + 1]) { ctx.beginPath(); ctx.moveTo(ox + (c + 1) * cs, oy + r * cs); ctx.lineTo(ox + (c + 1) * cs, oy + (r + 1) * cs); ctx.stroke(); }
          if (r < 4 && grid[r][c] !== grid[r + 1][c]) { ctx.beginPath(); ctx.moveTo(ox + c * cs, oy + (r + 1) * cs); ctx.lineTo(ox + (c + 1) * cs, oy + (r + 1) * cs); ctx.stroke(); }
        }
        ctx.restore();
        foot('6 Identical L-Shapes (1..6) = 24 White Squares, 0 Gaps!', PAL.em);
        break;
      }
      default: {
        const y0 = T('Geometric Twins', PAL.sky);
        box3D(ctx, rx + 80, y0 + 40, rw - 160, rh - 140, PAL.sky, 1, 14);
        break;
      }
    }
  }
"""
