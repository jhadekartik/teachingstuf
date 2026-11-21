#!/usr/bin/env python3
"""
1920x1080 (1280x720 logical, 1.5x HiDPI) Pure Blackboard 3D & Story-Animated Engine for
Class 7 Maths (Ganita Prakash) - Chapter 2: Arithmetic Expressions.
- Pure #000000 black board, ZERO card/box borders around text.
- Full-Screen-to-Side Concept Diagram Animation on CONCEPT, EXAMPLE, ACTIVITY & SUMMARY slides.
- 36/36 unique question-specific 3D & animated story visuals (0 template reuse).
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
    ctx.font = '700 13px Inter, sans-serif';
    ctx.textAlign = 'right'; ctx.textBaseline = 'bottom';
    ctx.fillText('jhadekartik', W - 16, H - 10);
    ctx.restore();
  }

  function drawDivider(ctx) {
    ctx.save();
    ctx.strokeStyle = 'rgba(255,255,255,0.16)';
    ctx.lineWidth = 1.5;
    ctx.setLineDash([6, 6]);
    ctx.beginPath(); ctx.moveTo(724, 56); ctx.lineTo(724, H - 16); ctx.stroke();
    ctx.restore();
  }

  function drawArrow(ctx, x1, y1, x2, y2, col, lw) {
    ctx.save();
    ctx.strokeStyle = col; ctx.fillStyle = col; ctx.lineWidth = lw || 2;
    ctx.beginPath(); ctx.moveTo(x1, y1); ctx.lineTo(x2, y2); ctx.stroke();
    const ang = Math.atan2(y2 - y1, x2 - x1), hl = 8;
    ctx.beginPath();
    ctx.moveTo(x2, y2);
    ctx.lineTo(x2 - hl * Math.cos(ang - 0.45), y2 - hl * Math.sin(ang - 0.45));
    ctx.lineTo(x2 - hl * Math.cos(ang + 0.45), y2 - hl * Math.sin(ang + 0.45));
    ctx.closePath(); ctx.fill();
    ctx.restore();
  }

  function drawStickPerson(ctx, x, y, sc, col, pose, name, sayText) {
    ctx.save();
    ctx.strokeStyle = col; ctx.fillStyle = col;
    ctx.lineWidth = 2.6 * sc; ctx.lineCap = 'round'; ctx.lineJoin = 'round';
    const r = 13 * sc;
    ctx.beginPath(); ctx.arc(x, y - 48 * sc, r, 0, Math.PI * 2);
    ctx.fillStyle = '#070b14'; ctx.fill(); ctx.stroke();
    ctx.fillStyle = col;
    ctx.beginPath();
    ctx.arc(x - 4 * sc, y - 51 * sc, 1.7 * sc, 0, Math.PI * 2);
    ctx.arc(x + 4 * sc, y - 51 * sc, 1.7 * sc, 0, Math.PI * 2);
    ctx.fill();
    ctx.beginPath(); ctx.arc(x, y - 46 * sc, 5 * sc, 0.2, Math.PI - 0.2); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(x, y - 35 * sc); ctx.lineTo(x, y - 8 * sc); ctx.stroke();
    const wave = pose === 'wave' ? -16 * sc : 8 * sc;
    ctx.beginPath();
    ctx.moveTo(x, y - 30 * sc); ctx.lineTo(x - 16 * sc, y - 16 * sc);
    ctx.moveTo(x, y - 30 * sc); ctx.lineTo(x + 18 * sc, y - 30 * sc + wave);
    ctx.stroke();
    ctx.beginPath();
    ctx.moveTo(x, y - 8 * sc); ctx.lineTo(x - 12 * sc, y + 16 * sc);
    ctx.moveTo(x, y - 8 * sc); ctx.lineTo(x + 12 * sc, y + 16 * sc);
    ctx.stroke();
    if (name) {
      ctx.font = `700 ${Math.round(12 * sc)}px Inter, sans-serif`;
      ctx.fillStyle = col; ctx.textAlign = 'center';
      ctx.fillText(name, x, y + 32 * sc);
    }
    if (sayText) {
      ctx.font = `600 ${Math.round(11 * sc)}px Kalam, cursive`;
      ctx.fillStyle = '#f8fafc'; ctx.textAlign = 'center';
      ctx.fillText(sayText, x, y - 70 * sc);
    }
    ctx.restore();
  }

  function draw3DBox(ctx, x, y, w, h, d, cFront, cSide, cTop, strokeCol) {
    ctx.save();
    const dx = d * 0.65, dy = -d * 0.45;
    ctx.fillStyle = cTop;
    ctx.beginPath();
    ctx.moveTo(x, y); ctx.lineTo(x + dx, y + dy);
    ctx.lineTo(x + w + dx, y + dy); ctx.lineTo(x + w, y);
    ctx.closePath(); ctx.fill();
    if (strokeCol) { ctx.strokeStyle = strokeCol; ctx.lineWidth = 1.4; ctx.stroke(); }
    ctx.fillStyle = cSide;
    ctx.beginPath();
    ctx.moveTo(x + w, y); ctx.lineTo(x + w + dx, y + dy);
    ctx.lineTo(x + w + dx, y + h + dy); ctx.lineTo(x + w, y + h);
    ctx.closePath(); ctx.fill();
    if (strokeCol) { ctx.stroke(); }
    ctx.fillStyle = cFront;
    ctx.fillRect(x, y, w, h);
    if (strokeCol) { ctx.strokeRect(x, y, w, h); }
    ctx.restore();
  }

  function drawDiagram(ctx, slide, cx, cy, scale, tLocal) {
    const d = slide.diag || {};
    const p = clamp(tLocal / 2.2, 0, 1);
    const ep = easeOut(p);
    ctx.save();
    ctx.translate(cx, cy);
    ctx.scale(scale, scale);

    switch (d.type) {
      case 'mallika_lunch_3d': {
        const days = ['Mon','Tue','Wed','Thu','Fri'];
        days.forEach((dy, i) => {
          const tx = -140 + i * 70;
          draw3DBox(ctx, tx - 22, -20, 44, 24, 10, '#0ea5e9', '#0369a1', '#7dd3fc', '#38bdf8');
          ctx.fillStyle = '#fde047'; ctx.beginPath(); ctx.arc(tx, -38, 13, 0, Math.PI*2); ctx.fill();
          ctx.fillStyle = '#04070d'; ctx.font = '800 11px Inter, sans-serif'; ctx.textAlign = 'center';
          ctx.fillText('₹25', tx, -34);
          ctx.fillStyle = '#94a3b8'; ctx.fillText(dy, tx, 24);
        });
        ctx.fillStyle = '#4ade80'; ctx.font = '800 17px Inter, sans-serif'; ctx.textAlign = 'center';
        ctx.fillText('5 × ₹25 = ₹125!', 0, 72);
        break;
      }
      case 'balance_scale_q1': {
        ctx.strokeStyle = '#94a3b8'; ctx.lineWidth = 3;
        ctx.beginPath(); ctx.moveTo(0, 80); ctx.lineTo(0, -35); ctx.moveTo(-135, -35); ctx.lineTo(135, -35); ctx.stroke();
        draw3DBox(ctx, -165, -25, 65, 36, 10, '#38bdf8', '#0284c7', '#7dd3fc', '#38bdf8');
        draw3DBox(ctx, 100, -25, 65, 36, 10, '#4ade80', '#16a34a', '#86efac', '#4ade80');
        ctx.fillStyle = '#04070d'; ctx.font = '800 14px Inter, sans-serif'; ctx.textAlign = 'center';
        ctx.fillText('13+4', -132, -2); ctx.fillText('11+6', 132, -2);
        ctx.fillStyle = '#fde047'; ctx.font = '800 16px Inter, sans-serif';
        ctx.fillText('LHS = RHS (= 17)', 0, -60);
        break;
      }
      case 'ascending_stones_q2': {
        const vals = [['120÷3','40'],['67−20','47'],['67−19','48'],['5×11','55'],['35+25','60']];
        vals.forEach(([ex, v], i) => {
          const sx = -140 + i * 70, sy = 55 - i * 24;
          draw3DBox(ctx, sx - 26, sy, 52, 22, 10, '#1e293b', '#0f172a', '#334155', i===4?'#4ade80':'#38bdf8');
          ctx.fillStyle = '#fde047'; ctx.font = '700 11px Inter, sans-serif'; ctx.textAlign = 'center';
          ctx.fillText(ex, sx, sy - 8);
          ctx.fillStyle = '#f8fafc'; ctx.fillText(v, sx, sy + 15);
        });
        break;
      }
      case 'raja_joy_add_marbles': {
        draw3DBox(ctx, -155, -35, 95, 50, 14, '#0ea5e9', '#0369a1', '#38bdf8', '#7dd3fc');
        draw3DBox(ctx, 45, -35, 95, 50, 14, '#16a34a', '#15803d', '#4ade80', '#86efac');
        ctx.fillStyle = '#f8fafc'; ctx.font = '800 13px Inter, sans-serif'; ctx.textAlign = 'center';
        ctx.fillText('Raja: 1022+125', -107, -50); ctx.fillText('Joy: 1022+125', 93, -50);
        ctx.fillStyle = '#fde047'; ctx.beginPath(); ctx.arc(-107, 45, 11, 0, Math.PI*2); ctx.fill();
        for (let i = 0; i < 3; i++) {
          ctx.fillStyle = '#4ade80'; ctx.beginPath(); ctx.arc(65 + i * 28, 45, 11, 0, Math.PI*2); ctx.fill();
        }
        ctx.fillStyle = '#4ade80'; ctx.font = '800 15px Inter, sans-serif';
        ctx.fillText('Joy +3 > Raja +1 → Joy +2 more!', 0, 92);
        break;
      }
      case 'raja_joy_sub_marbles': {
        draw3DBox(ctx, -145, -35, 90, 46, 12, '#0ea5e9', '#0369a1', '#38bdf8', '#7dd3fc');
        draw3DBox(ctx, 45, -35, 90, 46, 12, '#a855f7', '#7e22ce', '#c084fc', '#d8b4fe');
        ctx.fillStyle = '#fde047'; ctx.font = '800 14px Inter, sans-serif'; ctx.textAlign = 'center';
        ctx.fillText('Raja: 112 + 1 − 24 − 1', -100, 42);
        ctx.fillText('Joy: 112 − 24', 90, 42);
        ctx.fillStyle = '#4ade80'; ctx.font = '800 16px Inter, sans-serif';
        ctx.fillText('+1 and −1 cancel → EQUAL (= 88)!', 0, 88);
        break;
      }
      case 'compare_abc_arrows': {
        ctx.textAlign = 'center'; ctx.font = '800 16px Inter, sans-serif';
        ctx.fillStyle = '#38bdf8'; ctx.fillText('245+289 → 246+285 (+1, −4 = −3)', 0, -55);
        ctx.fillStyle = '#4ade80'; ctx.fillText('273−145 = 272−144 (both −1!)', 0, 0);
        ctx.fillStyle = '#fde047'; ctx.fillText('364+587 < 363+589 (−1, +2 = +1)', 0, 55);
        break;
      }
      case 'compare_de_arrows': {
        ctx.textAlign = 'center'; ctx.font = '800 17px Inter, sans-serif';
        ctx.fillStyle = '#38bdf8'; ctx.fillText('124 + 245  <  129 + 245 (+5 on RHS)', 0, -30);
        ctx.fillStyle = '#4ade80'; ctx.fillText('213 − 77  <  214 − 76 (+1 start, −1 less lost!)', 0, 35);
        break;
      }
      case 'mallesh_marbles_3d': {
        // 30 loose marbles cluster + 5 bags of 4
        for (let i = 0; i < 15; i++) {
          ctx.fillStyle = '#38bdf8'; ctx.beginPath();
          ctx.arc(-155 + (i % 5) * 18, -30 + Math.floor(i / 5) * 18, 6, 0, Math.PI*2); ctx.fill();
        }
        ctx.fillStyle = '#f8fafc'; ctx.font = '700 13px Inter, sans-serif'; ctx.textAlign = 'center';
        ctx.fillText('30 loose', -120, 40);
        for (let b = 0; b < 5; b++) {
          draw3DBox(ctx, -20 + b * 40, -25, 28, 34, 8, '#fbbf24', '#d97706', '#fde68a', '#fbbf24');
          ctx.fillStyle = '#04070d'; ctx.font = '800 12px Inter, sans-serif';
          ctx.fillText('4', -6 + b * 40, -3);
        }
        ctx.fillStyle = '#4ade80'; ctx.font = '800 16px Inter, sans-serif';
        ctx.fillText('30 + (5 × 4) = 50 marbles!', 0, 75);
        break;
      }
      case 'irfan_shop_change_3d': {
        draw3DBox(ctx, -155, -45, 80, 44, 10, '#16a34a', '#15803d', '#4ade80', '#86efac');
        ctx.fillStyle = '#f8fafc'; ctx.font = '800 16px Inter, sans-serif'; ctx.textAlign = 'center';
        ctx.fillText('₹100', -115, -18);
        drawArrow(ctx, -60, -22, -10, -22, '#fde047', 2.5);
        draw3DBox(ctx, 5, -55, 55, 34, 8, '#38bdf8', '#0284c7', '#7dd3fc', '#38bdf8');
        draw3DBox(ctx, 85, -55, 55, 34, 8, '#f59e0b', '#d97706', '#fde68a', '#fbbf24');
        ctx.fillStyle = '#04070d'; ctx.font = '800 12px Inter, sans-serif';
        ctx.fillText('₹15', 32, -34); ctx.fillText('₹56', 112, -34);
        ctx.fillStyle = '#4ade80'; ctx.font = '800 17px Inter, sans-serif';
        ctx.fillText('Change = 100 − (15 + 56) = ₹29!', 0, 58);
        break;
      }
      case 'terms_tokens_inverse': {
        for (let i = 0; i < 4; i++) {
          ctx.fillStyle = '#4ade80'; ctx.beginPath(); ctx.arc(-115 + i * 30, -30, 11, 0, Math.PI*2); ctx.fill();
          ctx.fillStyle = '#ef4444'; ctx.beginPath(); ctx.arc(-115 + i * 30, 15, 11, 0, Math.PI*2); ctx.fill();
          ctx.fillStyle = '#04070d'; ctx.font = '800 14px Inter, sans-serif'; ctx.textAlign = 'center';
          ctx.fillText('+', -115 + i * 30, -25); ctx.fillText('−', -115 + i * 30, 20);
        }
        ctx.fillStyle = '#fde047'; ctx.font = '800 15px Inter, sans-serif'; ctx.textAlign = 'center';
        ctx.fillText('Zero Pairs Cancel!  18 − 10 = 18 + (−10)', 0, 72);
        break;
      }
      case 'terms_table_bubbles': {
        const ts = ['23', '−2×4', '16'];
        ts.forEach((t, i) => {
          ctx.strokeStyle = i===1?'#f59e0b':'#38bdf8'; ctx.lineWidth = 2.5;
          ctx.beginPath(); ctx.ellipse(-105 + i * 105, -10, 42, 24, 0, 0, Math.PI*2); ctx.stroke();
          ctx.fillStyle = '#f8fafc'; ctx.font = '800 16px Inter, sans-serif'; ctx.textAlign = 'center';
          ctx.fillText(t, -105 + i * 105, -5);
        });
        ctx.fillStyle = '#fde047'; ctx.font = '800 18px Inter, sans-serif';
        ctx.fillText('+', -52, -5); ctx.fillText('+', 52, -5);
        ctx.fillStyle = '#4ade80'; ctx.font = '700 14px Inter, sans-serif';
        ctx.fillText('23 − 2×4 + 16 = 23 + (−2×4) + 16', 0, 58);
        break;
      }
      case 'madhu_drone_3d': {
        // 3D Terrace + Flying Quadcopter Drone
        draw3DBox(ctx, -140, 60, 280, 26, 18, '#334155', '#1e293b', '#475569', '#64748b');
        const droneY = 40 - 110 * ep + 45 * Math.max(0, (ep - 0.5) * 2);
        ctx.strokeStyle = '#38bdf8'; ctx.lineWidth = 3;
        ctx.beginPath(); ctx.moveTo(-28, droneY); ctx.lineTo(28, droneY); ctx.stroke();
        ctx.fillStyle = '#fde047'; ctx.beginPath(); ctx.ellipse(0, droneY, 12, 6, 0, 0, Math.PI*2); ctx.fill();
        ctx.strokeStyle = '#4ade80'; ctx.lineWidth = 2;
        ctx.beginPath(); ctx.moveTo(-38, droneY - 6); ctx.lineTo(-18, droneY - 6);
        ctx.moveTo(18, droneY - 6); ctx.lineTo(38, droneY - 6); ctx.stroke();
        ctx.fillStyle = '#4ade80'; ctx.font = '800 15px Inter, sans-serif'; ctx.textAlign = 'center';
        ctx.fillText('6 + (−4) = (−4) + 6 = +2 m above terrace!', 0, -95);
        break;
      }
      case 'grouping_tokens_3d': {
        ctx.textAlign = 'center'; ctx.font = '800 16px Inter, sans-serif';
        ctx.fillStyle = '#38bdf8'; ctx.fillText('(−7 + 10) + (−11) = 3 + (−11) = −8', 0, -40);
        ctx.fillStyle = '#fde047'; ctx.fillText('−7 + (10 + −11) = −7 + (−1) = −8', 0, 10);
        ctx.fillStyle = '#4ade80'; ctx.fillText('Associative Property: Same Sum!', 0, 62);
        break;
      }
      case 'eval_terms_pipeline': {
        const st = ['1. Brackets ()', '2. Terms × ÷', '3. Add +'];
        st.forEach((s, i) => {
          ctx.fillStyle = i===0?'#fde047':(i===1?'#38bdf8':'#4ade80');
          ctx.font = '800 15px Inter, sans-serif'; ctx.textAlign = 'center';
          ctx.fillText(s, -115 + i * 115, -15);
          if (i < 2) drawArrow(ctx, -60 + i * 115, -20, -45 + i * 115, -20, '#f8fafc', 2);
        });
        ctx.fillStyle = '#f8fafc'; ctx.font = '700 15px Inter, sans-serif';
        ctx.fillText('5×(3+2) + 7×8 + 3 = 25 + 56 + 3 = 84', 0, 48);
        break;
      }
      case 'manasa_socks_shoes_stick': {
        drawStickPerson(ctx, -100, 10, 0.9, '#4ade80', 'wave', 'Hat & Shoes', 'Same either way!');
        drawStickPerson(ctx, 100, 10, 0.9, '#f59e0b', 'think', 'Socks & Shoes', 'Order MATTERS!');
        ctx.fillStyle = '#38bdf8'; ctx.font = '800 14px Inter, sans-serif'; ctx.textAlign = 'center';
        ctx.fillText('11,749 + 9,055 = 20,804 (No restart needed!)', 0, 88);
        break;
      }
      case 'dosa_fire_mountain_stick': {
        for (let g = 0; g < 6; g++) {
          const gx = -125 + (g % 3) * 100, gy = -45 + Math.floor(g / 3) * 55;
          ctx.strokeStyle = '#38bdf8'; ctx.lineWidth = 1.6;
          ctx.beginPath(); ctx.arc(gx, gy, 20, 0, Math.PI*2); ctx.stroke();
          ctx.fillStyle = '#fde047'; ctx.font = '800 13px Inter, sans-serif'; ctx.textAlign = 'center';
          ctx.fillText('5', gx, gy + 5);
        }
        ctx.fillStyle = '#f59e0b'; ctx.font = '800 15px Inter, sans-serif';
        ctx.fillText('+ 3 out = 6×5 + 3 = 33 kids!', 0, 72);
        break;
      }
      case 'cubes_5x2_vs_2x5p3_3d': {
        // Left: 5 cols of 2 green + 3 red
        for (let c = 0; c < 5; c++) {
          draw3DBox(ctx, -165 + c * 22, 20, 16, 16, 6, '#4ade80', '#16a34a', '#86efac', '#4ade80');
          draw3DBox(ctx, -165 + c * 22, 0, 16, 16, 6, '#4ade80', '#16a34a', '#86efac', '#4ade80');
        }
        for (let r = 0; r < 3; r++) {
          draw3DBox(ctx, -50, 20 - r * 20, 16, 16, 6, '#ef4444', '#b91c1c', '#fca5a5', '#ef4444');
        }
        // Right: 2 cols of (5 yellow + 3 blue)
        for (let c = 0; c < 2; c++) {
          for (let r = 0; r < 3; r++) draw3DBox(ctx, 55 + c * 26, 20 - r * 18, 18, 15, 6, '#38bdf8', '#0284c7', '#7dd3fc', '#38bdf8');
          for (let r = 3; r < 8; r++) draw3DBox(ctx, 55 + c * 26, 20 - r * 18, 18, 15, 6, '#fbbf24', '#d97706', '#fde68a', '#fbbf24');
        }
        ctx.fillStyle = '#f8fafc'; ctx.font = '700 13px Inter, sans-serif'; ctx.textAlign = 'center';
        ctx.fillText('5×2 + 3 = 13', -105, 68); ctx.fillText('2×(5+3) = 16', 78, 68);
        break;
      }
      case 'fig_p34_q1_terms': {
        ctx.textAlign = 'center'; ctx.font = '800 15px Inter, sans-serif';
        ctx.fillStyle = '#38bdf8'; ctx.fillText('28−7+8 = 29  |  39−2×6+11 = 38', 0, -40);
        ctx.fillStyle = '#fde047'; ctx.fillText('48 − 10×2 + 16÷2 = 48 − 20 + 8 = 36', 0, 10);
        ctx.fillStyle = '#4ade80'; ctx.fillText('6×3 − 4×8×5 = 18 − 160 = −142', 0, 60);
        break;
      }
      case 'coins_metro_3d': {
        // 3D Gold Coin Stack + Metro Train
        for (let i = 0; i < 6; i++) {
          ctx.fillStyle = '#fbbf24'; ctx.beginPath(); ctx.ellipse(-105, 40 - i * 10, 26, 8, 0, 0, Math.PI*2); ctx.fill();
        }
        draw3DBox(ctx, 20, -25, 130, 44, 14, '#38bdf8', '#0284c7', '#7dd3fc', '#38bdf8');
        ctx.fillStyle = '#04070d'; ctx.font = '800 13px Inter, sans-serif'; ctx.textAlign = 'center';
        ctx.fillText('METRO ₹40/₹20', 85, 0);
        ctx.fillStyle = '#4ade80'; ctx.font = '700 14px Inter, sans-serif';
        ctx.fillText('Coins: 250  |  Metro: ₹220 & ₹240', 0, 82);
        break;
      }
      case 'window_cat_height_3d': {
        // 3D Window with 2 borders, 6 grills, 7 gaps
        draw3DBox(ctx, -65, -105, 130, 200, 12, 'rgba(56,189,248,0.12)', 'rgba(14,165,233,0.22)', 'rgba(125,211,252,0.25)', '#f59e0b');
        for (let g = 0; g < 6; g++) {
          ctx.fillStyle = '#94a3b8'; ctx.fillRect(-58, -75 + g * 26, 116, 6);
        }
        ctx.fillStyle = '#fbbf24'; ctx.beginPath(); ctx.arc(0, 74, 12, 0, Math.PI*2); ctx.fill();
        ctx.fillStyle = '#4ade80'; ctx.font = '800 14px Inter, sans-serif'; ctx.textAlign = 'center';
        ctx.fillText('7×5 + 6×2 + 2×3 = 53 cm!', 0, 122);
        break;
      }
      case 'brackets_minus_flip_gate': {
        ctx.textAlign = 'center'; ctx.font = '800 18px Inter, sans-serif';
        ctx.fillStyle = '#f59e0b'; ctx.fillText('− ( +b  −c )', -90, -20);
        drawArrow(ctx, -20, -26, 30, -26, '#fde047', 3);
        ctx.fillStyle = '#4ade80'; ctx.fillText('− b  + c', 95, -20);
        ctx.fillStyle = '#38bdf8'; ctx.font = '700 14px Inter, sans-serif';
        ctx.fillText('500 − (250 − 100) = 500 − 250 + 100 = 350', 0, 48);
        break;
      }
      case 'tinker_terms_sliders': {
        ctx.textAlign = 'center'; ctx.font = '800 16px Inter, sans-serif';
        ctx.fillStyle = '#38bdf8'; ctx.fillText('53 + (−16) = 37', 0, -55);
        ctx.fillStyle = '#4ade80'; ctx.fillText('54 + (−16) = 38 (+1)  |  53 + (−15) = 38 (+1)', 0, -10);
        ctx.fillStyle = '#fde047'; ctx.fillText('−87 + (−16) = −103  →  −97 + (−26) = −123', 0, 45);
        break;
      }
      case 'fig_p37_q1_q2_brackets': {
        ctx.textAlign = 'center'; ctx.font = '800 16px Inter, sans-serif';
        ctx.fillStyle = '#38bdf8'; ctx.fillText('27 − (8 + 3) = 27 − 8 − 3', 0, -40);
        ctx.fillStyle = '#fde047'; ctx.fillText('27 − (8 − 3) = 27 − 8 + 3', 0, 5);
        ctx.fillStyle = '#4ade80'; ctx.fillText('14 − (−12 − 10) = 14 + 12 + 10 = 36', 0, 50);
        break;
      }
      case 'fig_p37_q3_q4_q5': {
        ctx.textAlign = 'center'; ctx.font = '800 15px Inter, sans-serif';
        ctx.fillStyle = '#38bdf8'; ctx.fillText('16 − (8−3) = 11  ≠  (16−8) − 3 = 5', 0, -40);
        ctx.fillStyle = '#4ade80'; ctx.fillText('34 − (9 + 12) = 13  |  (56−14) − 8 = 34', 0, 10);
        ctx.fillStyle = '#fde047'; ctx.fillText('−22 − (12 + 10) + 22 = −22', 0, 55);
        break;
      }
      case 'jasoda_9_trick_scale': {
        ctx.strokeStyle = '#38bdf8'; ctx.lineWidth = 2.5;
        ctx.beginPath(); ctx.moveTo(-165, 10); ctx.lineTo(165, 10); ctx.stroke();
        // Jump -10 then +1
        ctx.strokeStyle = '#f59e0b'; ctx.beginPath(); ctx.moveTo(120, 10); ctx.quadraticCurveTo(0, -65, -120, 10); ctx.stroke();
        ctx.strokeStyle = '#4ade80'; ctx.beginPath(); ctx.moveTo(-120, 10); ctx.quadraticCurveTo(-100, 42, -80, 10); ctx.stroke();
        ctx.fillStyle = '#fde047'; ctx.font = '800 15px Inter, sans-serif'; ctx.textAlign = 'center';
        ctx.fillText('36 − 9 = 36 − 10 + 1 = 27!', 0, 68);
        break;
      }
      case 'hotel_parade_3d_grid': {
        // 4 rows of 5 yellow + 3 rows of 5 green dots
        for (let r = 0; r < 7; r++) {
          for (let c = 0; c < 5; c++) {
            ctx.fillStyle = r < 3 ? '#4ade80' : '#fbbf24';
            ctx.beginPath(); ctx.arc(-60 + c * 30, -85 + r * 24, 7, 0, Math.PI*2); ctx.fill();
          }
        }
        ctx.fillStyle = '#38bdf8'; ctx.font = '800 15px Inter, sans-serif'; ctx.textAlign = 'center';
        ctx.fillText('(4 + 3) × 5 = 35 children!', 0, 98);
        break;
      }
      case 'distributive_area_split': {
        ctx.strokeStyle = '#38bdf8'; ctx.lineWidth = 2;
        ctx.strokeRect(-145, -50, 290, 80);
        ctx.beginPath(); ctx.moveTo(65, -50); ctx.lineTo(65, 30); ctx.stroke();
        ctx.fillStyle = '#4ade80'; ctx.font = '800 16px Inter, sans-serif'; ctx.textAlign = 'center';
        ctx.fillText('100 × 25 = 2500', -40, -5);
        ctx.fillStyle = '#f59e0b'; ctx.fillText('− 3×25', 105, -5);
        ctx.fillStyle = '#fde047'; ctx.fillText('(100 − 3) × 25 = 2,425', 0, 65);
        break;
      }
      case 'distributive_blanks_q1': {
        ctx.textAlign = 'center'; ctx.font = '800 16px Inter, sans-serif';
        ctx.fillStyle = '#38bdf8'; ctx.fillText('a × (b + c) = a×b + a×c', 0, -35);
        ctx.fillStyle = '#fde047'; ctx.fillText('a × (b − c) = a×b − a×c', 0, 15);
        ctx.fillStyle = '#4ade80'; ctx.fillText('All 16 blanks solved!', 0, 65);
        break;
      }
      case 'q2_q3_make14_scale': {
        ctx.textAlign = 'center'; ctx.font = '800 16px Inter, sans-serif';
        ctx.fillStyle = '#38bdf8'; ctx.fillText('2×(5+2) = 14  |  2×(3+4) = 14', 0, -30);
        ctx.fillStyle = '#4ade80'; ctx.fillText('7×(1+1) = 14  |  2×(6+1) = 14', 0, 25);
        break;
      }
      case 'tile_grids_48_56_3d': {
        // 3x3 4/8 grid on left + 4x4 5/6 circles on right
        const g1 = [[4,8,4],[8,4,8],[4,8,4]];
        for (let r = 0; r < 3; r++) for (let c = 0; c < 3; c++) {
          ctx.fillStyle = g1[r][c]===4 ? '#fde047' : '#38bdf8';
          ctx.fillRect(-165 + c * 36, -55 + r * 36, 30, 30);
          ctx.fillStyle = '#04070d'; ctx.font = '800 14px Inter, sans-serif'; ctx.textAlign = 'center';
          ctx.fillText(String(g1[r][c]), -150 + c * 36, -35 + r * 36);
        }
        const g2 = [[5,6,6,5],[6,5,5,6],[6,5,5,6],[5,6,6,5]];
        for (let r = 0; r < 4; r++) for (let c = 0; c < 4; c++) {
          ctx.fillStyle = g2[r][c]===5 ? '#38bdf8' : '#f43f5e';
          ctx.beginPath(); ctx.arc(45 + c * 32, -45 + r * 32, 13, 0, Math.PI*2); ctx.fill();
          ctx.fillStyle = '#04070d'; ctx.font = '800 12px Inter, sans-serif';
          ctx.fillText(String(g2[r][c]), 45 + c * 32, -41 + r * 32);
        }
        ctx.fillStyle = '#4ade80'; ctx.font = '800 14px Inter, sans-serif';
        ctx.fillText('Sum = 52', -110, 82); ctx.fillText('Sum = 88', 92, 82);
        break;
      }
      case 'mangoes_binu_savings_3d': {
        draw3DBox(ctx, -145, -25, 70, 48, 12, '#fbbf24', '#d97706', '#fde68a', '#fbbf24');
        draw3DBox(ctx, 55, -25, 70, 48, 12, '#4ade80', '#16a34a', '#86efac', '#4ade80');
        ctx.fillStyle = '#04070d'; ctx.font = '800 13px Inter, sans-serif'; ctx.textAlign = 'center';
        ctx.fillText('140 kg', -110, 4); ctx.fillText('₹96,000', 90, 4);
        ctx.fillStyle = '#f8fafc'; ctx.fillText('7×(9+11) Mangoes', -110, 52); ctx.fillText('12×8,000 Savings', 90, 52);
        break;
      }
      case 'snail_post_10cm_3d': {
        // 3D 10 cm Post + Animated Snail climbing
        draw3DBox(ctx, -18, -105, 36, 210, 14, '#334155', '#1e293b', '#475569', '#94a3b8');
        ctx.fillStyle = '#fbbf24'; ctx.beginPath(); ctx.arc(0, -118, 11, 0, Math.PI*2); ctx.fill();
        ctx.fillStyle = '#04070d'; ctx.font = '800 10px Inter, sans-serif'; ctx.textAlign = 'center'; ctx.fillText('★', 0, -114);
        const sy = 105 - 210 * ep;
        ctx.fillStyle = '#4ade80'; ctx.beginPath(); ctx.ellipse(-28, sy, 14, 9, 0, 0, Math.PI*2); ctx.fill();
        ctx.fillStyle = '#fde047'; ctx.font = '800 14px Inter, sans-serif';
        ctx.fillText('7×(3−2) + 3 = 10 cm → Day 8!', 0, 132);
        break;
      }
      case 'melvin_series_3d': {
        ctx.textAlign = 'center'; ctx.font = '800 16px Inter, sans-serif';
        ctx.fillStyle = '#38bdf8'; ctx.fillText('Melvin: (7 − 2) × 8 = 40 stories!', 0, -35);
        ctx.fillStyle = '#fde047'; ctx.fillText('(1−2)+(3−4)+(5−6)+(7−8)+(9−10) = −5', 0, 15);
        ctx.fillStyle = '#4ade80'; ctx.fillText('1−1+1−1+1−1+1−1+1−1 = 0', 0, 60);
        break;
      }
      case 'q4_compare_8pairs': {
        ctx.textAlign = 'center'; ctx.font = '800 15px Inter, sans-serif';
        ctx.fillStyle = '#38bdf8'; ctx.fillText('(a) =   (b) >   (c) <   (d) >', 0, -25);
        ctx.fillStyle = '#4ade80'; ctx.fillText('(e) =   (f) >   (g) =   (h) >', 0, 25);
        break;
      }
      case 'q5_q6_match_26': {
        ctx.textAlign = 'center'; ctx.font = '800 16px Inter, sans-serif';
        ctx.fillStyle = '#4ade80'; ctx.fillText('83−37−12 = 84−38−12 = −37+83−12', 0, -30);
        ctx.fillStyle = '#fde047'; ctx.fillText('26 = 5+(3×7) = (5×5)+1 = 52÷2', 0, 25);
        break;
      }
      case 'ch2_engineer_summary': {
        const items = ['a−b = a+(−b)', 'Commutative +', 'Associative +', '−(b+c) Flips', 'Distributive ×', 'Brackets First'];
        items.forEach((it, i) => {
          const ang = -Math.PI/2 + (i * Math.PI * 2) / 6;
          const ix = Math.cos(ang) * 135 * ep, iy = Math.sin(ang) * 95 * ep;
          drawArrow(ctx, 0, 0, ix * 0.72, iy * 0.72, '#38bdf8', 1.8);
          ctx.fillStyle = i % 2 === 0 ? '#fde047' : '#4ade80';
          ctx.font = '700 13px Inter, sans-serif'; ctx.textAlign = 'center';
          ctx.fillText(it, ix, iy);
        });
        ctx.fillStyle = '#f8fafc'; ctx.font = '800 16px Inter, sans-serif'; ctx.textAlign = 'center';
        ctx.fillText('CH 2 MASTERED!', 0, 5);
        break;
      }
      default: {
        ctx.fillStyle = '#38bdf8'; ctx.font = '700 16px Inter, sans-serif'; ctx.textAlign = 'center';
        ctx.fillText(slide.title || 'Visual', 0, 0);
      }
    }
    ctx.restore();
  }

  function renderSlide(ctx, slide, tLocal) {
    ctx.fillStyle = '#000000';
    ctx.fillRect(0, 0, W, H);
    drawTopBar(ctx, slide);
    drawWatermarks(ctx);

    const hasDiag = !!(slide.diag && slide.diag.type);
    const mode = (slide.mode || '').toUpperCase();
    const isConcept = (mode === 'CONCEPT' || mode === 'SUMMARY' || mode === 'ACTIVITY' || mode === 'EXAMPLE') && hasDiag;
    const firstRowT0 = (slide.rows && slide.rows.length > 0) ? slide.rows[0].t0 : 9999;

    let animBlend = 1;
    if (isConcept) {
      const introEnd = Math.min(firstRowT0, 3.0);
      if (tLocal < introEnd) animBlend = 0;
      else animBlend = easeOut(clamp((tLocal - introEnd) / 0.85, 0, 1));
    }

    if (hasDiag) {
      const dCx = isConcept ? (W / 2) * (1 - animBlend) + 995 * animBlend : 995;
      const dCy = isConcept ? 380 * (1 - animBlend) + 390 * animBlend : 390;
      const dScale = isConcept ? 1.25 * (1 - animBlend) + 1.0 * animBlend : 1.0;
      drawDiagram(ctx, slide, dCx, dCy, dScale, tLocal);
    }

    if (isConcept && animBlend < 0.05) return;

    ctx.save();
    if (isConcept) ctx.globalAlpha = animBlend;
    if (hasDiag) drawDivider(ctx);

    const maxW = hasDiag ? 678 : 1220;
    const x0 = 28;
    let y = 72;

    ctx.fillStyle = '#fbbf24';
    ctx.font = '700 22px Kalam, cursive';
    ctx.textAlign = 'left'; ctx.textBaseline = 'top';
    const tLines = wrapLines(ctx, slide.title, maxW);
    for (const ln of tLines) { ctx.fillText(ln, x0, y); y += 28; }

    if (slide.sub) {
      y += 2;
      ctx.fillStyle = '#94a3b8';
      ctx.font = '400 16px Kalam, cursive';
      const sLines = wrapLines(ctx, slide.sub, maxW);
      for (const ln of sLines) { ctx.fillText(ln, x0, y); y += 21; }
    }
    y += 12;

    const rows = slide.rows || [];
    const availH = H - y - 18;
    let sz = 20;
    let layout = null;
    while (sz >= 15) {
      let totalH = 0;
      const items = [];
      for (const rw of rows) {
        ctx.font = '700 12px Inter, sans-serif';
        const tagW = Math.max(94, ctx.measureText(rw.tag || '').width + 18);
        const textW = maxW - tagW - 8;
        ctx.font = `700 ${sz}px Kalam, cursive`;
        const lines = wrapLines(ctx, rw.text, textW);
        const lh = Math.round(sz * 1.32);
        const h = Math.max(lh, lines.length * lh) + 10;
        items.push({ rw, tagW, lines, lh, h });
        totalH += h;
      }
      if (totalH <= availH || sz === 15) { layout = items; break; }
      sz -= 1;
    }

    for (const it of layout) {
      const rw = it.rw;
      if (tLocal < rw.t0) break;
      const dur = Math.max(0.45, (rw.t1 - rw.t0) * 0.92);
      const frac = clamp((tLocal - rw.t0) / dur, 0, 1);

      ctx.fillStyle = rw.tagCol || '#38bdf8';
      ctx.font = '800 12px Inter, sans-serif';
      ctx.textAlign = 'left'; ctx.textBaseline = 'top';
      ctx.fillText(rw.tag, x0, y + 5);

      const fullStr = it.lines.join('\n');
      const visChars = Math.floor(fullStr.length * frac);
      let rem = visChars;
      let penX = x0 + it.tagW, penY = y;
      ctx.fillStyle = rw.col || '#f8fafc';
      ctx.font = `700 ${sz}px Kalam, cursive`;
      for (let li = 0; li < it.lines.length; li++) {
        const ln = it.lines[li];
        const slice = rem >= ln.length ? ln : ln.slice(0, Math.max(0, rem));
        if (slice.length > 0) {
          ctx.fillText(slice, x0 + it.tagW, y + li * it.lh);
          penX = x0 + it.tagW + ctx.measureText(slice).width + 4;
          penY = y + li * it.lh + sz * 0.55;
        }
        rem -= (ln.length + 1);
        if (rem < 0) break;
      }

      if (frac < 1 && frac > 0) {
        ctx.fillStyle = '#fbbf24';
        ctx.beginPath(); ctx.arc(penX, penY, 2.2, 0, Math.PI * 2); ctx.fill();
      }
      y += it.h;
    }
    ctx.restore();
  }

  function drawFrame(ctx, t) {
    let cur = SLIDES[0];
    for (const s of SLIDES) {
      if (t >= s.t0 && t <= s.t1) { cur = s; break; }
      if (t > s.t1) cur = s;
    }
    renderSlide(ctx, cur, Math.max(0, t - cur.t0));
  }

  window.EDIT = {
    D: TOTAL_DUR,
    SPANS: [[0, TOTAL_DUR]],
    draw: drawFrame,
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
