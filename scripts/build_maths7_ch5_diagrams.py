# Custom Question-Specific 2D/3D Geometry & Paper-Folding Diagram Engine for Class 7 Maths Ch 5
# Strictly uses (rx, ry, rw, rh) and BOARD_LAYOUT.drawDiagramTitle — zero overlap!

DIAGRAM_JS = r"""
  const clamp = BOARD_LAYOUT.clamp;
  const lerp = BOARD_LAYOUT.lerp;
  const easeOut = BOARD_LAYOUT.easeOut;

  function drawLineArrow(ctx, x1, y1, x2, y2, col, lw, headLen) {
    ctx.save();
    ctx.strokeStyle = col; ctx.fillStyle = col; ctx.lineWidth = lw || 2.4; ctx.lineCap = 'round';
    ctx.beginPath(); ctx.moveTo(x1, y1); ctx.lineTo(x2, y2); ctx.stroke();
    const ang = Math.atan2(y2 - y1, x2 - x1), hl = headLen || 9;
    ctx.beginPath();
    ctx.moveTo(x2, y2);
    ctx.lineTo(x2 - hl * Math.cos(ang - 0.42), y2 - hl * Math.sin(ang - 0.42));
    ctx.lineTo(x2 - hl * Math.cos(ang + 0.42), y2 - hl * Math.sin(ang + 0.42));
    ctx.closePath(); ctx.fill();
    ctx.restore();
  }

  function drawDoubleEndLine(ctx, x1, y1, x2, y2, col, lw, lbl, lblPos) {
    ctx.save();
    ctx.strokeStyle = col; ctx.fillStyle = col; ctx.lineWidth = lw || 2.4; ctx.lineCap = 'round';
    ctx.beginPath(); ctx.moveTo(x1, y1); ctx.lineTo(x2, y2); ctx.stroke();
    const ang = Math.atan2(y2 - y1, x2 - x1), hl = 8;
    for (const [px, py, a] of [[x2, y2, ang], [x1, y1, ang + Math.PI]]) {
      ctx.beginPath();
      ctx.moveTo(px, py);
      ctx.lineTo(px - hl * Math.cos(a - 0.42), py - hl * Math.sin(a - 0.42));
      ctx.moveTo(px, py);
      ctx.lineTo(px - hl * Math.cos(a + 0.42), py - hl * Math.sin(a + 0.42));
      ctx.stroke();
    }
    if (lbl) {
      ctx.font = 'italic bold 15px Kalam, cursive';
      ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
      const lx = lblPos === 'start' ? x1 - 14 : (lblPos === 'mid' ? (x1 + x2) / 2 : x2 + 14);
      const ly = lblPos === 'start' ? y1 : (lblPos === 'mid' ? (y1 + y2) / 2 - 14 : y2);
      ctx.fillText(lbl, lx, ly);
    }
    ctx.restore();
  }

  function drawParallelMark(ctx, x1, y1, x2, y2, count, col) {
    ctx.save();
    const mx = (x1 + x2) / 2, my = (y1 + y2) / 2, ang = Math.atan2(y2 - y1, x2 - x1);
    ctx.strokeStyle = col || '#fbbf24'; ctx.lineWidth = 2.2; ctx.lineCap = 'round';
    const n = count || 1;
    for (let i = 0; i < n; i++) {
      const off = (i - (n - 1) / 2) * 7;
      const px = mx + off * Math.cos(ang), py = my + off * Math.sin(ang);
      ctx.beginPath();
      ctx.moveTo(px - 6 * Math.cos(ang - 0.55), py - 6 * Math.sin(ang - 0.55));
      ctx.lineTo(px, py);
      ctx.lineTo(px - 6 * Math.cos(ang + 0.55), py - 6 * Math.sin(ang + 0.55));
      ctx.stroke();
    }
    ctx.restore();
  }

  function drawAngleArc(ctx, cx, cy, r, a0, a1, col, label, labelR) {
    ctx.save();
    ctx.fillStyle = col.replace(')', ', 0.16)').replace('rgb', 'rgba');
    if (col.startsWith('#')) {
      ctx.fillStyle = col + '28';
    }
    ctx.beginPath(); ctx.moveTo(cx, cy); ctx.arc(cx, cy, r, a0, a1); ctx.closePath(); ctx.fill();
    ctx.strokeStyle = col; ctx.lineWidth = 2.2;
    ctx.beginPath(); ctx.arc(cx, cy, r, a0, a1); ctx.stroke();
    if (label) {
      const mid = (a0 + a1) / 2, lr = labelR || (r + 16);
      ctx.fillStyle = col; ctx.font = 'bold 14px Kalam, cursive';
      ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
      ctx.fillText(label, cx + lr * Math.cos(mid), cy + lr * Math.sin(mid));
    }
    ctx.restore();
  }

  function drawRightAngleSq(ctx, cx, cy, ang1, ang2, sz, col) {
    ctx.save();
    const s = sz || 14;
    const p1x = cx + s * Math.cos(ang1), p1y = cy + s * Math.sin(ang1);
    const p2x = cx + s * Math.cos(ang2), p2y = cy + s * Math.sin(ang2);
    const p3x = p1x + s * Math.cos(ang2), p3y = p1y + s * Math.sin(ang2);
    ctx.strokeStyle = col || '#34d399'; ctx.lineWidth = 2;
    ctx.beginPath(); ctx.moveTo(p1x, p1y); ctx.lineTo(p3x, p3y); ctx.lineTo(p2x, p2y); ctx.stroke();
    ctx.restore();
  }

  function drawTransversalBase(ctx, cx, cy, rw, rh, angDeg, isParallel, opts) {
    const o = opts || {};
    const gap = Math.min(rh * 0.25, 110);
    const halfW = Math.min(rw * 0.40, 175);
    const y1 = cy - gap / 2, y2 = cy + gap / 2;
    const tilt = o.tilt || 0;
    drawDoubleEndLine(ctx, cx - halfW, y1 - tilt, cx + halfW, y1 + tilt, '#e2e8f0', 2.4, o.l1 || 'l', 'end');
    drawDoubleEndLine(ctx, cx - halfW, y2 + tilt, cx + halfW, y2 - tilt, '#e2e8f0', 2.4, o.l2 || 'm', 'end');
    if (isParallel) {
      drawParallelMark(ctx, cx - halfW * 0.6, y1, cx + halfW * 0.6, y1, 1, '#38bdf8');
      drawParallelMark(ctx, cx - halfW * 0.6, y2, cx + halfW * 0.6, y2, 1, '#38bdf8');
    }
    const rad = (angDeg || 62) * Math.PI / 180;
    const len = gap * 1.15;
    const dx = len / Math.tan(rad);
    const tx1 = cx + dx, ty1 = y1 - gap * 0.65;
    const tx2 = cx - dx, ty2 = y2 + gap * 0.65;
    drawDoubleEndLine(ctx, tx1, ty1, tx2, ty2, o.tCol || '#fbbf24', 2.4, o.tLbl || 't', 'start');
    // Compute exact intersections on y1 and y2
    const ix1 = cx + (y1 - cy) / (ty1 - ty2) * (tx1 - tx2);
    const ix2 = cx + (y2 - cy) / (ty1 - ty2) * (tx1 - tx2);
    return { y1, y2, ix1, ix2, rad };
  }

  function renderDiagram(ctx, s, rx, ry, rw, rh, t, hookEnd) {
    const type = (s.diag && s.diag.type) || '';
    const cx = rx + rw / 2, cy = ry + rh / 2;
    const dur = Math.max(2, (s.t1 - s.t0) || 10);
    const p = clamp(t / Math.min(dur * 0.65, 10), 0, 1);
    const pulse = 0.5 + 0.5 * Math.sin(t * 3.0);

    switch (type) {
      case 'ch5_p1_s1_paper_creases': {
        const y0 = BOARD_LAYOUT.drawDiagramTitle(ctx, 'Fig. 5.1: Square Paper Creases & Plane', rx, ry, rw, '#38bdf8');
        const boxS = Math.min(rw * 0.68, rh - 90);
        const bx = cx - boxS / 2, by = y0 + (rh - (y0 - ry) - boxS) / 2;
        ctx.save();
        ctx.fillStyle = '#0f172a'; ctx.strokeStyle = '#94a3b8'; ctx.lineWidth = 2;
        ctx.fillRect(bx, by, boxS, boxS); ctx.strokeRect(bx, by, boxS, boxS);
        const creases = [
          [bx, by + boxS * 0.25, bx + boxS, by + boxS * 0.72, '#38bdf8'],
          [bx + boxS * 0.2, by, bx + boxS * 0.85, by + boxS, '#fbbf24'],
          [bx, by + boxS * 0.8, bx + boxS, by + boxS * 0.15, '#4ade80'],
          [bx + boxS * 0.1, by + boxS, bx + boxS * 0.9, by, '#f472b6']
        ];
        creases.forEach(([x1, y1, x2, y2, col], i) => {
          const cp = clamp(p * 4 - i * 0.6, 0, 1);
          if (cp <= 0) return;
          ctx.strokeStyle = col; ctx.lineWidth = 2.2; ctx.setLineDash([7, 5]);
          ctx.beginPath(); ctx.moveTo(x1, y1); ctx.lineTo(lerp(x1, x2, cp), lerp(y1, y2, cp)); ctx.stroke();
        });
        ctx.setLineDash([]);
        ctx.fillStyle = '#fbbf24';
        ctx.beginPath(); ctx.arc(cx - boxS * 0.05, by + boxS * 0.44, 5 + pulse * 2, 0, Math.PI * 2); ctx.fill();
        ctx.font = 'bold 13px Inter, sans-serif'; ctx.fillStyle = '#cbd5e1'; ctx.textAlign = 'center';
        ctx.fillText('Creases extend beyond the paper!', cx, by + boxS + 20);
        ctx.restore();
        break;
      }

      case 'ch5_p1_s2_fig52_angles': {
        const y0 = BOARD_LAYOUT.drawDiagramTitle(ctx, 'Fig. 5.2: Intersecting Lines l & m (120° / 60°)', rx, ry, rw, '#fbbf24');
        const arm = Math.min(rw * 0.40, 175);
        drawDoubleEndLine(ctx, cx - arm, cy, cx + arm, cy, '#e2e8f0', 2.8, 'l', 'end');
        const rad = 52 * Math.PI / 180;
        drawDoubleEndLine(ctx, cx - arm * 0.75 * Math.cos(rad), cy + arm * 0.75 * Math.sin(rad),
                               cx + arm * 0.75 * Math.cos(rad), cy - arm * 0.75 * Math.sin(rad), '#38bdf8', 2.8, 'm', 'end');
        drawAngleArc(ctx, cx, cy, 46, -Math.PI, -rad, '#fb7185', 'a = 120°', 70);
        if (p > 0.2) drawAngleArc(ctx, cx, cy, 40, -rad, 0, '#4ade80', 'b = 60°', 64);
        if (p > 0.45) drawAngleArc(ctx, cx, cy, 46, 0, Math.PI - rad, '#fb7185', 'c = 120°', 70);
        if (p > 0.7) drawAngleArc(ctx, cx, cy, 40, Math.PI - rad, Math.PI, '#4ade80', 'd = 60°', 64);
        ctx.fillStyle = '#fbbf24'; ctx.beginPath(); ctx.arc(cx, cy, 4.5, 0, Math.PI * 2); ctx.fill();
        break;
      }

      case 'ch5_p1_s3_voa_proof': {
        const y0 = BOARD_LAYOUT.drawDiagramTitle(ctx, 'Vertically Opposite Angles Proof (∠a=∠c, ∠b=∠d)', rx, ry, rw, '#34d399');
        const arm = Math.min(rw * 0.38, 165);
        const rad = 55 * Math.PI / 180;
        drawDoubleEndLine(ctx, cx - arm, cy - 10, cx + arm, cy - 10, '#e2e8f0', 2.6, 'l', 'end');
        drawDoubleEndLine(ctx, cx - arm * 0.7 * Math.cos(rad), cy - 10 + arm * 0.7 * Math.sin(rad),
                               cx + arm * 0.7 * Math.cos(rad), cy - 10 - arm * 0.7 * Math.sin(rad), '#e2e8f0', 2.6, 'm', 'end');
        drawAngleArc(ctx, cx, cy - 10, 44, -Math.PI, -rad, '#fbbf24', 'a', 58);
        drawAngleArc(ctx, cx, cy - 10, 38, -rad, 0, '#38bdf8', 'b', 54);
        drawAngleArc(ctx, cx, cy - 10, 44, 0, Math.PI - rad, '#fbbf24', 'c', 58);
        drawAngleArc(ctx, cx, cy - 10, 38, Math.PI - rad, Math.PI, '#38bdf8', 'd', 54);
        ctx.font = 'bold 14px Kalam, cursive'; ctx.fillStyle = '#4ade80'; ctx.textAlign = 'center';
        ctx.fillText('∠a + ∠b = 180° = ∠a + ∠d  =>  ∠b = ∠d!', cx, ry + rh - 34);
        break;
      }

      case 'ch5_p1_s4_fig53_table': {
        const y0 = BOARD_LAYOUT.drawDiagramTitle(ctx, 'Fig. 5.3: Linear Pairs & VOA', rx, ry, rw, '#fbbf24');
        const arm = Math.min(rw * 0.35, 145), rad = 65 * Math.PI / 180;
        drawDoubleEndLine(ctx, cx - arm * 0.9, cy + 30, cx + arm * 0.9, cy - 30, '#38bdf8', 2.5, 'l', 'end');
        drawDoubleEndLine(ctx, cx - arm * 0.5, cy - 85, cx + arm * 0.5, cy + 85, '#f472b6', 2.5, 'm', 'end');
        ctx.font = 'bold 15px Kalam, cursive'; ctx.fillStyle = '#fbbf24'; ctx.textAlign = 'center';
        ctx.fillText('a', cx - 34, cy - 16); ctx.fillText('b', cx + 8, cy - 36);
        ctx.fillText('c', cx + 34, cy + 16); ctx.fillText('d', cx - 8, cy + 36);
        ctx.font = 'bold 13px Inter, sans-serif'; ctx.fillStyle = '#4ade80';
        ctx.fillText('4 Linear Pairs  |  2 VOA Pairs', cx, ry + rh - 30);
        break;
      }

      case 'ch5_p1_s5_perpendicular_90': {
        const y0 = BOARD_LAYOUT.drawDiagramTitle(ctx, 'Fig. 5.4: Perpendicular Lines (All 4 = 90°)', rx, ry, rw, '#34d399');
        const arm = Math.min(rw * 0.38, 160);
        drawDoubleEndLine(ctx, cx - arm, cy, cx + arm, cy, '#38bdf8', 2.8, 'm', 'end');
        drawDoubleEndLine(ctx, cx, cy - arm * 0.85, cx, cy + arm * 0.85, '#fbbf24', 2.8, 'l', 'start');
        drawRightAngleSq(ctx, cx, cy, 0, -Math.PI / 2, 18, '#4ade80');
        drawRightAngleSq(ctx, cx, cy, -Math.PI / 2, Math.PI, 18, '#4ade80');
        drawRightAngleSq(ctx, cx, cy, Math.PI, Math.PI / 2, 18, '#4ade80');
        drawRightAngleSq(ctx, cx, cy, Math.PI / 2, 0, 18, '#4ade80');
        ctx.font = 'bold 16px Kalam, cursive'; ctx.fillStyle = '#4ade80'; ctx.textAlign = 'center';
        ctx.fillText('90° + 90° + 90° + 90° = 360°  (l ⊥ m)', cx, ry + rh - 28);
        break;
      }

      case 'ch5_p1_s6_fig55_segments': {
        const y0 = BOARD_LAYOUT.drawDiagramTitle(ctx, 'Fig. 5.5: All 5 Segment Pairs Analyzed', rx, ry, rw, '#38bdf8');
        const topY = y0 + 25, hAvail = rh - (y0 - ry) - 40;
        // 1. ST & UV (top left)
        const xL = rx + rw * 0.25, xR = rx + rw * 0.72;
        ctx.save();
        ctx.strokeStyle = '#4ade80'; ctx.lineWidth = 2.5;
        ctx.beginPath(); ctx.moveTo(rx + 30, topY + 36); ctx.lineTo(rx + 150, topY + 12); ctx.stroke();
        ctx.beginPath(); ctx.moveTo(rx + 36, topY + 52); ctx.lineTo(rx + 156, topY + 28); ctx.stroke();
        ctx.setLineDash([4, 4]); ctx.strokeStyle = 'rgba(74,222,128,0.55)';
        ctx.beginPath(); ctx.moveTo(rx + 150, topY + 12); ctx.lineTo(rx + 195, topY + 3); ctx.stroke();
        ctx.beginPath(); ctx.moveTo(rx + 156, topY + 28); ctx.lineTo(rx + 201, topY + 19); ctx.stroke();
        ctx.setLineDash([]);
        ctx.font = 'bold 12px Inter, sans-serif'; ctx.fillStyle = '#4ade80'; ctx.textAlign = 'center';
        ctx.fillText('ST || UV (Never Meet)', rx + 110, topY + 72);

        // 2. OP & QR (top right - converging!)
        ctx.strokeStyle = '#fb7185'; ctx.lineWidth = 2.5;
        ctx.beginPath(); ctx.moveTo(xR - 55, topY + 10); ctx.lineTo(xR + 30, topY + 46); ctx.stroke();
        ctx.beginPath(); ctx.moveTo(xR - 75, topY + 26); ctx.lineTo(xR + 40, topY + 60); ctx.stroke();
        ctx.setLineDash([4, 4]);
        ctx.beginPath(); ctx.moveTo(xR + 30, topY + 46); ctx.lineTo(xR + 82, topY + 68); ctx.stroke();
        ctx.beginPath(); ctx.moveTo(xR + 40, topY + 60); ctx.lineTo(xR + 82, topY + 68); ctx.stroke();
        ctx.setLineDash([]);
        ctx.fillStyle = '#fb7185'; ctx.beginPath(); ctx.arc(xR + 82, topY + 68, 4.5, 0, Math.PI * 2); ctx.fill();
        ctx.fillText('OP & QR Meet if Extended!', xR + 5, topY + 86);

        // 3. AB & CD at X (middle)
        const my = topY + hAvail * 0.45;
        ctx.strokeStyle = '#38bdf8';
        ctx.beginPath(); ctx.moveTo(cx - 70, my + 24); ctx.lineTo(cx + 25, my - 30); ctx.stroke();
        ctx.beginPath(); ctx.moveTo(cx - 50, my - 24); ctx.lineTo(cx + 20, my + 12); ctx.stroke();
        ctx.fillStyle = '#fbbf24'; ctx.fillText('AB & CD intersect at X', cx - 20, my + 42);

        // 4. FG & FH (115.3°) bottom left + 5. IJ & LM at Y bottom right
        const by = topY + hAvail * 0.80;
        ctx.strokeStyle = '#fbbf24';
        ctx.beginPath(); ctx.moveTo(rx + 55, by + 30); ctx.lineTo(rx + 68, by - 12); ctx.lineTo(rx + 125, by - 20); ctx.stroke();
        ctx.fillStyle = '#fbbf24'; ctx.fillText('F: 115.3° (Endpoint)', rx + 85, by + 48);

        ctx.strokeStyle = '#c084fc';
        ctx.beginPath(); ctx.moveTo(xR - 50, by + 30); ctx.lineTo(xR + 45, by - 22); ctx.stroke();
        ctx.beginPath(); ctx.moveTo(xR - 25, by - 25); ctx.lineTo(xR + 25, by + 26); ctx.stroke();
        ctx.fillStyle = '#c084fc'; ctx.fillText('IJ & LM intersect at Y', xR, by + 48);
        ctx.restore();
        break;
      }

      case 'ch5_p1_s7_reallife_and_fig56': {
        const y0 = BOARD_LAYOUT.drawDiagramTitle(ctx, 'Animated Real-Life Parallels & Fig. 5.6 Dot Grid', rx, ry, rw, '#34d399');
        // Animated Railway Track on top + Fig 5.6 Dot grid below
        const trackY = y0 + 26, tw = rw * 0.84, tx = cx - tw / 2;
        ctx.save();
        ctx.strokeStyle = '#94a3b8'; ctx.lineWidth = 4;
        ctx.beginPath(); ctx.moveTo(tx, trackY); ctx.lineTo(tx + tw, trackY); ctx.stroke();
        ctx.beginPath(); ctx.moveTo(tx, trackY + 34); ctx.lineTo(tx + tw, trackY + 34); ctx.stroke();
        const shift = (t * 24) % 36;
        ctx.strokeStyle = '#d97706'; ctx.lineWidth = 6;
        for (let sx = tx + shift; sx < tx + tw - 8; sx += 36) {
          ctx.beginPath(); ctx.moveTo(sx, trackY - 5); ctx.lineTo(sx, trackY + 39); ctx.stroke();
        }
        ctx.font = 'bold 12px Inter, sans-serif'; ctx.fillStyle = '#fbbf24'; ctx.textAlign = 'center';
        ctx.fillText('Railway Rails (||) & Sleepers (||)', cx, trackY + 54);

        // Fig 5.6 Dot Grid
        const gx = cx - 150, gy = trackY + 78, spX = 25, spY = 24;
        ctx.fillStyle = '#475569';
        for (let r = 0; r < 6; r++) for (let c = 0; c < 13; c++) {
          ctx.beginPath(); ctx.arc(gx + c * spX, gy + r * spY, 2.6, 0, Math.PI * 2); ctx.fill();
        }
        const pairs = [
          [gx + spX, gy, gx + spX, gy + 2*spY, '#38bdf8', 'a'],
          [gx + 5*spX, gy + 3*spY, gx + 5*spX, gy + 5*spY, '#38bdf8', 'i'],
          [gx + 7*spX, gy + 3*spY, gx + 7*spX, gy + 5*spY, '#38bdf8', 'h'],
          [gx + 2*spX, gy + 2*spY, gx + 8*spX, gy + 2*spY, '#4ade80', 'c'],
          [gx + 7*spX, gy + 3*spY, gx + 12*spX, gy + 3*spY, '#4ade80', 'g'],
          [gx + 3*spX, gy + spY, gx + 5*spX, gy + 3*spY, '#fbbf24', 'd'],
          [gx + 9*spX, gy + 3*spY, gx + 11*spX, gy + 5*spY, '#fbbf24', 'f'],
          [gx + spX, gy + 5*spY, gx + 4*spX, gy + 2*spY, '#f472b6', 'b'],
          [gx + 6*spX, gy + 3*spY, gx + 8*spX, gy + spY, '#f472b6', 'e']
        ];
        pairs.forEach(([x1, y1, x2, y2, col, lbl]) => {
          ctx.strokeStyle = col; ctx.lineWidth = 2.6;
          ctx.beginPath(); ctx.moveTo(x1, y1); ctx.lineTo(x2, y2); ctx.stroke();
          ctx.fillStyle = col; ctx.font = 'bold 12px Kalam, cursive';
          ctx.fillText(lbl, (x1 + x2)/2 - 8, (y1 + y2)/2 - 6);
        });
        ctx.restore();
        break;
      }

      case 'ch5_p2_s1_live_paper_fold_57': {
        const y0 = BOARD_LAYOUT.drawDiagramTitle(ctx, 'Fig. 5.7: Live Folding Animation (2ⁿ + 1 Lines)', rx, ry, rw, '#a855f7');
        // Animate 3 stages of folding!
        const stage = Math.floor((t * 0.45) % 4); // 0,1,2,3
        const nFolds = [0, 1, 2, 3][stage];
        const sq = Math.min(rw * 0.56, 220), sx = cx - sq / 2, sy = y0 + 28;
        const foldRatio = 0.5 + 0.5 * Math.sin(t * 2.5);
        ctx.save();
        ctx.fillStyle = '#1e293b'; ctx.strokeStyle = '#f8fafc'; ctx.lineWidth = 2.5;
        ctx.fillRect(sx, sy, sq, sq); ctx.strokeRect(sx, sy, sq, sq);
        // Top & bottom parallel edges
        drawParallelMark(ctx, sx, sy, sx + sq, sy, 1, '#38bdf8');
        drawParallelMark(ctx, sx, sy + sq, sx + sq, sy + sq, 1, '#38bdf8');
        // Draw creases based on nFolds
        const numCreases = Math.pow(2, nFolds) - 1;
        for (let k = 1; k <= numCreases; k++) {
          const cyLine = sy + (k / (numCreases + 1)) * sq;
          ctx.strokeStyle = '#fbbf24'; ctx.lineWidth = 2; ctx.setLineDash([6, 4]);
          ctx.beginPath(); ctx.moveTo(sx, cyLine); ctx.lineTo(sx + sq, cyLine); ctx.stroke();
          drawParallelMark(ctx, sx, cyLine, sx + sq, cyLine, 1, '#fbbf24');
        }
        ctx.setLineDash([]);
        // Animated folding flap overlay
        if (nFolds > 0) {
          const flapH = (sq / Math.pow(2, nFolds)) * foldRatio;
          ctx.fillStyle = 'rgba(168, 85, 247, 0.25)';
          ctx.fillRect(sx, sy, sq, flapH);
        }
        const totalParallel = Math.pow(2, nFolds) + 1;
        ctx.font = 'bold 16px Kalam, cursive'; ctx.fillStyle = '#4ade80'; ctx.textAlign = 'center';
        ctx.fillText(`Folds (n) = ${nFolds}  =>  Parallel Lines = 2^${nFolds} + 1 = ${totalParallel}`, cx, sy + sq + 36);
        ctx.restore();
        break;
      }

      case 'ch5_p2_s2_live_triangle_fold_58': {
        const y0 = BOARD_LAYOUT.drawDiagramTitle(ctx, 'Fig. 5.8: Live Corner Triangle Fold Motion', rx, ry, rw, '#38bdf8');
        const sq = Math.min(rw * 0.56, 220), sx = cx - sq / 2, sy = y0 + 26;
        const anim = clamp((Math.sin(t * 1.4) + 1) / 2, 0.2, 1.0);
        ctx.save();
        ctx.fillStyle = '#0f172a'; ctx.strokeStyle = '#f8fafc'; ctx.lineWidth = 2.2;
        ctx.fillRect(sx, sy, sq, sq); ctx.strokeRect(sx, sy, sq, sq);
        // 3 vertical creases (quarter marks)
        ctx.strokeStyle = '#64748b'; ctx.setLineDash([5, 4]);
        for (let q = 1; q <= 3; q++) {
          ctx.beginPath(); ctx.moveTo(sx + q * sq / 4, sy); ctx.lineTo(sx + q * sq / 4, sy + sq); ctx.stroke();
        }
        ctx.setLineDash([]);
        // Top-right corner triangle (a, b, c) folding inward
        const leg = (sq / 4) * anim;
        ctx.fillStyle = 'rgba(56, 189, 248, 0.40)'; ctx.strokeStyle = '#38bdf8'; ctx.lineWidth = 2.4;
        ctx.beginPath();
        ctx.moveTo(sx + sq - sq/4, sy); ctx.lineTo(sx + sq - sq/4, sy + leg); ctx.lineTo(sx + sq, sy + leg);
        ctx.closePath(); ctx.fill(); ctx.stroke();
        // Bottom-left corner triangle (p, q, r)
        ctx.fillStyle = 'rgba(74, 222, 128, 0.40)'; ctx.strokeStyle = '#4ade80';
        ctx.beginPath();
        ctx.moveTo(sx, sy + sq - leg); ctx.lineTo(sx + sq/4, sy + sq - leg); ctx.lineTo(sx + sq/4, sy + sq);
        ctx.closePath(); ctx.fill(); ctx.stroke();
        ctx.font = 'bold 14px Kalam, cursive'; ctx.fillStyle = '#fbbf24'; ctx.textAlign = 'center';
        ctx.fillText('a || p   |   b || q   |   c || r', cx, sy + sq + 34);
        ctx.restore();
        break;
      }

      case 'ch5_p2_s3_notations_59': {
        const y0 = BOARD_LAYOUT.drawDiagramTitle(ctx, 'Fig. 5.9: Standard Parallel & 90° Notations', rx, ry, rw, '#fbbf24');
        ctx.save();
        // 1. Single arrow parallel set
        const yA = y0 + 48;
        drawDoubleEndLine(ctx, cx - 150, yA, cx + 150, yA, '#38bdf8', 2.8);
        drawDoubleEndLine(ctx, cx - 150, yA + 34, cx + 150, yA + 34, '#38bdf8', 2.8);
        drawParallelMark(ctx, cx - 150, yA, cx + 150, yA, 1, '#fbbf24');
        drawParallelMark(ctx, cx - 150, yA + 34, cx + 150, yA + 34, 1, '#fbbf24');
        ctx.font = 'bold 13px Inter, sans-serif'; ctx.fillStyle = '#38bdf8'; ctx.textAlign = 'center';
        ctx.fillText('Set 1 Parallel: Matching Single Arrow (>)', cx, yA + 58);

        // 2. Double arrow crossing parallel set
        const yB = yA + 100;
        drawDoubleEndLine(ctx, cx - 140, yB, cx + 140, yB, '#f472b6', 2.6);
        drawDoubleEndLine(ctx, cx - 140, yB + 32, cx + 140, yB + 32, '#f472b6', 2.6);
        drawParallelMark(ctx, cx - 140, yB, cx + 140, yB, 2, '#f472b6');
        drawParallelMark(ctx, cx - 140, yB + 32, cx + 140, yB + 32, 2, '#f472b6');
        ctx.fillStyle = '#f472b6';
        ctx.fillText('Set 2 Parallel: Matching Double Arrow (>>)', cx, yB + 54);

        // 3. 90° Square symbol
        const yC = yB + 95;
        ctx.strokeStyle = '#4ade80'; ctx.lineWidth = 3;
        ctx.beginPath(); ctx.moveTo(cx - 50, yC); ctx.lineTo(cx - 50, yC + 65); ctx.lineTo(cx + 60, yC + 65); ctx.stroke();
        drawRightAngleSq(ctx, cx - 50, yC + 65, 0, -Math.PI / 2, 22, '#4ade80');
        ctx.font = 'bold 15px Kalam, cursive'; ctx.fillStyle = '#4ade80'; ctx.textAlign = 'left';
        ctx.fillText('90° Perpendicular Square', cx - 18, yC + 35);
        ctx.restore();
        break;
      }

      case 'ch5_p2_s4_dot_perp_510':
      case 'ch5_p2_s6_dot_parallels_q3':
      case 'ch5_p2_s7_dot_parallels_512':
      case 'ch5_p2_s8_which_parallel_513': {
        const titles = {
          ch5_p2_s4_dot_perp_510: 'Fig. 5.10: Perpendiculars on Dot Paper',
          ch5_p2_s6_dot_parallels_q3: 'Q3: Varying Length Parallels on Dots',
          ch5_p2_s7_dot_parallels_512: 'Fig. 5.12: Slanted Parallels (a-h)',
          ch5_p2_s8_which_parallel_513: 'Fig. 5.13: Line c is Parallel to Line a'
        };
        const y0 = BOARD_LAYOUT.drawDiagramTitle(ctx, titles[type], rx, ry, rw, '#38bdf8');
        const gx = cx - 120, gy = y0 + 36, sp = 40;
        ctx.save();
        ctx.fillStyle = '#64748b';
        for (let r = 0; r < 6; r++) for (let c = 0; c < 7; c++) {
          ctx.beginPath(); ctx.arc(gx + c * sp, gy + r * sp, 3.2, 0, Math.PI * 2); ctx.fill();
        }
        if (type === 'ch5_p2_s4_dot_perp_510') {
          ctx.strokeStyle = '#94a3b8'; ctx.lineWidth = 3;
          ctx.beginPath(); ctx.moveTo(gx, gy); ctx.lineTo(gx + 2*sp, gy); ctx.stroke();
          ctx.beginPath(); ctx.moveTo(gx, gy + 3*sp); ctx.lineTo(gx + 2*sp, gy + sp); ctx.stroke();
          ctx.beginPath(); ctx.moveTo(gx + 3*sp, gy + sp); ctx.lineTo(gx + 3*sp, gy + 3*sp); ctx.stroke();
          ctx.strokeStyle = '#ef4444'; ctx.lineWidth = 3;
          ctx.beginPath(); ctx.moveTo(gx + sp, gy); ctx.lineTo(gx + sp, gy + sp); ctx.stroke();
          ctx.beginPath(); ctx.moveTo(gx + sp, gy + 2*sp); ctx.lineTo(gx + 2*sp, gy + 3*sp); ctx.stroke();
          ctx.beginPath(); ctx.moveTo(gx + 3*sp, gy + 2*sp); ctx.lineTo(gx + 5*sp, gy + 2*sp); ctx.stroke();
        } else if (type === 'ch5_p2_s8_which_parallel_513') {
          ctx.strokeStyle = '#94a3b8'; ctx.lineWidth = 3;
          ctx.beginPath(); ctx.moveTo(gx + sp, gy + 2*sp); ctx.lineTo(gx + 3*sp, gy + 4*sp); ctx.stroke();
          ctx.strokeStyle = '#fb7185';
          ctx.beginPath(); ctx.moveTo(gx + 2*sp, gy + sp); ctx.lineTo(gx + 5*sp, gy + 2.5*sp); ctx.stroke();
          ctx.strokeStyle = '#4ade80'; ctx.lineWidth = 3.5;
          ctx.beginPath(); ctx.moveTo(gx + 2*sp, gy + sp); ctx.lineTo(gx + 4*sp, gy + 3*sp); ctx.stroke();
          drawParallelMark(ctx, gx + sp, gy + 2*sp, gx + 3*sp, gy + 4*sp, 1, '#4ade80');
          drawParallelMark(ctx, gx + 2*sp, gy + sp, gx + 4*sp, gy + 3*sp, 1, '#4ade80');
        } else {
          ctx.strokeStyle = '#fbbf24'; ctx.lineWidth = 3;
          ctx.beginPath(); ctx.moveTo(gx, gy); ctx.lineTo(gx + 4*sp, gy); ctx.stroke();
          ctx.beginPath(); ctx.moveTo(gx + sp, gy + sp); ctx.lineTo(gx + 3*sp, gy + sp); ctx.stroke();
          ctx.strokeStyle = '#4ade80';
          ctx.beginPath(); ctx.moveTo(gx, gy + 3*sp); ctx.lineTo(gx + 2*sp, gy + 5*sp); ctx.stroke();
          ctx.beginPath(); ctx.moveTo(gx + 2*sp, gy + 3*sp); ctx.lineTo(gx + 4*sp, gy + 5*sp); ctx.stroke();
        }
        ctx.restore();
        break;
      }

      case 'ch5_p2_s5_grid_shapes_511': {
        const y0 = BOARD_LAYOUT.drawDiagramTitle(ctx, 'Fig. 5.11: Grid Shapes Marked with Arrows & 90°', rx, ry, rw, '#fbbf24');
        const gx = cx - 140, gy = y0 + 28, sp = 28;
        ctx.save();
        ctx.strokeStyle = 'rgba(148,163,184,0.22)'; ctx.lineWidth = 1;
        for (let r = 0; r <= 9; r++) { ctx.beginPath(); ctx.moveTo(gx, gy + r*sp); ctx.lineTo(gx + 10*sp, gy + r*sp); ctx.stroke(); }
        for (let c = 0; c <= 10; c++) { ctx.beginPath(); ctx.moveTo(gx + c*sp, gy); ctx.lineTo(gx + c*sp, gy + 9*sp); ctx.stroke(); }
        // Draw parallelogram & L-shape with clear arrows and 90°
        ctx.fillStyle = 'rgba(251, 113, 133, 0.35)'; ctx.strokeStyle = '#fb7185'; ctx.lineWidth = 2.4;
        ctx.beginPath();
        ctx.moveTo(gx + 4*sp, gy + 2*sp); ctx.lineTo(gx + 8*sp, gy + 2*sp);
        ctx.lineTo(gx + 6*sp, gy + 4*sp); ctx.lineTo(gx + 2*sp, gy + 4*sp); ctx.closePath();
        ctx.fill(); ctx.stroke();
        drawParallelMark(ctx, gx + 4*sp, gy + 2*sp, gx + 8*sp, gy + 2*sp, 2, '#fbbf24');
        drawParallelMark(ctx, gx + 2*sp, gy + 4*sp, gx + 6*sp, gy + 4*sp, 2, '#fbbf24');
        ctx.fillStyle = 'rgba(56, 189, 248, 0.30)'; ctx.strokeStyle = '#38bdf8';
        ctx.beginPath();
        ctx.moveTo(gx + 2*sp, gy + 6*sp); ctx.lineTo(gx + 7*sp, gy + 6*sp);
        ctx.lineTo(gx + 7*sp, gy + 8*sp); ctx.lineTo(gx + 2*sp, gy + 8*sp); ctx.closePath();
        ctx.fill(); ctx.stroke();
        drawRightAngleSq(ctx, gx + 2*sp, gy + 8*sp, 0, -Math.PI/2, 10, '#4ade80');
        drawRightAngleSq(ctx, gx + 7*sp, gy + 8*sp, Math.PI, -Math.PI/2, 10, '#4ade80');
        ctx.restore();
        break;
      }

      case 'ch5_p3_s1_transversal_8_angles': {
        const y0 = BOARD_LAYOUT.drawDiagramTitle(ctx, 'Fig. 5.14: Transversal t Forming 8 Angles', rx, ry, rw, '#fbbf24');
        const g = drawTransversalBase(ctx, cx, cy + 10, rw, rh, 68, false, { tilt: 12 });
        ctx.font = 'bold 14px Kalam, cursive'; ctx.fillStyle = '#38bdf8'; ctx.textAlign = 'center';
        ctx.fillText('1', g.ix1 - 22, g.y1 - 18); ctx.fillText('2', g.ix1 + 20, g.y1 - 16);
        ctx.fillText('4', g.ix1 - 24, g.y1 + 16); ctx.fillText('3', g.ix1 + 18, g.y1 + 18);
        ctx.fillStyle = '#4ade80';
        ctx.fillText('5', g.ix2 - 22, g.y2 - 16); ctx.fillText('6', g.ix2 + 20, g.y2 - 18);
        ctx.fillText('8', g.ix2 - 24, g.y2 + 18); ctx.fillText('7', g.ix2 + 18, g.y2 + 16);
        break;
      }

      case 'ch5_p3_s2_corresponding_f_shape': {
        const y0 = BOARD_LAYOUT.drawDiagramTitle(ctx, 'Activity 3: Corresponding F-Shape (60° & 120°)', rx, ry, rw, '#38bdf8');
        const g = drawTransversalBase(ctx, cx, cy + 10, rw, rh, 60, true);
        drawAngleArc(ctx, g.ix1, g.y1, 32, -g.rad, 0, '#4ade80', 'a = 60°', 52);
        drawAngleArc(ctx, g.ix2, g.y2, 32, -g.rad, 0, '#4ade80', 'b = 60°', 52);
        drawAngleArc(ctx, g.ix1, g.y1, 28, -Math.PI, -g.rad, '#fb7185', '120°', 46);
        break;
      }

      case 'ch5_p3_s3_tracing_paper_519_520': {
        const y0 = BOARD_LAYOUT.drawDiagramTitle(ctx, 'Activity 4: Tracing Paper Slide (∠a → ∠b)', rx, ry, rw, '#a855f7');
        const g = drawTransversalBase(ctx, cx, cy + 10, rw, rh, 64, true);
        const slideP = easeOut(clamp((t * 0.45) % 1.4, 0, 1));
        const traceX = lerp(g.ix1, g.ix2, slideP), traceY = lerp(g.y1, g.y2, slideP);
        drawAngleArc(ctx, g.ix1, g.y1, 32, -g.rad, 0, '#38bdf8', 'a', 48);
        drawAngleArc(ctx, g.ix2, g.y2, 32, -g.rad, 0, '#38bdf8', 'b', 48);
        // Translucent sliding tracing sheet
        ctx.save();
        ctx.fillStyle = 'rgba(168, 85, 247, 0.22)'; ctx.strokeStyle = '#c084fc'; ctx.lineWidth = 2;
        ctx.fillRect(traceX - 36, traceY - 46, 86, 62); ctx.strokeRect(traceX - 36, traceY - 46, 86, 62);
        ctx.restore();
        break;
      }

      case 'ch5_p3_s4_set_square_slide':
      case 'ch5_p3_s5_point_a_parallel_fold': {
        const title = type === 'ch5_p3_s4_set_square_slide' ? 'Fig. 5.21: Sliding Set Square Along Ruler' : 'Fig. 5.23-5.24: Parallel Line Through Point A';
        const y0 = BOARD_LAYOUT.drawDiagramTitle(ctx, title, rx, ry, rw, '#fbbf24');
        const slide = 0.5 + 0.5 * Math.sin(t * 1.6);
        const ryLine = y0 + 50;
        ctx.save();
        // Fixed ruler vertically on left
        ctx.fillStyle = '#b45309'; ctx.strokeStyle = '#fde047'; ctx.lineWidth = 2;
        ctx.fillRect(rx + 42, ryLine, 26, rh - 100); ctx.strokeRect(rx + 42, ryLine, 26, rh - 100);
        // Line l
        const ly1 = ryLine + 170;
        drawDoubleEndLine(ctx, rx + 68, ly1, rx + rw - 35, ly1, '#38bdf8', 2.6, 'l', 'end');
        // Point A above
        const ly2 = ryLine + 56;
        ctx.fillStyle = '#4ade80'; ctx.beginPath(); ctx.arc(cx + 30, ly2, 5, 0, Math.PI * 2); ctx.fill();
        ctx.font = 'bold 14px Kalam, cursive'; ctx.fillText('A', cx + 30, ly2 - 14);
        if (slide > 0.65) {
          drawDoubleEndLine(ctx, rx + 68, ly2, rx + rw - 35, ly2, '#4ade80', 2.6, 'm', 'end');
        }
        // Sliding green set square
        const sqY = lerp(ly1, ly2, slide);
        ctx.fillStyle = 'rgba(16, 185, 129, 0.30)'; ctx.strokeStyle = '#34d399'; ctx.lineWidth = 2.5;
        ctx.beginPath();
        ctx.moveTo(rx + 68, sqY); ctx.lineTo(rx + 230, sqY); ctx.lineTo(rx + 68, sqY + 110); ctx.closePath();
        ctx.fill(); ctx.stroke();
        ctx.restore();
        break;
      }

      case 'ch5_p4_s1_alternate_proof_525': {
        const y0 = BOARD_LAYOUT.drawDiagramTitle(ctx, 'Fig. 5.25: Z-Shape Alternate Angles (∠f = ∠d)', rx, ry, rw, '#fbbf24');
        const g = drawTransversalBase(ctx, cx, cy + 10, rw, rh, 62, true);
        drawAngleArc(ctx, g.ix1, g.y1, 30, -g.rad, 0, '#38bdf8', 'b', 44);
        drawAngleArc(ctx, g.ix1, g.y1, 30, Math.PI - g.rad, Math.PI, '#4ade80', 'd', 44);
        drawAngleArc(ctx, g.ix2, g.y2, 30, -g.rad, 0, '#4ade80', 'f', 44);
        // Glowing Z highlight
        ctx.save();
        ctx.strokeStyle = 'rgba(251, 191, 36, 0.55)'; ctx.lineWidth = 5;
        ctx.beginPath(); ctx.moveTo(g.ix1 - 100, g.y1); ctx.lineTo(g.ix1, g.y1); ctx.lineTo(g.ix2, g.y2); ctx.lineTo(g.ix2 + 100, g.y2); ctx.stroke();
        ctx.restore();
        break;
      }

      case 'ch5_p4_s2_example1_526': {
        const y0 = BOARD_LAYOUT.drawDiagramTitle(ctx, 'Fig. 5.26: ∠6 = 135° -> All 8 Angles', rx, ry, rw, '#38bdf8');
        const g = drawTransversalBase(ctx, cx, cy + 10, rw, rh, 55, true);
        drawAngleArc(ctx, g.ix2, g.y2, 32, -Math.PI, -g.rad, '#fb7185', '135°', 52);
        drawAngleArc(ctx, g.ix1, g.y1, 32, -Math.PI, -g.rad, '#fb7185', '2=135°', 56);
        drawAngleArc(ctx, g.ix2, g.y2, 26, -g.rad, 0, '#4ade80', '7=45°', 48);
        break;
      }

      case 'ch5_p4_s3_example2_527': {
        const y0 = BOARD_LAYOUT.drawDiagramTitle(ctx, 'Fig. 5.27: 60° ≠ 70° (NOT Parallel!)', rx, ry, rw, '#fb7185');
        const g = drawTransversalBase(ctx, cx, cy + 10, rw, rh, 65, false, { tilt: 14 });
        drawAngleArc(ctx, g.ix1, g.y1, 30, -Math.PI, -g.rad, '#fb7185', 'a=120°', 54);
        drawAngleArc(ctx, g.ix1, g.y1, 28, -g.rad, 0, '#fbbf24', 'b=60°', 50);
        drawAngleArc(ctx, g.ix2, g.y2, 28, -g.rad, 0, '#38bdf8', 'f=70°', 50);
        break;
      }

      case 'ch5_p4_s4_example3_cointerior_528': {
        const y0 = BOARD_LAYOUT.drawDiagramTitle(ctx, 'Fig. 5.28: C-Shape Co-Interior (50° + 130° = 180°)', rx, ry, rw, '#4ade80');
        const g = drawTransversalBase(ctx, cx, cy + 10, rw, rh, 125, true);
        drawAngleArc(ctx, g.ix1, g.y1, 30, 0, Math.PI - g.rad, '#38bdf8', '50°', 46);
        drawAngleArc(ctx, g.ix2, g.y2, 34, -Math.PI + (Math.PI - g.rad), 0, '#fbbf24', '6=130°', 54);
        break;
      }

      case 'ch5_p4_s5_example4_529': {
        const y0 = BOARD_LAYOUT.drawDiagramTitle(ctx, 'Fig. 5.29: AB||CD, AD||BC (65°, 60°)', rx, ry, rw, '#34d399');
        const bw = 200, bh = 140, skew = 48;
        const ax = cx - bw / 2 + skew, ay = cy - bh / 2;
        const bx = ax + bw, by = ay;
        const dx = cx - bw / 2, dy = cy + bh / 2;
        const ccx = dx + bw, ccy = dy;
        ctx.save();
        ctx.strokeStyle = '#e2e8f0'; ctx.lineWidth = 2.6;
        ctx.beginPath(); ctx.moveTo(ax, ay); ctx.lineTo(bx, by); ctx.lineTo(ccx, ccy); ctx.lineTo(dx, dy); ctx.closePath(); ctx.stroke();
        ctx.strokeStyle = '#fbbf24'; ctx.lineWidth = 2.2;
        ctx.beginPath(); ctx.moveTo(ax, ay); ctx.lineTo(ccx, ccy); ctx.stroke();
        drawParallelMark(ctx, ax, ay, bx, by, 1, '#38bdf8');
        drawParallelMark(ctx, dx, dy, ccx, ccy, 1, '#38bdf8');
        drawParallelMark(ctx, dx, dy, ax, ay, 2, '#4ade80');
        drawParallelMark(ctx, ccy === dy ? ccx : ccx, ccy, bx, by, 2, '#4ade80');
        ctx.font = 'bold 14px Kalam, cursive'; ctx.fillStyle = '#fbbf24';
        ctx.fillText('A', ax - 14, ay - 8); ctx.fillText('B', bx + 12, by - 8);
        ctx.fillText('D', dx - 14, dy + 12); ctx.fillText('C', ccx + 12, ccy + 12);
        ctx.fillStyle = '#38bdf8'; ctx.fillText('65°', ax + 14, ay + 24);
        ctx.fillStyle = '#4ade80'; ctx.fillText('60°', dx + 26, dy - 16);
        ctx.restore();
        break;
      }

      // PART 5: ALL 10 SUBPARTS OF Q1 (a to j) - EACH UNIQUE!
      case 'ch5_p5_s1_q1a_48':
      case 'ch5_p5_s2_q1b_52':
      case 'ch5_p5_s3_q1c_81':
      case 'ch5_p5_s4_q1d_99':
      case 'ch5_p5_s5_q1e_69':
      case 'ch5_p5_s6_q1f_48':
      case 'ch5_p5_s7_q1g_122':
      case 'ch5_p5_s8_q1h_75':
      case 'ch5_p5_s9_q1i_54':
      case 'ch5_p5_s10_q1j_97': {
        const cfg = {
          ch5_p5_s1_q1a_48: ['Fig. 5.30(a): a = 48°', 50, '48°', 'a° = 48°'],
          ch5_p5_s2_q1b_52: ['Fig. 5.30(b): b = 52°', 128, '52°', 'b° = 52°'],
          ch5_p5_s3_q1c_81: ['Fig. 5.30(c): c = 81°', 81, '81°', 'c° = 81°'],
          ch5_p5_s4_q1d_99: ['Fig. 5.30(d): d = 99°', 90, '99°', 'd° = 99°'],
          ch5_p5_s5_q1e_69: ['Fig. 5.30(e): e = 69°', 69, '69°', 'e° = 69°'],
          ch5_p5_s6_q1f_48: ['Fig. 5.30(f): f = 48°', 48, '132°', 'f° = 48°'],
          ch5_p5_s7_q1g_122: ['Fig. 5.30(g): g = 122°', 58, '122°', 'g° = 122°'],
          ch5_p5_s8_q1h_75: ['Fig. 5.30(h): h = 75°', 75, '75°', 'h° = 75°'],
          ch5_p5_s9_q1i_54: ['Fig. 5.30(i): i = 54°', 54, '54°', 'i° = 54°'],
          ch5_p5_s10_q1j_97: ['Fig. 5.30(j): j = 97°', 83, '97°', 'j° = 97°']
        }[type];
        const y0 = BOARD_LAYOUT.drawDiagramTitle(ctx, cfg[0], rx, ry, rw, '#fbbf24');
        const g = drawTransversalBase(ctx, cx, cy + 10, rw, rh, cfg[1], true);
        drawAngleArc(ctx, g.ix1, g.y1, 30, -g.rad, 0, '#38bdf8', cfg[2], 50);
        drawAngleArc(ctx, g.ix2, g.y2, 32, -g.rad, 0, '#4ade80', cfg[3], 56);
        break;
      }

      // PART 6: Q2(i..iv), Q3(i..ii), Q4, Q5, Q6, PYQs, Illusions
      case 'ch5_p6_s1_q2i_138':
      case 'ch5_p6_s2_q2ii_118':
      case 'ch5_p6_s3_q2iii_105':
      case 'ch5_p6_s4_q2iv_23': {
        const map2 = {
          ch5_p6_s1_q2i_138: ['Fig. 5.31(i): a = 138° (180° - 42°)', 42, '42°', 'a = 138°'],
          ch5_p6_s2_q2ii_118: ['Fig. 5.31(ii): a = 118° (180° - 62°)', 118, '62°', 'a = 118°'],
          ch5_p6_s3_q2iii_105: ['Fig. 5.31(iii): a = 105° (70° + 35°)', 75, '110°, 35°', 'a = 105°'],
          ch5_p6_s4_q2iv_23: ['Fig. 5.31(iv): a = 23° (90° - 67°)', 67, '67°', 'a = 23°']
        }[type];
        const y0 = BOARD_LAYOUT.drawDiagramTitle(ctx, map2[0], rx, ry, rw, '#38bdf8');
        const g = drawTransversalBase(ctx, cx, cy + 10, rw, rh, map2[1], true);
        drawAngleArc(ctx, g.ix1, g.y1, 30, -g.rad, 0, '#fbbf24', map2[2], 54);
        drawAngleArc(ctx, g.ix2, g.y2, 32, -Math.PI, -g.rad, '#4ade80', map2[3], 56);
        break;
      }

      case 'ch5_p6_s5_q3i_25_155':
      case 'ch5_p6_s6_q3ii_25': {
        const is1 = type === 'ch5_p6_s5_q3i_25_155';
        const y0 = BOARD_LAYOUT.drawDiagramTitle(ctx, is1 ? 'Fig. 5.32(i): x = 25°, y = 155°' : 'Fig. 5.32(ii): x = 25° (78° - 53°)', rx, ry, rw, '#fbbf24');
        const g = drawTransversalBase(ctx, cx, cy + 10, rw, rh, 55, true);
        if (is1) {
          drawAngleArc(ctx, g.ix1, g.y1, 30, -g.rad, 0, '#38bdf8', '65°', 48);
          drawAngleArc(ctx, g.ix2, g.y2, 30, -Math.PI, -g.rad, '#4ade80', 'y=155°', 56);
          ctx.fillStyle = '#fbbf24'; ctx.font = 'bold 14px Kalam, cursive'; ctx.textAlign = 'center';
          ctx.fillText('x = 90° - 65° = 25°', cx, ry + rh - 28);
        } else {
          drawAngleArc(ctx, g.ix2, g.y2, 30, -g.rad, 0, '#38bdf8', '53°', 48);
          drawAngleArc(ctx, g.ix1, g.y1, 30, -g.rad, 0, '#4ade80', 'x = 25°', 54);
        }
        break;
      }

      case 'ch5_p6_s7_q4_533': {
        const y0 = BOARD_LAYOUT.drawDiagramTitle(ctx, 'Fig. 5.33: ∠GEH=45°, ∠HEF=57°, ∠FED=78°', rx, ry, rw, '#34d399');
        const y1 = cy - 45, y2 = cy + 55, ex = cx - 25;
        drawDoubleEndLine(ctx, cx - 170, y1, cx + 170, y1, '#e2e8f0', 2.4, 'IA', 'end');
        drawDoubleEndLine(ctx, cx - 170, y2, cx + 170, y2, '#e2e8f0', 2.4, 'GD', 'end');
        drawParallelMark(ctx, cx - 120, y1, cx - 60, y1, 1, '#38bdf8');
        drawParallelMark(ctx, cx - 120, y2, cx - 60, y2, 1, '#38bdf8');
        drawDoubleEndLine(ctx, ex - 60, y2 + 55, ex + 130, y1 - 55, '#fbbf24', 2.4, 'CH', 'end');
        drawDoubleEndLine(ctx, ex - 45, y1 - 65, ex + 25, y2 + 55, '#f472b6', 2.4, 'JF', 'start');
        ctx.font = 'bold 13px Kalam, cursive'; ctx.fillStyle = '#4ade80'; ctx.textAlign = 'center';
        ctx.fillText('45° + 57° + 78° = 180° at E', cx, ry + rh - 26);
        break;
      }

      case 'ch5_p6_s8_q5_534': {
        const y0 = BOARD_LAYOUT.drawDiagramTitle(ctx, 'Fig. 5.34: AB || CD || EF (x = y = 125°)', rx, ry, rw, '#38bdf8');
        const x1 = cx - 95, x2 = cx, x3 = cx + 95;
        drawDoubleEndLine(ctx, x1, cy - 110, x1, cy + 120, '#e2e8f0', 2.4, 'AB', 'start');
        drawDoubleEndLine(ctx, x2, cy - 110, x2, cy + 120, '#e2e8f0', 2.4, 'CD', 'start');
        drawDoubleEndLine(ctx, x3, cy - 110, x3, cy + 120, '#e2e8f0', 2.4, 'EF', 'start');
        drawDoubleEndLine(ctx, x1 - 45, cy - 65, x3 + 45, cy - 65, '#38bdf8', 2.4, 'EA', 'end');
        drawDoubleEndLine(ctx, x1 - 35, cy + 75, x3 + 35, cy - 45, '#fbbf24', 2.6, 'BE', 'end');
        drawRightAngleSq(ctx, x1, cy - 65, 0, Math.PI/2, 12, '#4ade80');
        ctx.font = 'bold 14px Kalam, cursive'; ctx.fillStyle = '#4ade80'; ctx.textAlign = 'center';
        ctx.fillText('55° + y = 180° => y = x = 125°', cx, ry + rh - 26);
        break;
      }

      case 'ch5_p6_s9_q6_zigzag_535': {
        const y0 = BOARD_LAYOUT.drawDiagramTitle(ctx, 'Fig. 5.35: Auxiliary Lines Give 56° + 52° = 108°', rx, ry, rw, '#fbbf24');
        const mx = cx - 120, my = cy + 65;
        const nx = cx - 45, ny = cy - 45;
        const ox = cx + 35, oy = cy + 35;
        const px = cx + 115, py = cy - 65;
        ctx.save();
        // LM and PQ
        drawLineArrow(ctx, mx, my, mx - 12, my - 115, '#e2e8f0', 2.8, 8);
        drawLineArrow(ctx, px + 14, py + 115, px, py, '#e2e8f0', 2.8, 8);
        // Animated dashed auxiliary parallel lines through N and O
        if (p > 0.25) {
          ctx.strokeStyle = '#38bdf8'; ctx.lineWidth = 2; ctx.setLineDash([6, 4]);
          ctx.beginPath(); ctx.moveTo(nx, ny - 45); ctx.lineTo(nx, ny + 85); ctx.stroke();
          ctx.beginPath(); ctx.moveTo(ox, oy - 75); ctx.lineTo(ox, oy + 55); ctx.stroke();
          ctx.setLineDash([]);
        }
        // Zig-zag path M-N-O-P
        ctx.strokeStyle = '#fbbf24'; ctx.lineWidth = 3;
        ctx.beginPath(); ctx.moveTo(mx, my); ctx.lineTo(nx, ny); ctx.lineTo(ox, oy); ctx.lineTo(px, py); ctx.stroke();
        ctx.font = 'bold 13px Kalam, cursive'; ctx.fillStyle = '#38bdf8'; ctx.textAlign = 'center';
        ctx.fillText('M(40°)', mx, my + 18); ctx.fillText('N(40°+56°)', nx, ny - 54);
        ctx.fillStyle = '#4ade80'; ctx.fillText('O: 56° + 52° = 108°!', ox, oy + 70);
        ctx.fillStyle = '#fbbf24'; ctx.fillText('P(52°)', px, py - 14);
        ctx.restore();
        break;
      }

      case 'ch5_p6_s10_algebraic_pyqs': {
        const y0 = BOARD_LAYOUT.drawDiagramTitle(ctx, 'Algebraic Parallel Line PYQs (x = 32°, 40°)', rx, ry, rw, '#a855f7');
        const g = drawTransversalBase(ctx, cx, cy + 10, rw, rh, 64, true);
        drawAngleArc(ctx, g.ix1, g.y1, 28, 0, Math.PI - g.rad, '#38bdf8', '2x = 64°', 54);
        drawAngleArc(ctx, g.ix2, g.y2, 32, -g.rad, 0, '#fbbf24', '3x+20 = 116°', 62);
        break;
      }

      case 'ch5_p6_s11_illusions_and_summary': {
        const y0 = BOARD_LAYOUT.drawDiagramTitle(ctx, 'Sec 5.9: Optical Illusions vs Geometric Proof', rx, ry, rw, '#34d399');
        // Animated Hering-style illusion: two dead-straight parallel lines over radiating burst!
        ctx.save();
        ctx.strokeStyle = 'rgba(148, 163, 184, 0.35)'; ctx.lineWidth = 1.4;
        for (let k = 0; k < 16; k++) {
          const ang = (k / 16) * Math.PI * 2 + t * 0.15;
          ctx.beginPath(); ctx.moveTo(cx, cy + 10); ctx.lineTo(cx + 180 * Math.cos(ang), cy + 10 + 140 * Math.sin(ang)); ctx.stroke();
        }
        ctx.strokeStyle = '#fbbf24'; ctx.lineWidth = 3.5;
        ctx.beginPath(); ctx.moveTo(cx - 170, cy - 35); ctx.lineTo(cx + 170, cy - 35); ctx.stroke();
        ctx.beginPath(); ctx.moveTo(cx - 170, cy + 55); ctx.lineTo(cx + 170, cy + 55); ctx.stroke();
        ctx.font = 'bold 14px Kalam, cursive'; ctx.fillStyle = '#4ade80'; ctx.textAlign = 'center';
        ctx.fillText('Both yellow lines are 100% straight & parallel!', cx, ry + rh - 26);
        ctx.restore();
        break;
      }
    }
  }
"""
