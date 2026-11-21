# Class 7 Maths Ch 7: A Tale of Three Intersecting Lines — 3D Kid-Friendly Animated Diagram Engine
# Manim-style live geometry on Canvas2D: animated compass + circles, 3D extruded prisms, hinged 3D sticks,
# protractors, sliding set-square, live paper folding, unfolding 3D spider box.
# Every case draws strictly inside (rx, ry, rw, rh) and uses BOARD_LAYOUT.drawDiagramTitle.

DIAGRAM_JS = r"""
  const D2R = Math.PI / 180;
  const PAL = { sky: '#38bdf8', em: '#34d399', amb: '#fbbf24', pur: '#a855f7', pink: '#f472b6', red: '#fb7185',
                wh: '#f8fafc', gr: '#94a3b8', lime: '#a3e635', or: '#fb923c', gold: '#fde047' };

  function L(a, b, p) { return a + (b - a) * p; }
  function seg(t, a, b) { return Math.max(0, Math.min(1, (t - a) / (b - a))); }
  function ez(p) { p = Math.max(0, Math.min(1, p)); return 1 - Math.pow(1 - p, 3); }
  function fmt(n) { return Number.isInteger(n) ? String(n) : (Math.round(n * 10) / 10).toFixed(1); }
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
    ctx.lineWidth = 4; ctx.strokeStyle = 'rgba(0,0,0,0.9)'; ctx.strokeText(s, x, y);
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
    txt(ctx, name, P[0] + dx / l * 20, P[1] + dy / l * 20, col || PAL.wh, 16);
  }
  function sLabel(ctx, P, Q, G, s, col, size, off) {
    const mx = (P[0] + Q[0]) / 2, my = (P[1] + Q[1]) / 2;
    let nx = -(Q[1] - P[1]), ny = Q[0] - P[0]; const l = Math.hypot(nx, ny) || 1; nx /= l; ny /= l;
    if ((mx - G[0]) * nx + (my - G[1]) * ny < 0) { nx = -nx; ny = -ny; }
    const o = off || 22;
    hand(ctx, s, mx + nx * o, my + ny * o, col || PAL.amb, size || 15);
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
    ctx.lineWidth = 2.2; ctx.beginPath(); ctx.arc(P[0], P[1], 10 + 5 * pulse, 0, Math.PI * 2); ctx.stroke(); ctx.restore();
  }

  // 3D extruded prism (front face + deep bevel + neon Manim glow + specular streak)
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
    ctx.shadowColor = col; ctx.shadowBlur = 12;
    ctx.strokeStyle = col; ctx.lineWidth = 3.2; ctx.stroke();
    ctx.shadowBlur = 0;
    const k = pts.length > 2 ? 2 : 1;
    ctx.strokeStyle = 'rgba(255,255,255,0.45)'; ctx.lineWidth = 1.5; ctx.beginPath();
    ctx.moveTo(L(pts[0][0], pts[k][0], 0.16), L(pts[0][1], pts[k][1], 0.16));
    ctx.lineTo(L(pts[1][0], pts[k][0], 0.16), L(pts[1][1], pts[k][1], 0.16)); ctx.stroke();
    ctx.restore();
  }

  // Metallic compass tool (needle at C, pencil at angle ang)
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
    ctx.strokeStyle = 'rgba(255,255,255,0.6)'; ctx.lineWidth = 1.4; ctx.beginPath(); ctx.moveTo(C[0] - 1, C[1]); ctx.lineTo(H[0] - 1, H[1]); ctx.stroke();
    const u = norm(pen, H); ctx.strokeStyle = PAL.amb; ctx.lineWidth = 5; ctx.beginPath();
    ctx.moveTo(pen[0] - u[0] * 14, pen[1] - u[1] * 14); ctx.lineTo(pen[0], pen[1]); ctx.stroke();
    ctx.fillStyle = '#1e293b'; ctx.beginPath(); ctx.arc(pen[0], pen[1], 2.2, 0, 7); ctx.fill();
    const hg = ctx.createRadialGradient(H[0] - 2, H[1] - 2, 1, H[0], H[1], 7); hg.addColorStop(0, '#fff7d6'); hg.addColorStop(1, '#b45309');
    ctx.fillStyle = hg; ctx.beginPath(); ctx.arc(H[0], H[1], 7, 0, 7); ctx.fill();
    ctx.strokeStyle = '#94a3b8'; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(H[0], H[1] - 7); ctx.lineTo(H[0], H[1] - 18); ctx.stroke();
    ctx.restore();
  }
  function arcAnim(ctx, C, r, a0, a1, p, col, dash, tool) {
    if (p <= 0 || r <= 0) return; const ae = a0 + (a1 - a0) * p;
    ctx.save();
    if (Math.abs(a1 - a0) > 6) {
      const rg = ctx.createRadialGradient(C[0], C[1], r * 0.15, C[0], C[1], r);
      rg.addColorStop(0, hexA(col, 0.02)); rg.addColorStop(0.85, hexA(col, 0.08 * p)); rg.addColorStop(1, hexA(col, 0.14 * p));
      ctx.fillStyle = rg; ctx.beginPath(); ctx.moveTo(C[0], C[1]); ctx.arc(C[0], C[1], r, Math.min(a0, ae), Math.max(a0, ae)); ctx.closePath(); ctx.fill();
    }
    ctx.shadowColor = col; ctx.shadowBlur = 10;
    ctx.strokeStyle = col; ctx.lineWidth = 2.6; if (dash) ctx.setLineDash(dash);
    ctx.beginPath(); ctx.arc(C[0], C[1], r, Math.min(a0, ae), Math.max(a0, ae)); ctx.stroke(); ctx.restore();
    if (tool && p < 1) compass(ctx, C, ae, r);
  }
  function circ(ctx, C, r, col) {
    if (r <= 0) return; ctx.save();
    const rg = ctx.createRadialGradient(C[0], C[1], r * 0.1, C[0], C[1], r);
    rg.addColorStop(0, hexA(col, 0.02)); rg.addColorStop(0.82, hexA(col, 0.07)); rg.addColorStop(1, hexA(col, 0.14));
    ctx.fillStyle = rg; ctx.shadowColor = col; ctx.shadowBlur = 9;
    ctx.strokeStyle = col; ctx.lineWidth = 2.4; ctx.setLineDash([7, 6]);
    ctx.beginPath(); ctx.arc(C[0], C[1], r, 0, Math.PI * 2); ctx.fill(); ctx.stroke(); ctx.restore();
  }
  function angArc(ctx, V, P, Q, r, col, label, p) {
    const pp = p === undefined ? 1 : p; if (pp <= 0) return;
    const a1 = Math.atan2(P[1] - V[1], P[0] - V[0]), a2 = Math.atan2(Q[1] - V[1], Q[0] - V[0]);
    let d = a2 - a1; while (d > Math.PI) d -= 2 * Math.PI; while (d < -Math.PI) d += 2 * Math.PI;
    ctx.save(); ctx.beginPath(); ctx.moveTo(V[0], V[1]); ctx.arc(V[0], V[1], r, a1, a1 + d * pp, d < 0); ctx.closePath();
    ctx.fillStyle = hexA(col, 0.22); ctx.fill();
    ctx.beginPath(); ctx.arc(V[0], V[1], r, a1, a1 + d * pp, d < 0); ctx.strokeStyle = col; ctx.lineWidth = 2.4; ctx.stroke(); ctx.restore();
    if (label && pp > 0.6) { const am = a1 + d / 2; txt(ctx, label, V[0] + Math.cos(am) * (r + 17), V[1] + Math.sin(am) * (r + 17), col, 13); }
  }
  function mathAng(V, P) { return -Math.atan2(P[1] - V[1], P[0] - V[0]) / D2R; }
  function interior(V, P, Q) {
    const a1 = mathAng(V, P), a2 = mathAng(V, Q); let sw = ((a2 - a1) % 360 + 360) % 360;
    if (sw > 180) return [a2, 360 - sw]; return [a1, sw];
  }
  function wedge(ctx, V, start, sweep, r, col, alpha) {
    ctx.save(); ctx.beginPath(); ctx.moveTo(V[0], V[1]); ctx.arc(V[0], V[1], r, -(start + sweep) * D2R, -start * D2R); ctx.closePath();
    ctx.fillStyle = hexA(col, alpha || 0.55); ctx.fill(); ctx.strokeStyle = col; ctx.lineWidth = 2; ctx.stroke(); ctx.restore();
  }
  function foot(P, A, B) {
    const dx = B[0] - A[0], dy = B[1] - A[1]; const k = ((P[0] - A[0]) * dx + (P[1] - A[1]) * dy) / (dx * dx + dy * dy);
    return [A[0] + k * dx, A[1] + k * dy];
  }
  function stick3D(ctx, P, Q, col, w) {
    w = w || 9; const u = norm(Q, P); const nx = -u[1], ny = u[0];
    ctx.save(); ctx.lineCap = 'round';
    ctx.strokeStyle = 'rgba(0,0,0,0.55)'; ctx.lineWidth = w + 2; ctx.beginPath(); ctx.moveTo(P[0] + 3, P[1] + 4); ctx.lineTo(Q[0] + 3, Q[1] + 4); ctx.stroke();
    ctx.strokeStyle = col; ctx.lineWidth = w; ctx.beginPath(); ctx.moveTo(P[0], P[1]); ctx.lineTo(Q[0], Q[1]); ctx.stroke();
    ctx.strokeStyle = 'rgba(0,0,0,0.25)'; ctx.lineWidth = w * 0.35; ctx.beginPath();
    ctx.moveTo(P[0] - nx * w * 0.25, P[1] - ny * w * 0.25); ctx.lineTo(Q[0] - nx * w * 0.25, Q[1] - ny * w * 0.25); ctx.stroke();
    ctx.strokeStyle = 'rgba(255,255,255,0.5)'; ctx.lineWidth = w * 0.25; ctx.beginPath();
    ctx.moveTo(P[0] + nx * w * 0.22, P[1] + ny * w * 0.22); ctx.lineTo(Q[0] + nx * w * 0.22, Q[1] + ny * w * 0.22); ctx.stroke();
    ctx.restore();
  }
  function protractor(ctx, V, r, alpha, flip) {
    if (alpha <= 0) return; ctx.save(); ctx.globalAlpha = alpha;
    const g = ctx.createRadialGradient(V[0], V[1], r * 0.2, V[0], V[1], r);
    g.addColorStop(0, 'rgba(56,189,248,0.04)'); g.addColorStop(1, 'rgba(56,189,248,0.24)');
    ctx.fillStyle = g; ctx.beginPath(); ctx.moveTo(V[0] - r, V[1]); ctx.arc(V[0], V[1], r, Math.PI, 2 * Math.PI); ctx.closePath(); ctx.fill();
    ctx.strokeStyle = '#7dd3fc'; ctx.lineWidth = 1.5; ctx.stroke();
    for (let d = 0; d <= 180; d += 10) { const a = -d * D2R; const r1 = d % 30 === 0 ? r * 0.8 : r * 0.9;
      ctx.beginPath(); ctx.moveTo(V[0] + Math.cos(a) * r1, V[1] + Math.sin(a) * r1); ctx.lineTo(V[0] + Math.cos(a) * r, V[1] + Math.sin(a) * r); ctx.stroke(); }
    for (let d = 0; d <= 180; d += 45) { const a = -d * D2R; const lab = flip ? 180 - d : d;
      txt(ctx, String(lab), V[0] + Math.cos(a) * r * 0.64, V[1] + Math.sin(a) * r * 0.64, '#bae6fd', 9); }
    ctx.restore();
  }

  // ---------- SSS construction with animated compass ----------
  function sss(ctx, box, AB, rA, rB, o, t) {
    o = o || {}; const names = o.names || ['A', 'B', 'C']; const col = o.col || PAL.sky;
    const x = (rA * rA - rB * rB + AB * AB) / (2 * AB); const y = Math.sqrt(Math.max(0, rA * rA - x * x));
    const A = [0, 0], B = [AB, 0], C = [x, y]; const pts = [A, B, C];
    if (o.full) pts.push([-rA, -rA], [-rA, rA], [AB + rB, -rB], [AB + rB, rB]);
    else { pts.push([x, y * 1.12 + 0.06 * AB]); pts.push([x, -0.08 * Math.max(AB, y)]); }
    const M = makeFit(pts, box.x, box.y, box.w, box.h, o.pad || 40); const s = M.s;
    const a = M(A), b = M(B), c = M(C); const G = [(a[0] + b[0] + c[0]) / 3, (a[1] + b[1] + c[1]) / 3];
    const k = o.T || 1;
    const pBase = seg(t, 0.3 * k, 1.5 * k), pA = seg(t, 1.7 * k, 4.0 * k), pB = seg(t, 4.2 * k, 6.5 * k), pTri = seg(t, 6.7 * k, 7.9 * k), p3 = seg(t, 8.0 * k, 9.2 * k);
    const angA = Math.atan2(c[1] - a[1], c[0] - a[0]), angB = Math.atan2(c[1] - b[1], c[0] - b[0]);
    if (o.full) { arcAnim(ctx, a, rA * s, angA, angA + 2 * Math.PI, pA, PAL.sky, [7, 6], true); arcAnim(ctx, b, rB * s, angB, angB + 2 * Math.PI, pB, PAL.pink, [7, 6], true); }
    else { arcAnim(ctx, a, rA * s, angA - 0.42, angA + 0.42, pA, PAL.sky, [7, 6], true); arcAnim(ctx, b, rB * s, angB - 0.42, angB + 0.42, pB, PAL.pink, [7, 6], true); }
    lineP(ctx, a, b, ez(pBase), PAL.wh, 3.4);
    if (p3 > 0) prism(ctx, [a, b, c], col, ez(p3));
    lineP(ctx, a, c, ez(pTri), col, 3); lineP(ctx, b, c, ez(pTri), col, 3);
    if (pB >= 1) glowRing(ctx, c, t);
    if (o.full && pB >= 1) { const d = M([x, -y]); glowRing(ctx, d, t, PAL.gr); dot(ctx, d, PAL.gr, 4.5); txt(ctx, 'D', d[0] + 16, d[1] + 12, PAL.gr, 13); }
    if (o.right && p3 > 0) rightMark(ctx, a, b, c, 14, PAL.amb);
    dot(ctx, a, PAL.wh, 5.5); dot(ctx, b, PAL.wh, 5.5); if (pB >= 1) dot(ctx, c, PAL.amb, 6);
    vLabel(ctx, a, G, names[0]); vLabel(ctx, b, G, names[1]); if (pB >= 1) vLabel(ctx, c, G, names[2], PAL.amb);
    const lab = o.lab || [AB + ' cm', rA + ' cm', rB + ' cm'];
    if (pBase >= 1) sLabel(ctx, a, b, G, lab[0], PAL.wh);
    if (pTri >= 1) { sLabel(ctx, a, c, G, lab[1], PAL.sky); sLabel(ctx, b, c, G, lab[2], PAL.pink);
      const eq = (u, v) => Math.abs(u - v) < 1e-9;
      if (eq(AB, rA) && eq(rA, rB)) {
        tick(ctx, a, b, 1); tick(ctx, a, c, 1); tick(ctx, b, c, 1);
        if (o.full && p3 >= 1) {
          angArc(ctx, a, b, c, 22, PAL.sky, '60°', 1);
          angArc(ctx, b, c, a, 22, PAL.pink, '60°', 1);
          angArc(ctx, c, a, b, 22, PAL.gold, '60°', 1);
        }
      }
      else { if (eq(rA, rB)) { tick(ctx, a, c, 1); tick(ctx, b, c, 1); } if (eq(AB, rA)) { tick(ctx, a, b, 2); tick(ctx, a, c, 2); } if (eq(AB, rB)) { tick(ctx, a, b, 2); tick(ctx, b, c, 2); } } }
    if (o.full && pBase > 0 && pBase < 1.0) {
      ctx.save(); const ry2 = a[1] + 10; const rw2 = b[0] - a[0];
      const rg = ctx.createLinearGradient(0, ry2, 0, ry2 + 18); rg.addColorStop(0, '#fef08a'); rg.addColorStop(1, '#ca8a04');
      ctx.fillStyle = rg; ctx.fillRect(a[0] - 8, ry2, rw2 + 16, 18);
      ctx.strokeStyle = '#713f12'; ctx.lineWidth = 1.2; ctx.strokeRect(a[0] - 8, ry2, rw2 + 16, 18);
      for (let u = 0; u <= AB; u++) { const xx = a[0] + (u / AB) * rw2; ctx.beginPath(); ctx.moveTo(xx, ry2); ctx.lineTo(xx, ry2 + 9); ctx.stroke(); }
      ctx.restore();
    }
    if (p3 >= 1) sparkle(ctx, c[0] + 22, c[1] - 20, t);
    return { a, b, c, M, s, G, done: p3 >= 1 };
  }
  function triStatic(ctx, box, AB, rA, rB, col, labs, names) {
    const x = (rA * rA - rB * rB + AB * AB) / (2 * AB); const y = Math.sqrt(Math.max(0, rA * rA - x * x));
    const M = makeFit([[0, 0], [AB, 0], [x, y]], box.x, box.y, box.w, box.h, 34);
    const a = M([0, 0]), b = M([AB, 0]), c = M([x, y]); const G = [(a[0] + b[0] + c[0]) / 3, (a[1] + b[1] + c[1]) / 3];
    prism(ctx, [a, b, c], col, 1, 12); [a, b, c].forEach(P => dot(ctx, P, PAL.wh, 4.5));
    if (labs) { sLabel(ctx, a, b, G, labs[0], PAL.wh); sLabel(ctx, a, c, G, labs[1], PAL.sky); sLabel(ctx, b, c, G, labs[2], PAL.pink); }
    if (names) { vLabel(ctx, a, G, names[0]); vLabel(ctx, b, G, names[1]); vLabel(ctx, c, G, names[2]); }
    return { a, b, c, G };
  }

  // ---------- Hinged 3D sticks: Triangle Inequality ----------
  function sticks(ctx, box, a, b, c, unit, t, style) {
    const ok = a + b > c + 1e-9, eqc = Math.abs(a + b - c) < 1e-9;
    const sc = Math.min((box.w - 80) / c, (box.h - 150) / Math.max(a, b));
    const by = box.y + box.h * (ok ? 0.78 : 0.64); const Lp = [box.x + box.w / 2 - c * sc / 2, by], Rp = [Lp[0] + c * sc, by];
    let thA = 0.13, thB = 0.13;
    if (ok) { const x = (a * a - b * b + c * c) / (2 * c); const y = Math.sqrt(Math.max(0, a * a - x * x)); thA = Math.atan2(y, x); thB = Math.atan2(y, c - x); }
    else if (eqc) { thA = thB = 0.02; }
    const p = ez(seg(t, 0.8, 4.8)); const aA = L(Math.PI / 2, thA, p), aB = L(Math.PI / 2, thB, p);
    const tA = [Lp[0] + Math.cos(aA) * a * sc, Lp[1] - Math.sin(aA) * a * sc], tB = [Rp[0] - Math.cos(aB) * b * sc, Rp[1] - Math.sin(aB) * b * sc];
    if (style === 'road') { ctx.save(); ctx.fillStyle = '#334155'; ctx.fillRect(Lp[0] - 12, by - 4, c * sc + 24, 18);
      ctx.strokeStyle = PAL.gold; ctx.setLineDash([10, 8]); ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(Lp[0] - 8, by + 5); ctx.lineTo(Rp[0] + 8, by + 5); ctx.stroke(); ctx.restore();
      ['🏠', '🏡'].forEach((e, i) => txt(ctx, e, i ? Rp[0] + 4 : Lp[0] - 4, by + 30, PAL.wh, 18)); }
    if (style === 'ruler' || style === 'tape') { ctx.save(); const ry2 = by + 16;
      const g = ctx.createLinearGradient(0, ry2, 0, ry2 + 22); g.addColorStop(0, style === 'tape' ? '#fde047' : '#f3d9a4'); g.addColorStop(1, style === 'tape' ? '#ca8a04' : '#b7894a');
      ctx.fillStyle = g; ctx.fillRect(Lp[0] - 8, ry2, c * sc + 16, 22); ctx.strokeStyle = '#1e293b'; ctx.lineWidth = 1;
      for (let u = 0; u <= c; u++) { const xx = Lp[0] + u * sc; const big = u % 5 === 0; ctx.beginPath(); ctx.moveTo(xx, ry2); ctx.lineTo(xx, ry2 + (big ? 11 : 6)); ctx.stroke();
        if (big) { ctx.fillStyle = '#1e293b'; ctx.font = 'bold 9px Inter, sans-serif'; ctx.textAlign = 'center'; ctx.fillText(String(u), xx, ry2 + 19); } }
      ctx.restore(); }
    if (ok && p >= 1) prism(ctx, [Lp, Rp, tA], PAL.em, ez(seg(t, 4.8, 6)), 14);
    if (!ok && p > 0.3) {
      ctx.save(); ctx.setLineDash([5, 5]); ctx.lineWidth = 1.6;
      ctx.strokeStyle = hexA(PAL.sky, 0.35); ctx.beginPath(); ctx.arc(Lp[0], Lp[1], a * sc, -Math.PI * 0.55, 0.05); ctx.stroke();
      ctx.strokeStyle = hexA(PAL.pink, 0.35); ctx.beginPath(); ctx.arc(Rp[0], Rp[1], b * sc, Math.PI - 0.05, Math.PI * 1.55); ctx.stroke();
      ctx.restore();
    }
    stick3D(ctx, Lp, Rp, style === 'road' ? '#cbd5e1' : '#d97706', 12);
    stick3D(ctx, Lp, tA, PAL.sky, 11); stick3D(ctx, Rp, tB, PAL.pink, 11);
    dot(ctx, Lp, PAL.gold, 7); dot(ctx, Rp, PAL.gold, 7);
    hand(ctx, `${c} ${unit}`, (Lp[0] + Rp[0]) / 2, by + (style ? 52 : 26), PAL.amb, 16);
    hand(ctx, `${a}`, L(Lp[0], tA[0], 0.5) - 16, L(Lp[1], tA[1], 0.5) - 14, PAL.sky, 16);
    hand(ctx, `${b}`, L(Rp[0], tB[0], 0.5) + 16, L(Rp[1], tB[1], 0.5) - 14, PAL.pink, 16);
    if (p >= 1) {
      if (ok) { dot(ctx, tA, PAL.gold, 6); sparkle(ctx, tA[0] + 20, tA[1] - 16, t); hand(ctx, 'TRIANGLE FORMED!', box.x + box.w / 2, by - Math.max(a, b) * sc * 0.15 - 4, PAL.em, 15); }
      else if (eqc) { glowRing(ctx, tA, t, PAL.red); hand(ctx, 'Tips just TOUCH -> flat line, NO triangle', box.x + box.w / 2, by - 36, PAL.red, 15); }
      else { ctx.save(); ctx.strokeStyle = PAL.red; ctx.lineWidth = 2.4; ctx.setLineDash([5, 4]); ctx.beginPath(); ctx.moveTo(tA[0], tA[1] - 14); ctx.lineTo(tB[0], tB[1] - 14); ctx.stroke(); ctx.restore();
        hand(ctx, `GAP = ${fmt(c - a - b)} ${unit}`, (tA[0] + tB[0]) / 2, Math.min(tA[1], tB[1]) - 32, PAL.red, 16); }
    }
    const rel = ok ? '>' : (eqc ? '=' : '<');
    hand(ctx, `${a} + ${b} = ${fmt(a + b)}  ${rel}  ${c}`, box.x + box.w / 2, box.y + 24, ok ? PAL.em : PAL.red, 20);
  }

  // ---------- Two circles on base AB: touch / gap / intersect ----------
  function circlesCase(ctx, box, AB, r1, r2, t, o) {
    o = o || {}; const inner = { x: box.x, y: box.y, w: box.w, h: box.h - 34 };
    const pts = [[-r1, -r1], [-r1, r1], [AB + r2, r2], [AB + r2, -r2]];
    const M = makeFit(pts, inner.x, inner.y, inner.w, inner.h, o.pad || 26); const s = M.s; const a = M([0, 0]), b = M([AB, 0]);
    const t0 = o.t0 || 0; const g1 = ez(seg(t, t0 + 0.8, t0 + 3.0)), g2 = ez(seg(t, t0 + 2.0, t0 + 4.2));
    circ(ctx, a, r1 * s * g1, PAL.sky); circ(ctx, b, r2 * s * g2, PAL.pink);
    lineP(ctx, a, b, 1, PAL.wh, 3);
    if (g1 > 0.3) { const e = [a[0] + Math.cos(-2.2) * r1 * s * g1, a[1] + Math.sin(-2.2) * r1 * s * g1]; lineP(ctx, a, e, 1, PAL.sky, 1.6); hand(ctx, `r = ${r1}`, (a[0] + e[0]) / 2 - 18, (a[1] + e[1]) / 2, PAL.sky, 13); }
    if (g2 > 0.3) { const e = [b[0] + Math.cos(-0.9) * r2 * s * g2, b[1] + Math.sin(-0.9) * r2 * s * g2]; lineP(ctx, b, e, 1, PAL.pink, 1.6); hand(ctx, `r = ${r2}`, (b[0] + e[0]) / 2 + 20, (b[1] + e[1]) / 2, PAL.pink, 13); }
    dot(ctx, a, PAL.wh, 5); dot(ctx, b, PAL.wh, 5);
    txt(ctx, 'A', a[0] - 4, a[1] + 16, PAL.wh, 13); txt(ctx, 'B', b[0] + 4, b[1] + 16, PAL.wh, 13);
    hand(ctx, `AB = ${AB}`, (a[0] + b[0]) / 2, a[1] + 18, PAL.wh, 13);
    let status = '', sc = PAL.em; const sum = r1 + r2;
    if (g2 >= 1) {
      if (sum > AB + 1e-9 && Math.abs(r1 - r2) < AB) {
        const x = (r1 * r1 - r2 * r2 + AB * AB) / (2 * AB), y = Math.sqrt(Math.max(0, r1 * r1 - x * x));
        const c = M([x, y]), d = M([x, -y]); prism(ctx, [a, b, c], o.col || PAL.em, ez(seg(t, t0 + 4.4, t0 + 5.6)), 10);
        glowRing(ctx, c, t); glowRing(ctx, d, t, PAL.gr); dot(ctx, c, PAL.gold, 5.5); dot(ctx, d, PAL.gr, 4.5);
        if (o.ticks) { tick(ctx, a, c, 1); tick(ctx, b, c, 1); }
        status = o.msg || `${r1} + ${r2} = ${fmt(sum)} > ${AB}: 2 meeting points -> TRIANGLE`; sc = PAL.em;
      } else if (Math.abs(sum - AB) < 1e-9) {
        const pt = M([r1, 0]); glowRing(ctx, pt, t, PAL.red); dot(ctx, pt, PAL.red, 5.5);
        status = o.msg || `${r1} + ${r2} = ${AB}: touch at 1 point -> flat, NO triangle`; sc = PAL.red;
      } else {
        const p1 = M([r1, 0]), p2 = M([AB - r2, 0]); ctx.save(); ctx.strokeStyle = PAL.red; ctx.lineWidth = 4; ctx.beginPath(); ctx.moveTo(p1[0], p1[1]); ctx.lineTo(p2[0], p2[1]); ctx.stroke(); ctx.restore();
        hand(ctx, `gap ${fmt(AB - sum)}`, (p1[0] + p2[0]) / 2, p1[1] - 16, PAL.red, 14);
        status = o.msg || `${r1} + ${r2} = ${fmt(sum)} < ${AB}: circles never meet -> NO triangle`; sc = PAL.red;
      }
    }
    if (status) hand(ctx, status, box.x + box.w / 2, box.y + box.h - 14, sc, o.fs || 15);
  }

  // ---------- Third-side range number line + live morphing triangle ----------
  function rangeLine(ctx, box, a, b, ex, t) {
    const lo = Math.abs(a - b), hi = a + b, span = hi - lo, pad = Math.max(span * 0.3, 1);
    const v0 = lo - pad, v1 = hi + pad; const ax0 = box.x + 30, ax1 = box.x + box.w - 30, ay = box.y + box.h - 86;
    const X = v => ax0 + (v - v0) / (v1 - v0) * (ax1 - ax0);
    stick3D(ctx, [ax0, ay], [ax1, ay], '#475569', 6);
    const pg = ez(seg(t, 1, 3)); if (pg > 0) stick3D(ctx, [X(lo), ay], [L(X(lo), X(hi), pg), ay], PAL.em, 11);
    [[lo, 'difference'], [hi, 'sum']].forEach(([v, nm]) => { ctx.save(); ctx.fillStyle = '#000'; ctx.strokeStyle = PAL.red; ctx.lineWidth = 3;
      ctx.beginPath(); ctx.arc(X(v), ay, 8, 0, Math.PI * 2); ctx.fill(); ctx.stroke(); ctx.restore();
      hand(ctx, fmt(v), X(v), ay + 24, PAL.red, 16); txt(ctx, nm + ' (NOT allowed)', X(v), ay + 44, PAL.gr, 10); });
    ex.forEach((v, i) => { const pp = seg(t, 3.5 + i * 0.6, 4.0 + i * 0.6); if (pp > 0) { dot(ctx, [X(v), ay], PAL.amb, 2 + 4 * ez(pp)); txt(ctx, fmt(v), X(v), ay - 20 - (i % 2) * 15, PAL.amb, 11); } });
    const xv = lo + span * (0.5 + 0.42 * Math.sin(t * 0.6));
    ctx.save(); ctx.fillStyle = PAL.pur; ctx.beginPath(); ctx.moveTo(X(xv), ay - 12); ctx.lineTo(X(xv) - 8, ay - 26); ctx.lineTo(X(xv) + 8, ay - 26); ctx.closePath(); ctx.fill(); ctx.restore();
    const big = Math.max(a, b), small = Math.min(a, b);
    const tb = { x: box.x + 20, y: box.y + 40, w: box.w - 40, h: ay - box.y - 110 };
    triStatic(ctx, tb, big, small, xv, PAL.pur, [fmt(big), fmt(small), 'x = ' + xv.toFixed(1)]);
    hand(ctx, `${fmt(lo)} < x < ${fmt(hi)}`, box.x + box.w / 2, box.y + 18, PAL.em, 21);
  }

  // ---------- SAS & ASA constructions with protractor ----------
  function sas(ctx, box, AB, AC, ang, t, o) {
    o = o || {}; const names = o.names || ['A', 'B', 'C']; const col = o.col || PAL.em;
    const A = [0, 0], B = [AB, 0], C = [AC * Math.cos(ang * D2R), AC * Math.sin(ang * D2R)], Ray = [C[0] * 1.3, C[1] * 1.3];
    const M = makeFit([A, B, C, Ray, [-0.22 * AB, 0], [0, 0.22 * AB]], box.x, box.y, box.w, box.h, o.pad || 40);
    const a = M(A), b = M(B), c = M(C), ray = M(Ray); const G = [(a[0] + b[0] + c[0]) / 3, (a[1] + b[1] + c[1]) / 3];
    const pBase = seg(t, 0.3, 1.5), pPro = seg(t, 1.7, 2.8), pRay = seg(t, 2.9, 4.4), pC = seg(t, 4.6, 6.0), pJ = seg(t, 6.2, 7.4), p3 = seg(t, 7.5, 8.7);
    lineP(ctx, a, b, ez(pBase), PAL.wh, 3.4);
    protractor(ctx, a, Math.min(0.3 * AB * M.s, 78), pPro * (1 - 0.65 * seg(t, 7.5, 8.5)));
    lineP(ctx, a, ray, ez(pRay), PAL.amb, 2.2, [8, 6]);
    angArc(ctx, a, b, ray, 30, PAL.amb, ang + '°', ez(pRay));
    const angC = Math.atan2(c[1] - a[1], c[0] - a[0]); arcAnim(ctx, a, AC * M.s, angC - 0.22, angC + 0.22, pC, PAL.sky, [6, 5], true);
    if (p3 > 0) prism(ctx, [a, b, c], col, ez(p3));
    if (pC >= 1) lineP(ctx, a, c, 1, col, 3);
    lineP(ctx, c, b, ez(pJ), col, 3);
    dot(ctx, a, PAL.wh, 5.5); dot(ctx, b, PAL.wh, 5.5); vLabel(ctx, a, G, names[0]); vLabel(ctx, b, G, names[1]);
    if (pBase >= 1) sLabel(ctx, a, b, G, AB + ' cm', PAL.wh);
    if (pC >= 1) { dot(ctx, c, PAL.gold, 6); vLabel(ctx, c, G, names[2], PAL.amb); sLabel(ctx, a, c, G, AC + ' cm', PAL.sky); glowRing(ctx, c, t); }
    if (p3 >= 1) sparkle(ctx, c[0] + 22, c[1] - 18, t);
    return { a, b, c, M, done: p3 >= 1 };
  }
  function asa(ctx, box, AB, A1, B1, t, o) {
    o = o || {}; const names = o.names || ['A', 'B', 'C']; const col = o.col || PAL.pur;
    const Cg = 180 - A1 - B1; const AC = AB * Math.sin(B1 * D2R) / Math.sin(Cg * D2R);
    const A = [0, 0], B = [AB, 0], C = [AC * Math.cos(A1 * D2R), AC * Math.sin(A1 * D2R)];
    const RA = [C[0] * 1.25, C[1] * 1.25], RB = [B[0] + (C[0] - B[0]) * 1.25, (C[1]) * 1.25];
    const M = makeFit([A, B, C, RA, RB, [-0.2 * AB, 0], [1.2 * AB, 0]], box.x, box.y, box.w, box.h, o.pad || 40);
    const a = M(A), b = M(B), c = M(C), ra = M(RA), rb = M(RB); const G = [(a[0] + b[0] + c[0]) / 3, (a[1] + b[1] + c[1]) / 3];
    const pBase = seg(t, 0.3, 1.5), pPA = seg(t, 1.7, 2.6), pRA = seg(t, 2.7, 4.0), pPB = seg(t, 4.1, 5.0), pRB = seg(t, 5.1, 6.4), p3 = seg(t, 6.8, 8.0);
    const pr = Math.min(0.24 * AB * M.s, 66);
    lineP(ctx, a, b, ez(pBase), PAL.wh, 3.4);
    protractor(ctx, a, pr, pPA * (1 - 0.7 * seg(t, 6.8, 7.8))); protractor(ctx, b, pr, pPB * (1 - 0.7 * seg(t, 6.8, 7.8)), true);
    lineP(ctx, a, ra, ez(pRA), PAL.sky, 2.2, [8, 6]); lineP(ctx, b, rb, ez(pRB), PAL.pink, 2.2, [8, 6]);
    angArc(ctx, a, b, ra, 28, PAL.sky, A1 + '°', ez(pRA)); angArc(ctx, b, a, rb, 28, PAL.pink, B1 + '°', ez(pRB));
    if (p3 > 0) { prism(ctx, [a, b, c], col, ez(p3)); angArc(ctx, c, a, b, 24, PAL.gold, Cg + '°', ez(p3)); }
    if (pRB >= 1) { glowRing(ctx, c, t); dot(ctx, c, PAL.gold, 6); vLabel(ctx, c, G, names[2], PAL.amb); }
    dot(ctx, a, PAL.wh, 5.5); dot(ctx, b, PAL.wh, 5.5); vLabel(ctx, a, G, names[0]); vLabel(ctx, b, G, names[1]);
    if (pBase >= 1) sLabel(ctx, a, b, G, AB + ' cm', PAL.wh);
    if (p3 >= 1) sparkle(ctx, c[0] + 22, c[1] - 18, t);
    return { a, b, c, Cg };
  }

  // ---------- Angle dial (semicircle 180° budget) ----------
  function angleDial(ctx, cx, cy, r, parts, t, start) {
    ctx.save(); ctx.fillStyle = 'rgba(30,41,59,0.55)'; ctx.strokeStyle = '#64748b'; ctx.lineWidth = 2;
    ctx.beginPath(); ctx.moveTo(cx - r, cy); ctx.arc(cx, cy, r, Math.PI, 2 * Math.PI); ctx.closePath(); ctx.fill(); ctx.stroke();
    for (let d = 0; d <= 180; d += 30) { const a = -d * D2R; ctx.beginPath(); ctx.moveTo(cx + Math.cos(a) * r * 0.9, cy + Math.sin(a) * r * 0.9); ctx.lineTo(cx + Math.cos(a) * r, cy + Math.sin(a) * r); ctx.stroke(); }
    ctx.restore();
    txt(ctx, '0°', cx + r + 14, cy, PAL.gr, 10); txt(ctx, '180°', cx - r - 18, cy, PAL.gr, 10);
    let acc = 0; const st = start === undefined ? 1.2 : start;
    parts.forEach(([v, col], i) => {
      const pp = ez(seg(t, st + i * 1.0, st + i * 1.0 + 0.9)); const v2 = v * pp; if (v2 <= 0) return;
      const inside = Math.max(0, Math.min(v2, 180 - acc));
      if (inside > 0) wedge(ctx, [cx, cy], acc, inside, r * 0.86, col, 0.6);
      if (acc + v2 > 180) { const os = Math.max(acc, 180); wedge(ctx, [cx, cy], os, acc + v2 - os, r * 0.86, '#ef4444', 0.75); }
      const am = (acc + v2 / 2) * D2R; txt(ctx, fmt(v) + '°', cx + Math.cos(-am) * r * 0.55, cy + Math.sin(-am) * r * 0.55, '#0b1020', 12);
      acc += v2;
    });
    const tot = parts.reduce((s, p) => s + p[0], 0);
    if (acc >= tot - 0.01) hand(ctx, `sum = ${fmt(tot)}° ${tot < 180 ? '< 180°' : (tot === 180 ? '= 180°' : '> 180°')}`, cx, cy + 22, tot < 180 ? PAL.em : (tot === 180 ? PAL.amb : PAL.red), 15);
  }
  function pairFeas(ctx, box, A1, B1, t) {
    const top = { x: box.x, y: box.y, w: box.w, h: box.h * 0.56 }; const ok = A1 + B1 < 180;
    const A = [0, 0], B = [1, 0]; let C = null;
    if (ok) { const Cg = 180 - A1 - B1; const AC = Math.sin(B1 * D2R) / Math.sin(Cg * D2R); C = [AC * Math.cos(A1 * D2R), AC * Math.sin(A1 * D2R)]; }
    const len = 0.9;
    const RA = ok ? [C[0] * 1.15, C[1] * 1.15] : [len * Math.cos(A1 * D2R), len * Math.sin(A1 * D2R)];
    const RB = ok ? [1 + (C[0] - 1) * 1.15, C[1] * 1.15] : [1 + len * Math.cos((180 - B1) * D2R), len * Math.sin((180 - B1) * D2R)];
    const pts = [A, B, RA, RB]; if (C) pts.push(C);
    const M = makeFit(pts, top.x, top.y, top.w, top.h, 36); const a = M(A), b = M(B), ra = M(RA), rb = M(RB);
    const pr = ez(seg(t, 0.8, 3.6));
    if (ok && pr >= 1) { const c = M(C); prism(ctx, [a, b, c], PAL.em, ez(seg(t, 3.6, 4.6)), 12); glowRing(ctx, c, t); dot(ctx, c, PAL.gold, 6); sparkle(ctx, c[0] + 20, c[1] - 16, t); }
    lineP(ctx, a, b, 1, PAL.wh, 3.4);
    lineP(ctx, a, ra, pr, PAL.sky, 3); lineP(ctx, b, rb, pr, PAL.pink, 3);
    angArc(ctx, a, b, ra, 30, PAL.sky, A1 + '°', pr); angArc(ctx, b, a, rb, 30, PAL.pink, B1 + '°', pr);
    dot(ctx, a, PAL.wh, 5); dot(ctx, b, PAL.wh, 5);
    if (pr >= 1) hand(ctx, ok ? `Rays MEET -> 3rd angle = ${180 - A1 - B1}°` : 'Rays spread apart -> NEVER meet!', box.x + box.w / 2, top.y + top.h + 6, ok ? PAL.em : PAL.red, 16);
    const r = Math.min(box.w * 0.3, box.h * 0.26);
    angleDial(ctx, box.x + box.w / 2, box.y + box.h - 40, r, [[A1, PAL.sky], [B1, PAL.pink]], t, 4.2);
  }
  function budget(ctx, box, A1, poss, imp, t) {
    const lim = 180 - A1; const r = Math.min(box.w * 0.28, (box.h - 150) / 2.5);
    const k = Math.floor(t / 6) % 2;
    const y1 = box.y + 46 + r, y2 = y1 + r + 92;
    hand(ctx, `POSSIBLE (B < ${lim}°)`, box.x + box.w / 2, box.y + 22, PAL.em, 16);
    angleDial(ctx, box.x + box.w / 2, y1, r, [[A1, PAL.sky], [poss[k], PAL.em]], (t % 6) + 0.2, 0.2);
    hand(ctx, `NOT POSSIBLE (B >= ${lim}°)`, box.x + box.w / 2, y1 + 58, PAL.red, 16);
    angleDial(ctx, box.x + box.w / 2, y2, r, [[A1, PAL.sky], [imp[k], PAL.or]], (t % 6) + 0.2, 0.2);
  }

  // ---------- Parallel-line third-angle proof ----------
  function parProof(ctx, box, Bd, Cd, t, col) {
    const Ad = 180 - Bd - Cd; const BA = Math.sin(Cd * D2R) / Math.sin(Ad * D2R);
    const B = [0, 0], C = [1, 0], A = [BA * Math.cos(Bd * D2R), BA * Math.sin(Bd * D2R)];
    const ext = 0.42; const X = [Math.min(A[0], B[0]) - ext, A[1]], Y = [Math.max(A[0], C[0]) + ext, A[1]];
    const inner = { x: box.x, y: box.y, w: box.w, h: box.h - 40 };
    const M = makeFit([B, C, A, X, Y, [A[0], A[1] + 0.16]], inner.x, inner.y, inner.w, inner.h, 34);
    const a = M(A), b = M(B), c = M(C), x = M(X), y = M(Y); const G = [(a[0] + b[0] + c[0]) / 3, (a[1] + b[1] + c[1]) / 3];
    const pT = seg(t, 0.3, 2.0), pL = seg(t, 2.2, 3.6), pB = seg(t, 3.8, 4.8), pC = seg(t, 4.8, 5.8), pCp = seg(t, 6.0, 7.6), pAns = seg(t, 8.0, 9.0);
    prism(ctx, [a, b, c], col || PAL.sky, ez(pT), 12);
    lineP(ctx, a, x, ez(pL), PAL.amb, 2.4, [8, 6]); lineP(ctx, a, y, ez(pL), PAL.amb, 2.4, [8, 6]);
    if (pL >= 1) { txt(ctx, 'X', x[0] - 12, x[1], PAL.amb, 13); txt(ctx, 'Y', y[0] + 12, y[1], PAL.amb, 13);
      [[x, y], [b, c]].forEach(([P, Q]) => { const mx = (P[0] + Q[0]) / 2, my = P[1]; ctx.save(); ctx.strokeStyle = PAL.amb; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(mx - 5, my - 5); ctx.lineTo(mx + 2, my); ctx.lineTo(mx - 5, my + 5); ctx.stroke(); ctx.beginPath(); ctx.moveTo(mx + 1, my - 5); ctx.lineTo(mx + 8, my); ctx.lineTo(mx + 1, my + 5); ctx.stroke(); ctx.restore(); }); }
    angArc(ctx, b, c, a, 30, PAL.sky, Bd + '°', ez(pB)); angArc(ctx, c, b, a, 30, PAL.pink, Cd + '°', ez(pC));
    angArc(ctx, a, x, b, 26, PAL.sky, Bd + '°', ez(pCp)); angArc(ctx, a, y, c, 26, PAL.pink, Cd + '°', ez(pCp));
    angArc(ctx, a, b, c, 18, PAL.gold, pAns > 0.5 ? Ad + '°' : '?', 1);
    [a, b, c].forEach(P => dot(ctx, P, PAL.wh, 5)); vLabel(ctx, a, [a[0], a[1] + 40], 'A'); vLabel(ctx, b, G, 'B'); vLabel(ctx, c, G, 'C');
    if (pCp >= 1) txt(ctx, 'alternate angles', (x[0] + a[0]) / 2, a[1] - 18, PAL.gr, 11);
    hand(ctx, pAns > 0 ? `${Bd}° + A + ${Cd}° = 180°  =>  A = ${Ad}°` : 'Angles on straight line XY add to 180°', box.x + box.w / 2, box.y + box.h - 16, pAns > 0 ? PAL.em : PAL.amb, 17);
  }

  // ---------- 3D Spider box (unfold -> straight line -> fold back) ----------
  function spiderBox(ctx, box, t) {
    const Lx = 5, Hy = 2.2, Wz = 2.6; const inner = { x: box.x, y: box.y, w: box.w, h: box.h - 34 };
    const k = Math.min((inner.w - 50) / ((Lx + Wz) * 0.866), (inner.h - 40) / (0.5 * Lx + Hy + Wz));
    const ox = inner.x + inner.w / 2 - (Lx - Wz) * 0.866 * k / 2;
    const oy = inner.y + inner.h / 2 - ((0.5 * Wz - Hy - Wz) + (Lx + Wz) * 0.5) * k / 2;
    const P = (x, y, z) => [ox + (x - z) * 0.866 * k, oy + (x + z) * 0.5 * k - y * k];
    const tt = t % 16; let phi = 0;
    if (tt < 2) phi = 0; else if (tt < 5) phi = ez((tt - 2) / 3); else if (tt < 9) phi = 1; else if (tt < 12) phi = 1 - ez((tt - 9) / 3); else phi = 0;
    const ph = phi * Math.PI / 2;
    const T = (x, d) => P(x, Hy + d * Math.sin(ph), Wz - d * Math.cos(ph));
    const face = (pts, fill) => { poly(ctx, pts); ctx.fillStyle = fill; ctx.fill(); ctx.strokeStyle = '#fde68a'; ctx.lineWidth = 1.6; ctx.stroke(); };
    ctx.save();
    face([P(Lx, 0, Wz), P(Lx, 0, 0), P(Lx, Hy, 0), P(Lx, Hy, Wz)], 'rgba(154,91,38,0.92)');
    face([P(0, 0, Wz), P(Lx, 0, Wz), P(Lx, Hy, Wz), P(0, Hy, Wz)], 'rgba(194,128,58,0.92)');
    if (phi > 0.02) face([P(0, Hy, Wz), P(Lx, Hy, Wz), P(Lx, Hy, 0), P(0, Hy, 0)], 'rgba(40,24,10,0.85)');
    const tg = ctx.createLinearGradient(0, T(0, Wz)[1], 0, T(0, 0)[1]); tg.addColorStop(0, 'rgba(232,180,110,0.95)'); tg.addColorStop(1, 'rgba(210,150,80,0.95)');
    face([T(0, 0), T(Lx, 0), T(Lx, Wz), T(0, Wz)], tg);
    ctx.restore();
    const uE = Lx * Hy / (Hy + Wz);
    const S = P(0, 0, Wz), E = P(uE, Hy, Wz), Tg = T(Lx, Wz);
    const pl = t < 4 ? 0 : (t < 6 ? ez((t - 4) / 2) : 1);
    if (pl > 0) { const f1 = Math.min(1, pl * 2), f2 = Math.max(0, pl * 2 - 1);
      ctx.save(); ctx.shadowColor = PAL.red; ctx.shadowBlur = 10;
      lineP(ctx, S, E, f1, PAL.red, 4);
      if (f2 > 0) { ctx.strokeStyle = PAL.red; ctx.lineWidth = 4; ctx.lineCap = 'round'; ctx.beginPath(); ctx.moveTo(E[0], E[1]);
        for (let i = 1; i <= 20; i++) { const q = i / 20 * f2; const Q = T(L(uE, Lx, q), Wz * q); ctx.lineTo(Q[0], Q[1]); } ctx.stroke(); }
      ctx.restore(); }
    sparkle(ctx, Tg[0], Tg[1], t, PAL.gold); txt(ctx, 'FOOD', Tg[0] + 4, Tg[1] - 18, PAL.gold, 11);
    let sp = S;
    if (tt >= 12) { const q = ez((tt - 12) / 3.5); const lf = Math.hypot(uE, Hy), lt = Math.hypot(Lx - uE, Wz); const dd = q * (lf + lt);
      if (dd <= lf) { const f = dd / lf; sp = P(uE * f, Hy * f, Wz); } else { const f = (dd - lf) / lt; sp = T(L(uE, Lx, f), Wz * f); } }
    ctx.save(); ctx.translate(sp[0], sp[1]); ctx.strokeStyle = '#0f172a'; ctx.lineWidth = 2;
    for (let i = 0; i < 4; i++) { const w = Math.sin(t * 12 + i) * 2; ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(-10, -6 + i * 4 + w); ctx.stroke(); ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(10, -6 + i * 4 - w); ctx.stroke(); }
    ctx.fillStyle = '#111827'; ctx.beginPath(); ctx.ellipse(0, 0, 6, 8, 0, 0, Math.PI * 2); ctx.fill(); ctx.strokeStyle = PAL.gold; ctx.lineWidth = 1.2; ctx.stroke();
    ctx.fillStyle = '#fff'; ctx.beginPath(); ctx.arc(-2, -4, 1.5, 0, 7); ctx.arc(2, -4, 1.5, 0, 7); ctx.fill(); ctx.restore();
    txt(ctx, 'SPIDER', S[0] - 14, S[1] + 20, PAL.wh, 11);
    const msg = tt < 2 ? '3D box: spider must crawl on the surfaces' : tt < 5 ? 'UNFOLD the top face flat...' : tt < 9 ? 'Flat net: shortest path = STRAIGHT line!' : tt < 12 ? 'Fold back: the line bends over the edge' : 'Spider walks the shortest path!';
    hand(ctx, msg, box.x + box.w / 2, box.y + box.h - 14, PAL.amb, 16);
  }

  function renderDiagram(ctx, s, rx, ry, rw, rh, t, hookEnd) {
    const type = (s.diag && s.diag.type) || '';
    const T = (title, col) => BOARD_LAYOUT.drawDiagramTitle(ctx, title, rx, ry, rw, col);
    const BX = (y0, cut) => ({ x: rx, y: y0, w: rw, h: rh - (y0 - ry) - (cut || 0) });
    const foot2 = (str, col, sz) => hand(ctx, str, rx + rw / 2, ry + rh - 16, col || PAL.em, sz || 17);

    switch (type) {
      // ================= PART 1 =================
      case 'ch7_p1_s1_triangle_intro': {
        const y0 = T('Meet the Triangle: Vertices, Sides & Angles', PAL.sky); const bx = BX(y0, 40);
        const p = (t < 24 || t > 34) ? 0 : (t < 26 ? ez((t - 24) / 2) : t < 32 ? 1 : 1 - ez((t - 32) / 2));
        const M = makeFit([[0, 0], [1, 0], [0.38, 0.78]], bx.x, bx.y, bx.w, bx.h, 50);
        const a = M([0, 0]), b = M([1, 0]), c = M([0.38, 0.78 * (1 - p)]); const G = [(a[0] + b[0] + c[0]) / 3, (a[1] + b[1] + c[1]) / 3 - 1];
        if (p < 0.95) { prism(ctx, [a, b, c], PAL.sky, 1 - p, 16); angArc(ctx, a, b, c, 30, PAL.pink, 'angle A', 1 - p); angArc(ctx, b, c, a, 30, PAL.em, 'angle B', 1 - p); angArc(ctx, c, a, b, 26, PAL.amb, 'angle C', 1 - p); }
        else { stick3D(ctx, a, b, PAL.red, 6); }
        [a, b, c].forEach(P => dot(ctx, P, PAL.wh, 6)); vLabel(ctx, a, [G[0], G[1] - 30], 'A'); vLabel(ctx, b, [G[0], G[1] - 30], 'B'); txt(ctx, 'C', c[0], c[1] - 22, PAL.amb, 16);
        if (p < 0.05) { sLabel(ctx, a, b, G, 'side AB', PAL.wh, 14); sLabel(ctx, a, c, G, 'side AC', PAL.sky, 14); sLabel(ctx, b, c, G, 'side BC', PAL.pink, 14); sparkle(ctx, c[0] + 22, c[1] - 18, t); }
        foot2(p > 0.9 ? 'A, B, C on ONE line (collinear) -> NOT a triangle!' : '3 vertices  •  3 sides  •  3 angles', p > 0.9 ? PAL.red : PAL.em);
        break;
      }
      case 'ch7_p1_s2_equilateral_4cm': {
        const y0 = T('7.1: Equilateral Triangle (4 cm) — Compass Magic', PAL.amb);
        const r = sss(ctx, BX(y0, 36), 4, 4, 4, { full: true, col: PAL.amb, lab: ['4 cm', '4 cm', '4 cm'], pad: 34, T: 1.1 }, t);
        foot2(r.done ? 'C is 4 cm from A AND 4 cm from B  ->  AC = BC = AB = 4 cm' : 'Every point on a circle is the SAME distance from its centre', r.done ? PAL.em : PAL.sky, 16);
        break;
      }
      case 'ch7_p1_s3_scalene_4_5_6': {
        const y0 = T('7.2 SSS: Scalene Triangle (4, 5, 6 cm) — Fig 7.1-7.3', PAL.sky);
        const r = sss(ctx, BX(y0, 36), 4, 5, 6, { col: PAL.sky, lab: ['AB = 4 cm', 'AC = 5 cm', 'BC = 6 cm'] }, t);
        foot2(r.done ? 'Only ARCS are needed — not full circles!' : 'Arc 5 cm from A  •  Arc 6 cm from B', PAL.em, 16);
        break;
      }
      case 'ch7_p1_s4_construct_4_4_6': {
        const y0 = T('Construct (a): 4 cm, 4 cm, 6 cm  (Isosceles)', PAL.em);
        const r = sss(ctx, BX(y0, 36), 6, 4, 4, { col: PAL.em, lab: ['6 cm', '4 cm', '4 cm'] }, t);
        foot2('Equal 4 cm arcs meet right above the middle of AB', PAL.amb, 16);
        break;
      }
      case 'ch7_p1_s5_construct_3_4_5': {
        const y0 = T('Construct (b): 3, 4, 5 cm — a Hidden Right Angle!', PAL.pur);
        const r = sss(ctx, BX(y0, 36), 4, 3, 5, { col: PAL.pur, lab: ['4 cm', '3 cm', '5 cm'], right: true }, t);
        foot2(r.done ? 'Protractor check: angle A = 90°  (the 3-4-5 triangle)' : 'Arc 3 cm from A  •  Arc 5 cm from B', r.done ? PAL.amb : PAL.sky, 16);
        break;
      }
      case 'ch7_p1_s6_construct_1_5_5': {
        const y0 = T('Construct (c): 1 cm, 5 cm, 5 cm  (Tall Needle!)', PAL.pink);
        sss(ctx, { x: rx + rw * 0.18, y: y0, w: rw * 0.64, h: rh - (y0 - ry) - 36 }, 1, 5, 5, { col: PAL.pink, lab: ['1 cm', '5 cm', '5 cm'], pad: 30 }, t);
        foot2('Tiny 1 cm base + two tall 5 cm sides = sharp peak', PAL.amb, 16);
        break;
      }
      case 'ch7_p1_s7_construct_4_6_8': {
        const y0 = T('Construct (d): 4 cm, 6 cm, 8 cm  (Scalene)', PAL.or);
        sss(ctx, BX(y0, 36), 8, 4, 6, { col: PAL.or, lab: ['8 cm', '4 cm', '6 cm'] }, t);
        foot2('4 + 6 = 10 > 8  ->  the arcs cross cleanly', PAL.em, 16);
        break;
      }
      case 'ch7_p1_s8_construct_35_35_35': {
        const y0 = T('Construct (e): 3.5 cm Each — Equilateral', PAL.lime);
        sss(ctx, BX(y0, 36), 3.5, 3.5, 3.5, { col: PAL.lime, lab: ['3.5 cm', '3.5 cm', '3.5 cm'] }, t);
        foot2('Same compass opening (3.5 cm) for BOTH arcs', PAL.amb, 16);
        break;
      }
      case 'ch7_p1_s9_fig_p150_q1': {
        const y0 = T('Q1: Isosceles Triangles from a Circle', PAL.em); const bx = BX(y0, 40);
        const M = makeFit([[-1, -1], [1, 1]], bx.x, bx.y, bx.w, bx.h, 30); const O = M([0, 0]); const R = M.s;
        const g = ez(seg(t, 0.5, 2.5)); circ(ctx, O, R * g, PAL.sky);
        const aP = (35 + 18 * Math.sin(t * 0.6)) * D2R, aQ = (150 - 22 * Math.sin(t * 0.45)) * D2R;
        const Pp = M([Math.cos(aP), Math.sin(aP)]), Qp = M([Math.cos(aQ), Math.sin(aQ)]);
        const aR = (250 + 15 * Math.sin(t * 0.5)) * D2R, aS = (320) * D2R; const Rp = M([Math.cos(aR), Math.sin(aR)]), Sp = M([Math.cos(aS), Math.sin(aS)]);
        if (g >= 1) { prism(ctx, [O, Pp, Qp], PAL.em, ez(seg(t, 2.5, 3.6)), 12); prism(ctx, [O, Rp, Sp], PAL.pur, ez(seg(t, 3.6, 4.6)), 10);
          tick(ctx, O, Pp, 1); tick(ctx, O, Qp, 1); tick(ctx, O, Rp, 1); tick(ctx, O, Sp, 1);
          [Pp, Qp, Rp, Sp].forEach(P => dot(ctx, P, PAL.wh, 5)); txt(ctx, 'P', Pp[0] + 14, Pp[1] - 10, PAL.wh, 14); txt(ctx, 'Q', Qp[0] - 14, Qp[1] - 10, PAL.wh, 14); }
        dot(ctx, O, PAL.gold, 6); txt(ctx, 'O', O[0] + 14, O[1] + 14, PAL.gold, 14);
        foot2('OP = OQ = radius  ->  triangle OPQ is ALWAYS isosceles', PAL.em, 16);
        break;
      }
      case 'ch7_p1_s10_fig_p151_q2_two': {
        const y0 = T('Q2: Two Equal Circles -> Equilateral + Isosceles', PAL.amb); const bx = BX(y0, 40);
        const M = makeFit([[-1, -1], [2, 1]], bx.x, bx.y, bx.w, bx.h, 26); const R = M.s;
        const A = M([0, 0]), B = M([1, 0]), C = M([0.5, 0.866]), D = M([0.5, -0.866]);
        circ(ctx, A, R * ez(seg(t, 0.5, 2.2)), PAL.sky); circ(ctx, B, R * ez(seg(t, 1.5, 3.2)), PAL.pink);
        prism(ctx, [A, B, C], PAL.amb, ez(seg(t, 3.4, 4.4)), 12); prism(ctx, [A, B, D], PAL.sky, ez(seg(t, 4.4, 5.4)), 10);
        const th = (100 + 60 * Math.sin(t * 0.5)) * D2R; const C1 = M([1 + Math.cos(th), Math.sin(th)]);
        if (t > 5.6) { lineP(ctx, A, C1, 1, PAL.pur, 2.6); lineP(ctx, B, C1, 1, PAL.pur, 2.6); tick(ctx, B, C1, 2, PAL.pur); tick(ctx, A, B, 2, PAL.pur); dot(ctx, C1, PAL.pur, 5); txt(ctx, 'C1', C1[0] + 16, C1[1] - 8, PAL.pur, 13); }
        [A, B].forEach(P => dot(ctx, P, PAL.wh, 5.5)); dot(ctx, C, PAL.gold, 5.5); dot(ctx, D, PAL.sky, 5);
        txt(ctx, 'A', A[0] - 14, A[1], PAL.wh, 14); txt(ctx, 'B', B[0] + 14, B[1], PAL.wh, 14); txt(ctx, 'C', C[0], C[1] - 16, PAL.gold, 14); txt(ctx, 'D', D[0], D[1] + 16, PAL.sky, 14);
        foot2('ABC, ABD equilateral  •  A-B-C1 isosceles (BC1 = AB)', PAL.em, 15);
        break;
      }
      case 'ch7_p1_s11_fig_p151_q2_three': {
        const y0 = T('Q2: Three Equal Circles — A Web of Triangles', PAL.pur); const bx = BX(y0, 40);
        const M = makeFit([[-1, -1], [2, 1.866]], bx.x, bx.y, bx.w, bx.h, 20); const R = M.s;
        const A = M([0, 0]), B = M([1, 0]), C = M([0.5, 0.866]), D = M([0.5, -0.866]), E = M([1.5, 0.866]), F = M([-0.5, 0.866]);
        circ(ctx, A, R * ez(seg(t, 0.4, 2.0)), PAL.sky); circ(ctx, B, R * ez(seg(t, 1.2, 2.8)), PAL.pink); circ(ctx, C, R * ez(seg(t, 2.0, 3.6)), PAL.em);
        prism(ctx, [A, B, C], PAL.amb, ez(seg(t, 3.8, 4.8)), 12); prism(ctx, [A, B, D], PAL.sky, ez(seg(t, 4.8, 5.6)), 9);
        prism(ctx, [B, C, E], PAL.pink, ez(seg(t, 5.6, 6.4)), 9); prism(ctx, [A, C, F], PAL.em, ez(seg(t, 6.4, 7.2)), 9);
        [A, B, C].forEach(P => dot(ctx, P, PAL.wh, 5.5)); [D, E, F].forEach(P => dot(ctx, P, PAL.gold, 4.5));
        txt(ctx, 'A', A[0] - 14, A[1] + 4, PAL.wh, 14); txt(ctx, 'B', B[0] + 14, B[1] + 4, PAL.wh, 14); txt(ctx, 'C', C[0], C[1] - 16, PAL.wh, 14);
        foot2('Centres A, B, C are r apart -> 4 equilateral triangles!', PAL.em, 15);
        break;
      }

      // ================= PART 2 =================
      case 'ch7_p2_s1_impossible_348_236': {
        const y0 = T('Can ANY 3 Lengths Make a Triangle?', PAL.red); const h = (rh - (y0 - ry)) / 2;
        sticks(ctx, { x: rx, y: y0, w: rw, h: h }, 3, 4, 8, 'cm', t);
        sticks(ctx, { x: rx, y: y0 + h, w: rw, h: h }, 2, 3, 6, 'cm', Math.max(0, t - 2.5));
        break;
      }
      case 'ch7_p2_s2_tent_tree_pole': {
        const y0 = T('Tent -> Tree: Direct Path vs Roundabout via Pole', PAL.amb); const bx = BX(y0, 44);
        ctx.save(); const gnd = [[bx.x + 20, bx.y + bx.h - 20], [bx.x + bx.w - 60, bx.y + bx.h - 20], [bx.x + bx.w - 20, bx.y + 40], [bx.x + 60, bx.y + 40]];
        const gg = ctx.createLinearGradient(0, bx.y + 40, 0, bx.y + bx.h); gg.addColorStop(0, 'rgba(22,101,52,0.35)'); gg.addColorStop(1, 'rgba(21,128,61,0.55)');
        poly(ctx, gnd); ctx.fillStyle = gg; ctx.fill(); ctx.restore();
        const Tn = [bx.x + 90, bx.y + bx.h - 70], Po = [bx.x + bx.w * 0.42, bx.y + 95], Tr = [bx.x + bx.w - 95, bx.y + bx.h * 0.42];
        // paths
        lineP(ctx, Tn, Tr, ez(seg(t, 1, 2.5)), PAL.red, 4, [10, 7]);
        lineP(ctx, Tn, Po, ez(seg(t, 2.5, 3.5)), PAL.gold, 4); lineP(ctx, Po, Tr, ez(seg(t, 3.5, 4.5)), PAL.gold, 4);
        // tent
        ctx.save(); poly(ctx, [[Tn[0] - 34, Tn[1] + 18], [Tn[0] + 34, Tn[1] + 18], [Tn[0], Tn[1] - 30]]); const tg = ctx.createLinearGradient(Tn[0] - 34, 0, Tn[0] + 34, 0); tg.addColorStop(0, '#f97316'); tg.addColorStop(1, '#9a3412'); ctx.fillStyle = tg; ctx.fill();
        poly(ctx, [[Tn[0] - 8, Tn[1] + 18], [Tn[0] + 8, Tn[1] + 18], [Tn[0], Tn[1] - 4]]); ctx.fillStyle = '#1c1917'; ctx.fill(); ctx.restore();
        // pole
        stick3D(ctx, [Po[0], Po[1] + 18], [Po[0], Po[1] - 34], '#cbd5e1', 6); ctx.save(); ctx.fillStyle = PAL.red; poly(ctx, [[Po[0], Po[1] - 34], [Po[0] + 22, Po[1] - 27], [Po[0], Po[1] - 20]]); ctx.fill(); ctx.restore();
        // tree
        ctx.save(); ctx.fillStyle = '#78350f'; ctx.fillRect(Tr[0] - 6, Tr[1] - 6, 12, 32); [[0, -26, 24], [-16, -14, 18], [16, -14, 18]].forEach(([dx, dy, rr]) => { const g = ctx.createRadialGradient(Tr[0] + dx - 6, Tr[1] + dy - 6, 2, Tr[0] + dx, Tr[1] + dy, rr); g.addColorStop(0, '#86efac'); g.addColorStop(1, '#166534'); ctx.fillStyle = g; ctx.beginPath(); ctx.arc(Tr[0] + dx, Tr[1] + dy, rr, 0, 7); ctx.fill(); }); ctx.restore();
        txt(ctx, 'TENT', Tn[0], Tn[1] + 34, PAL.wh, 12); txt(ctx, 'POLE', Po[0], Po[1] + 32, PAL.wh, 12); txt(ctx, 'TREE', Tr[0], Tr[1] + 40, PAL.wh, 12);
        if (t > 2.5) hand(ctx, '30 (direct)', (Tn[0] + Tr[0]) / 2 + 20, (Tn[1] + Tr[1]) / 2 + 22, PAL.red, 17);
        if (t > 3.5) hand(ctx, '10', (Tn[0] + Po[0]) / 2 - 18, (Tn[1] + Po[1]) / 2, PAL.gold, 18);
        if (t > 4.5) hand(ctx, '15', (Po[0] + Tr[0]) / 2 + 10, (Po[1] + Tr[1]) / 2 - 16, PAL.gold, 18);
        if (t > 4.5) { const q = (t * 0.25) % 1; const W = q < 0.4 ? [L(Tn[0], Po[0], q / 0.4), L(Tn[1], Po[1], q / 0.4)] : [L(Po[0], Tr[0], (q - 0.4) / 0.6), L(Po[1], Tr[1], (q - 0.4) / 0.6)]; dot(ctx, W, PAL.gold, 7); sparkle(ctx, W[0], W[1] - 14, t); }
        foot2('Direct 30 > Roundabout 10 + 15 = 25  ->  IMPOSSIBLE!', PAL.red, 16);
        break;
      }
      case 'ch7_p2_s3_p154_q1': {
        const y0 = T('Balance Check: Short Sides vs Longest Side', PAL.sky); const h = (rh - (y0 - ry)) / 2;
        const scale = (cy, lv, rv, ll, rl) => { const cx = rx + rw / 2, w = rw * 0.66; const ang = Math.max(-0.26, Math.min(0.26, (rv - lv) * 0.12)) * ez(seg(t, 1, 3));
          ctx.save(); ctx.fillStyle = '#475569'; poly(ctx, [[cx - 26, cy + 70], [cx + 26, cy + 70], [cx, cy]]); ctx.fill();
          ctx.translate(cx, cy); ctx.rotate(ang); stick3D(ctx, [-w / 2, 0], [w / 2, 0], '#d97706', 8);
          [[-w / 2, ll, PAL.sky], [w / 2, rl, PAL.pink]].forEach(([px, lab, col]) => { ctx.save(); ctx.translate(px, 0); ctx.rotate(-ang);
            ctx.strokeStyle = '#94a3b8'; ctx.lineWidth = 1.5; ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(-24, 34); ctx.moveTo(0, 0); ctx.lineTo(24, 34); ctx.stroke();
            ctx.fillStyle = hexA(col, 0.35); ctx.strokeStyle = col; ctx.lineWidth = 2; ctx.beginPath(); ctx.ellipse(0, 36, 34, 8, 0, 0, Math.PI * 2); ctx.fill(); ctx.stroke();
            hand(ctx, lab, 0, 14, col, 17); ctx.restore(); });
          ctx.restore(); dot(ctx, [cx, cy], PAL.gold, 6); };
        scale(y0 + 60, 7, 8, '3 + 4 = 7', '8'); hand(ctx, '7 < 8 -> longest side WINS -> NO triangle', rx + rw / 2, y0 + h - 18, PAL.red, 15);
        scale(y0 + h + 60, 5, 6, '2 + 3 = 5', '6'); hand(ctx, '5 < 6 -> longest side WINS -> NO triangle', rx + rw / 2, y0 + 2 * h - 18, PAL.red, 15);
        break;
      }
      case 'ch7_p2_s4_p154_q2a': { const y0 = T('Q2(a): Village Roads 10 km, 10 km, 25 km', PAL.or); sticks(ctx, BX(y0), 10, 10, 25, 'km', t, 'road'); break; }
      case 'ch7_p2_s5_p154_q2b': { const y0 = T('Q2(b): Tiny Sticks 5 mm, 10 mm, 20 mm', PAL.pur); sticks(ctx, BX(y0), 5, 10, 20, 'mm', t, 'ruler'); break; }
      case 'ch7_p2_s6_p154_q2c': { const y0 = T('Q2(c): Measuring Tape 12 cm, 20 cm, 40 cm', PAL.amb); sticks(ctx, BX(y0), 12, 20, 40, 'cm', t, 'tape'); break; }
      case 'ch7_p2_s7_p154_q3_trythis': {
        const y0 = T('Sort a <= b <= c: Only ONE Check Needed!', PAL.em); const bx = BX(y0, 40);
        const sc = (bx.w - 120) / 9; const x0 = bx.x + 70; const rows = [[4, 'a', PAL.sky], [5, 'b', PAL.pink], [8, 'c', PAL.amb]];
        rows.forEach(([v, n, col], i) => { const yy = bx.y + 40 + i * 46; const p = ez(seg(t, 0.5 + i * 0.6, 1.3 + i * 0.6)); stick3D(ctx, [x0, yy], [x0 + v * sc * p, yy], col, 12); txt(ctx, `${n} = ${v}`, x0 - 36, yy, col, 14); });
        const checks = [['a < b + c  (4 < 13)', 'automatic', PAL.gr], ['b < a + c  (5 < 12)', 'automatic', PAL.gr], ['c < a + b  (8 < 9)', 'THE ONLY CHECK!', PAL.em]];
        checks.forEach(([s1, s2, col], i) => { const yy = bx.y + 200 + i * 34; if (t > 2.5 + i * 0.8) { hand(ctx, s1, bx.x + 40, yy, i === 2 ? PAL.em : PAL.wh, 16, 'left'); txt(ctx, s2, bx.x + bx.w - 30, yy, col, 12, 'right'); } });
        const yc = bx.y + 320; const pc = ez(seg(t, 5.5, 7)); if (pc > 0) { stick3D(ctx, [x0, yc], [x0 + 4 * sc * pc, yc], PAL.sky, 10); stick3D(ctx, [x0 + 4 * sc * pc, yc], [x0 + 9 * sc * pc, yc], PAL.pink, 10); stick3D(ctx, [x0, yc + 24], [x0 + 8 * sc * pc, yc + 24], PAL.amb, 10);
          txt(ctx, 'a + b = 9', x0 - 30, yc, PAL.wh, 11); txt(ctx, 'c = 8', x0 - 30, yc + 24, PAL.amb, 11); if (pc >= 1) hand(ctx, '+1 longer', x0 + 8.5 * sc, yc + 24, PAL.em, 14); }
        foot2('Two smallest together beat the largest -> triangle exists', PAL.em, 15);
        break;
      }
      case 'ch7_p2_s8_visualising_458': {
        const y0 = T('Fig 7.5: Circles on AB = 8 cm  (4 cm & 5 cm)', PAL.sky); const bx = BX(y0, 40);
        const M = makeFit([[-4, -5], [13, 5]], bx.x, bx.y, bx.w, bx.h, 18); const s = M.s;
        const A = M([0, 0]), B = M([8, 0]), X = M([4, 0]);
        circ(ctx, A, 4 * s * ez(seg(t, 0.6, 2.4)), PAL.sky); circ(ctx, B, 5 * s * ez(seg(t, 2.6, 4.4)), PAL.pink); lineP(ctx, A, B, 1, PAL.wh, 3);
        if (t > 2.4) { dot(ctx, X, PAL.sky, 5); txt(ctx, 'X', X[0], X[1] + 16, PAL.sky, 13); ctx.save(); ctx.strokeStyle = PAL.amb; ctx.lineWidth = 5; ctx.globalAlpha = 0.8; ctx.beginPath(); ctx.moveTo(X[0], X[1]); ctx.lineTo(B[0], B[1]); ctx.stroke(); ctx.restore(); hand(ctx, 'BX = 8 - 4 = 4', (X[0] + B[0]) / 2, X[1] + 22, PAL.amb, 14); }
        if (t > 4.6) { const x = (16 - 25 + 64) / 16, y = Math.sqrt(16 - x * x); const C = M([x, y]), D = M([x, -y]); prism(ctx, [A, B, C], PAL.em, ez(seg(t, 4.6, 5.8)), 12); glowRing(ctx, C, t); glowRing(ctx, D, t, PAL.gr); dot(ctx, C, PAL.gold, 5.5); dot(ctx, D, PAL.gr, 4.5); txt(ctx, 'C', C[0], C[1] - 18, PAL.gold, 14); }
        [A, B].forEach(P => dot(ctx, P, PAL.wh, 5.5)); txt(ctx, 'A', A[0] - 6, A[1] + 16, PAL.wh, 14); txt(ctx, 'B', B[0] + 8, B[1] + 16, PAL.wh, 14);
        foot2('Radius 5 > BX = 4  ->  circle B reaches past X  ->  2 meeting points', PAL.em, 15);
        break;
      }
      case 'ch7_p2_s9_p156_q1a': { const y0 = T('Q1(a): (2, 2, 5) — Circles Test', PAL.red); circlesCase(ctx, BX(y0), 5, 2, 2, t); break; }
      case 'ch7_p2_s10_p156_q1b': { const y0 = T('Q1(b): (3, 4, 6) — Hinged Sticks', PAL.em); sticks(ctx, BX(y0), 3, 4, 6, '', t); break; }
      case 'ch7_p2_s11_p156_q1c': { const y0 = T('Q1(c): (2, 4, 8) — Ruler Sticks', PAL.red); sticks(ctx, BX(y0), 2, 4, 8, '', t, 'ruler'); break; }
      case 'ch7_p2_s12_p156_q1d': { const y0 = T('Q1(d): (5, 5, 8) — Circles Meet!', PAL.em); circlesCase(ctx, BX(y0), 8, 5, 5, t, { ticks: true, col: PAL.pur }); break; }
      case 'ch7_p2_s13_p156_q1e': { const y0 = T('Q1(e): (10, 20, 25) — Big Sticks', PAL.em); sticks(ctx, BX(y0), 10, 20, 25, '', t); break; }
      case 'ch7_p2_s14_p156_q1f': { const y0 = T('Q1(f): (10, 20, 35) — Circles Test', PAL.red); circlesCase(ctx, BX(y0), 35, 10, 20, t); break; }
      case 'ch7_p2_s15_p156_q1g': {
        const y0 = T('Q1(g): (24, 26, 28) — Nearly Equilateral!', PAL.em);
        sss(ctx, BX(y0, 40), 28, 24, 26, { col: PAL.em, lab: ['28', '24', '26'], T: 0.8 }, t);
        foot2('24 + 26 = 50 > 28  ->  YES, a triangle!', PAL.em);
        break;
      }

      // ================= PART 3 =================
      case 'ch7_p3_s1_three_circle_cases': {
        const y0 = T('3 Cases: Touch  •  Gap  •  Intersect', PAL.pur); const h = (rh - (y0 - ry)) / 3;
        circlesCase(ctx, { x: rx, y: y0, w: rw, h: h }, 5, 2, 3, t, { msg: 'Case 1: 2 + 3 = 5 -> TOUCH (flat)', fs: 14, pad: 14 });
        circlesCase(ctx, { x: rx, y: y0 + h, w: rw, h: h }, 6, 2, 3, t, { msg: 'Case 2: 2 + 3 < 6 -> GAP', fs: 14, pad: 14, t0: 2 });
        circlesCase(ctx, { x: rx, y: y0 + 2 * h, w: rw, h: h }, 8, 4, 5, t, { msg: 'Case 3: 4 + 5 > 8 -> TRIANGLE!', fs: 14, pad: 14, t0: 4 });
        break;
      }
      case 'ch7_p3_s2_p159_q1a': {
        const y0 = T('Q1(a): (1, 100, 100) — The Needle Triangle', PAL.pur);
        const r = sss(ctx, { x: rx + rw * 0.25, y: y0, w: rw * 0.5, h: rh - (y0 - ry) - 40 }, 1, 100, 100, { col: PAL.pur, lab: ['1', '100', '100'], pad: 24 }, t);
        if (t > 2) { ctx.save(); ctx.strokeStyle = PAL.gold; ctx.lineWidth = 2; ctx.beginPath(); ctx.arc(rx + rw * 0.84, r.a[1] - 70, 44, 0, Math.PI * 2); ctx.stroke(); ctx.restore();
          stick3D(ctx, [rx + rw * 0.84 - 26, r.a[1] - 52], [rx + rw * 0.84 + 26, r.a[1] - 52], PAL.wh, 5); lineP(ctx, [rx + rw * 0.84 - 26, r.a[1] - 52], [rx + rw * 0.84 - 6, r.a[1] - 110], 1, PAL.pur, 3); lineP(ctx, [rx + rw * 0.84 + 26, r.a[1] - 52], [rx + rw * 0.84 + 6, r.a[1] - 110], 1, PAL.pur, 3);
          txt(ctx, 'ZOOM: base = 1', rx + rw * 0.84, r.a[1] - 128, PAL.gold, 11); }
        foot2('1 + 100 = 101 > 100  ->  YES (very thin triangle)', PAL.em, 16);
        break;
      }
      case 'ch7_p3_s3_p159_q1b': { const y0 = T('Q1(b): (3, 6, 9) — The Equality Trap!', PAL.red); circlesCase(ctx, BX(y0), 9, 3, 6, t, { msg: '3 + 6 = 9 (NOT > 9): touch on a line -> NO triangle' }); break; }
      case 'ch7_p3_s4_p159_q1c': { const y0 = T('Q1(c): (1, 1, 5) — Far Apart Circles', PAL.red); circlesCase(ctx, BX(y0), 5, 1, 1, t); break; }
      case 'ch7_p3_s5_p159_q1d': { const y0 = T('Q1(d): (5, 10, 12) — Overlapping Circles', PAL.em); circlesCase(ctx, BX(y0), 12, 5, 10, t, { col: PAL.sky }); break; }
      case 'ch7_p3_s6_p159_q2': {
        const y0 = T('Q2: Equilateral (50, 50, 50) & ANY Side s', PAL.amb); const bx = BX(y0, 40);
        const sNow = 2 + 1.0 * Math.sin(t * 0.7);
        const M = makeFit([[0, 0], [3, 0], [1.5, 2.6]], bx.x, bx.y, bx.w, bx.h, 40);
        [1, 2, 3].forEach((sz, i) => { const a = M([1.5 - sz / 2, 0]), b = M([1.5 + sz / 2, 0]), c = M([1.5, sz * 0.866]); poly(ctx, [a, b, c]); ctx.save(); ctx.strokeStyle = hexA(PAL.gr, 0.35); ctx.setLineDash([5, 5]); ctx.lineWidth = 1.5; ctx.stroke(); ctx.restore(); });
        const a = M([1.5 - sNow / 2, 0]), b = M([1.5 + sNow / 2, 0]), c = M([1.5, sNow * 0.866]); prism(ctx, [a, b, c], PAL.amb, 1, 14);
        tick(ctx, a, b, 1); tick(ctx, a, c, 1); tick(ctx, b, c, 1); sparkle(ctx, c[0] + 20, c[1] - 14, t);
        hand(ctx, `s = ${(sNow * 25).toFixed(0)}`, (a[0] + b[0]) / 2, a[1] + 22, PAL.amb, 16);
        foot2('s + s = 2s > s  ->  ALWAYS a triangle, for every s!', PAL.em, 16);
        break;
      }
      case 'ch7_p3_s7_p159_q3a': { const y0 = T('Q3(a): Sides 1 & 100 -> Third Side x?', PAL.em); rangeLine(ctx, BX(y0), 1, 100, [99.4, 99.5, 100, 100.5, 100.7], t); break; }
      case 'ch7_p3_s8_p159_q3b': { const y0 = T('Q3(b): Sides 5 & 5 -> Third Side x?', PAL.sky); rangeLine(ctx, BX(y0), 5, 5, [1, 3, 4, 4.9, 5], t); break; }
      case 'ch7_p3_s9_p159_q3c': { const y0 = T('Q3(c): Sides 3 & 7 -> Third Side x?', PAL.pur); rangeLine(ctx, BX(y0), 3, 7, [5, 6, 6.4, 7, 8], t); break; }

      // ================= PART 4 =================
      case 'ch7_p4_s1_sas_concept': { const y0 = T('SAS: AB = 5 cm, angle A = 45°, AC = 4 cm', PAL.em); sas(ctx, BX(y0, 36), 5, 4, 45, t, { col: PAL.em }); foot2('Side – included Angle – Side  ->  ONE unique triangle', PAL.amb, 16); break; }
      case 'ch7_p4_s2_p161_q1a': { const y0 = T('SAS Q1(a): 7 cm, 75°, 3 cm', PAL.sky); sas(ctx, BX(y0, 36), 7, 3, 75, t, { col: PAL.sky }); foot2('Protractor 75° at A, then mark 3 cm', PAL.amb, 16); break; }
      case 'ch7_p4_s3_p161_q1b': { const y0 = T('SAS Q1(b): 6 cm, 25°, 3 cm  (Sharp!)', PAL.pink); sas(ctx, BX(y0, 36), 6, 3, 25, t, { col: PAL.pink }); foot2('A very thin, sharp triangle', PAL.amb, 16); break; }
      case 'ch7_p4_s4_p161_q1c': { const y0 = T('SAS Q1(c): 8 cm, 120°, 3 cm  (Obtuse!)', PAL.or); sas(ctx, BX(y0, 36), 8, 3, 120, t, { col: PAL.or }); foot2('120° arm leans BACK over the base', PAL.amb, 16); break; }
      case 'ch7_p4_s5_p161_mathtalk': {
        const y0 = T('Math Talk: Open the Hinge to 180°...', PAL.red); const bx = BX(y0, 40);
        const th = 20 + 160 * (0.5 - 0.5 * Math.cos(t * 0.55)); const M = makeFit([[-3, 0], [7, 0], [0, 3], [-3, 3]], bx.x, bx.y, bx.w, bx.h, 40);
        const a = M([0, 0]), b = M([7, 0]), c = M([3 * Math.cos(th * D2R), 3 * Math.sin(th * D2R)]);
        if (th < 177) { prism(ctx, [a, b, c], PAL.sky, 1, 12); angArc(ctx, a, b, c, 32, PAL.amb, th.toFixed(0) + '°', 1); }
        else { stick3D(ctx, c, b, PAL.red, 6); }
        stick3D(ctx, a, b, '#d97706', 8); stick3D(ctx, a, c, PAL.sky, 8); dot(ctx, a, PAL.gold, 7);
        hand(ctx, '7 cm', (a[0] + b[0]) / 2, a[1] + 24, PAL.amb, 15); hand(ctx, '3 cm', (a[0] + c[0]) / 2 - 10, (a[1] + c[1]) / 2 - 16, PAL.sky, 15);
        foot2(th >= 177 ? '180° -> both sides on ONE line -> NO triangle!' : 'Triangle exists while 0° < angle < 180°', th >= 177 ? PAL.red : PAL.em, 16);
        break;
      }
      case 'ch7_p4_s6_asa_concept': { const y0 = T('ASA: AB = 5 cm, A = 45°, B = 80°', PAL.pur); asa(ctx, BX(y0, 36), 5, 45, 80, t, { col: PAL.pur }); foot2('Two rays shoot up and MEET at C', PAL.amb, 16); break; }
      case 'ch7_p4_s7_p162_q1a': { const y0 = T('ASA Q1(a): 75°, 5 cm, 75°', PAL.em); asa(ctx, BX(y0, 36), 5, 75, 75, t, { col: PAL.em }); foot2('Equal base angles -> isosceles (C = 30°)', PAL.amb, 16); break; }
      case 'ch7_p4_s8_p162_q1b': { const y0 = T('ASA Q1(b): 25°, 3 cm, 60°', PAL.sky); asa(ctx, BX(y0, 36), 3, 25, 60, t, { col: PAL.sky }); foot2('25° + 60° = 85° < 180°  ->  C = 95°', PAL.amb, 16); break; }
      case 'ch7_p4_s9_p162_q1c': { const y0 = T('ASA Q1(c): 120°, 6 cm, 30°', PAL.or); asa(ctx, BX(y0, 36), 6, 120, 30, t, { col: PAL.or }); foot2('120° + 30° = 150° < 180°  ->  C = 30°', PAL.amb, 16); break; }
      case 'ch7_p4_s10_angle_feasibility': {
        const y0 = T('A = 40°: When Do the Rays STOP Meeting?', PAL.red); const bx = BX(y0);
        const B1 = 60 + 110 * (0.5 - 0.5 * Math.cos(t * 0.5)); const top = { x: bx.x, y: bx.y, w: bx.w, h: bx.h * 0.55 };
        const M = makeFit([[0, 0], [1, 0], [-0.1, 1.1], [1.6, 1.1]], top.x, top.y, top.w, top.h, 30);
        ctx.save(); ctx.beginPath(); ctx.rect(top.x, top.y, top.w, top.h); ctx.clip();
        const a = M([0, 0]), b = M([1, 0]); const len = 2.4;
        const ra = M([len * Math.cos(40 * D2R), len * Math.sin(40 * D2R)]), rb = M([1 + len * Math.cos((180 - B1) * D2R), len * Math.sin((180 - B1) * D2R)]);
        if (40 + B1 < 180) { const Cg = 180 - 40 - B1; const AC = Math.sin(B1 * D2R) / Math.sin(Cg * D2R); const c = M([AC * Math.cos(40 * D2R), AC * Math.sin(40 * D2R)]); prism(ctx, [a, b, c], PAL.em, 1, 10); dot(ctx, c, PAL.gold, 5); }
        lineP(ctx, a, ra, 1, PAL.sky, 3); lineP(ctx, b, rb, 1, PAL.pink, 3); lineP(ctx, a, b, 1, PAL.wh, 3); ctx.restore();
        angArc(ctx, a, b, ra, 28, PAL.sky, '40°', 1); angArc(ctx, b, a, rb, 28, PAL.pink, B1.toFixed(0) + '°', 1);
        const sum = 40 + B1; hand(ctx, sum < 177 ? 'Rays meet -> triangle' : (sum <= 183 ? 'B = 140°: rays PARALLEL -> never meet' : 'Rays spread apart -> never meet'), bx.x + bx.w / 2, top.y + top.h + 8, sum < 177 ? PAL.em : PAL.red, 16);
        angleDial(ctx, bx.x + bx.w / 2, bx.y + bx.h - 40, Math.min(bx.w * 0.3, bx.h * 0.26), [[40, PAL.sky], [Math.round(B1), PAL.pink]], 99);
        break;
      }
      case 'ch7_p4_s11_p163_q1a': { const y0 = T('Q1(a): A = 30° — Angle Budget Left: 150°', PAL.sky); budget(ctx, BX(y0), 30, [50, 90], [150, 170], t); break; }
      case 'ch7_p4_s12_p163_q1b': { const y0 = T('Q1(b): A = 70° — Angle Budget Left: 110°', PAL.em); budget(ctx, BX(y0), 70, [60, 80], [120, 140], t); break; }
      case 'ch7_p4_s13_p163_q1c': { const y0 = T('Q1(c): A = 54° — Angle Budget Left: 126°', PAL.pur); budget(ctx, BX(y0), 54, [90, 64], [134, 154], t); break; }
      case 'ch7_p4_s14_p163_q1d': { const y0 = T('Q1(d): A = 144° — Only 36° Left!', PAL.or); budget(ctx, BX(y0), 144, [20, 35], [36, 90], t); break; }
      case 'ch7_p4_s15_p163_q2a': { const y0 = T('Q2(a): (35°, 150°) — Will They Meet?', PAL.red); pairFeas(ctx, BX(y0), 35, 150, t); break; }
      case 'ch7_p4_s16_p163_q2b': { const y0 = T('Q2(b): (70°, 30°) — Will They Meet?', PAL.em); pairFeas(ctx, BX(y0), 70, 30, t); break; }
      case 'ch7_p4_s17_p163_q2c': { const y0 = T('Q2(c): (90°, 85°) — Will They Meet?', PAL.em); pairFeas(ctx, BX(y0), 90, 85, t); break; }
      case 'ch7_p4_s18_p163_q2d': { const y0 = T('Q2(d): (50°, 150°) — Will They Meet?', PAL.red); pairFeas(ctx, BX(y0), 50, 150, t); break; }

      // ================= PART 5 =================
      case 'ch7_p5_s1_parallel_3rd_angle': { const y0 = T('Fig 7.6: Parallel Line XY Reveals Angle A', PAL.amb); parProof(ctx, BX(y0), 50, 70, t, PAL.sky); break; }
      case 'ch7_p5_s2_p165_q1a': { const y0 = T('Q1(a): B = 36°, C = 72°  ->  A = ?', PAL.pink); parProof(ctx, BX(y0), 36, 72, t, PAL.pink); break; }
      case 'ch7_p5_s3_p165_q1b': { const y0 = T('Q1(b): B = 150°, C = 15°  ->  A = ?', PAL.or); parProof(ctx, BX(y0), 150, 15, t, PAL.or); break; }
      case 'ch7_p5_s4_p165_q1c': { const y0 = T('Q1(c): B = 90°, C = 30°  ->  A = ?', PAL.em); parProof(ctx, BX(y0), 90, 30, t, PAL.em); break; }
      case 'ch7_p5_s5_p165_q1d': { const y0 = T('Q1(d): B = 75°, C = 45°  ->  A = ?', PAL.pur); parProof(ctx, BX(y0), 75, 45, t, PAL.pur); break; }
      case 'ch7_p5_s6_p165_q2': {
        const y0 = T('Q2: 70°+70°+70°?  •  Two 70°s  •  All Equal', PAL.red); const bx = BX(y0); const h = bx.h / 3;
        angleDial(ctx, bx.x + bx.w / 2, bx.y + h - 30, Math.min(h * 0.56, bx.w * 0.23), [[70, PAL.sky], [70, PAL.pink], [70, PAL.em]], t, 0.6);
        const tri = (yy, A1, B1, col, lab) => { const C1 = 180 - A1 - B1; const AC = Math.sin(B1 * D2R) / Math.sin(C1 * D2R); const M = makeFit([[0, 0], [1, 0], [AC * Math.cos(A1 * D2R), AC * Math.sin(A1 * D2R)]], bx.x + 20, yy, bx.w * 0.5, h - 18, 22);
          const a = M([0, 0]), b = M([1, 0]), c = M([AC * Math.cos(A1 * D2R), AC * Math.sin(A1 * D2R)]); prism(ctx, [a, b, c], col, ez(seg(t, 4, 5.5)), 12);
          angArc(ctx, a, b, c, 18, PAL.sky, A1 + '°'); angArc(ctx, b, c, a, 18, PAL.pink, B1 + '°'); angArc(ctx, c, a, b, 16, PAL.gold, C1 + '°'); hand(ctx, lab, bx.x + bx.w * 0.76, yy + h / 2, col, 16); };
        tri(bx.y + h + 12, 70, 70, PAL.or, 'Two 70°s -> 3rd = 40°'); tri(bx.y + 2 * h + 8, 60, 60, PAL.em, 'All equal: 3x = 180°, x = 60°');
        break;
      }
      case 'ch7_p5_s7_p165_q3': {
        const y0 = T('Q3: A = 50°, B = C  ->  2x = 130°, x = 65°', PAL.em); const bx = BX(y0, 40);
        const AC = Math.sin(65 * D2R) / Math.sin(50 * D2R); const M = makeFit([[0, 0], [1, 0], [0.5, AC * Math.cos(25 * D2R)]], bx.x, bx.y, bx.w, bx.h, 50);
        const b = M([0, 0]), c = M([1, 0]), a = M([0.5, AC * Math.cos(25 * D2R)]); prism(ctx, [b, c, a], PAL.em, ez(seg(t, 0.3, 2)), 14);
        angArc(ctx, a, b, c, 30, PAL.gold, '50°', ez(seg(t, 2, 3))); angArc(ctx, b, c, a, 34, PAL.sky, t > 6 ? '65°' : 'x', ez(seg(t, 3, 4))); angArc(ctx, c, a, b, 34, PAL.pink, t > 6 ? '65°' : 'x', ez(seg(t, 4, 5)));
        tick(ctx, a, b, 1); tick(ctx, a, c, 1); [a, b, c].forEach(P => dot(ctx, P, PAL.wh, 5));
        txt(ctx, 'A', a[0], a[1] - 22, PAL.wh, 15); txt(ctx, 'B', b[0] - 14, b[1] + 12, PAL.wh, 15); txt(ctx, 'C', c[0] + 14, c[1] + 12, PAL.wh, 15);
        foot2('50° + x + x = 180°  ->  x = 65°', PAL.em);
        break;
      }
      case 'ch7_p5_s8_angle_sum_proof_fold': {
        const y0 = T('Angle Sum = 180°: Live Paper-Folding Proof', PAL.amb); const bx = BX(y0, 40);
        const M = makeFit([[0, 0], [1, 0], [0.36, 0.64]], bx.x, bx.y, bx.w, bx.h, 50);
        const b = M([0, 0]), c = M([1, 0]), a = M([0.36, 0.64]); const D = [a[0], b[1]];
        const X = [bx.x + 20, a[1]], Y = [bx.x + bx.w - 20, a[1]];
        prism(ctx, [a, b, c], PAL.sky, 0.6, 12); lineP(ctx, X, Y, 1, hexA(PAL.amb, 0.7), 2, [8, 6]); txt(ctx, 'X', X[0] + 6, X[1] - 12, PAL.amb, 12); txt(ctx, 'Y', Y[0] - 6, Y[1] - 12, PAL.amb, 12);
        const iA = interior(a, b, c), iB = interior(b, c, a), iC = interior(c, a, b);
        const cyc = t % 12; const q = cyc < 2 ? 0 : cyc < 5 ? ez((cyc - 2) / 3) : cyc < 9 ? 1 : cyc < 11 ? 1 - ez((cyc - 9) / 2) : 0;
        const tgt = { C: [0, iC[1]], A: [iC[1], iA[1]], B: [iC[1] + iA[1], iB[1]] };
        const mv = (V, orig, tg, col) => { let ds = tg[0] - orig[0]; while (ds > 180) ds -= 360; while (ds < -180) ds += 360; const P = [L(V[0], D[0], q), L(V[1], D[1], q)]; wedge(ctx, P, orig[0] + ds * q, orig[1], 40, col, 0.7); };
        mv(c, iC, tgt.C, PAL.pink); mv(a, iA, tgt.A, PAL.gold); mv(b, iB, tgt.B, PAL.em);
        [a, b, c].forEach(P => dot(ctx, P, PAL.wh, 4.5)); txt(ctx, 'A', a[0], a[1] - 18, PAL.wh, 14); txt(ctx, 'B', b[0] - 14, b[1] + 10, PAL.wh, 14); txt(ctx, 'C', c[0] + 14, c[1] + 10, PAL.wh, 14);
        if (q > 0.95) { ctx.save(); ctx.strokeStyle = PAL.em; ctx.lineWidth = 3; ctx.beginPath(); ctx.arc(D[0], D[1], 52, Math.PI, 2 * Math.PI); ctx.stroke(); ctx.restore(); hand(ctx, '180° straight line!', D[0], D[1] - 66, PAL.em, 16); }
        foot2('Fold all 3 corners together -> they fill a straight angle', PAL.amb, 16);
        break;
      }
      case 'ch7_p5_s9_pyq_ratio_angles': {
        const y0 = T('★ PYQ: Angles in Ratio 1 : 2 : 3', PAL.amb); const bx = BX(y0); const h = bx.h * 0.5;
        const cx = bx.x + bx.w / 2, cy = bx.y + h - 10, r = Math.min(h - 40, bx.w * 0.33);
        ctx.save(); ctx.fillStyle = 'rgba(30,41,59,0.55)'; ctx.beginPath(); ctx.moveTo(cx - r, cy); ctx.arc(cx, cy, r, Math.PI, 2 * Math.PI); ctx.closePath(); ctx.fill(); ctx.restore();
        const cols = [PAL.sky, PAL.pink, PAL.pink, PAL.em, PAL.em, PAL.em];
        for (let i = 0; i < 6; i++) { const p = ez(seg(t, 0.8 + i * 0.4, 1.2 + i * 0.4)); if (p > 0) wedge(ctx, [cx, cy], i * 30, 30 * p, r * 0.9, cols[i], 0.6); }
        txt(ctx, '1x', cx + Math.cos(-15 * D2R) * r * 0.6, cy + Math.sin(-15 * D2R) * r * 0.6, '#0b1020', 13); txt(ctx, '2x', cx + Math.cos(-60 * D2R) * r * 0.6, cy + Math.sin(-60 * D2R) * r * 0.6, '#0b1020', 13); txt(ctx, '3x', cx + Math.cos(-135 * D2R) * r * 0.6, cy + Math.sin(-135 * D2R) * r * 0.6, '#0b1020', 13);
        hand(ctx, '6 equal parts of 180°  ->  x = 30°', cx, cy + 22, PAL.amb, 16);
        const M = makeFit([[0, 0], [Math.sqrt(3), 0], [0, 1]], bx.x + 40, bx.y + h + 20, bx.w - 80, h - 40, 26); const a = M([0, 0]), b = M([Math.sqrt(3), 0]), c = M([0, 1]);
        prism(ctx, [a, b, c], PAL.em, ez(seg(t, 4, 5.5)), 12); rightMark(ctx, a, b, c, 14, PAL.amb);
        angArc(ctx, b, a, c, 30, PAL.sky, '30°', ez(seg(t, 5, 6))); angArc(ctx, c, a, b, 22, PAL.pink, '60°', ez(seg(t, 5.5, 6.5))); txt(ctx, '90°', a[0] - 22, a[1] - 18, PAL.em, 13);
        break;
      }
      case 'ch7_p5_s10_exterior_angles': {
        const y0 = T('Exterior Angle ACD = A + B  (50° + 60° = 110°)', PAL.amb); const bx = BX(y0, 40);
        const BA = Math.sin(70 * D2R) / Math.sin(50 * D2R); const A = [BA * Math.cos(60 * D2R), BA * Math.sin(60 * D2R)];
        const M = makeFit([[0, 0], [1.7, 0], A], bx.x, bx.y, bx.w, bx.h, 44); const b = M([0, 0]), c = M([1, 0]), d = M([1.7, 0]), a = M(A);
        prism(ctx, [a, b, c], PAL.sky, ez(seg(t, 0.3, 1.8)), 12); lineP(ctx, c, d, ez(seg(t, 1.8, 2.8)), PAL.wh, 2.6, [8, 6]);
        const iA = interior(a, b, c), iB = interior(b, c, a);
        wedge(ctx, a, iA[0], iA[1], 30, PAL.gold, 0.6); wedge(ctx, b, iB[0], iB[1], 34, PAL.pink, 0.6);
        txt(ctx, '50°', a[0], a[1] + 46, PAL.gold, 13); txt(ctx, '60°', b[0] + 52, b[1] - 14, PAL.pink, 13);
        const q = ez(seg(t, 4, 7));
        wedge(ctx, [L(b[0], c[0], q), L(b[1], c[1], q)], 0, 60, 46, PAL.pink, 0.55);
        let ds = 60 - iA[0]; while (ds > 180) ds -= 360; while (ds < -180) ds += 360; wedge(ctx, [L(a[0], c[0], q), L(a[1], c[1], q)], iA[0] + ds * q, 50, 46, PAL.gold, 0.55);
        if (q >= 1) { ctx.save(); ctx.strokeStyle = PAL.em; ctx.lineWidth = 3; ctx.beginPath(); ctx.arc(c[0], c[1], 58, -110 * D2R, 0); ctx.stroke(); ctx.restore(); hand(ctx, '110°', c[0] + 52, c[1] - 58, PAL.em, 18); }
        [a, b, c].forEach(P => dot(ctx, P, PAL.wh, 5)); dot(ctx, d, PAL.gr, 4);
        txt(ctx, 'A', a[0], a[1] - 18, PAL.wh, 14); txt(ctx, 'B', b[0] - 14, b[1] + 10, PAL.wh, 14); txt(ctx, 'C', c[0], c[1] + 18, PAL.wh, 14); txt(ctx, 'D', d[0] + 12, d[1] + 10, PAL.gr, 14);
        foot2('Corners A and B slide into the exterior angle exactly!', PAL.amb, 16);
        break;
      }

      // ================= PART 6 =================
      case 'ch7_p6_s1_altitudes_concept': {
        const y0 = T('Altitudes: Inside (Acute) vs Outside (Obtuse)', PAL.sky); const bx = BX(y0); const h = bx.h / 2;
        { const M = makeFit([[0, 0], [1, 0], [0.4, 0.75]], bx.x, bx.y, bx.w, h - 20, 30); const a = M([0.4, 0.75]), b = M([0, 0]), c = M([1, 0]); prism(ctx, [a, b, c], PAL.em, 1, 10);
          [[a, b, c, PAL.gold], [b, c, a, PAL.sky], [c, a, b, PAL.pink]].forEach(([V, P, Q, col], i) => { const F = foot(V, P, Q); lineP(ctx, V, F, ez(seg(t, 1 + i, 2 + i)), col, 2.4, [6, 4]); if (t > 2 + i) rightMark(ctx, F, V, P, 9, col); });
          hand(ctx, 'Acute: all 3 altitudes INSIDE', bx.x + bx.w / 2, bx.y + h - 8, PAL.em, 15); }
        { const M = makeFit([[-0.9, 0], [1, 0], [-0.55, 0.6]], bx.x, bx.y + h, bx.w, h - 24, 30); const B = M([0, 0]), C = M([1, 0]), A = M([-0.55, 0.6]), E = M([-0.9, 0]), F = M([-0.55, 0]);
          prism(ctx, [A, B, C], PAL.or, 1, 10); lineP(ctx, B, E, ez(seg(t, 4, 5)), PAL.wh, 2, [8, 6]); lineP(ctx, A, F, ez(seg(t, 5, 6.5)), PAL.gold, 3, [6, 4]); if (t > 6.5) { rightMark(ctx, F, A, C, 10, PAL.gold); dot(ctx, F, PAL.gold, 5); txt(ctx, 'D', F[0], F[1] + 16, PAL.gold, 13); }
          [A, B, C].forEach(P => dot(ctx, P, PAL.wh, 4.5)); txt(ctx, 'A', A[0], A[1] - 16, PAL.wh, 13); txt(ctx, 'B', B[0] + 4, B[1] + 16, PAL.wh, 13); txt(ctx, 'C', C[0] + 12, C[1] + 10, PAL.wh, 13);
          hand(ctx, 'Obtuse: altitude AD falls OUTSIDE!', bx.x + bx.w / 2, bx.y + 2 * h - 10, PAL.red, 15); }
        break;
      }
      case 'ch7_p6_s2_setsquare_ruler_alt': {
        const y0 = T('Slide the Set Square to Draw Altitude AD', PAL.em); const bx = BX(y0, 40);
        const M = makeFit([[0, 0], [1, 0], [0.62, 0.7]], bx.x, bx.y + 10, bx.w, bx.h - 50, 50); const b = M([0, 0]), c = M([1, 0]), a = M([0.62, 0.7]); const F = [a[0], b[1]];
        prism(ctx, [a, b, c], PAL.sky, 1, 10);
        ctx.save(); const rg = ctx.createLinearGradient(0, b[1] + 4, 0, b[1] + 28); rg.addColorStop(0, '#f3d9a4'); rg.addColorStop(1, '#a16207'); ctx.fillStyle = rg; ctx.fillRect(bx.x + 16, b[1] + 4, bx.w - 32, 24);
        ctx.strokeStyle = '#1e293b'; ctx.lineWidth = 1; for (let xx = bx.x + 20; xx < bx.x + bx.w - 20; xx += 10) { ctx.beginPath(); ctx.moveTo(xx, b[1] + 4); ctx.lineTo(xx, b[1] + ((xx - bx.x) % 50 < 10 ? 14 : 9)); ctx.stroke(); } ctx.restore();
        const q = ez(seg(t, 1.5, 5)); const sx = L(bx.x + 40, F[0], q); const hh = (b[1] - a[1]) * 1.15, ww = hh * 0.7;
        ctx.save(); poly(ctx, [[sx + 8, b[1] - 6], [sx + 8, b[1] - 6 - hh], [sx + 8 + ww, b[1] - 6]]); ctx.fillStyle = 'rgba(52,211,153,0.10)'; ctx.fill();
        poly(ctx, [[sx, b[1]], [sx, b[1] - hh], [sx + ww, b[1]]]); const sg = ctx.createLinearGradient(sx, 0, sx + ww, 0); sg.addColorStop(0, 'rgba(52,211,153,0.40)'); sg.addColorStop(1, 'rgba(52,211,153,0.12)'); ctx.fillStyle = sg; ctx.fill(); ctx.strokeStyle = PAL.em; ctx.lineWidth = 2.4; ctx.stroke();
        poly(ctx, [[sx + ww * 0.18, b[1] - hh * 0.18], [sx + ww * 0.18, b[1] - hh * 0.62], [sx + ww * 0.52, b[1] - hh * 0.18]]); ctx.strokeStyle = hexA(PAL.em, 0.6); ctx.lineWidth = 1.5; ctx.stroke(); ctx.restore();
        lineP(ctx, a, F, ez(seg(t, 5.5, 7)), PAL.gold, 3.2); if (t > 7) { rightMark(ctx, F, a, c, 11, PAL.gold); dot(ctx, F, PAL.gold, 5); txt(ctx, 'D', F[0] + 12, F[1] - 10, PAL.gold, 14); }
        [a, b, c].forEach(P => dot(ctx, P, PAL.wh, 5)); txt(ctx, 'A', a[0], a[1] - 18, PAL.wh, 15); txt(ctx, 'B', b[0] - 14, b[1] - 10, PAL.wh, 15); txt(ctx, 'C', c[0] + 14, c[1] - 10, PAL.wh, 15);
        foot2(q < 1 ? 'Ruler stays fixed... set square slides along it' : 'Vertical edge touches A -> draw AD ⊥ BC', PAL.amb, 16);
        break;
      }
      case 'ch7_p6_s3_types_of_triangles': {
        const y0 = T('7.5: 3 Types by Sides  +  3 Types by Angles', PAL.amb); const bx = BX(y0); const cw = bx.w / 3, ch = (bx.h - 30) / 2;
        const items = [[[[0, 0], [1, 0], [0.5, 0.866]], 'Equilateral', PAL.sky, 'eq'], [[[0, 0], [1, 0], [0.5, 1.2]], 'Isosceles', PAL.pink, 'iso'], [[[0, 0], [1, 0], [0.28, 0.7]], 'Scalene', PAL.em, ''],
          [[[0, 0], [1, 0], [0.45, 0.8]], 'Acute', PAL.lime, ''], [[[0, 0], [1, 0], [0, 0.8]], 'Right', PAL.amb, 'right'], [[[0, 0], [1, 0], [-0.4, 0.5]], 'Obtuse', PAL.or, 'obt']];
        txt(ctx, 'BY SIDES', bx.x + bx.w / 2, bx.y + 8, PAL.gr, 11); txt(ctx, 'BY ANGLES', bx.x + bx.w / 2, bx.y + ch + 22, PAL.gr, 11);
        items.forEach(([pts, nm, col, k], i) => { const cx0 = bx.x + (i % 3) * cw, cy0 = bx.y + 16 + Math.floor(i / 3) * (ch + 14); const bob = Math.sin(t * 1.4 + i) * 3;
          const M = makeFit(pts, cx0, cy0 + bob, cw, ch - 26, 22); const P = pts.map(M); prism(ctx, P, col, ez(seg(t, 0.5 + i * 0.6, 1.2 + i * 0.6)), 10);
          if (k === 'eq') { tick(ctx, P[0], P[1], 1); tick(ctx, P[0], P[2], 1); tick(ctx, P[1], P[2], 1); }
          if (k === 'iso') { tick(ctx, P[0], P[2], 1); tick(ctx, P[1], P[2], 1); }
          if (k === 'right') rightMark(ctx, P[0], P[1], P[2], 10, PAL.gold);
          if (k === 'obt') angArc(ctx, P[0], P[1], P[2], 14, PAL.red, '', 1);
          hand(ctx, nm, cx0 + cw / 2, cy0 + ch - 10, col, 15); });
        break;
      }
      case 'ch7_p6_s4_p170_q1': {
        const y0 = T('Q1: Triangle (5, 6, 5) + Altitude AD', PAL.sky);
        const r = sss(ctx, BX(y0, 40), 5, 6, 5, { names: ['B', 'C', 'A'], lab: ['BC = 5 cm', 'AB = 6 cm', 'CA = 5 cm'], col: PAL.sky }, t);
        const F = [r.c[0], r.a[1]]; const pa = ez(seg(t, 9.4, 10.6)); lineP(ctx, r.c, F, pa, PAL.gold, 3, [6, 4]);
        if (pa >= 1) { rightMark(ctx, F, r.c, r.b, 10, PAL.gold); dot(ctx, F, PAL.gold, 5); txt(ctx, 'D', F[0] + 4, F[1] + 18, PAL.gold, 13); }
        foot2(pa >= 1 ? 'All angles acute -> altitude AD lies INSIDE' : 'First SSS, then slide the set square to A', PAL.em, 16);
        break;
      }
      case 'ch7_p6_s5_p170_q2': {
        const y0 = T('Q2: Triangle TRY (R = 140°) + Outside Altitude', PAL.or); const bx = BX(y0, 40);
        const Tm = [7 * Math.cos(140 * D2R), 7 * Math.sin(140 * D2R)]; const M = makeFit([[0, 0], [4, 0], Tm, [Tm[0] - 0.6, 0]], bx.x, bx.y, bx.w, bx.h, 40);
        const R = M([0, 0]), Y = M([4, 0]), Tt = M(Tm), F = M([Tm[0], 0]), E = M([Tm[0] - 0.6, 0]);
        lineP(ctx, R, Y, ez(seg(t, 0.3, 1.4)), PAL.wh, 3.4); protractor(ctx, R, 60, seg(t, 1.5, 2.4) * (1 - 0.7 * seg(t, 5, 6)));
        lineP(ctx, R, Tt, ez(seg(t, 2.5, 4)), PAL.or, 3); angArc(ctx, R, Y, Tt, 26, PAL.amb, '140°', ez(seg(t, 2.5, 4)));
        if (t > 4) prism(ctx, [R, Y, Tt], PAL.or, ez(seg(t, 4.2, 5.4)), 10);
        lineP(ctx, R, E, ez(seg(t, 5.6, 6.8)), PAL.gr, 2, [8, 6]); lineP(ctx, Tt, F, ez(seg(t, 7, 8.5)), PAL.gold, 3, [6, 4]);
        if (t > 8.5) { rightMark(ctx, F, Tt, R, 10, PAL.gold); dot(ctx, F, PAL.gold, 5); txt(ctx, 'D', F[0], F[1] + 16, PAL.gold, 13); }
        [R, Y, Tt].forEach(P => dot(ctx, P, PAL.wh, 5)); txt(ctx, 'R', R[0] + 4, R[1] + 16, PAL.wh, 14); txt(ctx, 'Y', Y[0] + 12, Y[1] + 8, PAL.wh, 14); txt(ctx, 'T', Tt[0], Tt[1] - 18, PAL.wh, 14);
        hand(ctx, '4 cm', (R[0] + Y[0]) / 2, R[1] + 22, PAL.wh, 14); hand(ctx, '7 cm', (R[0] + Tt[0]) / 2 + 18, (R[1] + Tt[1]) / 2 + 6, PAL.or, 14);
        foot2('Extend YR beyond R -> altitude TD lands OUTSIDE', PAL.red, 16);
        break;
      }
      case 'ch7_p6_s6_p171_q3': {
        const y0 = T('Q3: B = 90°, AC = 5 cm — Infinitely Many!', PAL.pur); const bx = BX(y0, 40);
        const M = makeFit([[0, 0], [5, 0], [2.5, 2.5]], bx.x, bx.y, bx.w, bx.h, 40); const A = M([0, 0]), C = M([5, 0]);
        ctx.save(); ctx.strokeStyle = hexA(PAL.pur, 0.6); ctx.setLineDash([6, 5]); ctx.lineWidth = 2; ctx.beginPath(); const O = M([2.5, 0]); ctx.arc(O[0], O[1], 2.5 * M.s, Math.PI, 2 * Math.PI); ctx.stroke(); ctx.restore();
        [35, 70, 110, 145].forEach(dg => { const Bg = M([2.5 + 2.5 * Math.cos(dg * D2R), 2.5 * Math.sin(dg * D2R)]); poly(ctx, [A, C, Bg]); ctx.save(); ctx.strokeStyle = hexA(PAL.gr, 0.35); ctx.lineWidth = 1.2; ctx.stroke(); ctx.restore(); });
        const ph = (90 + 65 * Math.sin(t * 0.5)) * D2R; const Bp = M([2.5 + 2.5 * Math.cos(ph), 2.5 * Math.sin(ph)]);
        prism(ctx, [A, C, Bp], PAL.pur, 1, 12); rightMark(ctx, Bp, A, C, 12, PAL.gold); dot(ctx, Bp, PAL.gold, 6); sparkle(ctx, Bp[0] + 18, Bp[1] - 16, t);
        [A, C].forEach(P => dot(ctx, P, PAL.wh, 5)); txt(ctx, 'A', A[0] - 12, A[1] + 12, PAL.wh, 14); txt(ctx, 'C', C[0] + 12, C[1] + 12, PAL.wh, 14); txt(ctx, 'B', Bp[0], Bp[1] - 20, PAL.gold, 14);
        hand(ctx, 'AC = 5 cm', (A[0] + C[0]) / 2, A[1] + 22, PAL.wh, 15);
        foot2('B anywhere on the semicircle -> angle B = 90° every time!', PAL.em, 16);
        break;
      }
      case 'ch7_p6_s7_p171_q4_eq': {
        const y0 = T('Q4: Equilateral = 60°, 60°, 60° Locked!', PAL.sky); const bx = BX(y0); const h = bx.h * 0.52;
        const M = makeFit([[0, 0], [1, 0], [0.5, 0.866]], bx.x, bx.y, bx.w, h, 34); const a = M([0, 0]), b = M([1, 0]), c = M([0.5, 0.866]);
        prism(ctx, [a, b, c], PAL.sky, ez(seg(t, 0.3, 1.8)), 12); tick(ctx, a, b, 1); tick(ctx, a, c, 1); tick(ctx, b, c, 1);
        angArc(ctx, a, b, c, 24, PAL.em, '60°'); angArc(ctx, b, c, a, 24, PAL.em, '60°'); angArc(ctx, c, a, b, 20, PAL.em, '60°');
        hand(ctx, 'If all were 90°: 90 + 90 + 90 = 270° > 180°', bx.x + bx.w / 2, bx.y + h + 12, PAL.red, 15);
        angleDial(ctx, bx.x + bx.w / 2, bx.y + bx.h - 36, Math.min(bx.w * 0.27, bx.h * 0.22), [[90, PAL.sky], [90, PAL.pink], [90, PAL.or]], t, 2.5);
        break;
      }
      case 'ch7_p6_s8_p171_q4_iso': {
        const y0 = T('Q4: Isosceles Right (90-45-45) & Obtuse (120-30-30)', PAL.em); const bx = BX(y0); const h = bx.h / 2;
        { const M = makeFit([[0, 0], [4, 0], [0, 4]], bx.x, bx.y, bx.w, h - 10, 34); const a = M([0, 0]), b = M([4, 0]), c = M([0, 4]); prism(ctx, [a, b, c], PAL.amb, ez(seg(t, 0.5, 2)), 12); rightMark(ctx, a, b, c, 12, PAL.gold); tick(ctx, a, b, 1); tick(ctx, a, c, 1);
          angArc(ctx, b, a, c, 26, PAL.sky, '45°'); angArc(ctx, c, a, b, 26, PAL.pink, '45°'); hand(ctx, '4 cm, 90°, 4 cm', bx.x + bx.w * 0.74, bx.y + h * 0.5, PAL.amb, 16); }
        { const M = makeFit([[0, 0], [4, 0], [4 * Math.cos(120 * D2R), 4 * Math.sin(120 * D2R)]], bx.x, bx.y + h, bx.w, h - 10, 34); const a = M([0, 0]), b = M([4, 0]), c = M([4 * Math.cos(120 * D2R), 4 * Math.sin(120 * D2R)]);
          prism(ctx, [a, b, c], PAL.or, ez(seg(t, 2.5, 4)), 12); tick(ctx, a, b, 1); tick(ctx, a, c, 1); angArc(ctx, a, b, c, 24, PAL.gold, '120°'); angArc(ctx, b, c, a, 30, PAL.sky, '30°'); angArc(ctx, c, a, b, 30, PAL.pink, '30°');
          hand(ctx, '4 cm, 120°, 4 cm', bx.x + bx.w * 0.76, bx.y + h * 1.35, PAL.or, 16); }
        break;
      }
      case 'ch7_p6_s9_chapter_summary': {
        const y0 = T('Chapter 7 in 5 Pictures', PAL.gold); const bx = BX(y0); const hh = bx.h / 5;
        const rows = [['SSS: compass circles meet', PAL.sky], ['a + b > c  (inequality)', PAL.em], ['A + B + C = 180°', PAL.amb], ['Altitude = perpendicular height', PAL.pink], ['6 types of triangles', PAL.pur]];
        rows.forEach(([lab, col], i) => { const yy = bx.y + i * hh + hh / 2; const ix = bx.x + 70; const p = ez(seg(t, 0.4 + i * 0.7, 1.2 + i * 0.7)); if (p <= 0) return;
          ctx.save(); ctx.globalAlpha = p;
          if (i === 0) { circ(ctx, [ix - 14, yy], 26, PAL.sky); circ(ctx, [ix + 14, yy], 26, PAL.pink); dot(ctx, [ix, yy - 22], PAL.gold, 4); }
          if (i === 1) { stick3D(ctx, [ix - 34, yy + 14], [ix + 34, yy + 14], '#d97706', 6); stick3D(ctx, [ix - 34, yy + 14], [ix - 4, yy - 18], PAL.sky, 6); stick3D(ctx, [ix + 34, yy + 14], [ix - 4, yy - 18], PAL.pink, 6); }
          if (i === 2) { wedge(ctx, [ix, yy + 16], 0, 50, 30, PAL.pink, 0.7); wedge(ctx, [ix, yy + 16], 50, 70, 30, PAL.gold, 0.7); wedge(ctx, [ix, yy + 16], 120, 60, 30, PAL.em, 0.7); }
          if (i === 3) { prism(ctx, [[ix - 32, yy + 18], [ix + 32, yy + 18], [ix + 6, yy - 22]], PAL.pink, 1, 6); lineP(ctx, [ix + 6, yy - 22], [ix + 6, yy + 18], 1, PAL.gold, 2.4, [4, 3]); }
          if (i === 4) { prism(ctx, [[ix - 40, yy + 16], [ix - 14, yy + 16], [ix - 27, yy - 8]], PAL.sky, 1, 4); prism(ctx, [[ix - 8, yy + 16], [ix + 14, yy + 16], [ix - 8, yy - 10]], PAL.amb, 1, 4); prism(ctx, [[ix + 18, yy + 16], [ix + 44, yy + 16], [ix + 10, yy - 2]], PAL.or, 1, 4); }
          ctx.restore(); hand(ctx, `${i + 1}. ${lab}`, bx.x + 140, yy, col, 17, 'left'); });
        break;
      }
      case 'ch7_p6_s10_puzzle_spider_box': {
        const y0 = T('Puzzle Time: Spider’s Shortest Path (3D Box)', PAL.gold); spiderBox(ctx, BX(y0), t); break;
      }
    }
  }
"""
