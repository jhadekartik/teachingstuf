#!/usr/bin/env python3
"""
1920x1080 (1280x720 logical, 1.5x HiDPI) Smooth Multi-Color 2D + 3D Chalk-Talk Engine for
Class 8 Maths (Part-II) Chapter 4: Exploring Some Geometric Themes.
- Pure #000000 black board, ZERO card/box borders.
- Smooth gradient 3D solids, recursive fractals, animated nets, isometric grids & illusions.
- 63 unique question-specific diagrams (0 template reuse).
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

  // ---- SMOOTH MULTI-COLOR 3D PRIMITIVES ----
  function smoothBox3D(ctx, x, y, w, h, d, c1, c2, strokeCol) {
    ctx.save();
    const dx = d * 0.65, dy = -d * 0.5;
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
    ctx.lineWidth = 1.6;
    ctx.strokeRect(x, y, w, h);
    ctx.beginPath();
    ctx.moveTo(x, y); ctx.lineTo(x + dx, y + dy); ctx.lineTo(x + w + dx, y + dy);
    ctx.lineTo(x + w + dx, y + h + dy); ctx.lineTo(x + w, y + h);
    ctx.moveTo(x + w, y); ctx.lineTo(x + w + dx, y + dy);
    ctx.stroke();
    ctx.restore();
  }

  function smoothCyl3D(ctx, cx, yBot, r, h, cLight, cDark, strokeCol) {
    ctx.save();
    const ry = r * 0.30, yTop = yBot - h;
    const g = ctx.createLinearGradient(cx - r, yTop, cx + r, yTop);
    g.addColorStop(0, cDark); g.addColorStop(0.45, cLight); g.addColorStop(1, cDark);
    ctx.fillStyle = g;
    ctx.beginPath();
    ctx.moveTo(cx - r, yTop); ctx.lineTo(cx - r, yBot);
    ctx.ellipse(cx, yBot, r, ry, 0, Math.PI, 0, true);
    ctx.lineTo(cx + r, yTop); ctx.closePath(); ctx.fill();
    ctx.strokeStyle = strokeCol || '#7dd3fc'; ctx.lineWidth = 1.8; ctx.stroke();

    ctx.fillStyle = cLight;
    ctx.beginPath(); ctx.ellipse(cx, yTop, r, ry, 0, 0, Math.PI * 2); ctx.fill(); ctx.stroke();
    ctx.restore();
  }

  function smoothCone3D(ctx, cx, yBase, r, h, cLight, cDark, strokeCol) {
    ctx.save();
    const ry = r * 0.28, yApex = yBase - h;
    const g = ctx.createLinearGradient(cx - r, yBase, cx + r, yBase);
    g.addColorStop(0, cDark); g.addColorStop(0.4, cLight); g.addColorStop(1, cDark);
    ctx.fillStyle = g;
    ctx.beginPath();
    ctx.moveTo(cx, yApex); ctx.lineTo(cx - r, yBase);
    ctx.ellipse(cx, yBase, r, ry, 0, Math.PI, 0, true);
    ctx.closePath(); ctx.fill();
    ctx.strokeStyle = strokeCol || '#fde047'; ctx.lineWidth = 1.8; ctx.stroke();
    ctx.restore();
  }

  function smoothSphere3D(ctx, cx, cy, r, cLight, cDark) {
    ctx.save();
    const g = ctx.createRadialGradient(cx - r * 0.35, cy - r * 0.35, r * 0.1, cx, cy, r);
    g.addColorStop(0, '#ffffff'); g.addColorStop(0.25, cLight); g.addColorStop(1, cDark);
    ctx.fillStyle = g;
    ctx.beginPath(); ctx.arc(cx, cy, r, 0, Math.PI * 2); ctx.fill();
    ctx.restore();
  }

  function lbl(ctx, txt, x, y, col, sz, align) {
    ctx.save();
    ctx.fillStyle = col || '#f8fafc';
    ctx.font = `800 ${sz || 15}px Inter, sans-serif`;
    ctx.textAlign = align || 'center'; ctx.textBaseline = 'middle';
    ctx.fillText(txt, x, y);
    ctx.restore();
  }

  // ---- RECURSIVE FRACTAL HELPERS ----
  function drawCarpetRec(ctx, x, y, s, depth, col) {
    if (depth === 0) {
      ctx.fillStyle = col; ctx.fillRect(x, y, s, s);
      ctx.strokeStyle = 'rgba(0,0,0,0.25)'; ctx.lineWidth = 0.8; ctx.strokeRect(x, y, s, s);
      return;
    }
    const ns = s / 3;
    for (let r = 0; r < 3; r++) {
      for (let c = 0; c < 3; c++) {
        if (r === 1 && c === 1) continue;
        drawCarpetRec(ctx, x + c * ns, y + r * ns, ns, depth - 1, col);
      }
    }
  }

  function drawGasketRec(ctx, x1, y1, x2, y2, x3, y3, depth, col) {
    if (depth === 0) {
      ctx.fillStyle = col;
      ctx.beginPath(); ctx.moveTo(x1, y1); ctx.lineTo(x2, y2); ctx.lineTo(x3, y3); ctx.closePath(); ctx.fill();
      return;
    }
    const mx12 = (x1 + x2) / 2, my12 = (y1 + y2) / 2;
    const mx23 = (x2 + x3) / 2, my23 = (y2 + y3) / 2;
    const mx31 = (x3 + x1) / 2, my31 = (y3 + y1) / 2;
    drawGasketRec(ctx, x1, y1, mx12, my12, mx31, my31, depth - 1, col);
    drawGasketRec(ctx, mx12, my12, x2, y2, mx23, my23, depth - 1, col);
    drawGasketRec(ctx, mx31, my31, mx23, my23, x3, y3, depth - 1, col);
  }

  function kochEdge(pts, p1, p2, depth) {
    if (depth === 0) { pts.push(p2); return; }
    const dx = (p2[0] - p1[0]) / 3, dy = (p2[1] - p1[1]) / 3;
    const a = [p1[0] + dx, p1[1] + dy];
    const b = [p1[0] + 2 * dx, p1[1] + 2 * dy];
    const ang = Math.atan2(dy, dx) - Math.PI / 3;
    const len = Math.hypot(dx, dy);
    const tip = [a[0] + Math.cos(ang) * len, a[1] + Math.sin(ang) * len];
    kochEdge(pts, p1, a, depth - 1);
    kochEdge(pts, a, tip, depth - 1);
    kochEdge(pts, tip, b, depth - 1);
    kochEdge(pts, b, p2, depth - 1);
  }

  function drawKoch(ctx, cx, cy, r, depth, col) {
    const v = [];
    for (let i = 0; i < 3; i++) {
      const a = -Math.PI / 2 + (i * 2 * Math.PI) / 3;
      v.push([cx + Math.cos(a) * r, cy + Math.sin(a) * r]);
    }
    const pts = [v[0]];
    kochEdge(pts, v[0], v[1], depth);
    kochEdge(pts, v[1], v[2], depth);
    kochEdge(pts, v[2], v[0], depth);
    ctx.save();
    ctx.fillStyle = col + '44'; ctx.strokeStyle = col; ctx.lineWidth = 2;
    ctx.beginPath(); ctx.moveTo(pts[0][0], pts[0][1]);
    for (let i = 1; i < pts.length; i++) ctx.lineTo(pts[i][0], pts[i][1]);
    ctx.closePath(); ctx.fill(); ctx.stroke();
    ctx.restore();
  }

  function drawSquareNet(ctx, cx, cy, sz, cells, col, bad) {
    const palette = ['#38bdf8', '#10b981', '#a855f7', '#f59e0b', '#ec4899', '#fbbf24'];
    const minC = Math.min(...cells.map(c => c[0])), maxC = Math.max(...cells.map(c => c[0]));
    const minR = Math.min(...cells.map(c => c[1])), maxR = Math.max(...cells.map(c => c[1]));
    const ox = cx - ((maxC - minC + 1) * sz) / 2 - minC * sz;
    const oy = cy - ((maxR - minR + 1) * sz) / 2 - minR * sz;
    cells.forEach(([c, r], i) => {
      const cFill = bad ? '#ef4444' : (col || palette[i % palette.length]);
      smoothBox3D(ctx, ox + c * sz, oy + r * sz, sz - 2, sz - 2, 6, cFill, '#0f172a', '#ffffff');
    });
  }

  function drawIsoCube(ctx, cx, cy, s, cTop, cLeft, cRight) {
    const dx = s * 0.866, dy = s * 0.5;
    ctx.save();
    ctx.strokeStyle = 'rgba(255,255,255,0.85)'; ctx.lineWidth = 1.5;
    // Top
    ctx.fillStyle = cTop || '#38bdf8';
    ctx.beginPath(); ctx.moveTo(cx, cy - s); ctx.lineTo(cx + dx, cy - dy); ctx.lineTo(cx, cy); ctx.lineTo(cx - dx, cy - dy); ctx.closePath(); ctx.fill(); ctx.stroke();
    // Left
    ctx.fillStyle = cLeft || '#0284c7';
    ctx.beginPath(); ctx.moveTo(cx - dx, cy - dy); ctx.lineTo(cx, cy); ctx.lineTo(cx, cy + s); ctx.lineTo(cx - dx, cy + dy); ctx.closePath(); ctx.fill(); ctx.stroke();
    // Right
    ctx.fillStyle = cRight || '#0369a1';
    ctx.beginPath(); ctx.moveTo(cx, cy); ctx.lineTo(cx + dx, cy - dy); ctx.lineTo(cx + dx, cy + dy); ctx.lineTo(cx, cy + s); ctx.closePath(); ctx.fill(); ctx.stroke();
    ctx.restore();
  }

  // ---- 63 UNIQUE DIAGRAMS ----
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
      // === PART 1 ===
      case 'ch4_fern_fractal_3d': {
        function branch(x, y, len, ang, depth) {
          if (depth === 0 || len < 4) return;
          const x2 = x + Math.cos(ang) * len * p, y2 = y + Math.sin(ang) * len * p;
          ctx.strokeStyle = depth > 3 ? '#10b981' : (depth > 1 ? '#34d399' : '#fde047');
          ctx.lineWidth = depth * 1.1;
          ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x2, y2); ctx.stroke();
          branch(x2, y2, len * 0.72, ang - 0.42, depth - 1);
          branch(x2, y2, len * 0.72, ang + 0.42, depth - 1);
        }
        branch(cx, cy + 165, 95, -Math.PI / 2, 6);
        lbl(ctx, 'Self-Similar Nature Fractal (Zoom = Same Pattern!)', cx, cy + 205, '#34d399', 15);
        break;
      }
      case 'ch4_sierpinski_carpet_steps': {
        drawCarpetRec(ctx, rx + 25, cy - 65, 130, 0, '#ec4899');
        if (p > 0.3) drawCarpetRec(ctx, rx + 185, cy - 65, 130, 1, '#a855f7');
        if (p > 0.6) drawCarpetRec(ctx, rx + 345, cy - 65, 130, 2, '#38bdf8');
        lbl(ctx, 'Step 0 (1)', rx + 90, cy + 90, '#f472b6', 14);
        lbl(ctx, 'Step 1 (8)', rx + 250, cy + 90, '#e9d5ff', 14);
        lbl(ctx, 'Step 2 (64)', rx + 410, cy + 90, '#7dd3fc', 14);
        break;
      }
      case 'ch4_carpet_tree_8n': {
        const vals = [1, 8, 64, 512], cols = ['#38bdf8', '#a855f7', '#f59e0b', '#10b981'];
        vals.forEach((v, i) => {
          const h = (i + 1) * 52 * p;
          smoothBox3D(ctx, rx + 65 + i * 102, cy + 115 - h, 64, h, 14, cols[i], '#0f172a', '#ffffff');
          lbl(ctx, `R${i}=${v}`, rx + 97 + i * 102, cy + 145, cols[i], 14);
        });
        lbl(ctx, 'Rₙ = 8ⁿ  |  Hₙ = (8ⁿ − 1)/7', cx, cy - 140, '#fde047', 17);
        break;
      }
      case 'ch4_gasket_midpoint_proof': {
        const A = [cx, cy - 135], B = [cx - 145, cy + 110], C = [cx + 145, cy + 110];
        drawGasketRec(ctx, A[0], A[1], B[0], B[1], C[0], C[1], 1, '#a855f7');
        lbl(ctx, '60°', cx, cy - 95, '#fde047', 14);
        lbl(ctx, '60°', cx - 105, cy + 92, '#fde047', 14);
        lbl(ctx, '60°', cx + 105, cy + 92, '#fde047', 14);
        lbl(ctx, '4 Identical Equilateral Triangles (side s/2)', cx, cy + 155, '#34d399', 15);
        break;
      }
      case 'ch4_gasket_steps_012': {
        const s = 120;
        drawGasketRec(ctx, rx + 90, cy - 60, rx + 30, cy + 55, rx + 150, cy + 55, 0, '#10b981');
        if (p > 0.3) drawGasketRec(ctx, rx + 250, cy - 60, rx + 190, cy + 55, rx + 310, cy + 55, 1, '#38bdf8');
        if (p > 0.6) drawGasketRec(ctx, rx + 410, cy - 60, rx + 350, cy + 55, rx + 470, cy + 55, 2, '#fbbf24');
        lbl(ctx, 'Step 0 (1)', rx + 90, cy + 85, '#34d399', 14);
        lbl(ctx, 'Step 1 (3)', rx + 250, cy + 85, '#7dd3fc', 14);
        lbl(ctx, 'Step 2 (9)', rx + 410, cy + 85, '#fde047', 14);
        break;
      }
      case 'ch4_gasket_counts_3n': {
        drawGasketRec(ctx, cx, cy - 145, cx - 155, cy + 115, cx + 155, cy + 115, 3, '#ec4899');
        lbl(ctx, 'Tₙ = 3ⁿ  |  Hₙ = (3ⁿ − 1)/2', cx, cy + 155, '#fde047', 17);
        break;
      }
      case 'ch4_area_decay_curves': {
        const x0 = rx + 65, y0 = cy + 120, gw = 380, gh = 230;
        ctx.strokeStyle = '#94a3b8'; ctx.lineWidth = 2;
        ctx.beginPath(); ctx.moveTo(x0, y0 - gh); ctx.lineTo(x0, y0); ctx.lineTo(x0 + gw, y0); ctx.stroke();
        // Carpet (8/9)^n & Gasket (3/4)^n
        [[8 / 9, '#38bdf8', 'Carpet (8/9)ⁿ'], [3 / 4, '#f59e0b', 'Gasket (3/4)ⁿ']].forEach(([r, col, name], idx) => {
          ctx.strokeStyle = col; ctx.lineWidth = 3.5; ctx.beginPath();
          for (let n = 0; n <= 8; n++) {
            const px = x0 + (n / 8) * gw * p, py = y0 - Math.pow(r, n) * (gh - 20);
            if (n === 0) ctx.moveTo(px, py); else ctx.lineTo(px, py);
          }
          ctx.stroke();
          lbl(ctx, name, cx + 85, y0 - gh + 25 + idx * 28, col, 14);
        });
        break;
      }
      case 'ch4_koch_steps_012': {
        drawKoch(ctx, rx + 90, cy - 10, 62, 0, '#10b981');
        if (p > 0.3) drawKoch(ctx, rx + 250, cy - 10, 62, 1, '#38bdf8');
        if (p > 0.6) drawKoch(ctx, rx + 410, cy - 10, 62, 2, '#a855f7');
        lbl(ctx, 'Step 0 (3)', rx + 90, cy + 95, '#34d399', 14);
        lbl(ctx, 'Step 1 (12)', rx + 250, cy + 95, '#7dd3fc', 14);
        lbl(ctx, 'Step 2 (48)', rx + 410, cy + 95, '#e9d5ff', 14);
        break;
      }
      case 'ch4_koch_sides_3x4n': {
        [3, 12, 48, 192].forEach((n, i) => {
          const h = (i + 1) * 52 * p;
          smoothBox3D(ctx, rx + 65 + i * 102, cy + 115 - h, 64, h, 14, '#f59e0b', '#92400e', '#fde047');
          lbl(ctx, `${n}`, rx + 97 + i * 102, cy + 145, '#fde047', 15);
        });
        lbl(ctx, 'Number of Sides: Nₙ = 3 × 4ⁿ', cx, cy - 140, '#7dd3fc', 17);
        break;
      }
      case 'ch4_koch_perimeter_paradox': {
        drawKoch(ctx, cx, cy - 15, 145, 3, '#38bdf8');
        ctx.strokeStyle = '#fbbf24'; ctx.setLineDash([6, 5]); ctx.lineWidth = 2;
        ctx.beginPath(); ctx.arc(cx, cy - 15, 152, 0, Math.PI * 2); ctx.stroke();
        ctx.setLineDash([]);
        lbl(ctx, 'Pₙ = 3 × (4/3)ⁿ → ∞ inside Finite Circle!', cx, cy + 175, '#fde047', 15);
        break;
      }
      case 'ch4_temple_art_fractal': {
        // Multi-tier glowing temple shikhara
        for (let tier = 0; tier < 5; tier++) {
          const w = (180 - tier * 34) * p, h = 42;
          smoothBox3D(ctx, cx - w / 2, cy + 110 - tier * 46, w, h, 14, '#f59e0b', '#78350f', '#fde047');
        }
        lbl(ctx, 'Kandariya Mahadev Temple (1025 CE) • Escher', cx, cy + 185, '#fde047', 15);
        break;
      }

      // === PART 2 ===
      case 'ch4_square_midpoint_reassemble': {
        const s = 140;
        smoothBox3D(ctx, cx - s / 2, cy - s / 2, s, s, 10, 'rgba(56,189,248,0.28)', '#0369a1', '#38bdf8');
        ctx.fillStyle = 'rgba(16,185,129,0.55)'; ctx.strokeStyle = '#34d399'; ctx.lineWidth = 2.5;
        ctx.beginPath(); ctx.moveTo(cx, cy - s / 2); ctx.lineTo(cx + s / 2, cy); ctx.lineTo(cx, cy + s / 2); ctx.lineTo(cx - s / 2, cy); ctx.closePath(); ctx.fill(); ctx.stroke();
        lbl(ctx, '4 Corners -> 2nd Square!', cx, cy + 130, '#4ade80', 16);
        break;
      }
      case 'ch4_tri_thirds_hexagon': {
        const R = 115;
        ctx.fillStyle = 'rgba(168,85,247,0.45)'; ctx.strokeStyle = '#e9d5ff'; ctx.lineWidth = 3;
        ctx.beginPath();
        for (let i = 0; i < 6; i++) {
          const a = (i * Math.PI) / 3;
          const px = cx + Math.cos(a) * R, py = cy - 10 + Math.sin(a) * R;
          if (i === 0) ctx.moveTo(px, py); else ctx.lineTo(px, py);
        }
        ctx.closePath(); ctx.fill(); ctx.stroke();
        lbl(ctx, 'Regular Hexagon (6 × 120°)', cx, cy + 145, '#e9d5ff', 17);
        break;
      }
      case 'ch4_sq_thirds_octagon': {
        const R = 118;
        ctx.fillStyle = 'rgba(245,158,11,0.4)'; ctx.strokeStyle = '#fbbf24'; ctx.lineWidth = 3;
        ctx.beginPath();
        for (let i = 0; i < 8; i++) {
          const a = Math.PI / 8 + (i * Math.PI) / 4;
          const px = cx + Math.cos(a) * R, py = cy - 10 + Math.sin(a) * R;
          if (i === 0) ctx.moveTo(px, py); else ctx.lineTo(px, py);
        }
        ctx.closePath(); ctx.fill(); ctx.stroke();
        lbl(ctx, 'Octagon (Sides a & a√2, Angles 135°)', cx, cy + 145, '#fde047', 15);
        break;
      }
      case 'ch4_profile_wall_hole': {
        smoothBox3D(ctx, cx + 20, cy - 110, 140, 200, 14, 'rgba(30,41,59,0.75)', '#0f172a', '#94a3b8');
        smoothBox3D(ctx, cx - 150, cy - 45, 85, 85, 16, '#38bdf8', '#0369a1', '#7dd3fc');
        ctx.fillStyle = '#000000'; ctx.fillRect(cx + 55, cy - 45, 70, 70);
        lbl(ctx, 'Wall Hole = 2D Profile!', cx, cy + 140, '#fde047', 16);
        break;
      }
      case 'ch4_profile_q5_square': {
        smoothBox3D(ctx, cx - 75, cy - 75, 140 * p, 140 * p, 24, '#38bdf8', '#0284c7', '#7dd3fc');
        lbl(ctx, 'Cube (Face-on) -> SQUARE Profile', cx, cy + 135, '#7dd3fc', 16);
        break;
      }
      case 'ch4_profile_q6_circle': {
        smoothSphere3D(ctx, cx, cy - 10, 105 * p, '#10b981', '#064e3b');
        lbl(ctx, 'Sphere (Any View) -> CIRCLE Profile', cx, cy + 135, '#34d399', 16);
        break;
      }
      case 'ch4_profile_q7_triangle': {
        smoothCone3D(ctx, cx, cy + 80, 105, 190 * p, '#a855f7', '#581c87', '#e9d5ff');
        lbl(ctx, 'Cone / Pyramid (Side) -> TRIANGLE Profile', cx, cy + 135, '#e9d5ff', 16);
        break;
      }
      case 'ch4_q8_cylinder_profiles': {
        smoothCyl3D(ctx, cx - 80, cy + 75, 58, 150 * p, '#38bdf8', '#0369a1', '#7dd3fc');
        ctx.fillStyle = 'rgba(16,185,129,0.4)'; ctx.strokeStyle = '#34d399'; ctx.lineWidth = 2.5;
        ctx.fillRect(cx + 55, cy - 60, 75, 110); ctx.strokeRect(cx + 55, cy - 60, 75, 110);
        ctx.beginPath(); ctx.arc(cx + 92, cy + 95, 35, 0, Math.PI * 2); ctx.fill(); ctx.stroke();
        lbl(ctx, 'Cylinder: Rect (Side) + Circle (Top)', cx, cy + 165, '#4ade80', 16);
        break;
      }
      case 'ch4_q9_cone_profiles': {
        smoothCone3D(ctx, cx - 75, cy + 75, 72, 165 * p, '#f59e0b', '#92400e', '#fde047');
        ctx.fillStyle = 'rgba(245,158,11,0.35)'; ctx.strokeStyle = '#fbbf24'; ctx.lineWidth = 2.5;
        ctx.beginPath(); ctx.moveTo(cx + 95, cy - 75); ctx.lineTo(cx + 45, cy + 10); ctx.lineTo(cx + 145, cy + 10); ctx.closePath(); ctx.fill(); ctx.stroke();
        ctx.beginPath(); ctx.arc(cx + 95, cy + 90, 40, 0, Math.PI * 2); ctx.fill(); ctx.stroke();
        lbl(ctx, 'Cone: Triangle (Side) + Circle (Top)', cx, cy + 165, '#fde047', 16);
        break;
      }
      case 'ch4_q10_tri_prism_profiles': {
        ctx.fillStyle = 'rgba(168,85,247,0.45)'; ctx.strokeStyle = '#e9d5ff'; ctx.lineWidth = 2.5;
        ctx.beginPath(); ctx.moveTo(cx - 80, cy - 75); ctx.lineTo(cx - 145, cy + 55); ctx.lineTo(cx - 15, cy + 55); ctx.closePath(); ctx.fill(); ctx.stroke();
        smoothBox3D(ctx, cx + 35, cy - 55, 115, 95, 14, '#38bdf8', '#0369a1', '#7dd3fc');
        lbl(ctx, 'Triangular Prism: Triangle + Rectangle', cx, cy + 135, '#e9d5ff', 16);
        break;
      }
      case 'ch4_q11_frustum_profiles': {
        ctx.fillStyle = 'rgba(236,72,153,0.45)'; ctx.strokeStyle = '#f472b6'; ctx.lineWidth = 2.5;
        ctx.beginPath(); ctx.moveTo(cx - 125, cy - 65); ctx.lineTo(cx - 35, cy - 65); ctx.lineTo(cx - 10, cy + 65); ctx.lineTo(cx - 150, cy + 65); ctx.closePath(); ctx.fill(); ctx.stroke();
        ctx.beginPath(); ctx.arc(cx + 95, cy, 62, 0, Math.PI * 2); ctx.fill(); ctx.stroke();
        lbl(ctx, 'Bucket / Frustum: Trapezium + Circle', cx, cy + 135, '#f472b6', 16);
        break;
      }
      case 'ch4_q12_pent_prism_profiles': {
        ctx.fillStyle = 'rgba(16,185,129,0.45)'; ctx.strokeStyle = '#34d399'; ctx.lineWidth = 2.5;
        ctx.beginPath();
        for (let i = 0; i < 5; i++) {
          const a = -Math.PI / 2 + (i * 2 * Math.PI) / 5;
          const px = cx - 80 + Math.cos(a) * 68, py = cy + Math.sin(a) * 68;
          if (i === 0) ctx.moveTo(px, py); else ctx.lineTo(px, py);
        }
        ctx.closePath(); ctx.fill(); ctx.stroke();
        smoothBox3D(ctx, cx + 35, cy - 55, 115, 110, 14, '#fbbf24', '#92400e', '#fde047');
        lbl(ctx, 'Pentagonal Prism: Pentagon + Rectangle', cx, cy + 135, '#34d399', 16);
        break;
      }

      // === PART 3 ===
      case 'ch4_six_solids_fev': {
        smoothBox3D(ctx, rx + 50, cy - 110, 85, 85, 18, '#10b981', '#065f46', '#34d399');
        smoothCyl3D(ctx, rx + 255, cy - 25, 42, 85, '#38bdf8', '#0369a1', '#7dd3fc');
        smoothCone3D(ctx, rx + 410, cy - 25, 48, 95, '#f59e0b', '#92400e', '#fde047');
        lbl(ctx, 'Cube: F=6, E=12, V=8', cx, cy + 95, '#34d399', 18);
        break;
      }
      case 'ch4_prism_pyramid_euler': {
        smoothBox3D(ctx, rx + 60, cy - 60, 150, 90, 12, 'rgba(56,189,248,0.35)', '#0369a1', '#38bdf8');
        lbl(ctx, 'Prism: F=n+2, E=3n, V=2n', rx + 135, cy + 65, '#7dd3fc', 14);
        smoothBox3D(ctx, rx + 275, cy - 60, 165, 90, 12, 'rgba(168,85,247,0.35)', '#6b21a8', '#a855f7');
        lbl(ctx, 'Pyramid: F=n+1, E=2n, V=n+1', rx + 358, cy + 65, '#e9d5ff', 14);
        lbl(ctx, 'Euler: F + V − E = 2', cx, cy + 140, '#fde047', 20);
        break;
      }
      case 'ch4_fig41_cube_net_flaps': {
        drawSquareNet(ctx, cx, cy - 15, 58, [[1, 0], [0, 1], [1, 1], [2, 1], [1, 2], [1, 3]]);
        lbl(ctx, 'Fig 4.1 Cube Net (6 Squares, No Glue Flaps)', cx, cy + 165, '#fde047', 15);
        break;
      }
      case 'ch4_cubenet_q1_i': {
        drawSquareNet(ctx, cx, cy - 15, 58, [[0, 0], [0, 1], [1, 1], [2, 1], [3, 1], [0, 2]]);
        lbl(ctx, 'Q1(i): 1-4-1 -> VALID CUBE NET (YES)', cx, cy + 165, '#4ade80', 17);
        break;
      }
      case 'ch4_cubenet_q1_ii': {
        drawSquareNet(ctx, cx, cy - 15, 58, [[1, 0], [0, 1], [1, 1], [2, 1], [3, 1], [3, 2]]);
        lbl(ctx, 'Q1(ii): 1-4-1 -> VALID CUBE NET (YES)', cx, cy + 165, '#4ade80', 17);
        break;
      }
      case 'ch4_cubenet_q1_iii': {
        drawSquareNet(ctx, cx, cy - 15, 54, [[0, 0], [1, 0], [1, 1], [2, 1], [2, 2], [3, 2]]);
        lbl(ctx, 'Q1(iii): 2-2-2 Staircase -> VALID (YES)', cx, cy + 165, '#4ade80', 17);
        break;
      }
      case 'ch4_cubenet_q1_iv': {
        drawSquareNet(ctx, cx, cy - 15, 58, [[1, 0], [0, 1], [1, 1], [2, 1], [3, 1], [2, 2]]);
        lbl(ctx, 'Q1(iv): 1-4-1 -> VALID CUBE NET (YES)', cx, cy + 165, '#4ade80', 17);
        break;
      }
      case 'ch4_cubenet_q1_v': {
        drawSquareNet(ctx, cx, cy - 15, 58, [[0, 0], [1, 0], [2, 0], [3, 0], [1, 1], [1, 2]], '#ef4444', true);
        lbl(ctx, 'Q1(v): 2-Wing Collision -> INVALID (NO!)', cx, cy + 165, '#f87171', 17);
        break;
      }
      case 'ch4_cubenet_q1_vi': {
        drawSquareNet(ctx, cx, cy - 15, 58, [[2, 0], [0, 1], [1, 1], [2, 1], [3, 1], [1, 2]]);
        lbl(ctx, 'Q1(vi): 1-4-1 -> VALID CUBE NET (YES)', cx, cy + 165, '#4ade80', 17);
        break;
      }
      case 'ch4_all_11_cube_nets': {
        lbl(ctx, '6 (1-4-1) + 3 (1-3-2) + 1 (2-2-2) + 1 (3-3) = 11', cx, cy - 135, '#fde047', 16);
        drawSquareNet(ctx, rx + 135, cy - 25, 28, [[1, 0], [0, 1], [1, 1], [2, 1], [3, 1], [1, 2]], '#38bdf8');
        drawSquareNet(ctx, rx + 365, cy - 25, 28, [[0, 0], [1, 0], [2, 0], [2, 1], [3, 1], [2, 2]], '#a855f7');
        drawSquareNet(ctx, rx + 135, cy + 95, 28, [[0, 0], [1, 0], [1, 1], [2, 1], [2, 2], [3, 2]], '#10b981');
        drawSquareNet(ctx, rx + 365, cy + 95, 28, [[0, 0], [1, 0], [2, 0], [2, 1], [3, 1], [4, 1]], '#f59e0b');
        break;
      }
      case 'ch4_cuboid_net_531': {
        smoothBox3D(ctx, cx - 50, cy - 125, 100, 60, 6, '#38bdf8', '#0369a1', '#fff'); // 5x3
        smoothBox3D(ctx, cx - 50, cy - 65, 100, 24, 6, '#f59e0b', '#92400e', '#fff');  // 5x1
        smoothBox3D(ctx, cx - 50, cy - 41, 100, 60, 6, '#38bdf8', '#0369a1', '#fff');  // 5x3
        smoothBox3D(ctx, cx - 50, cy + 19, 100, 24, 6, '#f59e0b', '#92400e', '#fff');  // 5x1
        smoothBox3D(ctx, cx - 76, cy - 125, 24, 60, 6, '#10b981', '#065f46', '#fff'); // 1x3
        smoothBox3D(ctx, cx + 52, cy - 125, 24, 60, 6, '#10b981', '#065f46', '#fff'); // 1x3
        lbl(ctx, 'Net of 5 × 3 × 1 cm Cuboid', cx, cy + 115, '#fde047', 17);
        break;
      }
      case 'ch4_cuboid_net_632': {
        smoothBox3D(ctx, cx - 55, cy - 125, 110, 55, 6, '#a855f7', '#581c87', '#fff'); // 6x3
        smoothBox3D(ctx, cx - 55, cy - 70, 110, 36, 6, '#ec4899', '#831843', '#fff');  // 6x2
        smoothBox3D(ctx, cx - 55, cy - 34, 110, 55, 6, '#a855f7', '#581c87', '#fff');  // 6x3
        smoothBox3D(ctx, cx - 55, cy + 21, 110, 36, 6, '#ec4899', '#831843', '#fff');  // 6x2
        smoothBox3D(ctx, cx - 93, cy - 125, 36, 55, 6, '#10b981', '#065f46', '#fff'); // 2x3
        smoothBox3D(ctx, cx + 57, cy - 125, 36, 55, 6, '#10b981', '#065f46', '#fff'); // 2x3
        lbl(ctx, 'Net of 6 × 3 × 2 cm Cuboid', cx, cy + 115, '#e9d5ff', 17);
        break;
      }
      case 'ch4_tetra_pyramid_nets': {
        drawGasketRec(ctx, cx - 90, cy - 110, cx - 175, cy + 40, cx - 5, cy + 40, 1, '#10b981');
        // Central inverted triangle also filled for star net
        ctx.fillStyle = '#38bdf8';
        ctx.beginPath(); ctx.moveTo(cx - 132, cy - 35); ctx.lineTo(cx - 48, cy - 35); ctx.lineTo(cx - 90, cy + 40); ctx.closePath(); ctx.fill();
        // Square pyramid star
        smoothBox3D(ctx, cx + 65, cy - 45, 70, 70, 6, '#f59e0b', '#92400e', '#fff');
        lbl(ctx, 'Tetrahedron (2 Nets) + Square Pyramid', cx, cy + 125, '#fde047', 16);
        break;
      }

      // === PART 4 ===
      case 'ch4_cylinder_net_unroll': {
        smoothCyl3D(ctx, cx - 125, cy + 45, 45, 115, '#38bdf8', '#0369a1', '#7dd3fc');
        smoothBox3D(ctx, cx + 10, cy - 55, 165 * p, 95, 6, '#10b981', '#065f46', '#34d399');
        ctx.fillStyle = '#38bdf8';
        ctx.beginPath(); ctx.arc(cx + 92, cy - 92, 32, 0, Math.PI * 2); ctx.fill();
        ctx.beginPath(); ctx.arc(cx + 92, cy + 78, 32, 0, Math.PI * 2); ctx.fill();
        lbl(ctx, 'Rectangle = 2πr × h', cx, cy + 150, '#fde047', 17);
        break;
      }
      case 'ch4_cone_net_sector': {
        smoothCone3D(ctx, cx - 110, cy + 55, 60, 145, '#a855f7', '#581c87', '#e9d5ff');
        ctx.fillStyle = 'rgba(245,158,11,0.45)'; ctx.strokeStyle = '#fbbf24'; ctx.lineWidth = 3;
        ctx.beginPath(); ctx.moveTo(cx + 60, cy - 60); ctx.arc(cx + 60, cy - 60, 130, 0.2, 1.45); ctx.closePath(); ctx.fill(); ctx.stroke();
        lbl(ctx, 'Sector Radius = l centred at O', cx, cy + 145, '#fde047', 16);
        break;
      }
      case 'ch4_octahedron_3d_net': {
        ctx.fillStyle = 'rgba(16,185,129,0.5)'; ctx.strokeStyle = '#34d399'; ctx.lineWidth = 2.5;
        ctx.beginPath(); ctx.moveTo(cx, cy - 125); ctx.lineTo(cx + 105, cy); ctx.lineTo(cx, cy + 125); ctx.lineTo(cx - 105, cy); ctx.closePath(); ctx.fill(); ctx.stroke();
        ctx.beginPath(); ctx.moveTo(cx - 105, cy); ctx.lineTo(cx + 105, cy); ctx.stroke();
        lbl(ctx, 'Octahedron: F=8, E=12, V=6 (11 Nets)', cx, cy + 165, '#34d399', 16);
        break;
      }
      case 'ch4_dodeca_sphere_trunc': {
        smoothSphere3D(ctx, cx - 95, cy - 20, 72, '#38bdf8', '#0c4a6e');
        smoothBox3D(ctx, cx + 35, cy - 75, 110, 110, 24, '#f59e0b', '#92400e', '#fde047');
        lbl(ctx, 'Sphere: No Flat Net | Truncated Cube: F=14, V=24, E=36', cx, cy + 140, '#fde047', 14);
        break;
      }
      case 'ch4_ant_laddu_red_blue': {
        drawSquareNet(ctx, cx, cy - 20, 56, [[1, 0], [0, 1], [1, 1], [2, 1], [1, 2], [1, 3]], '#10b981');
        ctx.strokeStyle = '#ef4444'; ctx.lineWidth = 4;
        ctx.beginPath(); ctx.moveTo(cx, cy - 20); ctx.lineTo(cx + 56, cy - 20); ctx.stroke();
        lbl(ctx, 'Red Straight Line on Net = Shortest!', cx, cy + 165, '#f87171', 16);
        break;
      }
      case 'ch4_unfold_842_compare': {
        smoothBox3D(ctx, cx - 150, cy - 55, 140, 70, 24, '#10b981', '#065f46', '#34d399');
        ctx.strokeStyle = '#ef4444'; ctx.lineWidth = 3;
        ctx.beginPath(); ctx.moveTo(cx + 45, cy - 70); ctx.lineTo(cx + 165, cy + 60); ctx.stroke();
        lbl(ctx, '8 × 4 × 2 cm: Keep Path Inside Net!', cx, cy + 135, '#fde047', 16);
        break;
      }
      case 'ch4_trythis_30_12_12': {
        const A = [cx - 120, cy + 65], B = [cx + 120, cy + 65], C = [cx + 120, cy - 95];
        ctx.fillStyle = 'rgba(56,189,248,0.28)'; ctx.strokeStyle = '#38bdf8'; ctx.lineWidth = 3;
        ctx.beginPath(); ctx.moveTo(A[0], A[1]); ctx.lineTo(B[0], B[1]); ctx.lineTo(C[0], C[1]); ctx.closePath(); ctx.fill(); ctx.stroke();
        lbl(ctx, '32 cm', cx, cy + 92, '#7dd3fc', 16);
        lbl(ctx, '24 cm', cx + 158, cy - 15, '#e9d5ff', 16);
        lbl(ctx, 'd = √(24² + 32²) = 40 cm', cx, cy + 145, '#4ade80', 18);
        break;
      }

      // === PART 5 ===
      case 'ch4_projection_point_line': {
        ctx.strokeStyle = '#38bdf8'; ctx.lineWidth = 2.5;
        ctx.beginPath(); ctx.moveTo(cx - 140, cy - 90); ctx.lineTo(cx - 20, cy - 140); ctx.lineTo(cx - 20, cy + 80); ctx.lineTo(cx - 140, cy + 130); ctx.closePath(); ctx.stroke();
        ctx.fillStyle = '#fbbf24'; ctx.beginPath(); ctx.arc(cx + 100, cy - 20, 7, 0, Math.PI * 2); ctx.fill();
        ctx.setLineDash([5, 5]); ctx.strokeStyle = '#fbbf24';
        ctx.beginPath(); ctx.moveTo(cx + 100, cy - 20); ctx.lineTo(cx - 80, cy - 20); ctx.stroke();
        ctx.setLineDash([]);
        lbl(ctx, 'OP ⊥ Plane M (90°)', cx, cy + 165, '#fde047', 16);
        break;
      }
      case 'ch4_fig43_45_projections': {
        ctx.strokeStyle = '#10b981'; ctx.lineWidth = 3;
        ctx.beginPath(); ctx.moveTo(cx - 130, cy + 50); ctx.lineTo(cx + 110, cy + 50); ctx.lineTo(cx + 110, cy - 60); ctx.closePath(); ctx.stroke();
        lbl(ctx, 'Projected p', cx - 10, cy + 78, '#34d399', 15);
        lbl(ctx, 'Actual l', cx - 25, cy - 25, '#fde047', 15);
        lbl(ctx, 'p ≤ l ALWAYS (p = l if parallel)', cx, cy + 140, '#7dd3fc', 16);
        break;
      }
      case 'ch4_3planes_front_top_side': {
        smoothBox3D(ctx, cx - 120, cy - 110, 240, 200, 35, 'rgba(30,41,59,0.45)', '#0f172a', '#64748b');
        drawIsoCube(ctx, cx, cy, 42, '#fbbf24', '#38bdf8', '#10b981');
        lbl(ctx, 'Vertical (Front) • Horizontal (Top) • Side', cx, cy + 155, '#fde047', 15);
        break;
      }
      case 'ch4_p92_7solids_views': {
        smoothBox3D(ctx, rx + 70, cy - 75, 85, 85, 14, '#38bdf8', '#0369a1', '#fff');
        ctx.fillStyle = '#10b981'; ctx.beginPath(); ctx.arc(cx, cy - 32, 42, 0, Math.PI * 2); ctx.fill();
        ctx.fillStyle = '#f59e0b'; ctx.beginPath(); ctx.moveTo(rx + 400, cy - 75); ctx.lineTo(rx + 355, cy + 10); ctx.lineTo(rx + 445, cy + 10); ctx.closePath(); ctx.fill();
        lbl(ctx, 'Front • Top • Side Views of 7 Solids', cx, cy + 115, '#fde047', 16);
        break;
      }
      case 'ch4_p93_matching_8objects': {
        const objs = ['Mug', 'Funnel', 'Hammer', 'Car', 'Ramp', 'Chair', 'Fan', 'Tiffin'];
        objs.forEach((o, i) => {
          const c = i % 4, r = Math.floor(i / 4);
          smoothBox3D(ctx, rx + 40 + c * 115, ry + 165 + r * 140, 95, 75, 10, '#38bdf8', '#0f172a', '#7dd3fc');
          lbl(ctx, o, rx + 88 + c * 115, ry + 202 + r * 140, '#ffffff', 14);
        });
        lbl(ctx, 'All 8 Objects Matched to Front, Top, Side!', cx, ry + 475, '#4ade80', 16);
        break;
      }
      case 'ch4_torch_sun_shadow': {
        ctx.fillStyle = '#fbbf24'; ctx.beginPath(); ctx.arc(rx + 80, cy - 10, 24, 0, Math.PI * 2); ctx.fill();
        ctx.fillStyle = 'rgba(251,191,36,0.22)';
        ctx.beginPath(); ctx.moveTo(rx + 80, cy - 10); ctx.lineTo(rx + 430, cy - 125); ctx.lineTo(rx + 430, cy + 105); ctx.closePath(); ctx.fill();
        smoothBox3D(ctx, cx - 20, cy - 40, 35, 65, 10, '#38bdf8', '#0369a1', '#fff');
        lbl(ctx, 'Sun (Distant) = True Orthographic Projection', cx, cy + 155, '#fde047', 15);
        break;
      }
      case 'ch4_p95_6cubestacks': {
        for (let i = 0; i < 3; i++) drawIsoCube(ctx, cx - 60 + i * 38, cy + 40, 24, '#38bdf8', '#0284c7', '#0369a1');
        drawIsoCube(ctx, cx - 60, cy + 12, 24, '#fbbf24', '#d97706', '#92400e');
        lbl(ctx, 'Draw Top, Front & Side Grids for All 6 Stacks', cx, cy + 135, '#fde047', 15);
        break;
      }
      case 'ch4_cube_letter_c_views': {
        for (let r = 0; r < 4; r++) drawIsoCube(ctx, cx - 40, cy - 75 + r * 36, 20, '#fbbf24', '#d97706', '#92400e');
        drawIsoCube(ctx, cx - 4, cy - 75, 20, '#fbbf24', '#d97706', '#92400e');
        drawIsoCube(ctx, cx - 4, cy + 33, 20, '#fbbf24', '#d97706', '#92400e');
        lbl(ctx, '8-Cube "C": Side = 4×1 Bar | Top = 3×1 Bar', cx, cy + 145, '#7dd3fc', 15);
        break;
      }
      case 'ch4_cube_ch_3d': {
        smoothBox3D(ctx, cx - 120, cy - 60, 85, 110, 18, '#38bdf8', '#0369a1', '#fff');
        smoothBox3D(ctx, cx + 35, cy - 60, 85, 110, 18, '#10b981', '#065f46', '#fff');
        lbl(ctx, 'Front = C', cx - 78, cy + 80, '#7dd3fc', 16);
        lbl(ctx, 'Top = H', cx + 78, cy + 80, '#34d399', 16);
        break;
      }
      case 'ch4_cube_chf_3d': {
        smoothBox3D(ctx, rx + 50, cy - 55, 95, 95, 14, '#38bdf8', '#0369a1', '#fff');
        smoothBox3D(ctx, rx + 205, cy - 55, 95, 95, 14, '#10b981', '#065f46', '#fff');
        smoothBox3D(ctx, rx + 360, cy - 55, 95, 95, 14, '#a855f7', '#581c87', '#fff');
        lbl(ctx, 'Front: C', rx + 97, cy - 8, '#fff', 18);
        lbl(ctx, 'Top: H', rx + 252, cy - 8, '#fff', 18);
        lbl(ctx, 'Side: F', rx + 407, cy - 8, '#fff', 18);
        break;
      }
      case 'ch4_p96_matching_cubes': {
        drawIsoCube(ctx, cx - 40, cy, 32, '#fbbf24', '#d97706', '#92400e');
        drawIsoCube(ctx, cx + 15, cy + 16, 32, '#38bdf8', '#0284c7', '#0369a1');
        lbl(ctx, 'Q3 -> Solid (i) | Dashed = Hidden Edge', cx, cy + 135, '#4ade80', 16);
        break;
      }

      // === PART 6 ===
      case 'ch4_cube_stack_20': {
        // 4 layers: 10 + 6 + 3 + 1 = 20
        const layers = [1, 3, 6, 10], cols = ['#fbbf24', '#10b981', '#38bdf8', '#a855f7'];
        layers.forEach((cnt, i) => {
          const h = 42, w = (i + 1) * 65;
          smoothBox3D(ctx, cx - w / 2, cy - 110 + i * 52, w, h, 14, cols[i], '#0f172a', '#fff');
          lbl(ctx, `L${i + 1}: ${cnt}`, cx, cy - 89 + i * 52, '#ffffff', 16);
        });
        lbl(ctx, 'Total = 1 + 3 + 6 + 10 = 20 Cubes', cx, cy + 155, '#fde047', 18);
        break;
      }
      case 'ch4_cube_projections_hex': {
        smoothBox3D(ctx, rx + 45, cy - 50, 85, 85, 6, '#38bdf8', '#0369a1', '#fff');
        smoothBox3D(ctx, rx + 175, cy - 50, 120, 85, 6, '#10b981', '#065f46', '#fff');
        drawIsoCube(ctx, rx + 405, cy - 8, 48, '#fbbf24', '#d97706', '#92400e');
        lbl(ctx, 'Square • Rectangle • Regular Hexagon', cx, cy + 125, '#fde047', 16);
        break;
      }
      case 'ch4_isometric_axes_hex': {
        drawIsoCube(ctx, cx, cy - 15, 78, '#38bdf8', '#10b981', '#a855f7');
        lbl(ctx, 'Height |', cx, cy - 125, '#fde047', 15);
        lbl(ctx, 'Depth /', cx - 125, cy + 65, '#34d399', 15);
        lbl(ctx, 'Length \\', cx + 125, cy + 65, '#e9d5ff', 15);
        break;
      }
      case 'ch4_tetris_5_iso': {
        drawIsoCube(ctx, rx + 95, cy - 20, 26, '#ef4444', '#b91c1c', '#7f1d1d');
        drawIsoCube(ctx, rx + 140, cy + 5, 26, '#ef4444', '#b91c1c', '#7f1d1d');
        drawIsoCube(ctx, rx + 265, cy - 20, 26, '#38bdf8', '#0284c7', '#0369a1');
        drawIsoCube(ctx, rx + 310, cy + 5, 26, '#38bdf8', '#0284c7', '#0369a1');
        drawIsoCube(ctx, rx + 265, cy - 55, 26, '#fbbf24', '#d97706', '#92400e');
        lbl(ctx, '5 Flat Tetris + 3 Non-Flat 3D = 8 Shapes!', cx, cy + 135, '#fde047', 16);
        break;
      }
      case 'ch4_p101_q2_3solids': {
        drawIsoCube(ctx, rx + 115, cy + 25, 28, '#38bdf8', '#0284c7', '#0369a1');
        drawIsoCube(ctx, rx + 255, cy + 25, 28, '#10b981', '#059669', '#065f46');
        drawIsoCube(ctx, rx + 395, cy + 25, 28, '#a855f7', '#7e22ce', '#581c87');
        lbl(ctx, '1) L-Block   2) T-Block   3) Staircase', cx, cy + 125, '#fde047', 16);
        break;
      }
      case 'ch4_ball_loop_illusion': {
        smoothBox3D(ctx, cx - 110, cy - 90, 220, 180, 24, 'rgba(245,158,11,0.3)', '#78350f', '#fbbf24');
        smoothSphere3D(ctx, cx - 55, cy - 45, 16, '#ef4444', '#7f1d1d');
        smoothSphere3D(ctx, cx + 55, cy + 45, 16, '#38bdf8', '#0c4a6e');
        lbl(ctx, 'Impossible Penrose Stairs Loop!', cx, cy + 150, '#f87171', 17);
        break;
      }
      case 'ch4_penrose_q4i_profiles': {
        ctx.strokeStyle = '#e2e8f0'; ctx.lineWidth = 14;
        ctx.beginPath(); ctx.moveTo(cx, cy - 115); ctx.lineTo(cx - 125, cy + 85); ctx.lineTo(cx + 125, cy + 85); ctx.closePath(); ctx.stroke();
        lbl(ctx, 'Penrose Tribar: Impossible Closed Cube Loop!', cx, cy + 150, '#f87171', 16);
        break;
      }
      case 'ch4_penrose_isometric_how': {
        ctx.strokeStyle = '#38bdf8'; ctx.lineWidth = 12;
        ctx.beginPath(); ctx.moveTo(cx, cy - 110); ctx.lineTo(cx - 120, cy + 85); ctx.stroke();
        ctx.strokeStyle = '#10b981';
        ctx.beginPath(); ctx.moveTo(cx - 120, cy + 85); ctx.lineTo(cx + 120, cy + 85); ctx.stroke();
        ctx.strokeStyle = '#fbbf24';
        ctx.beginPath(); ctx.moveTo(cx + 120, cy + 85); ctx.lineTo(cx, cy - 110); ctx.stroke();
        lbl(ctx, 'Local 90° Corners + 2D Alignment Trick!', cx, cy + 150, '#fde047', 16);
        break;
      }
      case 'ch4_summary_6_gems': {
        const gems = [
          { t: '1. Fractals: Carpet 8ⁿ, Gasket 3ⁿ, Koch 3·4ⁿ', c: '#ec4899' },
          { t: '2. Euler: F + V − E = 2', c: '#38bdf8' },
          { t: '3. Nets: Cube (11), Tetrahedron (2), Octahedron (11)', c: '#10b981' },
          { t: '4. Shortest Cuboid Path: Unfold Valid Net!', c: '#f59e0b' },
          { t: '5. Projections: Front, Top, Side Views', c: '#a855f7' },
          { t: '6. Isometric: 30°/120° Equal-Measure Grid', c: '#fbbf24' },
        ];
        gems.forEach((g, i) => {
          const sp = clamp(p * 1.4 - i * 0.12, 0, 1);
          if (sp <= 0) return;
          smoothBox3D(ctx, rx + 40, ry + 85 + i * 68, 430 * sp, 48, 8, g.c + '33', '#0f172a', g.c);
          if (sp > 0.4) lbl(ctx, g.t, rx + 58, ry + 109 + i * 68, '#ffffff', 14, 'left');
        });
        break;
      }
      default:
        drawIsoCube(ctx, cx, cy, 65, '#38bdf8', '#0284c7', '#0369a1');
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
