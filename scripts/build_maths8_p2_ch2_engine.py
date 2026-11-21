#!/usr/bin/env python3
"""
1920x1080 (1280x720 logical, 1.5x HiDPI via --height 1080) 2D + 3D Chalk-Talk Engine for
Class 8 Maths (Part-II) Chapter 2: The Baudhayana-Pythagoras Theorem.
- Pure #000000 black board, ZERO card/box borders.
- Live voice-synced Kalam handwriting + small yellow pen dot (r=2.2).
- Custom 2D + 3D geometric constructions matching every textbook figure.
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
    const words = String(text || '').split(' ');
    const lines = [];
    let cur = '';
    for (const w of words) {
      const test = cur ? cur + ' ' + w : w;
      if (ctx.measureText(test).width > maxW && cur) {
        lines.push(cur);
        cur = w;
      } else {
        cur = test;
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
    ctx.font = '700 14px Inter, sans-serif';
    ctx.textAlign = 'left'; ctx.textBaseline = 'middle';
    ctx.fillText(PART_LABEL, 22, 23);

    const badge = slide.badge || '';
    let bw = 0;
    if (badge) {
      ctx.font = '700 12px Inter, sans-serif';
      bw = ctx.measureText(badge).width + 22;
      ctx.strokeStyle = 'rgba(148,163,184,0.35)';
      ctx.lineWidth = 1;
      ctx.beginPath(); ctx.roundRect(W - bw - 18, 10, bw, 26, 6); ctx.stroke();
      ctx.fillStyle = '#cbd5e1';
      ctx.textAlign = 'center';
      ctx.fillText(badge, W - bw / 2 - 18, 23);
    }

    const mode = (slide.mode || 'CONCEPT').toUpperCase();
    ctx.font = '800 12px Inter, sans-serif';
    const mw = ctx.measureText(mode).width + 24;
    const mx = W - bw - (badge ? 28 : 18) - mw;
    ctx.fillStyle = pillColor(mode);
    ctx.beginPath(); ctx.roundRect(mx, 10, mw, 26, 6); ctx.fill();
    ctx.fillStyle = '#000000';
    ctx.textAlign = 'center';
    ctx.fillText(mode, mx + mw / 2, 23);
  }

  function drawWatermarks(ctx) {
    ctx.save();
    ctx.fillStyle = 'rgba(255,255,255,0.04)';
    ctx.font = '800 72px Inter, sans-serif';
    ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
    ctx.fillText('jhadekartik', W / 2, H / 2);
    ctx.fillStyle = 'rgba(255,255,255,0.20)';
    ctx.font = '700 13px Inter, sans-serif';
    ctx.textAlign = 'right'; ctx.textBaseline = 'bottom';
    ctx.fillText('jhadekartik', W - 20, H - 14);
    ctx.restore();
  }

  // ===== 2D + 3D GEOMETRIC PRIMITIVES =====
  function isoSquare3D(ctx, x, y, w, h, d, cFront, cTop, cSide, strokeCol) {
    const dx = d * 0.72, dy = -d * 0.55;
    ctx.fillStyle = cTop || '#7dd3fc';
    ctx.beginPath();
    ctx.moveTo(x, y); ctx.lineTo(x + dx, y + dy);
    ctx.lineTo(x + w + dx, y + dy); ctx.lineTo(x + w, y);
    ctx.closePath(); ctx.fill();

    ctx.fillStyle = cSide || '#0369a1';
    ctx.beginPath();
    ctx.moveTo(x + w, y); ctx.lineTo(x + w + dx, y + dy);
    ctx.lineTo(x + w + dx, y + h + dy); ctx.lineTo(x + w, y + h);
    ctx.closePath(); ctx.fill();

    ctx.fillStyle = cFront || '#0284c7';
    ctx.fillRect(x, y, w, h);
    ctx.strokeStyle = strokeCol || 'rgba(255,255,255,0.35)';
    ctx.lineWidth = 1.5;
    ctx.strokeRect(x, y, w, h);
  }

  function sphere3D(ctx, cx, cy, r, cLight, cMid, cDark) {
    const g = ctx.createRadialGradient(cx - r * 0.35, cy - r * 0.35, r * 0.1, cx, cy, r);
    g.addColorStop(0, cLight); g.addColorStop(0.55, cMid); g.addColorStop(1, cDark);
    ctx.fillStyle = g;
    ctx.beginPath(); ctx.arc(cx, cy, r, 0, Math.PI * 2); ctx.fill();
  }

  function drawRightMark(ctx, x, y, sz, dirX, dirY, col) {
    ctx.strokeStyle = col || '#fbbf24'; ctx.lineWidth = 2;
    ctx.beginPath();
    ctx.moveTo(x + dirX * sz, y);
    ctx.lineTo(x + dirX * sz, y + dirY * sz);
    ctx.lineTo(x, y + dirY * sz);
    ctx.stroke();
  }

  function polyFillStroke(ctx, pts, fillCol, strokeCol, lw, dashed) {
    ctx.save();
    ctx.beginPath();
    pts.forEach((pt, i) => i === 0 ? ctx.moveTo(pt[0], pt[1]) : ctx.lineTo(pt[0], pt[1]));
    ctx.closePath();
    if (fillCol) { ctx.fillStyle = fillCol; ctx.fill(); }
    if (strokeCol) {
      ctx.strokeStyle = strokeCol; ctx.lineWidth = lw || 2;
      if (dashed) ctx.setLineDash([6, 5]);
      ctx.stroke();
    }
    ctx.restore();
  }

  function drawNote(ctx, note, rx, ry, rw, rh, prog) {
    if (!note) return;
    ctx.save();
    ctx.globalAlpha = clamp((prog - 0.25) * 2, 0, 1);
    ctx.fillStyle = '#4ade80'; ctx.font = '700 14px Inter, sans-serif'; ctx.textAlign = 'center';
    ctx.fillText(note, rx + rw / 2, ry + rh - 22);
    ctx.restore();
  }

  // ===== CHAPTER 2: 2D + 3D GEOMETRIC VISUALIZERS =====
  function drawArea4x3D(ctx, d, rx, ry, rw, rh, prog) {
    ctx.save();
    const p = easeOut(prog);
    const s = 74;
    // Original 1x1 square (3D extruded)
    isoSquare3D(ctx, rx + 46, ry + 205, s, s, 14, '#0284c7', '#7dd3fc', '#0369a1');
    ctx.fillStyle = '#f8fafc'; ctx.font = '800 15px Inter, sans-serif'; ctx.textAlign = 'center';
    ctx.fillText('Side = 1', rx + 46 + s / 2, ry + 185);
    ctx.fillText('Area = 1', rx + 46 + s / 2, ry + 205 + s / 2 + 5);

    // Arrow
    ctx.fillStyle = '#fbbf24'; ctx.font = '800 26px Inter, sans-serif';
    ctx.fillText('→', rx + 155, ry + 245);

    // 2x2 grid of 4 extruded squares
    const gx = rx + 195, gy = ry + 155;
    for (let r = 0; r < 2; r++) {
      for (let c = 0; c < 2; c++) {
        const sp = easeOut(clamp(p * 1.5 - (r * 2 + c) * 0.15, 0, 1));
        if (sp <= 0) continue;
        isoSquare3D(ctx, gx + c * (s + 4), gy + r * (s + 4), s * sp, s * sp, 14, '#059669', '#6ee7b7', '#065f46');
      }
    }
    ctx.fillStyle = '#fde047'; ctx.font = '800 15px Inter, sans-serif';
    ctx.fillText('Side = 2 (Doubled) -> Area = 2 x 2 = 4!', gx + s + 2, gy + 2 * s + 34);
    drawNote(ctx, d.note, rx, ry, rw, rh, prog);
    ctx.restore();
  }

  function drawDiagSquare3D(ctx, d, rx, ry, rw, rh, prog) {
    ctx.save();
    const p = easeOut(prog);
    const cx = rx + rw / 2, cy = ry + 290, s = 125;
    // Tilted 3D shadow/extrusion for diagonal square
    const pts = [[cx, cy - s * 1.414], [cx + s * 1.414, cy], [cx, cy + s * 1.414], [cx - s * 1.414, cy]];
    if (p > 0.2) {
      const sp = easeOut(clamp((p - 0.2) / 0.8, 0, 1));
      const dpts = pts.map(pt => [cx + (pt[0] - cx) * sp, cy + (pt[1] - cy) * sp]);
      polyFillStroke(ctx, dpts, 'rgba(16,185,129,0.22)', '#34d399', 2.5, true);
    }
    // Original square at bottom-left quadrant
    isoSquare3D(ctx, cx - s, cy, s, s, 12, 'rgba(56,189,248,0.45)', '#7dd3fc', '#0369a1', '#38bdf8');
    // Diagonal line
    ctx.strokeStyle = '#fbbf24'; ctx.lineWidth = 3.5;
    ctx.beginPath(); ctx.moveTo(cx - s, cy); ctx.lineTo(cx, cy + s); ctx.stroke();
    ctx.fillStyle = '#fde047'; ctx.font = '800 14px Inter, sans-serif'; ctx.textAlign = 'center';
    ctx.fillText('Diagonal (2x Area)', cx - s / 2 + 28, cy + s / 2 - 12);
    drawNote(ctx, d.note, rx, ry, rw, rh, prog);
    ctx.restore();
  }

  function drawEwNsProof(ctx, d, rx, ry, rw, rh, prog) {
    ctx.save();
    const p = easeOut(prog);
    const cx = rx + rw / 2, cy = ry + 280, s = 118;
    // 2D Outer bounding square (E-W & N-S)
    polyFillStroke(ctx, [[cx - s, cy - s], [cx + s, cy - s], [cx + s, cy + s], [cx - s, cy + s]], 'rgba(30,41,59,0.35)', '#64748b', 1.5, true);
    // Original square (bottom-left) = 2 triangles
    polyFillStroke(ctx, [[cx - s, cy], [cx, cy], [cx, cy + s], [cx - s, cy + s]], 'rgba(56,189,248,0.35)', '#38bdf8', 2.5, false);
    // Dotted tilted square = 4 triangles
    if (p > 0.25) {
      polyFillStroke(ctx, [[cx, cy - s], [cx + s, cy], [cx, cy + s], [cx - s, cy]], 'rgba(16,185,129,0.25)', '#34d399', 2.5, true);
    }
    // E-W and N-S perpendicular lines
    if (p > 0.45) {
      ctx.strokeStyle = '#fbbf24'; ctx.lineWidth = 2;
      ctx.beginPath(); ctx.moveTo(cx - s, cy); ctx.lineTo(cx + s, cy); ctx.moveTo(cx, cy - s); ctx.lineTo(cx, cy + s); ctx.stroke();
      ctx.fillStyle = '#fde047'; ctx.font = '700 13px Inter, sans-serif'; ctx.textAlign = 'center';
      ctx.fillText('1', cx - s * 0.4, cy + s * 0.35);
      ctx.fillText('2', cx - s * 0.65, cy + s * 0.72);
      ctx.fillText('3', cx + s * 0.35, cy + s * 0.35);
      ctx.fillText('4', cx + s * 0.35, cy - s * 0.35);
    }
    ctx.fillStyle = '#f8fafc'; ctx.font = '800 15px Inter, sans-serif'; ctx.textAlign = 'center';
    ctx.fillText('Original = 2 Triangles | Tilted = 4 Triangles', cx, cy + s + 34);
    drawNote(ctx, d.note, rx, ry, rw, rh, prog);
    ctx.restore();
  }

  function drawDoublingSeq3D(ctx, d, rx, ry, rw, rh, prog) {
    ctx.save();
    const p = easeOut(prog);
    const items = [
      { cx: rx + 100, s: 44, rot: 0, lbl: '2 Tri (1x)', col: '#38bdf8' },
      { cx: rx + 250, s: 62, rot: Math.PI / 4, lbl: '4 Tri (2x)', col: '#10b981' },
      { cx: rx + 415, s: 88, rot: 0, lbl: '8 Tri (4x)', col: '#fbbf24' },
    ];
    items.forEach((it, i) => {
      const sp = easeOut(clamp(p * 1.4 - i * 0.2, 0, 1));
      if (sp <= 0) return;
      ctx.save();
      ctx.translate(it.cx, ry + 260);
      ctx.rotate(it.rot);
      const hs = it.s * sp;
      isoSquare3D(ctx, -hs, -hs, hs * 2, hs * 2, 10, it.col + '55', it.col, '#0f172a', it.col);
      ctx.restore();
      ctx.fillStyle = '#f8fafc'; ctx.font = '800 14px Inter, sans-serif'; ctx.textAlign = 'center';
      ctx.fillText(it.lbl, it.cx, ry + 390);
    });
    drawNote(ctx, d.note, rx, ry, rw, rh, prog);
    ctx.restore();
  }

  function drawPaperDouble8(ctx, d, rx, ry, rw, rh, prog) {
    ctx.save();
    const p = easeOut(prog);
    const cx = rx + rw / 2, cy = ry + 275, s = 86;
    // Center Square 1 (pieces 1, 2, 3, 4)
    isoSquare3D(ctx, cx - s, cy - s, s * 2, s * 2, 10, 'rgba(245,158,11,0.35)', '#fde68a', '#b45309', '#fbbf24');
    ctx.strokeStyle = '#fbbf24'; ctx.lineWidth = 1.5;
    ctx.beginPath(); ctx.moveTo(cx - s, cy - s); ctx.lineTo(cx + s, cy + s); ctx.moveTo(cx + s, cy - s); ctx.lineTo(cx - s, cy + s); ctx.stroke();
    ctx.fillStyle = '#fef08a'; ctx.font = '800 14px Inter, sans-serif'; ctx.textAlign = 'center';
    ctx.fillText('1', cx - s * 0.45, cy + 4); ctx.fillText('2', cx, cy - s * 0.45);
    ctx.fillText('3', cx + s * 0.45, cy + 4); ctx.fillText('4', cx, cy + s * 0.55);

    // Pieces 5, 6, 7, 8 placed around Square 1
    const tris = [
      { pts: [[cx - s, cy - s], [cx, cy - 2 * s], [cx + s, cy - s]], lbl: '6', lx: cx, ly: cy - s * 1.35 },
      { pts: [[cx + s, cy - s], [cx + 2 * s, cy], [cx + s, cy + s]], lbl: '7', lx: cx + s * 1.35, ly: cy + 5 },
      { pts: [[cx + s, cy + s], [cx, cy + 2 * s], [cx - s, cy + s]], lbl: '8', lx: cx, ly: cy + s * 1.45 },
      { pts: [[cx - s, cy + s], [cx - 2 * s, cy], [cx - s, cy - s]], lbl: '5', lx: cx - s * 1.35, ly: cy + 5 },
    ];
    tris.forEach((tr, i) => {
      const sp = easeOut(clamp(p * 1.5 - i * 0.15, 0, 1));
      if (sp <= 0) return;
      ctx.globalAlpha = sp;
      polyFillStroke(ctx, tr.pts, 'rgba(56,189,248,0.35)', '#38bdf8', 2, false);
      ctx.fillStyle = '#e0f2fe'; ctx.fillText(tr.lbl, tr.lx, tr.ly);
    });
    ctx.globalAlpha = 1;
    drawNote(ctx, d.note, rx, ry, rw, rh, prog);
    ctx.restore();
  }

  function drawHalvingTilted(ctx, d, rx, ry, rw, rh, prog) {
    ctx.save();
    const p = easeOut(prog);
    const cx = rx + rw / 2, cy = ry + 275, s = 132;
    isoSquare3D(ctx, cx - s, cy - s, s * 2, s * 2, 12, 'rgba(30,41,59,0.6)', '#475569', '#0f172a', '#94a3b8');
    if (p > 0.2) {
      polyFillStroke(ctx, [[cx, cy - s], [cx + s, cy], [cx, cy + s], [cx - s, cy]], 'rgba(168,85,247,0.38)', '#c084fc', 2.5, false);
    }
    if (p > 0.5) {
      ctx.strokeStyle = '#fbbf24'; ctx.lineWidth = 1.8; ctx.setLineDash([5, 5]);
      ctx.beginPath(); ctx.moveTo(cx - s, cy); ctx.lineTo(cx + s, cy); ctx.moveTo(cx, cy - s); ctx.lineTo(cx, cy + s); ctx.stroke();
      ctx.setLineDash([]);
    }
    ctx.fillStyle = '#f8fafc'; ctx.font = '800 15px Inter, sans-serif'; ctx.textAlign = 'center';
    ctx.fillText('Inner = 4 Triangles | Outer = 8 Triangles (1/2 Area)', cx, cy + s + 34);
    drawNote(ctx, d.note, rx, ry, rw, rh, prog);
    ctx.restore();
  }

  function drawPaperFoldPQRS(ctx, d, rx, ry, rw, rh, prog) {
    ctx.save();
    const p = easeOut(prog);
    const cx = rx + rw / 2, cy = ry + 275, s = 130;
    polyFillStroke(ctx, [[cx - s, cy - s], [cx + s, cy - s], [cx + s, cy + s], [cx - s, cy + s]], 'rgba(234,179,8,0.18)', '#eab308', 2, true);
    polyFillStroke(ctx, [[cx, cy - s], [cx + s, cy], [cx, cy + s], [cx - s, cy]], 'rgba(250,204,21,0.42)', '#fde047', 2.5, false);
    if (p > 0.35) {
      ctx.strokeStyle = '#38bdf8'; ctx.lineWidth = 2;
      ctx.beginPath(); ctx.moveTo(cx - s, cy); ctx.lineTo(cx + s, cy); ctx.moveTo(cx, cy - s); ctx.lineTo(cx, cy + s); ctx.stroke();
    }
    ctx.fillStyle = '#f8fafc'; ctx.font = '800 16px Inter, sans-serif'; ctx.textAlign = 'center';
    ctx.fillText('R', cx, cy - s - 12); ctx.fillText('P', cx, cy + s + 22);
    ctx.fillText('S', cx - s - 16, cy + 6); ctx.fillText('Q', cx + s + 16, cy + 6);
    drawNote(ctx, d.note, rx, ry, rw, rh, prog);
    ctx.restore();
  }

  function drawPqrsCongruence(ctx, d, rx, ry, rw, rh, prog) {
    ctx.save();
    const p = easeOut(prog);
    const cx = rx + rw / 2, cy = ry + 275, s = 128;
    polyFillStroke(ctx, [[cx, cy - s], [cx + s, cy], [cx, cy + s], [cx - s, cy]], 'rgba(16,185,129,0.28)', '#34d399', 2.5, false);
    // QS and PR diagonals + right angle mark at center
    ctx.strokeStyle = '#fbbf24'; ctx.lineWidth = 2.5;
    ctx.beginPath(); ctx.moveTo(cx - s, cy); ctx.lineTo(cx + s, cy); ctx.moveTo(cx, cy - s); ctx.lineTo(cx, cy + s); ctx.stroke();
    drawRightMark(ctx, cx, cy, 16, 1, -1, '#fbbf24');
    if (p > 0.4) {
      ctx.fillStyle = '#38bdf8'; ctx.font = '800 14px Inter, sans-serif'; ctx.textAlign = 'center';
      ctx.fillText('45° + 45° = 90° at P, Q, R, S', cx, cy + s + 34);
    }
    drawNote(ctx, d.note, rx, ry, rw, rh, prog);
    ctx.restore();
  }

  function drawRestPear(ctx, d, rx, ry, rw, rh, prog) {
    ctx.save();
    const p = easeOut(prog);
    const x0 = rx + 135, y0 = ry + 390, s = 105;
    // Square PEAR
    isoSquare3D(ctx, x0, y0 - s, s, s, 10, 'rgba(56,189,248,0.4)', '#7dd3fc', '#0369a1', '#38bdf8');
    // Dotted Square REST on diagonal ER
    if (p > 0.3) {
      polyFillStroke(ctx, [[x0, y0 - s], [x0 + s, y0 - 2 * s], [x0 + 2 * s, y0 - s], [x0 + s, y0]], 'rgba(16,185,129,0.28)', '#34d399', 2.5, true);
    }
    ctx.strokeStyle = '#fbbf24'; ctx.lineWidth = 3;
    ctx.beginPath(); ctx.moveTo(x0, y0 - s); ctx.lineTo(x0 + s, y0); ctx.stroke();
    drawRightMark(ctx, x0, y0, 14, 1, -1, '#fbbf24');
    ctx.fillStyle = '#f8fafc'; ctx.font = '800 14px Inter, sans-serif'; ctx.textAlign = 'center';
    ctx.fillText('P', x0 - 12, y0 + 14); ctx.fillText('E', x0 + s + 12, y0 + 14);
    ctx.fillText('R', x0 - 14, y0 - s); ctx.fillText('A', x0 + s + 14, y0 - s + 14);
    ctx.fillText('T', x0 + s, y0 - 2 * s - 10); ctx.fillText('S', x0 + 2 * s + 14, y0 - s);
    ctx.fillStyle = '#fde047'; ctx.fillText('c² = 2 × 1 = 2  ⇒  c = √2', rx + rw / 2, y0 + 44);
    drawNote(ctx, d.note, rx, ry, rw, rh, prog);
    ctx.restore();
  }

  function drawSqrt2Zoom3D(ctx, d, rx, ry, rw, rh, prog) {
    ctx.save();
    const p = easeOut(prog);
    const tiers = [
      { lbl: '1 < √2 < 2', sub: '1²=1, 2²=4', col: '#38bdf8' },
      { lbl: '1.4 < √2 < 1.5', sub: '1.4²=1.96, 1.5²=2.25', col: '#a855f7' },
      { lbl: '1.41 < √2 < 1.42', sub: '1.41²=1.9881, 1.42²=2.0164', col: '#f59e0b' },
      { lbl: '1.414 < √2 < 1.415', sub: '1.414²=1.999396, 1.415²=2.002225', col: '#10b981' },
    ];
    tiers.forEach((tr, i) => {
      const sp = easeOut(clamp(p * 1.5 - i * 0.16, 0, 1));
      if (sp <= 0) return;
      const y = ry + 110 + i * 95;
      isoSquare3D(ctx, rx + 55, y, (rw - 120) * sp, 52, 12, tr.col + '33', tr.col, '#0f172a', tr.col);
      if (sp > 0.4) {
        ctx.fillStyle = '#ffffff'; ctx.font = '800 16px Inter, sans-serif'; ctx.textAlign = 'left';
        ctx.fillText(tr.lbl, rx + 72, y + 22);
        ctx.fillStyle = '#fde047'; ctx.font = '700 13px Inter, sans-serif';
        ctx.fillText(tr.sub, rx + 72, y + 42);
      }
    });
    drawNote(ctx, d.note, rx, ry, rw, rh, prog);
    ctx.restore();
  }

  function drawEuclidBalance3D(ctx, d, rx, ry, rw, rh, prog) {
    ctx.save();
    const cx = rx + rw / 2, cy = ry + 280;
    const p = easeOut(prog);
    // Fulcrum & tilted beam (impossible balance: 2n² = m²)
    isoSquare3D(ctx, cx - 22, cy + 10, 44, 90, 14, '#475569', '#94a3b8', '#1e293b');
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(-0.18 * p);
    isoSquare3D(ctx, -180, -8, 360, 16, 10, '#cbd5e1', '#f8fafc', '#64748b');
    isoSquare3D(ctx, -165, -72, 115, 62, 14, '#ef4444', '#fca5a5', '#991b1b');
    ctx.fillStyle = '#ffffff'; ctx.font = '800 16px Inter, sans-serif'; ctx.textAlign = 'center';
    ctx.fillText('2n² (Odd 2s)', -108, -36);
    isoSquare3D(ctx, 50, -72, 115, 62, 14, '#38bdf8', '#bae6fd', '#0369a1');
    ctx.fillStyle = '#ffffff'; ctx.fillText('m² (Even 2s)', 108, -36);
    ctx.restore();
    ctx.fillStyle = '#f87171'; ctx.font = '800 18px Inter, sans-serif'; ctx.textAlign = 'center';
    ctx.fillText('ODD ≠ EVEN  ⇒  √2 ≠ m/n!', cx, ry + 435);
    drawNote(ctx, d.note, rx, ry, rw, rh, prog);
    ctx.restore();
  }

  function drawRightTriangleCard(ctx, d, rx, ry, rw, rh, prog) {
    // Versatile 2D + 3D right-triangle + extruded squares visualizer parameterized by d.a, d.b, d.c, d.lblA, d.lblB, d.lblC
    ctx.save();
    const p = easeOut(prog);
    const x0 = rx + 150, y0 = ry + 365;
    const rawW = d.w || 155, rawH = d.h || 125;
    const maxDim = Math.max(rawW, rawH, 1);
    const scaleF = rawW <= 45 && rawH <= 45 ? 165 / maxDim : 1;
    const w = Math.max(70, Math.min(200, rawW * scaleF));
    const h = Math.max(65, Math.min(180, rawH * scaleF));
    // Extruded squares on legs if d.showSquares
    if (d.showSquares !== false) {
      isoSquare3D(ctx, x0 - 70, y0 - 70, 68 * p, 68 * p, 8, 'rgba(56,189,248,0.35)', '#7dd3fc', '#0369a1', '#38bdf8');
      isoSquare3D(ctx, x0, y0 + 4, 68 * p, 68 * p, 8, 'rgba(168,85,247,0.35)', '#e9d5ff', '#6b21a8', '#a855f7');
    }
    polyFillStroke(ctx, [[x0, y0], [x0 + w, y0], [x0, y0 - h]], 'rgba(16,185,129,0.25)', '#34d399', 3, false);
    drawRightMark(ctx, x0, y0, 16, 1, -1, '#fbbf24');
    ctx.fillStyle = '#7dd3fc'; ctx.font = '800 16px Inter, sans-serif'; ctx.textAlign = 'right';
    ctx.fillText(d.lblA || 'a', x0 - 10, y0 - h / 2);
    ctx.fillStyle = '#e9d5ff'; ctx.textAlign = 'center';
    ctx.fillText(d.lblB || 'b', x0 + w / 2, y0 + 22);
    ctx.fillStyle = '#fde047'; ctx.textAlign = 'left';
    ctx.fillText(d.lblC || 'c', x0 + w / 2 + 16, y0 - h / 2 - 8);
    if (d.eq) {
      ctx.fillStyle = '#f8fafc'; ctx.font = '800 18px Inter, sans-serif'; ctx.textAlign = 'center';
      ctx.fillText(d.eq, rx + rw / 2, ry + 485);
    }
    drawNote(ctx, d.note, rx, ry, rw, rh, prog);
    ctx.restore();
  }

  function drawBaudhayanaDissect(ctx, d, rx, ry, rw, rh, prog) {
    ctx.save();
    const p = easeOut(prog);
    const cx = rx + rw / 2, cy = ry + 300;
    const a = 78, b = 128;
    // Tilted square T + U + V
    if (d.phase === 1) {
      // Joined squares a and b with diagonal of rectangle a x b
      isoSquare3D(ctx, cx - a - b / 2, cy - a, a, a, 10, 'rgba(239,68,68,0.38)', '#fca5a5', '#991b1b', '#f87171');
      isoSquare3D(ctx, cx - b / 2, cy - b, b, b, 10, 'rgba(245,158,11,0.38)', '#fde68a', '#b45309', '#fbbf24');
      ctx.strokeStyle = '#38bdf8'; ctx.lineWidth = 3;
      ctx.beginPath(); ctx.moveTo(cx - b / 2 + (b - a), cy); ctx.lineTo(cx + b / 2, cy - b); ctx.stroke();
      ctx.fillStyle = '#f8fafc'; ctx.font = '700 15px Inter, sans-serif'; ctx.textAlign = 'center';
      ctx.fillText('a', cx - a / 2 - b / 2, cy + 24);
      ctx.fillText('b - a', cx - b / 2 + (b - a) / 2, cy + 24);
      ctx.fillText('a', cx + b / 2 - a / 2, cy + 24);
    } else {
      // Full T, U, V, W, X dissection with 90-x and x angles
      const xL = cx - 105, yB = cy + 65;
      polyFillStroke(ctx, [[xL, yB], [xL + 75, yB], [xL + 75, yB - 115]], 'rgba(56,189,248,0.4)', '#38bdf8', 2, false); // W
      polyFillStroke(ctx, [[xL + 125, yB], [xL + 200, yB], [xL + 200, yB - 115]], 'rgba(56,189,248,0.4)', '#38bdf8', 2, false); // X
      polyFillStroke(ctx, [[xL + 75, yB], [xL + 125, yB], [xL + 125, yB - 115], [xL + 75, yB - 115]], 'rgba(245,158,11,0.4)', '#fbbf24', 2, false); // V
      if (p > 0.3) {
        polyFillStroke(ctx, [[xL, yB - 75], [xL + 75, yB - 115], [xL + 75, yB - 190]], 'rgba(16,185,129,0.45)', '#34d399', 2, false); // T
        polyFillStroke(ctx, [[xL + 75, yB - 115], [xL + 200, yB - 115], [xL + 75, yB - 190]], 'rgba(16,185,129,0.45)', '#34d399', 2, false); // U
      }
      ctx.fillStyle = '#ffffff'; ctx.font = '800 15px Inter, sans-serif'; ctx.textAlign = 'center';
      ctx.fillText('T', xL + 48, yB - 118); ctx.fillText('U', xL + 118, yB - 135);
      ctx.fillText('V', xL + 100, yB - 50); ctx.fillText('W', xL + 52, yB - 25); ctx.fillText('X', xL + 172, yB - 25);
      ctx.fillStyle = '#fde047'; ctx.fillText('Area(T+U+V) = Area(V+W+X) = a² + b² = c²', cx, yB + 42);
    }
    drawNote(ctx, d.note, rx, ry, rw, rh, prog);
    ctx.restore();
  }

  function drawLotusLake(ctx, d, rx, ry, rw, rh, prog) {
    ctx.save();
    const p = easeOut(prog);
    const cx = rx + rw / 2 - 30, waterY = ry + 235, bedY = ry + 415;
    // 3D Water block
    isoSquare3D(ctx, rx + 55, waterY, rw - 110, bedY - waterY, 12, 'rgba(14,165,233,0.22)', 'rgba(125,211,252,0.3)', 'rgba(3,105,161,0.3)', '#38bdf8');
    // Vertical stem (x + 1)
    ctx.strokeStyle = '#4ade80'; ctx.lineWidth = 3.5;
    ctx.beginPath(); ctx.moveTo(cx, bedY); ctx.lineTo(cx, waterY - 45); ctx.stroke();
    sphere3D(ctx, cx, waterY - 52, 14, '#fbcfe8', '#f472b6', '#9d174d'); // Lotus flower
    // Swayed stem touching water 3 units away
    if (p > 0.3) {
      const sx = cx + 135 * p;
      ctx.strokeStyle = '#fbbf24'; ctx.lineWidth = 3;
      ctx.beginPath(); ctx.moveTo(cx, bedY); ctx.lineTo(sx, waterY); ctx.stroke();
      sphere3D(ctx, sx, waterY - 6, 12, '#fbcfe8', '#f472b6', '#9d174d');
      ctx.fillStyle = '#fde047'; ctx.font = '800 15px Inter, sans-serif'; ctx.textAlign = 'center';
      ctx.fillText('3', (cx + sx) / 2, waterY - 14);
      ctx.fillText('x + 1', (cx + sx) / 2 + 24, (bedY + waterY) / 2 + 12);
    }
    ctx.fillStyle = '#f8fafc'; ctx.font = '800 15px Inter, sans-serif'; ctx.textAlign = 'center';
    ctx.fillText('1', cx - 14, waterY - 22);
    ctx.fillText('x', cx - 16, (waterY + bedY) / 2);
    drawNote(ctx, d.note, rx, ry, rw, rh, prog);
    ctx.restore();
  }

  function drawDotGridSquare(ctx, d, rx, ry, rw, rh, prog) {
    ctx.save();
    const p = easeOut(prog);
    const ox = rx + 135, oy = ry + 145, step = 62;
    for (let r = 0; r < 5; r++) {
      for (let c = 0; c < 5; c++) {
        sphere3D(ctx, ox + c * step, oy + r * step, 4.5, '#f8fafc', '#94a3b8', '#475569');
      }
    }
    if (p > 0.25) {
      // Tilted Area 5 square (2² + 1² = 5)
      polyFillStroke(ctx, [[ox + step, oy], [ox + 3 * step, oy + step], [ox + 2 * step, oy + 3 * step], [ox, oy + 2 * step]], 'rgba(16,185,129,0.3)', '#34d399', 3, false);
      // Area 2 square (1² + 1² = 2)
      polyFillStroke(ctx, [[ox + 3 * step, oy + 2 * step], [ox + 4 * step, oy + 3 * step], [ox + 3 * step, oy + 4 * step], [ox + 2 * step, oy + 3 * step]], 'rgba(251,191,36,0.3)', '#fbbf24', 2.5, false);
    }
    ctx.fillStyle = '#4ade80'; ctx.font = '800 15px Inter, sans-serif'; ctx.textAlign = 'center';
    ctx.fillText('Area = 2 (1²+1²) | Area = 5 (2²+1²) | Area = 3 IMPOSSIBLE!', rx + rw / 2, oy + 4 * step + 48);
    drawNote(ctx, d.note, rx, ry, rw, rh, prog);
    ctx.restore();
  }

  function drawRhombus3D(ctx, d, rx, ry, rw, rh, prog) {
    ctx.save();
    const cx = rx + rw / 2, cy = ry + 275;
    const dx = 165, dy = 95;
    polyFillStroke(ctx, [[cx, cy - dy], [cx + dx, cy], [cx, cy + dy], [cx - dx, cy]], 'rgba(168,85,247,0.28)', '#c084fc', 3, false);
    ctx.strokeStyle = '#38bdf8'; ctx.lineWidth = 2;
    ctx.beginPath(); ctx.moveTo(cx - dx, cy); ctx.lineTo(cx + dx, cy); ctx.moveTo(cx, cy - dy); ctx.lineTo(cx, cy + dy); ctx.stroke();
    drawRightMark(ctx, cx, cy, 14, 1, -1, '#fbbf24');
    ctx.fillStyle = '#fde047'; ctx.font = '800 15px Inter, sans-serif'; ctx.textAlign = 'center';
    ctx.fillText('35', cx + dx / 2, cy - 10);
    ctx.fillText('12', cx + 18, cy - dy / 2);
    ctx.fillStyle = '#4ade80'; ctx.fillText('Side = √(12² + 35²) = 37', cx + dx / 2 + 12, cy - dy / 2 - 14);
    drawNote(ctx, d.note, rx, ry, rw, rh, prog);
    ctx.restore();
  }

  function drawEquilateral3D(ctx, d, rx, ry, rw, rh, prog) {
    ctx.save();
    const cx = rx + rw / 2, by = ry + 390, half = 135, h = 234;
    polyFillStroke(ctx, [[cx - half, by], [cx + half, by], [cx, by - h]], 'rgba(16,185,129,0.25)', '#34d399', 3, false);
    ctx.strokeStyle = '#fbbf24'; ctx.lineWidth = 2.5; ctx.setLineDash([6, 5]);
    ctx.beginPath(); ctx.moveTo(cx, by - h); ctx.lineTo(cx, by); ctx.stroke();
    ctx.setLineDash([]);
    drawRightMark(ctx, cx, by, 14, 1, -1, '#fbbf24');
    ctx.fillStyle = '#f8fafc'; ctx.font = '800 15px Inter, sans-serif'; ctx.textAlign = 'center';
    ctx.fillText('6', cx - half / 2 - 16, by - h / 2);
    ctx.fillText('3', cx - half / 2, by + 22); ctx.fillText('3', cx + half / 2, by + 22);
    ctx.fillStyle = '#fde047'; ctx.fillText('h = √(6² - 3²) = 3√3', cx + 68, by - h / 2);
    drawNote(ctx, d.note, rx, ry, rw, rh, prog);
    ctx.restore();
  }

  function drawTriplesTower3D(ctx, d, rx, ry, rw, rh, prog) {
    ctx.save();
    const p = easeOut(prog);
    const list = d.items || ['(3, 4, 5)', '(5, 12, 13)', '(8, 15, 17)', '(6, 8, 10)', '(9, 12, 15)', '(12, 16, 20)'];
    list.forEach((lbl, i) => {
      const sp = easeOut(clamp(p * 1.6 - i * 0.1, 0, 1));
      if (sp <= 0) return;
      const col = i % 2 === 0 ? '#0284c7' : '#059669';
      const y = ry + 100 + i * 62;
      isoSquare3D(ctx, rx + 70, y, (rw - 150) * sp, 38, 12, col + '66', col, '#0f172a', col);
      if (sp > 0.4) {
        ctx.fillStyle = '#ffffff'; ctx.font = '800 16px Inter, sans-serif'; ctx.textAlign = 'center';
        ctx.fillText(lbl, rx + rw / 2, y + 25);
      }
    });
    drawNote(ctx, d.note, rx, ry, rw, rh, prog);
    ctx.restore();
  }

  function drawFermatCubes3D(ctx, d, rx, ry, rw, rh, prog) {
    ctx.save();
    const cx = rx + rw / 2, cy = ry + 265;
    isoSquare3D(ctx, cx - 155, cy - 35, 65, 65, 22, '#0284c7', '#7dd3fc', '#0369a1');
    isoSquare3D(ctx, cx - 45, cy - 35, 65, 65, 22, '#a855f7', '#e9d5ff', '#6b21a8');
    isoSquare3D(ctx, cx + 75, cy - 50, 82, 82, 26, '#ef4444', '#fca5a5', '#991b1b');
    ctx.fillStyle = '#fde047'; ctx.font = '800 24px Inter, sans-serif'; ctx.textAlign = 'center';
    ctx.fillText('+', cx - 68, cy + 6);
    ctx.fillText('≠', cx + 46, cy + 6);
    ctx.fillStyle = '#f8fafc'; ctx.font = '800 16px Inter, sans-serif';
    ctx.fillText('xⁿ + yⁿ = zⁿ has NO solution for n > 2!', cx, cy + 110);
    ctx.fillStyle = '#4ade80'; ctx.fillText('Proved by Andrew Wiles in 1994', cx, cy + 142);
    drawNote(ctx, d.note, rx, ry, rw, rh, prog);
    ctx.restore();
  }

  function drawPuzzle3Boxes(ctx, d, rx, ry, rw, rh, prog) {
    ctx.save();
    const boxes = [
      { lbl: 'RED (False)', col: '#ef4444', top: '#fca5a5', x: rx + 55 },
      { lbl: 'BLUE (False)', col: '#38bdf8', top: '#bae6fd', x: rx + 205 },
      { lbl: 'GREEN (False)', col: '#10b981', top: '#6ee7b7', x: rx + 355 },
    ];
    boxes.forEach((b, i) => {
      const sp = easeOut(clamp(prog * 1.5 - i * 0.15, 0, 1));
      if (sp <= 0) return;
      isoSquare3D(ctx, b.x, ry + 205, 95, 95 * sp, 18, b.col + '55', b.top, '#0f172a', b.col);
      ctx.fillStyle = '#ffffff'; ctx.font = '800 13px Inter, sans-serif'; ctx.textAlign = 'center';
      ctx.fillText(b.lbl, b.x + 47, ry + 182);
    });
    ctx.fillStyle = '#fde047'; ctx.font = '800 15px Inter, sans-serif'; ctx.textAlign = 'center';
    ctx.fillText('Open 1 box (say RED): if Blue inside ->', rx + rw / 2, ry + 360);
    ctx.fillStyle = '#4ade80';
    ctx.fillText('GREEN must be Red, and BLUE must be Green!', rx + rw / 2, ry + 390);
    drawNote(ctx, d.note, rx, ry, rw, rh, prog);
    ctx.restore();
  }

  function drawMultiTriangles3D(ctx, d, rx, ry, rw, rh, prog) {
    ctx.save();
    const items = d.items || [{ a: '7', b: '9', c: '√130' }, { a: '4', b: '?', c: '10' }, { a: '40', b: '?', c: '41' }];
    items.forEach((it, i) => {
      const sp = easeOut(clamp(prog * 1.5 - i * 0.18, 0, 1));
      if (sp <= 0) return;
      const ox = rx + 85, oy = ry + 175 + i * 155;
      polyFillStroke(ctx, [[ox, oy], [ox + 120 * sp, oy], [ox, oy - 75 * sp]], 'rgba(56,189,248,0.28)', '#38bdf8', 2.5, false);
      drawRightMark(ctx, ox, oy, 12, 1, -1, '#fbbf24');
      ctx.fillStyle = '#f8fafc'; ctx.font = '800 14px Inter, sans-serif'; ctx.textAlign = 'left';
      ctx.fillText(`a=${it.a}, b=${it.b}, c=${it.c}`, ox + 148, oy - 35);
    });
    drawNote(ctx, d.note, rx, ry, rw, rh, prog);
    ctx.restore();
  }

  function drawLastDigitWheel3D(ctx, d, rx, ry, rw, rh, prog) {
    ctx.save();
    const p = easeOut(prog);
    const digits = [1, 2, 3, 4, 5, 6, 7, 8, 9];
    const sqEnd  = [1, 4, 9, 6, 5, 6, 9, 4, 1];
    const cols = 3, tileW = 128, tileH = 76, gapX = 18, gapY = 18;
    const x0 = rx + (rw - (cols * tileW + (cols - 1) * gapX)) / 2;
    const y0 = ry + 115;
    digits.forEach((dig, i) => {
      const sp = easeOut(clamp(p * 1.6 - i * 0.08, 0, 1));
      if (sp <= 0) return;
      const c = i % cols, r = Math.floor(i / cols);
      const x = x0 + c * (tileW + gapX), y = y0 + r * (tileH + gapY);
      isoSquare3D(ctx, x, y, tileW * sp, tileH, 10, 'rgba(56,189,248,0.28)', '#7dd3fc', '#0369a1', '#38bdf8');
      if (sp > 0.45) {
        ctx.fillStyle = '#f8fafc'; ctx.font = '800 17px Inter, sans-serif'; ctx.textAlign = 'center';
        ctx.fillText(`${dig}² = ${dig * dig}`, x + tileW / 2, y + 20);
        ctx.fillStyle = '#fbbf24'; ctx.font = '800 14px Inter, sans-serif';
        ctx.fillText(`ends in ${sqEnd[i]} ≠ 0`, x + tileW / 2, y + 48);
      }
    });
    ctx.fillStyle = '#f87171'; ctx.font = '800 17px Inter, sans-serif'; ctx.textAlign = 'center';
    ctx.fillText('NO non-zero digit squared ends in 0!', rx + rw / 2, ry + 435);
    drawNote(ctx, d.note, rx, ry, rw, rh, prog);
    ctx.restore();
  }

  function drawBaudhayanaAngles3D(ctx, d, rx, ry, rw, rh, prog) {
    ctx.save();
    const p = easeOut(prog);
    const cx = rx + rw / 2, cy = ry + 295;
    const a = 78, b = 126, s = a + b;
    const x0 = cx - s / 2, y0 = cy - s / 2;
    isoSquare3D(ctx, x0, y0, s, s, 10, 'rgba(30,41,59,0.55)', '#64748b', '#0f172a', '#94a3b8');
    // Tilted inner square of side c
    if (p > 0.25) {
      polyFillStroke(ctx, [[x0 + a, y0], [x0 + s, y0 + a], [x0 + b, y0 + s], [x0, y0 + b]], 'rgba(16,185,129,0.34)', '#34d399', 3, false);
    }
    ctx.fillStyle = '#fde047'; ctx.font = '800 16px Inter, sans-serif'; ctx.textAlign = 'center';
    ctx.fillText('c', x0 + a + b / 2 + 10, y0 + a / 2 - 4);
    ctx.fillText('c', x0 + b / 2 - 12, y0 + b + a / 2 + 12);
    ctx.fillStyle = '#38bdf8'; ctx.font = '700 14px Inter, sans-serif';
    ctx.fillText('x + (90° − x) = 90° at every corner!', cx, ry + 455);
    ctx.fillStyle = '#4ade80'; ctx.font = '800 17px Inter, sans-serif';
    ctx.fillText('Area = c² = a² + b²', cx, ry + 485);
    drawNote(ctx, d.note, rx, ry, rw, rh, prog);
    ctx.restore();
  }

  function drawDiagram(ctx, slide, t) {
    const d = slide.diag;
    if (!d) return;
    const rx = 742, ry = 60, rw = 514, rh = 635;
    ctx.strokeStyle = 'rgba(255,255,255,0.16)';
    ctx.setLineDash([6, 6]); ctx.lineWidth = 1.5;
    ctx.beginPath(); ctx.moveTo(724, 60); ctx.lineTo(724, H - 28); ctx.stroke();
    ctx.setLineDash([]);

    ctx.fillStyle = '#38bdf8'; ctx.font = '700 16px Inter, sans-serif';
    ctx.textAlign = 'center'; ctx.textBaseline = 'top';
    ctx.fillText(d.title || '', rx + rw / 2, ry + 8);

    const dur = Math.max(1.5, (slide.t1 - slide.t0) * 0.55);
    const prog = clamp((t - slide.t0) / dur, 0, 1);

    switch (d.type) {
      case 'area_4x_3d':          drawArea4x3D(ctx, d, rx, ry, rw, rh, prog); break;
      case 'diag_square_3d':      drawDiagSquare3D(ctx, d, rx, ry, rw, rh, prog); break;
      case 'ew_ns_proof':         drawEwNsProof(ctx, d, rx, ry, rw, rh, prog); break;
      case 'doubling_seq_3d':     drawDoublingSeq3D(ctx, d, rx, ry, rw, rh, prog); break;
      case 'paper_double_8':      drawPaperDouble8(ctx, d, rx, ry, rw, rh, prog); break;
      case 'halving_tilted':      drawHalvingTilted(ctx, d, rx, ry, rw, rh, prog); break;
      case 'paper_fold_pqrs':     drawPaperFoldPQRS(ctx, d, rx, ry, rw, rh, prog); break;
      case 'pqrs_congruence':     drawPqrsCongruence(ctx, d, rx, ry, rw, rh, prog); break;
      case 'rest_pear':           drawRestPear(ctx, d, rx, ry, rw, rh, prog); break;
      case 'sqrt2_zoom_3d':       drawSqrt2Zoom3D(ctx, d, rx, ry, rw, rh, prog); break;
      case 'euclid_balance_3d':   drawEuclidBalance3D(ctx, d, rx, ry, rw, rh, prog); break;
      case 'right_tri_card':      drawRightTriangleCard(ctx, d, rx, ry, rw, rh, prog); break;
      case 'baudhayana_dissect':  drawBaudhayanaDissect(ctx, d, rx, ry, rw, rh, prog); break;
      case 'lotus_lake':          drawLotusLake(ctx, d, rx, ry, rw, rh, prog); break;
      case 'dot_grid_square':     drawDotGridSquare(ctx, d, rx, ry, rw, rh, prog); break;
      case 'rhombus_3d':          drawRhombus3D(ctx, d, rx, ry, rw, rh, prog); break;
      case 'equilateral_3d':      drawEquilateral3D(ctx, d, rx, ry, rw, rh, prog); break;
      case 'triples_tower_3d':    drawTriplesTower3D(ctx, d, rx, ry, rw, rh, prog); break;
      case 'fermat_cubes_3d':     drawFermatCubes3D(ctx, d, rx, ry, rw, rh, prog); break;
      case 'puzzle_3boxes':       drawPuzzle3Boxes(ctx, d, rx, ry, rw, rh, prog); break;
      case 'multi_triangles_3d':  drawMultiTriangles3D(ctx, d, rx, ry, rw, rh, prog); break;
      case 'last_digit_wheel_3d': drawLastDigitWheel3D(ctx, d, rx, ry, rw, rh, prog); break;
      case 'baudhayana_angles_3d': drawBaudhayanaAngles3D(ctx, d, rx, ry, rw, rh, prog); break;
      default:                    drawRightTriangleCard(ctx, d, rx, ry, rw, rh, prog); break;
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
