"""
Builds the Canvas2D Chalkboard + Realistic 3D Visual Engine (story.js)
for Class 7 Maths (Ganita Prakash) Chapter 3: A Peek Beyond the Point (58 Dedicated Slides).

Features:
- Realistic 3D hardware: Glossy yellow acrylic rulers with large razor-sharp numbers, 3D hexagonal wooden pencil,
  3D striped eraser, 3D white chalk, 3D pan-head steel screws, and anatomical 3D Honeybee.
- Exact textbook visual styles matching user feedback:
  * 6.456 vs 6.465 3-stage comparison arrows
  * Double-headed number lines with vertical downward arrows into labeled boxes
  * 58/58 bespoke story-matched 3D/vector scenes (ZERO generic template bars!)
- Zero card/text boxes around explanations, formulas, or steps (#000000 pure blackboard)
- Dynamic tagW label spacing, Kalam live voice-synced handwriting (dur = (t1-t0)*0.92), pen dot (r=2.2)
- Full-screen-to-side hook animation support (`hookEnd`)
"""

ENGINE_JS = r"""(function () {
  const W = 1280, H = 720;
  const PART_LABEL = __PART_LABEL__;
  const SLIDES = __SLIDES__;
  const TOTAL_DUR = __TOTAL_DUR__;

  const MODE_COLORS = {
    CONCEPT:  { bg: '#10b981', fg: '#022c22' },
    ACTIVITY: { bg: '#a855f7', fg: '#1e0536' },
    EXAMPLE:  { bg: '#38bdf8', fg: '#082f49' },
    EXERCISE: { bg: '#f59e0b', fg: '#271300' },
    SUMMARY:  { bg: '#fbbf24', fg: '#271800' }
  };

  function clamp(v, a, b) { return Math.max(a, Math.min(b, v)); }
  function lerp(a, b, t) { return a + (b - a) * t; }
  function easeOut(t) { t = clamp(t, 0, 1); return 1 - Math.pow(1 - t, 3); }
  function easeIO(t) { t = clamp(t, 0, 1); return t < 0.5 ? 2*t*t : 1 - Math.pow(-2*t + 2, 2)/2; }

  function rRect(ctx, x, y, w, h, r) {
    ctx.beginPath();
    ctx.roundRect(x, y, w, h, r);
  }

  function arrowHead(ctx, x, y, ang, size, col) {
    ctx.save();
    ctx.translate(x, y);
    ctx.rotate(ang);
    ctx.beginPath();
    ctx.moveTo(0, 0);
    ctx.lineTo(-size * 1.15, -size * 0.55);
    ctx.lineTo(-size * 0.85, 0);
    ctx.lineTo(-size * 1.15, size * 0.55);
    ctx.closePath();
    ctx.fillStyle = col;
    ctx.fill();
    ctx.restore();
  }

  function drawArrow(ctx, x1, y1, x2, y2, col, lw, headSz) {
    ctx.save();
    ctx.strokeStyle = col;
    ctx.lineWidth = lw || 2.2;
    ctx.lineCap = 'round';
    ctx.beginPath();
    ctx.moveTo(x1, y1);
    ctx.lineTo(x2, y2);
    ctx.stroke();
    const ang = Math.atan2(y2 - y1, x2 - x1);
    arrowHead(ctx, x2, y2, ang, headSz || 8, col);
    ctx.restore();
  }

  function drawDoubleArrowLine(ctx, x1, x2, y, col, lw) {
    ctx.save();
    ctx.strokeStyle = col;
    ctx.lineWidth = lw || 2.2;
    ctx.beginPath();
    ctx.moveTo(x1, y);
    ctx.lineTo(x2, y);
    ctx.stroke();
    arrowHead(ctx, x1, y, Math.PI, 7.5, col);
    arrowHead(ctx, x2, y, 0, 7.5, col);
    ctx.restore();
  }

  function drawBracketH(ctx, x1, x2, y, hDir, col, label, labelFont) {
    ctx.save();
    ctx.strokeStyle = col;
    ctx.lineWidth = 2;
    ctx.beginPath();
    ctx.moveTo(x1, y);
    ctx.lineTo(x1, y + hDir);
    ctx.lineTo(x2, y + hDir);
    ctx.lineTo(x2, y);
    ctx.stroke();
    if (label) {
      ctx.font = labelFont || 'bold 14px Inter, sans-serif';
      ctx.fillStyle = col;
      ctx.textAlign = 'center';
      ctx.textBaseline = hDir < 0 ? 'bottom' : 'top';
      ctx.fillText(label, (x1 + x2) / 2, y + hDir + (hDir < 0 ? -4 : 5));
    }
    ctx.restore();
  }

  function draw3DBox(ctx, x, y, w, h, d, cFront, cTop, cSide, strokeCol) {
    ctx.save();
    const dx = d * 0.72, dy = -d * 0.52;
    ctx.beginPath();
    ctx.moveTo(x, y); ctx.lineTo(x + dx, y + dy);
    ctx.lineTo(x + w + dx, y + dy); ctx.lineTo(x + w, y);
    ctx.closePath(); ctx.fillStyle = cTop; ctx.fill();
    if (strokeCol) { ctx.strokeStyle = strokeCol; ctx.lineWidth = 1; ctx.stroke(); }

    ctx.beginPath();
    ctx.moveTo(x + w, y); ctx.lineTo(x + w + dx, y + dy);
    ctx.lineTo(x + w + dx, y + h + dy); ctx.lineTo(x + w, y + h);
    ctx.closePath(); ctx.fillStyle = cSide; ctx.fill();
    if (strokeCol) { ctx.strokeStyle = strokeCol; ctx.lineWidth = 1; ctx.stroke(); }

    ctx.fillStyle = cFront; ctx.fillRect(x, y, w, h);
    if (strokeCol) { ctx.strokeStyle = strokeCol; ctx.lineWidth = 1.2; ctx.strokeRect(x, y, w, h); }
    ctx.restore();
  }

  function draw3DSphere(ctx, cx, cy, r, colHi, colMid, colDark) {
    ctx.save();
    const g = ctx.createRadialGradient(cx - r * 0.32, cy - r * 0.34, r * 0.1, cx, cy, r);
    g.addColorStop(0.0, colHi);
    g.addColorStop(0.55, colMid);
    g.addColorStop(1.0, colDark);
    ctx.fillStyle = g;
    ctx.beginPath(); ctx.arc(cx, cy, r, 0, Math.PI * 2); ctx.fill();
    ctx.restore();
  }

  function draw3DGear(ctx, cx, cy, rOuter, rInner, teeth, col, rot) {
    ctx.save();
    ctx.translate(cx, cy);
    ctx.rotate(rot || 0);
    ctx.fillStyle = col;
    ctx.beginPath();
    for (let i = 0; i < teeth * 2; i++) {
      const a = (i * Math.PI) / teeth;
      const rad = i % 2 === 0 ? rOuter : rOuter * 0.78;
      if (i === 0) ctx.moveTo(Math.cos(a) * rad, Math.sin(a) * rad);
      else ctx.lineTo(Math.cos(a) * rad, Math.sin(a) * rad);
    }
    ctx.closePath();
    ctx.fill();
    ctx.fillStyle = '#090d16';
    ctx.beginPath(); ctx.arc(0, 0, rInner, 0, Math.PI * 2); ctx.fill();
    ctx.strokeStyle = 'rgba(255,255,255,0.45)'; ctx.lineWidth = 1.4;
    ctx.beginPath(); ctx.arc(0, 0, rOuter * 0.65, 0, Math.PI * 2); ctx.stroke();
    ctx.restore();
  }

  function drawRealisticRuler(ctx, x, y, w, h, startVal, endVal, subDivs, opts) {
    opts = opts || {};
    ctx.save();
    const px = x, py = y, pw = w, ph = h;
    const span = endVal - startVal;
    const padL = opts.padL != null ? opts.padL : Math.min(0.22, span * 0.08);
    const padR = opts.padR != null ? opts.padR : (span < 1.5 ? span * 0.12 : 0.52);
    const pxPerUnit = pw / (span + padL + padR);
    const xOrigin = px + pxPerUnit * padL;

    ctx.fillStyle = '#713f12';
    ctx.beginPath(); ctx.roundRect(px + 2, py + 4, pw, ph, 4); ctx.fill();

    const rg = ctx.createLinearGradient(px, py, px, py + ph);
    rg.addColorStop(0.00, '#fef08a');
    rg.addColorStop(0.14, '#facc15');
    rg.addColorStop(0.75, '#eab308');
    rg.addColorStop(0.94, '#ca8a04');
    rg.addColorStop(1.00, '#854d0e');
    ctx.fillStyle = rg;
    ctx.beginPath(); ctx.roundRect(px, py, pw, ph, 3); ctx.fill();

    ctx.save();
    ctx.beginPath(); ctx.roundRect(px, py, pw, ph, 3); ctx.clip();
    const sh = ctx.createLinearGradient(px, py, px + pw * 0.65, py + ph);
    sh.addColorStop(0.0, 'rgba(255,255,255,0.0)');
    sh.addColorStop(0.45, 'rgba(255,255,255,0.28)');
    sh.addColorStop(0.55, 'rgba(255,255,255,0.04)');
    ctx.fillStyle = sh; ctx.fillRect(px, py, pw, ph);
    ctx.restore();

    ctx.strokeStyle = '#0f172a'; ctx.lineWidth = 2.0;
    ctx.beginPath(); ctx.moveTo(px + 1, py + 1); ctx.lineTo(px + pw - 1, py + 1); ctx.stroke();

    const divs = subDivs || 10;
    const totalTicks = Math.round(span * divs);
    const numSize = opts.numSize || clamp(Math.round(ph * 0.36), 13, 21);
    const numStep = opts.numStep || 1;
    const showDecimals = opts.showDecimals || false;

    for (let i = 0; i <= totalTicks; i++) {
      const val = startVal + i / divs;
      const tx = xOrigin + (i / divs) * pxPerUnit;
      if (tx < px + 3 || tx > px + pw - 3) continue;

      const isMajor = (i % divs === 0);
      const isHalf = (!isMajor && divs % 2 === 0 && (i % (divs / 2) === 0));
      const tickH = isMajor ? ph * 0.42 : (isHalf ? ph * 0.29 : ph * 0.18);

      ctx.strokeStyle = isMajor ? '#090d16' : (isHalf ? '#1e293b' : '#334155');
      ctx.lineWidth = isMajor ? 2.1 : (isHalf ? 1.5 : 1.05);
      ctx.beginPath(); ctx.moveTo(tx, py + 1); ctx.lineTo(tx, py + 1 + tickH); ctx.stroke();

      if (!opts.hideNumbers && isMajor && ((Math.round(val - startVal) % numStep === 0) || showDecimals)) {
        const lbl = showDecimals ? (Math.round(val * 100) / 100).toString() : String(Math.round(val * 10) / 10);
        ctx.font = `800 ${numSize}px Inter, system-ui, sans-serif`;
        ctx.textAlign = 'center'; ctx.textBaseline = 'top';
        ctx.fillStyle = 'rgba(254, 249, 195, 0.72)';
        ctx.fillText(lbl, tx + 0.7, py + ph * 0.47 + 0.8);
        ctx.fillStyle = '#090d16';
        ctx.fillText(lbl, tx, py + ph * 0.47);
      }
    }

    if (opts.unitLabel) {
      ctx.font = 'bold 11px Inter, sans-serif';
      const uW = ctx.measureText(opts.unitLabel).width;
      const lastTickX = xOrigin + span * pxPerUnit;
      ctx.textAlign = 'right';
      if (px + pw - uW - 8 > lastTickX + 4) {
        ctx.fillStyle = '#0f172a'; ctx.textBaseline = 'top';
        ctx.fillText(opts.unitLabel, px + pw - 6, py + 4);
      } else {
        ctx.fillStyle = '#fde047'; ctx.textBaseline = 'bottom';
        ctx.fillText(opts.unitLabel, px + pw - 2, py - 3);
      }
    }

    ctx.restore();
    return { xOrigin, pxPerUnit };
  }

  function drawRealisticEraser(ctx, x, y, lenPx, h) {
    ctx.save();
    const r = Math.min(10, h * 0.22);
    ctx.fillStyle = 'rgba(0,0,0,0.45)'; rRect(ctx, x + 3, y + h - 3, lenPx, 6, 3); ctx.fill();
    const wg = ctx.createLinearGradient(x, y, x, y + h);
    wg.addColorStop(0.0, '#ffffff'); wg.addColorStop(0.65, '#f1f5f9'); wg.addColorStop(1.0, '#cbd5e1');
    ctx.fillStyle = wg; rRect(ctx, x, y, lenPx, h, r); ctx.fill();

    const sleeveW = lenPx * 0.70;
    ctx.save(); rRect(ctx, x, y, sleeveW, h, 3); ctx.clip();
    const sg = ctx.createLinearGradient(x, y, x, y + h);
    sg.addColorStop(0.0, '#7dd3fc'); sg.addColorStop(0.45, '#38bdf8');
    sg.addColorStop(0.80, '#0284c7'); sg.addColorStop(1.0, '#0369a1');
    ctx.fillStyle = sg; ctx.fillRect(x, y, sleeveW, h);
    ctx.fillStyle = '#f8fafc'; ctx.fillRect(x + sleeveW * 0.34, y, sleeveW * 0.30, h * 0.80);
    ctx.fillStyle = '#1e3a8a'; ctx.fillRect(x, y + h * 0.78, sleeveW, h * 0.22);
    ctx.strokeStyle = 'rgba(255,255,255,0.22)'; ctx.lineWidth = 1;
    for (let gx = x + 6; gx < x + sleeveW - 4; gx += 4) {
      ctx.beginPath(); ctx.moveTo(gx, y + h * 0.81); ctx.lineTo(gx, y + h - 2); ctx.stroke();
    }
    ctx.restore();
    ctx.strokeStyle = '#94a3b8'; ctx.lineWidth = 1.6; rRect(ctx, x, y, lenPx, h, r); ctx.stroke();
    ctx.restore();
  }

  function drawRealisticPencil(ctx, x, y, lenPx, h) {
    ctx.save();
    const cy = y + h / 2;
    const eraserW = Math.min(20, lenPx * 0.11);
    const ferruleW = Math.min(22, lenPx * 0.11);
    const coneW = Math.min(44, lenPx * 0.22);
    const bodyX = x + eraserW + ferruleW;
    const bodyW = Math.max(10, lenPx - eraserW - ferruleW - coneW);
    const coneX = bodyX + bodyW;

    ctx.fillStyle = 'rgba(0,0,0,0.45)';
    ctx.beginPath(); ctx.ellipse(x + lenPx * 0.48, y + h + 2, lenPx * 0.46, 3.2, 0, 0, Math.PI * 2); ctx.fill();

    const eg = ctx.createLinearGradient(x, y, x, y + h);
    eg.addColorStop(0.0, '#fda4af'); eg.addColorStop(0.5, '#f43f5e'); eg.addColorStop(1.0, '#be123c');
    ctx.fillStyle = eg;
    ctx.beginPath(); ctx.roundRect(x, y + 1, eraserW + 4, h - 2, [h * 0.45, 0, 0, h * 0.45]); ctx.fill();
    ctx.fillStyle = 'rgba(255,255,255,0.4)';
    ctx.beginPath(); ctx.ellipse(x + eraserW * 0.45, y + h * 0.28, eraserW * 0.28, h * 0.1, 0, 0, Math.PI * 2); ctx.fill();

    const fx = x + eraserW;
    const fg = ctx.createLinearGradient(fx, y, fx, y + h);
    fg.addColorStop(0.0, '#e2e8f0'); fg.addColorStop(0.3, '#f8fafc');
    fg.addColorStop(0.65, '#94a3b8'); fg.addColorStop(1.0, '#475569');
    ctx.fillStyle = fg; ctx.fillRect(fx, y, ferruleW + 1, h);
    ctx.strokeStyle = '#334155'; ctx.lineWidth = 1.4;
    for (const f of [0.22, 0.50, 0.78]) {
      ctx.beginPath(); ctx.moveTo(fx + ferruleW * f, y); ctx.lineTo(fx + ferruleW * f, y + h); ctx.stroke();
    }

    const f1 = h * 0.28, f2 = h * 0.72;
    ctx.fillStyle = '#fde047'; ctx.fillRect(bodyX, y, bodyW, f1);
    ctx.fillStyle = '#f59e0b'; ctx.fillRect(bodyX, y + f1, bodyW, f2 - f1);
    ctx.fillStyle = '#b45309'; ctx.fillRect(bodyX, y + f2, bodyW, h - f2);
    ctx.strokeStyle = 'rgba(255,255,255,0.35)'; ctx.lineWidth = 1;
    ctx.beginPath(); ctx.moveTo(bodyX, y + f1); ctx.lineTo(bodyX + bodyW, y + f1); ctx.stroke();

    const cg = ctx.createLinearGradient(coneX, y, coneX, y + h);
    cg.addColorStop(0.0, '#fed7aa'); cg.addColorStop(0.55, '#fdba74'); cg.addColorStop(1.0, '#c2410c');
    ctx.fillStyle = cg;
    ctx.beginPath(); ctx.moveTo(coneX, y); ctx.lineTo(coneX + coneW, cy); ctx.lineTo(coneX, y + h);
    ctx.quadraticCurveTo(coneX + 5, y + f2, coneX, y + f2);
    ctx.quadraticCurveTo(coneX + 6, cy, coneX, y + f1);
    ctx.quadraticCurveTo(coneX + 5, y + 3, coneX, y);
    ctx.closePath(); ctx.fill();

    const leadX = coneX + coneW * 0.66;
    const tipYTop = lerp(y, cy, 0.66), tipYBot = lerp(y + h, cy, 0.66);
    const lg = ctx.createLinearGradient(leadX, tipYTop, leadX, tipYBot);
    lg.addColorStop(0.0, '#475569'); lg.addColorStop(0.35, '#1e293b'); lg.addColorStop(1.0, '#020617');
    ctx.fillStyle = lg;
    ctx.beginPath(); ctx.moveTo(leadX, tipYTop); ctx.lineTo(x + lenPx, cy); ctx.lineTo(leadX, tipYBot);
    ctx.closePath(); ctx.fill();

    ctx.strokeStyle = 'rgba(15,23,42,0.5)'; ctx.lineWidth = 1.1;
    ctx.beginPath(); ctx.moveTo(fx, y); ctx.lineTo(coneX, y); ctx.lineTo(x + lenPx, cy);
    ctx.lineTo(coneX, y + h); ctx.lineTo(fx, y + h); ctx.stroke();
    ctx.restore();
  }

  function drawRealisticChalk(ctx, x, y, lenPx, h) {
    ctx.save();
    const cy = y + h / 2;
    ctx.fillStyle = 'rgba(0,0,0,0.4)';
    ctx.beginPath(); ctx.ellipse(x + lenPx * 0.5, y + h + 2, lenPx * 0.48, 3, 0, 0, Math.PI * 2); ctx.fill();
    const chG = ctx.createLinearGradient(x, y, x, y + h);
    chG.addColorStop(0.0, '#ffffff'); chG.addColorStop(0.55, '#e2e8f0'); chG.addColorStop(1.0, '#94a3b8');
    ctx.fillStyle = chG;
    ctx.beginPath(); ctx.moveTo(x + 2, y); ctx.lineTo(x + lenPx - 4, y + 2);
    ctx.quadraticCurveTo(x + lenPx + 1, cy, x + lenPx - 4, y + h - 2);
    ctx.lineTo(x + 2, y + h); ctx.quadraticCurveTo(x - 1, cy, x + 2, y); ctx.closePath(); ctx.fill();
    ctx.fillStyle = '#cbd5e1';
    ctx.beginPath(); ctx.ellipse(x + lenPx - 4, cy, 4, h * 0.41, 0, 0, Math.PI * 2); ctx.fill();
    ctx.strokeStyle = '#94a3b8'; ctx.lineWidth = 1.2; ctx.stroke();
    ctx.restore();
  }

  function drawRealisticScrew(ctx, x, y, lenPx, h) {
    ctx.save();
    const cy = y + h / 2;
    const headW = Math.min(16, lenPx * 0.14), tipW = Math.min(18, lenPx * 0.16);
    const shankX = x + headW, shankW = Math.max(8, lenPx - headW - tipW), shankH = h * 0.48, sy = cy - shankH / 2;

    const hg = ctx.createLinearGradient(x, y, x, y + h);
    hg.addColorStop(0.0, '#f8fafc'); hg.addColorStop(0.45, '#94a3b8'); hg.addColorStop(1.0, '#334155');
    ctx.fillStyle = hg; rRect(ctx, x, y, headW, h, [5, 2, 2, 5]); ctx.fill();

    const sg = ctx.createLinearGradient(shankX, sy, shankX, sy + shankH);
    sg.addColorStop(0.0, '#e2e8f0'); sg.addColorStop(0.5, '#94a3b8'); sg.addColorStop(1.0, '#475569');
    ctx.fillStyle = sg; ctx.fillRect(shankX, sy, shankW, shankH);
    ctx.beginPath(); ctx.moveTo(shankX + shankW, sy); ctx.lineTo(x + lenPx, cy); ctx.lineTo(shankX + shankW, sy + shankH); ctx.closePath(); ctx.fill();

    ctx.strokeStyle = '#1e293b'; ctx.lineWidth = 1.7;
    for (let tx = shankX + 6; tx < shankX + shankW + tipW * 0.45; tx += 6.5) {
      const f = tx > shankX + shankW ? 1 - (tx - (shankX + shankW)) / tipW : 1;
      const th = (shankH / 2 + 2) * f;
      ctx.beginPath(); ctx.moveTo(tx - 2, cy - th); ctx.lineTo(tx + 2, cy + th); ctx.stroke();
    }
    ctx.restore();
  }

  function draw3DHoneybee(ctx, cx, cy, scale, prog) {
    ctx.save();
    ctx.translate(cx, cy);
    ctx.scale(scale, scale);

    ctx.fillStyle = 'rgba(255,255,255,0.06)';
    ctx.beginPath(); ctx.ellipse(10, 68, 130, 12, 0, 0, Math.PI * 2); ctx.fill();

    ctx.strokeStyle = '#334155'; ctx.lineWidth = 4.2; ctx.lineCap = 'round'; ctx.lineJoin = 'round';
    for (const leg of [[[-80, 12], [-96, 40], [-112, 62]], [[-42, 16], [-50, 44], [-58, 63]], [[10, 14], [18, 44], [32, 62]]]) {
      ctx.beginPath(); ctx.moveTo(leg[0][0], leg[0][1]); ctx.lineTo(leg[1][0], leg[1][1]); ctx.lineTo(leg[2][0], leg[2][1]); ctx.stroke();
    }

    ctx.save(); ctx.translate(-38, -22); ctx.rotate(-0.22);
    const wg1 = ctx.createLinearGradient(0, -10, 140, 10);
    wg1.addColorStop(0.0, 'rgba(226, 232, 240, 0.36)'); wg1.addColorStop(0.6, 'rgba(186, 230, 253, 0.24)'); wg1.addColorStop(1.0, 'rgba(248, 250, 252, 0.14)');
    ctx.fillStyle = wg1;
    ctx.beginPath(); ctx.moveTo(0, 0); ctx.bezierCurveTo(45, -34, 118, -32, 146, -12); ctx.bezierCurveTo(132, 10, 58, 18, 0, 4); ctx.closePath(); ctx.fill();
    ctx.strokeStyle = 'rgba(226, 232, 240, 0.45)'; ctx.lineWidth = 1.1; ctx.stroke();
    ctx.restore();

    ctx.save(); ctx.translate(64, 16); ctx.rotate(0.22);
    const abLen = 78, abH = 38;
    ctx.save(); ctx.beginPath(); ctx.ellipse(0, 0, abLen, abH, 0, 0, Math.PI * 2); ctx.clip();
    const abG = ctx.createRadialGradient(-18, -14, 6, 0, 0, abLen);
    abG.addColorStop(0.0, '#fef08a'); abG.addColorStop(0.42, '#f59e0b'); abG.addColorStop(0.78, '#b45309'); abG.addColorStop(1.0, '#451a03');
    ctx.fillStyle = abG; ctx.fillRect(-abLen, -abH, abLen * 2, abH * 2);

    const stripeXs = [-48, -22, 6, 34, 58];
    for (let i = 0; i < stripeXs.length; i++) {
      const sx = stripeXs[i], sw = i === 4 ? 18 : 13;
      const stG = ctx.createLinearGradient(0, -abH, 0, abH);
      stG.addColorStop(0.0, '#451a03'); stG.addColorStop(0.28, '#18181b'); stG.addColorStop(0.55, '#09090b'); stG.addColorStop(1.0, '#000000');
      ctx.fillStyle = stG;
      ctx.beginPath(); ctx.moveTo(sx, -abH); ctx.quadraticCurveTo(sx + sw * 0.55, 0, sx - 4, abH);
      ctx.lineTo(sx - sw - 4, abH); ctx.quadraticCurveTo(sx - sw * 0.45, 0, sx - sw, -abH); ctx.closePath(); ctx.fill();
    }
    ctx.fillStyle = 'rgba(255, 255, 255, 0.22)';
    ctx.beginPath(); ctx.ellipse(-10, -abH * 0.48, abLen * 0.65, abH * 0.18, -0.05, 0, Math.PI * 2); ctx.fill();
    ctx.restore();
    ctx.strokeStyle = 'rgba(253, 224, 71, 0.35)'; ctx.lineWidth = 1.5;
    ctx.beginPath(); ctx.ellipse(0, 0, abLen, abH, 0, 0, Math.PI * 2); ctx.stroke();
    ctx.restore();

    const thG = ctx.createRadialGradient(-56, -24, 6, -45, -6, 52);
    thG.addColorStop(0.0, '#fef08a'); thG.addColorStop(0.35, '#f59e0b'); thG.addColorStop(0.75, '#92400e'); thG.addColorStop(1.0, '#451a03');
    ctx.fillStyle = thG; ctx.beginPath(); ctx.ellipse(-44, -6, 48, 35, -0.1, 0, Math.PI * 2); ctx.fill();
    ctx.strokeStyle = '#fbbf24'; ctx.lineWidth = 1.2;
    for (let a = -2.4; a < -0.4; a += 0.22) {
      const fx = -44 + Math.cos(a) * 46, fy = -6 + Math.sin(a) * 33;
      ctx.beginPath(); ctx.moveTo(fx, fy); ctx.lineTo(fx + Math.cos(a) * 6, fy + Math.sin(a) * 6); ctx.stroke();
    }

    ctx.save(); ctx.translate(-52, -26); ctx.rotate(-0.08 + Math.sin(prog * Math.PI * 4) * 0.04);
    const wg2 = ctx.createLinearGradient(0, -18, 165, 16);
    wg2.addColorStop(0.0, 'rgba(248, 250, 252, 0.42)'); wg2.addColorStop(0.55, 'rgba(224, 242, 254, 0.28)'); wg2.addColorStop(1.0, 'rgba(255, 255, 255, 0.16)');
    ctx.fillStyle = wg2;
    ctx.beginPath(); ctx.moveTo(0, 0); ctx.bezierCurveTo(48, -32, 134, -36, 166, -16); ctx.bezierCurveTo(148, 10, 72, 22, 0, 8); ctx.closePath(); ctx.fill();
    ctx.strokeStyle = 'rgba(203, 213, 225, 0.58)'; ctx.lineWidth = 1.1; ctx.stroke();
    ctx.beginPath(); ctx.moveTo(6, 2); ctx.quadraticCurveTo(75, -18, 152, -16);
    ctx.moveTo(32, -2); ctx.quadraticCurveTo(85, 2, 136, -6); ctx.moveTo(58, -7); ctx.lineTo(98, -22); ctx.stroke();
    ctx.restore();

    const hdG = ctx.createRadialGradient(-105, -10, 4, -98, -4, 30);
    hdG.addColorStop(0.0, '#fef08a'); hdG.addColorStop(0.5, '#d97706'); hdG.addColorStop(1.0, '#451a03');
    ctx.fillStyle = hdG; ctx.beginPath(); ctx.ellipse(-98, -2, 23, 25, -0.15, 0, Math.PI * 2); ctx.fill();

    const eyG = ctx.createRadialGradient(-97, -9, 2, -93, -3, 18);
    eyG.addColorStop(0.0, '#64748b'); eyG.addColorStop(0.45, '#1e1b4b'); eyG.addColorStop(1.0, '#020617');
    ctx.fillStyle = eyG; ctx.beginPath(); ctx.ellipse(-93, -3, 11, 16, -0.25, 0, Math.PI * 2); ctx.fill();
    ctx.fillStyle = 'rgba(255,255,255,0.75)';
    ctx.beginPath(); ctx.ellipse(-96, -9, 3, 5, -0.3, 0, Math.PI * 2); ctx.fill();

    ctx.strokeStyle = '#1e293b'; ctx.lineWidth = 3.2; ctx.lineCap = 'round';
    ctx.beginPath(); ctx.moveTo(-112, -15); ctx.quadraticCurveTo(-132, -26, -144, -8);
    ctx.moveTo(-108, -18); ctx.quadraticCurveTo(-128, -38, -142, -26); ctx.stroke();

    const legs = [[[-86, 12], [-96, 36], [-104, 54], [-116, 65]], [[-46, 18], [-44, 42], [-56, 56], [-64, 65]], [[6, 18], [26, 46], [58, 60], [72, 66]]];
    for (let li = 0; li < legs.length; li++) {
      const pts = legs[li];
      ctx.strokeStyle = '#090d16'; ctx.lineWidth = li === 2 ? 7.5 : 5.5;
      ctx.beginPath(); ctx.moveTo(pts[0][0], pts[0][1]); for (let k = 1; k < pts.length; k++) ctx.lineTo(pts[k][0], pts[k][1]); ctx.stroke();
      ctx.strokeStyle = '#94a3b8'; ctx.lineWidth = 1.4;
      ctx.beginPath(); ctx.moveTo(pts[0][0], pts[0][1] - 1); ctx.lineTo(pts[1][0], pts[1][1] - 1); ctx.lineTo(pts[2][0], pts[2][1] - 1); ctx.stroke();
    }

    const p1 = clamp(prog * 3, 0, 1), p2 = clamp(prog * 3 - 0.8, 0, 1), p3 = clamp(prog * 3 - 1.6, 0, 1);
    if (p1 > 0.05) { ctx.globalAlpha = p1; drawBracketH(ctx, -125, -80, -76, -10, '#38bdf8', 'Head: 2 3/10', 'bold 12px Inter, sans-serif'); }
    if (p2 > 0.05) { ctx.globalAlpha = p2; drawBracketH(ctx, -78, 12, -48, -10, '#fbbf24', 'Thorax: 5 4/10', 'bold 12px Inter, sans-serif'); }
    if (p3 > 0.05) { ctx.globalAlpha = p3; drawBracketH(ctx, 16, 142, -74, -10, '#34d399', 'Abdomen: 7 5/10', 'bold 12px Inter, sans-serif'); }
    ctx.globalAlpha = clamp((prog - 0.65) / 0.35, 0, 1);
    if (ctx.globalAlpha > 0.05) {
      drawBracketH(ctx, -123, 142, 74, 11, '#4ade80', 'Total = 15 2/10 units', 'bold 15px Inter, sans-serif');
    }
    ctx.restore();
  }

  function drawPlaceValueComparison6456(ctx, rx, ry, rw, rh, prog) {
    ctx.save();
    const rowH = rh / 3;
    const stages = [
      { label: '1. Compare Units: Tie (6)', n1Pre: '6', n1Rest: '.456', n2Pre: '6', n2Rest: '.465', boxW: 16, frac1: 0.56, frac2: 0.56, note: 'Both have 6 units', col1: '#38bdf8', col2: '#38bdf8' },
      { label: '2. Compare Tenths: Tie (6.4)', n1Pre: '6.4', n1Rest: '56', n2Pre: '6.4', n2Rest: '65', boxW: 36, frac1: 0.72, frac2: 0.72, note: 'Both have 4 tenths', col1: '#fbbf24', col2: '#fbbf24' },
      { label: '3. Compare Hundredths: 5 < 6!', n1Pre: '6.45', n1Rest: '6', n2Pre: '6.46', n2Rest: '5', boxW: 48, frac1: 0.72, frac2: 0.86, note: '6.465 > 6.456', col1: '#34d399', col2: '#f472b6' }
    ];

    for (let i = 0; i < 3; i++) {
      const st = stages[i];
      const sp = clamp(prog * 3 - i * 0.75, 0, 1);
      if (sp <= 0.02) continue;
      ctx.save(); ctx.globalAlpha = easeOut(sp);
      const sy = ry + i * rowH;
      if (i > 0) {
        ctx.strokeStyle = 'rgba(148,163,184,0.22)'; ctx.setLineDash([4, 4]);
        ctx.beginPath(); ctx.moveTo(rx + 6, sy); ctx.lineTo(rx + rw - 6, sy); ctx.stroke(); ctx.setLineDash([]);
      }
      ctx.font = 'bold 12px Inter, sans-serif'; ctx.fillStyle = st.col2; ctx.textAlign = 'left';
      ctx.fillText(st.label, rx + 8, sy + 18);

      const nx = rx + 18, yTop = sy + rowH * 0.42, yMid = sy + rowH * 0.62, yBot = sy + rowH * 0.80;
      const xStart = rx + rw * 0.31, xEnd = rx + rw * 0.96;
      ctx.strokeStyle = '#64748b'; ctx.lineWidth = 1.8;
      ctx.beginPath(); ctx.moveTo(xStart, sy + 28); ctx.lineTo(xStart, sy + rowH - 12); ctx.stroke();

      for (const [yy, pre, rest, cc, f] of [[yTop, st.n1Pre, st.n1Rest, st.col1, st.frac1], [yBot, st.n2Pre, st.n2Rest, st.col2, st.frac2]]) {
        ctx.font = 'bold 15px monospace'; ctx.textAlign = 'left'; ctx.textBaseline = 'middle';
        const pw = ctx.measureText(pre).width;
        const dynBoxW = Math.ceil(pw + 6);
        drawArrow(ctx, nx + dynBoxW * 0.5, yy - 24, nx + dynBoxW * 0.5, yy - 12, '#ef4444', 1.8, 5);
        ctx.strokeStyle = cc; ctx.lineWidth = 1.6;
        rRect(ctx, nx - 1, yy - 11, dynBoxW, 20, 3); ctx.stroke();

        ctx.fillStyle = '#f8fafc'; ctx.fillText(pre, nx + 2, yy);
        ctx.fillStyle = '#94a3b8'; ctx.fillText(rest, nx + dynBoxW + 1, yy);

        const axTo = lerp(xStart, xEnd, f * easeOut(sp));
        drawArrow(ctx, xStart, yy, axTo, yy, cc, 2.2, 7);
      }

      ctx.strokeStyle = '#e2e8f0'; ctx.lineWidth = 1.8;
      ctx.beginPath(); ctx.moveTo(xStart, yMid); ctx.lineTo(xEnd, yMid); ctx.stroke();

      if (i === 0) {
        const tx = lerp(xStart, xEnd, 0.56);
        ctx.beginPath(); ctx.moveTo(tx, yMid - 8); ctx.lineTo(tx, yMid + 8); ctx.stroke();
        ctx.font = 'bold 13px Inter, sans-serif'; ctx.fillStyle = '#e2e8f0'; ctx.textAlign = 'center'; ctx.textBaseline = 'top';
        ctx.fillText('6', tx, yMid + 10);
      } else if (i === 1) {
        for (const [fr, txLbl] of [[0.56, '6'], [0.72, '6.4']]) {
          const tx = lerp(xStart, xEnd, fr);
          ctx.beginPath(); ctx.moveTo(tx, yMid - 8); ctx.lineTo(tx, yMid + 8); ctx.stroke();
          ctx.font = 'bold 13px Inter, sans-serif'; ctx.fillStyle = '#e2e8f0'; ctx.textAlign = 'center'; ctx.textBaseline = 'top';
          ctx.fillText(txLbl, tx, yMid + 10);
        }
      } else {
        for (const [fr, txLbl, up, col] of [[0.42, '6', false, '#94a3b8'], [0.58, '6.4', false, '#94a3b8'], [0.73, '6.45', true, '#34d399'], [0.89, '6.46', false, '#f472b6']]) {
          const tx = lerp(xStart, xEnd, fr);
          ctx.strokeStyle = col; ctx.lineWidth = up || col === '#f472b6' ? 2 : 1.4;
          ctx.beginPath(); ctx.moveTo(tx, up ? yTop - 6 : yMid - 8); ctx.lineTo(tx, col === '#f472b6' ? yBot + 6 : yMid + 8); ctx.stroke();
          ctx.font = 'bold 12px Inter, sans-serif'; ctx.fillStyle = col; ctx.textAlign = 'center';
          ctx.textBaseline = up ? 'bottom' : 'top';
          ctx.fillText(txLbl, tx, up ? yTop - 8 : (col === '#f472b6' ? yBot + 8 : yMid + 10));
        }
      }

      ctx.font = 'bold 12px Inter, sans-serif'; ctx.fillStyle = i === 2 ? '#4ade80' : '#94a3b8';
      ctx.textAlign = 'right'; ctx.textBaseline = 'top';
      ctx.fillText(st.note, rx + rw - 6, sy + 16);
      ctx.restore();
    }
    ctx.restore();
  }

  function drawNumberLineBoxes(ctx, rx, ry, rw, rh, prog) {
    ctx.save();
    const specs = [
      { title: 'Line 1 (5 to 10, step = 0.5)', leftLbl: '5', leftIdx: 0, rightLbl: '10', rightIdx: 10, totalTicks: 11,
        boxes: [{ idx: 2, letter: 'a', val: '6', col: '#38bdf8' }, { idx: 5, letter: 'b', val: '7.5', col: '#fbbf24' }, { idx: 9, letter: 'c', val: '9.5', col: '#34d399' }] },
      { title: 'Line 2 (8 to 8.1, step = 0.01)', leftLbl: '8', leftIdx: 0, rightLbl: '8.1', rightIdx: 10, totalTicks: 11,
        boxes: [{ idx: 1, letter: 'd', val: '8.01', col: '#38bdf8' }, { idx: 5, letter: 'e', val: '8.05', col: '#4ade80' }] },
      { title: 'Line 3 (4.3 to 4.8, step = 0.05)', leftLbl: '4.3', leftIdx: 0, rightLbl: '4.8', rightIdx: 10, totalTicks: 12,
        boxes: [{ idx: 1, letter: 'f', val: '4.35', col: '#38bdf8' }, { idx: 4, letter: 'g', val: '4.5', col: '#fbbf24' }, { idx: 11, letter: 'h', val: '4.85', col: '#f472b6' }] }
    ];

    const bandH = rh / 3, x1 = rx + 20, x2 = rx + rw - 20, lx1 = x1 + 22, lx2 = x2 - 22;
    for (let si = 0; si < specs.length; si++) {
      const sp = specs[si], by = ry + si * bandH, lineY = by + 46, boxY = by + 98;
      const pLine = easeOut(clamp(prog * 2.2 - si * 0.45, 0, 1));
      const pVal = easeOut(clamp((prog - 0.48) * 2.4 - si * 0.15, 0, 1));
      ctx.save(); ctx.globalAlpha = pLine;

      ctx.font = 'bold 13px Inter, sans-serif'; ctx.fillStyle = '#94a3b8'; ctx.textAlign = 'left';
      ctx.fillText(sp.title, rx + 10, by + 16);
      drawDoubleArrowLine(ctx, x1, x2, lineY, '#e2e8f0', 2.2);

      const stepPx = (lx2 - lx1) / (sp.totalTicks - 1);
      for (let ti = 0; ti < sp.totalTicks; ti++) {
        const tx = lx1 + ti * stepPx;
        ctx.strokeStyle = (ti === sp.leftIdx || ti === sp.rightIdx) ? '#38bdf8' : '#cbd5e1';
        ctx.lineWidth = (ti === sp.leftIdx || ti === sp.rightIdx) ? 2.6 : 1.8;
        ctx.beginPath(); ctx.moveTo(tx, lineY - 10); ctx.lineTo(tx, lineY + 10); ctx.stroke();

        if (ti === sp.leftIdx || ti === sp.rightIdx) {
          const lbl = ti === sp.leftIdx ? sp.leftLbl : sp.rightLbl;
          ctx.font = 'bold 15px Inter, sans-serif'; ctx.fillStyle = '#38bdf8'; ctx.textAlign = 'center'; ctx.textBaseline = 'top';
          ctx.fillText(lbl, tx, lineY + 14);
        }
      }

      for (const b of sp.boxes) {
        const bx = lx1 + b.idx * stepPx;
        drawArrow(ctx, bx, lineY + 10, bx, boxY - 2, b.col, 2.0, 7);
        const bw = 54, bh = 38;
        ctx.strokeStyle = b.col; ctx.lineWidth = 2.0; ctx.strokeRect(bx - bw / 2, boxY, bw, bh);
        ctx.font = 'bold 11px Inter, sans-serif'; ctx.fillStyle = b.col; ctx.textAlign = 'left'; ctx.textBaseline = 'top';
        ctx.fillText(b.letter, bx - bw / 2 + 4, boxY + 3);
        ctx.font = 'bold 16px Kalam, cursive'; ctx.fillStyle = pVal > 0.3 ? '#4ade80' : '#94a3b8';
        ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
        ctx.fillText(pVal > 0.3 ? b.val : '?', bx + 3, boxY + bh * 0.56);
      }
      ctx.restore();
    }
    ctx.restore();
  }

  // Master Diagram Switch — 58/58 Unique Custom Diagrams (Zero Generic Bars!)
  function renderDiagram(ctx, slide, rx, ry, rw, rh, t, hookEnd) {
    const dt = slide.diag && slide.diag.type ? slide.diag.type : '';
    const dur = Math.max(4, slide.t1 - slide.t0);
    const prog = clamp(t / Math.min(dur * 0.85, 16), 0, 1);
    const cx = rx + rw / 2, cy = ry + rh / 2;

    switch (dt) {
      // ================ PART 1 (Slides 1-8) ================
      case 'screws_magnify_3d': {
        ctx.save();
        ctx.font = 'bold 15px Inter, sans-serif'; ctx.fillStyle = '#38bdf8'; ctx.textAlign = 'center';
        ctx.fillText('Sonu\'s Screws Split 1 cm Into 10 Tenths (1/10 cm)', cx, ry + 20);
        const rw0 = rw * 0.92, rx0 = cx - rw0 / 2;
        const r1 = drawRealisticRuler(ctx, rx0, ry + 130, rw0, 56, 0, 5, 10, { unitLabel: 'cm', numSize: 18 });
        const s1Len = 2.7 * r1.pxPerUnit;
        drawRealisticScrew(ctx, r1.xOrigin, ry + 78, s1Len, 42);
        ctx.strokeStyle = 'rgba(56,189,248,0.55)'; ctx.lineWidth = 1.5;
        ctx.beginPath(); ctx.moveTo(r1.xOrigin, ry + 66); ctx.lineTo(r1.xOrigin, ry + 190); ctx.stroke();
        const tx1 = r1.xOrigin + s1Len;
        ctx.save(); ctx.strokeStyle = '#ef4444'; ctx.lineWidth = 2.2; ctx.setLineDash([4, 3]);
        ctx.beginPath(); ctx.moveTo(tx1, ry + 99); ctx.lineTo(tx1, ry + 132); ctx.stroke(); ctx.restore();
        ctx.fillStyle = '#38bdf8'; ctx.font = 'bold 15px Kalam, cursive'; ctx.fillText('Left Screw = 2 7/10 cm', tx1 - 16, ry + 56);

        drawRealisticRuler(ctx, cx - 125, ry + 208, 250, 56, 2, 3, 10, { showDecimals: true, numSize: 15, unitLabel: 'zoom' });
        ctx.fillStyle = '#fbbf24'; ctx.font = 'bold 13px Inter, sans-serif';
        ctx.fillText('1 cm = 10 equal parts => 1 tick = 1/10 cm', cx, ry + 280);

        const r2 = drawRealisticRuler(ctx, rx0, ry + 390, rw0, 56, 0, 5, 10, { unitLabel: 'cm', numSize: 18 });
        const s2Len = 3.2 * r2.pxPerUnit;
        drawRealisticScrew(ctx, r2.xOrigin, ry + 338, s2Len, 42);
        ctx.strokeStyle = 'rgba(56,189,248,0.55)'; ctx.lineWidth = 1.5;
        ctx.beginPath(); ctx.moveTo(r2.xOrigin, ry + 328); ctx.lineTo(r2.xOrigin, ry + 450); ctx.stroke();
        const tx2 = r2.xOrigin + s2Len;
        ctx.save(); ctx.strokeStyle = '#ef4444'; ctx.lineWidth = 2.2; ctx.setLineDash([4, 3]);
        ctx.beginPath(); ctx.moveTo(tx2, ry + 359); ctx.lineTo(tx2, ry + 392); ctx.stroke(); ctx.restore();
        ctx.fillStyle = '#4ade80'; ctx.font = 'bold 15px Kalam, cursive'; ctx.fillText('Right Screw = 3 2/10 cm', tx2 - 20, ry + 318);
        ctx.fillStyle = '#fde047'; ctx.font = 'bold 15px Inter, sans-serif';
        ctx.fillText('Difference = 3 2/10 - 2 7/10 = 5/10 = 1/2 cm', cx, ry + rh - 24);
        ctx.restore();
        break;
      }

      case 'objects_on_3_rulers_3d': {
        ctx.save();
        ctx.font = 'bold 14px Inter, sans-serif'; ctx.fillStyle = '#fbbf24'; ctx.textAlign = 'center';
        ctx.fillText('Aligned at Blue 0 — Follow Red Dashed Drop Lines!', cx, ry + 16);
        const rw0 = rw * 0.94, rx0 = cx - rw0 / 2, band = (rh - 34) / 3;
        const items = [
          { kind: 'eraser', val: 2.4, lbl: 'Eraser = 2 4/10 cm', col: '#38bdf8', h: 52 },
          { kind: 'pencil', val: 4.5, lbl: 'Pencil = 4 5/10 cm (4 1/2 cm)', col: '#fde047', h: 30 },
          { kind: 'chalk',  val: 1.4, lbl: 'Chalk = 1 4/10 cm', col: '#4ade80', h: 28 }
        ];
        let zeroLineX = 0;
        for (let i = 0; i < 3; i++) {
          const it = items[i], by = ry + 30 + i * band, rY = by + band * 0.56, rH = Math.min(54, band * 0.36);
          const sc = drawRealisticRuler(ctx, rx0, rY, rw0, rH, 0, 5, 10, { unitLabel: 'cm', numSize: Math.max(15, Math.round(rH * 0.39)) });
          zeroLineX = sc.xOrigin;
          const objW = it.val * sc.pxPerUnit, objY = rY - it.h - 16;
          if (it.kind === 'eraser') drawRealisticEraser(ctx, sc.xOrigin, objY, objW, it.h);
          else if (it.kind === 'pencil') drawRealisticPencil(ctx, sc.xOrigin, objY, objW, it.h);
          else drawRealisticChalk(ctx, sc.xOrigin, objY, objW, it.h);
          const tipX = sc.xOrigin + objW, tipY = it.kind === 'eraser' ? objY + it.h : objY + it.h / 2;
          ctx.strokeStyle = '#ef4444'; ctx.lineWidth = 2.4; ctx.setLineDash([4, 3]);
          ctx.beginPath(); ctx.moveTo(tipX, tipY); ctx.lineTo(tipX, rY + 2); ctx.stroke(); ctx.setLineDash([]);
          ctx.fillStyle = '#ef4444'; ctx.beginPath(); ctx.arc(tipX, rY + 1, 3.8, 0, Math.PI * 2); ctx.fill();
          ctx.font = 'bold 14px Kalam, cursive'; ctx.fillStyle = it.col; ctx.textAlign = 'left';
          ctx.fillText(it.lbl, sc.xOrigin + objW * 0.08, objY - 6);
        }
        if (zeroLineX > 0) {
          ctx.strokeStyle = 'rgba(56, 189, 248, 0.72)'; ctx.lineWidth = 2.0;
          ctx.beginPath(); ctx.moveTo(zeroLineX, ry + 32); ctx.lineTo(zeroLineX, ry + rh - 8); ctx.stroke();
        }
        ctx.restore();
        break;
      }

      case 'tenths_chocolate_and_speech_3d': {
        ctx.save();
        ctx.font = 'bold 14px Inter, sans-serif'; ctx.fillStyle = '#38bdf8'; ctx.textAlign = 'center';
        ctx.fillText('3 4/10 = 3 Full 10-Slice Wheels + 4 Tenth Wedges = 34/10', cx, ry + 20);
        // 4 Circular 10-slice 3D wafer discs!
        const rad = Math.min(46, rw * 0.105);
        for (let w = 0; w < 4; w++) {
          const wx = rx + (rw / 4) * (w + 0.5), wy = ry + 115;
          const slices = w < 3 ? 10 : 4;
          for (let s = 0; s < 10; s++) {
            const a0 = -Math.PI / 2 + (s / 10) * Math.PI * 2;
            const a1 = a0 + (Math.PI * 2) / 10 - 0.04;
            const active = s < slices;
            ctx.fillStyle = active ? (w < 3 ? '#f59e0b' : '#38bdf8') : 'rgba(148,163,184,0.14)';
            ctx.beginPath(); ctx.moveTo(wx, wy); ctx.arc(wx, wy, rad, a0, a1); ctx.closePath(); ctx.fill();
            ctx.strokeStyle = '#090d16'; ctx.lineWidth = 1.4; ctx.stroke();
          }
          ctx.font = 'bold 13px monospace'; ctx.fillStyle = w < 3 ? '#fde047' : '#38bdf8'; ctx.textAlign = 'center';
          ctx.fillText(w < 3 ? '10/10' : '4/10', wx, wy + rad + 20);
        }

        // Reading Aloud Orbit Badges (Circular Medals, ZERO bars!)
        const prompts = [
          ['4 1/10', '"four and one-tenth"', 4.1, '#38bdf8'],
          ['4/10', '"four-tenths"', 0.4, '#f472b6'],
          ['41/10', '"forty-one tenths" (= 4 1/10)', 4.1, '#4ade80'],
          ['41 1/10', '"forty-one & one-tenth" (411/10!)', 9.9, '#fbbf24']
        ];
        ctx.font = 'bold 13px Inter, sans-serif'; ctx.fillStyle = '#fde047';
        ctx.fillText('Read Aloud & Value Scale (pp. 48-49):', cx, ry + 220);
        for (let i = 0; i < 4; i++) {
          const [num, words, _, col] = prompts[i];
          const py = ry + 266 + i * 74;
          draw3DSphere(ctx, rx + 58, py, 26, '#f8fafc', col, '#0f172a');
          ctx.font = 'bold 11.5px Inter, sans-serif'; ctx.fillStyle = '#090d16'; ctx.textAlign = 'center';
          ctx.fillText(num, rx + 58, py + 4);
          ctx.font = 'bold 15px Kalam, cursive'; ctx.fillStyle = col; ctx.textAlign = 'left';
          ctx.fillText(words, rx + 96, py + 5);
        }
        ctx.restore();
        break;
      }

      case 'usb_pencilbox_scale_3d': {
        ctx.save();
        ctx.font = 'bold 14px Inter, sans-serif'; ctx.fillStyle = '#38bdf8'; ctx.textAlign = 'center';
        ctx.fillText('Objects 1 & 2 on 0..5 Tenths Ruler (p. 49)', cx, ry + 18);
        const rw0 = rw * 0.92, rx0 = cx - rw0 / 2;
        // 1. Metallic-blue 3D USB Drive (4.8)
        const sc1 = drawRealisticRuler(ctx, rx0, ry + 165, rw0, 52, 0, 5, 10, { unitLabel: 'units', numSize: 17 });
        const uLen = 4.8 * sc1.pxPerUnit;
        draw3DBox(ctx, sc1.xOrigin, ry + 100, uLen * 0.80, 38, 12, '#0284c7', '#38bdf8', '#0369a1');
        draw3DBox(ctx, sc1.xOrigin + uLen * 0.80, ry + 108, uLen * 0.20, 22, 10, '#cbd5e1', '#f8fafc', '#64748b');
        ctx.fillStyle = '#0f172a'; ctx.fillRect(sc1.xOrigin + uLen * 0.88, ry + 113, 6, 5); ctx.fillRect(sc1.xOrigin + uLen * 0.88, ry + 121, 6, 5);
        const txU = sc1.xOrigin + uLen;
        ctx.save(); ctx.strokeStyle = '#ef4444'; ctx.lineWidth = 2.3; ctx.setLineDash([4, 3]);
        ctx.beginPath(); ctx.moveTo(txU, ry + 119); ctx.lineTo(txU, ry + 166); ctx.stroke(); ctx.restore();
        ctx.font = 'bold 15px Kalam, cursive'; ctx.fillStyle = '#38bdf8'; ctx.textAlign = 'left';
        ctx.fillText('1. USB Drive = 4 8/10 = 48/10 units', sc1.xOrigin + 8, ry + 76);

        // 2. Red hinged 3D Pencil Box (2.9)
        const sc2 = drawRealisticRuler(ctx, rx0, ry + 395, rw0, 52, 0, 5, 10, { unitLabel: 'units', numSize: 17 });
        const bLen = 2.9 * sc2.pxPerUnit;
        draw3DBox(ctx, sc2.xOrigin, ry + 322, bLen, 44, 14, '#e11d48', '#fb7185', '#9f1239', '#fecdd3');
        ctx.strokeStyle = '#fff1f2'; ctx.lineWidth = 1.6; ctx.beginPath(); ctx.moveTo(sc2.xOrigin + 4, ry + 338); ctx.lineTo(sc2.xOrigin + bLen - 4, ry + 338); ctx.stroke();
        const txB = sc2.xOrigin + bLen;
        ctx.save(); ctx.strokeStyle = '#ef4444'; ctx.lineWidth = 2.3; ctx.setLineDash([4, 3]);
        ctx.beginPath(); ctx.moveTo(txB, ry + 345); ctx.lineTo(txB, ry + 396); ctx.stroke(); ctx.restore();
        ctx.fillStyle = '#fb7185'; ctx.fillText('2. Pencil Box = 2 9/10 = 29/10 units', sc2.xOrigin + 8, ry + 298);
        ctx.restore();
        break;
      }

      case 'thumb_leaf_scale_3d': {
        ctx.save();
        ctx.font = 'bold 14px Inter, sans-serif'; ctx.fillStyle = '#4ade80'; ctx.textAlign = 'center';
        ctx.fillText('Objects 3 & 4: Glove Thumb (1.5) & Leaf (10.7)', cx, ry + 18);
        const rw0 = rw * 0.92, rx0 = cx - rw0 / 2;
        // 3. 3D Glove Thumb (1.5 on 0..5 scale)
        const sc1 = drawRealisticRuler(ctx, rx0, ry + 165, rw0, 52, 0, 5, 10, { unitLabel: 'units', numSize: 17 });
        const tLen = 1.5 * sc1.pxPerUnit;
        const tg = ctx.createLinearGradient(sc1.xOrigin, ry + 102, sc1.xOrigin, ry + 142);
        tg.addColorStop(0, '#fdba74'); tg.addColorStop(0.5, '#f97316'); tg.addColorStop(1, '#c2410c');
        ctx.fillStyle = tg; rRect(ctx, sc1.xOrigin, ry + 104, tLen, 36, [4, 18, 18, 4]); ctx.fill();
        ctx.fillStyle = '#ffedd5'; rRect(ctx, sc1.xOrigin + tLen - 26, ry + 111, 20, 20, 8); ctx.fill();
        const txT = sc1.xOrigin + tLen;
        ctx.save(); ctx.strokeStyle = '#ef4444'; ctx.lineWidth = 2.3; ctx.setLineDash([4, 3]);
        ctx.beginPath(); ctx.moveTo(txT, ry + 122); ctx.lineTo(txT, ry + 166); ctx.stroke(); ctx.restore();
        ctx.font = 'bold 15px Kalam, cursive'; ctx.fillStyle = '#fb923c'; ctx.textAlign = 'left';
        ctx.fillText('3. Thumb = 1 5/10 = 15/10 units', sc1.xOrigin + 8, ry + 84);

        // 4. 3D Veined Green Leaf (10.7 on 0..11 scale)
        const sc2 = drawRealisticRuler(ctx, rx0, ry + 395, rw0, 52, 0, 11, 10, { unitLabel: 'units', numSize: 15, numStep: 2 });
        const lLen = 10.7 * sc2.pxPerUnit;
        const lg = ctx.createLinearGradient(sc2.xOrigin, ry + 312, sc2.xOrigin + lLen, ry + 365);
        lg.addColorStop(0, '#15803d'); lg.addColorStop(0.5, '#22c55e'); lg.addColorStop(1, '#86efac');
        ctx.fillStyle = lg;
        ctx.beginPath(); ctx.moveTo(sc2.xOrigin, ry + 340);
        ctx.bezierCurveTo(sc2.xOrigin + lLen * 0.35, ry + 292, sc2.xOrigin + lLen * 0.78, ry + 315, sc2.xOrigin + lLen, ry + 340);
        ctx.bezierCurveTo(sc2.xOrigin + lLen * 0.78, ry + 368, sc2.xOrigin + lLen * 0.35, ry + 382, sc2.xOrigin, ry + 340);
        ctx.fill();
        ctx.strokeStyle = '#dcfce7'; ctx.lineWidth = 1.8;
        ctx.beginPath(); ctx.moveTo(sc2.xOrigin + 4, ry + 340); ctx.lineTo(sc2.xOrigin + lLen - 4, ry + 340); ctx.stroke();
        const txL = sc2.xOrigin + lLen;
        ctx.save(); ctx.strokeStyle = '#ef4444'; ctx.lineWidth = 2.3; ctx.setLineDash([4, 3]);
        ctx.beginPath(); ctx.moveTo(txL, ry + 340); ctx.lineTo(txL, ry + 396); ctx.stroke(); ctx.restore();
        ctx.fillStyle = '#4ade80'; ctx.fillText('4. Leaf = 10 7/10 = 107/10 units', sc2.xOrigin + 8, ry + 286);
        ctx.restore();
        break;
      }

      case 'tenths_mountain_peaks_3d': {
        ctx.save();
        ctx.font = 'bold 14px Inter, sans-serif'; ctx.fillStyle = '#fbbf24'; ctx.textAlign = 'center';
        ctx.fillText('Mountain Ridge Ascent in Increasing Order (p. 49)', cx, ry + 20);
        const camps = [
          ['4/10', '4/10', 0.08, '#38bdf8'], ['9/10', '9/10', 0.16, '#38bdf8'],
          ['1 7/10', '17/10', 0.28, '#34d399'], ['6 7/10', '67/10', 0.50, '#34d399'],
          ['7 6/10', '76/10', 0.59, '#fbbf24'], ['10 5/10', '105/10', 0.76, '#fbbf24'],
          ['130/10', '130/10', 0.90, '#f472b6'], ['13 1/10', '131/10', 0.97, '#4ade80']
        ];
        // Glowing mountain silhouette curve!
        const xA = rx + 26, xB = rx + rw - 24, yBot = ry + rh - 54, yTop = ry + 95;
        ctx.beginPath(); ctx.moveTo(xA, yBot);
        for (let i = 0; i < camps.length; i++) {
          const px = lerp(xA + 18, xB - 18, i / 7);
          const py = lerp(yBot - 24, yTop + 30, camps[i][2]);
          ctx.lineTo(px, py);
        }
        ctx.lineTo(xB, yBot); ctx.closePath();
        const mg = ctx.createLinearGradient(0, yTop, 0, yBot);
        mg.addColorStop(0, 'rgba(56,189,248,0.28)'); mg.addColorStop(1, 'rgba(15,23,42,0.08)');
        ctx.fillStyle = mg; ctx.fill();
        ctx.strokeStyle = '#38bdf8'; ctx.lineWidth = 2.6; ctx.stroke();

        // Flagpoles & staggered labels along mountain ridge (zero overlaps!)
        for (let i = 0; i < 8; i++) {
          const [lbl, fracLbl, elev, col] = camps[i];
          const px = lerp(xA + 22, xB - 24, i / 7);
          const py = lerp(yBot - 26, yTop + 42, elev);
          const poleH = (i % 2 === 0) ? 24 : 44;
          ctx.strokeStyle = '#e2e8f0'; ctx.lineWidth = 1.6;
          ctx.beginPath(); ctx.moveTo(px, py); ctx.lineTo(px, py - poleH); ctx.stroke();
          ctx.fillStyle = col;
          ctx.beginPath(); ctx.moveTo(px, py - poleH); ctx.lineTo(px + 16, py - poleH + 6); ctx.lineTo(px, py - poleH + 12); ctx.closePath(); ctx.fill();
          ctx.font = 'bold 11.5px Inter, sans-serif'; ctx.fillStyle = col; ctx.textAlign = i === 7 ? 'right' : 'center';
          ctx.fillText(lbl, i === 7 ? px + 14 : px, py - poleH - 8);
          ctx.font = '10.5px monospace'; ctx.fillStyle = '#cbd5e1'; ctx.textAlign = 'center';
          ctx.fillText(fracLbl, px, py + 20);
        }
        ctx.restore();
        break;
      }

      case 'four_fortyone_balance_3d': {
        ctx.save();
        ctx.font = 'bold 14px Inter, sans-serif'; ctx.fillStyle = '#fbbf24'; ctx.textAlign = 'center';
        ctx.fillText('Balance Test: 4/10 < 41/10 (= 4 1/10) < 41 1/10 (p. 50)', cx, ry + 20);
        // Center horizontal brass balance showing 41/10 === 4 1/10!
        const by = ry + 175;
        ctx.fillStyle = '#94a3b8';
        ctx.beginPath(); ctx.moveTo(cx - 24, by + 58); ctx.lineTo(cx, by); ctx.lineTo(cx + 24, by + 58); ctx.closePath(); ctx.fill();
        ctx.strokeStyle = '#fbbf24'; ctx.lineWidth = 5;
        ctx.beginPath(); ctx.moveTo(cx - 125, by); ctx.lineTo(cx + 125, by); ctx.stroke();
        draw3DSphere(ctx, cx - 105, by - 26, 26, '#fef08a', '#38bdf8', '#0369a1');
        draw3DSphere(ctx, cx + 105, by - 26, 26, '#fef08a', '#38bdf8', '#0369a1');
        ctx.font = 'bold 14px monospace'; ctx.fillStyle = '#f8fafc'; ctx.textAlign = 'center';
        ctx.fillText('41/10', cx - 105, by - 21); ctx.fillText('4 1/10', cx + 105, by - 21);
        ctx.fillStyle = '#4ade80'; ctx.font = 'bold 16px Inter, sans-serif';
        ctx.fillText('EQUAL! (= 4.1)', cx, by - 62);

        // Size Orbs Showcase below: tiny 4/10, medium 41/10, giant 41 1/10!
        const oy = ry + 345;
        draw3DSphere(ctx, rx + 85, oy + 26, 14, '#e0f2fe', '#38bdf8', '#0c4a6e');
        draw3DSphere(ctx, cx, oy + 10, 34, '#d1fae5', '#10b981', '#064e3b');
        draw3DSphere(ctx, rx + rw - 95, oy - 12, 62, '#fef08a', '#f59e0b', '#78350f');
        ctx.font = 'bold 15px Kalam, cursive';
        ctx.fillStyle = '#38bdf8'; ctx.fillText('4/10 (0.4)', rx + 85, oy + 72);
        ctx.fillStyle = '#4ade80'; ctx.fillText('41/10 = 4 1/10', cx, oy + 72);
        ctx.fillStyle = '#fbbf24'; ctx.fillText('41 1/10 (= 411/10)', rx + rw - 95, oy + 72);
        ctx.restore();
        break;
      }

      case 'sonu_arm_3_methods_3d': {
        ctx.save();
        ctx.font = 'bold 14px Inter, sans-serif'; ctx.fillStyle = '#38bdf8'; ctx.textAlign = 'center';
        ctx.fillText('Sonu\'s Arm + 10-Slice Carry Ring: 2 7/10 + 3 6/10 = 6 3/10', cx, ry + 18);
        const elbX = cx - 12, elbY = ry + 138, shX = cx + 115, shY = ry + 64, wrX = cx - 135, wrY = ry + 86;
        ctx.lineCap = 'round';
        ctx.strokeStyle = '#b45309'; ctx.lineWidth = 22; ctx.beginPath(); ctx.moveTo(shX, shY); ctx.lineTo(elbX, elbY); ctx.stroke();
        ctx.strokeStyle = '#fbbf24'; ctx.lineWidth = 12; ctx.beginPath(); ctx.moveTo(shX, shY - 2); ctx.lineTo(elbX, elbY - 2); ctx.stroke();
        ctx.strokeStyle = '#0369a1'; ctx.lineWidth = 18; ctx.beginPath(); ctx.moveTo(elbX, elbY); ctx.lineTo(wrX, wrY); ctx.stroke();
        ctx.strokeStyle = '#38bdf8'; ctx.lineWidth = 10; ctx.beginPath(); ctx.moveTo(elbX, elbY - 2); ctx.lineTo(wrX, wrY - 2); ctx.stroke();
        ctx.fillStyle = '#f8fafc'; ctx.beginPath(); ctx.arc(elbX, elbY, 9, 0, Math.PI * 2); ctx.fill();
        ctx.font = 'bold 13px Kalam, cursive';
        ctx.fillStyle = '#38bdf8'; ctx.fillText('Forearm: 2 7/10', wrX + 45, wrY - 20);
        ctx.fillStyle = '#fde047'; ctx.fillText('Upper Arm: 3 6/10', shX - 45, shY - 14);

        // Circular 10-slot Carry Wheel + Leftover 3 tenths below!
        const wy = ry + 268, wx = cx - 72;
        for (let s = 0; s < 10; s++) {
          const a0 = -Math.PI / 2 + (s / 10) * Math.PI * 2, a1 = a0 + (Math.PI * 2) / 10 - 0.05;
          ctx.fillStyle = s < 7 ? '#38bdf8' : '#fbbf24';
          ctx.beginPath(); ctx.moveTo(wx, wy); ctx.arc(wx, wy, 48, a0, a1); ctx.closePath(); ctx.fill();
        }
        ctx.font = 'bold 12.5px Inter, sans-serif'; ctx.fillStyle = '#4ade80';
        ctx.fillText('7/10 + 3/10 = 10/10 = +1 Whole!', wx, wy + 68);
        // 3 remaining yellow wedges beside wheel
        for (let s = 0; s < 3; s++) {
          const a0 = -0.3 + s * 0.58, a1 = a0 + 0.50;
          ctx.fillStyle = '#fde047'; ctx.beginPath(); ctx.moveTo(cx + 85, wy); ctx.arc(cx + 85, wy, 46, a0, a1); ctx.closePath(); ctx.fill();
        }
        ctx.fillStyle = '#fde047'; ctx.fillText('+ 3/10 left', cx + 100, wy + 68);

        ctx.font = 'bold 16px Kalam, cursive'; ctx.fillStyle = '#4ade80';
        ctx.fillText('Total Arm = 2 + 3 + 1 + 3/10 = 6 3/10 units!', cx, ry + rh - 24);
        ctx.restore();
        break;
      }

      // ================ PART 2 (Slides 9-16) ================
      case 'honeybee_3d_segments': {
        const sc = clamp(Math.min(rw / 315, (rh * 0.60) / 180), 0.75, 2.0);
        draw3DHoneybee(ctx, cx, ry + rh * 0.44, sc, prog);
        ctx.save(); ctx.font = 'bold 14px Inter, sans-serif'; ctx.fillStyle = '#fde047'; ctx.textAlign = 'center';
        ctx.fillText('(2 + 5 + 7) + (3/10 + 4/10 + 5/10) = 14 + 12/10 = 15 2/10', cx, ry + rh - 24);
        ctx.restore();
        break;
      }

      case 'hand_palm_subtract_3d': {
        ctx.save();
        ctx.font = 'bold 14px Inter, sans-serif'; ctx.fillStyle = '#38bdf8'; ctx.textAlign = 'center';
        ctx.fillText('Shylaja\'s Hand Span & Middle Finger Subtraction', cx, ry + 18);
        const hx = cx - 60, hy = ry + 62;
        const hg = ctx.createRadialGradient(hx + 45, hy + 160, 12, hx + 45, hy + 160, 140);
        hg.addColorStop(0.0, '#fed7aa'); hg.addColorStop(0.65, '#f59e0b'); hg.addColorStop(1.0, '#9a3412');
        ctx.fillStyle = hg; rRect(ctx, hx + 14, hy + 135, 76, 122, 22); ctx.fill();
        for (const [fx, fy, fw, fh, fc] of [[hx+16,hy+38,15,102,'#fb923c'],[hx+35,hy+12,16,128,'#34d399'],[hx+55,hy+34,15,106,'#fb923c'],[hx+74,hy+64,14,78,'#fb923c']]) {
          ctx.fillStyle = fc; rRect(ctx, fx, fy, fw, fh, fw / 2); ctx.fill();
        }
        ctx.save(); ctx.translate(hx + 16, hy + 195); ctx.rotate(-0.65);
        ctx.fillStyle = '#fb923c'; rRect(ctx, -12, -52, 16, 60, 8); ctx.fill(); ctx.restore();

        const dx1 = hx - 32, dx2 = hx + 115;
        ctx.strokeStyle = '#38bdf8'; ctx.lineWidth = 2.2; ctx.beginPath(); ctx.moveTo(dx1, hy + 12); ctx.lineTo(dx1, hy + 257); ctx.stroke();
        ctx.fillStyle = '#38bdf8'; ctx.font = 'bold 14px Kalam, cursive'; ctx.textAlign = 'right';
        ctx.fillText('Hand', dx1 - 8, hy + 125); ctx.fillText('12 4/10', dx1 - 8, hy + 144);
        ctx.strokeStyle = '#fbbf24'; ctx.beginPath(); ctx.moveTo(dx2, hy + 135); ctx.lineTo(dx2, hy + 257); ctx.stroke();
        ctx.fillStyle = '#fbbf24'; ctx.textAlign = 'left'; ctx.fillText('Palm = 6 7/10', dx2 + 8, hy + 196);
        ctx.strokeStyle = '#4ade80'; ctx.beginPath(); ctx.moveTo(dx2, hy + 12); ctx.lineTo(dx2, hy + 134); ctx.stroke();
        ctx.fillStyle = '#4ade80'; ctx.fillText('Finger = 5 7/10', dx2 + 8, hy + 72);
        ctx.textAlign = 'center'; ctx.font = 'bold 14px Inter, sans-serif'; ctx.fillStyle = '#f8fafc';
        ctx.fillText('12 4/10 = 11 14/10  ->  11 14/10 - 6 7/10 = 5 7/10', cx, ry + rh - 34);
        ctx.restore();
        break;
      }

      case 'tiny_fish_ruler_3d': {
        ctx.save();
        ctx.font = 'bold 14px Inter, sans-serif'; ctx.fillStyle = '#38bdf8'; ctx.textAlign = 'center';
        ctx.fillText('Underwater Comparison on 3D Metric Scale (p. 52)', cx, ry + 18);
        // Subtle aquarium water tint glow & rising bubbles!
        const ag = ctx.createRadialGradient(cx, cy, 20, cx, cy, rw * 0.55);
        ag.addColorStop(0, 'rgba(14,116,144,0.28)'); ag.addColorStop(1, 'rgba(0,0,0,0)');
        ctx.fillStyle = ag; ctx.fillRect(rx, ry + 34, rw, rh - 60);
        for (const [bx, by, br] of [[rx+70,ry+90,6],[rx+110,ry+72,4],[rx+360,ry+110,7],[rx+410,ry+80,5],[rx+290,ry+220,4]]) {
          ctx.strokeStyle = 'rgba(186,230,253,0.45)'; ctx.lineWidth = 1.4;
          ctx.beginPath(); ctx.arc(bx, by - ((prog * 30) % 25), br, 0, Math.PI * 2); ctx.stroke();
        }
        const rw0 = rw * 0.90, rx0 = cx - rw0 / 2;
        const sc = drawRealisticRuler(ctx, rx0, ry + 265, rw0, 56, 0, 3, 10, { unitLabel: 'cm', numSize: 18 });
        // 1. Celestial Pearl Danio (2.4 cm)
        const dW = 2.4 * sc.pxPerUnit, fy1 = ry + 135;
        const dg = ctx.createLinearGradient(sc.xOrigin, fy1, sc.xOrigin + dW, fy1);
        dg.addColorStop(0, '#0284c7'); dg.addColorStop(0.55, '#38bdf8'); dg.addColorStop(1, '#f43f5e');
        ctx.fillStyle = dg; ctx.beginPath(); ctx.ellipse(sc.xOrigin + dW * 0.42, fy1, dW * 0.42, 24, 0, 0, Math.PI * 2); ctx.fill();
        ctx.beginPath(); ctx.moveTo(sc.xOrigin + dW * 0.78, fy1); ctx.lineTo(sc.xOrigin + dW, fy1 - 20); ctx.lineTo(sc.xOrigin + dW, fy1 + 20); ctx.closePath(); ctx.fill();
        ctx.fillStyle = '#fef08a'; for (let s = 0; s < 5; s++) { ctx.beginPath(); ctx.arc(sc.xOrigin + dW * (0.28 + s * 0.1), fy1 + (s % 2 === 0 ? -4 : 5), 2.5, 0, Math.PI * 2); ctx.fill(); }
        ctx.fillStyle = '#f8fafc'; ctx.beginPath(); ctx.arc(sc.xOrigin + dW * 0.14, fy1 - 6, 3.5, 0, Math.PI * 2); ctx.fill();
        ctx.font = 'bold 14px Kalam, cursive'; ctx.fillStyle = '#38bdf8'; ctx.textAlign = 'left';
        ctx.fillText('Celestial Pearl Danio: 2 4/10 cm', sc.xOrigin + 8, fy1 - 36);

        // 2. Philippine Goby (0.9 cm)
        const gW = 0.9 * sc.pxPerUnit, fy2 = ry + 215;
        ctx.fillStyle = '#fbbf24'; ctx.beginPath(); ctx.ellipse(sc.xOrigin + gW * 0.42, fy2, gW * 0.42, 13, 0, 0, Math.PI * 2); ctx.fill();
        ctx.beginPath(); ctx.moveTo(sc.xOrigin + gW * 0.78, fy2); ctx.lineTo(sc.xOrigin + gW, fy2 - 11); ctx.lineTo(sc.xOrigin + gW, fy2 + 11); ctx.closePath(); ctx.fill();
        ctx.fillStyle = '#090d16'; ctx.beginPath(); ctx.arc(sc.xOrigin + gW * 0.16, fy2 - 3, 2.2, 0, Math.PI * 2); ctx.fill();
        ctx.fillStyle = '#fde047'; ctx.fillText('Philippine Goby: 9/10 cm', sc.xOrigin + gW + 12, fy2 + 5);

        drawBracketH(ctx, sc.xOrigin + gW, sc.xOrigin + dW, ry + 340, 12, '#4ade80', 'Danio is 1 5/10 cm longer!', 'bold 15px Inter, sans-serif');
        ctx.restore();
        break;
      }

      case 'tenth_seq_abc_steps_3d': {
        ctx.save();
        ctx.font = 'bold 14px Inter, sans-serif'; ctx.fillStyle = '#34d399'; ctx.textAlign = 'center';
        ctx.fillText('Increasing Lily-Pad Jump Sequences (a), (b), (c)', cx, ry + 20);
        const tracks = [
          { lbl: '(a) Jump +3/10', pts: ['4 6/10', '4 9/10', '5 2/10', '5 5/10', '5 8/10'], col: '#38bdf8' },
          { lbl: '(b) Jump +5/10', pts: ['9 2/10', '9 7/10', '10 2/10', '10 7/10', '11 2/10'], col: '#34d399' },
          { lbl: '(c) Jump +1 1/10', pts: ['8 7/10', '9 8/10', '10 9/10', '12', '13 1/10'], col: '#fbbf24' }
        ];
        const band = (rh - 40) / 3;
        for (let t0 = 0; t0 < 3; t0++) {
          const tr = tracks[t0], yB = ry + 64 + t0 * band + band * 0.45;
          ctx.font = 'bold 13px Inter, sans-serif'; ctx.fillStyle = tr.col; ctx.textAlign = 'left';
          ctx.fillText(tr.lbl, rx + 14, yB - 66);
          for (let i = 0; i < 5; i++) {
            const px = rx + 48 + i * ((rw - 96) / 4);
            // 3D Lily-pad disc!
            ctx.fillStyle = i === 0 ? '#334155' : tr.col;
            ctx.beginPath(); ctx.ellipse(px, yB, 34, 14, 0, 0, Math.PI * 2); ctx.fill();
            ctx.font = 'bold 12px monospace'; ctx.fillStyle = i === 0 ? '#f8fafc' : '#090d16'; ctx.textAlign = 'center';
            ctx.fillText(tr.pts[i], px, yB + 4);
            if (i < 4) {
              const nx = rx + 48 + (i + 1) * ((rw - 96) / 4);
              ctx.strokeStyle = tr.col; ctx.lineWidth = 1.8;
              ctx.beginPath(); ctx.moveTo(px + 8, yB - 14); ctx.quadraticCurveTo((px + nx) / 2, yB - 48, nx - 8, yB - 14); ctx.stroke();
              arrowHead(ctx, nx - 8, yB - 14, 0.85, 6, tr.col);
            }
          }
        }
        ctx.restore();
        break;
      }

      case 'tenth_seq_def_steps_3d': {
        ctx.save();
        ctx.font = 'bold 14px Inter, sans-serif'; ctx.fillStyle = '#fb7185'; ctx.textAlign = 'center';
        ctx.fillText('Descending Dive Sequences (d), (e), (f) — p. 52', cx, ry + 20);
        const dives = [
          { lbl: '(d) Dive -4/10', pts: ['5 3/10', '4 9/10', '4 5/10', '4 1/10', '3 7/10'], col: '#fb7185' },
          { lbl: '(e) Dive -5/10', pts: ['12 5/10', '12', '11 5/10', '11', '10 5/10'], col: '#f472b6' },
          { lbl: '(f) Dive -1 1/10', pts: ['9 3/10', '8 2/10', '7 1/10', '6', '4 9/10'], col: '#c084fc' }
        ];
        const band = (rh - 40) / 3;
        for (let t0 = 0; t0 < 3; t0++) {
          const dv = dives[t0], yTop = ry + 48 + t0 * band;
          ctx.font = 'bold 13px Inter, sans-serif'; ctx.fillStyle = dv.col; ctx.textAlign = 'left';
          ctx.fillText(dv.lbl, rx + 14, yTop + 14);
          for (let i = 0; i < 5; i++) {
            const px = rx + 46 + i * ((rw - 92) / 4), py = yTop + 42 + i * 18;
            draw3DSphere(ctx, px, py, 20, '#ffffff', i === 0 ? '#475569' : dv.col, '#0f172a');
            ctx.font = 'bold 11px monospace'; ctx.fillStyle = i === 0 ? '#f8fafc' : '#090d16'; ctx.textAlign = 'center';
            ctx.fillText(dv.pts[i], px, py + 4);
            if (i < 4) {
              const nx = rx + 46 + (i + 1) * ((rw - 92) / 4), ny = yTop + 42 + (i + 1) * 18;
              drawArrow(ctx, px + 18, py + 8, nx - 18, ny - 6, dv.col, 1.8, 5);
            }
          }
        }
        ctx.restore();
        break;
      }

      case 'paper_fold_hundredth_3d': {
        ctx.save();
        ctx.font = 'bold 14px Inter, sans-serif'; ctx.fillStyle = '#a855f7'; ctx.textAlign = 'center';
        ctx.fillText('Live Paper Strip Folding: 8 9/10 ÷ 2 -> 4 45/100', cx, ry + 18);
        const foldP = easeIO(clamp(prog * 1.4, 0, 1)), stripW = rw * 0.88, sx = cx - stripW / 2, sy = ry + 56, halfW = stripW / 2;
        draw3DBox(ctx, sx, sy, halfW, 34, 8, '#10b981', '#6ee7b7', '#047857');
        const rightSpan = lerp(halfW, halfW * 0.04, foldP);
        draw3DBox(ctx, sx + halfW, sy + foldP * 46, Math.max(4, rightSpan), 34, 8, '#059669', '#34d399', '#065f46');
        ctx.font = 'bold 13px Inter, sans-serif'; ctx.fillStyle = '#34d399';
        ctx.fillText('8 9/10 strip folds into 4 + 4/10 + half of 1/10!', cx, sy + 115);

        const zy = ry + 225, zw = rw * 0.80, zx = cx - zw / 2, w100 = zw / 10;
        ctx.fillStyle = '#fbbf24'; ctx.fillText('Zoom Last 1/10 -> Slice into 10 Hundredths (1/100 each):', cx, zy - 14);
        for (let k = 0; k < 10; k++) {
          const isL = k < 5;
          draw3DBox(ctx, zx + k * w100, zy + (isL ? 0 : 12 * foldP), w100 - 3, 52, 8, isL ? '#38bdf8' : '#334155', isL ? '#bae6fd' : '#64748b', '#0f172a');
          ctx.font = 'bold 10.5px monospace'; ctx.fillStyle = '#090d16';
          ctx.fillText('1/100', zx + (k + 0.5) * w100, zy + (isL ? 0 : 12 * foldP) + 30);
        }
        drawBracketH(ctx, zx, zx + 5 * w100, zy + 72, 10, '#38bdf8', 'Half of 1/10 = 5/100!', 'bold 14px Inter, sans-serif');
        ctx.font = 'bold 16px Kalam, cursive'; ctx.fillStyle = '#4ade80';
        ctx.fillText('Half = 4 + 4/10 + 5/100 = 4 45/100 units', cx, ry + rh - 24);
        ctx.restore();
        break;
      }

      case 'hundredths_scale_wires_3d': {
        ctx.save();
        ctx.font = 'bold 14px Inter, sans-serif'; ctx.fillStyle = '#38bdf8'; ctx.textAlign = 'center';
        ctx.fillText('Hundredths Scale Boxes & 4 Glowing Copper Wires (p. 54)', cx, ry + 18);
        const rw0 = rw * 0.94, rx0 = cx - rw0 / 2;
        const sc0 = drawRealisticRuler(ctx, rx0, ry + 58, rw0, 44, 0, 2.5, 10, { showDecimals: true, numSize: 13 });
        for (let i = 0; i < 5; i++) {
          const [v, txt, col] = [[0.55,'55/100','#38bdf8'],[1.55,'155/100','#fbbf24'],[1.74,'174/100','#34d399'],[2.02,'202/100','#f472b6'],[2.40,'240/100','#4ade80']][i];
          const px = sc0.xOrigin + v * sc0.pxPerUnit, up = (i % 2 === 1), ly = up ? ry + 38 : ry + 126;
          drawArrow(ctx, px, ly, px, up ? ry + 57 : ry + 104, col, 1.8, 5);
          ctx.font = 'bold 12px monospace'; ctx.fillStyle = col; ctx.textAlign = 'center';
          ctx.fillText(txt, px, up ? ly - 6 : ly + 12);
        }
        const wires = [{ start:4,end:6,val:5.37,lbl:'Wire 1 = 5 37/100' }, { start:14,end:16,val:15.03,lbl:'Wire 2 = 15 3/100' }, { start:6,end:8,val:7.52,lbl:'Wire 3 = 7 52/100' }, { start:9,end:11,val:9.80,lbl:'Wire 4 = 9 80/100' }];
        const yBase = ry + 178, rowH = (rh - 186) / 4;
        for (let i = 0; i < 4; i++) {
          const wSpec = wires[i], wy = yBase + i * rowH;
          const sc = drawRealisticRuler(ctx, rx0, wy + 26, rw0, 34, wSpec.start, wSpec.end, 10, { numSize: 13 });
          const wireEnd = sc.xOrigin + (wSpec.val - wSpec.start) * sc.pxPerUnit;
          ctx.strokeStyle = '#ef4444'; ctx.lineWidth = 7; ctx.lineCap = 'round';
          ctx.beginPath(); ctx.moveTo(sc.xOrigin, wy + 12); ctx.lineTo(wireEnd, wy + 12); ctx.stroke();
          ctx.strokeStyle = '#fca5a5'; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(sc.xOrigin + 2, wy + 10); ctx.lineTo(wireEnd - 2, wy + 10); ctx.stroke();
          ctx.save(); ctx.strokeStyle = '#fde047'; ctx.setLineDash([3, 2]); ctx.lineWidth = 1.6;
          ctx.beginPath(); ctx.moveTo(wireEnd, wy + 12); ctx.lineTo(wireEnd, wy + 28); ctx.stroke(); ctx.restore();
          ctx.font = 'bold 13px Kalam, cursive'; ctx.fillStyle = '#f8fafc'; ctx.textAlign = 'left';
          ctx.fillText(wSpec.lbl, rx0 + 10, wy + 4);
        }
        ctx.restore();
        break;
      }

      case 'compare_7_pairs_hundredths': {
        ctx.save();
        ctx.font = 'bold 14px Inter, sans-serif'; ctx.fillStyle = '#fbbf24'; ctx.textAlign = 'center';
        ctx.fillText('Precision Gauge Tracks: Min (Cyan) vs Max (Gold Star)', cx, ry + 18);
        const grps = [
          ['(a)', '3/100', 0.08, '33/100', 0.90],
          ['(b)', '1 3/10', 0.35, '3 1/10', 0.94],
          ['(c)', '4/10', 0.65, '54/100', 0.94],
          ['(d)', '3 6/100', 0.72, '3 6/10 6/100', 0.96],
          ['(e)', '9/100', 0.10, '1 8/100', 0.96],
          ['(f)', '7 3/10 5/100', 0.74, '7 5/10 (7.50)', 0.97],
          ['(g)', '5 7/100', 0.62, '65/10 15/100', 0.98]
        ];
        const y0 = ry + 54, rowH = (rh - 64) / 7;
        for (let i = 0; i < 7; i++) {
          const [g, minT, minF, maxT, maxF] = grps[i], yy = y0 + i * rowH;
          const lx = rx + 46, rxEnd = rx + rw - 18, trackY = yy + 10;
          ctx.font = 'bold 13px Inter, sans-serif'; ctx.fillStyle = '#cbd5e1'; ctx.textAlign = 'left';
          ctx.fillText(g, rx + 8, trackY + 4);
          // Thin laser gauge wire (NO bar chart!)
          ctx.strokeStyle = 'rgba(148,163,184,0.35)'; ctx.lineWidth = 2;
          ctx.beginPath(); ctx.moveTo(lx, trackY); ctx.lineTo(rxEnd, trackY); ctx.stroke();
          const mx1 = lerp(lx + 18, rxEnd - 40, minF), mx2 = lerp(lx + 18, rxEnd - 18, maxF);
          // Cyan diamond pin for Shortest
          ctx.fillStyle = '#38bdf8';
          ctx.beginPath(); ctx.moveTo(mx1, trackY - 7); ctx.lineTo(mx1 + 7, trackY); ctx.lineTo(mx1, trackY + 7); ctx.lineTo(mx1 - 7, trackY); ctx.closePath(); ctx.fill();
          // Gold circle gem for Longest
          draw3DSphere(ctx, mx2, trackY, 7.5, '#fef08a', '#22c55e', '#14532d');
          ctx.font = 'bold 11.5px Kalam, cursive';
          ctx.fillStyle = '#38bdf8'; ctx.textAlign = 'center'; ctx.fillText(`Min: ${minT}`, mx1, trackY + 24);
          ctx.fillStyle = '#4ade80'; ctx.textAlign = 'right'; ctx.fillText(`Max: ${maxT}`, mx2 - 10, trackY - 12);
        }
        ctx.restore();
        break;
      }

      // ================ PART 3 (Slides 17-24) ================
      case 'hundredth_add_carry_3d': {
        ctx.save();
        ctx.font = 'bold 14px Inter, sans-serif'; ctx.fillStyle = '#38bdf8'; ctx.textAlign = 'center';
        ctx.fillText('3-Rod Gold Abacus Carry: 15 3/10 4/100 + 2 6/10 8/100', cx, ry + 18);
        // 3 vertical abacus rods: Wholes, Tenths, Hundredths!
        const rxs = [rx + rw * 0.22, cx, rx + rw * 0.78];
        const names = ['Wholes (18)', 'Tenths (0)', 'Hundredths (2)'];
        const cols = ['#fbbf24', '#38bdf8', '#f472b6'];
        const beadCnts = [6, 1, 2]; // schematic showing final carried counts after 10+ carry!
        for (let r = 0; r < 3; r++) {
          ctx.strokeStyle = '#94a3b8'; ctx.lineWidth = 4;
          ctx.beginPath(); ctx.moveTo(rxs[r], ry + 56); ctx.lineTo(rxs[r], ry + 205); ctx.stroke();
          for (let b = 0; b < beadCnts[r]; b++) {
            draw3DSphere(ctx, rxs[r], ry + 190 - b * 22, 11, '#f8fafc', cols[r], '#0f172a');
          }
          ctx.font = 'bold 12px Inter, sans-serif'; ctx.fillStyle = cols[r]; ctx.textAlign = 'center';
          ctx.fillText(names[r], rxs[r], ry + 225);
        }
        drawArrow(ctx, rxs[2] - 24, ry + 95, rxs[1] + 24, ry + 95, '#4ade80', 2.2, 6);
        ctx.font = 'bold 11.5px Inter, sans-serif'; ctx.fillStyle = '#4ade80'; ctx.fillText('+1/10', (rxs[1] + rxs[2]) / 2, ry + 82);
        drawArrow(ctx, rxs[1] - 24, ry + 95, rxs[0] + 24, ry + 95, '#4ade80', 2.2, 6);
        ctx.fillText('+1', (rxs[0] + rxs[1]) / 2, ry + 82);

        const cy0 = ry + 275;
        ctx.textAlign = 'left'; ctx.font = 'bold 14px monospace';
        ctx.fillStyle = '#f8fafc'; ctx.fillText('  15   3/10   4/100        483', rx + 32, cy0);
        ctx.fillStyle = '#38bdf8'; ctx.fillText('+  2   6/10   8/100      + 268', rx + 32, cy0 + 28);
        ctx.strokeStyle = '#fbbf24'; ctx.lineWidth = 2;
        ctx.beginPath(); ctx.moveTo(rx + 28, cy0 + 40); ctx.lineTo(rx + rw - 28, cy0 + 40); ctx.stroke();
        ctx.fillStyle = '#4ade80'; ctx.fillText('  18   0/10   2/100        751', rx + 32, cy0 + 66);
        ctx.restore();
        break;
      }

      case 'hundredth_sub_borrow_3d': {
        ctx.save();
        ctx.font = 'bold 14px Inter, sans-serif'; ctx.fillStyle = '#fb7185'; ctx.textAlign = 'center';
        ctx.fillText('Token Exchange Vault: 1/10 -> 10/100 & 1 -> 10/10', cx, ry + 18);
        // Glowing golden Tenth coin exploding into 10 Emerald Hundredth coins!
        draw3DSphere(ctx, rx + 76, ry + 104, 28, '#fef08a', '#f59e0b', '#78350f');
        ctx.font = 'bold 13px Inter, sans-serif'; ctx.fillStyle = '#090d16'; ctx.textAlign = 'center'; ctx.fillText('1/10', rx + 76, ry + 108);
        drawArrow(ctx, rx + 114, ry + 104, rx + 158, ry + 104, '#4ade80', 2.4, 7);
        for (let k = 0; k < 10; k++) {
          const cxK = rx + 185 + (k % 5) * 44, cyK = ry + 84 + Math.floor(k / 5) * 40;
          draw3DSphere(ctx, cxK, cyK, 15, '#d1fae5', '#10b981', '#064e3b');
          ctx.font = 'bold 8.5px monospace'; ctx.fillStyle = '#090d16'; ctx.fillText('1/100', cxK, cyK + 3);
        }
        ctx.textAlign = 'left'; ctx.font = 'bold 14px monospace';
        ctx.fillStyle = '#38bdf8'; ctx.fillText('Q1: 25  8/10  10/100', rx + 26, ry + 205);
        ctx.fillStyle = '#fb7185'; ctx.fillText('  -  6  4/10   7/100  =>  19 43/100', rx + 26, ry + 232);
        ctx.fillStyle = '#fde047'; ctx.fillText('Q2: 14 12/10  14/100', rx + 26, ry + 295);
        ctx.fillStyle = '#fb7185'; ctx.fillText('  -  2  6/10   8/100  =>  12 66/100', rx + 26, ry + 322);
        ctx.textAlign = 'center'; ctx.font = 'bold 13px Inter, sans-serif'; ctx.fillStyle = '#94a3b8';
        ctx.fillText('Parallel Whole Borrow: 653 - 268 = 385', cx, ry + rh - 26);
        ctx.restore();
        break;
      }

      case 'p58_addition_rods_3d': {
        ctx.save();
        ctx.font = 'bold 14px Inter, sans-serif'; ctx.fillStyle = '#34d399'; ctx.textAlign = 'center';
        ctx.fillText('10×10 Hundredth Flat Grids: Addition (a), (b), (c)', cx, ry + 18);
        // Three 10x10 mini hundredth grids illustrating fractional part completion!
        const specs = [
          ['(a) 3 34/100', 34, '#38bdf8', '30/100 + 4/100 = 34/100'],
          ['(b) 11 7/10', 70, '#34d399', '60/100 + 10/100 = 70/100'],
          ['(c) 30 (Exact!)', 100, '#fbbf24', '90/100 + 10/100 = 100/100 -> +1']
        ];
        for (let g = 0; g < 3; g++) {
          const [lbl, cnt, col, desc] = specs[g], gx = rx + 28, gy = ry + 48 + g * 124, cell = 9;
          for (let r = 0; r < 10; r++) {
            for (let c = 0; c < 10; c++) {
              const idx = c * 10 + r;
              ctx.fillStyle = idx < cnt ? col : 'rgba(148,163,184,0.12)';
              ctx.fillRect(gx + c * cell, gy + r * cell, cell - 1.5, cell - 1.5);
            }
          }
          ctx.font = 'bold 15px Kalam, cursive'; ctx.fillStyle = col; ctx.textAlign = 'left';
          ctx.fillText(lbl, gx + 108, gy + 36);
          ctx.font = 'bold 12px monospace'; ctx.fillStyle = '#cbd5e1';
          ctx.fillText(desc, gx + 108, gy + 64);
        }
        ctx.restore();
        break;
      }

      case 'p58_subtraction_rods_3d': {
        ctx.save();
        ctx.font = 'bold 14px Inter, sans-serif'; ctx.fillStyle = '#fb7185'; ctx.textAlign = 'center';
        ctx.fillText('10×10 Grid Crossing-Out: Subtraction (d), (e), (f)', cx, ry + 18);
        const specs = [
          ['(d) 3 3/100', 3, 4, '#38bdf8', '7/100 - 4/100 = 3/100'],
          ['(e) 3 3/100', 3, 57, '#fbbf24', '60/100 - 57/100 = 3/100'],
          ['(f) 11 63/100', 63, 37, '#f472b6', '162/100 - 99/100 = 63/100']
        ];
        for (let g = 0; g < 3; g++) {
          const [lbl, keep, cut, col, desc] = specs[g], gx = rx + 28, gy = ry + 48 + g * 124, cell = 9;
          for (let r = 0; r < 10; r++) {
            for (let c = 0; c < 10; c++) {
              const idx = c * 10 + r;
              ctx.fillStyle = idx < keep ? col : (idx < keep + cut ? 'rgba(239,68,68,0.35)' : 'rgba(148,163,184,0.1)');
              ctx.fillRect(gx + c * cell, gy + r * cell, cell - 1.5, cell - 1.5);
            }
          }
          ctx.font = 'bold 15px Kalam, cursive'; ctx.fillStyle = col; ctx.textAlign = 'left';
          ctx.fillText(lbl, gx + 108, gy + 36);
          ctx.font = 'bold 12px monospace'; ctx.fillStyle = '#cbd5e1';
          ctx.fillText(desc, gx + 108, gy + 64);
        }
        ctx.restore();
        break;
      }

      case 'base10_chain_place_value': {
        ctx.save();
        ctx.font = 'bold 14px Inter, sans-serif'; ctx.fillStyle = '#10b981'; ctx.textAlign = 'center';
        ctx.fillText('Interlocking Base-10 Gears: ×10 Left  |  ÷10 Right', cx, ry + 18);
        const cols = ['100', '10', '1', '1/10', '1/100', '1/1000'];
        const ccCols = ['#94a3b8', '#38bdf8', '#fde047', '#34d399', '#a855f7', '#f472b6'];
        const py = ry + 115;
        for (let i = 0; i < 6; i++) {
          const gx = rx + 46 + i * ((rw - 92) / 5);
          const rad = 28 - i * 1.4;
          draw3DGear(ctx, gx, py, rad, rad * 0.42, 10, ccCols[i], (i % 2 === 0 ? 1 : -1) * prog * 2.4);
          ctx.font = 'bold 12px Inter, sans-serif'; ctx.fillStyle = ccCols[i]; ctx.textAlign = 'center';
          ctx.fillText(cols[i], gx, py + rad + 18);
        }
        ctx.font = 'bold 12px Inter, sans-serif';
        ctx.fillStyle = '#fb7185'; ctx.fillText('Step Right = ÷10 each gear ->', cx, py - 50);
        ctx.fillStyle = '#4ade80'; ctx.fillText('<- Step Left = ×10 each gear', cx, py + 62);
        const hb = [
          '(a) 1 unit = 1000 thousandths   (×1000)',
          '(b) 1 tenth = 100 thousandths   (×100)',
          '(c) 1 hundredth = 10 thousandths  (×10)',
          '(d) 1 ten = 100 tenths          (×100)',
          '(e) 1 ten = 1000 hundredths     (×1000)'
        ];
        for (let i = 0; i < 5; i++) {
          ctx.font = 'bold 13.5px Kalam, cursive'; ctx.fillStyle = ccCols[i + 1]; ctx.textAlign = 'left';
          ctx.fillText(hb[i], rx + 24, ry + 235 + i * 32);
        }
        ctx.restore();
        break;
      }

      case 'decimal_point_column_shifts': {
        ctx.save();
        ctx.font = 'bold 14px Inter, sans-serif'; ctx.fillStyle = '#fbbf24'; ctx.textAlign = 'center';
        ctx.fillText('Mechanical Odometer: Decimal Point Shifts Columns', cx, ry + 18);
        const headers = ['H', 'T', 'O', '.', '1/10', '1/100', '1/1000'];
        const cw = (rw - 30) / 7, hy = ry + 52;
        ctx.font = 'bold 12px Inter, sans-serif';
        for (let c = 0; c < 7; c++) {
          ctx.fillStyle = c === 3 ? '#ef4444' : '#38bdf8'; ctx.textAlign = 'center';
          ctx.fillText(headers[c], rx + 15 + (c + 0.5) * cw, hy);
        }
        const rowsD = [['705',['7','0','5','.','','',''],'#f8fafc'],['70.5',['','7','0','.','5','',''],'#38bdf8'],['7.05',['','','7','.','0','5',''],'#fbbf24'],['0.274',['','','0','.','2','7','4'],'#4ade80']];
        for (let r = 0; r < 4; r++) {
          const yy = hy + 54 + r * 72, [lbl, digs, col] = rowsD[r];
          for (let c = 0; c < 7; c++) {
            const x = rx + 15 + (c + 0.5) * cw;
            if (digs[c]) {
              if (c !== 3) { ctx.strokeStyle = col; ctx.lineWidth = 1.6; rRect(ctx, rx + 20 + c * cw, yy - 18, cw - 12, 34, 6); ctx.stroke(); }
              ctx.font = 'bold 20px monospace'; ctx.fillStyle = c === 3 ? '#ef4444' : col; ctx.textAlign = 'center';
              ctx.fillText(digs[c], x, c === 3 ? yy + 2 : yy + 6);
            }
          }
          ctx.font = 'bold 12px Kalam, cursive'; ctx.fillStyle = col; ctx.textAlign = 'center';
          ctx.fillText(lbl === '0.274' ? '0.274 = "zero point two seven four"' : lbl, cx, yy + 32);
        }
        ctx.restore();
        break;
      }

      case 'place_value_table_p63': {
        ctx.save();
        ctx.font = 'bold 14px Inter, sans-serif'; ctx.fillStyle = '#38bdf8'; ctx.textAlign = 'center';
        ctx.fillText('Authentic Place-Value Table (a)-(h) — p. 63', cx, ry + 18);
        const cols = ['Item', 'H', 'T', 'O', '.', '1/10', '1/100', '1/1000', 'Decimal'];
        const widths = [38, 34, 34, 34, 16, 46, 52, 56, 80];
        const scaleX = (rw - 24) / widths.reduce((a, b) => a + b, 0);
        const startX = rx + 12, startY = ry + 42, rowH = 38;
        let cxAcc = startX;
        ctx.font = 'bold 11.5px Inter, sans-serif'; ctx.fillStyle = '#fbbf24';
        for (let c = 0; c < cols.length; c++) {
          const w = widths[c] * scaleX;
          ctx.strokeStyle = 'rgba(148,163,184,0.35)'; ctx.lineWidth = 1; ctx.strokeRect(cxAcc, startY, w, 30);
          ctx.textAlign = 'center'; ctx.fillText(cols[c], cxAcc + w / 2, startY + 19); cxAcc += w;
        }
        const data = [
          ['(a)','','','2','.','3','5','','2.35'], ['(b)','','1','0','.','5','','','10.5'],
          ['(c)','','','4','.','0','6','','4.06'], ['(d)','1','0','1','.','0','1','','101.01'],
          ['(e)','','','0','.','9','8','','0.98'], ['(f)','','','0','.','0','5','','0.05'],
          ['(g)','','','0','.','1','','','0.1'],  ['(h1)','','','2','.','0','1','','2.01'],
          ['(h2)','','','4','.','1','','','4.1'],  ['(h3)','','','7','.','0','0','7','7.007']
        ];
        for (let r = 0; r < data.length; r++) {
          const yy = startY + 30 + r * rowH; let xx = startX;
          for (let c = 0; c < cols.length; c++) {
            const w = widths[c] * scaleX;
            ctx.strokeStyle = 'rgba(148,163,184,0.22)'; ctx.strokeRect(xx, yy, w, rowH);
            const val = data[r][c];
            if (val) {
              ctx.font = c === 8 ? 'bold 13px monospace' : 'bold 13px Inter, sans-serif';
              ctx.fillStyle = c === 4 ? '#ef4444' : (c === 8 ? '#4ade80' : '#f8fafc');
              ctx.textAlign = 'center'; ctx.fillText(val, xx + w / 2, yy + 23);
            }
            xx += w;
          }
        }
        ctx.font = 'bold 13px Inter, sans-serif'; ctx.fillStyle = '#fde047'; ctx.textAlign = 'center';
        ctx.fillText('Sum of row (h) = 2.01 + 4.1 + 7.007 = 13.117', cx, startY + 30 + 10 * rowH + 22);
        ctx.restore();
        break;
      }

      case 'tenths_regroup_234_3d': {
        ctx.save();
        ctx.font = 'bold 14px Inter, sans-serif'; ctx.fillStyle = '#fbbf24'; ctx.textAlign = 'center';
        ctx.fillText('3D Crate Bundling: 234 Tenths -> 2 Tens + 3 Ones + 4/10', cx, ry + 20);
        // 2 Giant 3D Ten-Crates + 3 Unit Cubes + 4 Tenth Slices!
        draw3DBox(ctx, rx + 26, ry + 75, 86, 78, 18, '#0284c7', '#38bdf8', '#0369a1');
        draw3DBox(ctx, rx + 124, ry + 75, 86, 78, 18, '#0284c7', '#38bdf8', '#0369a1');
        ctx.font = 'bold 13px Inter, sans-serif'; ctx.fillStyle = '#090d16'; ctx.textAlign = 'center';
        ctx.fillText('100/10', rx + 69, ry + 118); ctx.fillText('100/10', rx + 167, ry + 118);
        for (let k = 0; k < 3; k++) {
          draw3DBox(ctx, rx + 234 + k * 42, ry + 112, 32, 38, 10, '#10b981', '#6ee7b7', '#047857');
          ctx.fillStyle = '#090d16'; ctx.fillText('1', rx + 250 + k * 42, ry + 135);
        }
        for (let w = 0; w < 4; w++) {
          draw3DBox(ctx, rx + 372 + w * 20, ry + 126, 14, 24, 6, '#fbbf24', '#fef08a', '#92400e');
        }
        ctx.font = 'bold 15px Kalam, cursive'; ctx.fillStyle = '#4ade80'; ctx.textAlign = 'center';
        ctx.fillText('20 + 3 + 4/10 = 23.4!', cx, ry + 210);
        ctx.font = 'bold 14px monospace'; ctx.fillStyle = '#38bdf8';
        ctx.fillText('p. 64 (a): 23/10 + 4/100 = 2 + 3/10 + 4/100 = 2.34', cx, ry + 290);
        ctx.fillStyle = '#fde047';
        ctx.fillText('p. 64 (b): 10 + 5/10 = 10.5', cx, ry + 332);
        ctx.restore();
        break;
      }

      // ================ PART 4 (Slides 25-32) ================
      case 'mm_cm_scale_nature_3d': {
        ctx.save();
        ctx.font = 'bold 14px Inter, sans-serif'; ctx.fillStyle = '#38bdf8'; ctx.textAlign = 'center';
        ctx.fillText('1 cm = 10 mm Scale & Microscope Nature Sizes (pp. 64-65)', cx, ry + 18);
        const sc = drawRealisticRuler(ctx, rx + 14, ry + 48, rw - 28, 56, 0, 7, 10, { numSize: 16, unitLabel: 'cm' });
        for (const [val, txt, col, dropY, align] of [
          [0.9, '9mm = 0.9cm', '#f472b6', ry + 132, 'right'],
          [1.2, '12mm = 1.2cm', '#38bdf8', ry + 156, 'left'],
          [5.6, '56mm = 5.6cm', '#4ade80', ry + 132, 'center']
        ]) {
          const px = sc.xOrigin + val * sc.pxPerUnit;
          drawArrow(ctx, px, dropY - 12, px, ry + 105, col, 2.0, 6);
          ctx.font = 'bold 12px Inter, sans-serif'; ctx.fillStyle = col; ctx.textAlign = align;
          ctx.fillText(txt, align === 'right' ? px + 4 : (align === 'left' ? px - 4 : px), dropY);
        }
        // Circular optical microscope dish with well-padded internal specimen labels!
        const mx = cx, my = ry + 320, mr = 132;
        ctx.strokeStyle = '#fbbf24'; ctx.lineWidth = 3.5;
        ctx.beginPath(); ctx.arc(mx, my, mr, 0, Math.PI * 2); ctx.stroke();
        const nat = [
          ['Hair: 0.1 mm', cx - 64, my - 56, 4, '#f8fafc'],
          ['Paper: 0.06 mm', cx + 62, my - 56, 3, '#cbd5e1'],
          ['Snail Egg: 0.7 mm', cx - 68, my + 24, 10, '#fde047'],
          ['Ant: 0.8-1 mm', cx, my + 78, 12, '#fb7185'],
          ['Mustard: 1-2 mm', cx + 68, my + 24, 16, '#f59e0b']
        ];
        for (const [lbl, nx, ny, rr, col] of nat) {
          draw3DSphere(ctx, nx, ny, rr, '#ffffff', col, '#0f172a');
          ctx.font = 'bold 11.5px Inter, sans-serif'; ctx.fillStyle = col; ctx.textAlign = 'center';
          ctx.fillText(lbl, nx, ny + rr + 14);
        }
        ctx.restore();
        break;
      }

      case 'cm_m_split_tape_3d': {
        ctx.save();
        ctx.font = 'bold 14px Inter, sans-serif'; ctx.fillStyle = '#38bdf8'; ctx.textAlign = 'center';
        ctx.fillText('3D Retractable Tape: 15 cm = 1/10 m + 5/100 m = 0.15 m', cx, ry + 18);
        // 3D Yellow Carpenter's Tape Case + Extended Steel Blade!
        draw3DSphere(ctx, rx + 76, ry + 138, 46, '#fef08a', '#f59e0b', '#78350f');
        ctx.font = 'bold 14px Inter, sans-serif'; ctx.fillStyle = '#090d16'; ctx.fillText('1 m', rx + 76, ry + 142);
        const sc = drawRealisticRuler(ctx, rx + 115, ry + 118, rw - 135, 50, 0, 20, 1, { numSize: 12, numStep: 5, unitLabel: 'cm' });
        const x15 = sc.xOrigin + 15 * sc.pxPerUnit;
        drawBracketH(ctx, sc.xOrigin, sc.xOrigin + 10 * sc.pxPerUnit, ry + 185, 10, '#38bdf8', '10/100 = 1/10 m', 'bold 12px Inter, sans-serif');
        drawBracketH(ctx, sc.xOrigin + 10 * sc.pxPerUnit, x15, ry + 225, 10, '#4ade80', '5/100 m', 'bold 12px Inter, sans-serif');

        ctx.font = 'bold 15px Kalam, cursive'; ctx.textAlign = 'center';
        ctx.fillStyle = '#38bdf8'; ctx.fillText('15 cm = 15/100 m = (10/100 + 5/100) m', cx, ry + 315);
        ctx.fillStyle = '#4ade80'; ctx.fillText('= (1/10 + 5/100) m = 0.15 m', cx, ry + 348);
        ctx.fillStyle = '#fde047'; ctx.fillText('1 mm = 1/1000 m = 0.001 m', cx, ry + 392);
        ctx.restore();
        break;
      }

      case 'cm_to_m_meter_stick_3d': {
        ctx.save();
        ctx.font = 'bold 14px Inter, sans-serif'; ctx.fillStyle = '#fbbf24'; ctx.textAlign = 'center';
        ctx.fillText('1 Metre Brass Rod & Tiny Nature Wonders (pp. 65-67)', cx, ry + 18);
        const tw = rw - 36, tx = rx + 18, ty = ry + 48;
        draw3DBox(ctx, tx, ty, tw, 44, 6, '#eab308', '#fef08a', '#854d0e');
        for (let cm = 0; cm <= 100; cm += 5) {
          const x = tx + 10 + (cm / 100) * (tw - 20);
          ctx.strokeStyle = '#090d16'; ctx.lineWidth = cm % 10 === 0 ? 2 : 1.1;
          ctx.beginPath(); ctx.moveTo(x, ty); ctx.lineTo(x, ty + (cm % 10 === 0 ? 18 : 11)); ctx.stroke();
          if (cm % 20 === 0) { ctx.font = 'bold 12px Inter, sans-serif'; ctx.fillStyle = '#090d16'; ctx.textAlign = 'center'; ctx.fillText(String(cm), x, ty + 32); }
        }
        for (const [cm, lbl, col, rowD] of [[4,'4 cm=0.04 m','#fb7185',142],[36,'36 cm=0.36 m','#38bdf8',112],[50,'50 cm=0.5 m','#fde047',142],[89,'89 cm=0.89 m','#4ade80',112]]) {
          const px = tx + 10 + (cm / 100) * (tw - 20);
          drawArrow(ctx, px, ty + rowD - 18, px, ty + 46, col, 1.8, 6);
          ctx.font = 'bold 12px Inter, sans-serif'; ctx.fillStyle = col; ctx.fillText(lbl, px, ty + rowD);
        }
        // Mini 3D Hummingbird egg + Octopus wolfi sketches below!
        draw3DSphere(ctx, rx + 75, ry + 268, 18, '#ffffff', '#38bdf8', '#0284c7');
        ctx.font = 'bold 13px Kalam, cursive'; ctx.fillStyle = '#38bdf8'; ctx.textAlign = 'left';
        ctx.fillText('Hummingbird Egg: 1.3 × 0.9 cm', rx + 115, ry + 272);
        ctx.fillStyle = '#4ade80'; ctx.fillText('Dwarf Goby: 0.9 cm | Irukandji & Octopus Wolfi: 0.5-2.5 cm', rx + 24, ry + 325);
        ctx.fillStyle = '#fde047'; ctx.fillText('325 cm = 3.25 m   |   207 cm = 2.07 m', rx + 24, ry + 370);
        ctx.restore();
        break;
      }

      case 'weight_g_kg_balance_3d': {
        ctx.save();
        ctx.font = 'bold 14px Inter, sans-serif'; ctx.fillStyle = '#34d399'; ctx.textAlign = 'center';
        ctx.fillText('254 g = 2/10 + 5/100 + 4/1000 kg = 0.254 kg', cx, ry + 18);
        const pivotX = cx, pivotY = ry + 135;
        ctx.fillStyle = '#475569'; ctx.beginPath(); ctx.moveTo(pivotX - 28, pivotY + 78); ctx.lineTo(pivotX, pivotY); ctx.lineTo(pivotX + 28, pivotY + 78); ctx.closePath(); ctx.fill();
        draw3DBox(ctx, pivotX - 65, pivotY + 74, 130, 14, 6, '#334155', '#64748b', '#1e293b');
        ctx.strokeStyle = '#fbbf24'; ctx.lineWidth = 5; ctx.beginPath(); ctx.moveTo(pivotX - 150, pivotY + 12); ctx.lineTo(pivotX + 150, pivotY - 12); ctx.stroke();

        const lx = pivotX - 150, ly = pivotY + 34;
        ctx.strokeStyle = '#94a3b8'; ctx.lineWidth = 1.5;
        ctx.beginPath(); ctx.moveTo(lx, pivotY + 12); ctx.lineTo(lx - 32, ly + 18); ctx.moveTo(lx, pivotY + 12); ctx.lineTo(lx + 32, ly + 18); ctx.stroke();
        draw3DBox(ctx, lx - 32, ly - 10, 64, 28, 8, '#0284c7', '#38bdf8', '#0369a1');
        ctx.font = 'bold 12px Inter, sans-serif'; ctx.fillStyle = '#f8fafc'; ctx.textAlign = 'center'; ctx.fillText('1 kg', lx, ly + 8);
        ctx.fillStyle = '#94a3b8'; ctx.fillText('(1000 g)', lx, ly + 36);

        const pxR = pivotX + 150, pyR = pivotY + 10;
        ctx.strokeStyle = '#94a3b8'; ctx.beginPath(); ctx.moveTo(pxR, pivotY - 12); ctx.lineTo(pxR - 38, pyR + 22); ctx.moveTo(pxR, pivotY - 12); ctx.lineTo(pxR + 38, pyR + 22); ctx.stroke();
        draw3DBox(ctx, pxR - 42, pyR - 4, 34, 26, 7, '#16a34a', '#4ade80', '#15803d');
        draw3DBox(ctx, pxR - 4,  pyR + 2, 24, 20, 6, '#eab308', '#fef08a', '#854d0e');
        draw3DBox(ctx, pxR + 24, pyR + 8, 16, 14, 5, '#f43f5e', '#fda4af', '#be123c');
        ctx.font = 'bold 11px Inter, sans-serif'; ctx.fillStyle = '#4ade80'; ctx.fillText('200g  +  50g  +  4g', pxR, pyR + 40);

        const dy = ry + 265;
        draw3DBox(ctx, cx - 120, dy, 240, 56, 8, '#0f172a', '#1e293b', '#020617', '#38bdf8');
        ctx.font = 'bold 26px monospace'; ctx.fillStyle = '#4ade80'; ctx.fillText('0.254 kg', cx, dy + 37);
        ctx.font = 'bold 14px Kalam, cursive';
        ctx.fillStyle = '#38bdf8'; ctx.fillText('254 g = 254/1000 kg', cx, dy + 88);
        ctx.fillStyle = '#fde047'; ctx.fillText('= (200/1000 + 50/1000 + 4/1000) kg', cx, dy + 114);
        ctx.fillStyle = '#4ade80'; ctx.fillText('= (2/10 + 5/100 + 4/1000) kg = 0.254 kg', cx, dy + 140);
        ctx.restore();
        break;
      }

      case 'rice_heaps_and_g_kg_table': {
        ctx.save();
        ctx.font = 'bold 14px Inter, sans-serif'; ctx.fillStyle = '#fbbf24'; ctx.textAlign = 'center';
        ctx.fillText('5 Rice Heaps = 11.111 kg & g/mg Conversion (pp. 67-68)', cx, ry + 18);
        const heaps = [['10 kg',10,44,'#fde047'],['1 kg',1,30,'#38bdf8'],['100 g',0.1,20,'#34d399'],['10 g',0.01,13,'#a855f7'],['1 g',0.001,8,'#f472b6']];
        const hy = ry + 125;
        for (let i = 0; i < 5; i++) {
          const [lbl, val, rad, col] = heaps[i], hx = rx + 54 + i * ((rw - 108) / 4);
          ctx.fillStyle = col; ctx.beginPath(); ctx.moveTo(hx - rad, hy); ctx.quadraticCurveTo(hx, hy - rad * 1.35, hx + rad, hy); ctx.closePath(); ctx.fill();
          ctx.font = 'bold 12px Inter, sans-serif'; ctx.fillStyle = col; ctx.fillText(lbl, hx, hy + 18);
          ctx.font = 'bold 11px monospace'; ctx.fillStyle = '#94a3b8'; ctx.fillText(`${val} kg`, hx, hy + 34);
        }
        ctx.font = 'bold 15px Kalam, cursive'; ctx.fillStyle = '#4ade80';
        ctx.fillText('Total Weight = 10 + 1 + 0.1 + 0.01 + 0.001 = 11.111 kg!', cx, ry + 195);
        for (let i = 0; i < 4; i++) {
          const tbl = ['465 g = 0.465 kg      |   68 g   = 0.068 kg', '1560 g = 1.56 kg      |   704 g  = 0.704 kg', '560 g = 0.56 kg       |   2500 g = 2.5 kg', '1 milligram (mg) = 1/1000 g = 0.001 g'];
          ctx.font = 'bold 13.5px monospace'; ctx.fillStyle = i === 3 ? '#38bdf8' : '#f8fafc'; ctx.textAlign = 'left';
          ctx.fillText(tbl[i], rx + 18, ry + 245 + i * 38);
        }
        ctx.restore();
        break;
      }

      case 'vintage_bill_75p_3d': {
        ctx.save();
        ctx.font = 'bold 14px Inter, sans-serif'; ctx.fillStyle = '#fbbf24'; ctx.textAlign = 'center';
        ctx.fillText('75 p Coins (= ₹0.75) & 1971 Hotel Bill (₹1.77)', cx, ry + 18);
        // 50p + 25p vintage coins at top!
        draw3DSphere(ctx, cx - 80, ry + 78, 28, '#ffffff', '#cbd5e1', '#475569');
        draw3DSphere(ctx, cx + 10, ry + 78, 22, '#ffffff', '#94a3b8', '#334155');
        ctx.font = 'bold 13px Inter, sans-serif'; ctx.fillStyle = '#090d16';
        ctx.fillText('50 p', cx - 80, ry + 82); ctx.fillText('25 p', cx + 10, ry + 82);
        ctx.fillStyle = '#4ade80'; ctx.textAlign = 'left'; ctx.fillText('= ₹0.75', cx + 48, ry + 82);

        const bx = cx - 155, by = ry + 135, bw = 310, bh = 235;
        draw3DBox(ctx, bx, by, bw, bh, 6, '#fef3c7', '#fffbeb', '#d97706');
        ctx.font = 'bold 13px monospace'; ctx.fillStyle = '#78350f'; ctx.textAlign = 'center';
        ctx.fillText('WOODLANDS HOTEL • 1971 BILL', cx, by + 24);
        ctx.strokeStyle = '#b45309'; ctx.lineWidth = 1.2; ctx.beginPath(); ctx.moveTo(bx + 18, by + 34); ctx.lineTo(bx + bw - 18, by + 34); ctx.stroke();
        const items = [['2 × Coffee', '₹ 0.60'], ['1 × Masala Dosa', '₹ 0.57'], ['1 × Idli / Vada', '₹ 0.60'], ['TOTAL BILL PAID', '₹ 1.77']];
        for (let i = 0; i < 4; i++) {
          const yy = by + 64 + i * 40;
          ctx.font = i === 3 ? 'bold 15px monospace' : '13.5px monospace';
          ctx.fillStyle = i === 3 ? '#15803d' : '#451a03';
          ctx.textAlign = 'left'; ctx.fillText(items[i][0], bx + 22, yy);
          ctx.textAlign = 'right'; ctx.fillText(items[i][1], bx + bw - 22, yy);
        }
        ctx.restore();
        break;
      }

      case 'rupee_paise_coins_bill_3d': {
        ctx.save();
        ctx.font = 'bold 14px Inter, sans-serif'; ctx.fillStyle = '#fbbf24'; ctx.textAlign = 'center';
        ctx.fillText('3D Coin-Sorter Wheel: Paise -> Rupees (100 p = ₹1)', cx, ry + 18);
        // Circular Coin-Sorter Wheel holding all 6 textbook prompt coins radially!
        const rWheel = Math.min(rw, rh) * 0.30, wy = cy + 16;
        ctx.strokeStyle = 'rgba(251,191,36,0.35)'; ctx.lineWidth = 2;
        ctx.beginPath(); ctx.arc(cx, wy, rWheel, 0, Math.PI * 2); ctx.stroke();
        draw3DSphere(ctx, cx, wy, 38, '#fef08a', '#f59e0b', '#78350f');
        ctx.font = 'bold 15px Inter, sans-serif'; ctx.fillStyle = '#090d16'; ctx.textAlign = 'center';
        ctx.fillText('₹1 = 100p', cx, wy + 5);

        const cList = [['10 p','₹0.10','#38bdf8'],['5 p','₹0.05!','#fb7185'],['36 p','₹0.36','#34d399'],['50 p','₹0.50','#cbd5e1'],['99 p','₹0.99','#a855f7'],['250 p','₹2.50','#4ade80']];
        for (let i = 0; i < 6; i++) {
          const [nm, dec, col] = cList[i], ang = -Math.PI / 2 + (i / 6) * Math.PI * 2;
          const kx = cx + Math.cos(ang) * rWheel, ky = wy + Math.sin(ang) * rWheel;
          drawArrow(ctx, cx + Math.cos(ang) * 42, wy + Math.sin(ang) * 42, kx - Math.cos(ang) * 32, ky - Math.sin(ang) * 32, col, 1.8, 5);
          draw3DSphere(ctx, kx, ky, 26, '#ffffff', col, '#0f172a');
          ctx.font = 'bold 11.5px Inter, sans-serif'; ctx.fillStyle = '#090d16'; ctx.fillText(nm, kx, ky + 4);
          ctx.font = 'bold 13px monospace'; ctx.fillStyle = col; ctx.fillText(dec, kx, ky + 40);
        }
        ctx.restore();
        break;
      }

      case 'unit_bridge_map_3d': {
        ctx.save();
        ctx.font = 'bold 15px Inter, sans-serif'; ctx.fillStyle = '#fbbf24'; ctx.textAlign = 'center';
        ctx.fillText('Metric & Money Master Bridge + Zero Shield', cx, ry + 20);
        const bridges = [
          { col: '#38bdf8', title: 'LENGTH', nodes: ['mm', 'cm', 'm', 'km'], ops: ['÷10', '÷100', '÷1000'] },
          { col: '#34d399', title: 'WEIGHT', nodes: ['mg', 'g', 'kg'], ops: ['÷1000', '÷1000'] },
          { col: '#f472b6', title: 'MONEY',  nodes: ['paise (p)', 'Rupee (₹)'], ops: ['÷100'] }
        ];
        for (let b = 0; b < 3; b++) {
          const br = bridges[b], by = ry + 68 + b * 112;
          ctx.font = 'bold 12px Inter, sans-serif'; ctx.fillStyle = br.col; ctx.textAlign = 'left';
          ctx.fillText(br.title, rx + 18, by);
          const n = br.nodes.length, stepW = (rw - 80) / Math.max(1, n - 1);
          for (let i = 0; i < n; i++) {
            const nx = rx + 46 + i * stepW;
            draw3DSphere(ctx, nx, by + 32, 24, '#ffffff', br.col, '#0f172a');
            ctx.font = 'bold 11.5px Inter, sans-serif'; ctx.fillStyle = '#090d16'; ctx.textAlign = 'center';
            ctx.fillText(br.nodes[i], nx, by + 36);
            if (i < n - 1) {
              drawArrow(ctx, nx + 28, by + 32, nx + stepW - 28, by + 32, br.col, 2.2, 6);
              ctx.font = 'bold 12px monospace'; ctx.fillStyle = '#fde047'; ctx.fillText(br.ops[i], nx + stepW / 2, by + 18);
            }
          }
        }
        ctx.font = 'bold 14px Inter, sans-serif'; ctx.fillStyle = '#fb7185'; ctx.textAlign = 'center';
        ctx.fillText('TRAP SHIELD: 4 cm = 0.04 m  |  5 g = 0.005 kg  |  5 p = ₹0.05', cx, ry + rh - 24);
        ctx.restore();
        break;
      }

      // ================ PART 5 (Slides 33-42) ================
      case 'number_line_zoom_5_09_3d': {
        ctx.save();
        ctx.font = 'bold 14px Inter, sans-serif'; ctx.fillStyle = '#38bdf8'; ctx.textAlign = 'center';
        ctx.fillText('Zooming Between 5.0 & 5.4 in Hundredths (pp. 69-70)', cx, ry + 18);
        const sc1 = drawRealisticRuler(ctx, rx + 20, ry + 56, rw - 40, 42, 5, 6, 10, { numSize: 15, unitLabel: 'units' });
        const sc2 = drawRealisticRuler(ctx, rx + 20, ry + 190, rw - 40, 56, 5.0, 5.4, 100, { hideNumbers: true, showDecimals: false, numSize: 13 });
        const x50 = sc1.xOrigin, x54 = sc1.xOrigin + 0.4 * sc1.pxPerUnit;
        const z50 = sc2.xOrigin, z54 = sc2.xOrigin + 0.4 * sc2.pxPerUnit;
        ctx.fillStyle = 'rgba(56,189,248,0.14)';
        ctx.beginPath(); ctx.moveTo(x50, ry + 98); ctx.lineTo(x54, ry + 98); ctx.lineTo(z54, ry + 188); ctx.lineTo(z50, ry + 188); ctx.closePath(); ctx.fill();
        for (let t0 = 0; t0 <= 4; t0++) {
          const val = 5.0 + t0 * 0.1, px = sc2.xOrigin + t0 * 0.1 * sc2.pxPerUnit;
          ctx.strokeStyle = '#090d16'; ctx.lineWidth = 2.4; ctx.beginPath(); ctx.moveTo(px, ry + 191); ctx.lineTo(px, ry + 220); ctx.stroke();
          ctx.font = 'bold 14px Inter, sans-serif'; ctx.fillStyle = '#090d16'; ctx.textAlign = 'center'; ctx.textBaseline = 'top'; ctx.fillText(val.toFixed(1), px, ry + 226);
        }
        for (const [val, txt, col, ly, align, dx] of [
          [5.09, 'A=5.09', '#38bdf8', 292, 'right', -4],
          [5.13, 'B=5.13', '#fbbf24', 342, 'center', 0],
          [5.20, 'C=5.2',  '#34d399', 292, 'left', 4],
          [5.31, 'D=5.31', '#f472b6', 342, 'center', 0]
        ]) {
          const px = sc2.xOrigin + (val - 5.0) * sc2.pxPerUnit;
          drawArrow(ctx, px, ry + ly - 18, px, ry + 247, col, 2.2, 6);
          ctx.font = 'bold 14px Kalam, cursive'; ctx.fillStyle = col; ctx.textAlign = align; ctx.textBaseline = 'middle';
          ctx.fillText(txt, px + dx, ry + ly);
        }
        ctx.font = 'bold 13px Inter, sans-serif'; ctx.fillStyle = '#94a3b8';
        ctx.fillText('Between 1 and 1.1: 1.01, 1.02, ..., 1.09', cx, ry + rh - 24);
        ctx.restore();
        break;
      }

      case 'zero_dilemma_scales_3d': {
        ctx.save();
        ctx.font = 'bold 14px Inter, sans-serif'; ctx.fillStyle = '#fde047'; ctx.textAlign = 'center';
        ctx.fillText('5 Lab Glass Beakers: 0.2 = 0.20 = 0.200 vs 0.02 & 0.002', cx, ry + 18);
        // 5 3D cylindrical glass beakers filled to 200/1000 vs 20/1000 vs 2/1000! (NO horizontal bars!)
        const beakers = [['0.2',200,'#4ade80'],['0.20',200,'#4ade80'],['0.200',200,'#4ade80'],['0.02',20,'#38bdf8'],['0.002',2,'#fb7185']];
        const bkH = 165, bkW = Math.min(62, (rw - 70) / 5), bkY = ry + 68;
        for (let i = 0; i < 5; i++) {
          const [lbl, cnt, col] = beakers[i], bx = rx + 26 + i * ((rw - 52 - bkW) / 4);
          const fh = Math.max(3, (cnt / 220) * bkH);
          ctx.fillStyle = col; ctx.fillRect(bx + 2, bkY + bkH - fh, bkW - 4, fh);
          ctx.strokeStyle = 'rgba(226,232,240,0.65)'; ctx.lineWidth = 2; ctx.strokeRect(bx, bkY, bkW, bkH);
          ctx.font = 'bold 13px monospace'; ctx.fillStyle = col; ctx.textAlign = 'center';
          ctx.fillText(lbl, bx + bkW / 2, bkY + bkH + 22);
          ctx.font = '10.5px Inter, sans-serif'; ctx.fillStyle = '#94a3b8';
          ctx.fillText(`${cnt}/1000`, bx + bkW / 2, bkY + bkH + 40);
        }
        ctx.font = 'bold 14px Inter, sans-serif'; ctx.textAlign = 'center';
        ctx.fillStyle = '#38bdf8'; ctx.fillText('Match Group 1:   4.5  =  4.50  =  04.50', cx, ry + 325);
        ctx.fillStyle = '#f472b6'; ctx.fillText('Match Group 2:   4.05  =  4.050   (Middle zero holds tenths!)', cx, ry + 362);
        ctx.restore();
        break;
      }

      case 'magnifying_glass_3_lenses': {
        ctx.save();
        ctx.font = 'bold 14px Inter, sans-serif'; ctx.fillStyle = '#38bdf8'; ctx.textAlign = 'center';
        ctx.fillText('Optical Magnification Lenses -> Thousandths (?) (p. 71)', cx, ry + 18);
        const lenses = [{ center: '3.05 to 3.06', tick: 9, ans: '3.059', col: '#38bdf8' }, { center: '9.87 to 9.88', tick: 6, ans: '9.876', col: '#fbbf24' }, { center: '0.40 to 0.41', tick: 7, ans: '0.407', col: '#4ade80' }];
        const band = (rh - 32) / 3;
        for (let i = 0; i < 3; i++) {
          const ln = lenses[i], ly = ry + 40 + i * band, midY = ly + band * 0.50;
          ctx.strokeStyle = ln.col; ctx.lineWidth = 3;
          ctx.beginPath(); ctx.roundRect(rx + 18, ly + 8, rw - 36, band - 20, (band - 20) / 2); ctx.stroke();
          const x1 = rx + 56, x2 = rx + rw - 56;
          ctx.strokeStyle = '#e2e8f0'; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(x1, midY); ctx.lineTo(x2, midY); ctx.stroke();
          for (let k = 0; k <= 10; k++) {
            const tx = lerp(x1, x2, k / 10), isAns = k === ln.tick;
            ctx.strokeStyle = isAns ? ln.col : '#94a3b8'; ctx.lineWidth = isAns ? 3 : 1.6;
            ctx.beginPath(); ctx.moveTo(tx, midY - (k % 5 === 0 ? 12 : 7)); ctx.lineTo(tx, midY + (k % 5 === 0 ? 12 : 7)); ctx.stroke();
            if (isAns) {
              ctx.fillStyle = ln.col; ctx.beginPath(); ctx.arc(tx, midY, 5, 0, Math.PI * 2); ctx.fill();
              ctx.font = 'bold 14px Kalam, cursive'; ctx.textAlign = 'center'; ctx.fillText(`? = ${ln.ans}`, tx, midY - 18);
            }
          }
          ctx.font = 'bold 12px Inter, sans-serif'; ctx.fillStyle = '#94a3b8'; ctx.textAlign = 'center';
          ctx.fillText(`Magnified Window: ${ln.center} (tick ${ln.tick})`, cx, ly + band - 20);
        }
        ctx.restore();
        break;
      }

      case 'number_line_drop_boxes_3d': {
        drawNumberLineBoxes(ctx, rx, ry, rw, rh, prog);
        break;
      }

      case 'compare_6456_vs_6465_arrows': {
        drawPlaceValueComparison6456(ctx, rx, ry, rw, rh, prog);
        break;
      }

      case 'closest_decimal_target_3d': {
        ctx.save();
        ctx.font = 'bold 14px Inter, sans-serif'; ctx.fillStyle = '#38bdf8'; ctx.textAlign = 'center';
        ctx.fillText('Archery Target 25 & Digit Tiles {4, 1, 8, 2, 5} (p. 73)', cx, ry + 18);
        // Concentric archery rings centered on bullseye 25!
        const ay = ry + 112;
        for (const [rr, fc] of [[68,'#1e293b'],[48,'#0284c7'],[28,'#ef4444'],[11,'#fde047']]) {
          ctx.fillStyle = fc; ctx.beginPath(); ctx.arc(cx, ay, rr, 0, Math.PI * 2); ctx.fill();
        }
        ctx.font = 'bold 12px Inter, sans-serif'; ctx.fillStyle = '#090d16'; ctx.textAlign = 'center'; ctx.fillText('25', cx, ay + 4);
        // Feathered arrows hitting 25.148 (closer inner ring!) vs 24.851 (slightly outer!)
        drawArrow(ctx, cx - 130, ay - 36, cx - 32, ay - 6, '#fb7185', 2.4, 7);
        ctx.font = 'bold 12px Inter, sans-serif'; ctx.fillStyle = '#fb7185'; ctx.fillText('24.851 (gap 0.149)', cx - 140, ay - 46);
        drawArrow(ctx, cx + 130, ay - 30, cx + 22, ay - 4, '#4ade80', 2.6, 8);
        ctx.fillStyle = '#4ade80'; ctx.fillText('25.148 (gap 0.148 WINS!)', cx + 125, ay - 46);

        const tiles = ['4', '1', '8', '2', '5'];
        for (let i = 0; i < 5; i++) {
          const tx = cx - 105 + i * 44;
          draw3DBox(ctx, tx, ry + 200, 34, 34, 5, '#0284c7', '#38bdf8', '#0369a1');
          ctx.font = 'bold 17px monospace'; ctx.fillStyle = '#f8fafc'; ctx.textAlign = 'center'; ctx.fillText(tiles[i], tx + 17, ry + 223);
        }
        const prs = ['1.01 -> 1 (0.01 vs 0.11)', '1.1 -> 1.09 (0.01 vs 0.04)', '3.65 -> 4 (0.35 vs 0.65)', '1.08 -> 1 (0.08 vs 0.18)'];
        for (let i = 0; i < 4; i++) {
          ctx.font = 'bold 13.5px Kalam, cursive'; ctx.fillStyle = '#fde047'; ctx.textAlign = 'left';
          ctx.fillText(prs[i], rx + 26, ry + 275 + i * 33);
        }
        ctx.restore();
        break;
      }

      case 'decimal_add_sub_align_3d': {
        ctx.save();
        ctx.font = 'bold 14px Inter, sans-serif'; ctx.fillStyle = '#fbbf24'; ctx.textAlign = 'center';
        ctx.fillText('Vertical Decimal-Point Alignment Beam (pp. 74-75)', cx, ry + 18);
        const dotX = cx + 10;
        ctx.save(); ctx.strokeStyle = 'rgba(239, 68, 68, 0.72)'; ctx.lineWidth = 2.4; ctx.setLineDash([5, 4]);
        ctx.beginPath(); ctx.moveTo(dotX, ry + 42); ctx.lineTo(dotX, ry + rh - 24); ctx.stroke(); ctx.restore();
        const blocks = [{ y:ry+68, a:' 75.345', op:'+', b:' 86.691', r:'162.036', col:'#4ade80' }, { y:ry+245, a:' 84.691', op:'-', b:' 77.345', r:'  7.346', col:'#38bdf8' }];
        for (const bl of blocks) {
          ctx.font = 'bold 26px monospace';
          for (const [yy, txt, c] of [[bl.y, bl.a, '#f8fafc'], [bl.y + 38, bl.b, '#fde047'], [bl.y + 84, bl.r, bl.col]]) {
            const pts = txt.split('.');
            ctx.fillStyle = c; ctx.textAlign = 'right'; ctx.fillText(pts[0], dotX - 4, yy);
            ctx.textAlign = 'center'; ctx.fillStyle = '#ef4444'; ctx.fillText('.', dotX, yy);
            ctx.textAlign = 'left'; ctx.fillStyle = c; ctx.fillText(pts[1], dotX + 6, yy);
          }
          ctx.font = 'bold 24px monospace'; ctx.fillStyle = '#fbbf24'; ctx.textAlign = 'left'; ctx.fillText(bl.op, dotX - 110, bl.y + 38);
          ctx.strokeStyle = '#94a3b8'; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(dotX - 115, bl.y + 52); ctx.lineTo(dotX + 85, bl.y + 52); ctx.stroke();
        }
        ctx.restore();
        break;
      }

      case 'p75_column_grid_16': {
        ctx.save();
        ctx.font = 'bold 14px Inter, sans-serif'; ctx.fillStyle = '#38bdf8'; ctx.textAlign = 'center';
        ctx.fillText('All 16 Answer Checks: Q1 (+) & Q2 (-) — p. 75', cx, ry + 18);
        const q1 = ['(a) 7.9','(b) 26.8','(c) 7.41','(d) 18.11','(e) 39.10','(f) 1.534','(g) 0.78','(h) 6.723'];
        const q2 = ['(a) 3.3','(b) 9.2','(c) 5.9','(d) 0.802','(e) 16.95','(f) 16.405','(g) 0.81','(h) 5.749'];
        const c1 = rx + 26, c2 = rx + rw * 0.52;
        ctx.font = 'bold 14px Inter, sans-serif'; ctx.textAlign = 'left';
        ctx.fillStyle = '#4ade80'; ctx.fillText('Q1. ADDITION (+)', c1, ry + 54);
        ctx.fillStyle = '#fb7185'; ctx.fillText('Q2. SUBTRACTION (-)', c2, ry + 54);
        for (let i = 0; i < 8; i++) {
          const yy = ry + 86 + i * 42;
          ctx.font = 'bold 15px monospace';
          ctx.fillStyle = '#f8fafc'; ctx.fillText(q1[i], c1, yy);
          ctx.fillStyle = '#fde047'; ctx.fillText(q2[i], c2, yy);
        }
        ctx.font = 'bold 14px Kalam, cursive'; ctx.fillStyle = '#38bdf8'; ctx.textAlign = 'center';
        ctx.fillText('Bottom Sequence (+0.4): 6.4,  6.8,  7.2', cx, ry + rh - 24);
        ctx.restore();
        break;
      }

      case 'eight_decimal_sequences_3d': {
        ctx.save();
        ctx.font = 'bold 14px Inter, sans-serif'; ctx.fillStyle = '#a855f7'; ctx.textAlign = 'center';
        ctx.fillText('8 Sequence Arches & Sum Estimation Gauge (p. 76)', cx, ry + 18);
        const seqs = [['+0.05','(a) 4.55, 4.6, 4.65','#38bdf8'],['+0.50','(b) 27.25, 27.75, 28.25','#34d399'],['+0.11','(c) 10.89, 11.00, 11.11','#4ade80'],['+2.5','(d) 21.0, 23.5, 26.0','#fbbf24'],['+0.9','(e) 11.2, 12.1, 13.0','#a855f7'],['-0.05','(f) 4.85, 4.80, 4.75','#fb7185'],['-0.50','(g) 10.95, 10.45, 9.95','#f472b6'],['-3.5','(h) 26.0, 22.5, 19.0','#f97316']];
        for (let i = 0; i < 8; i++) {
          const [rule, res, col] = seqs[i], yy = ry + 48 + i * 38;
          draw3DSphere(ctx, rx + 36, yy - 4, 15, '#ffffff', col, '#0f172a');
          ctx.font = 'bold 9.5px monospace'; ctx.fillStyle = '#090d16'; ctx.textAlign = 'center'; ctx.fillText(rule, rx + 36, yy - 1);
          drawArrow(ctx, rx + 56, yy - 4, rx + 82, yy - 4, col, 1.8, 5);
          ctx.font = 'bold 14px Kalam, cursive'; ctx.fillStyle = '#f8fafc'; ctx.textAlign = 'left'; ctx.fillText(res, rx + 90, yy);
        }
        const ey = ry + rh - 52;
        ctx.strokeStyle = '#94a3b8'; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(rx + 40, ey); ctx.lineTo(rx + rw - 40, ey); ctx.stroke();
        ctx.fillStyle = '#fde047'; ctx.beginPath(); ctx.arc(cx + 8, ey, 6, 0, Math.PI * 2); ctx.fill();
        ctx.font = 'bold 13px Inter, sans-serif'; ctx.textAlign = 'center';
        ctx.fillStyle = '#38bdf8'; ctx.fillText('Floor: 33', rx + 65, ey + 20);
        ctx.fillStyle = '#4ade80'; ctx.fillText('Exact: 34.138', cx + 8, ey - 14);
        ctx.fillStyle = '#38bdf8'; ctx.fillText('Ceil: 35', rx + rw - 65, ey + 20);
        ctx.restore();
        break;
      }

      case 'disasters_and_clocks_3d': {
        ctx.save();
        ctx.font = 'bold 14px Inter, sans-serif'; ctx.fillStyle = '#fb7185'; ctx.textAlign = 'center';
        ctx.fillText('Non-Decimal Dots: Clocks (60) & Cricket Overs (6)', cx, ry + 18);
        // 3D Clock showing 4:30
        const clX = cx - 95, clY = ry + 115, cr = 50;
        ctx.strokeStyle = '#38bdf8'; ctx.lineWidth = 3; ctx.beginPath(); ctx.arc(clX, clY, cr, 0, Math.PI * 2); ctx.stroke();
        ctx.strokeStyle = '#fde047'; ctx.lineWidth = 3.5; ctx.beginPath(); ctx.moveTo(clX, clY); ctx.lineTo(clX + 20, clY + 18); ctx.stroke();
        ctx.strokeStyle = '#4ade80'; ctx.lineWidth = 2.4; ctx.beginPath(); ctx.moveTo(clX, clY); ctx.lineTo(clX, clY + 38); ctx.stroke();
        ctx.font = 'bold 13px Kalam, cursive'; ctx.fillStyle = '#4ade80'; ctx.textAlign = 'center';
        ctx.fillText('4.5 hrs = 4:30!', clX, clY + cr + 18);
        // 3D Red Cricket Ball + Over Score
        const ox = cx + 95, oy = ry + 115;
        draw3DSphere(ctx, ox, oy, 36, '#fca5a5', '#dc2626', '#7f1d1d');
        ctx.strokeStyle = '#fef08a'; ctx.lineWidth = 2; ctx.setLineDash([4, 3]);
        ctx.beginPath(); ctx.arc(ox, oy, 32, -0.4, 2.7); ctx.stroke(); ctx.setLineDash([]);
        ctx.font = 'bold 14px monospace'; ctx.fillStyle = '#ffffff'; ctx.fillText('5.5 OV', ox, oy + 5);
        ctx.font = 'bold 13px Kalam, cursive'; ctx.fillStyle = '#fb7185'; ctx.fillText('= 5 ov 5 balls (Base 6)', ox, clY + cr + 18);

        const lines = ['• Amsterdam: €188M paid instead of €1.88M (100×!)', '• Gimli Glider 1983: 22,300 lb vs kg fuel crash!', '• Medicine Dose: 0.05 mg vs 0.5 mg = 10× error!', '• 2.5 ft = 2 ft 6 in  (1 ft = 12 inches!)', '• History: Shridharacharya -> al-Uqlidisi -> Napier'];
        for (let i = 0; i < 5; i++) {
          ctx.font = 'bold 13px Inter, sans-serif'; ctx.fillStyle = i < 3 ? '#fda4af' : (i === 3 ? '#38bdf8' : '#fde047'); ctx.textAlign = 'left';
          ctx.fillText(lines[i], rx + 14, ry + 228 + i * 38);
        }
        ctx.restore();
        break;
      }

      // ================ PART 6: Q1 TO Q16 UNIQUE SCENES (Slides 43-58) ================
      case 'q1_fraction_dials_3d': {
        ctx.save();
        ctx.font = 'bold 14px Inter, sans-serif'; ctx.fillStyle = '#38bdf8'; ctx.textAlign = 'center';
        ctx.fillText('Q1. Four Decimal Conversion Dials (p. 78)', cx, ry + 18);
        const dials = [['(a) 5/100', '0.05', 0.05, '#38bdf8'], ['(b) 16/1000', '0.016', 0.016, '#fbbf24'], ['(c) 12/10', '1.2', 0.85, '#4ade80'], ['(d) 254/1000', '0.254', 0.254, '#f472b6']];
        for (let i = 0; i < 4; i++) {
          const [fr, dec, fill, col] = dials[i], dx = cx + (i % 2 === 0 ? -105 : 105), dy = ry + 125 + Math.floor(i / 2) * 185, r = 64;
          ctx.strokeStyle = 'rgba(148,163,184,0.22)'; ctx.lineWidth = 10; ctx.beginPath(); ctx.arc(dx, dy, r, 0, Math.PI * 2); ctx.stroke();
          ctx.strokeStyle = col; ctx.lineWidth = 10; ctx.beginPath(); ctx.arc(dx, dy, r, -Math.PI / 2, -Math.PI / 2 + Math.PI * 2 * Math.max(0.08, fill)); ctx.stroke();
          ctx.font = 'bold 13px monospace'; ctx.fillStyle = '#cbd5e1'; ctx.textAlign = 'center'; ctx.fillText(fr, dx, dy - 6);
          ctx.font = 'bold 20px Kalam, cursive'; ctx.fillStyle = col; ctx.fillText(dec, dx, dy + 22);
        }
        ctx.restore();
        break;
      }

      case 'q2_prism_splitter_3d': {
        ctx.save();
        ctx.font = 'bold 14px Inter, sans-serif'; ctx.fillStyle = '#fbbf24'; ctx.textAlign = 'center';
        ctx.fillText('Q2. Crystal Place-Value Prism Splitter (p. 79)', cx, ry + 18);
        // 3D Glass Prism triangle center splitting decimal into rays!
        const py = ry + 125;
        ctx.fillStyle = 'rgba(56,189,248,0.18)'; ctx.strokeStyle = '#38bdf8'; ctx.lineWidth = 2.4;
        ctx.beginPath(); ctx.moveTo(cx, py - 46); ctx.lineTo(cx - 52, py + 44); ctx.lineTo(cx + 52, py + 44); ctx.closePath(); ctx.fill(); ctx.stroke();
        drawArrow(ctx, rx + 26, py, cx - 34, py, '#fde047', 3, 7);
        ctx.font = 'bold 18px monospace'; ctx.fillStyle = '#fde047'; ctx.textAlign = 'left'; ctx.fillText('0.362', rx + 20, py - 14);
        for (const [yy, txt, col] of [[py-36,'3/10 (tenths)','#38bdf8'],[py,'6/100 (hundredths)','#4ade80'],[py+36,'2/1000 (thousandths)','#f472b6']]) {
          drawArrow(ctx, cx + 32, py, cx + 100, yy, col, 2.2, 6);
          ctx.font = 'bold 13px monospace'; ctx.fillStyle = col; ctx.fillText(txt, cx + 106, yy + 4);
        }
        const items = ['(a) 0.34 = 3/10 + 4/100', '(b) 1.02 = 1 + 2/100', '(c) 0.8 = 8/10', '(d) 0.362 = 3/10 + 6/100 + 2/1000'];
        for (let i = 0; i < 4; i++) {
          ctx.font = 'bold 15px Kalam, cursive'; ctx.fillStyle = '#4ade80'; ctx.textAlign = 'left';
          ctx.fillText(items[i], rx + 28, ry + 235 + i * 44);
        }
        ctx.restore();
        break;
      }

      case 'q3_zoom_64_to_66_3d': {
        ctx.save();
        ctx.font = 'bold 14px Inter, sans-serif'; ctx.fillStyle = '#38bdf8'; ctx.textAlign = 'center';
        ctx.fillText('Q3. 6.4 to 6.6 Number Line (4 Gaps per 0.1 = 0.025 Step!)', cx, ry + 20);
        const x1 = rx + 24, x2 = rx + rw - 24, lx1 = x1 + 26, lx2 = x2 - 26, ly = ry + 135;
        drawDoubleArrowLine(ctx, x1, x2, ly, '#e2e8f0', 2.4);
        // 8 equal intervals (0.025 each from 6.4 to 6.6!)
        for (let i = 0; i <= 8; i++) {
          const tx = lerp(lx1, lx2, i / 8), isMajor = i % 4 === 0;
          ctx.strokeStyle = isMajor ? '#38bdf8' : '#cbd5e1'; ctx.lineWidth = isMajor ? 2.8 : 1.8;
          ctx.beginPath(); ctx.moveTo(tx, ly - (isMajor ? 16 : 11)); ctx.lineTo(tx, ly + (isMajor ? 16 : 11)); ctx.stroke();
          if (isMajor) {
            ctx.font = 'bold 16px Inter, sans-serif'; ctx.fillStyle = '#38bdf8'; ctx.textAlign = 'center';
            ctx.fillText((6.4 + i * 0.025).toFixed(1), tx, ly - 24);
          }
        }
        for (const [idx, ltr, val, col, boxOffset] of [[2,'a','6.45','#38bdf8',64],[5,'c','6.525','#fbbf24',128],[6,'b','6.55','#4ade80',64]]) {
          const px = lerp(lx1, lx2, idx / 8), boxY = ly + boxOffset;
          drawArrow(ctx, px, ly + 12, px, boxY - 4, col, 2.2, 7);
          ctx.strokeStyle = col; ctx.lineWidth = 2.2; ctx.strokeRect(px - 34, boxY, 68, 42);
          ctx.font = 'bold 12px Inter, sans-serif'; ctx.fillStyle = col; ctx.textAlign = 'left'; ctx.fillText(ltr, px - 28, boxY + 14);
          ctx.font = 'bold 16px monospace'; ctx.fillStyle = '#4ade80'; ctx.textAlign = 'center'; ctx.fillText(val, px + 4, boxY + 29);
        }
        ctx.font = 'bold 14px Kalam, cursive'; ctx.fillStyle = '#fde047'; ctx.textAlign = 'center';
        ctx.fillText('Each quarter-tenth tick = 0.1 ÷ 4 = 0.025!', cx, ry + rh - 44);
        ctx.restore();
        break;
      }

      case 'q4_medal_podiums_3d': {
        ctx.save();
        ctx.font = 'bold 14px Inter, sans-serif'; ctx.fillStyle = '#fbbf24'; ctx.textAlign = 'center';
        ctx.fillText('Q4. Descending Medal Tracks #1 -> #5 (p. 79)', cx, ry + 18);
        const sets = [
          ['(a)', ['11.10', '11.01', '1.101', '1.011', '1.01'], '#38bdf8'],
          ['(b)', ['2.768', '2.698', '2.675', '2.567', '2.499'], '#34d399'],
          ['(c)', ['4.678', '4.666', '4.656', '4.600', '4.595'], '#fbbf24'],
          ['(d)', ['33.331', '33.313', '33.31', '33.133', '33.13'], '#f472b6']
        ];
        const rowH = (rh - 40) / 4;
        for (let s = 0; s < 4; s++) {
          const [lbl, vals, col] = sets[s], yy = ry + 62 + s * rowH;
          ctx.font = 'bold 14px Inter, sans-serif'; ctx.fillStyle = col; ctx.textAlign = 'left'; ctx.fillText(lbl, rx + 8, yy + 6);
          for (let i = 0; i < 5; i++) {
            const px = rx + 68 + i * ((rw - 100) / 4);
            const r = 24 - i * 2.5;
            draw3DSphere(ctx, px, yy, r, '#ffffff', i === 0 ? '#fbbf24' : (i === 1 ? '#e2e8f0' : col), '#0f172a');
            ctx.font = 'bold 10.5px monospace'; ctx.fillStyle = '#090d16'; ctx.textAlign = 'center'; ctx.fillText(vals[i], px, yy + 4);
            ctx.font = 'bold 10px Inter, sans-serif'; ctx.fillStyle = '#94a3b8'; ctx.fillText(`#${i + 1}`, px, yy + r + 14);
          }
        }
        ctx.restore();
        break;
      }

      case 'q5_digit_cards_30_3d': {
        ctx.save();
        ctx.font = 'bold 14px Inter, sans-serif'; ctx.fillStyle = '#38bdf8'; ctx.textAlign = 'center';
        ctx.fillText('Q5. Digit Cards {1, 4, 0, 8, 6} Target 30 & 100..1000', cx, ry + 18);
        for (let i = 0; i < 5; i++) {
          const tx = cx - 108 + i * 44;
          draw3DBox(ctx, tx, ry + 54, 34, 36, 5, '#7c3aed', '#a855f7', '#4c1d95');
          ctx.font = 'bold 18px monospace'; ctx.fillStyle = '#f8fafc'; ctx.textAlign = 'center'; ctx.fillText(['1','4','0','8','6'][i], tx + 17, ry + 78);
        }
        // Part (a) Target 30 Arc: 18.640 vs 40.168
        const ly = ry + 175, xA = rx + 30, xB = rx + rw - 30;
        ctx.strokeStyle = '#e2e8f0'; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(xA, ly); ctx.lineTo(xB, ly); ctx.stroke();
        const x30 = lerp(xA, xB, 0.50), x18 = lerp(xA, xB, 0.14), x40 = lerp(xA, xB, 0.80);
        ctx.fillStyle = '#ef4444'; ctx.beginPath(); ctx.arc(x30, ly, 7, 0, Math.PI * 2); ctx.fill();
        ctx.font = 'bold 14px Inter, sans-serif'; ctx.fillStyle = '#f8fafc'; ctx.fillText('30', x30, ly - 14);
        drawBracketH(ctx, x18, x30, ly + 14, 10, '#fb7185', 'gap 11.36', 'bold 12px monospace');
        ctx.fillStyle = '#fb7185'; ctx.fillText('18.640', x18, ly - 14);
        drawBracketH(ctx, x30, x40, ly + 44, 10, '#4ade80', 'gap 10.168 WINS!', 'bold 12px monospace');
        ctx.fillStyle = '#4ade80'; ctx.fillText('40.168', x40, ly - 14);

        // Part (b) Vault 104.68
        ctx.font = 'bold 15px Kalam, cursive'; ctx.fillStyle = '#fde047';
        ctx.fillText('(b) Smallest in 100..1000: Place smallest digits left -> right:', cx, ry + 295);
        ctx.font = 'bold 28px monospace'; ctx.fillStyle = '#4ade80';
        ctx.fillText('1  0  4  .  6  8', cx, ry + 340);
        ctx.restore();
        break;
      }

      case 'q6_more_digits_myth_3d': {
        ctx.save();
        ctx.font = 'bold 14px Inter, sans-serif'; ctx.fillStyle = '#fb7185'; ctx.textAlign = 'center';
        ctx.fillText('Q6. Myth-Buster Seesaw: Does More Digits Mean Bigger?', cx, ry + 18);
        // Fulcrum & Heavy Tilted Seesaw proving 2.5 (right) > 2.05 (left)!
        const fx = cx, fy = ry + 215;
        ctx.fillStyle = '#64748b'; ctx.beginPath(); ctx.moveTo(fx - 32, fy + 64); ctx.lineTo(fx, fy); ctx.lineTo(fx + 32, fy + 64); ctx.closePath(); ctx.fill();
        ctx.save(); ctx.translate(fx, fy); ctx.rotate(0.24); // tilts right DOWN because 2.5 is heavier!
        ctx.strokeStyle = '#fbbf24'; ctx.lineWidth = 7; ctx.beginPath(); ctx.moveTo(-165, 0); ctx.lineTo(165, 0); ctx.stroke();
        draw3DBox(ctx, -145, -36, 92, 34, 8, '#0284c7', '#38bdf8', '#0369a1');
        ctx.font = 'bold 16px monospace'; ctx.fillStyle = '#090d16'; ctx.textAlign = 'center'; ctx.fillText('2.05', -99, -13);
        draw3DBox(ctx, 48, -56, 108, 54, 12, '#16a34a', '#4ade80', '#15803d');
        ctx.font = 'bold 18px monospace'; ctx.fillText('2.50', 102, -23);
        ctx.restore();

        ctx.font = 'bold 18px Inter, sans-serif'; ctx.fillStyle = '#ef4444'; ctx.textAlign = 'center';
        ctx.fillText('MYTH BUSTED: NO!', cx, ry + 325);
        ctx.font = 'bold 14px Kalam, cursive'; ctx.fillStyle = '#4ade80';
        ctx.fillText('2.5 (= 2.50, 5 tenths)  >  2.05 (0 tenths)!', cx, ry + 362);
        ctx.restore();
        break;
      }

      case 'q7_mahi_vegetable_scale_3d': {
        ctx.save();
        ctx.font = 'bold 14px Inter, sans-serif'; ctx.fillStyle = '#34d399'; ctx.textAlign = 'center';
        ctx.fillText('Q7. Mahi\'s Market Basket on Hanging Dial Scale', cx, ry + 18);
        // Hanging spring dial gauge at top + basket holding 5 colorful vegetables!
        draw3DSphere(ctx, cx, ry + 92, 42, '#f8fafc', '#1e293b', '#090d16');
        ctx.strokeStyle = '#4ade80'; ctx.lineWidth = 3; ctx.beginPath(); ctx.arc(cx, ry + 92, 36, 0, Math.PI * 2); ctx.stroke();
        ctx.font = 'bold 17px monospace'; ctx.fillStyle = '#4ade80'; ctx.textAlign = 'center'; ctx.fillText('1.30 kg', cx, ry + 98);
        ctx.strokeStyle = '#94a3b8'; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(cx, ry + 134); ctx.lineTo(cx - 80, ry + 185); ctx.moveTo(cx, ry + 134); ctx.lineTo(cx + 80, ry + 185); ctx.stroke();
        // Back of woven basket -> 3D colorful vegetables -> front rim so veggies sit INSIDE basket!
        draw3DBox(ctx, cx - 105, ry + 188, 210, 14, 10, '#92400e', '#b45309', '#451a03');
        const veg = [['Beans 0.25kg','#22c55e'],['Carrots 0.3kg','#f97316'],['Potatoes 0.5kg','#eab308'],['Capsicum 0.2kg','#10b981'],['Ginger 0.05kg','#fcd34d']];
        for (let i = 0; i < 5; i++) {
          draw3DSphere(ctx, cx - 76 + i * 38, ry + 182, 16, '#ffffff', veg[i][1], '#0f172a');
          ctx.font = 'bold 13px Kalam, cursive'; ctx.fillStyle = veg[i][1]; ctx.textAlign = 'left';
          ctx.fillText(`• ${veg[i][0]}`, rx + 36, ry + 282 + i * 24);
        }
        draw3DBox(ctx, cx - 105, ry + 194, 210, 56, 10, '#d97706', '#fbbf24', '#78350f');
        ctx.restore();
        break;
      }

      case 'q8_pinto_milk_cans_3d': {
        ctx.save();
        ctx.font = 'bold 14px Inter, sans-serif'; ctx.fillStyle = '#38bdf8'; ctx.textAlign = 'center';
        ctx.fillText('Q8. Pinto\'s 25 Litre Dairy Tank & 3 First-Days Milk Cans', cx, ry + 18);
        // 3 Aluminum milk cans at top!
        for (let i = 0; i < 3; i++) {
          const mx = rx + 58 + i * 115, my = ry + 64, lbl = ['3.79 L','4.20 L','4.25 L'][i];
          draw3DBox(ctx, mx, my + 12, 46, 56, 8, '#cbd5e1', '#f8fafc', '#64748b');
          draw3DBox(ctx, mx + 10, my, 26, 12, 6, '#94a3b8', '#e2e8f0', '#475569');
          ctx.font = 'bold 13px monospace'; ctx.fillStyle = '#38bdf8'; ctx.textAlign = 'center'; ctx.fillText(lbl, mx + 23, my + 86);
        }
        ctx.font = 'bold 14px Inter, sans-serif'; ctx.fillStyle = '#fbbf24';
        ctx.fillText('First 3 Days Total = 12.24 L poured', cx, ry + 178);
        // Main 25 L Stainless Tank below showing remaining 12.76 L!
        const bkX = cx - 64, bkY = ry + 205, bkW = 128, bkH = 152;
        draw3DBox(ctx, bkX, bkY, bkW, bkH, 12, '#1e293b', '#334155', '#0f172a', '#94a3b8');
        const fillH = bkH * (12.76 / 25);
        draw3DBox(ctx, bkX + 2, bkY + bkH - fillH, bkW - 4, fillH, 10, '#0284c7', '#38bdf8', '#0369a1');
        ctx.font = 'bold 15px monospace'; ctx.fillStyle = '#4ade80';
        ctx.fillText('Last 3 Days: 12.76 L', cx, bkY + bkH + 28);
        ctx.restore();
        break;
      }

      case 'q9_tinku_weighing_scale_3d': {
        ctx.save();
        ctx.font = 'bold 14px Inter, sans-serif'; ctx.fillStyle = '#fb7185'; ctx.textAlign = 'center';
        ctx.fillText('Q9. Tinku\'s Weighing Machine Dials: Jan -> Feb', cx, ry + 18);
        // Two 3D square bathroom weighing scales side by side!
        const dials = [['JANUARY', '35.75 kg', '#38bdf8', cx - 108], ['FEBRUARY', '34.50 kg', '#4ade80', cx + 108]];
        for (const [m, w, col, sx] of dials) {
          draw3DBox(ctx, sx - 76, ry + 84, 152, 152, 12, '#1e293b', '#475569', '#0f172a', col);
          draw3DSphere(ctx, sx, ry + 150, 44, '#090d16', '#0f172a', '#020617');
          ctx.font = 'bold 12px Inter, sans-serif'; ctx.fillStyle = '#94a3b8'; ctx.textAlign = 'center'; ctx.fillText(m, sx, ry + 70);
          ctx.font = 'bold 17px monospace'; ctx.fillStyle = col; ctx.fillText(w, sx, ry + 156);
        }
        drawArrow(ctx, cx - 22, ry + 155, cx + 22, ry + 155, '#fb7185', 2.8, 7);
        ctx.font = 'bold 17px Kalam, cursive'; ctx.fillStyle = '#fb7185'; ctx.fillText('Change = 35.75 - 34.50 = LOST 1.25 kg!', cx, ry + 305);
        ctx.restore();
        break;
      }

      case 'q10_alternating_jump_3d': {
        ctx.save();
        ctx.font = 'bold 14px Inter, sans-serif'; ctx.fillStyle = '#a855f7'; ctx.textAlign = 'center';
        ctx.fillText('Q10. Alternating (+0.9, -0.01) Stepping Stones (p. 79)', cx, ry + 18);
        const terms = ['5.5','6.4','6.39','7.29','7.28','8.18*','8.17*','9.07','9.06'];
        for (let i = 0; i < 9; i++) {
          const col = i >= 7 ? '#4ade80' : (i === 5 || i === 6 ? '#fb7185' : '#38bdf8');
          const px = rx + 54 + (i % 3) * 145, py = ry + 82 + Math.floor(i / 3) * 98;
          draw3DSphere(ctx, px, py, 28, '#ffffff', col, '#0f172a');
          ctx.font = 'bold 13px monospace'; ctx.fillStyle = '#090d16'; ctx.textAlign = 'center'; ctx.fillText(terms[i], px, py + 4);
          if (i < 8 && (i % 3 !== 2)) {
            drawArrow(ctx, px + 32, py, px + 110, py, i % 2 === 0 ? '#34d399' : '#fbbf24', 2, 6);
            ctx.font = 'bold 11px monospace'; ctx.fillStyle = i % 2 === 0 ? '#34d399' : '#fbbf24';
            ctx.fillText(i % 2 === 0 ? '+0.9' : '-0.01', px + 71, py - 12);
          }
        }
        ctx.font = 'bold 12px Inter, sans-serif'; ctx.fillStyle = '#fda4af'; ctx.textAlign = 'center';
        ctx.fillText('*Note: 8.18, 8.17 corrected from print typo "6.18, 6.17"', cx, ry + rh - 24);
        ctx.restore();
        break;
      }

      case 'q11_km_to_mm_chain_3d': {
        ctx.save();
        ctx.font = 'bold 14px Inter, sans-serif'; ctx.fillStyle = '#fbbf24'; ctx.textAlign = 'center';
        ctx.fillText('Q11. Highway Milestone: 1 km = 10,00,000 mm', cx, ry + 18);
        // Indian yellow/white Highway 1 km milestone!
        draw3DBox(ctx, cx - 44, ry + 56, 88, 62, 10, '#facc15', '#fef08a', '#ca8a04');
        draw3DBox(ctx, cx - 44, ry + 96, 88, 36, 10, '#f8fafc', '#ffffff', '#cbd5e1');
        ctx.font = 'bold 16px Inter, sans-serif'; ctx.fillStyle = '#090d16'; ctx.textAlign = 'center'; ctx.fillText('1 km', cx, ry + 84);
        ctx.font = 'bold 12px monospace'; ctx.fillText('= 1000 m', cx, ry + 118);

        const nodes = [['1 km','#fbbf24'],['1,000 m','#38bdf8'],['1,00,000 cm','#34d399'],['10,00,000 mm','#4ade80']];
        const ops = ['×1000', '×100', '×10'];
        for (let i = 0; i < 4; i++) {
          const yy = ry + 178 + i * 56;
          draw3DSphere(ctx, cx - 90, yy, 18, '#ffffff', nodes[i][1], '#0f172a');
          ctx.font = 'bold 16px monospace'; ctx.fillStyle = nodes[i][1]; ctx.textAlign = 'left'; ctx.fillText(nodes[i][0], cx - 54, yy + 6);
          if (i < 3) {
            drawArrow(ctx, cx - 90, yy + 20, cx - 90, yy + 36, '#cbd5e1', 1.8, 5);
            ctx.font = 'bold 11.5px monospace'; ctx.fillStyle = '#94a3b8'; ctx.fillText(ops[i], cx - 150, yy + 32);
          }
        }
        ctx.restore();
        break;
      }

      case 'q12_railway_ticket_3d': {
        ctx.save();
        ctx.font = 'bold 14px Inter, sans-serif'; ctx.fillStyle = '#38bdf8'; ctx.textAlign = 'center';
        ctx.fillText('Q12. Indian Railways Travel Insurance Fee (p. 79)', cx, ry + 18);
        // 3D stylized Blue/Yellow Locomotive Engine!
        const lx = rx + 42, ly = ry + 68;
        draw3DBox(ctx, lx, ly + 18, 165, 58, 12, '#0284c7', '#38bdf8', '#0369a1');
        draw3DBox(ctx, lx + 125, ly + 26, 36, 22, 4, '#fef08a', '#ffffff', '#eab308');
        ctx.fillStyle = '#facc15'; ctx.fillRect(lx, ly + 56, 165, 10);
        for (let w = 0; w < 3; w++) draw3DSphere(ctx, lx + 28 + w * 52, ly + 82, 13, '#e2e8f0', '#475569', '#090d16');

        // Glowing E-Ticket Box
        const tx = cx - 140, ty = ry + 195, tw = 280, bh = 135;
        draw3DBox(ctx, tx, ty, tw, bh, 8, '#0f172a', '#1e293b', '#020617', '#fbbf24');
        ctx.font = 'bold 14px monospace'; ctx.fillStyle = '#fbbf24'; ctx.textAlign = 'center';
        ctx.fillText('IRCTC TRAVEL INSURANCE', cx, ty + 28);
        ctx.font = 'bold 15px monospace'; ctx.fillStyle = '#f8fafc';
        ctx.fillText('Fee = 45 p = ₹0.45 / pass.', cx, ty + 62);
        ctx.fillStyle = '#38bdf8'; ctx.fillText('1,00,000 × ₹0.45', cx, ty + 90);
        ctx.font = 'bold 20px monospace'; ctx.fillStyle = '#4ade80'; ctx.fillText('Total = ₹45,000', cx, ty + 120);
        ctx.restore();
        break;
      }

      case 'q13_greater_place_cubes_3d': {
        ctx.save();
        ctx.font = 'bold 14px Inter, sans-serif'; ctx.fillStyle = '#34d399'; ctx.textAlign = 'center';
        ctx.fillText('Q13. Compare Place Sizes via 3D Base-10 Cubes', cx, ry + 18);
        const prs = [
          ['(a) 10/1000 vs 1/10', '1/10 = 100/1000 WINS!', '#38bdf8'],
          ['(b) 1/100 vs 90/1000', '90/1000 (0.090) WINS!', '#fbbf24'],
          ['(c) 1/1000 vs 90/100', '90/100 = 900/1000 WINS!', '#4ade80']
        ];
        for (let i = 0; i < 3; i++) {
          const [qTxt, aTxt, col] = prs[i], yy = ry + 68 + i * 112;
          // Small isometric 3D cube on left vs larger cube on right!
          draw3DBox(ctx, rx + 36, yy + 14, 18, 18, 7, '#64748b', '#94a3b8', '#334155');
          ctx.font = 'bold 15px Inter, sans-serif'; ctx.fillStyle = '#94a3b8'; ctx.textAlign = 'center'; ctx.fillText('<', rx + 82, yy + 28);
          draw3DBox(ctx, rx + 102, yy, 38, 38, 12, col, '#f8fafc', '#0f172a');
          ctx.font = 'bold 14px Inter, sans-serif'; ctx.fillStyle = '#f8fafc'; ctx.textAlign = 'left'; ctx.fillText(qTxt, rx + 165, yy + 14);
          ctx.font = 'bold 14px Kalam, cursive'; ctx.fillStyle = col; ctx.fillText(aTxt, rx + 165, yy + 38);
        }
        ctx.restore();
        break;
      }

      case 'q14_regroup_abacus_3d': {
        ctx.save();
        ctx.font = 'bold 14px Inter, sans-serif'; ctx.fillStyle = '#fbbf24'; ctx.textAlign = 'center';
        ctx.fillText('Q14. Base-10 Regrouping Abacus -> Decimal Forms (p. 80)', cx, ry + 18);
        const rows = [
          ['(a)', '87 + 0.5 + 0.60', '88.10', '#38bdf8'],
          ['(b)', '120 + 1.2', '121.2', '#34d399'],
          ['(c)', '100 + 10 + 1 + 0.1', '111.1', '#fbbf24'],
          ['(d)', '250 + 25 + 2.5 + 0.25', '277.75', '#4ade80']
        ];
        for (let i = 0; i < 4; i++) {
          const [pt, sum, ans, col] = rows[i], yy = ry + 78 + i * 92;
          ctx.strokeStyle = 'rgba(148,163,184,0.35)'; ctx.lineWidth = 3;
          ctx.beginPath(); ctx.moveTo(rx + 28, yy); ctx.lineTo(rx + 145, yy); ctx.stroke();
          for (let b = 0; b < 4; b++) draw3DSphere(ctx, rx + 44 + b * 24, yy, 9, '#ffffff', col, '#0f172a');
          ctx.font = 'bold 13px monospace'; ctx.fillStyle = '#cbd5e1'; ctx.textAlign = 'left';
          ctx.fillText(`${pt} ${sum}`, rx + 165, yy - 6);
          ctx.font = 'bold 18px Kalam, cursive'; ctx.fillStyle = col; ctx.fillText(`= ${ans}`, rx + 165, yy + 22);
        }
        ctx.restore();
        break;
      }

      case 'q15_eight_box_puzzle_3d': {
        ctx.save();
        ctx.font = 'bold 14px Inter, sans-serif'; ctx.fillStyle = '#fbbf24'; ctx.textAlign = 'center';
        ctx.fillText('Q15. 8-Box Digit Puzzle (Digits 0-9 Used Once, Sum ~ 10.5)', cx, ry + 18);
        const rowsB = [['', ['9','4','7','6'], '#fbbf24'], ['+', ['1','0','2','5'], '#38bdf8']];
        const bx0 = cx - 108, by0 = ry + 68;
        for (let r = 0; r < 2; r++) {
          const [op, digs, col] = rowsB[r], yy = by0 + r * 58;
          if (op) { ctx.font = 'bold 24px monospace'; ctx.fillStyle = '#f8fafc'; ctx.textAlign = 'center'; ctx.fillText(op, bx0 - 20, yy + 28); }
          for (let k = 0; k < 4; k++) {
            const x = bx0 + k * 48 + (k > 0 ? 18 : 0);
            ctx.fillStyle = 'rgba(253,224,71,0.14)'; ctx.fillRect(x, yy, 40, 42);
            ctx.strokeStyle = col; ctx.lineWidth = 2.2; ctx.strokeRect(x, yy, 40, 42);
            ctx.font = 'bold 22px monospace'; ctx.fillStyle = col; ctx.textAlign = 'center'; ctx.fillText(digs[k], x + 20, yy + 29);
          }
          ctx.font = 'bold 26px monospace'; ctx.fillStyle = '#ef4444'; ctx.fillText('.', bx0 + 48, yy + 34);
        }
        ctx.strokeStyle = '#e2e8f0'; ctx.lineWidth = 2.4; ctx.beginPath(); ctx.moveTo(bx0 - 30, by0 + 112); ctx.lineTo(bx0 + 214, by0 + 112); ctx.stroke();
        ctx.font = 'bold 26px monospace'; ctx.fillStyle = '#4ade80'; ctx.textAlign = 'center'; ctx.fillText('10 .  5   0   1', cx - 8, by0 + 146);
        ctx.font = 'bold 14px Kalam, cursive'; ctx.fillStyle = '#38bdf8'; ctx.fillText('Bonus Exact 10.500:  8.469 + 2.031 = 10.500!', cx, by0 + 210);
        ctx.fillStyle = '#94a3b8'; ctx.font = 'bold 12px Inter, sans-serif'; ctx.fillText('(Zero repeated digits inside any box!)', cx, by0 + 240);
        ctx.restore();
        break;
      }

      case 'q16_fraction_decimal_wheels_3d': {
        ctx.save();
        ctx.font = 'bold 14px Inter, sans-serif'; ctx.fillStyle = '#fbbf24'; ctx.textAlign = 'center';
        ctx.fillText('Q16. Six Equivalent Fraction-Decimal Wheels (p. 80)', cx, ry + 18);
        const pies = [['1/2 = 0.5',0.5,'#38bdf8'],['3/2 = 1.5',1.0,'#34d399'],['1/4 = 0.25',0.25,'#fbbf24'],['3/4 = 0.75',0.75,'#4ade80'],['1/5 = 0.2',0.2,'#f472b6'],['4/5 = 0.8',0.8,'#a855f7']];
        for (let i = 0; i < 6; i++) {
          const [lbl, frac, col] = pies[i], px = rx + 85 + (i % 3) * 165, py = ry + 110 + Math.floor(i / 3) * 165, r = 42;
          ctx.strokeStyle = 'rgba(148,163,184,0.28)'; ctx.lineWidth = 2; ctx.beginPath(); ctx.arc(px, py, r, 0, Math.PI * 2); ctx.stroke();
          ctx.fillStyle = col; ctx.beginPath(); ctx.moveTo(px, py); ctx.arc(px, py, r, -Math.PI / 2, -Math.PI / 2 + Math.PI * 2 * frac); ctx.closePath(); ctx.fill();
          ctx.font = 'bold 13px monospace'; ctx.fillStyle = col; ctx.textAlign = 'center'; ctx.fillText(lbl, px, py + r + 22);
        }
        ctx.font = 'bold 15px Kalam, cursive'; ctx.fillStyle = '#fde047';
        ctx.fillText('Chapter 3 Complete — 100% Textbook Mastered!', cx, ry + rh - 24);
        ctx.restore();
        break;
      }

      default: {
        ctx.font = 'bold 16px Inter, sans-serif'; ctx.fillStyle = '#ef4444'; ctx.textAlign = 'center';
        ctx.fillText('MISSING DIAG: ' + dt, cx, cy);
      }
    }
  }

  function wrapLines(ctx, text, maxW) {
    const out = [];
    for (const para of String(text || '').split('\n')) {
      const words = para.split(/\s+/);
      let line = '';
      for (const w of words) {
        const cand = line ? line + ' ' + w : w;
        if (ctx.measureText(cand).width <= maxW) line = cand;
        else { if (line) out.push(line); line = w; }
      }
      if (line) out.push(line);
    }
    return out;
  }

  function renderSlide(ctx, s, t) {
    ctx.save();
    ctx.fillStyle = '#000000';
    ctx.fillRect(0, 0, W, H);

    ctx.save();
    ctx.font = 'bold 54px Inter, system-ui, sans-serif';
    ctx.fillStyle = 'rgba(255, 255, 255, 0.04)';
    ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
    ctx.fillText('jhadekartik', W / 2, H / 2);
    ctx.restore();

    ctx.fillStyle = 'rgba(255, 255, 255, 0.03)';
    ctx.fillRect(0, 0, W, 46);
    ctx.strokeStyle = 'rgba(148, 163, 184, 0.18)'; ctx.lineWidth = 1;
    ctx.beginPath(); ctx.moveTo(0, 46); ctx.lineTo(W, 46); ctx.stroke();

    ctx.font = 'bold 12px Inter, system-ui, sans-serif';
    ctx.fillStyle = '#94a3b8'; ctx.textAlign = 'left'; ctx.textBaseline = 'middle';
    ctx.fillText(`CLASS 7 MATHS • CH 3 (${PART_LABEL}): A PEEK BEYOND THE POINT`, 26, 23);

    const mc = MODE_COLORS[s.mode] || MODE_COLORS.CONCEPT;
    ctx.font = 'bold 11.5px Inter, system-ui, sans-serif';
    const modeW = ctx.measureText(s.mode).width + 20, pillX = W - 24 - modeW;
    ctx.fillStyle = mc.bg; rRect(ctx, pillX, 11, modeW, 24, 12); ctx.fill();
    ctx.fillStyle = mc.fg; ctx.textAlign = 'center'; ctx.fillText(s.mode, pillX + modeW / 2, 23.5);
    if (s.badge) {
      ctx.font = 'bold 11.5px Inter, system-ui, sans-serif'; ctx.fillStyle = '#cbd5e1'; ctx.textAlign = 'right';
      ctx.fillText(s.badge, pillX - 14, 23.5);
    }

    const hookEnd = s.hookEnd || 0, hasHook = hookEnd > 0.05;
    let sideFrac = 1.0;
    if (hasHook) sideFrac = easeOut(clamp((t - (hookEnd - 0.15)) / 0.65, 0, 1));

    const rx = lerp(90, 742, sideFrac), ry = 62, rw = lerp(1100, 514, sideFrac), rh = lerp(622, 636, sideFrac);
    renderDiagram(ctx, s, rx, ry, rw, rh, t, hookEnd);

    const leftAlpha = hasHook ? clamp((sideFrac - 0.30) / 0.70, 0, 1) : 1.0;
    if (leftAlpha > 0.02) {
      ctx.save(); ctx.globalAlpha = leftAlpha;
      ctx.strokeStyle = 'rgba(148, 163, 184, 0.28)'; ctx.lineWidth = 1.4; ctx.setLineDash([6, 6]);
      ctx.beginPath(); ctx.moveTo(724, 58); ctx.lineTo(724, H - 14); ctx.stroke(); ctx.setLineDash([]);

      const leftX = 28, leftMaxW = 676;
      ctx.font = 'bold 21px Kalam, cursive, sans-serif';
      const titleLines = wrapLines(ctx, s.title, leftMaxW);
      let yCur = 64;
      ctx.fillStyle = '#fbbf24'; ctx.textAlign = 'left'; ctx.textBaseline = 'top';
      for (const tl of titleLines) { ctx.fillText(tl, leftX, yCur); yCur += 26; }
      if (s.q) {
        ctx.font = '15.5px Kalam, cursive, sans-serif';
        const qLines = wrapLines(ctx, 'Q: ' + s.q, leftMaxW);
        ctx.fillStyle = '#94a3b8';
        for (const ql of qLines) { ctx.fillText(ql, leftX, yCur); yCur += 20; }
      }
      yCur += 4;
      ctx.strokeStyle = 'rgba(148, 163, 184, 0.22)'; ctx.lineWidth = 1;
      ctx.beginPath(); ctx.moveTo(leftX, yCur); ctx.lineTo(leftX + leftMaxW, yCur); ctx.stroke();
      yCur += 10;

      const rows = s.rows || [];
      let chosenSZ = 15, chosenGap = 10, layout = [];
      for (const sz of [20, 19, 18, 17, 16, 15]) {
        for (const gap of (sz <= 16 ? [10, 6] : [11])) {
          const lh = sz + 5, tmp = []; let yy = yCur;
          for (const r of rows) {
            ctx.font = 'bold 11px Inter, system-ui, sans-serif';
            const tagW = Math.max(78, Math.ceil(ctx.measureText(r.tag).width + 14));
            ctx.font = `${sz}px Kalam, cursive, sans-serif`;
            const lines = wrapLines(ctx, r.txt, leftMaxW - tagW - 8);
            tmp.push({ tagW, lines, y: yy });
            yy += Math.max(lh, lines.length * lh) + gap;
          }
          chosenSZ = sz; chosenGap = gap; layout = tmp;
          if (yy - gap <= 702) break;
        }
        const last = layout[layout.length - 1];
        if ((last ? last.y + last.lines.length * (chosenSZ + 5) : yCur) <= 702) break;
      }

      const lh = chosenSZ + 5;
      for (let i = 0; i < rows.length; i++) {
        const r = rows[i], lo = layout[i];
        if (!lo) continue;
        const rDur = Math.max(0.45, (r.t1 - r.t0) * 0.92);
        const p = clamp((t - r.t0) / rDur, 0, 1);
        if (p <= 0.005) continue;

        let tagCol = '#38bdf8', txtCol = '#f8fafc';
        if (r.type === 'formula') { tagCol = '#fbbf24'; txtCol = '#fde047'; }
        else if (r.type === 'ans') { tagCol = '#34d399'; txtCol = '#4ade80'; }
        else if (r.type === 'warn') { tagCol = '#fb7185'; txtCol = '#fda4af'; }

        ctx.save(); ctx.globalAlpha = leftAlpha * clamp(p * 5, 0, 1);
        ctx.font = 'bold 11px Inter, system-ui, sans-serif'; ctx.fillStyle = tagCol; ctx.textAlign = 'left'; ctx.textBaseline = 'top';
        ctx.fillText(r.tag, leftX, lo.y + 4);

        ctx.font = `${chosenSZ}px Kalam, cursive, sans-serif`; ctx.fillStyle = txtCol;
        const totalChars = lo.lines.reduce((acc, s0) => acc + s0.length, 0);
        const targetChars = Math.max(1, Math.round(totalChars * p));
        let drawn = 0, penX = leftX + lo.tagW + 8, penY = lo.y + chosenSZ * 0.55;

        for (let li = 0; li < lo.lines.length; li++) {
          const lineStr = lo.lines[li], ly = lo.y + li * lh, rem = targetChars - drawn;
          if (rem <= 0) break;
          const sub = rem >= lineStr.length ? lineStr : lineStr.slice(0, rem);
          ctx.fillText(sub, leftX + lo.tagW + 8, ly);
          penX = leftX + lo.tagW + 8 + ctx.measureText(sub).width;
          penY = ly + chosenSZ * 0.55;
          drawn += lineStr.length;
        }
        if (p > 0.02 && p < 0.995) {
          ctx.fillStyle = 'rgba(251, 191, 36, 0.32)'; ctx.beginPath(); ctx.arc(penX + 2, penY, 5.5, 0, Math.PI * 2); ctx.fill();
          ctx.fillStyle = '#fbbf24'; ctx.beginPath(); ctx.arc(penX + 2, penY, 2.2, 0, Math.PI * 2); ctx.fill();
        }
        ctx.restore();
      }
      ctx.restore();
    }

    ctx.save();
    ctx.font = 'bold 13px Inter, system-ui, sans-serif';
    ctx.fillStyle = 'rgba(255, 255, 255, 0.20)';
    ctx.textAlign = 'right'; ctx.textBaseline = 'bottom';
    ctx.fillText('jhadekartik', W - 14, H - 8);
    ctx.restore();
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
