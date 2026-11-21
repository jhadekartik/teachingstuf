#!/usr/bin/env python3
"""
1920x1080 (1280x720 logical, 1.5x HiDPI) Pure Blackboard 3D + Stick-Template Engine for
Class 7 Maths (Ganita Prakash) - Chapter 1: Large Numbers Around Us.
- Pure #000000 black board, ZERO card/box borders around text.
- Full-Screen-to-Side Concept Diagram Animation on CONCEPT, ACTIVITY & SUMMARY slides.
- Stick-Template Characters (Roxie, Estu, Somu, Eshwarappa, Bappi), +1 Winding Path,
  3D Buildings/Monuments/Calculators/Coin-Stacks, and 7-Segment Toothpick Digits.
- 68/68 unique question-specific diagrams (0 template reuse).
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

  // --- Shared Visual Helpers (Pure #000000, Zero Card Boxes) ---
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
    ctx.lineWidth = 2.8 * sc; ctx.lineCap = 'round'; ctx.lineJoin = 'round';
    // Head
    const r = 14 * sc;
    ctx.beginPath(); ctx.arc(x, y - 52 * sc, r, 0, Math.PI * 2);
    ctx.fillStyle = '#070b14'; ctx.fill(); ctx.stroke();
    // Eyes & smile
    ctx.fillStyle = col;
    ctx.beginPath();
    ctx.arc(x - 4.5 * sc, y - 55 * sc, 1.8 * sc, 0, Math.PI * 2);
    ctx.arc(x + 4.5 * sc, y - 55 * sc, 1.8 * sc, 0, Math.PI * 2);
    ctx.fill();
    ctx.beginPath(); ctx.arc(x, y - 50 * sc, 5.5 * sc, 0.2, Math.PI - 0.2); ctx.stroke();
    // Body
    ctx.beginPath(); ctx.moveTo(x, y - 38 * sc); ctx.lineTo(x, y - 8 * sc); ctx.stroke();
    // Arms
    const wave = pose === 'wave' ? -18 * sc : (pose === 'think' ? -8 * sc : 8 * sc);
    ctx.beginPath();
    ctx.moveTo(x, y - 32 * sc); ctx.lineTo(x - 18 * sc, y - 18 * sc);
    ctx.moveTo(x, y - 32 * sc); ctx.lineTo(x + 20 * sc, y - 32 * sc + wave);
    ctx.stroke();
    // Legs
    ctx.beginPath();
    ctx.moveTo(x, y - 8 * sc); ctx.lineTo(x - 13 * sc, y + 18 * sc);
    ctx.moveTo(x, y - 8 * sc); ctx.lineTo(x + 13 * sc, y + 18 * sc);
    ctx.stroke();
    if (name) {
      ctx.font = `700 ${Math.round(13 * sc)}px Inter, sans-serif`;
      ctx.fillStyle = col; ctx.textAlign = 'center';
      ctx.fillText(name, x, y + 34 * sc);
    }
    if (sayText) {
      ctx.font = `600 ${Math.round(12 * sc)}px Kalam, cursive`;
      ctx.fillStyle = '#f8fafc'; ctx.textAlign = 'center';
      ctx.fillText(sayText, x, y - 76 * sc);
    }
    ctx.restore();
  }

  function draw3DBox(ctx, x, y, w, h, d, cFront, cSide, cTop, strokeCol) {
    ctx.save();
    const dx = d * 0.65, dy = -d * 0.45;
    // Top face
    ctx.fillStyle = cTop;
    ctx.beginPath();
    ctx.moveTo(x, y); ctx.lineTo(x + dx, y + dy);
    ctx.lineTo(x + w + dx, y + dy); ctx.lineTo(x + w, y);
    ctx.closePath(); ctx.fill();
    if (strokeCol) { ctx.strokeStyle = strokeCol; ctx.lineWidth = 1.4; ctx.stroke(); }
    // Side face
    ctx.fillStyle = cSide;
    ctx.beginPath();
    ctx.moveTo(x + w, y); ctx.lineTo(x + w + dx, y + dy);
    ctx.lineTo(x + w + dx, y + h + dy); ctx.lineTo(x + w, y + h);
    ctx.closePath(); ctx.fill();
    if (strokeCol) { ctx.stroke(); }
    // Front face
    ctx.fillStyle = cFront;
    ctx.fillRect(x, y, w, h);
    if (strokeCol) { ctx.strokeRect(x, y, w, h); }
    ctx.restore();
  }

  function draw3DBuilding(ctx, x, bottomY, w, totalH, floors, col, p) {
    const curH = totalH * easeOut(p);
    const y = bottomY - curH;
    draw3DBox(ctx, x, y, w, curH, 18, 'rgba(56,189,248,0.22)', 'rgba(14,165,233,0.36)', 'rgba(125,211,252,0.42)', col);
    ctx.save();
    const fH = totalH / floors;
    ctx.strokeStyle = 'rgba(255,255,255,0.25)'; ctx.lineWidth = 1;
    for (let i = 1; i < floors; i++) {
      const fy = bottomY - i * fH;
      if (fy > y + 2) {
        ctx.beginPath(); ctx.moveTo(x + 2, fy); ctx.lineTo(x + w - 2, fy); ctx.stroke();
        // Tiny lit window
        ctx.fillStyle = 'rgba(253,224,71,0.55)';
        ctx.fillRect(x + w * 0.25, fy + 2, w * 0.2, Math.max(2, fH * 0.55));
        ctx.fillRect(x + w * 0.58, fy + 2, w * 0.2, Math.max(2, fH * 0.55));
      }
    }
    ctx.restore();
  }

  function draw3DCalc(ctx, cx, cy, label, btnText, col, p) {
    ctx.save();
    const w = 130, h = 172, x = cx - w / 2, y = cy - h / 2;
    draw3DBox(ctx, x, y, w, h, 14, 'rgba(30,41,59,0.9)', 'rgba(15,23,42,0.95)', 'rgba(51,65,85,0.9)', col);
    // Screen
    ctx.fillStyle = '#0f172a';
    ctx.fillRect(x + 14, y + 16, w - 28, 34);
    ctx.strokeStyle = col; ctx.lineWidth = 1.2; ctx.strokeRect(x + 14, y + 16, w - 28, 34);
    ctx.fillStyle = '#4ade80'; ctx.font = '700 16px Inter, sans-serif';
    ctx.textAlign = 'right'; ctx.textBaseline = 'middle';
    ctx.fillText(label, x + w - 20, y + 33);
    // Big glowing button
    const pulse = 0.85 + 0.15 * Math.sin(p * Math.PI * 4);
    ctx.fillStyle = col;
    ctx.beginPath(); ctx.roundRect(x + 22, y + 68, w - 44, 52, 8); ctx.fill();
    ctx.fillStyle = '#04070d'; ctx.font = `800 ${Math.round(18 * pulse)}px Inter, sans-serif`;
    ctx.textAlign = 'center';
    ctx.fillText(btnText, cx, y + 94);
    // Stick eyes on top
    ctx.fillStyle = '#f8fafc';
    ctx.beginPath(); ctx.arc(cx - 14, y - 6, 6, 0, Math.PI * 2); ctx.arc(cx + 14, y - 6, 6, 0, Math.PI * 2); ctx.fill();
    ctx.fillStyle = '#04070d';
    ctx.beginPath(); ctx.arc(cx - 13, y - 6, 2.5, 0, Math.PI * 2); ctx.arc(cx + 15, y - 6, 2.5, 0, Math.PI * 2); ctx.fill();
    ctx.restore();
  }

  function draw7Seg(ctx, x, y, w, h, digit, col) {
    const map = {
      0:[1,1,1,1,1,1,0], 1:[0,1,1,0,0,0,0], 2:[1,1,0,1,1,0,1],
      3:[1,1,1,1,0,0,1], 4:[0,1,1,0,0,1,1], 5:[1,0,1,1,0,1,1],
      6:[1,0,1,1,1,1,1], 7:[1,1,1,0,0,0,0], 8:[1,1,1,1,1,1,1], 9:[1,1,1,1,0,1,1]
    };
    const s = map[digit] || map[0];
    const segs = [
      [x+4, y, x+w-4, y], [x+w, y+4, x+w, y+h/2-4], [x+w, y+h/2+4, x+w, y+h-4],
      [x+4, y+h, x+w-4, y+h], [x, y+h/2+4, x, y+h-4], [x, y+4, x, y+h/2-4], [x+4, y+h/2, x+w-4, y+h/2]
    ];
    ctx.save(); ctx.lineCap = 'round';
    segs.forEach((sg, i) => {
      ctx.strokeStyle = s[i] ? col : 'rgba(255,255,255,0.08)';
      ctx.lineWidth = s[i] ? 5 : 2;
      ctx.beginPath(); ctx.moveTo(sg[0], sg[1]); ctx.lineTo(sg[2], sg[3]); ctx.stroke();
    });
    ctx.restore();
  }

  function drawTownScene(ctx, cx, baseY, count, col, lbl, p) {
    ctx.save();
    const ep = easeOut(p);
    for (let i = 0; i < count; i++) {
      const hx = cx - ((count - 1) * 34) / 2 + i * 34;
      const hw = 24, hh = 26 * ep;
      ctx.fillStyle = 'rgba(56,189,248,0.16)';
      ctx.strokeStyle = col; ctx.lineWidth = 1.6;
      ctx.fillRect(hx - hw / 2, baseY - hh, hw, hh);
      ctx.strokeRect(hx - hw / 2, baseY - hh, hw, hh);
      // Pitched roof
      ctx.beginPath();
      ctx.moveTo(hx - hw / 2 - 4, baseY - hh);
      ctx.lineTo(hx, baseY - hh - 14 * ep);
      ctx.lineTo(hx + hw / 2 + 4, baseY - hh);
      ctx.closePath();
      ctx.fillStyle = col; ctx.globalAlpha = 0.35; ctx.fill();
      ctx.globalAlpha = 1; ctx.stroke();
    }
    ctx.fillStyle = '#f8fafc'; ctx.font = '700 13px Inter, sans-serif'; ctx.textAlign = 'center';
    ctx.fillText(lbl, cx, baseY + 20);
    ctx.restore();
  }

  function drawStatueOfUnity(ctx, cx, baseY, h, p) {
    ctx.save();
    const ep = easeOut(p), ch = h * ep;
    // Pedestal
    draw3DBox(ctx, cx - 22, baseY - ch * 0.24, 44, ch * 0.24, 12, '#78350f', '#451a03', '#b45309', '#fbbf24');
    // Statue body silhouette
    ctx.fillStyle = '#d97706'; ctx.strokeStyle = '#fde047'; ctx.lineWidth = 1.8;
    ctx.beginPath();
    ctx.moveTo(cx - 12, baseY - ch * 0.24);
    ctx.lineTo(cx - 15, baseY - ch * 0.72);
    ctx.lineTo(cx - 20, baseY - ch * 0.80);
    ctx.lineTo(cx - 7, baseY - ch * 0.84);
    ctx.lineTo(cx + 7, baseY - ch * 0.84);
    ctx.lineTo(cx + 18, baseY - ch * 0.78);
    ctx.lineTo(cx + 13, baseY - ch * 0.24);
    ctx.closePath(); ctx.fill(); ctx.stroke();
    // Head
    ctx.beginPath(); ctx.arc(cx, baseY - ch * 0.91, 9, 0, Math.PI * 2);
    ctx.fillStyle = '#fbbf24'; ctx.fill(); ctx.stroke();
    ctx.restore();
  }

  function drawWaterfall(ctx, cx, baseY, w, h, p) {
    ctx.save();
    const ep = easeOut(p), ch = h * ep;
    // Rocky cliff behind
    ctx.fillStyle = '#1e293b'; ctx.strokeStyle = '#64748b'; ctx.lineWidth = 1.6;
    ctx.beginPath();
    ctx.moveTo(cx - w / 2 - 12, baseY);
    ctx.lineTo(cx - w / 2, baseY - ch);
    ctx.lineTo(cx + w / 2, baseY - ch);
    ctx.lineTo(cx + w / 2 + 14, baseY);
    ctx.closePath(); ctx.fill(); ctx.stroke();
    // Flowing water streams
    for (let i = 0; i < 4; i++) {
      const sx = cx - w * 0.3 + i * (w * 0.2);
      ctx.strokeStyle = i % 2 === 0 ? '#38bdf8' : '#e0f2fe';
      ctx.lineWidth = i % 2 === 0 ? 6 : 3;
      ctx.beginPath(); ctx.moveTo(sx, baseY - ch + 6); ctx.lineTo(sx, baseY - 6); ctx.stroke();
    }
    // Splash mist at bottom
    ctx.fillStyle = 'rgba(186,230,253,0.45)';
    ctx.beginPath(); ctx.ellipse(cx, baseY - 4, w * 0.65, 10, 0, 0, Math.PI * 2); ctx.fill();
    ctx.restore();
  }

  function drawMountain(ctx, cx, baseY, w, h) {
    ctx.save();
    ctx.fillStyle = '#334155'; ctx.strokeStyle = '#94a3b8'; ctx.lineWidth = 1.8;
    ctx.beginPath();
    ctx.moveTo(cx - w / 2, baseY); ctx.lineTo(cx, baseY - h); ctx.lineTo(cx + w / 2, baseY);
    ctx.closePath(); ctx.fill(); ctx.stroke();
    // Snow cap
    ctx.fillStyle = '#f8fafc';
    ctx.beginPath();
    ctx.moveTo(cx, baseY - h);
    ctx.lineTo(cx - w * 0.17, baseY - h * 0.66);
    ctx.lineTo(cx - w * 0.05, baseY - h * 0.72);
    ctx.lineTo(cx + w * 0.06, baseY - h * 0.65);
    ctx.lineTo(cx + w * 0.17, baseY - h * 0.66);
    ctx.closePath(); ctx.fill();
    ctx.restore();
  }

  function drawEagle(ctx, cx, cy) {
    ctx.save(); ctx.strokeStyle = '#fbbf24'; ctx.lineWidth = 3; ctx.lineCap = 'round';
    ctx.beginPath();
    ctx.moveTo(cx - 26, cy - 6); ctx.quadraticCurveTo(cx - 12, cy - 18, cx, cy - 4);
    ctx.quadraticCurveTo(cx + 12, cy - 18, cx + 26, cy - 6);
    ctx.stroke();
    ctx.fillStyle = '#f8fafc'; ctx.beginPath(); ctx.arc(cx, cy - 2, 4, 0, Math.PI * 2); ctx.fill();
    ctx.restore();
  }

  function drawPlane(ctx, cx, cy) {
    ctx.save(); ctx.fillStyle = '#4ade80'; ctx.strokeStyle = '#86efac'; ctx.lineWidth = 1.5;
    ctx.beginPath();
    ctx.ellipse(cx, cy, 24, 6, 0, 0, Math.PI * 2); ctx.fill(); ctx.stroke();
    ctx.beginPath();
    ctx.moveTo(cx - 4, cy); ctx.lineTo(cx - 14, cy - 16); ctx.lineTo(cx + 4, cy);
    ctx.moveTo(cx - 4, cy); ctx.lineTo(cx - 14, cy + 16); ctx.lineTo(cx + 4, cy);
    ctx.fill();
    ctx.restore();
  }

  function drawPlaceCols(ctx, cx, cy, numStr, groups, col) {
    ctx.save();
    ctx.font = '800 28px Inter, sans-serif'; ctx.textAlign = 'center';
    ctx.fillStyle = col; ctx.fillText(numStr, cx, cy - 28);
    ctx.font = '700 13px Inter, sans-serif';
    let gx = cx - ((groups.length - 1) * 90) / 2;
    groups.forEach(([val, lbl], i) => {
      const c = i % 2 === 0 ? '#38bdf8' : '#fde047';
      ctx.fillStyle = c; ctx.fillText(val, gx, cy + 16);
      ctx.fillStyle = '#94a3b8'; ctx.fillText(lbl, gx, cy + 38);
      gx += 90;
    });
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
      case 'stick_rice_story': {
        drawStickPerson(ctx, -120, 20, 1.0, '#38bdf8', 'wave', 'Roxie', '2/day = 73,000');
        drawStickPerson(ctx, 120, 20, 1.0, '#fbbf24', 'think', 'Estu', '100 yrs = 36,500 d');
        drawArrow(ctx, -60, 75, 60, 75, '#4ade80', 2.5);
        ctx.fillStyle = '#4ade80'; ctx.font = '800 17px Inter, sans-serif'; ctx.textAlign = 'center';
        ctx.fillText('3/day × 36,500 = 1,09,500 > 1,00,000!', 0, 105);
        break;
      }
      case 'digit_ladder_winding': {
        // Selection 0: +1 Digit Ladder & Winding Path
        const rungs = ['999 → 1,000', '9,999 → 10,000', '99,999 → 1,00,000'];
        ctx.font = '700 15px Inter, sans-serif'; ctx.textAlign = 'center';
        rungs.forEach((txt, i) => {
          const ry = -110 + i * 38;
          ctx.fillStyle = i === 2 ? '#4ade80' : '#38bdf8';
          ctx.fillText(txt, 0, ry);
          if (i < 2) drawArrow(ctx, 95, ry - 4, 95, ry + 30, '#fbbf24', 2);
        });
        ctx.fillStyle = '#fbbf24'; ctx.font = '700 12px Inter, sans-serif';
        ctx.fillText('+1', 112, -92); ctx.fillText('+1', 112, -54);
        // Winding path below
        const pts = [[-160, 20], [-65, 42], [35, 20], [135, 42], [90, 82], [-10, 82], [-115, 82], [-140, 124], [-35, 124], [80, 124]];
        const nums = ['99,995','99,996','99,997','99,998','99,999','1,00,000','1,00,001','1,00,002','1,00,003','1,00,004'];
        const showN = Math.max(2, Math.round(ep * pts.length));
        for (let i = 0; i < showN; i++) {
          const [px, py] = pts[i];
          if (i < showN - 1) drawArrow(ctx, px, py, pts[i+1][0], pts[i+1][1], '#38bdf8', 1.6);
          ctx.fillStyle = i === 5 ? '#4ade80' : '#fde047';
          ctx.font = '700 12px Inter, sans-serif';
          ctx.fillText(nums[i], px, py - 8);
        }
        break;
      }
      case 'chintamani_2011_scale': {
        drawTownScene(ctx, -70, 30, 4, '#38bdf8', 'Chintamani 2011: 75,000', p);
        // 1 Lakh milestone signpost
        ctx.strokeStyle = '#fde047'; ctx.lineWidth = 2.5;
        ctx.beginPath(); ctx.moveTo(115, 35); ctx.lineTo(115, -55); ctx.stroke();
        ctx.fillStyle = '#fde047'; ctx.font = '800 14px Inter, sans-serif'; ctx.textAlign = 'center';
        ctx.fillText('1,00,000', 115, -68);
        drawArrow(ctx, 20, -10, 100, -10, '#4ade80', 2);
        ctx.fillStyle = '#4ade80'; ctx.font = '800 16px Inter, sans-serif';
        ctx.fillText('Short by 25,000!', 0, 92);
        break;
      }
      case 'chintamani_2024_scale': {
        drawTownScene(ctx, 0, 30, 6, '#4ade80', 'Chintamani 2024: 1,06,000', p);
        drawStickPerson(ctx, -150, 20, 0.55, '#fde047', 'wave', '+6,000');
        drawStickPerson(ctx, 150, 20, 0.55, '#fde047', 'wave', 'New');
        ctx.fillStyle = '#fde047'; ctx.font = '800 16px Inter, sans-serif'; ctx.textAlign = 'center';
        ctx.fillText('Crossed 1 Lakh by +6,000!', 0, 92);
        break;
      }
      case 'chintamani_growth_3d': {
        drawTownScene(ctx, -95, 35, 3, '#38bdf8', '2011: 75,000', p);
        drawArrow(ctx, -20, -5, 25, -5, '#fde047', 2.5);
        drawTownScene(ctx, 105, 35, 5, '#4ade80', '2024: 1,06,000', p);
        ctx.fillStyle = '#fde047'; ctx.font = '800 16px Inter, sans-serif'; ctx.textAlign = 'center';
        ctx.fillText('Town Grew by +31,000 People!', 0, -82);
        break;
      }
      case 'building_statue_waterfall_3d': {
        drawStickPerson(ctx, -195, 105, 0.45, '#fde047', 'wave', 'Somu 1m');
        draw3DBuilding(ctx, -165, 110, 42, 40, 10, '#38bdf8', p);
        drawStatueOfUnity(ctx, -35, 110, 125, p);
        drawWaterfall(ctx, 115, 110, 80, 210, p);
        ctx.fillStyle = '#f8fafc'; ctx.font = '700 13px Inter, sans-serif'; ctx.textAlign = 'center';
        ctx.fillText('Building 40m', -144, 132);
        ctx.fillText('Statue 180m', -35, 132);
        ctx.fillText('Waterfall 450m', 115, 132);
        break;
      }
      case 'statue_vs_building_3d': {
        draw3DBuilding(ctx, -105, 100, 44, 48, 10, '#38bdf8', p);
        drawStatueOfUnity(ctx, 70, 100, 195, p);
        drawArrow(ctx, -25, 52, -25, -95, '#4ade80', 2);
        ctx.fillStyle = '#4ade80'; ctx.font = '800 15px Inter, sans-serif'; ctx.textAlign = 'center';
        ctx.fillText('180 − 40 = 140 m taller!', -10, -112);
        break;
      }
      case 'waterfall_vs_building_3d': {
        draw3DBuilding(ctx, -115, 110, 42, 32, 10, '#38bdf8', p);
        drawWaterfall(ctx, 75, 110, 90, 215, p);
        drawArrow(ctx, -35, 75, -35, -100, '#4ade80', 2);
        ctx.fillStyle = '#4ade80'; ctx.font = '800 15px Inter, sans-serif'; ctx.textAlign = 'center';
        ctx.fillText('450 − 40 = 410 m taller!', 0, -122);
        break;
      }
      case 'waterfall_floors_3d': {
        draw3DBuilding(ctx, -85, 110, 46, 205, 28, '#4ade80', p);
        drawWaterfall(ctx, 80, 110, 86, 205, p);
        ctx.fillStyle = '#fde047'; ctx.font = '800 15px Inter, sans-serif'; ctx.textAlign = 'center';
        ctx.fillText('450 ÷ 4 = 112.5 ≈ 113 floors!', 0, -118);
        break;
      }
      case 'stick_roxie_estu_lakh': {
        drawStickPerson(ctx, -125, 15, 1.0, '#38bdf8', 'wave', 'Roxie (HUGE)', '274 yrs | 38 km line');
        drawStickPerson(ctx, 125, 15, 1.0, '#fbbf24', 'think', 'Estu (TINY)', 'Stadium | 1L hairs | Eggs');
        ctx.fillStyle = '#4ade80'; ctx.font = '800 15px Inter, sans-serif'; ctx.textAlign = 'center';
        ctx.fillText('Size depends on context!', 0, 95);
        break;
      }
      case 'indian_comma_3222': {
        drawPlaceCols(ctx, 0, -10, '12 , 78 , 830', [['12','Lakhs (2)'],['78','Thousands (2)'],['830','Ones (3)']], '#fde047');
        ctx.fillStyle = '#4ade80'; ctx.font = '700 14px Inter, sans-serif'; ctx.textAlign = 'center';
        ctx.fillText('← Count 3, then 2, then 2 ←', 0, 68);
        break;
      }
      case 'pv_words_300600': {
        drawPlaceCols(ctx, 0, 0, '3 , 00 , 600', [['3','Lakh'],['00','Thousand'],['600','Ones']], '#38bdf8');
        break;
      }
      case 'pv_words_504085': {
        drawPlaceCols(ctx, 0, 0, '5 , 04 , 085', [['5','Lakh'],['04','Thousand'],['085','Ones']], '#4ade80');
        break;
      }
      case 'pv_words_2730000_7053138': {
        drawPlaceCols(ctx, 0, -45, '27 , 30 , 000', [['27','Lakh'],['30','Thousand'],['000','Ones']], '#38bdf8');
        drawPlaceCols(ctx, 0, 55, '70 , 53 , 138', [['70','Lakh'],['53','Thousand'],['138','Ones']], '#4ade80');
        break;
      }
      case 'pv_figures_123456': {
        drawPlaceCols(ctx, 0, -45, '1 , 23 , 456', [['1','Lakh'],['23','Th'],['456','Ones']], '#38bdf8');
        drawPlaceCols(ctx, 0, 55, '4 , 07 , 704', [['4','Lakh'],['07','Th (pad 0!)'],['704','Ones']], '#fde047');
        break;
      }
      case 'pv_figures_5005050': {
        drawPlaceCols(ctx, 0, -45, '50 , 05 , 050', [['50','Lakh'],['05','Th'],['050','Ones']], '#4ade80');
        drawPlaceCols(ctx, 0, 55, '10 , 00 , 235', [['10','Lakh'],['00','Th'],['235','Ones']], '#38bdf8');
        break;
      }
      case 'indian_vs_american_bridge': {
        ctx.textAlign = 'center';
        ctx.fillStyle = '#38bdf8'; ctx.font = '800 16px Inter, sans-serif';
        ctx.fillText('1 Lakh = 100 Thousand (5 zeros)', 0, -68);
        ctx.fillStyle = '#fde047';
        ctx.fillText('10 Lakhs = 1 Million (6 zeros)', 0, -24);
        ctx.fillStyle = '#f8fafc';
        ctx.fillText('1 Crore = 10 Million (7 zeros)', 0, 20);
        ctx.fillStyle = '#4ade80';
        ctx.fillText('1 Arab = 100 Crore = 1 Billion (9 zeros)', 0, 64);
        break;
      }
      case 'dual_sys_4050678': {
        ctx.textAlign = 'center'; ctx.font = '800 18px Inter, sans-serif';
        ctx.fillStyle = '#38bdf8'; ctx.fillText('Indian: 40,50,678  |  Am: 4,050,678', 0, -35);
        ctx.fillStyle = '#4ade80'; ctx.fillText('Indian: 4,81,21,620 | Am: 48,121,620', 0, 35);
        break;
      }
      case 'dual_sys_20022002': {
        ctx.textAlign = 'center'; ctx.font = '800 18px Inter, sans-serif';
        ctx.fillStyle = '#38bdf8'; ctx.fillText('Ind: 2,00,22,002  |  Am: 20,022,002', 0, -35);
        ctx.fillStyle = '#4ade80'; ctx.fillText('Ind: 24,68,13,579 | Am: 246,813,579', 0, 35);
        break;
      }
      case 'dual_sys_1020304050': {
        ctx.textAlign = 'center'; ctx.font = '800 17px Inter, sans-serif';
        ctx.fillStyle = '#38bdf8'; ctx.fillText('Ind: 34,50,00,543 | Am: 345,000,543', 0, -35);
        ctx.fillStyle = '#4ade80'; ctx.fillText('Ind: 1,02,03,04,050 | Am: 1,020,304,050', 0, 35);
        break;
      }
      case 'q2_ab_indian_convert': {
        drawPlaceCols(ctx, 0, -45, '1 , 01 , 01 , 010', [['1','Cr'],['01','L'],['01','Th'],['010','Ones']], '#38bdf8');
        drawPlaceCols(ctx, 0, 55, '1 , 00 , 10 , 01 , 001', [['1','Ar'],['00','Cr'],['10','L'],['01','Th']], '#4ade80');
        break;
      }
      case 'q2_cd_indian_convert': {
        drawPlaceCols(ctx, 0, -45, '10 , 20 , 30 , 040', [['10','Cr'],['20','L'],['30','Th'],['040','Ones']], '#38bdf8');
        drawPlaceCols(ctx, 0, 55, '9 , 08 , 07 , 00 , 600', [['9','Ar'],['08','Cr'],['07','L'],['00','Th']], '#4ade80');
        break;
      }
      case 'q3_compare_scale': {
        ctx.textAlign = 'center'; ctx.font = '800 17px Inter, sans-serif';
        ctx.fillStyle = '#38bdf8'; ctx.fillText('30,000  <  3,00,000', 0, -60);
        ctx.fillStyle = '#4ade80'; ctx.fillText('500 Lakhs (50M)  >  5 Million', 0, -20);
        ctx.fillStyle = '#fde047'; ctx.fillText('800 Thousand  <  8 Million', 0, 20);
        ctx.fillStyle = '#f8fafc'; ctx.fillText('640 Crore  <  60 Billion (6000 Cr)', 0, 60);
        break;
      }
      case 'calc_thousands_3d': {
        // 3D 1,000-cube stack growing to 100 cubes = 1 Lakh
        for (let r = 0; r < 5; r++) {
          for (let c = 0; c < 5; c++) {
            if ((r * 5 + c) / 25 <= ep) {
              draw3DBox(ctx, -78 + c * 32, -80 + r * 30, 22, 20, 8, '#38bdf8', '#0284c7', '#7dd3fc', '#38bdf8');
            }
          }
        }
        ctx.fillStyle = '#4ade80'; ctx.font = '800 15px Inter, sans-serif'; ctx.textAlign = 'center';
        ctx.fillText('100 × 1,000-blocks = 1,00,000!', 0, 105);
        break;
      }
      case 'calc_tens_3d': {
        // Stick runner hopping +10 stepping stones
        drawStickPerson(ctx, -135 + 160 * ep, -5, 0.85, '#4ade80', 'wave', 'Tedious +10');
        for (let i = 0; i < 6; i++) {
          ctx.fillStyle = '#fde047'; ctx.font = '700 13px Inter, sans-serif'; ctx.textAlign = 'center';
          ctx.fillText('+10', -140 + i * 56, 48);
          if (i < 5) drawArrow(ctx, -124 + i * 56, 44, -98 + i * 56, 44, '#38bdf8', 1.6);
        }
        ctx.fillStyle = '#f8fafc'; ctx.font = '800 14px Inter, sans-serif';
        ctx.fillText('10,000 hops to reach 1 Lakh!', 0, 95);
        break;
      }
      case 'calc_hundreds_3d': {
        // 10x10 Hundred-Grid Matrix
        ctx.strokeStyle = 'rgba(251,191,36,0.55)'; ctx.lineWidth = 1;
        const gs = 14;
        for (let i = 0; i <= 10; i++) {
          ctx.beginPath(); ctx.moveTo(-70 + i * gs, -75); ctx.lineTo(-70 + i * gs, -75 + 140); ctx.stroke();
          ctx.beginPath(); ctx.moveTo(-70, -75 + i * gs); ctx.lineTo(70, -75 + i * gs); ctx.stroke();
        }
        ctx.fillStyle = '#fbbf24'; ctx.font = '800 16px Inter, sans-serif'; ctx.textAlign = 'center';
        ctx.fillText('10 × 10 = 100 Grid', 0, -90);
        ctx.fillStyle = '#4ade80'; ctx.fillText('582 grids = 58,200 | 1,000 = 1 Lakh', 0, 95);
        break;
      }
      case 'hundreds_vs_tens_3d': {
        // Balanced Scale: 1x100 on left = 10x10 on right
        ctx.strokeStyle = '#94a3b8'; ctx.lineWidth = 3;
        ctx.beginPath(); ctx.moveTo(0, 60); ctx.lineTo(0, -35); ctx.moveTo(-130, -35); ctx.lineTo(130, -35); ctx.stroke();
        draw3DBox(ctx, -155, -25, 50, 36, 10, '#fbbf24', '#d97706', '#fde68a', '#fbbf24');
        ctx.fillStyle = '#04070d'; ctx.font = '800 14px Inter, sans-serif'; ctx.textAlign = 'center';
        ctx.fillText('100', -130, -3);
        for (let i = 0; i < 5; i++) {
          ctx.fillStyle = '#4ade80'; ctx.beginPath(); ctx.arc(75 + i * 24, -10, 9, 0, Math.PI * 2); ctx.fill();
          ctx.beginPath(); ctx.arc(75 + i * 24, -28, 9, 0, Math.PI * 2); ctx.fill();
        }
        ctx.fillStyle = '#f8fafc'; ctx.font = '800 15px Inter, sans-serif';
        ctx.fillText('1 × (+100)  =  10 × (+10) → Equal!', 0, 95);
        break;
      }
      case 'chitti_5072_3d': {
        // Branching Tree for 5072
        ctx.fillStyle = '#a855f7'; ctx.font = '800 22px Inter, sans-serif'; ctx.textAlign = 'center';
        ctx.fillText('5,072', 0, -75);
        drawArrow(ctx, -20, -62, -100, -15, '#38bdf8', 2);
        drawArrow(ctx, 20, -62, 100, -15, '#4ade80', 2);
        ctx.font = '700 13px Inter, sans-serif';
        ctx.fillStyle = '#38bdf8'; ctx.fillText('50×100 + 7×10 + 2×1', -95, 10);
        ctx.fillStyle = '#4ade80'; ctx.fillText('3×1000 + 20×100 + 72×1', 95, 10);
        ctx.fillStyle = '#fde047'; ctx.fillText('4×1000 + 10×100 + 7×10 + 2×1', 0, 65);
        break;
      }
      case 'chitti_8300_40629': {
        ctx.textAlign = 'center'; ctx.font = '800 16px Inter, sans-serif';
        ctx.fillStyle = '#38bdf8'; ctx.fillText('8,300 = 8×1000 + 3×100 = 5×1000 + 33×100', 0, -30);
        ctx.fillStyle = '#4ade80'; ctx.fillText('40,629 = 40×1000+6×100+2×10+9×1', 0, 30);
        break;
      }
      case 'chitti_56354_367813': {
        ctx.textAlign = 'center'; ctx.font = '800 15px Inter, sans-serif';
        ctx.fillStyle = '#38bdf8'; ctx.fillText('56,354 → 56×1000 + 3×100 + 5×10 + 4×1', 0, -45);
        ctx.fillStyle = '#fde047'; ctx.fillText('66,666 → 66×1000 + 6×100 + 66×1', 0, 0);
        ctx.fillStyle = '#4ade80'; ctx.fillText('3,67,813 → 36×10000 + 78×100 + 13×1', 0, 45);
        break;
      }
      case 'chitti_30_clicks_993': {
        // 30-Click Gauge Arc
        ctx.strokeStyle = '#334155'; ctx.lineWidth = 12;
        ctx.beginPath(); ctx.arc(0, 20, 85, Math.PI, 0); ctx.stroke();
        ctx.strokeStyle = '#f59e0b';
        ctx.beginPath(); ctx.arc(0, 20, 85, Math.PI, Math.PI + Math.PI * ep); ctx.stroke();
        ctx.fillStyle = '#fde047'; ctx.font = '800 22px Inter, sans-serif'; ctx.textAlign = 'center';
        ctx.fillText('30 CLICKS', 0, 10);
        ctx.fillStyle = '#4ade80'; ctx.font = '700 14px Inter, sans-serif';
        ctx.fillText('Max: 993  |  Min: 102', 0, 62);
        break;
      }
      case 'sippy_min_clicks_3d': {
        // Express Staircase: 23 steps vs 14 steps
        ctx.strokeStyle = '#64748b'; ctx.lineWidth = 2;
        for (let i = 0; i < 6; i++) {
          ctx.beginPath(); ctx.moveTo(-140 + i*22, 60 - i*18); ctx.lineTo(-140 + (i+1)*22, 60 - i*18); ctx.lineTo(-140 + (i+1)*22, 60 - (i+1)*18); ctx.stroke();
        }
        drawArrow(ctx, 20, 50, 130, -55, '#4ade80', 3.5);
        ctx.fillStyle = '#94a3b8'; ctx.font = '700 13px Inter, sans-serif'; ctx.textAlign = 'center';
        ctx.fillText('23 clicks (slow)', -80, 85);
        ctx.fillStyle = '#4ade80'; ctx.fillText('14 clicks (Sippy!)', 95, 85);
        break;
      }
      case 'sippy_all_five_3d': {
        ctx.textAlign = 'center'; ctx.font = '800 16px Inter, sans-serif';
        ctx.fillStyle = '#38bdf8'; ctx.fillText('40,629 → 4+6+2+9 = 21 clicks', 0, -55);
        ctx.fillStyle = '#f8fafc'; ctx.fillText('56,354 → 23  |  66,666 → 30', 0, -15);
        ctx.fillStyle = '#4ade80'; ctx.fillText('3,67,813 → 3+6+7+8+1+3 = 28 clicks', 0, 25);
        ctx.fillStyle = '#fde047'; ctx.fillText('Min Clicks = Sum of Digits!', 0, 70);
        break;
      }
      case 'stick_bookfair_bappi': {
        drawStickPerson(ctx, -110, 15, 0.95, '#38bdf8', 'wave', 'Book Fair', '99,999 ≈ 1 Lakh');
        drawStickPerson(ctx, 110, 15, 0.95, '#f59e0b', 'think', 'Bappi', 'Never round 139!');
        ctx.fillStyle = '#4ade80'; ctx.font = '800 14px Inter, sans-serif'; ctx.textAlign = 'center';
        ctx.fillText('Round UP (food) | Round DOWN (bus) | EXACT (bank)', 0, 95);
        break;
      }
      case 'nearest_neighbours_ladder': {
        ctx.textAlign = 'center'; ctx.font = '700 15px Inter, sans-serif';
        const lv = ['1,000 → 6,72,85,000','10,000 → 6,72,90,000','1 Lakh → 6,73,00,000','10 Lakh → 6,70,00,000','1 Crore → 7,00,00,000'];
        lv.forEach((s, i) => { ctx.fillStyle = i===4?'#4ade80':'#38bdf8'; ctx.fillText(s, 0, -70 + i*34); });
        break;
      }
      case 'neighbours_38769957': {
        ctx.textAlign = 'center'; ctx.font = '700 15px Inter, sans-serif';
        const lv = ['3,87,69,957','1,000 → 3,87,70,000','10,000 → 3,87,70,000','Lakh → 3,88,00,000','10-Lakh → 3,90,00,000 | Cr → 4,00,00,000'];
        lv.forEach((s, i) => { ctx.fillStyle = i===0?'#fde047':(i===4?'#4ade80':'#f8fafc'); ctx.fillText(s, 0, -70 + i*34); });
        break;
      }
      case 'neighbours_290532481': {
        ctx.textAlign = 'center'; ctx.font = '700 15px Inter, sans-serif';
        const lv = ['29,05,32,481','1,000 → 29,05,32,000','10,000 → 29,05,30,000','Lakh → 29,05,00,000','10-Lakh → 29,10,00,000 | Cr → 29,00,00,000'];
        lv.forEach((s, i) => { ctx.fillStyle = i===0?'#fde047':(i===4?'#4ade80':'#f8fafc'); ctx.fillText(s, 0, -70 + i*34); });
        break;
      }
      case 'est_sum_463128': {
        ctx.strokeStyle = '#38bdf8'; ctx.lineWidth = 2.5;
        ctx.beginPath(); ctx.moveTo(-190, 10); ctx.lineTo(190, 10); ctx.stroke();
        ctx.fillStyle = '#f8fafc'; ctx.font = '700 13px Inter, sans-serif'; ctx.textAlign = 'center';
        ctx.fillText('8,00,000', -170, 32); ctx.fillText('8,50,000', -20, 32); ctx.fillText('9,00,000', 170, 32);
        ctx.fillStyle = '#4ade80'; ctx.beginPath(); ctx.arc(110, 10, 7, 0, Math.PI*2); ctx.fill();
        ctx.fillText('Exact = 8,82,810', 110, -14);
        break;
      }
      case 'est_diff_1463128': {
        ctx.strokeStyle = '#fbbf24'; ctx.lineWidth = 2.5;
        ctx.beginPath(); ctx.moveTo(-190, 10); ctx.lineTo(190, 10); ctx.stroke();
        ctx.fillStyle = '#f8fafc'; ctx.font = '700 13px Inter, sans-serif'; ctx.textAlign = 'center';
        ctx.fillText('9,00,000', -170, 32); ctx.fillText('9,50,000', 0, 32); ctx.fillText('10,00,000', 170, 32);
        ctx.fillStyle = '#4ade80'; ctx.beginPath(); ctx.arc(90, 10, 7, 0, Math.PI*2); ctx.fill();
        ctx.fillText('Exact = 9,73,108', 90, -14);
        break;
      }
      case 'cities_pune_2011': {
        drawTownScene(ctx, -90, 30, 3, '#38bdf8', 'Pune 2001: 25.4L', p);
        drawArrow(ctx, -20, -5, 25, -5, '#fde047', 2.5);
        drawTownScene(ctx, 100, 30, 5, '#4ade80', 'Pune 2011: 31.2L', p);
        ctx.fillStyle = '#fde047'; ctx.font = '800 16px Inter, sans-serif'; ctx.textAlign = 'center';
        ctx.fillText('+6 Lakh Approximate Growth!', 0, -78);
        break;
      }
      case 'cities_bengaluru_max': {
        draw3DBuilding(ctx, -105, 65, 36, 60, 8, '#fbbf24', p);
        drawArrow(ctx, -35, 10, 20, -25, '#4ade80', 2.5);
        draw3DBuilding(ctx, 50, 65, 44, 145, 16, '#4ade80', p);
        ctx.fillStyle = '#f8fafc'; ctx.font = '700 13px Inter, sans-serif'; ctx.textAlign = 'center';
        ctx.fillText('BLR 2001: 43.0L', -85, 90); ctx.fillText('BLR 2011: 84.3L', 75, 90);
        ctx.fillStyle = '#4ade80'; ctx.font = '800 15px Inter, sans-serif';
        ctx.fillText('#1 Max Increase: +41,24,644!', 0, -108);
        break;
      }
      case 'cities_doubled_four': {
        ctx.textAlign = 'center'; ctx.font = '800 15px Inter, sans-serif';
        const cs = [['Bengaluru','43L → 84.3L (~2×)'],['Hyderabad','36.4L → 68.1L (~2×)'],['Surat','24.3L → 44.7L (~2×)'],['Vadodara','16.9L → 35.5L (>2×)']];
        cs.forEach(([c, v], i) => {
          ctx.fillStyle = i % 2 === 0 ? '#38bdf8' : '#4ade80';
          ctx.fillText(c + ': ' + v, 0, -60 + i * 40);
        });
        break;
      }
      case 'cities_patna_mumbai': {
        drawTownScene(ctx, -110, 35, 2, '#fbbf24', 'Patna: 16.8L', p);
        // Route arc
        ctx.strokeStyle = '#fde047'; ctx.lineWidth = 2; ctx.setLineDash([5, 4]);
        ctx.beginPath(); ctx.moveTo(-70, -10); ctx.quadraticCurveTo(0, -85, 70, -10); ctx.stroke();
        ctx.setLineDash([]);
        draw3DBuilding(ctx, 85, 35, 38, 105, 12, '#38bdf8', p);
        ctx.fillStyle = '#f8fafc'; ctx.font = '700 13px Inter, sans-serif'; ctx.textAlign = 'center';
        ctx.fillText('Mumbai: 124.4L', 105, 55);
        ctx.fillStyle = '#4ade80'; ctx.font = '800 16px Inter, sans-serif';
        ctx.fillText('× 7.39 Multiplier!', 0, -85);
        break;
      }
      case 'mult_shortcuts_split': {
        // Animated Gear/Pipeline Split: ×5 -> ÷2 -> ×10
        ctx.strokeStyle = '#fde047'; ctx.lineWidth = 2.5;
        ctx.beginPath(); ctx.arc(-115, 0, 34, 0, Math.PI*2); ctx.stroke();
        ctx.beginPath(); ctx.arc(0, 0, 34, 0, Math.PI*2); ctx.stroke();
        ctx.beginPath(); ctx.arc(115, 0, 34, 0, Math.PI*2); ctx.stroke();
        drawArrow(ctx, -78, 0, -38, 0, '#38bdf8', 2.5);
        drawArrow(ctx, 38, 0, 78, 0, '#4ade80', 2.5);
        ctx.textAlign = 'center'; ctx.font = '800 16px Inter, sans-serif';
        ctx.fillStyle = '#f8fafc'; ctx.fillText('116', -115, 5);
        ctx.fillStyle = '#38bdf8'; ctx.fillText('÷ 2 = 58', 0, 5);
        ctx.fillStyle = '#4ade80'; ctx.fillText('× 10 = 580', 115, 5);
        ctx.fillStyle = '#fde047'; ctx.fillText('×5 = ÷2 × 10  |  ×25 = ÷4 × 100', 0, 78);
        break;
      }
      case 'q1_regroup_100_1000': {
        // Magnetic pairing arcs
        ctx.textAlign = 'center'; ctx.font = '800 18px Inter, sans-serif';
        ctx.fillStyle = '#38bdf8'; ctx.fillText('125', -135, 10);
        ctx.fillStyle = '#f8fafc'; ctx.fillText('40', -45, 10);
        ctx.fillStyle = '#38bdf8'; ctx.fillText('8', 45, 10);
        ctx.fillStyle = '#f8fafc'; ctx.fillText('25', 135, 10);
        ctx.strokeStyle = '#4ade80'; ctx.lineWidth = 2.2;
        ctx.beginPath(); ctx.moveTo(-135, -12); ctx.quadraticCurveTo(-45, -75, 45, -12); ctx.stroke();
        ctx.strokeStyle = '#fde047';
        ctx.beginPath(); ctx.moveTo(-45, 28); ctx.quadraticCurveTo(45, 85, 135, 28); ctx.stroke();
        ctx.fillStyle = '#4ade80'; ctx.font = '700 14px Inter, sans-serif'; ctx.fillText('125×8 = 1,000', -45, -62);
        ctx.fillStyle = '#fde047'; ctx.fillText('40×25 = 1,000 → 10,00,000!', 45, 82);
        break;
      }
      case 'q2_25_12_scaling': {
        // 3D Area Rectangle Split: 25 x 12 -> 100 x 3
        ctx.strokeStyle = '#38bdf8'; ctx.lineWidth = 2;
        ctx.strokeRect(-140, -50, 110, 70);
        for (let i = 1; i < 4; i++) {
          ctx.beginPath(); ctx.moveTo(-140, -50 + i * 17.5); ctx.lineTo(-30, -50 + i * 17.5); ctx.stroke();
        }
        drawArrow(ctx, -18, -15, 28, -15, '#fde047', 2.5);
        ctx.fillStyle = 'rgba(74,222,128,0.22)'; ctx.strokeStyle = '#4ade80';
        ctx.fillRect(40, -32, 130, 36); ctx.strokeRect(40, -32, 130, 36);
        ctx.fillStyle = '#f8fafc'; ctx.font = '700 13px Inter, sans-serif'; ctx.textAlign = 'center';
        ctx.fillText('25 × 12', -85, 42); ctx.fillText('100 × 3 = 300', 105, 42);
        break;
      }
      case 'pattern_box_11_66': {
        // Growing Number Pyramid
        const pyr = ['11² = 121', '111² = 12321', '1111² = 1234321', '11111² = 123454321'];
        ctx.textAlign = 'center';
        pyr.forEach((s, i) => {
          ctx.fillStyle = i === 3 ? '#4ade80' : '#38bdf8';
          ctx.font = `800 ${13 + i}px Inter, sans-serif`;
          ctx.fillText(s, 0, -68 + i * 32);
        });
        ctx.fillStyle = '#fde047'; ctx.font = '700 14px Inter, sans-serif';
        ctx.fillText('66×61 = 4026 → 6666×6661 = 44402226', 0, 78);
        break;
      }
      case 'pattern_box_3_101': {
        // (100 + k)^2 4-Quadrant Visual Area Grid
        ctx.strokeStyle = '#38bdf8'; ctx.lineWidth = 2;
        ctx.strokeRect(-85, -75, 170, 120);
        ctx.beginPath(); ctx.moveTo(25, -75); ctx.lineTo(25, 45); ctx.moveTo(-85, -5); ctx.lineTo(85, -5); ctx.stroke();
        ctx.textAlign = 'center'; ctx.font = '700 13px Inter, sans-serif';
        ctx.fillStyle = '#38bdf8'; ctx.fillText('10,000', -30, -36);
        ctx.fillStyle = '#fde047'; ctx.fillText('100k', 55, -36);
        ctx.fillText('100k', -30, 22);
        ctx.fillStyle = '#4ade80'; ctx.fillText('k²', 55, 22);
        ctx.fillStyle = '#f8fafc'; ctx.fillText('104² = 10,816 | 333×335 = 1,11,555', 0, 82);
        break;
      }
      case 'roxie_bounds_proof': {
        // Number Line Bracket Fence [100 ... 9,999]
        ctx.strokeStyle = '#38bdf8'; ctx.lineWidth = 3;
        ctx.beginPath(); ctx.moveTo(-175, 0); ctx.lineTo(175, 0); ctx.stroke();
        ctx.strokeStyle = '#4ade80'; ctx.lineWidth = 3;
        ctx.beginPath(); ctx.moveTo(-95, -25); ctx.lineTo(-95, 25); ctx.moveTo(95, -25); ctx.lineTo(95, 25); ctx.stroke();
        ctx.fillStyle = 'rgba(74,222,128,0.2)'; ctx.fillRect(-95, -18, 190, 36);
        ctx.textAlign = 'center'; ctx.font = '800 14px Inter, sans-serif';
        ctx.fillStyle = '#f8fafc'; ctx.fillText('10×10 = 100', -105, -38);
        ctx.fillStyle = '#fde047'; ctx.fillText('< 100×100 = 10,000', 105, -38);
        ctx.fillStyle = '#4ade80'; ctx.fillText('Only 3 or 4 digits!', 0, 58);
        break;
      }
      case 'digit_count_table_7row': {
        // Digit-Slot Counter Boxes
        for (let i = 0; i < 9; i++) {
          ctx.strokeStyle = i < 5 ? '#38bdf8' : '#fde047'; ctx.lineWidth = 2;
          ctx.strokeRect(-155 + i * 34, -22, 28, 36);
        }
        ctx.fillStyle = '#4ade80'; ctx.font = '800 15px Inter, sans-serif'; ctx.textAlign = 'center';
        ctx.fillText('5-digit × 5-digit → 9 or 10 slots!', 0, -48);
        ctx.fillStyle = '#f8fafc'; ctx.fillText('12-digit × 13-digit → 24 or 25 digits!', 0, 56);
        break;
      }
      case 'facts_kirtana_sun': {
        ctx.fillStyle = '#fde047'; ctx.beginPath(); ctx.arc(105, -25, 34, 0, Math.PI*2); ctx.fill();
        ctx.fillStyle = '#38bdf8'; ctx.beginPath(); ctx.arc(-115, -25, 16, 0, Math.PI*2); ctx.fill();
        drawArrow(ctx, -90, -25, 62, -25, '#f8fafc', 2);
        ctx.fillStyle = '#4ade80'; ctx.font = '800 14px Inter, sans-serif'; ctx.textAlign = 'center';
        ctx.fillText('Earth–Sun: 14,70,00,000 km (147M)', 0, 42);
        ctx.fillStyle = '#fbbf24'; ctx.fillText('Kirtanas: 4,75,000', 0, 76);
        break;
      }
      case 'facts_amazon_train': {
        ctx.textAlign = 'center'; ctx.font = '800 16px Inter, sans-serif';
        ctx.fillStyle = '#38bdf8'; ctx.fillText('Amazon: 40,00,00,000 L/sec (40 Cr)', 0, -35);
        ctx.fillStyle = '#4ade80'; ctx.fillText('Moscow → Vladivostok: 9,300 km', 0, 25);
        ctx.fillStyle = '#94a3b8'; ctx.font = '700 13px Inter, sans-serif';
        ctx.fillText('(India Dibrugarh–Kanyakumari: 4,219 km)', 0, 62);
        break;
      }
      case 'facts_whale_plastic': {
        ctx.textAlign = 'center'; ctx.font = '800 16px Inter, sans-serif';
        ctx.fillStyle = '#38bdf8'; ctx.fillText('Blue Whale: 1,50,000 kg (1.5 Lakh kg)', 0, -35);
        ctx.fillStyle = '#f59e0b'; ctx.fillText('Plastic Waste (2021): 40 Crore tonnes', 0, 15);
        ctx.fillStyle = '#4ade80'; ctx.fillText('1g Soil: up to 1 Billion bacteria!', 0, 65);
        break;
      }
      case 'wonder_buses_titanic_3d': {
        draw3DBox(ctx, -145, 50 - 70 * ep, 60, 70 * ep, 16, '#fbbf24', '#d97706', '#fde68a', '#fbbf24');
        draw3DBox(ctx, 35, 50 - 150 * ep, 80, 150 * ep, 20, '#38bdf8', '#0284c7', '#7dd3fc', '#38bdf8');
        ctx.fillStyle = '#f8fafc'; ctx.font = '700 13px Inter, sans-serif'; ctx.textAlign = 'center';
        ctx.fillText('1L Buses: 50L (NO)', -110, 78); ctx.fillText('5000 Titanics: 1.25 Cr (YES!)', 80, 78);
        break;
      }
      case 'wonder_moon_sun_rocket': {
        ctx.fillStyle = '#94a3b8'; ctx.beginPath(); ctx.arc(-115, -30, 20, 0, Math.PI*2); ctx.fill();
        ctx.fillStyle = '#fde047'; ctx.beginPath(); ctx.arc(115, -30, 32, 0, Math.PI*2); ctx.fill();
        ctx.fillStyle = '#f8fafc'; ctx.font = '700 14px Inter, sans-serif'; ctx.textAlign = 'center';
        ctx.fillText('Moon (10 yrs): 3,65,000 < 3,84,400 km', 0, 42);
        ctx.fillStyle = '#4ade80'; ctx.fillText('Sun (1000 km/day): ≈ 403 years!', 0, 76);
        break;
      }
      case 'wonder_paper_babies_coins': {
        ctx.textAlign = 'center'; ctx.font = '800 15px Inter, sans-serif';
        ctx.fillStyle = '#38bdf8'; ctx.fillText('1L Papers = 500 kg (NO lift)', 0, -50);
        ctx.fillStyle = '#fde047'; ctx.fillText('Babies/day = 3,60,000 < 10,00,000 (NO)', 0, 0);
        ctx.fillStyle = '#4ade80'; ctx.fillText('Coins/day = 86,400 < 10,00,000 (NO)', 0, 50);
        break;
      }
      case 'fig_q1_q2_digits': {
        ctx.textAlign = 'center'; ctx.font = '800 16px Inter, sans-serif';
        ctx.fillStyle = '#4ade80'; ctx.fillText('Largest ×5: 9876543210', 0, -45);
        ctx.fillStyle = '#38bdf8'; ctx.fillText('Smallest Even: 1023456798', 0, 5);
        ctx.fillStyle = '#fde047'; ctx.fillText('Max Letters (77,77,777): 60 letters!', 0, 55);
        break;
      }
      case 'fig_q3_q4_q5_logic': {
        ctx.textAlign = 'center'; ctx.font = '800 16px Inter, sans-serif';
        ctx.fillStyle = '#38bdf8'; ctx.fillText('Q3: Only 123456789 (strictly ascending)', 0, -45);
        ctx.fillStyle = '#4ade80'; ctx.fillText('Q4: Strike 10 → 5534512345', 0, 5);
        ctx.fillStyle = '#fde047'; ctx.fillText('Q5: 0–999 all share letters!', 0, 55);
        break;
      }
      case 'fig_q6a_1000th_digit': {
        ctx.textAlign = 'center'; ctx.font = '800 15px Inter, sans-serif';
        ctx.fillStyle = '#38bdf8'; ctx.fillText('1–9: 9 digits  |  10–99: 180 digits', 0, -50);
        ctx.fillStyle = '#fde047'; ctx.fillText('1000 − 189 = 811  →  811 ÷ 3 = 270 R1', 0, 0);
        ctx.fillStyle = '#4ade80'; ctx.fillText('369 → Next = 370 → 1st digit = 3!', 0, 50);
        break;
      }
      case 'fig_q6bc_millionth': {
        ctx.textAlign = 'center'; ctx.font = '800 15px Inter, sans-serif';
        ctx.fillStyle = '#38bdf8'; ctx.fillText('1–99,999 = 4,88,889 digits', 0, -45);
        ctx.fillStyle = '#fde047'; ctx.fillText('5,11,111 ÷ 6 = 85,185 R1 → 1,85,185!', 0, 5);
        ctx.fillStyle = '#4ade80'; ctx.fillText('5,000th "5" occurs at 13,995!', 0, 55);
        break;
      }
      case 'fig_q7_q8_clicks': {
        draw3DCalc(ctx, 0, -20, '759 CLICKS', '+10K / +100', '#38bdf8', p);
        ctx.fillStyle = '#4ade80'; ctx.font = '800 15px Inter, sans-serif'; ctx.textAlign = 'center';
        ctx.fillText('Q8: 1 Billion = 10,000 Lakhs!', 0, 98);
        break;
      }
      case 'fig_q9_card_boxes': {
        ctx.textAlign = 'center'; ctx.font = '800 17px Inter, sans-serif';
        ctx.fillStyle = '#fde047'; ctx.fillText('Max Sum: 99,88,776 + 65,544 = 1,00,54,320', 0, -25);
        ctx.fillStyle = '#4ade80'; ctx.fillText('Min Diff: 11,22,334 − 99,887 = 10,22,447', 0, 35);
        break;
      }
      case 'fig_q10_target_cards': {
        ctx.textAlign = 'center'; ctx.font = '700 14px Inter, sans-serif';
        ctx.fillStyle = '#38bdf8'; ctx.fillText('2,00,000 (exact)  |  5,80,000 (exact)', 0, -30);
        ctx.fillStyle = '#4ade80'; ctx.fillText('12,44,500 (~12.45L) | 20,91,000 (~20.91L)', 0, 25);
        break;
      }
      case 'coin_stack_statue_3d': {
        // 3D Coin Stack vs Statue of Unity
        for (let i = 0; i < Math.round(14 * ep); i++) {
          ctx.fillStyle = i % 2 === 0 ? '#fbbf24' : '#d97706';
          ctx.beginPath(); ctx.ellipse(-70, 95 - i * 13, 34, 10, 0, 0, Math.PI * 2); ctx.fill();
          ctx.strokeStyle = '#fde68a'; ctx.lineWidth = 1; ctx.stroke();
        }
        drawStatueOfUnity(ctx, 65, 95, 185, p);
        ctx.fillStyle = '#4ade80'; ctx.font = '800 15px Inter, sans-serif'; ctx.textAlign = 'center';
        ctx.fillText('1,80,000 coins (1 mm each) = 180 m!', 0, -112);
        break;
      }
      case 'birds_albatross_godwit': {
        ctx.textAlign = 'center'; ctx.font = '800 16px Inter, sans-serif';
        ctx.fillStyle = '#38bdf8'; ctx.fillText('Albatross: 12,000 km → 12–14 days', 0, -30);
        ctx.fillStyle = '#4ade80'; ctx.fillText('Godwit: 13,560 km / 11 d = 1,233 km/d', 0, 20);
        ctx.fillStyle = '#fde047'; ctx.fillText('= 51 km/hour non-stop!', 0, 60);
        break;
      }
      case 'everest_plane_eagle_3d': {
        draw3DBuilding(ctx, -155, 110, 32, 22, 6, '#38bdf8', p);
        drawEagle(ctx, -55, 15);
        drawMountain(ctx, 40, 110, 95, 155 * ep);
        drawPlane(ctx, 130, -90);
        ctx.fillStyle = '#f8fafc'; ctx.font = '700 12px Inter, sans-serif'; ctx.textAlign = 'center';
        ctx.fillText('40m', -138, 130); ctx.fillText('Eagle', -55, 130); ctx.fillText('Everest', 40, 130); ctx.fillText('Plane', 130, 130);
        break;
      }
      case 'toothpick_7seg_puzzle': {
        const digs = [5, 1, 0, 8];
        digs.forEach((dg, i) => draw7Seg(ctx, -145 + i * 78, -55, 48, 86, dg, i%2===0 ? '#fbbf24' : '#38bdf8'));
        ctx.fillStyle = '#4ade80'; ctx.font = '800 15px Inter, sans-serif'; ctx.textAlign = 'center';
        ctx.fillText('5 + 2 + 6 + 7 = 20 sticks! | 24 sticks min = 7,888', 0, 78);
        break;
      }
      case 'ch1_summary_wheel': {
        const items = ['3-2-2-2 Commas', '1 Cr = 10M', 'Nearest Neighbour', '×5 / ×25 / ×125', 'm+n-1 or m+n', 'Min Clicks = Sum'];
        items.forEach((it, i) => {
          const ang = -Math.PI/2 + (i * Math.PI * 2) / 6;
          const ix = Math.cos(ang) * 135 * ep, iy = Math.sin(ang) * 95 * ep;
          drawArrow(ctx, 0, 0, ix * 0.72, iy * 0.72, '#38bdf8', 1.8);
          ctx.fillStyle = i % 2 === 0 ? '#fde047' : '#4ade80';
          ctx.font = '700 13px Inter, sans-serif'; ctx.textAlign = 'center';
          ctx.fillText(it, ix, iy);
        });
        ctx.fillStyle = '#f8fafc'; ctx.font = '800 16px Inter, sans-serif'; ctx.textAlign = 'center';
        ctx.fillText('CH 1 MASTERED!', 0, 5);
        break;
      }
      default: {
        ctx.fillStyle = '#38bdf8'; ctx.font = '700 16px Inter, sans-serif'; ctx.textAlign = 'center';
        ctx.fillText(slide.title || 'Visual', 0, 0);
      }
    }

    if (d.caption) {
      ctx.fillStyle = '#34d399';
      ctx.font = '700 13px Inter, sans-serif';
      ctx.textAlign = 'center';
      ctx.fillText(d.caption, 0, 175);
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
    const isConcept = (mode === 'CONCEPT' || mode === 'SUMMARY' || mode === 'ACTIVITY') && hasDiag;
    const firstRowT0 = (slide.rows && slide.rows.length > 0) ? slide.rows[0].t0 : 9999;

    let animBlend = 1;
    if (isConcept) {
      const introEnd = Math.min(firstRowT0, 3.2);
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
      const totalChars = fullStr.length;
      const visChars = Math.floor(totalChars * frac);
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
