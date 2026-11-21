# Custom Question-Specific 2D/3D Animated Diagram Engine for Class 7 Maths Ch 6: Number Play
# Strictly uses (rx, ry, rw, rh) and BOARD_LAYOUT.drawDiagramTitle — zero overlap!

DIAGRAM_JS = r"""
  const clamp = BOARD_LAYOUT.clamp;
  const lerp = BOARD_LAYOUT.lerp;
  const easeOut = BOARD_LAYOUT.easeOut;

  function drawStickChild(ctx, x, baseY, hPx, col, faceLeft, idx, t) {
    ctx.save();
    const headR = clamp(hPx * 0.115, 8.5, 13.5);
    const bodyTop = baseY - hPx + headR * 2.15;
    const hipY = baseY - hPx * 0.36;
    const dir = faceLeft ? -1 : 1;
    ctx.strokeStyle = col; ctx.fillStyle = '#090d16'; ctx.lineWidth = 2.8; ctx.lineCap = 'round'; ctx.lineJoin = 'round';
    // Legs with small feet
    ctx.beginPath(); ctx.moveTo(x, hipY); ctx.lineTo(x - headR * 0.65, baseY - 2); ctx.lineTo(x - headR * 0.95, baseY - 2); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(x, hipY); ctx.lineTo(x + headR * 0.65, baseY - 2); ctx.lineTo(x + headR * 0.95, baseY - 2); ctx.stroke();
    // Torso
    ctx.beginPath(); ctx.moveTo(x, bodyTop); ctx.lineTo(x, hipY); ctx.stroke();
    // Expressive arms (one bent on hip or gentle wave)
    const armY = bodyTop + hPx * 0.14;
    const wave = Math.sin((t || 0) * 2.2 + (idx || 0) * 1.1) * 3.5;
    ctx.beginPath();
    ctx.moveTo(x + dir * headR * 1.05, armY + 5 + wave);
    ctx.lineTo(x, armY);
    ctx.lineTo(x - dir * headR * 0.95, armY + 7);
    ctx.lineTo(x - dir * headR * 0.35, hipY - 3);
    ctx.stroke();
    // Head
    const headY = baseY - hPx + headR;
    ctx.beginPath(); ctx.arc(x, headY, headR, 0, Math.PI * 2); ctx.fill(); ctx.stroke();
    // Eyes & friendly smile facing left
    ctx.fillStyle = col;
    ctx.beginPath(); ctx.arc(x + dir * headR * 0.34, headY - headR * 0.16, 1.9, 0, Math.PI * 2); ctx.fill();
    ctx.beginPath(); ctx.arc(x + dir * headR * 0.18, headY + headR * 0.14, headR * 0.36, 0.15, Math.PI - 0.15); ctx.stroke();
    ctx.restore();
  }

  function drawSpeechBubble(ctx, x, y, txt, col, scale) {
    ctx.save();
    const s = scale || 1;
    ctx.translate(x, y); ctx.scale(s, s);
    ctx.fillStyle = '#0f172a'; ctx.strokeStyle = col || '#38bdf8'; ctx.lineWidth = 2.2;
    ctx.beginPath(); ctx.ellipse(0, -19, 17, 13.5, 0, 0, Math.PI * 2); ctx.fill(); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(-4, -6); ctx.lineTo(0, 3); ctx.lineTo(4, -6); ctx.closePath(); ctx.fill(); ctx.stroke();
    ctx.fillStyle = '#f8fafc'; ctx.font = 'bold 14px Inter, sans-serif';
    ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
    ctx.fillText(String(txt), 0, -19);
    ctx.restore();
  }

  function drawHeightLineup(ctx, rx, ry, rw, rh, heights, bubbles, t, highlightIdx) {
    const baseY = ry + rh - 54;
    const maxH = Math.min(rh - 145, 225);
    const leftX = rx + 26, rightX = rx + rw - 26;
    ctx.save();
    // Crisp notebook-style horizontal height guide lines
    for (let g = 0; g <= 7; g++) {
      const gy = baseY - (g / 7) * maxH;
      ctx.strokeStyle = g === 0 ? 'rgba(148, 163, 184, 0.45)' : 'rgba(56, 189, 248, 0.14)';
      ctx.lineWidth = g === 0 ? 1.8 : 1;
      ctx.beginPath(); ctx.moveTo(leftX, gy); ctx.lineTo(rightX, gy); ctx.stroke();
    }
    const cols = ['#38bdf8', '#a3e635', '#fb7185', '#fbbf24', '#facc15', '#c084fc', '#4ade80'];
    const n = heights.length;
    const stepX = (rightX - leftX - 48) / Math.max(1, n - 1);
    for (let i = 0; i < n; i++) {
      const px = leftX + 24 + i * stepX;
      const hPx = (heights[i] / 7) * maxH;
      const col = cols[i % cols.length];
      drawStickChild(ctx, px, baseY, hPx, col, true, i, t);
      const pop = clamp((t * 1.8) - i * 0.22, 0, 1);
      if (pop > 0.05 && bubbles && bubbles[i] !== undefined) {
        drawSpeechBubble(ctx, px, baseY - hPx - 8, bubbles[i], col, easeOut(pop));
      }
      ctx.fillStyle = '#94a3b8'; ctx.font = 'bold 11px monospace'; ctx.textAlign = 'center';
      const lbl = Number.isInteger(heights[i]) ? ('H' + heights[i]) : ('#' + (i + 1));
      ctx.fillText(lbl, px, baseY + 18);
    }
    ctx.restore();
  }

  function drawMagicGrid(ctx, cx, cy, cellSz, rows, colAccent, circleRowSums, circleColSums, t) {
    const n = rows.length;
    const gw = n * cellSz, gx = cx - gw / 2, gy = cy - gw / 2;
    ctx.save();
    for (let r = 0; r < n; r++) {
      for (let c = 0; c < n; c++) {
        const x = gx + c * cellSz, y = gy + r * cellSz;
        const isCenter = (n === 3 && r === 1 && c === 1);
        ctx.fillStyle = isCenter ? 'rgba(251, 191, 36, 0.22)' : 'rgba(30, 41, 59, 0.78)';
        ctx.strokeStyle = isCenter ? '#fbbf24' : (colAccent || '#38bdf8');
        ctx.lineWidth = isCenter ? 2.6 : 1.8;
        ctx.fillRect(x, y, cellSz, cellSz); ctx.strokeRect(x, y, cellSz, cellSz);
        ctx.fillStyle = isCenter ? '#fde047' : '#f8fafc';
        const val = String(rows[r][c]);
        const fSz = val.length >= 4 ? (cellSz >= 54 ? 13 : 11) : (val.length === 3 ? 14 : (n === 4 ? 16 : 19));
        ctx.font = `bold ${fSz}px Kalam, cursive`;
        ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
        ctx.fillText(val, x + cellSz / 2, y + cellSz / 2);
      }
      if (circleRowSums && circleRowSums[r] !== undefined) {
        const cyc = gy + r * cellSz + cellSz / 2, cxc = gx + gw + 26;
        ctx.fillStyle = '#eab308'; ctx.beginPath(); ctx.arc(cxc, cyc, 15, 0, Math.PI * 2); ctx.fill();
        ctx.fillStyle = '#090d16'; ctx.font = 'bold 13px Inter, sans-serif';
        ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
        ctx.fillText(String(circleRowSums[r]), cxc, cyc);
      }
    }
    if (circleColSums) {
      for (let c = 0; c < n; c++) {
        if (circleColSums[c] === undefined) continue;
        const cxc = gx + c * cellSz + cellSz / 2, cyc = gy + gw + 26;
        ctx.fillStyle = '#eab308'; ctx.beginPath(); ctx.arc(cxc, cyc, 15, 0, Math.PI * 2); ctx.fill();
        ctx.fillStyle = '#090d16'; ctx.font = 'bold 13px Inter, sans-serif';
        ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
        ctx.fillText(String(circleColSums[c]), cxc, cyc);
      }
    }
    ctx.restore();
  }

  function draw3DSphere(ctx, x, y, r, col) {
    const g = ctx.createRadialGradient(x - r * 0.35, y - r * 0.35, r * 0.15, x, y, r);
    g.addColorStop(0, '#ffffff');
    g.addColorStop(0.35, col);
    g.addColorStop(1, '#0f172a');
    ctx.fillStyle = g;
    ctx.beginPath(); ctx.arc(x, y, r, 0, Math.PI * 2); ctx.fill();
  }

  function drawDotPairs(ctx, x, y, count, col) {
    ctx.save();
    const pairs = Math.floor(count / 2), rem = count % 2;
    for (let i = 0; i < pairs; i++) {
      const px = x + i * 20;
      ctx.strokeStyle = 'rgba(148, 163, 184, 0.35)'; ctx.lineWidth = 1.4;
      BOARD_LAYOUT.rRect(ctx, px - 7, y - 7, 14, 28, 7); ctx.stroke();
      draw3DSphere(ctx, px, y, 5, col);
      draw3DSphere(ctx, px, y + 14, 5, col);
    }
    if (rem === 1) {
      const lx = x + pairs * 20;
      ctx.strokeStyle = 'rgba(251, 113, 133, 0.65)'; ctx.lineWidth = 1.8;
      ctx.beginPath(); ctx.arc(lx, y + 7, 9, 0, Math.PI * 2); ctx.stroke();
      draw3DSphere(ctx, lx, y + 7, 5.5, '#fb7185');
    }
    ctx.restore();
  }

  function drawCryptBlock(ctx, cx, cy, lines, col, placeHint) {
    ctx.save();
    if (placeHint) {
      ctx.fillStyle = '#94a3b8'; ctx.font = 'bold 11px monospace'; ctx.textAlign = 'right';
      ctx.fillText(placeHint, cx + 65, cy - 84);
    }
    ctx.font = 'bold 28px monospace'; ctx.textAlign = 'right'; ctx.textBaseline = 'top';
    const xR = cx + 65;
    let y = cy - 62;
    for (let i = 0; i < lines.length; i++) {
      const ln = lines[i];
      if (ln === '---') {
        ctx.strokeStyle = col || '#fbbf24'; ctx.lineWidth = 2.6;
        ctx.beginPath(); ctx.moveTo(cx - 75, y + 4); ctx.lineTo(xR + 10, y + 4); ctx.stroke();
        y += 14;
      } else {
        ctx.fillStyle = i === lines.length - 1 ? '#4ade80' : '#f8fafc';
        ctx.fillText(ln, xR, y);
        y += 36;
      }
    }
    ctx.restore();
  }

  function renderDiagram(ctx, s, rx, ry, rw, rh, t, hookEnd) {
    const type = (s.diag && s.diag.type) || '';
    const cx = rx + rw / 2, cy = ry + rh / 2;
    const p = clamp(t / 6.0, 0, 1);

    switch (type) {
      // PART 1: 10 UNIQUE HEIGHT DIAGRAMS
      case 'ch6_p1_s1_height_bubbles_anim': {
        const y0 = BOARD_LAYOUT.drawDiagramTitle(ctx, 'Sec 6.1: Taller Children Standing in Front', rx, ry, rw, '#38bdf8');
        const phase = (t % 10) < 5 ? 0 : 1;
        const heights = phase === 0 ? [5, 3, 6.5, 3.8, 4.5, 5.2, 5.8] : [4.5, 6.5, 5.8, 5.2, 5.0, 3.8, 3.0];
        const bubbles = phase === 0 ? [0, 1, 0, 2, 2, 2, 1] : [0, 0, 1, 2, 2, 5, 6];
        drawHeightLineup(ctx, rx, y0, rw, rh - (y0 - ry), heights, bubbles, t % 5);
        ctx.font = 'bold 13px Inter, sans-serif'; ctx.fillStyle = '#fbbf24'; ctx.textAlign = 'center';
        ctx.fillText(phase === 0 ? 'Line-Up 1: [0, 1, 0, 2, 2, 2, 1]' : 'Line-Up 2: [0, 0, 1, 2, 2, 5, 6]', cx, ry + rh - 16);
        break;
      }
      case 'ch6_p1_s2_blank_bubbles_128': {
        const y0 = BOARD_LAYOUT.drawDiagramTitle(ctx, 'Page 128 Challenge: 0, 0, 1, 0, 3, 0, 3', rx, ry, rw, '#fbbf24');
        drawHeightLineup(ctx, rx, y0, rw, rh - (y0 - ry), [3, 5, 4, 5.8, 3.5, 6.8, 4.2], [0, 0, 1, 0, 3, 0, 3], t);
        break;
      }
      case 'ch6_p1_s3_q1a_seq': {
        const y0 = BOARD_LAYOUT.drawDiagramTitle(ctx, 'Q1(a): Heights [7, 3, 5, 4, 1, 6, 2]', rx, ry, rw, '#4ade80');
        drawHeightLineup(ctx, rx, y0, rw, rh - (y0 - ry), [7, 3, 5, 4, 1, 6, 2], [0, 1, 1, 2, 4, 1, 5], t);
        break;
      }
      case 'ch6_p1_s4_q1b_zeros': {
        const y0 = BOARD_LAYOUT.drawDiagramTitle(ctx, 'Q1(b): Strictly Increasing [1..7]', rx, ry, rw, '#38bdf8');
        drawHeightLineup(ctx, rx, y0, rw, rh - (y0 - ry), [1, 2, 3, 4, 5, 6, 7], [0, 0, 0, 0, 0, 0, 0], t);
        break;
      }
      case 'ch6_p1_s5_q1c_inc': {
        const y0 = BOARD_LAYOUT.drawDiagramTitle(ctx, 'Q1(c): Strictly Decreasing [7..1]', rx, ry, rw, '#fb7185');
        drawHeightLineup(ctx, rx, y0, rw, rh - (y0 - ry), [7, 6, 5, 4, 3, 2, 1], [0, 1, 2, 3, 4, 5, 6], t);
        break;
      }
      case 'ch6_p1_s6_q1d_alt': {
        const y0 = BOARD_LAYOUT.drawDiagramTitle(ctx, 'Q1(d): Rising Pairs [2,1,4,3,6,5,7]', rx, ry, rw, '#a855f7');
        drawHeightLineup(ctx, rx, y0, rw, rh - (y0 - ry), [2, 1, 4, 3, 6, 5, 7], [0, 1, 0, 1, 0, 1, 0], t);
        break;
      }
      case 'ch6_p1_s7_q1e_ones': {
        const y0 = BOARD_LAYOUT.drawDiagramTitle(ctx, 'Q1(e): Tallest First [7,1,2,3,4,5,6]', rx, ry, rw, '#fbbf24');
        drawHeightLineup(ctx, rx, y0, rw, rh - (y0 - ry), [7, 1, 2, 3, 4, 5, 6], [0, 1, 1, 1, 1, 1, 1], t);
        break;
      }
      case 'ch6_p1_s8_q1f_threes': {
        const y0 = BOARD_LAYOUT.drawDiagramTitle(ctx, 'Q1(f): Split Blocks [5,6,7,1,2,3,4]', rx, ry, rw, '#34d399');
        drawHeightLineup(ctx, rx, y0, rw, rh - (y0 - ry), [5, 6, 7, 1, 2, 3, 4], [0, 0, 0, 3, 3, 3, 3], t);
        break;
      }
      case 'ch6_p1_s9_q2_abc': {
        const y0 = BOARD_LAYOUT.drawDiagramTitle(ctx, 'Q2(a-c): Counterexample [1, 7, 6...]', rx, ry, rw, '#38bdf8');
        drawHeightLineup(ctx, rx, y0, rw, rh - (y0 - ry), [1, 7, 4, 5, 3, 6, 2], [0, 0, 1, 1, 2, 1, 5], t);
        break;
      }
      case 'ch6_p1_s10_q2_def': {
        const y0 = BOARD_LAYOUT.drawDiagramTitle(ctx, 'Q2(f): Max in Group of 8 = 7', rx, ry, rw, '#fbbf24');
        drawHeightLineup(ctx, rx, y0, rw, rh - (y0 - ry), [7, 6.2, 5.4, 4.6, 3.8, 3, 2.2, 1.2], [0, 1, 2, 3, 4, 5, 6, 7], t);
        break;
      }

      // PART 2: PARITY DIAGRAMS
      case 'ch6_p2_s1_kishor_parity_dots': {
        const y0 = BOARD_LAYOUT.drawDiagramTitle(ctx, 'Odd + Odd = Even | 5 Odds = ODD ≠ 30', rx, ry, rw, '#fbbf24');
        ctx.save();
        ctx.font = 'bold 14px Inter, sans-serif'; ctx.fillStyle = '#38bdf8'; ctx.textAlign = 'left';
        ctx.fillText('Odd (5):', rx + 36, y0 + 46); drawDotPairs(ctx, rx + 120, y0 + 38, 5, '#38bdf8');
        ctx.fillText('Odd (7):', rx + 36, y0 + 92); drawDotPairs(ctx, rx + 120, y0 + 84, 7, '#4ade80');
        ctx.fillStyle = '#fbbf24';
        ctx.fillText('Sum = 12 (Even):', rx + 36, y0 + 144); drawDotPairs(ctx, rx + 175, y0 + 136, 12, '#fbbf24');
        ctx.fillStyle = '#fb7185'; ctx.textAlign = 'center'; ctx.font = 'bold 15px Kalam, cursive';
        ctx.fillText('5 Boxes (Odd Cards): O+O+O+O+O = ODD ≠ 30!', cx, y0 + 220);
        ctx.restore();
        break;
      }
      case 'ch6_p2_s2_martin_maria_112': {
        const y0 = BOARD_LAYOUT.drawDiagramTitle(ctx, 'Consecutive Ages: Even + Odd = ODD ≠ 112', rx, ry, rw, '#f472b6');
        ctx.save();
        ctx.font = 'bold 16px Kalam, cursive'; ctx.textAlign = 'center';
        ctx.fillStyle = '#38bdf8'; ctx.fillText('55 (Odd) + 56 (Even) = 111 (Odd)', cx, cy - 35);
        ctx.fillStyle = '#4ade80'; ctx.fillText('56 (Even) + 57 (Odd) = 113 (Odd)', cx, cy + 15);
        ctx.fillStyle = '#fb7185'; ctx.fillText('112 is EVEN -> Impossible!', cx, cy + 75);
        ctx.restore();
        break;
      }
      case 'ch6_p2_s3_q1_sums_parity': {
        const y0 = BOARD_LAYOUT.drawDiagramTitle(ctx, 'Q1(a-d): All 4 Sums Pair Up -> EVEN', rx, ry, rw, '#34d399');
        ctx.save();
        const rows = [
          ['(a) 2E + 2O', 8, '#38bdf8'],
          ['(b) 2O + 3E', 10, '#4ade80'],
          ['(c) 5 Evens', 10, '#a855f7'],
          ['(d) 8 Odds', 12, '#fbbf24'],
        ];
        for (let i = 0; i < rows.length; i++) {
          const [lbl, cnt, col] = rows[i];
          const yy = y0 + 36 + i * 58;
          ctx.fillStyle = col; ctx.font = 'bold 14px Inter, sans-serif'; ctx.textAlign = 'left';
          ctx.fillText(lbl, rx + 32, yy + 10);
          drawDotPairs(ctx, rx + 150, yy, cnt, col);
          ctx.fillStyle = '#4ade80'; ctx.font = 'bold 13px Kalam, cursive'; ctx.textAlign = 'right';
          ctx.fillText('= EVEN', rx + rw - 32, yy + 10);
        }
        ctx.restore();
        break;
      }
      case 'ch6_p2_s4_lakpa_coins_205': {
        const y0 = BOARD_LAYOUT.drawDiagramTitle(ctx, 'Lakpa Coins: Odd + Odd + Even = EVEN ≠ 205', rx, ry, rw, '#fbbf24');
        ctx.save();
        for (const [dx, lbl, sub, col] of [[-130, '₹1', 'Odd', '#38bdf8'], [0, '₹5', 'Odd', '#fbbf24'], [130, '₹10', 'Even', '#4ade80']]) {
          ctx.fillStyle = '#1e293b'; ctx.strokeStyle = col; ctx.lineWidth = 3;
          ctx.beginPath(); ctx.arc(cx + dx, cy - 20, 38, 0, Math.PI * 2); ctx.fill(); ctx.stroke();
          ctx.fillStyle = col; ctx.font = 'bold 20px Inter, sans-serif'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
          ctx.fillText(lbl, cx + dx, cy - 20);
          ctx.font = 'bold 14px Kalam, cursive'; ctx.fillText(sub, cx + dx, cy + 36);
        }
        ctx.fillStyle = '#fb7185'; ctx.font = 'bold 16px Kalam, cursive';
        ctx.fillText('Total = O + O + E = EVEN ≠ ₹205!', cx, cy + 95);
        ctx.restore();
        break;
      }
      case 'ch6_p2_s5_q3_subtraction_parity': {
        const y0 = BOARD_LAYOUT.drawDiagramTitle(ctx, 'Q3(d-g): Subtraction Parity Rules', rx, ry, rw, '#a855f7');
        ctx.save();
        ctx.font = 'bold 18px Kalam, cursive'; ctx.textAlign = 'center';
        ctx.fillStyle = '#4ade80'; ctx.fillText('even - even = EVEN', cx, cy - 65);
        ctx.fillStyle = '#38bdf8'; ctx.fillText('odd - odd = EVEN', cx, cy - 20);
        ctx.fillStyle = '#fbbf24'; ctx.fillText('even - odd = ODD', cx, cy + 25);
        ctx.fillStyle = '#fb7185'; ctx.fillText('odd - even = ODD', cx, cy + 70);
        ctx.restore();
        break;
      }
      case 'ch6_p2_s6_grid_squares_parity': {
        const y0 = BOARD_LAYOUT.drawDiagramTitle(ctx, 'm × n Grid Parity Without Multiplying', rx, ry, rw, '#38bdf8');
        drawMagicGrid(ctx, cx - 95, cy, 36, [[1,2,3],[4,5,6],[7,8,9]], '#fb7185');
        drawMagicGrid(ctx, cx + 95, cy, 32, [[1,2,3,4],[5,6,7,8],[9,10,11,12]], '#4ade80');
        ctx.font = 'bold 13px Inter, sans-serif'; ctx.textAlign = 'center';
        ctx.fillStyle = '#fb7185'; ctx.fillText('3×3 = 9 (ODD)', cx - 95, cy + 85);
        ctx.fillStyle = '#4ade80'; ctx.fillText('3×4 = 12 (EVEN)', cx + 95, cy + 85);
        break;
      }
      case 'ch6_p2_s7_expr_parity_2n': {
        const y0 = BOARD_LAYOUT.drawDiagramTitle(ctx, 'nth Even = 2n (200) | nth Odd = 2n - 1 (199)', rx, ry, rw, '#fbbf24');
        ctx.save();
        ctx.font = 'bold 15px Inter, sans-serif'; ctx.textAlign = 'left';
        ctx.fillStyle = '#38bdf8'; ctx.fillText('2n (Exact Pairs):', rx + 36, y0 + 46);
        drawDotPairs(ctx, rx + 195, y0 + 34, 8, '#38bdf8');
        ctx.fillStyle = '#94a3b8'; ctx.font = 'bold 13px Kalam, cursive';
        ctx.fillText('2, 4, 6, 8 ... 100th = 200', rx + 36, y0 + 82);

        ctx.font = 'bold 15px Inter, sans-serif'; ctx.fillStyle = '#4ade80';
        ctx.fillText('2n - 1 (1 Leftover):', rx + 36, y0 + 140);
        drawDotPairs(ctx, rx + 195, y0 + 128, 7, '#4ade80');
        ctx.fillStyle = '#94a3b8'; ctx.font = 'bold 13px Kalam, cursive';
        ctx.fillText('1, 3, 5, 7 ... 100th = 199', rx + 36, y0 + 176);
        ctx.restore();
        break;
      }

      // PART 3 & 4: MAGIC SQUARES
      case 'ch6_p3_s1_circle_sum_grids': {
        const y0 = BOARD_LAYOUT.drawDiagramTitle(ctx, 'p. 133 Grids: Both Solutions Verified', rx, ry, rw, '#fbbf24');
        drawMagicGrid(ctx, cx - 125, cy - 10, 44, [[9,1,3],[8,2,4],[7,6,5]], '#38bdf8', [13,14,18], [24,9,12], t);
        drawMagicGrid(ctx, cx + 110, cy - 10, 44, [[7,8,9],[4,6,5],[1,2,3]], '#4ade80', [24,15,6], [12,16,17], t);
        break;
      }
      case 'ch6_p3_s2_impossible_5_26_45': {
        const y0 = BOARD_LAYOUT.drawDiagramTitle(ctx, 'Impossible Sums (5 < 6, 26 > 24) & 45 Rule', rx, ry, rw, '#fb7185');
        drawMagicGrid(ctx, cx, cy - 10, 56, [['?','?','?'],['?','?','6'],['?','?','?']], '#fb7185', [5,21,19], [9,11,26], t);
        break;
      }
      case 'ch6_p3_s3_magic_obs_1_2_3': {
        const y0 = BOARD_LAYOUT.drawDiagramTitle(ctx, 'Obs 1-3: Sum = 15, Centre = 5, [1, 5, 9]', rx, ry, rw, '#4ade80');
        drawMagicGrid(ctx, cx, cy, 64, [['',1,''],['',5,''],['',9,'']], '#4ade80');
        break;
      }
      case 'ch6_p3_s4_magic_1_9_and_2_10': {
        const y0 = BOARD_LAYOUT.drawDiagramTitle(ctx, '1–9 (Sum 15) + 1 -> 2–10 (Sum 18)', rx, ry, rw, '#38bdf8');
        drawMagicGrid(ctx, cx - 115, cy, 52, [[8,1,6],[3,5,7],[4,9,2]], '#38bdf8');
        drawMagicGrid(ctx, cx + 115, cy, 52, [[9,2,7],[4,6,8],[5,10,3]], '#4ade80');
        break;
      }
      case 'ch6_p3_s5_magic_transforms_q3_5': {
        const y0 = BOARD_LAYOUT.drawDiagramTitle(ctx, 'Double ×2: Magic Sum = 30!', rx, ry, rw, '#fbbf24');
        drawMagicGrid(ctx, cx, cy, 62, [[16,2,12],[6,10,14],[8,18,4]], '#fbbf24');
        break;
      }
      case 'ch6_p4_s1_generalised_m_square': {
        const y0 = BOARD_LAYOUT.drawDiagramTitle(ctx, 'Generalised 3×3 Magic Square (Sum = 3m)', rx, ry, rw, '#a855f7');
        drawMagicGrid(ctx, cx, cy, 72, [['m+3','m-4','m+1'],['m-2','m','m+2'],['m-1','m+4','m-3']], '#a855f7');
        break;
      }
      case 'ch6_p4_s2_q1_centre_25': {
        const y0 = BOARD_LAYOUT.drawDiagramTitle(ctx, 'm = 25 -> Magic Sum = 3 × 25 = 75', rx, ry, rw, '#38bdf8');
        drawMagicGrid(ctx, cx, cy, 64, [[28,21,26],[23,25,27],[24,29,22]], '#38bdf8');
        break;
      }
      case 'ch6_p4_s3_q3_gen_transforms': {
        const y0 = BOARD_LAYOUT.drawDiagramTitle(ctx, 'Generalised (+1) & (×2) Forms', rx, ry, rw, '#4ade80');
        drawMagicGrid(ctx, cx - 115, cy + 6, 56, [['m+4','m-3','m+2'],['m-1','m+1','m+3'],['m','m+5','m-2']], '#38bdf8');
        drawMagicGrid(ctx, cx + 115, cy + 6, 56, [['2m+6','2m-8','2m+2'],['2m-4','2m','2m+4'],['2m-2','2m+8','2m-6']], '#4ade80');
        ctx.save();
        ctx.font = 'bold 13px Inter, sans-serif'; ctx.textAlign = 'center';
        ctx.fillStyle = '#38bdf8'; ctx.fillText('Add +1 (Sum = 3m+3)', cx - 115, cy + 112);
        ctx.fillStyle = '#4ade80'; ctx.fillText('Double ×2 (Sum = 6m)', cx + 115, cy + 112);
        ctx.restore();
        break;
      }
      case 'ch6_p4_s4_q4_5_sum60_nonconsec': {
        const y0 = BOARD_LAYOUT.drawDiagramTitle(ctx, 'Sum 60 (m=20) & Multiples of 3 (Sum 45)', rx, ry, rw, '#fbbf24');
        drawMagicGrid(ctx, cx - 115, cy, 52, [[23,16,21],[18,20,22],[19,24,17]], '#fbbf24');
        drawMagicGrid(ctx, cx + 115, cy, 52, [[24,3,18],[9,15,21],[12,27,6]], '#34d399');
        break;
      }
      case 'ch6_p4_s5_chautisa_yantra_4x4': {
        const y0 = BOARD_LAYOUT.drawDiagramTitle(ctx, 'Chautīsā Yantra (4×4, Magic Sum = 34)', rx, ry, rw, '#fbbf24');
        drawMagicGrid(ctx, cx, cy + 10, 56, [[7,12,1,14],[2,13,8,11],[16,3,10,5],[9,6,15,4]], '#fbbf24');
        break;
      }
      case 'ch6_p4_s6_loshu_kubera_history': {
        const y0 = BOARD_LAYOUT.drawDiagramTitle(ctx, 'Lo Shu (Sum 15) & Kubera Yantra (Sum 72)', rx, ry, rw, '#34d399');
        drawMagicGrid(ctx, cx - 115, cy, 52, [[2,7,6],[9,5,1],[4,3,8]], '#38bdf8');
        drawMagicGrid(ctx, cx + 115, cy, 52, [[27,20,25],[22,24,26],[23,28,21]], '#fbbf24');
        break;
      }

      // PART 5: VIRAHANKA-FIBONACCI
      case 'ch6_p5_s1_virahanka_poetry_tree': {
        const y0 = BOARD_LAYOUT.drawDiagramTitle(ctx, 'Virahāṅka Poetry Beats: Ways(5) = 5 + 3 = 8', rx, ry, rw, '#fbbf24');
        ctx.save();
        const drawBeats = (bx, by, seq, col) => {
          let x = bx;
          for (const b of seq) {
            if (b === 1) {
              draw3DSphere(ctx, x + 8, by, 7.5, col);
              x += 22;
            } else {
              ctx.fillStyle = col;
              BOARD_LAYOUT.rRect(ctx, x, by - 6.5, 28, 13, 6.5); ctx.fill();
              x += 34;
            }
          }
        };
        ctx.font = 'bold 13px Inter, sans-serif'; ctx.textAlign = 'left';
        ctx.fillStyle = '#38bdf8'; ctx.fillText('Start with 1-beat (5 ways):', rx + 30, y0 + 26);
        const w1 = [[1,1,1,1,1],[1,1,1,2],[1,1,2,1],[1,2,1,1],[1,2,2]];
        for (let i = 0; i < w1.length; i++) drawBeats(rx + 42, y0 + 50 + i * 24, w1[i], '#38bdf8');

        ctx.fillStyle = '#4ade80'; ctx.fillText('Start with 2-beat (3 ways):', rx + 265, y0 + 26);
        const w2 = [[2,1,1,1],[2,1,2],[2,2,1]];
        for (let i = 0; i < w2.length; i++) drawBeats(rx + 275, y0 + 50 + i * 24, w2[i], '#4ade80');

        ctx.fillStyle = '#fbbf24'; ctx.font = 'bold 16px Kalam, cursive'; ctx.textAlign = 'center';
        ctx.fillText('Total 5-beat rhythms = 5 + 3 = 8!', cx, ry + rh - 24);
        ctx.restore();
        break;
      }
      case 'ch6_p5_s2_virahanka_history_8beats': {
        const y0 = BOARD_LAYOUT.drawDiagramTitle(ctx, '1, 2, 3, 5, 8, 13, 21, 34 (8th Term = 34)', rx, ry, rw, '#38bdf8');
        ctx.save();
        const seq = [1, 2, 3, 5, 8, 13, 21, 34];
        for (let i = 0; i < seq.length; i++) {
          const bx = rx + 68 + (i % 4) * 118, by = cy - 46 + Math.floor(i / 4) * 96;
          const col = i === 7 ? '#4ade80' : '#38bdf8';
          const g = ctx.createRadialGradient(bx - 10, by - 10, 4, bx, by, 34);
          g.addColorStop(0, '#1e293b'); g.addColorStop(1, i === 7 ? 'rgba(74,222,128,0.28)' : 'rgba(56,189,248,0.18)');
          ctx.fillStyle = g; ctx.strokeStyle = col; ctx.lineWidth = 2.6;
          ctx.beginPath(); ctx.arc(bx, by, 32, 0, Math.PI * 2); ctx.fill(); ctx.stroke();
          ctx.fillStyle = '#f8fafc'; ctx.font = 'bold 20px Kalam, cursive'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
          ctx.fillText(String(seq[i]), bx, by);
          ctx.fillStyle = '#94a3b8'; ctx.font = 'bold 10px monospace';
          ctx.fillText('#' + (i + 1), bx, by + 42);
        }
        ctx.fillStyle = '#fbbf24'; ctx.font = 'bold 13px Kalam, cursive'; ctx.textAlign = 'center';
        ctx.fillText('Each term = sum of previous two (13 + 21 = 34)', cx, ry + rh - 20);
        ctx.restore();
        break;
      }
      case 'ch6_p5_s3_daisies_and_377': {
        const y0 = BOARD_LAYOUT.drawDiagramTitle(ctx, 'Daisy Petals (13, 21, 34) & 144, 233, 377', rx, ry, rw, '#facc15');
        ctx.save();
        for (const [dx, nPetals, col] of [[-140, 13, '#f59e0b'], [0, 21, '#facc15'], [140, 34, '#bae6fd']]) {
          const px = cx + dx, py = cy - 10;
          for (let k = 0; k < nPetals; k++) {
            const ang = (k / nPetals) * Math.PI * 2 + t * 0.2;
            ctx.fillStyle = col;
            ctx.beginPath();
            ctx.ellipse(px + 34 * Math.cos(ang), py + 34 * Math.sin(ang), 14, 5, ang, 0, Math.PI * 2);
            ctx.fill();
          }
          ctx.fillStyle = '#78350f'; ctx.beginPath(); ctx.arc(px, py, 16, 0, Math.PI * 2); ctx.fill();
          ctx.fillStyle = '#f8fafc'; ctx.font = 'bold 14px Inter, sans-serif'; ctx.textAlign = 'center';
          ctx.fillText(nPetals + ' petals', px, py + 68);
        }
        ctx.restore();
        break;
      }
      case 'ch6_p5_s4_virahanka_parity_cycle': {
        const y0 = BOARD_LAYOUT.drawDiagramTitle(ctx, '3-Term Cycle: [Odd, Even, Odd] Forever!', rx, ry, rw, '#a855f7');
        ctx.save();
        ctx.strokeStyle = 'rgba(168, 85, 247, 0.35)'; ctx.lineWidth = 2; ctx.setLineDash([6, 5]);
        ctx.beginPath(); ctx.arc(cx, cy - 10, 78, 0, Math.PI * 2); ctx.stroke();
        ctx.setLineDash([]);
        const items = [['O', '#38bdf8'], ['E', '#4ade80'], ['O', '#38bdf8']];
        for (let i = 0; i < 3; i++) {
          const ang = -Math.PI/2 + i * (Math.PI * 2 / 3) + t * 0.4;
          const bx = cx + 78 * Math.cos(ang), by = (cy - 10) + 78 * Math.sin(ang);
          ctx.fillStyle = '#0f172a'; ctx.strokeStyle = items[i][1]; ctx.lineWidth = 3;
          ctx.beginPath(); ctx.arc(bx, by, 30, 0, Math.PI * 2); ctx.fill(); ctx.stroke();
          ctx.fillStyle = items[i][1]; ctx.font = 'bold 20px Inter, sans-serif'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
          ctx.fillText(items[i][0], bx, by);
        }
        ctx.fillStyle = '#fde047'; ctx.font = 'bold 13px Kalam, cursive'; ctx.textAlign = 'center';
        ctx.fillText('O + E = O   |   E + O = O   |   O + O = E', cx, ry + rh - 22);
        ctx.restore();
        break;
      }

      // PART 6: CRYPTARITHMS & FINAL Q1-Q11
      case 'ch6_p6_s1_worked_cryptarithms': {
        const y0 = BOARD_LAYOUT.drawDiagramTitle(ctx, '5+5+5 = 15  &  72+72 = 144', rx, ry, rw, '#fbbf24');
        drawCryptBlock(ctx, cx - 105, cy, ['T', 'T', '+ T', '---', 'UT'], '#38bdf8');
        drawCryptBlock(ctx, cx + 105, cy, ['K2', '+ K2', '---', 'HMM'], '#4ade80');
        break;
      }
      case 'ch6_p6_s2_crypt_yy_z_zoo': {
        const y0 = BOARD_LAYOUT.drawDiagramTitle(ctx, 'YY + Z = ZOO  =>  99 + 1 = 100', rx, ry, rw, '#38bdf8');
        drawCryptBlock(ctx, cx, cy, ['YY', '+  Z', '---', 'ZOO'], '#38bdf8');
        break;
      }
      case 'ch6_p6_s3_crypt_b5_3d_ed5': {
        const y0 = BOARD_LAYOUT.drawDiagramTitle(ctx, 'B5 + 3D = ED5  =>  75 + 30 = 105', rx, ry, rw, '#4ade80');
        drawCryptBlock(ctx, cx, cy, ['B5', '+ 3D', '---', 'ED5'], '#4ade80');
        break;
      }
      case 'ch6_p6_s4_crypt_kp_c1': {
        const y0 = BOARD_LAYOUT.drawDiagramTitle(ctx, '61+61 = 122  &  91+9 = 100', rx, ry, rw, '#a855f7');
        drawCryptBlock(ctx, cx - 105, cy, ['KP', '+ KP', '---', 'PRR'], '#fbbf24');
        drawCryptBlock(ctx, cx + 105, cy, ['C1', '+  C', '---', '1FF'], '#a855f7');
        break;
      }
      case 'ch6_p6_s5_q1_bulb_77': {
        const y0 = BOARD_LAYOUT.drawDiagramTitle(ctx, '77 Toggles (Odd) -> Bulb is OFF!', rx, ry, rw, '#fb7185');
        ctx.save();
        const isOn = Math.floor(t * 2) % 2 === 0;
        ctx.fillStyle = isOn ? 'rgba(250, 204, 21, 0.25)' : '#1e293b';
        ctx.strokeStyle = isOn ? '#facc15' : '#64748b'; ctx.lineWidth = 3.5;
        ctx.beginPath(); ctx.arc(cx, cy - 25, 55, 0, Math.PI * 2); ctx.fill(); ctx.stroke();
        ctx.fillStyle = isOn ? '#facc15' : '#fb7185';
        ctx.font = 'bold 20px Inter, sans-serif'; ctx.textAlign = 'center';
        ctx.fillText('77th Toggle = OFF', cx, cy + 75);
        ctx.restore();
        break;
      }
      case 'ch6_p6_s6_q2_liswini_6000': {
        const y0 = BOARD_LAYOUT.drawDiagramTitle(ctx, '50 Sheets × (O+E=O) = EVEN (6000 OK!)', rx, ry, rw, '#4ade80');
        ctx.save();
        // 3D Open Book Sheet (Left Odd page + Right Even page)
        ctx.fillStyle = '#0f172a'; ctx.strokeStyle = '#38bdf8'; ctx.lineWidth = 2.6;
        BOARD_LAYOUT.rRect(ctx, cx - 135, cy - 65, 130, 110, 8); ctx.fill(); ctx.stroke();
        ctx.strokeStyle = '#fbbf24';
        BOARD_LAYOUT.rRect(ctx, cx + 5, cy - 65, 130, 110, 8); ctx.fill(); ctx.stroke();
        ctx.font = 'bold 16px Kalam, cursive'; ctx.textAlign = 'center';
        ctx.fillStyle = '#38bdf8'; ctx.fillText('Left: ODD', cx - 70, cy - 22);
        ctx.fillStyle = '#94a3b8'; ctx.fillText('(e.g. 1, 3, 5)', cx - 70, cy + 8);
        ctx.fillStyle = '#fbbf24'; ctx.fillText('Right: EVEN', cx + 70, cy - 22);
        ctx.fillStyle = '#94a3b8'; ctx.fillText('(e.g. 2, 4, 6)', cx + 70, cy + 8);
        ctx.fillStyle = '#4ade80'; ctx.font = 'bold 16px Inter, sans-serif';
        ctx.fillText('1 Sheet = O + E = ODD   =>   50 Sheets = EVEN!', cx, cy + 82);
        ctx.restore();
        break;
      }
      case 'ch6_p6_s7_q3_q4_grids': {
        const y0 = BOARD_LAYOUT.drawDiagramTitle(ctx, 'Q3 (2×3 Parity) & Q4 (Sum = 0)', rx, ry, rw, '#fbbf24');
        drawMagicGrid(ctx, cx - 115, cy, 48, [['o','e','e'],['o','e','o']], '#38bdf8', ['o','e']);
        drawMagicGrid(ctx, cx + 115, cy, 48, [[3,-4,1],[-2,0,2],[-1,4,-3]], '#4ade80');
        break;
      }
      case 'ch6_p6_s8_q5_q6_sum100': {
        const y0 = BOARD_LAYOUT.drawDiagramTitle(ctx, '1 + 2 + ... + 100 = 5050 (EVEN)', rx, ry, rw, '#38bdf8');
        ctx.save();
        // Gauss rainbow pairing arcs: (1+100), (2+99), ..., (50+51)
        const base = cy + 25;
        const arcCols = ['#38bdf8', '#4ade80', '#fbbf24'];
        for (let k = 0; k < 3; k++) {
          const rad = 145 - k * 34;
          ctx.strokeStyle = arcCols[k]; ctx.lineWidth = 2.5;
          ctx.beginPath(); ctx.arc(cx, base, rad, Math.PI, 0); ctx.stroke();
        }
        ctx.font = 'bold 13px monospace'; ctx.textAlign = 'center';
        ctx.fillStyle = '#38bdf8'; ctx.fillText('1     2     3   ...   50 | 51   ...   98    99   100', cx, base + 22);
        ctx.fillStyle = '#fbbf24'; ctx.font = 'bold 15px Kalam, cursive';
        ctx.fillText('50 Pairs × 101 = 5050 (EVEN!)', cx, base + 60);
        ctx.fillStyle = '#4ade80'; ctx.font = 'bold 13px Inter, sans-serif';
        ctx.fillText('50 Odds (EVEN) + 50 Evens (EVEN) = EVEN', cx, base + 90);
        ctx.restore();
        break;
      }
      case 'ch6_p6_s9_q7_q8_stairs': {
        const y0 = BOARD_LAYOUT.drawDiagramTitle(ctx, '8-Step Staircase = 34 Ways!', rx, ry, rw, '#34d399');
        ctx.save();
        const stW = 36, stH = 22, sx = cx - 150, sy = cy + 85;
        ctx.strokeStyle = '#38bdf8'; ctx.lineWidth = 3;
        ctx.beginPath(); ctx.moveTo(sx, sy);
        for (let k = 0; k < 8; k++) {
          ctx.lineTo(sx + k * stW, sy - (k + 1) * stH);
          ctx.lineTo(sx + (k + 1) * stW, sy - (k + 1) * stH);
        }
        ctx.stroke();
        ctx.fillStyle = '#4ade80'; ctx.font = 'bold 16px Kalam, cursive'; ctx.textAlign = 'center';
        ctx.fillText('8th Virahāṅka = 34 Ways', cx, ry + rh - 26);
        ctx.restore();
        break;
      }
      case 'ch6_p6_s10_q9_q10_tf': {
        const y0 = BOARD_LAYOUT.drawDiagramTitle(ctx, 'Q9 (20th = EVEN) & Q10 (Only a True)', rx, ry, rw, '#a855f7');
        ctx.save();
        ctx.font = 'bold 17px Kalam, cursive'; ctx.textAlign = 'center';
        ctx.fillStyle = '#4ade80'; ctx.fillText('(a) 4m - 1 always ODD -> TRUE', cx, cy - 45);
        ctx.fillStyle = '#fb7185'; ctx.fillText('(b) 6j - 4 all evens -> FALSE', cx, cy - 5);
        ctx.fillStyle = '#fb7185'; ctx.fillText('(c) 2p+1, 2q-1 -> FALSE', cx, cy + 35);
        ctx.fillStyle = '#fb7185'; ctx.fillText('(d) 2f+3 both -> FALSE', cx, cy + 75);
        ctx.restore();
        break;
      }
      case 'ch6_p6_s11_q11_and_summary': {
        const y0 = BOARD_LAYOUT.drawDiagramTitle(ctx, '91 + 10 = 101 | Married = Always EVEN!', rx, ry, rw, '#fbbf24');
        drawCryptBlock(ctx, cx, cy - 25, ['UT', '+ TA', '---', 'TAT'], '#fbbf24');
        ctx.font = 'bold 14px Kalam, cursive'; ctx.fillStyle = '#fb7185'; ctx.textAlign = 'center';
        ctx.fillText('14,70,369 is ODD — Couples = 2×k (EVEN)!', cx, ry + rh - 26);
        break;
      }
    }
  }
"""
