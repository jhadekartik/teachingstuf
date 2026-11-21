"""
Class 7 Maths (Ganita Prakash) - Chapter 4: Expressions Using Letter-Numbers
Canvas2D Chalkboard + Realistic 3D Visual Engine Generator (story.js)

Features:
- Realistic 3D Visuals matching user feedback:
  * Hyper-realistic wooden matchsticks with glossy red sulfur heads & charred gradient (Fig 4.2 & Q12)
  * 3D Number blocks with specular bevels & dynamic curved swapping arrows (83+28-13+32)
  * 3D Mechanical gear machines with dual intake funnels, rotating cogs & output drawers (Formula Detective)
  * 3D Embroidered saree border rosettes/mandalas in periodic cycle A, B, C
  * 3D Twisted hemp rope with live shears cut animation (r + 2 pieces)
  * 3D Hooded traffic signal with glowing optical lenses for 4-beat cycle
  * 3D Isometric step cubes in expanding X-formation (4n + 1 squares, 16n + 4 vertices)
  * 3D Endless 4-column coordinate grid visualizer
- Zero card boxes around steps, formulas, or blackboard explanations (#000000 pure chalkboard)
- 69/69 unique story-matched diagrams (Strictly ZERO generic template bars!)
- Full-screen-to-side hook animation (`fullToSide`)
- Dynamic tagW label spacing, Kalam live voice-synced handwriting (dur = (t1-t0)*0.92), pen pointer dot (r=2.2)
"""

import os
import json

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
    arrowHead(ctx, x2, y2, ang, headSz || 10, col);
    ctx.restore();
  }

  function drawCurvedArrow(ctx, x1, y1, x2, y2, bendH, col, lw) {
    ctx.save();
    ctx.strokeStyle = col;
    ctx.lineWidth = lw || 2.5;
    ctx.beginPath();
    ctx.moveTo(x1, y1);
    const mx = (x1 + x2) / 2;
    const my = Math.min(y1, y2) - bendH;
    ctx.quadraticCurveTo(mx, my, x2, y2);
    ctx.stroke();
    const ang = Math.atan2(y2 - my, x2 - mx);
    arrowHead(ctx, x2, y2, ang, 11, col);
    ctx.restore();
  }

  // -------------------------------------------------------------
  // 3D GRAPHICS PRIMITIVES
  // -------------------------------------------------------------
  function draw3DSphere(ctx, cx, cy, r, col1, col2, glowCol) {
    ctx.save();
    if (glowCol) {
      ctx.shadowColor = glowCol;
      ctx.shadowBlur = r * 0.6;
    }
    const g = ctx.createRadialGradient(cx - r*0.35, cy - r*0.35, r*0.08, cx, cy, r);
    g.addColorStop(0, '#ffffff');
    g.addColorStop(0.2, col1);
    g.addColorStop(0.85, col2);
    g.addColorStop(1, '#050b14');
    ctx.fillStyle = g;
    ctx.beginPath();
    ctx.arc(cx, cy, r, 0, Math.PI * 2);
    ctx.fill();
    ctx.restore();
  }

  function draw3DBox(ctx, x, y, w, h, d, topCol, frontCol, sideCol) {
    ctx.save();
    // Front face
    ctx.fillStyle = frontCol;
    ctx.fillRect(x, y, w, h);

    // Top face
    ctx.fillStyle = topCol;
    ctx.beginPath();
    ctx.moveTo(x, y);
    ctx.lineTo(x + d*0.7, y - d*0.5);
    ctx.lineTo(x + w + d*0.7, y - d*0.5);
    ctx.lineTo(x + w, y);
    ctx.closePath();
    ctx.fill();

    // Side face
    ctx.fillStyle = sideCol;
    ctx.beginPath();
    ctx.moveTo(x + w, y);
    ctx.lineTo(x + w + d*0.7, y - d*0.5);
    ctx.lineTo(x + w + d*0.7, y + h - d*0.5);
    ctx.lineTo(x + w, y + h);
    ctx.closePath();
    ctx.fill();
    ctx.restore();
  }

  function draw3DCylinder(ctx, cx, cy, rx, ry, h, bodyGrad1, bodyGrad2, topCol) {
    ctx.save();
    // Body
    const g = ctx.createLinearGradient(cx - rx, cy, cx + rx, cy);
    g.addColorStop(0, bodyGrad1);
    g.addColorStop(0.5, bodyGrad2);
    g.addColorStop(1, bodyGrad1);
    ctx.fillStyle = g;
    ctx.beginPath();
    ctx.moveTo(cx - rx, cy);
    ctx.lineTo(cx - rx, cy + h);
    ctx.ellipse(cx, cy + h, rx, ry, 0, Math.PI, 0, true);
    ctx.lineTo(cx + rx, cy);
    ctx.closePath();
    ctx.fill();

    // Top ellipse
    ctx.fillStyle = topCol;
    ctx.beginPath();
    ctx.ellipse(cx, cy, rx, ry, 0, 0, Math.PI * 2);
    ctx.fill();
    ctx.restore();
  }

  // -------------------------------------------------------------
  // USER-REQUESTED HYPER-REALISTIC HARDWARE COMPONENTS
  // -------------------------------------------------------------
  function drawRealisticMatchstick(ctx, x1, y1, len, angleDeg, hasSulfur, isBurned, p) {
    ctx.save();
    ctx.translate(x1, y1);
    ctx.rotate((angleDeg * Math.PI) / 180);

    const stickW = 9;
    const stickLen = len;

    // Pine wood shaft with realistic grain & highlight
    const shaftGrad = ctx.createLinearGradient(0, -stickW/2, 0, stickW/2);
    shaftGrad.addColorStop(0, '#fef08a'); // wood top highlight
    shaftGrad.addColorStop(0.4, '#fde047');
    shaftGrad.addColorStop(0.7, '#ca8a04'); // wood core
    shaftGrad.addColorStop(1, '#854d0e'); // underside shadow
    ctx.fillStyle = shaftGrad;
    rRect(ctx, 0, -stickW/2, stickLen, stickW, 2);
    ctx.fill();

    // Wood grain lines
    ctx.strokeStyle = 'rgba(161, 98, 7, 0.45)';
    ctx.lineWidth = 0.8;
    ctx.beginPath();
    ctx.moveTo(12, -stickW*0.2);
    ctx.lineTo(stickLen - 10, -stickW*0.2);
    ctx.moveTo(18, stickW*0.25);
    ctx.lineTo(stickLen - 5, stickW*0.25);
    ctx.stroke();

    // Charred gradient near head
    const charGrad = ctx.createLinearGradient(0, 0, 24, 0);
    charGrad.addColorStop(0, 'rgba(30, 20, 10, 0.85)');
    charGrad.addColorStop(0.5, 'rgba(120, 53, 15, 0.4)');
    charGrad.addColorStop(1, 'rgba(0,0,0,0)');
    ctx.fillStyle = charGrad;
    rRect(ctx, 0, -stickW/2, 24, stickW, 2);
    ctx.fill();

    // 3D Rounded Sulfur Head
    if (hasSulfur !== false) {
      const headR = 7.5;
      const headX = 2;
      const headY = 0;

      // Glow behind head
      ctx.shadowColor = '#ef4444';
      ctx.shadowBlur = 10;

      const sulfurGrad = ctx.createRadialGradient(headX - 2.5, headY - 2.5, 1, headX, headY, headR * 1.3);
      sulfurGrad.addColorStop(0, '#fca5a5'); // specular highlight
      sulfurGrad.addColorStop(0.25, '#dc2626'); // vibrant sulfur red
      sulfurGrad.addColorStop(0.8, '#991b1b'); // deep shadow
      sulfurGrad.addColorStop(1, '#450a0a'); // charred edge
      ctx.fillStyle = sulfurGrad;
      ctx.beginPath();
      ctx.ellipse(headX, headY, headR * 1.35, headR, 0, 0, Math.PI * 2);
      ctx.fill();

      // Bright specular sheen dot
      ctx.shadowBlur = 0;
      ctx.fillStyle = 'rgba(255, 255, 255, 0.8)';
      ctx.beginPath();
      ctx.ellipse(headX - 3, headY - 2.5, 2.5, 1.5, -0.3, 0, Math.PI * 2);
      ctx.fill();
    }
    ctx.restore();
  }

  function draw3DNumberBlock(ctx, x, y, w, h, text, colTheme, isSwapped, p) {
    ctx.save();
    const shadowD = 8;
    // Drop shadow
    ctx.fillStyle = 'rgba(0, 0, 0, 0.55)';
    rRect(ctx, x + 3, y + shadowD, w, h, 8);
    ctx.fill();

    // 3D Bevel base
    ctx.fillStyle = colTheme.dark || '#0369a1';
    rRect(ctx, x, y + 4, w, h, 8);
    ctx.fill();

    // Face gradient
    const g = ctx.createLinearGradient(x, y, x, y + h);
    g.addColorStop(0, colTheme.light || '#7dd3fc');
    g.addColorStop(0.12, colTheme.mid || '#38bdf8');
    g.addColorStop(0.9, colTheme.base || '#0284c7');
    g.addColorStop(1, colTheme.dark || '#0369a1');
    ctx.fillStyle = g;
    rRect(ctx, x, y, w, h, 8);
    ctx.fill();

    // Specular inner border
    ctx.strokeStyle = 'rgba(255, 255, 255, 0.5)';
    ctx.lineWidth = 1.5;
    rRect(ctx, x + 1, y + 1, w - 2, h - 2, 7);
    ctx.stroke();

    // Number text
    ctx.fillStyle = '#ffffff';
    ctx.font = 'bold 24px Kalam, sans-serif';
    ctx.textAlign = 'center';
    ctx.textBaseline = 'middle';
    ctx.fillText(text, x + w / 2, y + h / 2 + 1);

    if (isSwapped) {
      // Golden halo
      ctx.strokeStyle = '#fbbf24';
      ctx.lineWidth = 2.5;
      rRect(ctx, x - 3, y - 3, w + 6, h + 6, 10);
      ctx.stroke();
    }
    ctx.restore();
  }

  function draw3DGear(ctx, cx, cy, r, teeth, color, ang) {
    ctx.save();
    ctx.translate(cx, cy);
    ctx.rotate(ang);

    ctx.fillStyle = color;
    ctx.shadowColor = 'rgba(0,0,0,0.6)';
    ctx.shadowBlur = 8;

    ctx.beginPath();
    const toothH = r * 0.28;
    const n = teeth * 2;
    for (let i = 0; i < n; i++) {
      const a = (i * Math.PI) / teeth;
      const rad = i % 2 === 0 ? r + toothH : r;
      const gx = Math.cos(a) * rad;
      const gy = Math.sin(a) * rad;
      if (i === 0) ctx.moveTo(gx, gy);
      else ctx.lineTo(gx, gy);
    }
    ctx.closePath();
    ctx.fill();

    // Inner bevel ring
    ctx.fillStyle = '#0f172a';
    ctx.beginPath();
    ctx.arc(0, 0, r * 0.45, 0, Math.PI * 2);
    ctx.fill();

    // Center brass axle
    const axleGrad = ctx.createRadialGradient(-r*0.1, -r*0.1, 1, 0, 0, r * 0.25);
    axleGrad.addColorStop(0, '#fef08a');
    axleGrad.addColorStop(0.7, '#eab308');
    axleGrad.addColorStop(1, '#854d0e');
    ctx.fillStyle = axleGrad;
    ctx.beginPath();
    ctx.arc(0, 0, r * 0.25, 0, Math.PI * 2);
    ctx.fill();

    ctx.restore();
  }

  function draw3DGearMachine(ctx, cx, cy, w, h, inA, inB, outVal, ruleText, colorTheme, p) {
    ctx.save();
    // Machine casing
    const boxX = cx - w/2;
    const boxY = cy - h/2 + 20;

    // Metallic chassis
    const chassisGrad = ctx.createLinearGradient(boxX, boxY, boxX + w, boxY + h);
    chassisGrad.addColorStop(0, '#334155');
    chassisGrad.addColorStop(0.5, '#1e293b');
    chassisGrad.addColorStop(1, '#0f172a');
    ctx.fillStyle = chassisGrad;
    rRect(ctx, boxX, boxY, w, h, 14);
    ctx.fill();
    ctx.strokeStyle = colorTheme.border || '#38bdf8';
    ctx.lineWidth = 2.5;
    ctx.stroke();

    // Twin Intake Funnels (Left & Right)
    const funnelW = 45;
    const funnelH = 40;
    const fLeftX = cx - w*0.28;
    const fRightX = cx + w*0.28;
    const funY = boxY - funnelH + 6;

    // Left Funnel
    ctx.fillStyle = colorTheme.funnel || '#0284c7';
    ctx.beginPath();
    ctx.moveTo(fLeftX - funnelW/2, funY);
    ctx.lineTo(fLeftX + funnelW/2, funY);
    ctx.lineTo(fLeftX + funnelW*0.25, boxY + 8);
    ctx.lineTo(fLeftX - funnelW*0.25, boxY + 8);
    ctx.closePath();
    ctx.fill();
    // Label input A
    ctx.fillStyle = '#fde047';
    ctx.font = 'bold 20px Kalam';
    ctx.textAlign = 'center';
    ctx.fillText('a = ' + inA, fLeftX, funY - 8);

    // Right Funnel
    ctx.beginPath();
    ctx.moveTo(fRightX - funnelW/2, funY);
    ctx.lineTo(fRightX + funnelW/2, funY);
    ctx.lineTo(fRightX + funnelW*0.25, boxY + 8);
    ctx.lineTo(fRightX - funnelW*0.25, boxY + 8);
    ctx.closePath();
    ctx.fill();
    // Label input B
    ctx.fillText('b = ' + inB, fRightX, funY - 8);

    // Central Frosted Window with Rotating Gear
    const winR = 48;
    const winY = boxY + h*0.42;
    ctx.fillStyle = '#020617';
    ctx.beginPath();
    ctx.arc(cx, winY, winR, 0, Math.PI * 2);
    ctx.fill();
    ctx.strokeStyle = 'rgba(255,255,255,0.2)';
    ctx.lineWidth = 2;
    ctx.stroke();

    // Rotating 3D Gear inside
    draw3DGear(ctx, cx, winY, winR * 0.72, 8, colorTheme.gear || '#10b981', (p || 0) * 4);

    // Output Receiver Tray below
    const trayW = w * 0.75;
    const trayH = 42;
    const trayX = cx - trayW/2;
    const trayY = boxY + h + 8;
    ctx.fillStyle = '#1e1b4b';
    rRect(ctx, trayX, trayY, trayW, trayH, 8);
    ctx.fill();
    ctx.strokeStyle = '#a855f7';
    ctx.lineWidth = 2;
    ctx.stroke();

    // LED Glow readout
    ctx.fillStyle = '#4ade80';
    ctx.font = 'bold 22px Kalam';
    ctx.fillText('Output = ' + outVal, cx, trayY + trayH/2 + 2);

    // Rule header on chassis
    if (ruleText) {
      ctx.fillStyle = '#fbbf24';
      ctx.font = 'bold 18px Inter';
      ctx.fillText(ruleText, cx, boxY + 22);
    }
    ctx.restore();
  }

  function draw3DFlowerMandala(ctx, cx, cy, r, petalCount, colorTheme, label, p) {
    ctx.save();
    ctx.translate(cx, cy);

    // Outer gold ring
    ctx.strokeStyle = '#f59e0b';
    ctx.lineWidth = 2;
    ctx.beginPath();
    ctx.arc(0, 0, r, 0, Math.PI * 2);
    ctx.stroke();

    // Symmetrical Petals
    const n = petalCount || 6;
    for (let i = 0; i < n; i++) {
      ctx.save();
      ctx.rotate((i * 2 * Math.PI) / n);

      // Petal body
      const petalGrad = ctx.createRadialGradient(0, -r*0.5, 2, 0, -r*0.5, r*0.48);
      petalGrad.addColorStop(0, colorTheme.light || '#fed7aa');
      petalGrad.addColorStop(0.5, colorTheme.mid || '#f97316');
      petalGrad.addColorStop(1, colorTheme.dark || '#c2410c');
      ctx.fillStyle = petalGrad;

      ctx.beginPath();
      ctx.moveTo(0, 0);
      ctx.bezierCurveTo(-r*0.28, -r*0.35, -r*0.35, -r*0.75, 0, -r*0.95);
      ctx.bezierCurveTo(r*0.35, -r*0.75, r*0.28, -r*0.35, 0, 0);
      ctx.fill();

      // Gold filament edge
      ctx.strokeStyle = 'rgba(254, 240, 138, 0.65)';
      ctx.lineWidth = 1.2;
      ctx.stroke();

      ctx.restore();
    }

    // Center rosette core
    draw3DSphere(ctx, 0, 0, r * 0.28, '#ef4444', '#7f1d1d', '#f87171');

    // Label badge underneath
    if (label) {
      ctx.fillStyle = '#ffffff';
      ctx.font = 'bold 18px Kalam';
      ctx.textAlign = 'center';
      ctx.fillText(label, 0, r + 24);
    }
    ctx.restore();
  }

  function draw3DRopeCut(ctx, cx, cy, w, h, folds, cutProgress, p) {
    ctx.save();
    // 3D Twisted hemp rope loop folded back and forth
    const numStrands = folds + 1;
    const strandSpacing = w / (numStrands + 1);

    ctx.lineWidth = 14;
    ctx.lineCap = 'round';
    ctx.lineJoin = 'round';

    // Outer rope shadow
    ctx.strokeStyle = 'rgba(0, 0, 0, 0.6)';
    ctx.beginPath();
    for (let i = 0; i < numStrands; i++) {
      const sx = cx - w/2 + (i + 1) * strandSpacing;
      ctx.moveTo(sx + 3, cy - h/2 + 5);
      ctx.lineTo(sx + 3, cy + h/2 + 5);
    }
    ctx.stroke();

    // Rope fiber strands with realistic hemp gradient
    const ropeGrad = ctx.createLinearGradient(cx - w/2, 0, cx + w/2, 0);
    ropeGrad.addColorStop(0, '#fef08a');
    ropeGrad.addColorStop(0.3, '#d97706');
    ropeGrad.addColorStop(0.7, '#b45309');
    ropeGrad.addColorStop(1, '#78350f');
    ctx.strokeStyle = ropeGrad;

    ctx.beginPath();
    for (let i = 0; i < numStrands; i++) {
      const sx = cx - w/2 + (i + 1) * strandSpacing;
      // Connect loops at top and bottom alternately
      if (i === 0) {
        ctx.moveTo(sx, cy - h/2);
        ctx.lineTo(sx, cy + h/2);
      } else {
        const prevX = cx - w/2 + i * strandSpacing;
        if (i % 2 === 1) {
          // bottom loop
          ctx.moveTo(prevX, cy + h/2);
          ctx.bezierCurveTo(prevX, cy + h/2 + 35, sx, cy + h/2 + 35, sx, cy + h/2);
          ctx.lineTo(sx, cy - h/2);
        } else {
          // top loop
          ctx.moveTo(prevX, cy - h/2);
          ctx.bezierCurveTo(prevX, cy - h/2 - 35, sx, cy - h/2 - 35, sx, cy - h/2);
          ctx.lineTo(sx, cy + h/2);
        }
      }
    }
    ctx.stroke();

    // Animated Scissors & Cutting Plane across middle
    const cutY = cy;
    ctx.save();
    ctx.strokeStyle = '#ef4444';
    ctx.lineWidth = 2.5;
    ctx.setLineDash([8, 6]);
    ctx.beginPath();
    ctx.moveTo(cx - w/2 - 20, cutY);
    ctx.lineTo(cx + w/2 + 20, cutY);
    ctx.stroke();
    ctx.restore();

    // Shears / Scissors at left edge
    ctx.fillStyle = '#94a3b8';
    ctx.font = 'bold 22px Kalam';
    ctx.textAlign = 'right';
    ctx.fillText('✂ Cut Line', cx - w/2 - 28, cutY + 6);

    // Callout badge: r folds -> r + 2 pieces
    ctx.fillStyle = '#4ade80';
    ctx.font = 'bold 20px Kalam';
    ctx.textAlign = 'center';
    ctx.fillText(folds + ' Folds -> ' + (folds + 2) + ' Pieces!', cx, cy + h/2 + 55);

    ctx.restore();
  }

  function draw3DTrafficSignal(ctx, cx, cy, w, h, activeIndex, p) {
    ctx.save();
    const boxX = cx - w/2;
    const boxY = cy - h/2;

    // Matte black hooded signal housing
    const bodyGrad = ctx.createLinearGradient(boxX, boxY, boxX + w, boxY);
    bodyGrad.addColorStop(0, '#1e293b');
    bodyGrad.addColorStop(0.5, '#0f172a');
    bodyGrad.addColorStop(1, '#020617');
    ctx.fillStyle = bodyGrad;
    rRect(ctx, boxX, boxY, w, h, 16);
    ctx.fill();
    ctx.strokeStyle = '#475569';
    ctx.lineWidth = 2;
    ctx.stroke();

    // 3 Lenses: 0: Red, 1: Yellow, 2: Green
    const colors = [
      { name: 'Red', colOn: '#ef4444', colOff: '#450a0a', glow: '#f87171' },
      { name: 'Yellow', colOn: '#eab308', colOff: '#422006', glow: '#fde047' },
      { name: 'Green', colOn: '#22c55e', colOff: '#052e16', glow: '#4ade80' }
    ];

    const lensR = 26;
    const spacing = (h - 20) / 3;

    colors.forEach((c, idx) => {
      const ly = boxY + 15 + spacing * idx + spacing/2;

      // Metal hood over lens
      ctx.fillStyle = '#334155';
      ctx.beginPath();
      ctx.arc(cx, ly, lensR + 5, Math.PI, 0, false);
      ctx.fill();

      // Lens body
      const isActive = idx === activeIndex;
      if (isActive) {
        ctx.shadowColor = c.glow;
        ctx.shadowBlur = 24;
      } else {
        ctx.shadowBlur = 0;
      }

      const lg = ctx.createRadialGradient(cx - 6, ly - 6, 2, cx, ly, lensR);
      lg.addColorStop(0, isActive ? '#ffffff' : '#334155');
      lg.addColorStop(0.4, isActive ? c.colOn : c.colOff);
      lg.addColorStop(1, '#000000');
      ctx.fillStyle = lg;
      ctx.beginPath();
      ctx.arc(cx, ly, lensR, 0, Math.PI * 2);
      ctx.fill();

      // Lens Fresnel rings
      ctx.shadowBlur = 0;
      ctx.strokeStyle = 'rgba(255,255,255,0.2)';
      ctx.lineWidth = 1;
      ctx.beginPath();
      ctx.arc(cx, ly, lensR * 0.6, 0, Math.PI * 2);
      ctx.stroke();

      // Label next to lens
      ctx.fillStyle = isActive ? '#fbbf24' : '#64748b';
      ctx.font = (isActive ? 'bold ' : '') + '18px Kalam';
      ctx.textAlign = 'left';
      ctx.fillText(c.name + (isActive ? ' (ACTIVE)' : ''), cx + w/2 + 18, ly + 6);
    });

    ctx.restore();
  }

  function draw3DStepSquares(ctx, cx, cy, stepNum, p) {
    ctx.save();
    // Expanding X-pattern of isometric cubes
    const boxSize = 22;
    const centerCount = 1;
    const armCount = stepNum;

    // Draw central cube
    draw3DBox(ctx, cx - boxSize/2, cy - boxSize/2, boxSize, boxSize, 10, '#fde047', '#eab308', '#ca8a04');

    // Draw 4 arms diagonally
    const offsets = [
      { dx: -1, dy: -1 },
      { dx: 1, dy: -1 },
      { dx: -1, dy: 1 },
      { dx: 1, dy: 1 }
    ];

    offsets.forEach(off => {
      for (let s = 1; s <= armCount; s++) {
        const bx = cx - boxSize/2 + off.dx * s * (boxSize + 8);
        const by = cy - boxSize/2 + off.dy * s * (boxSize + 8);
        draw3DBox(ctx, bx, by, boxSize, boxSize, 10, '#fde047', '#eab308', '#ca8a04');

        // Corner vertices points
        ctx.fillStyle = '#38bdf8';
        ctx.beginPath();
        ctx.arc(bx, by, 3, 0, Math.PI * 2);
        ctx.arc(bx + boxSize, by, 3, 0, Math.PI * 2);
        ctx.arc(bx, by + boxSize, 3, 0, Math.PI * 2);
        ctx.arc(bx + boxSize, by + boxSize, 3, 0, Math.PI * 2);
        ctx.fill();
      }
    });

    // Formula label
    const totalSq = 4 * stepNum + 1;
    const totalVer = 16 * stepNum + 4;
    ctx.fillStyle = '#38bdf8';
    ctx.font = 'bold 20px Kalam';
    ctx.textAlign = 'center';
    ctx.fillText('Step ' + stepNum + ': ' + totalSq + ' Squares | ' + totalVer + ' Vertices', cx, cy + (armCount + 1.2) * (boxSize + 8));

    ctx.restore();
  }

  // -------------------------------------------------------------
  // MASTER DIAGRAM DISPATCHER (69 STRICTLY UNIQUE DIAGRAMS)
  // -------------------------------------------------------------
  function drawDiagram(ctx, diag, t, p, isHook, hookProgress) {
    if (!ctx) return;
    const type = diag ? diag.type : '';

    // Right-panel diagram viewport
    let vx = 742, vy = 60, vw = 514, vh = 636;

    if (isHook) {
      // Full screen centered transition
      const s = lerp(1.3, 1.0, hookProgress);
      vx = lerp(200, 742, hookProgress);
      vy = lerp(80, 60, hookProgress);
      vw = lerp(880, 514, hookProgress);
      vh = lerp(580, 636, hookProgress);
    }

    ctx.save();
    ctx.translate(vx, vy);

    const cx = vw / 2;
    const cy = vh / 2;

    switch (type) {
      // ---------------------------------------------------------
      // PART 1 (Slides 1 to 10)
      // ---------------------------------------------------------
      case 'ch4_p1_s1_variable_scale':
        // 3D Variable balance
        draw3DCylinder(ctx, cx, cy + 120, 36, 12, 16, '#334155', '#475569', '#64748b');
        ctx.strokeStyle = '#94a3b8';
        ctx.lineWidth = 6;
        ctx.beginPath();
        ctx.moveTo(cx - 160, cy + 20);
        ctx.lineTo(cx + 160, cy + 20);
        ctx.stroke();
        // Left pan: known weight 15 kg
        draw3DBox(ctx, cx - 180, cy + 22, 50, 45, 15, '#38bdf8', '#0284c7', '#0369a1');
        ctx.fillStyle = '#ffffff';
        ctx.font = 'bold 18px Kalam';
        ctx.textAlign = 'center';
        ctx.fillText('15 kg', cx - 155, cy + 50);
        // Right pan: mystery letter-number 'n'
        draw3DBox(ctx, cx + 130, cy + 16, 50, 50, 15, '#fde047', '#eab308', '#a16207');
        ctx.fillStyle = '#000000';
        ctx.font = 'bold 24px Kalam';
        ctx.fillText('n', cx + 155, cy + 48);
        ctx.fillStyle = '#38bdf8';
        ctx.font = 'bold 18px Kalam';
        ctx.fillText('Variable Balance: Known vs Unknown Weight', cx, cy + 180);
        break;

      case 'ch4_p1_s2_age_timeline':
        // Sibling growth timeline
        ctx.strokeStyle = '#38bdf8';
        ctx.lineWidth = 4;
        ctx.beginPath();
        ctx.moveTo(cx - 180, cy);
        ctx.lineTo(cx + 180, cy);
        ctx.stroke();
        for (let i = 0; i <= 5; i++) {
          const tx = cx - 150 + i * 60;
          ctx.beginPath();
          ctx.moveTo(tx, cy - 8);
          ctx.lineTo(tx, cy + 8);
          ctx.strokeStyle = '#94a3b8';
          ctx.lineWidth = 3;
          ctx.stroke();
        }
        // Shabnam position
        draw3DSphere(ctx, cx - 60, cy, 18, '#38bdf8', '#0284c7', 'rgba(56,189,248,0.4)');
        ctx.fillStyle = '#38bdf8';
        ctx.font = 'bold 16px Kalam';
        ctx.textAlign = 'center';
        ctx.fillText("Shabnam (x)", cx - 60, cy - 28);
        // Aftab position (x + 3)
        draw3DSphere(ctx, cx + 120, cy, 18, '#fde047', '#eab308', 'rgba(253,224,71,0.4)');
        ctx.fillStyle = '#fde047';
        ctx.fillText("Aftab (x + 3)", cx + 120, cy - 28);
        // Curved offset arrow
        drawCurvedArrow(ctx, cx - 40, cy + 15, cx + 100, cy + 15, -35, '#34d399', 3);
        ctx.fillStyle = '#34d399';
        ctx.fillText('+3 Years Gap (Invariant)', cx + 30, cy + 70);
        break;

      case 'ch4_p1_s3_matchstick_L':
        // Selection Fig 4.2 matchstick L's
        ctx.fillStyle = '#38bdf8';
        ctx.font = 'bold 18px Kalam';
        ctx.textAlign = 'center';
        ctx.fillText("Selection Fig 4.2: Matchstick 'L' Pattern", cx, cy - 130);
        const lSp = 90;
        for (let i = 0; i < 3; i++) {
          const lx = cx - 120 + i * lSp;
          drawRealisticMatchstick(ctx, lx, cy - 60, 80, 90, true, false, p);
          drawRealisticMatchstick(ctx, lx, cy + 20, 80, 0, true, false, p);
          ctx.fillStyle = '#94a3b8';
          ctx.font = 'bold 16px Kalam';
          ctx.fillText("L " + (i+1), lx + 40, cy + 50);
        }
        ctx.fillStyle = '#4ade80';
        ctx.font = 'bold 20px Kalam';
        ctx.fillText("Formula: Total Sticks = 2n", cx, cy + 120);
        break;

      case 'ch4_p1_s4_sweet_stall':
        // Sweet stall laddu bowls
        draw3DCylinder(ctx, cx - 110, cy, 65, 25, 45, '#b45309', '#d97706', '#f59e0b');
        for (let b = 0; b < 6; b++) {
          const bx = cx - 135 + (b % 3) * 25;
          const by = cy - 15 + Math.floor(b / 3) * 18;
          draw3DSphere(ctx, bx, by, 10, '#fef08a', '#eab308', 'rgba(234,179,8,0.3)');
        }
        ctx.fillStyle = '#ffffff';
        ctx.font = 'bold 16px Kalam';
        ctx.textAlign = 'center';
        ctx.fillText("Coconut (x)", cx - 110, cy + 75);

        draw3DCylinder(ctx, cx + 110, cy, 65, 25, 45, '#78350f', '#92400e', '#b45309');
        for (let b = 0; b < 6; b++) {
          const bx = cx + 85 + (b % 3) * 25;
          const by = cy - 15 + Math.floor(b / 3) * 18;
          draw3DSphere(ctx, bx, by, 10, '#fed7aa', '#f97316', 'rgba(249,115,22,0.3)');
        }
        ctx.fillStyle = '#ffffff';
        ctx.fillText("Jaggery (y)", cx + 110, cy + 75);

        ctx.fillStyle = '#38bdf8';
        ctx.font = 'bold 20px Kalam';
        ctx.fillText("Total Sweets = x + y", cx, cy + 130);
        break;

      case 'ch4_p1_s5_regular_polygons':
        // 3D Polygons
        ctx.fillStyle = '#38bdf8';
        ctx.font = 'bold 18px Kalam';
        ctx.textAlign = 'center';
        ctx.fillText("Regular Polygons Perimeter", cx, cy - 120);
        // Triangle 3s
        ctx.strokeStyle = '#38bdf8';
        ctx.lineWidth = 4;
        ctx.beginPath();
        ctx.moveTo(cx - 150, cy + 30);
        ctx.lineTo(cx - 100, cy - 50);
        ctx.lineTo(cx - 50, cy + 30);
        ctx.closePath();
        ctx.stroke();
        ctx.fillStyle = '#38bdf8';
        ctx.font = 'bold 16px Kalam';
        ctx.fillText("3s", cx - 100, cy + 60);

        // Square 4s
        draw3DBox(ctx, cx - 35, cy - 40, 70, 70, 15, '#10b981', '#059669', '#047857');
        ctx.fillStyle = '#10b981';
        ctx.fillText("4s", cx, cy + 60);

        // Regular Pentagon 5s
        ctx.strokeStyle = '#fde047';
        ctx.lineWidth = 4;
        ctx.beginPath();
        for (let a = 0; a < 5; a++) {
          const ang = -Math.PI/2 + a * (2*Math.PI/5);
          const px = cx + 110 + 40 * Math.cos(ang);
          const py = cy - 5 + 40 * Math.sin(ang);
          if (a === 0) ctx.moveTo(px, py); else ctx.lineTo(px, py);
        }
        ctx.closePath();
        ctx.stroke();
        ctx.fillStyle = '#fde047';
        ctx.fillText("5s", cx + 110, cy + 60);

        ctx.fillStyle = '#fbbf24';
        ctx.font = 'bold 20px Kalam';
        ctx.fillText("General: Perimeter = n * s", cx, cy + 120);
        break;

      case 'ch4_p1_s6_equal_side_shapes':
        // Equilateral, pentagon, hexagon
        ctx.fillStyle = '#38bdf8';
        ctx.font = 'bold 18px Kalam';
        ctx.textAlign = 'center';
        ctx.fillText("Equilateral Triangle (3s) & Regular Hexagon (6s)", cx, cy - 110);
        // Equilateral
        ctx.strokeStyle = '#06b6d4';
        ctx.lineWidth = 4;
        ctx.beginPath();
        ctx.moveTo(cx - 110, cy + 35);
        ctx.lineTo(cx - 60, cy - 45);
        ctx.lineTo(cx - 10, cy + 35);
        ctx.closePath();
        ctx.stroke();
        ctx.fillStyle = '#06b6d4';
        ctx.font = 'bold 16px Kalam';
        ctx.fillText("P = 3s", cx - 60, cy + 65);

        // Hexagon
        ctx.strokeStyle = '#a855f7';
        ctx.lineWidth = 4;
        ctx.beginPath();
        for (let a = 0; a < 6; a++) {
          const ang = a * (Math.PI/3);
          const px = cx + 90 + 45 * Math.cos(ang);
          const py = cy - 5 + 45 * Math.sin(ang);
          if (a === 0) ctx.moveTo(px, py); else ctx.lineTo(px, py);
        }
        ctx.closePath();
        ctx.stroke();
        ctx.fillStyle = '#a855f7';
        ctx.fillText("P = 6s", cx + 90, cy + 65);

        ctx.fillStyle = '#4ade80';
        ctx.font = 'bold 20px Kalam';
        ctx.fillText("Formula verified for all equal-sided polygons", cx, cy + 120);
        break;

      case 'ch4_p1_s7_pipe_and_cash':
        // 3D pipe & cash
        draw3DCylinder(ctx, cx, cy - 50, 150, 20, 30, '#0284c7', '#0369a1', '#38bdf8');
        ctx.fillStyle = '#ffffff';
        ctx.font = 'bold 16px Kalam';
        ctx.textAlign = 'center';
        ctx.fillText("Cut 5m piece", cx - 50, cy - 35);
        ctx.fillText("Remaining: L - 5", cx + 60, cy - 35);

        // 3D Cash notes
        draw3DBox(ctx, cx - 110, cy + 25, 90, 45, 8, '#10b981', '#059669', '#047857');
        ctx.fillStyle = '#ffffff';
        ctx.fillText("Wallet ₹ m", cx - 65, cy + 50);

        draw3DBox(ctx, cx + 20, cy + 25, 90, 45, 8, '#f59e0b', '#d97706', '#b45309');
        ctx.fillStyle = '#ffffff';
        ctx.fillText("Paid ₹ 50", cx + 65, cy + 50);

        ctx.fillStyle = '#4ade80';
        ctx.font = 'bold 20px Kalam';
        ctx.fillText("Balance = m - 50", cx, cy + 120);
        break;

      case 'ch4_p1_s8_flour_mill':
        // Flour mill hopper & sack
        ctx.fillStyle = '#64748b';
        ctx.beginPath();
        ctx.moveTo(cx - 90, cy - 80);
        ctx.lineTo(cx + 10, cy - 80);
        ctx.lineTo(cx - 20, cy - 20);
        ctx.lineTo(cx - 60, cy - 20);
        ctx.closePath();
        ctx.fill();
        ctx.fillStyle = '#f8fafc';
        ctx.font = 'bold 16px Kalam';
        ctx.textAlign = 'center';
        ctx.fillText("Hopper", cx - 40, cy - 55);

        // Sack
        draw3DBox(ctx, cx + 40, cy - 30, 80, 80, 20, '#d97706', '#b45309', '#92400e');
        ctx.fillStyle = '#ffffff';
        ctx.fillText("Flour Sack", cx + 80, cy + 15);
        ctx.fillText("Total = k kg", cx + 80, cy + 35);

        ctx.fillStyle = '#38bdf8';
        ctx.font = 'bold 20px Kalam';
        ctx.fillText("Daily Turnaround = k - 12 kg", cx, cy + 110);
        break;

      case 'ch4_p1_s9_translation_flow':
        // Translating flow
        draw3DBox(ctx, cx - 160, cy - 40, 110, 80, 12, '#0284c7', '#0369a1', '#075985');
        ctx.fillStyle = '#ffffff';
        ctx.font = 'bold 16px Kalam';
        ctx.textAlign = 'center';
        ctx.fillText("Word Story", cx - 105, cy - 5);
        ctx.fillText('"3 more than x"', cx - 105, cy + 20);

        drawArrow(ctx, cx - 40, cy, cx + 40, cy, '#fbbf24', 4, 10);

        draw3DBox(ctx, cx + 50, cy - 40, 110, 80, 12, '#10b981', '#059669', '#047857');
        ctx.fillStyle = '#ffffff';
        ctx.fillText("Expression", cx + 105, cy - 5);
        ctx.fillText("x + 3", cx + 105, cy + 20);

        ctx.fillStyle = '#4ade80';
        ctx.font = 'bold 20px Kalam';
        ctx.fillText("Algebraic Modeling Bridge", cx, cy + 115);
        break;

      case 'ch4_p1_s10_calendar_grid':
        // 2x3 calendar grid
        ctx.fillStyle = '#38bdf8';
        ctx.font = 'bold 18px Kalam';
        ctx.textAlign = 'center';
        ctx.fillText("2x3 Calendar Grid around 'x'", cx, cy - 110);
        const calData = [
          ['x - 8', 'x - 7', 'x - 6'],
          ['x - 1', 'x', 'x + 1']
        ];
        for (let r = 0; r < 2; r++) {
          for (let c = 0; c < 3; c++) {
            const isCenter = (r === 1 && c === 1);
            const theme = isCenter ? { base: '#d97706' } : { base: '#0284c7' };
            draw3DNumberBlock(ctx, cx - 110 + c*75, cy - 45 + r*60, 68, 52, calData[r][c], theme, false, p);
          }
        }
        ctx.fillStyle = '#4ade80';
        ctx.font = 'bold 20px Kalam';
        ctx.fillText("Row step: +/-1  |  Column step: +/-7", cx, cy + 110);
        break;

      // ---------------------------------------------------------
      // PART 2 (Slides 1 to 9)
      // ---------------------------------------------------------
      case 'ch4_p2_s1_bodmas_hierarchy':
        // BODMAS hierarchy
        ctx.fillStyle = '#38bdf8';
        ctx.font = 'bold 18px Kalam';
        ctx.textAlign = 'center';
        ctx.fillText("BODMAS Operational Hierarchy", cx, cy - 110);
        // Tier 1: Brackets
        draw3DBox(ctx, cx - 70, cy - 70, 140, 32, 8, '#ec4899', '#db2777', '#be185d');
        ctx.fillStyle = '#ffffff';
        ctx.font = 'bold 15px Kalam';
        ctx.fillText("1. Brackets ( )", cx, cy - 50);

        // Tier 2: Multiply & Divide
        draw3DBox(ctx, cx - 100, cy - 25, 200, 32, 8, '#f59e0b', '#d97706', '#b45309');
        ctx.fillStyle = '#ffffff';
        ctx.fillText("2. Multiplication & Division", cx, cy - 5);

        // Tier 3: Add & Subtract
        draw3DBox(ctx, cx - 130, cy + 20, 260, 32, 8, '#10b981', '#059669', '#047857');
        ctx.fillStyle = '#ffffff';
        ctx.fillText("3. Addition & Subtraction", cx, cy + 40);

        ctx.fillStyle = '#fbbf24';
        ctx.font = 'bold 20px Kalam';
        ctx.fillText("Convention prevents all ambiguity", cx, cy + 105);
        break;

      case 'ch4_p2_s2_box_swapping_3d':
        // Selection Image 1: 3D box swapping
        ctx.fillStyle = '#38bdf8';
        ctx.font = 'bold 18px Kalam';
        ctx.textAlign = 'center';
        ctx.fillText("Selection Fig 1: 3D Arithmetic Box Swapping", cx, cy - 125);
        // Original row: 83, 28, -13, 32
        const bX = [cx - 130, cx - 50, cx + 30, cx + 110];
        const bVals = ['83', '28', '-13', '32'];
        for (let i = 0; i < 4; i++) {
          draw3DNumberBlock(ctx, bX[i], cy - 70, 60, 48, bVals[i], { base: '#0284c7' }, false, p);
        }
        // Swapping curved arrows
        drawCurvedArrow(ctx, bX[0] + 30, cy - 15, bX[2] + 30, cy - 15, 30, '#fde047', 3);
        drawCurvedArrow(ctx, bX[1] + 30, cy - 15, bX[3] + 30, cy - 15, 30, '#38bdf8', 3);

        // Grouped blocks: 70 + 60 = 130
        draw3DNumberBlock(ctx, cx - 90, cy + 30, 80, 52, '70', { base: '#10b981' }, false, p);
        ctx.fillStyle = '#ffffff';
        ctx.font = 'bold 22px Kalam';
        ctx.fillText("+", cx, cy + 60);
        draw3DNumberBlock(ctx, cx + 10, cy + 30, 80, 52, '60', { base: '#10b981' }, false, p);

        ctx.fillStyle = '#4ade80';
        ctx.font = 'bold 22px Kalam';
        ctx.fillText("= 130 (Friendly Number Pairing)", cx, cy + 125);
        break;

      case 'ch4_p2_s3_left_right_stepper':
        // Sequential stepper
        ctx.fillStyle = '#38bdf8';
        ctx.font = 'bold 18px Kalam';
        ctx.textAlign = 'center';
        ctx.fillText("Left-to-Right Evaluation Track", cx, cy - 110);
        const steps = ['15 - 3', '+ 8', '- 4', '= 16'];
        for (let i = 0; i < 4; i++) {
          const sx = cx - 135 + i * 90;
          draw3DBox(ctx, sx - 35, cy - 30, 70, 50, 10, '#0284c7', '#0369a1', '#075985');
          ctx.fillStyle = '#ffffff';
          ctx.font = 'bold 16px Kalam';
          ctx.fillText(steps[i], sx, cy);
          if (i < 3) {
            drawArrow(ctx, sx + 38, cy - 5, sx + 52, cy - 5, '#fbbf24', 2, 6);
          }
        }
        ctx.fillStyle = '#4ade80';
        ctx.font = 'bold 20px Kalam';
        ctx.fillText("Equal precedence evaluated strictly left to right", cx, cy + 100);
        break;

      case 'ch4_p2_s4_dual_bracket_track':
        // Selection Image 1: Dual bracket tracks
        ctx.fillStyle = '#38bdf8';
        ctx.font = 'bold 18px Kalam';
        ctx.textAlign = 'center';
        ctx.fillText("Selection Fig 1: Dual Methods for 68 - (18 + 13)", cx, cy - 120);

        // Track A (Solve bracket first)
        draw3DBox(ctx, cx - 165, cy - 50, 140, 50, 10, '#0284c7', '#0369a1', '#075985');
        ctx.fillStyle = '#ffffff';
        ctx.font = 'bold 15px Kalam';
        ctx.fillText("Method A: Solve ( )", cx - 95, cy - 30);
        ctx.fillText("68 - 31 = 37", cx - 95, cy - 10);

        // Track B (Distribute minus sign)
        draw3DBox(ctx, cx + 25, cy - 50, 140, 50, 10, '#10b981', '#059669', '#047857');
        ctx.fillStyle = '#ffffff';
        ctx.fillText("Method B: Remove ( )", cx + 95, cy - 30);
        ctx.fillText("68 - 18 - 13 = 37", cx + 95, cy - 10);

        ctx.fillStyle = '#fbbf24';
        ctx.font = 'bold 20px Kalam';
        ctx.fillText("Both paths produce identical exact result = 37", cx, cy + 90);
        break;

      case 'ch4_p2_s5_bracket_multiplier':
        // Bracket multiplier
        ctx.fillStyle = '#38bdf8';
        ctx.font = 'bold 18px Kalam';
        ctx.textAlign = 'center';
        ctx.fillText("Multiplication Precedence & Brackets", cx, cy - 100);
        // Expression: 4 * (n + 2)
        draw3DNumberBlock(ctx, cx - 120, cy - 35, 60, 50, '4', { base: '#d97706' }, false, p);
        ctx.fillStyle = '#ffffff';
        ctx.font = 'bold 22px Kalam';
        ctx.fillText("x", cx - 45, cy - 5);
        draw3DNumberBlock(ctx, cx - 25, cy - 35, 140, 50, '(n + 2)', { base: '#0284c7' }, false, p);

        drawArrow(ctx, cx, cy + 25, cx, cy + 60, '#34d399', 3, 8);
        ctx.fillStyle = '#4ade80';
        ctx.font = 'bold 22px Kalam';
        ctx.fillText("= 4n + 8 (Multiplier reaches all terms)", cx, cy + 95);
        break;

      case 'ch4_p2_s6_multiplication_omission':
        // Omitting multiplication symbol
        ctx.fillStyle = '#38bdf8';
        ctx.font = 'bold 18px Kalam';
        ctx.textAlign = 'center';
        ctx.fillText("Shortening 4 * n into 4n", cx, cy - 100);
        draw3DBox(ctx, cx - 140, cy - 35, 110, 55, 10, '#dc2626', '#b91c1c', '#991b1b');
        ctx.fillStyle = '#ffffff';
        ctx.font = 'bold 18px Kalam';
        ctx.fillText("4 x n (clutters)", cx - 85, cy);

        drawArrow(ctx, cx - 20, cy - 5, cx + 30, cy - 5, '#fbbf24', 3, 8);

        draw3DBox(ctx, cx + 40, cy - 35, 110, 55, 10, '#10b981', '#059669', '#047857');
        ctx.fillStyle = '#ffffff';
        ctx.fillText("4n (Clean Standard)", cx + 95, cy);

        ctx.fillStyle = '#4ade80';
        ctx.font = 'bold 20px Kalam';
        ctx.fillText("Number always written BEFORE letter", cx, cy + 95);
        break;

      case 'ch4_p2_s7_variable_plug_in':
        // Variable plug in
        ctx.fillStyle = '#38bdf8';
        ctx.font = 'bold 18px Kalam';
        ctx.textAlign = 'center';
        ctx.fillText("Plugging Values into 7k and 5m + 3", cx, cy - 100);
        // Plug into 7k
        draw3DBox(ctx, cx - 140, cy - 40, 120, 60, 10, '#0284c7', '#0369a1', '#075985');
        ctx.fillStyle = '#ffffff';
        ctx.font = 'bold 16px Kalam';
        ctx.fillText("k = 4 in 7k", cx - 80, cy - 15);
        ctx.fillText("7 * 4 = 28", cx - 80, cy + 10);

        // Plug into 5m + 3
        draw3DBox(ctx, cx + 20, cy - 40, 120, 60, 10, '#d97706', '#b45309', '#92400e');
        ctx.fillStyle = '#ffffff';
        ctx.fillText("m = 3 in 5m + 3", cx + 80, cy - 15);
        ctx.fillText("5(3) + 3 = 18", cx + 80, cy + 10);

        ctx.fillStyle = '#4ade80';
        ctx.font = 'bold 20px Kalam';
        ctx.fillText("Exact arithmetic value calculated cleanly", cx, cy + 95);
        break;

      case 'ch4_p2_s8_mistake_mender_1':
        // Mending traps: 10 - a vs 10a
        ctx.fillStyle = '#38bdf8';
        ctx.font = 'bold 18px Kalam';
        ctx.textAlign = 'center';
        ctx.fillText("Mending Traps: 10 - a and 3d", cx, cy - 110);

        // Left pedestal: Red trap
        draw3DBox(ctx, cx - 150, cy - 45, 130, 75, 12, '#991b1b', '#7f1d1d', '#450a0a');
        ctx.fillStyle = '#fca5a5';
        ctx.font = 'bold 16px Kalam';
        ctx.fillText("TRAP: 10 - a = 10a ❌", cx - 85, cy - 15);
        ctx.fillStyle = '#ffffff';
        ctx.fillText("Subtraction is NOT", cx - 85, cy + 8);
        ctx.fillText("multiplication!", cx - 85, cy + 25);

        // Right pedestal: Green correct
        draw3DBox(ctx, cx + 20, cy - 45, 130, 75, 12, '#065f46', '#047857', '#064e3b');
        ctx.fillStyle = '#86efac';
        ctx.fillText("CORRECT: 10 - a ✅", cx + 85, cy - 15);
        ctx.fillStyle = '#ffffff';
        ctx.fillText("Keep operations", cx + 85, cy + 8);
        ctx.fillText("intact!", cx + 85, cy + 25);

        ctx.fillStyle = '#fbbf24';
        ctx.font = 'bold 20px Kalam';
        ctx.fillText("Never fuse numbers & letters unless multiplied!", cx, cy + 100);
        break;

      case 'ch4_p2_s9_distributive_trap_fix':
        // Distributive trap fix
        ctx.fillStyle = '#38bdf8';
        ctx.font = 'bold 18px Kalam';
        ctx.textAlign = 'center';
        ctx.fillText("Distributive Trap: 3(m + 1)", cx, cy - 110);
        // Multiplier 3 branching
        draw3DNumberBlock(ctx, cx - 35, cy - 70, 70, 48, '3', { base: '#d97706' }, false, p);
        drawCurvedArrow(ctx, cx - 20, cy - 20, cx - 90, cy + 25, 25, '#fbbf24', 3);
        drawCurvedArrow(ctx, cx + 20, cy - 20, cx + 90, cy + 25, 25, '#fbbf24', 3);

        // Result boxes
        draw3DBox(ctx, cx - 130, cy + 30, 80, 50, 10, '#0284c7', '#0369a1', '#075985');
        ctx.fillStyle = '#ffffff';
        ctx.font = 'bold 18px Kalam';
        ctx.fillText("3 * m = 3m", cx - 90, cy + 58);

        draw3DBox(ctx, cx + 50, cy + 30, 80, 50, 10, '#10b981', '#059669', '#047857');
        ctx.fillStyle = '#ffffff';
        ctx.fillText("3 * 1 = 3", cx + 90, cy + 58);

        ctx.fillStyle = '#4ade80';
        ctx.font = 'bold 22px Kalam';
        ctx.fillText("3(m + 1) = 3m + 3 (NOT 3m + 1!)", cx, cy + 125);
        break;

      // ---------------------------------------------------------
      // PART 3 (Slides 1 to 11)
      // ---------------------------------------------------------
      case 'ch4_p3_s1_rectangle_perimeter':
        // 3D Extruded rectangle perimeter
        draw3DBox(ctx, cx - 140, cy - 60, 240, 120, 20, '#0284c7', '#0369a1', '#075985');
        ctx.fillStyle = '#ffffff';
        ctx.font = 'bold 18px Kalam';
        ctx.textAlign = 'center';
        ctx.fillText('Length l', cx - 20, cy - 75);
        ctx.fillText('Length l', cx - 20, cy + 85);
        ctx.fillText('Breadth b', cx - 175, cy);
        ctx.fillText('Breadth b', cx + 135, cy);
        ctx.fillStyle = '#fbbf24';
        ctx.font = 'bold 22px Kalam';
        ctx.fillText('Perimeter = l + b + l + b = 2l + 2b = 2(l + b)', cx, cy + 145);
        break;

      case 'ch4_p3_s2_stationery_inventory':
        // Stationery inventory
        ctx.fillStyle = '#38bdf8';
        ctx.font = 'bold 18px Kalam';
        ctx.textAlign = 'center';
        ctx.fillText('Stationery Sales: Gathering Pencils (c) & Erasers (d)', cx, cy - 90);
        ctx.fillText('Day 1: 5c + 3d  |  Day 2: 6c + 4d  |  Day 3: 7c + 4d', cx, cy - 30);
        ctx.fillText('Pencils = (5 + 6 + 7)c = 18c', cx, cy + 30);
        ctx.fillText('Erasers = (3 + 4 + 4)d = 11d', cx, cy + 60);
        ctx.fillStyle = '#4ade80';
        ctx.font = 'bold 22px Kalam';
        ctx.fillText('Total Three-Day Sales = 18c + 11d', cx, cy + 110);
        break;

      case 'ch4_p3_s3_area_strip_model':
        // Area strip model: 4v + 3v = 7v
        ctx.fillStyle = '#0284c7';
        ctx.fillRect(cx - 150, cy - 40, 100, 80);
        ctx.fillStyle = '#10b981';
        ctx.fillRect(cx - 50, cy - 40, 75, 80);
        ctx.fillStyle = '#ffffff';
        ctx.font = 'bold 18px Kalam';
        ctx.textAlign = 'center';
        ctx.fillText('4v (width 4)', cx - 100, cy + 5);
        ctx.fillText('3v (width 3)', cx - 12, cy + 5);
        ctx.fillText('Height v', cx - 180, cy + 5);
        ctx.fillStyle = '#fbbf24';
        ctx.font = 'bold 22px Kalam';
        ctx.fillText('Combined Strip = (4 + 3)v = 7v', cx, cy + 90);
        break;

      case 'ch4_p3_s4_sorting_bins':
        // Sorting bins
        draw3DBox(ctx, cx - 160, cy - 40, 130, 90, 12, '#0284c7', '#0369a1', '#075985');
        ctx.fillStyle = '#ffffff';
        ctx.font = 'bold 18px Kalam';
        ctx.textAlign = 'center';
        ctx.fillText('LIKE TERMS:', cx - 95, cy - 10);
        ctx.fillText('5x, -2x, 8x', cx - 95, cy + 18);
        ctx.fillText('Can combine!', cx - 95, cy + 38);

        draw3DBox(ctx, cx + 30, cy - 40, 130, 90, 12, '#dc2626', '#991b1b', '#7f1d1d');
        ctx.fillStyle = '#ffffff';
        ctx.fillText('UNLIKE TERMS:', cx + 95, cy - 10);
        ctx.fillText('4x, 4y, 2x^2', cx + 95, cy + 18);
        ctx.fillText('Cannot combine!', cx + 95, cy + 38);
        break;

      case 'ch4_p3_s5_rental_furniture':
        // 3D Dining Chair & Dining Table
        ctx.fillStyle = '#38bdf8';
        ctx.font = 'bold 18px Kalam';
        ctx.textAlign = 'center';
        ctx.fillText("Chair (x ₹) & Table (y ₹) Rental Difference", cx, cy - 115);
        // 3D Chair
        draw3DBox(ctx, cx - 140, cy - 20, 60, 50, 15, '#b45309', '#92400e', '#78350f');
        ctx.strokeStyle = '#d97706';
        ctx.lineWidth = 4;
        ctx.beginPath();
        ctx.moveTo(cx - 135, cy - 65);
        ctx.lineTo(cx - 135, cy - 20);
        ctx.moveTo(cx - 85, cy - 65);
        ctx.lineTo(cx - 85, cy - 20);
        ctx.stroke();
        ctx.fillStyle = '#ffffff';
        ctx.font = 'bold 16px Kalam';
        ctx.fillText("Chair: x ₹", cx - 110, cy + 55);

        // 3D Table
        draw3DBox(ctx, cx + 30, cy - 35, 120, 65, 20, '#d97706', '#b45309', '#92400e');
        ctx.fillStyle = '#ffffff';
        ctx.fillText("Table: y ₹", cx + 90, cy + 55);

        ctx.fillStyle = '#4ade80';
        ctx.font = 'bold 20px Kalam';
        ctx.fillText("Difference = (40x + 75y) - (6x + 10y) = 34x + 65y ₹", cx, cy + 115);
        break;

      case 'ch4_p3_s6_quiz_scoreboard':
        // 3D Quiz Arena Scoreboard
        ctx.fillStyle = '#38bdf8';
        ctx.font = 'bold 18px Kalam';
        ctx.textAlign = 'center';
        ctx.fillText("3D Quiz Arena Scoreboard: Charu vs Krishita", cx, cy - 115);
        // Stadium board background
        draw3DBox(ctx, cx - 170, cy - 65, 340, 110, 15, '#1e293b', '#0f172a', '#020617');
        // Charu score bar
        ctx.fillStyle = '#38bdf8';
        ctx.fillRect(cx - 150, cy - 40, 180, 28);
        ctx.fillStyle = '#ffffff';
        ctx.font = 'bold 16px Kalam';
        ctx.fillText("Charu: 23p - 7q", cx - 60, cy - 20);

        // Krishita score bar
        ctx.fillStyle = '#a855f7';
        ctx.fillRect(cx - 150, cy + 5, 150, 28);
        ctx.fillStyle = '#ffffff';
        ctx.fillText("Krishita: 21p - 9q", cx - 65, cy + 25);

        ctx.fillStyle = '#fbbf24';
        ctx.font = 'bold 22px Kalam';
        ctx.fillText("Charu Leads by: 2p + 2q Points!", cx, cy + 110);
        break;

      case 'ch4_p3_s7_distributive_simplifier':
        // 3D Mechanical Sorter Chamber
        ctx.fillStyle = '#38bdf8';
        ctx.font = 'bold 18px Kalam';
        ctx.textAlign = 'center';
        ctx.fillText("Distributive Chamber: 4(x + y) - 3y", cx, cy - 110);
        // Chamber box
        draw3DBox(ctx, cx - 120, cy - 50, 240, 80, 15, '#0284c7', '#0369a1', '#075985');
        ctx.fillStyle = '#ffffff';
        ctx.font = 'bold 18px Kalam';
        ctx.fillText("Intake: 4(x + y)  -->  4x + 4y", cx, cy - 20);
        ctx.fillText("Combining: (4y - 3y) = +1y", cx, cy + 10);

        drawArrow(ctx, cx, cy + 40, cx, cy + 70, '#34d399', 3, 8);
        ctx.fillStyle = '#4ade80';
        ctx.font = 'bold 22px Kalam';
        ctx.fillText("Final Simplified Output = 4x + y", cx, cy + 105);
        break;

      case 'ch4_p3_s8_branching_machine_5u':
        // Selection Image 2: 5u vs 5 + u
        ctx.fillStyle = '#38bdf8';
        ctx.font = 'bold 20px Kalam';
        ctx.textAlign = 'center';
        ctx.fillText('Selection Fig 2: 5u vs 5 + u Branching Machine', cx, cy - 130);
        // Left Machine: 5u
        draw3DBox(ctx, cx - 170, cy - 30, 80, 60, 10, '#0284c7', '#0369a1', '#075985');
        ctx.fillStyle = '#ffffff';
        ctx.font = 'bold 24px Kalam';
        ctx.fillText('5u', cx - 130, cy + 5);
        // 4 branching arrows with outputs
        drawArrow(ctx, cx - 90, cy - 30, cx - 40, cy - 70, '#fbbf24', 2, 8);
        drawArrow(ctx, cx - 90, cy + 30, cx - 40, cy + 70, '#fbbf24', 2, 8);
        ctx.fillStyle = '#fbbf24';
        ctx.font = 'bold 16px Kalam';
        ctx.fillText('u=2 -> 10', cx - 10, cy - 75);
        ctx.fillText('u=5 -> 25', cx - 10, cy + 80);

        // Right Machine: 5 + u
        draw3DBox(ctx, cx + 50, cy - 30, 80, 60, 10, '#10b981', '#059669', '#047857');
        ctx.fillStyle = '#ffffff';
        ctx.font = 'bold 24px Kalam';
        ctx.fillText('5 + u', cx + 90, cy + 5);
        drawArrow(ctx, cx + 130, cy - 30, cx + 175, cy - 70, '#38bdf8', 2, 8);
        drawArrow(ctx, cx + 130, cy + 30, cx + 175, cy + 70, '#38bdf8', 2, 8);
        ctx.fillStyle = '#38bdf8';
        ctx.fillText('u=2 -> 7', cx + 195, cy - 75);
        ctx.fillText('u=5 -> 10', cx + 195, cy + 80);

        ctx.fillStyle = '#ef4444';
        ctx.font = 'bold 20px Kalam';
        ctx.fillText('Outputs diverge! 5u != 5 + u everywhere.', cx, cy + 135);
        break;

      case 'ch4_p3_s9_parentheses_flow_split':
        // Twin conduits: 10y - 3 vs 10(y - 3)
        ctx.fillStyle = '#38bdf8';
        ctx.font = 'bold 18px Kalam';
        ctx.textAlign = 'center';
        ctx.fillText("Twin Conduits: 10y - 3 vs 10(y - 3) for y = 5", cx, cy - 110);
        // Left conduit
        draw3DBox(ctx, cx - 150, cy - 40, 110, 70, 12, '#0284c7', '#0369a1', '#075985');
        ctx.fillStyle = '#ffffff';
        ctx.font = 'bold 16px Kalam';
        ctx.fillText("10y - 3", cx - 95, cy - 15);
        ctx.fillText("10(5) - 3 = 47", cx - 95, cy + 15);

        // Central inequality
        ctx.fillStyle = '#ef4444';
        ctx.font = 'bold 36px Kalam';
        ctx.fillText("!=", cx, cy);

        // Right conduit
        draw3DBox(ctx, cx + 40, cy - 40, 110, 70, 12, '#10b981', '#059669', '#047857');
        ctx.fillStyle = '#ffffff';
        ctx.font = 'bold 16px Kalam';
        ctx.fillText("10(y - 3)", cx + 95, cy - 15);
        ctx.fillText("10(2) = 20", cx + 95, cy + 15);

        ctx.fillStyle = '#fbbf24';
        ctx.font = 'bold 20px Kalam';
        ctx.fillText("Brackets completely alter operational sequence!", cx, cy + 95);
        break;

      case 'ch4_p3_s10_mosaic_grid_sum':
        // 3D Gemstone Mosaic Matrix
        ctx.fillStyle = '#38bdf8';
        ctx.font = 'bold 18px Kalam';
        ctx.textAlign = 'center';
        ctx.fillText("Gemstone Mosaic Matrix: r, s, and 3", cx, cy - 110);
        // 4 quadrants
        draw3DNumberBlock(ctx, cx - 90, cy - 60, 80, 50, 'r + r', { base: '#10b981' }, false, p);
        draw3DNumberBlock(ctx, cx + 10, cy - 60, 80, 50, 's + s', { base: '#06b6d4' }, false, p);
        draw3DNumberBlock(ctx, cx - 90, cy + 5, 80, 50, '4 * 3 = 12', { base: '#d97706' }, false, p);
        draw3DNumberBlock(ctx, cx + 10, cy + 5, 80, 50, '4 * 3 = 12', { base: '#d97706' }, false, p);

        ctx.fillStyle = '#4ade80';
        ctx.font = 'bold 22px Kalam';
        ctx.fillText("Total Sum = 2r + 2s + 24", cx, cy + 110);
        break;

      case 'ch4_p3_s11_master_recap_cube':
        // 3D Golden Recap Cube
        ctx.fillStyle = '#38bdf8';
        ctx.font = 'bold 18px Kalam';
        ctx.textAlign = 'center';
        ctx.fillText("The 3 Pillars of Algebraic Simplification", cx, cy - 120);
        draw3DBox(ctx, cx - 110, cy - 60, 220, 110, 25, '#d97706', '#b45309', '#92400e');
        ctx.fillStyle = '#ffffff';
        ctx.font = 'bold 16px Kalam';
        ctx.fillText("1. Combine Like Terms: ax + bx = (a+b)x", cx, cy - 30);
        ctx.fillText("2. Distribute Multiplication: a(b+c) = ab+ac", cx, cy);
        ctx.fillText("3. Sign Inversion: -(a + b) = -a - b", cx, cy + 30);

        ctx.fillStyle = '#4ade80';
        ctx.font = 'bold 20px Kalam';
        ctx.fillText("Standard simplification rules established", cx, cy + 115);
        break;

      // ---------------------------------------------------------
      // PART 4 (Slides 1 to 12)
      // ---------------------------------------------------------
      case 'ch4_p4_s1_grid_2x3_sum':
        ctx.fillStyle = '#38bdf8';
        ctx.font = 'bold 20px Kalam';
        ctx.textAlign = 'center';
        ctx.fillText('Visual Sum: 2x3 Grid [5y, -6, x ; x, 2, 5y]', cx, cy - 100);
        const g2Data = [['5y', '-6', 'x'], ['x', '2', '5y']];
        for (let r = 0; r < 2; r++) {
          for (let c = 0; c < 3; c++) {
            draw3DNumberBlock(ctx, cx - 110 + c*78, cy - 40 + r*65, 68, 55, g2Data[r][c], { base: '#0284c7' }, false, p);
          }
        }
        ctx.fillStyle = '#4ade80';
        ctx.font = 'bold 22px Kalam';
        ctx.fillText('Net Sum = (5+5)y + (1+1)x + (-6+2) = 10y + 2x - 4', cx, cy + 120);
        break;

      case 'ch4_p4_s2_cross_sum_diagram':
        ctx.fillStyle = '#38bdf8';
        ctx.font = 'bold 20px Kalam';
        ctx.textAlign = 'center';
        ctx.fillText('Cross-Shaped Visual Sum Diagram', cx, cy - 110);
        // 4 arms of cross
        draw3DNumberBlock(ctx, cx - 35, cy - 90, 70, 45, '2p', { base: '#0284c7' }, false, p);
        draw3DNumberBlock(ctx, cx - 35, cy + 45, 70, 45, '2p', { base: '#0284c7' }, false, p);
        draw3DNumberBlock(ctx, cx - 110, cy - 22, 70, 45, '3q', { base: '#10b981' }, false, p);
        draw3DNumberBlock(ctx, cx + 40, cy - 22, 70, 45, '-q', { base: '#10b981' }, false, p);
        // Center
        draw3DNumberBlock(ctx, cx - 35, cy - 22, 70, 45, '4p', { base: '#0284c7' }, false, p);

        ctx.fillStyle = '#4ade80';
        ctx.font = 'bold 22px Kalam';
        ctx.fillText('Net Sum: (2p+2p+4p) + (3q-q) = 8p + 2q', cx, cy + 120);
        break;

      case 'ch4_p4_s3_matrix_4x4_sum':
        // 4x4 matrix with -5g and 5k
        ctx.fillStyle = '#38bdf8';
        ctx.font = 'bold 18px Kalam';
        ctx.textAlign = 'center';
        ctx.fillText("4x4 Matrix: Four -5g and Twelve 5k", cx, cy - 115);
        for (let r = 0; r < 4; r++) {
          for (let c = 0; c < 4; c++) {
            const isG = (r === c);
            const bx = cx - 120 + c * 60;
            const by = cy - 60 + r * 35;
            ctx.fillStyle = isG ? '#ef4444' : '#f59e0b';
            ctx.fillRect(bx, by, 50, 28);
            ctx.fillStyle = '#ffffff';
            ctx.font = 'bold 14px Kalam';
            ctx.fillText(isG ? '-5g' : '5k', bx + 25, by + 18);
          }
        }
        ctx.fillStyle = '#4ade80';
        ctx.font = 'bold 20px Kalam';
        ctx.fillText("Net Sum = 4(-5g) + 12(5k) = -20g + 60k", cx, cy + 115);
        break;

      case 'ch4_p4_s4_single_variable_rail':
        // Single variable conveyor rail
        ctx.fillStyle = '#38bdf8';
        ctx.font = 'bold 18px Kalam';
        ctx.textAlign = 'center';
        ctx.fillText("Single-Variable Conveyor Rail", cx, cy - 100);
        const terms4 = ['2a', '+3a', '-4a'];
        for (let i = 0; i < 3; i++) {
          const rx = cx - 120 + i * 85;
          draw3DBox(ctx, rx, cy - 40, 65, 45, 8, '#0284c7', '#0369a1', '#075985');
          ctx.fillStyle = '#ffffff';
          ctx.font = 'bold 16px Kalam';
          ctx.fillText(terms4[i], rx + 32, cy - 12);
        }
        drawArrow(ctx, cx + 135, cy - 15, cx + 175, cy - 15, '#34d399', 3, 8);
        draw3DBox(ctx, cx + 185, cy - 40, 60, 45, 8, '#10b981', '#059669', '#047857');
        ctx.fillStyle = '#ffffff';
        ctx.fillText("1a = a", cx + 215, cy - 12);

        ctx.fillStyle = '#4ade80';
        ctx.font = 'bold 20px Kalam';
        ctx.fillText("(2 + 3 - 4)a = 1a = a", cx, cy + 85);
        break;

      case 'ch4_p4_s5_bracket_distributor':
        // Dual gear distributor: 3(2x + 1) + 4(x - 3)
        ctx.fillStyle = '#38bdf8';
        ctx.font = 'bold 18px Kalam';
        ctx.textAlign = 'center';
        ctx.fillText("Dual Bracket Distributor", cx, cy - 110);
        // Left expansion
        draw3DBox(ctx, cx - 160, cy - 45, 140, 60, 10, '#0284c7', '#0369a1', '#075985');
        ctx.fillStyle = '#ffffff';
        ctx.font = 'bold 16px Kalam';
        ctx.fillText("3(2x + 1)", cx - 90, cy - 20);
        ctx.fillText("= 6x + 3", cx - 90, cy + 5);

        // Right expansion
        draw3DBox(ctx, cx + 20, cy - 45, 140, 60, 10, '#d97706', '#b45309', '#92400e');
        ctx.fillStyle = '#ffffff';
        ctx.fillText("4(x - 3)", cx + 90, cy - 20);
        ctx.fillText("= 4x - 12", cx + 90, cy + 5);

        ctx.fillStyle = '#4ade80';
        ctx.font = 'bold 22px Kalam';
        ctx.fillText("Combined = (6x+4x) + (3-12) = 10x - 9", cx, cy + 95);
        break;

      case 'ch4_p4_s6_sign_inversion_gate':
        // Sign inversion gate: -(2a + 3b)
        ctx.fillStyle = '#38bdf8';
        ctx.font = 'bold 18px Kalam';
        ctx.textAlign = 'center';
        ctx.fillText("Prismatic Sign Inversion Gate", cx, cy - 110);
        // Inflow
        draw3DBox(ctx, cx - 160, cy - 35, 90, 50, 10, '#0284c7', '#0369a1', '#075985');
        ctx.fillStyle = '#ffffff';
        ctx.font = 'bold 16px Kalam';
        ctx.fillText("+2a, +3b", cx - 115, cy - 5);

        // Inversion Gate
        ctx.fillStyle = '#dc2626';
        ctx.beginPath();
        ctx.moveTo(cx - 30, cy - 55);
        ctx.lineTo(cx + 30, cy);
        ctx.lineTo(cx - 30, cy + 55);
        ctx.closePath();
        ctx.fill();
        ctx.fillStyle = '#ffffff';
        ctx.fillText("-1 *", cx - 10, cy + 5);

        // Outflow
        draw3DBox(ctx, cx + 60, cy - 35, 100, 50, 10, '#10b981', '#059669', '#047857');
        ctx.fillStyle = '#ffffff';
        ctx.fillText("-2a - 3b", cx + 110, cy - 5);

        ctx.fillStyle = '#fbbf24';
        ctx.font = 'bold 20px Kalam';
        ctx.fillText("Negative sign outside inverts EVERY term inside!", cx, cy + 95);
        break;

      case 'ch4_p4_s7_tri_bracket_solver':
        // Triple bracket solver
        ctx.fillStyle = '#38bdf8';
        ctx.font = 'bold 18px Kalam';
        ctx.textAlign = 'center';
        ctx.fillText("Triple-Bracket Multi-Term Solver", cx, cy - 105);
        const lines7 = [
          "5(x + 2) - 2(3x - 4)",
          "= 5x + 10 - 6x + 8",
          "= (5x - 6x) + (10 + 8)",
          "= -x + 18"
        ];
        for (let i = 0; i < 4; i++) {
          ctx.fillStyle = (i === 3) ? '#4ade80' : '#ffffff';
          ctx.font = (i === 3) ? 'bold 20px Kalam' : 'bold 16px Kalam';
          ctx.fillText(lines7[i], cx, cy - 50 + i * 32);
        }
        ctx.fillStyle = '#fbbf24';
        ctx.font = 'bold 18px Kalam';
        ctx.fillText("Careful: -2 * (-4) becomes +8!", cx, cy + 95);
        break;

      case 'ch4_p4_s8_mistake_audit_1':
        // Mistake audit: 2x + 3y != 5xy
        ctx.fillStyle = '#38bdf8';
        ctx.font = 'bold 18px Kalam';
        ctx.textAlign = 'center';
        ctx.fillText("Mistake Audit: Unlike Terms Combination", cx, cy - 110);
        // Trap
        draw3DBox(ctx, cx - 150, cy - 40, 130, 70, 10, '#991b1b', '#7f1d1d', '#450a0a');
        ctx.fillStyle = '#fca5a5';
        ctx.font = 'bold 16px Kalam';
        ctx.fillText("2x + 3y = 5xy ❌", cx - 85, cy - 10);
        ctx.fillStyle = '#ffffff';
        ctx.fillText("Cannot combine!", cx - 85, cy + 15);

        // Correct
        draw3DBox(ctx, cx + 20, cy - 40, 130, 70, 10, '#065f46', '#047857', '#064e3b');
        ctx.fillStyle = '#86efac';
        ctx.fillText("2x + 3y stays 2x + 3y ✅", cx + 85, cy - 10);
        ctx.fillStyle = '#ffffff';
        ctx.fillText("Already simplified!", cx + 85, cy + 15);

        ctx.fillStyle = '#fbbf24';
        ctx.font = 'bold 20px Kalam';
        ctx.fillText("Addition of unlike variables NEVER creates products!", cx, cy + 95);
        break;

      case 'ch4_p4_s9_distributive_trap_audit':
        // Distributive trap audit: 3(x + 4) != 3x + 4
        ctx.fillStyle = '#38bdf8';
        ctx.font = 'bold 18px Kalam';
        ctx.textAlign = 'center';
        ctx.fillText("Distributive Trap: Forgotten Constant Multiplier", cx, cy - 110);
        draw3DBox(ctx, cx - 150, cy - 40, 130, 70, 10, '#991b1b', '#7f1d1d', '#450a0a');
        ctx.fillStyle = '#fca5a5';
        ctx.font = 'bold 16px Kalam';
        ctx.fillText("3(x + 4) = 3x + 4 ❌", cx - 85, cy - 10);
        ctx.fillStyle = '#ffffff';
        ctx.fillText("Forgot 3 * 4!", cx - 85, cy + 15);

        draw3DBox(ctx, cx + 20, cy - 40, 130, 70, 10, '#065f46', '#047857', '#064e3b');
        ctx.fillStyle = '#86efac';
        ctx.fillText("3(x + 4) = 3x + 12 ✅", cx + 85, cy - 10);
        ctx.fillStyle = '#ffffff';
        ctx.fillText("Multiply both terms!", cx + 85, cy + 15);

        ctx.fillStyle = '#4ade80';
        ctx.font = 'bold 20px Kalam';
        ctx.fillText("The outside factor must multiply every internal term", cx, cy + 95);
        break;

      case 'ch4_p4_s10_exponent_vs_coefficient':
        // Exponent vs Coefficient: x + x = 2x vs x * x = x^2
        ctx.fillStyle = '#38bdf8';
        ctx.font = 'bold 18px Kalam';
        ctx.textAlign = 'center';
        ctx.fillText("Addition (Coefficient) vs Multiplication (Exponent)", cx, cy - 115);
        // Top: Two line rods x + x = 2x
        ctx.strokeStyle = '#38bdf8';
        ctx.lineWidth = 6;
        ctx.beginPath();
        ctx.moveTo(cx - 100, cy - 50);
        ctx.lineTo(cx, cy - 50);
        ctx.strokeStyle = '#fde047';
        ctx.moveTo(cx, cy - 50);
        ctx.lineTo(cx + 100, cy - 50);
        ctx.stroke();
        ctx.fillStyle = '#ffffff';
        ctx.font = 'bold 16px Kalam';
        ctx.fillText("x + x = 2x (Total Length)", cx, cy - 25);

        // Bottom: 2D area square x * x = x^2
        draw3DBox(ctx, cx - 40, cy + 5, 80, 50, 10, '#10b981', '#059669', '#047857');
        ctx.fillStyle = '#ffffff';
        ctx.fillText("x * x = x^2 (Area Tile)", cx, cy + 80);

        ctx.fillStyle = '#fbbf24';
        ctx.font = 'bold 20px Kalam';
        ctx.fillText("Adding counts copies (2x); Multiplying dimensions (x^2)", cx, cy + 120);
        break;

      case 'ch4_p4_s11_letter_term_theorem':
        // Theorem: Letter Count <= Term Count
        ctx.fillStyle = '#38bdf8';
        ctx.font = 'bold 18px Kalam';
        ctx.textAlign = 'center';
        ctx.fillText("Theorem: Distinct Letters <= Simplified Terms", cx, cy - 105);
        draw3DBox(ctx, cx - 140, cy - 40, 120, 65, 10, '#0284c7', '#0369a1', '#075985');
        ctx.fillStyle = '#ffffff';
        ctx.font = 'bold 16px Kalam';
        ctx.fillText("Letters: a, b, c", cx - 80, cy - 12);
        ctx.fillText("Count = 3", cx - 80, cy + 12);

        ctx.fillStyle = '#fbbf24';
        ctx.font = 'bold 28px Kalam';
        ctx.fillText("<=", cx, cy - 5);

        draw3DBox(ctx, cx + 20, cy - 40, 120, 65, 10, '#10b981', '#059669', '#047857');
        ctx.fillStyle = '#ffffff';
        ctx.font = 'bold 16px Kalam';
        ctx.fillText("Terms: 3a + 2b - c", cx + 80, cy - 12);
        ctx.fillText("Count = 3 terms", cx + 80, cy + 12);

        ctx.fillStyle = '#4ade80';
        ctx.font = 'bold 20px Kalam';
        ctx.fillText("Each distinct variable requires at least one surviving term", cx, cy + 95);
        break;

      case 'ch4_p4_s12_simplification_radar':
        // 5-Axis Radar Dial
        ctx.fillStyle = '#38bdf8';
        ctx.font = 'bold 18px Kalam';
        ctx.textAlign = 'center';
        ctx.fillText("Master 5-Rule Simplification Radar", cx, cy - 115);
        // Draw pentagon dial
        ctx.strokeStyle = '#38bdf8';
        ctx.lineWidth = 3;
        ctx.beginPath();
        const rR = 60;
        for (let a = 0; a < 5; a++) {
          const ang = -Math.PI/2 + a * (2*Math.PI/5);
          const px = cx + rR * Math.cos(ang);
          const py = cy - 5 + rR * Math.sin(ang);
          if (a === 0) ctx.moveTo(px, py); else ctx.lineTo(px, py);
        }
        ctx.closePath();
        ctx.stroke();

        ctx.fillStyle = '#ffffff';
        ctx.font = 'bold 14px Kalam';
        ctx.fillText("1. Like Terms", cx, cy - 75);
        ctx.fillText("2. Signs", cx + 75, cy - 25);
        ctx.fillText("3. Brackets", cx + 55, cy + 50);
        ctx.fillText("4. Order", cx - 55, cy + 50);
        ctx.fillText("5. Check", cx - 75, cy - 25);

        ctx.fillStyle = '#4ade80';
        ctx.font = 'bold 20px Kalam';
        ctx.fillText("All 5 Simplification Gates Mastered", cx, cy + 115);
        break;

      // ---------------------------------------------------------
      // PART 5 (Slides 1 to 11)
      // ---------------------------------------------------------
      case 'ch4_p5_s1_detective_lab_gear':
        // Detective magnifying glass over mystery machine
        ctx.fillStyle = '#38bdf8';
        ctx.font = 'bold 18px Kalam';
        ctx.textAlign = 'center';
        ctx.fillText("The Formula Detective: Cracking Unknown Machines", cx, cy - 120);
        // Mystery machine
        draw3DBox(ctx, cx - 75, cy - 35, 150, 80, 15, '#334155', '#1e293b', '#0f172a');
        ctx.fillStyle = '#fbbf24';
        ctx.font = 'bold 32px Kalam';
        ctx.fillText("? (a, b)", cx, cy + 15);

        // Magnifying glass lens
        ctx.strokeStyle = '#d97706';
        ctx.lineWidth = 6;
        ctx.beginPath();
        ctx.arc(cx - 30, cy - 10, 50, 0, 2*Math.PI);
        ctx.stroke();
        ctx.beginPath();
        ctx.moveTo(cx + 6, cy + 25);
        ctx.lineTo(cx + 50, cy + 70);
        ctx.strokeStyle = '#78350f';
        ctx.lineWidth = 10;
        ctx.stroke();

        ctx.fillStyle = '#4ade80';
        ctx.font = 'bold 20px Kalam';
        ctx.fillText("Observe test inputs & outputs to deduce the hidden rule", cx, cy + 115);
        break;

      case 'ch4_p5_s2_green_gear_y_machine':
        // Selection Image 3: 3D Y-machine with green gears
        ctx.fillStyle = '#38bdf8';
        ctx.font = 'bold 20px Kalam';
        ctx.textAlign = 'center';
        ctx.fillText('Selection Fig 3: Green Gear Y-Machine (2a - b)', cx, cy - 140);
        draw3DGearMachine(ctx, cx, cy - 10, 240, 180, '6', '4', '8', 'Green Machine: 2a - b', { border: '#10b981', funnel: '#059669', gear: '#10b981' }, p);
        ctx.fillStyle = '#fbbf24';
        ctx.font = 'bold 20px Kalam';
        ctx.fillText('Rule: 2(6) - 4 = 12 - 4 = 8! Verified.', cx, cy + 150);
        break;

      case 'ch4_p5_s3_cyan_purple_machines':
        // Cyan and Purple machines
        draw3DGearMachine(ctx, cx - 120, cy - 10, 190, 150, 'a', 'b', 'a+b-2', 'Cyan Gear: a + b - 2', { border: '#06b6d4', funnel: '#0891b2', gear: '#06b6d4' }, p);
        draw3DGearMachine(ctx, cx + 120, cy - 10, 190, 150, 'a', 'b', 'ab+1', 'Purple Gear: ab + 1', { border: '#a855f7', funnel: '#9333ea', gear: '#a855f7' }, p);
        break;

      case 'ch4_p5_s4_saree_mandalas_3d':
        // Selection Image 4: Saree border mandalas
        ctx.fillStyle = '#38bdf8';
        ctx.font = 'bold 20px Kalam';
        ctx.textAlign = 'center';
        ctx.fillText('Selection Fig 4: Saree Border Repeating Mandalas', cx, cy - 130);
        draw3DFlowerMandala(ctx, cx - 140, cy - 20, 48, 6, { light: '#fef08a', mid: '#eab308', dark: '#a16207' }, 'Design A (3n - 2)', p);
        draw3DFlowerMandala(ctx, cx, cy - 20, 48, 8, { light: '#fed7aa', mid: '#f97316', dark: '#c2410c' }, 'Design B (3n - 1)', p);
        draw3DFlowerMandala(ctx, cx + 140, cy - 20, 48, 6, { light: '#fbcfe8', mid: '#ec4899', dark: '#be185d' }, 'Design C (3n)', p);

        ctx.fillStyle = '#4ade80';
        ctx.font = 'bold 20px Kalam';
        ctx.fillText('Period = 3: Cycle A -> B -> C repeats indefinitely', cx, cy + 115);
        break;

      case 'ch4_p5_s5_modulo_wheel_3':
        // Modulo 3 compass wheel
        ctx.fillStyle = '#38bdf8';
        ctx.font = 'bold 18px Kalam';
        ctx.textAlign = 'center';
        ctx.fillText("3D Modulo-3 Wheel: Remainder 0, 1, 2", cx, cy - 120);
        // 3 sectors
        ctx.strokeStyle = '#fbbf24';
        ctx.lineWidth = 4;
        ctx.beginPath();
        ctx.arc(cx, cy - 15, 65, 0, 2*Math.PI);
        ctx.stroke();

        ctx.fillStyle = '#fef08a';
        ctx.font = 'bold 16px Kalam';
        ctx.fillText("Rem 1: A (148)", cx - 65, cy - 40);
        ctx.fillStyle = '#fed7aa';
        ctx.fillText("Rem 2: B (122)", cx + 65, cy - 40);
        ctx.fillStyle = '#fbcfe8';
        ctx.fillText("Rem 0: C (99)", cx, cy + 40);

        ctx.fillStyle = '#4ade80';
        ctx.font = 'bold 20px Kalam';
        ctx.fillText("99: C (3n) | 122: B (3n - 1) | 148: A (3n - 2)", cx, cy + 115);
        break;

      case 'ch4_p5_s6_calendar_2x2_square':
        // Real calendar 2x2 square
        ctx.fillStyle = '#38bdf8';
        ctx.font = 'bold 18px Kalam';
        ctx.textAlign = 'center';
        ctx.fillText("2x2 Calendar Square Diagonals", cx, cy - 110);
        const c2Data = [['12', '13'], ['19', '20']];
        for (let r = 0; r < 2; r++) {
          for (let c = 0; c < 2; c++) {
            draw3DNumberBlock(ctx, cx - 80 + c * 85, cy - 50 + r * 65, 75, 55, c2Data[r][c], { base: '#0284c7' }, false, p);
          }
        }
        ctx.fillStyle = '#fbbf24';
        ctx.font = 'bold 20px Kalam';
        ctx.fillText("Diagonal 1: 12 + 20 = 32", cx, cy + 105);
        ctx.fillText("Diagonal 2: 13 + 19 = 32 (Equal!)", cx, cy + 130);
        break;

      case 'ch4_p5_s7_algebraic_calendar_proof':
        // Calendar algebraic proofs [a, a+1 ; a+7, a+8]
        ctx.fillStyle = '#38bdf8';
        ctx.font = 'bold 18px Kalam';
        ctx.textAlign = 'center';
        ctx.fillText('General Proof: [a, a+1 ; a+7, a+8]', cx, cy - 110);
        draw3DNumberBlock(ctx, cx - 85, cy - 50, 80, 55, 'a', { base: '#0284c7' }, false, p);
        draw3DNumberBlock(ctx, cx + 5, cy - 50, 80, 55, 'a + 1', { base: '#0284c7' }, false, p);
        draw3DNumberBlock(ctx, cx - 85, cy + 15, 80, 55, 'a + 7', { base: '#0284c7' }, false, p);
        draw3DNumberBlock(ctx, cx + 5, cy + 15, 80, 55, 'a + 8', { base: '#0284c7' }, false, p);

        ctx.fillStyle = '#fbbf24';
        ctx.font = 'bold 20px Kalam';
        ctx.fillText('Diag 1: a + (a+8) = 2a + 8', cx, cy + 105);
        ctx.fillText('Diag 2: (a+1) + (a+7) = 2a + 8 (Proved for ALL dates!)', cx, cy + 130);
        break;

      case 'ch4_p5_s8_calendar_plus_cross':
        // Calendar plus-cross [x-7; x-1, x, x+1; x+7]
        ctx.fillStyle = '#38bdf8';
        ctx.font = 'bold 18px Kalam';
        ctx.textAlign = 'center';
        ctx.fillText("Plus-Shaped Cross: Sum = 5 * Center", cx, cy - 120);
        draw3DNumberBlock(ctx, cx - 35, cy - 85, 70, 45, 'x - 7', { base: '#0284c7' }, false, p);
        draw3DNumberBlock(ctx, cx - 115, cy - 30, 70, 45, 'x - 1', { base: '#0284c7' }, false, p);
        draw3DNumberBlock(ctx, cx - 35, cy - 30, 70, 45, 'x', { base: '#d97706' }, false, p);
        draw3DNumberBlock(ctx, cx + 45, cy - 30, 70, 45, 'x + 1', { base: '#0284c7' }, false, p);
        draw3DNumberBlock(ctx, cx - 35, cy + 25, 70, 45, 'x + 7', { base: '#0284c7' }, false, p);

        ctx.fillStyle = '#4ade80';
        ctx.font = 'bold 20px Kalam';
        ctx.fillText("Offsets (+7, -7) & (+1, -1) cancel out: Sum = 5x", cx, cy + 115);
        break;

      case 'ch4_p5_s9_matchstick_triangle_chain':
        // Connected triangles: 2y + 1
        ctx.fillStyle = '#38bdf8';
        ctx.font = 'bold 18px Kalam';
        ctx.textAlign = 'center';
        ctx.fillText('Connected Matchstick Triangles: 2y + 1', cx, cy - 100);
        drawRealisticMatchstick(ctx, cx - 140, cy + 20, 70, 0, true, false, p);
        drawRealisticMatchstick(ctx, cx - 140, cy + 20, 70, -60, true, false, p);
        drawRealisticMatchstick(ctx, cx - 105, cy - 40, 70, 60, true, false, p);

        drawRealisticMatchstick(ctx, cx - 70, cy + 20, 70, 0, true, false, p);
        drawRealisticMatchstick(ctx, cx - 35, cy - 40, 70, 60, true, false, p);

        drawRealisticMatchstick(ctx, cx, cy + 20, 70, 0, true, false, p);
        drawRealisticMatchstick(ctx, cx + 35, cy - 40, 70, 60, true, false, p);

        ctx.fillStyle = '#4ade80';
        ctx.font = 'bold 20px Kalam';
        ctx.fillText('Formula = 2y + 1 Sticks (Each added triangle needs 2 sticks)', cx, cy + 100);
        break;

      case 'ch4_p5_s10_stick_calculator_gauge':
        // 3D Digital Tally Gauge for steps 33, 84, 108
        ctx.fillStyle = '#38bdf8';
        ctx.font = 'bold 18px Kalam';
        ctx.textAlign = 'center';
        ctx.fillText("Matchstick Gauge: Step Values for 2y + 1", cx, cy - 110);
        const gaugeVals = [
          { s: 'Step 33', ans: '2(33) + 1 = 67' },
          { s: 'Step 84', ans: '2(84) + 1 = 169' },
          { s: 'Step 108', ans: '2(108) + 1 = 217' }
        ];
        for (let i = 0; i < 3; i++) {
          const gy = cy - 40 + i * 42;
          draw3DBox(ctx, cx - 130, gy, 260, 34, 8, '#1e293b', '#0f172a', '#020617');
          ctx.fillStyle = '#fbbf24';
          ctx.font = 'bold 16px Kalam';
          ctx.fillText(gaugeVals[i].s + " : " + gaugeVals[i].ans + " sticks", cx, gy + 22);
        }
        ctx.fillStyle = '#4ade80';
        ctx.font = 'bold 20px Kalam';
        ctx.fillText("General formula evaluates any pattern step instantly", cx, cy + 120);
        break;

      case 'ch4_p5_s11_pattern_toolkit_compass':
        // Pattern toolkit compass & blueprint
        ctx.fillStyle = '#38bdf8';
        ctx.font = 'bold 18px Kalam';
        ctx.textAlign = 'center';
        ctx.fillText("General Formula Derivation Toolkit", cx, cy - 110);
        // Drafting blueprint
        draw3DBox(ctx, cx - 140, cy - 50, 280, 100, 15, '#0284c7', '#0369a1', '#075985');
        ctx.fillStyle = '#ffffff';
        ctx.font = 'bold 16px Kalam';
        ctx.fillText("1. Find Constant Difference 'd'", cx, cy - 20);
        ctx.fillText("2. First Term = d + c  -->  Find Offset 'c'", cx, cy + 5);
        ctx.fillText("3. General Formula = d * n + c", cx, cy + 30);

        ctx.fillStyle = '#4ade80';
        ctx.font = 'bold 20px Kalam';
        ctx.fillText("Universal law for all arithmetic progression patterns", cx, cy + 115);
        break;

      // ---------------------------------------------------------
      // PART 6 (Slides 1 to 16)
      // ---------------------------------------------------------
      case 'ch4_p6_s1_restaurant_order':
        // Jowar roti & pulao plate
        ctx.fillStyle = '#38bdf8';
        ctx.font = 'bold 18px Kalam';
        ctx.textAlign = 'center';
        ctx.fillText("Restaurant Order: Jowar Roti & Pulao Bill", cx, cy - 110);
        // Brass Thali Plate
        ctx.strokeStyle = '#d97706';
        ctx.lineWidth = 6;
        ctx.beginPath();
        ctx.arc(cx, cy - 10, 80, 0, 2*Math.PI);
        ctx.stroke();

        // 3 rotis stacked
        draw3DSphere(ctx, cx - 35, cy - 15, 28, '#fef08a', '#eab308', 'rgba(234,179,8,0.3)');
        ctx.fillStyle = '#ffffff';
        ctx.font = 'bold 15px Kalam';
        ctx.fillText("Roti: 30 ₹", cx - 35, cy + 25);

        // Pulao bowl
        draw3DSphere(ctx, cx + 35, cy - 15, 28, '#fed7aa', '#f97316', 'rgba(249,115,22,0.3)');
        ctx.fillStyle = '#ffffff';
        ctx.fillText("Pulao: 20 ₹", cx + 35, cy + 25);

        ctx.fillStyle = '#4ade80';
        ctx.font = 'bold 22px Kalam';
        ctx.fillText("Total Bill = 30x + 20y ₹", cx, cy + 110);
        break;

      case 'ch4_p6_s2_garland_baskets':
        // Flower garland deliveries
        ctx.fillStyle = '#38bdf8';
        ctx.font = 'bold 18px Kalam';
        ctx.textAlign = 'center';
        ctx.fillText("Pushpita's Garland Deliveries", cx, cy - 110);
        // Small garlands basket
        draw3DCylinder(ctx, cx - 110, cy - 10, 55, 20, 40, '#78350f', '#92400e', '#b45309');
        ctx.fillStyle = '#ffffff';
        ctx.font = 'bold 15px Kalam';
        ctx.fillText("5 Garlands x 12", cx - 110, cy + 50);

        // Big garlands basket
        draw3DCylinder(ctx, cx + 110, cy - 10, 55, 20, 40, '#78350f', '#92400e', '#b45309');
        ctx.fillStyle = '#ffffff';
        ctx.fillText("8 Garlands x 20", cx + 110, cy + 50);

        ctx.fillStyle = '#4ade80';
        ctx.font = 'bold 22px Kalam';
        ctx.fillText("Total Flowers = 5(12) + 8(20) = 60 + 160 = 220", cx, cy + 110);
        break;

      case 'ch4_p6_s3_snail_deep_well':
        // Snail in deep well
        ctx.fillStyle = '#38bdf8';
        ctx.font = 'bold 18px Kalam';
        ctx.textAlign = 'center';
        ctx.fillText("The Deep Well Snail: Climb u, Slip d", cx, cy - 120);
        // Well shaft cutaway
        ctx.strokeStyle = '#64748b';
        ctx.lineWidth = 6;
        ctx.beginPath();
        ctx.moveTo(cx - 70, cy - 70);
        ctx.lineTo(cx - 70, cy + 70);
        ctx.moveTo(cx + 70, cy - 70);
        ctx.lineTo(cx + 70, cy + 70);
        ctx.stroke();

        // Water level at bottom
        ctx.fillStyle = '#0284c7';
        ctx.fillRect(cx - 67, cy + 35, 134, 35);

        // Daily vector: up u, down d
        drawArrow(ctx, cx, cy + 20, cx, cy - 35, '#34d399', 4, 8);
        drawArrow(ctx, cx + 15, cy - 35, cx + 15, cy - 10, '#ef4444', 3, 6);
        ctx.fillStyle = '#ffffff';
        ctx.font = 'bold 15px Kalam';
        ctx.fillText("Day: +u", cx - 30, cy - 10);
        ctx.fillText("Night: -d", cx + 45, cy - 20);

        ctx.fillStyle = '#4ade80';
        ctx.font = 'bold 22px Kalam';
        ctx.fillText("In 10 Days: Net Height = 10(u - d) cm", cx, cy + 120);
        break;

      case 'ch4_p6_s4_cycling_milestone':
        // Highway milestone 105 + 21z
        ctx.fillStyle = '#38bdf8';
        ctx.font = 'bold 18px Kalam';
        ctx.textAlign = 'center';
        ctx.fillText("Cycling Race Highway Milestone", cx, cy - 120);
        // Milestone stone
        draw3DBox(ctx, cx - 60, cy - 40, 120, 90, 15, '#f59e0b', '#d97706', '#b45309');
        ctx.fillStyle = '#ffffff';
        ctx.font = 'bold 18px Kalam';
        ctx.fillText("KM", cx, cy - 10);
        ctx.fillText("105 + 21z", cx, cy + 20);

        ctx.fillStyle = '#4ade80';
        ctx.font = 'bold 20px Kalam';
        ctx.fillText("Stage 1 (105 km) + z Days @ 21 km/day", cx, cy + 115);
        break;

      case 'ch4_p6_s5_branching_junction_4way':
        // 4-way hydraulic branching junction from w + 4
        ctx.fillStyle = '#38bdf8';
        ctx.font = 'bold 18px Kalam';
        ctx.textAlign = 'center';
        ctx.fillText("4-Way Branching Junction from (w + 4)", cx, cy - 120);
        // Center node
        draw3DNumberBlock(ctx, cx - 45, cy - 25, 90, 50, 'w + 4', { base: '#0284c7' }, false, p);
        // 4 output pipes
        drawArrow(ctx, cx, cy - 25, cx, cy - 70, '#38bdf8', 3, 6);
        drawArrow(ctx, cx, cy + 25, cx, cy + 70, '#38bdf8', 3, 6);
        drawArrow(ctx, cx - 45, cy, cx - 95, cy, '#38bdf8', 3, 6);
        drawArrow(ctx, cx + 45, cy, cx + 95, cy, '#38bdf8', 3, 6);

        ctx.fillStyle = '#fbbf24';
        ctx.font = 'bold 15px Kalam';
        ctx.fillText("+2 -> w+6", cx, cy - 80);
        ctx.fillText("-3 -> w+1", cx, cy + 85);
        ctx.fillText("*2 -> 2w+8", cx - 135, cy);
        ctx.fillText("/2 -> (w+4)/2", cx + 135, cy);
        break;

      case 'ch4_p6_s6_express_train_clock':
        // Electric locomotive & station clock: 4t + 6
        ctx.fillStyle = '#38bdf8';
        ctx.font = 'bold 18px Kalam';
        ctx.textAlign = 'center';
        ctx.fillText("Passenger Train Travel Time: 4t + 6", cx, cy - 110);
        // Train cabin
        draw3DBox(ctx, cx - 130, cy - 35, 130, 60, 15, '#0284c7', '#0369a1', '#075985');
        ctx.fillStyle = '#ffffff';
        ctx.font = 'bold 16px Kalam';
        ctx.fillText("Express Train", cx - 65, cy);

        // Station clock
        ctx.strokeStyle = '#fbbf24';
        ctx.lineWidth = 4;
        ctx.beginPath();
        ctx.arc(cx + 80, cy - 5, 35, 0, 2*Math.PI);
        ctx.stroke();
        ctx.beginPath();
        ctx.moveTo(cx + 80, cy - 5);
        ctx.lineTo(cx + 80, cy - 25);
        ctx.moveTo(cx + 80, cy - 5);
        ctx.lineTo(cx + 95, cy - 5);
        ctx.stroke();

        ctx.fillStyle = '#4ade80';
        ctx.font = 'bold 22px Kalam';
        ctx.fillText("For t = 4 stops: Duration = 4(4) + 6 = 22 Minutes", cx, cy + 105);
        break;

      case 'ch4_p6_s7_hex_simplifier_matrix':
        // Hexagonal prism sorter
        ctx.fillStyle = '#38bdf8';
        ctx.font = 'bold 18px Kalam';
        ctx.textAlign = 'center';
        ctx.fillText("Comprehensive Simplification Subparts (a - f)", cx, cy - 105);
        const hexSubparts = [
          "a) 4m + 3m = 7m",
          "b) 5x - 2x = 3x",
          "c) 3a + 2b + 5a = 8a + 2b",
          "d) 7y - 4 + 2y = 9y - 4",
          "e) 6(p + 2) - 5 = 6p + 7",
          "f) 3(x - y) + 2x = 5x - 3y"
        ];
        for (let i = 0; i < 6; i++) {
          const col = (i % 2 === 0) ? cx - 120 : cx + 120;
          const row = cy - 45 + Math.floor(i / 2) * 40;
          ctx.fillStyle = '#ffffff';
          ctx.font = 'bold 16px Kalam';
          ctx.fillText(hexSubparts[i], col, row);
        }
        ctx.fillStyle = '#4ade80';
        ctx.font = 'bold 20px Kalam';
        ctx.fillText("Every algebraic subpart solved step-by-step", cx, cy + 105);
        break;

      case 'ch4_p6_s8_addition_balance':
        // Addition balance
        ctx.fillStyle = '#38bdf8';
        ctx.font = 'bold 18px Kalam';
        ctx.textAlign = 'center';
        ctx.fillText("Adding Algebraic Expressions: Parts (a - d)", cx, cy - 105);
        draw3DBox(ctx, cx - 150, cy - 40, 130, 60, 10, '#0284c7', '#0369a1', '#075985');
        ctx.fillStyle = '#ffffff';
        ctx.font = 'bold 16px Kalam';
        ctx.fillText("(3a + 5b)", cx - 85, cy - 12);
        ctx.fillText("+ (2a - b)", cx - 85, cy + 12);

        drawArrow(ctx, cx - 10, cy - 10, cx + 25, cy - 10, '#fbbf24', 3, 8);

        draw3DBox(ctx, cx + 35, cy - 40, 130, 60, 10, '#10b981', '#059669', '#047857');
        ctx.fillStyle = '#ffffff';
        ctx.fillText("Group Like Terms:", cx + 100, cy - 12);
        ctx.fillText("5a + 4b", cx + 100, cy + 12);

        ctx.fillStyle = '#4ade80';
        ctx.font = 'bold 20px Kalam';
        ctx.fillText("Addition preserves all internal signs directly", cx, cy + 100);
        break;

      case 'ch4_p6_s9_subtraction_inverter':
        // Subtraction inverter conduit
        ctx.fillStyle = '#38bdf8';
        ctx.font = 'bold 18px Kalam';
        ctx.textAlign = 'center';
        ctx.fillText("Subtracting Algebraic Expressions: Parts (a - e)", cx, cy - 105);
        draw3DBox(ctx, cx - 155, cy - 40, 130, 60, 10, '#0284c7', '#0369a1', '#075985');
        ctx.fillStyle = '#ffffff';
        ctx.font = 'bold 16px Kalam';
        ctx.fillText("(7x + 2y)", cx - 90, cy - 12);
        ctx.fillText("- (3x - 5y)", cx - 90, cy + 12);

        drawArrow(ctx, cx - 15, cy - 10, cx + 20, cy - 10, '#dc2626', 3, 8);

        draw3DBox(ctx, cx + 30, cy - 40, 130, 60, 10, '#10b981', '#059669', '#047857');
        ctx.fillStyle = '#ffffff';
        ctx.fillText("Sign Inversion:", cx + 95, cy - 12);
        ctx.fillText("4x + 7y", cx + 95, cy + 12);

        ctx.fillStyle = '#fbbf24';
        ctx.font = 'bold 20px Kalam';
        ctx.fillText("Minus sign changes -5y into +5y!", cx, cy + 100);
        break;

      case 'ch4_p6_s10_real_life_diorama':
        // Real-life diorama: 8x + 3y and 15x - 5y
        ctx.fillStyle = '#38bdf8';
        ctx.font = 'bold 18px Kalam';
        ctx.textAlign = 'center';
        ctx.fillText("Physical Situations for 8x + 3y and 15x - 5y", cx, cy - 110);
        // Situation A: Notebooks & pens
        draw3DBox(ctx, cx - 150, cy - 40, 130, 65, 10, '#0284c7', '#0369a1', '#075985');
        ctx.fillStyle = '#ffffff';
        ctx.font = 'bold 15px Kalam';
        ctx.fillText("8 Notebooks (x ₹)", cx - 85, cy - 15);
        ctx.fillText("+ 3 Pens (y ₹)", cx - 85, cy + 10);

        // Situation B: Profit & loss
        draw3DBox(ctx, cx + 20, cy - 40, 130, 65, 10, '#d97706', '#b45309', '#92400e');
        ctx.fillStyle = '#ffffff';
        ctx.fillText("15 Packs sold", cx + 85, cy - 15);
        ctx.fillText("- 5 damaged refund", cx + 85, cy + 10);

        ctx.fillStyle = '#4ade80';
        ctx.font = 'bold 20px Kalam';
        ctx.fillText("Algebra represents everyday economic & physical scenarios", cx, cy + 105);
        break;

      case 'ch4_p6_s11_folded_rope_shears':
        // Selection Image 5: Folded rope cutting
        ctx.fillStyle = '#38bdf8';
        ctx.font = 'bold 20px Kalam';
        ctx.textAlign = 'center';
        ctx.fillText('Selection Fig 5: Folded Rope Cut with Scissors', cx, cy - 140);
        draw3DRopeCut(ctx, cx, cy - 20, 240, 140, 2, (p || 0), p);
        ctx.fillStyle = '#fbbf24';
        ctx.font = 'bold 20px Kalam';
        ctx.fillText('For 10 folds: Pieces = 10 + 2 = 12 pieces!', cx, cy + 140);
        break;

      case 'ch4_p6_s12_matchstick_squares_3d':
        // Selection Image 5: Matchstick squares
        ctx.fillStyle = '#38bdf8';
        ctx.font = 'bold 20px Kalam';
        ctx.textAlign = 'center';
        ctx.fillText('Selection Fig 5: Matchstick Squares (3w + 1)', cx, cy - 110);
        // 3 joined squares
        const sqLen = 65;
        for (let s = 0; s < 3; s++) {
          const sx = cx - 120 + s * sqLen;
          drawRealisticMatchstick(ctx, sx, cy - 30, sqLen, 0, true, false, p);
          drawRealisticMatchstick(ctx, sx, cy + sqLen - 30, sqLen, 0, true, false, p);
          drawRealisticMatchstick(ctx, sx, cy - 30, sqLen, 90, true, false, p);
        }
        drawRealisticMatchstick(ctx, cx - 120 + 3 * sqLen, cy - 30, sqLen, 90, true, false, p);
        ctx.fillStyle = '#4ade80';
        ctx.font = 'bold 20px Kalam';
        ctx.fillText('Formula = 3w + 1 (10 squares = 31 sticks)', cx, cy + 110);
        break;

      case 'ch4_p6_s13_traffic_signal_housing':
        // Selection Image 5: 3D Traffic signal
        ctx.fillStyle = '#38bdf8';
        ctx.font = 'bold 20px Kalam';
        ctx.textAlign = 'center';
        ctx.fillText('Selection Fig 5: 3D Traffic Signal 4-Cycle', cx, cy - 135);
        draw3DTrafficSignal(ctx, cx - 45, cy - 10, 80, 210, 1, p);
        ctx.fillStyle = '#4ade80';
        ctx.font = 'bold 18px Kalam';
        ctx.fillText('Positions: 90 (Yellow) | 190 (Yellow) | 343 (Green)', cx, cy + 140);
        break;

      case 'ch4_p6_s14_isometric_x_pattern':
        // Selection Image 5: Step squares X-pattern
        ctx.fillStyle = '#38bdf8';
        ctx.font = 'bold 20px Kalam';
        ctx.textAlign = 'center';
        ctx.fillText('Selection Fig 5: Expanding X-Pattern Step Squares', cx, cy - 135);
        draw3DStepSquares(ctx, cx, cy - 25, 2, p);
        ctx.fillStyle = '#fbbf24';
        ctx.font = 'bold 18px Kalam';
        ctx.fillText('Step n: 4n + 1 Squares | 16n + 4 Vertices', cx, cy + 130);
        break;

      case 'ch4_p6_s15_endless_column_grid':
        // Endless 4-column grid: 4(r - 1) + c
        ctx.fillStyle = '#38bdf8';
        ctx.font = 'bold 18px Kalam';
        ctx.textAlign = 'center';
        ctx.fillText("Endless 4-Column Number Grid: 4(r - 1) + c", cx, cy - 110);
        // Header columns A, B, C, D
        const cols = ['A', 'B', 'C', 'D'];
        for (let c = 0; c < 4; c++) {
          ctx.fillStyle = '#fbbf24';
          ctx.font = 'bold 16px Kalam';
          ctx.fillText(cols[c], cx - 90 + c * 60, cy - 70);
        }
        // Sample rows
        const gridSample = [
          ['1', '2', '3', '4'],
          ['5', '6', '7', '8'],
          ['9', '10', '11', '12']
        ];
        for (let r = 0; r < 3; r++) {
          for (let c = 0; c < 4; c++) {
            draw3DNumberBlock(ctx, cx - 115 + c * 60, cy - 50 + r * 45, 52, 38, gridSample[r][c], { base: '#0284c7' }, false, p);
          }
        }
        ctx.fillStyle = '#4ade80';
        ctx.font = 'bold 18px Kalam';
        ctx.fillText("124 in (31, 4) | 147 in (37, 3) | 201 in (51, 1)", cx, cy + 115);
        break;

      case 'ch4_p6_s16_master_monolith':
        // Chapter 4 Golden Monolith
        ctx.fillStyle = '#38bdf8';
        ctx.font = 'bold 18px Kalam';
        ctx.textAlign = 'center';
        ctx.fillText("Chapter 4 Master Monolith: 5 Pillars of Algebra", cx, cy - 120);
        draw3DBox(ctx, cx - 140, cy - 65, 280, 130, 20, '#d97706', '#b45309', '#92400e');
        ctx.fillStyle = '#ffffff';
        ctx.font = 'bold 15px Kalam';
        ctx.fillText("I. Variables & Unknown Letter-Numbers", cx, cy - 35);
        ctx.fillText("II. Operational Conventions & BODMAS", cx, cy - 12);
        ctx.fillText("III. Combining Like Terms & Distribution", cx, cy + 10);
        ctx.fillText("IV. Removing Parentheses & Sign Inversion", cx, cy + 32);
        ctx.fillText("V. Pattern Discovery & General Formulas", cx, cy + 54);

        ctx.fillStyle = '#4ade80';
        ctx.font = 'bold 22px Kalam';
        ctx.fillText("All Chapter 4 Concepts & Questions Mastered!", cx, cy + 130);
        break;


      default:
        // Fallback default
        ctx.fillStyle = '#38bdf8';
        ctx.font = 'bold 20px Kalam';
        ctx.textAlign = 'center';
        ctx.fillText('Class 7 Mathematics • Chapter 4', cx, cy);
        break;
    }

    ctx.restore();
  }

  // -------------------------------------------------------------
  // MASTER RENDER LOOP (Chalkboard + Live Handwriting Sync)
  // -------------------------------------------------------------
  window.renderFrame = function (ctx, timeSec) {
    // 1. Pure #000000 chalkboard background
    ctx.fillStyle = '#000000';
    ctx.fillRect(0, 0, W, H);

    // Subtle dark texture
    ctx.fillStyle = 'rgba(255, 255, 255, 0.012)';
    for (let i = 0; i < 40; i++) {
      const rx = (i * 137) % W;
      const ry = (i * 241) % H;
      ctx.fillRect(rx, ry, 2, 2);
    }

    // Find active slide
    let curSlide = SLIDES[0];
    let slideIdx = 0;
    for (let i = 0; i < SLIDES.length; i++) {
      if (timeSec >= SLIDES[i].t0 && timeSec <= SLIDES[i].t1) {
        curSlide = SLIDES[i];
        slideIdx = i;
        break;
      }
    }

    const localT = timeSec - curSlide.t0;
    const slideDur = Math.max(0.1, curSlide.t1 - curSlide.t0);
    const p = localT / slideDur;

    // Check fullToSide hook
    const isHook = curSlide.hookEnd && localT < curSlide.hookEnd;
    const hookProg = curSlide.hookEnd ? clamp(localT / curSlide.hookEnd, 0, 1) : 1;

    // 2. Top bar (y = 0..46)
    ctx.save();
    ctx.fillStyle = 'rgba(15, 23, 42, 0.75)';
    ctx.fillRect(0, 0, W, 46);
    ctx.strokeStyle = 'rgba(255, 255, 255, 0.08)';
    ctx.lineWidth = 1;
    ctx.beginPath();
    ctx.moveTo(0, 46);
    ctx.lineTo(W, 46);
    ctx.stroke();

    // Left title
    ctx.fillStyle = '#94a3b8';
    ctx.font = 'bold 15px Inter, sans-serif';
    ctx.textAlign = 'left';
    ctx.textBaseline = 'middle';
    ctx.fillText('CLASS 7 MATHS • CH 4: ' + PART_LABEL, 28, 23);

    // Right Mode pill
    const mode = curSlide.mode || 'CONCEPT';
    const mCol = MODE_COLORS[mode] || MODE_COLORS.CONCEPT;
    const pillW = 92, pillH = 26;
    const pillX = W - 28 - pillW;
    const pillY = 10;
    ctx.fillStyle = mCol.bg;
    rRect(ctx, pillX, pillY, pillW, pillH, 13);
    ctx.fill();
    ctx.fillStyle = mCol.fg;
    ctx.font = 'bold 13px Inter, sans-serif';
    ctx.textAlign = 'center';
    ctx.fillText(mode, pillX + pillW/2, pillY + pillH/2);

    // Section badge
    if (curSlide.badge) {
      ctx.fillStyle = '#fbbf24';
      ctx.font = 'bold 13px Inter, sans-serif';
      ctx.textAlign = 'right';
      ctx.fillText(curSlide.badge, pillX - 16, 23);
    }
    ctx.restore();

    // 3. Half-screen layout
    const splitX = 724;
    ctx.save();
    ctx.strokeStyle = 'rgba(255, 255, 255, 0.08)';
    ctx.lineWidth = 1;
    ctx.setLineDash([6, 6]);
    ctx.beginPath();
    ctx.moveTo(splitX, 58);
    ctx.lineTo(splitX, H - 20);
    ctx.stroke();
    ctx.restore();

    // 4. Right panel: Diagram
    if (curSlide.diag) {
      drawDiagram(ctx, curSlide.diag, timeSec, p, isHook, hookProg);
    }

    // 5. Left panel: Step-by-step handwriting
    ctx.save();
    const lx = 28;
    let ly = 72;

    // Slide Title
    ctx.fillStyle = '#fbbf24';
    ctx.font = 'bold 22px Kalam, sans-serif';
    ctx.textAlign = 'left';
    ctx.textBaseline = 'top';
    ctx.fillText(curSlide.title || '', lx, ly);
    ly += 32;

    // Subtitle / Question statement
    if (curSlide.q) {
      ctx.fillStyle = '#94a3b8';
      ctx.font = '16px Kalam, sans-serif';
      ctx.fillText(curSlide.q, lx, ly);
      ly += 28;
    }

    // Down-by-down rows
    const rows = curSlide.rows || [];
    rows.forEach((r, rIdx) => {
      const rT0 = r.t0 !== undefined ? r.t0 : curSlide.t0;
      const rT1 = r.t1 !== undefined ? r.t1 : curSlide.t1;

      if (timeSec < rT0) return; // not started yet

      // (r.t1 - r.t0) * 0.92 live voice sync
      const rDur = Math.max(0.45, (rT1 - rT0) * 0.92);
      const rP = clamp((timeSec - rT0) / rDur, 0, 1);

      // Label tag
      const tag = r.tag || 'STEP ' + (rIdx + 1);
      ctx.font = 'bold 13px Inter, sans-serif';
      let tagCol = '#38bdf8';
      let textCol = '#f8fafc';
      if (r.type === 'formula') {
        tagCol = '#fbbf24';
        textCol = '#fde047';
      } else if (r.type === 'ans') {
        tagCol = '#34d399';
        textCol = '#4ade80';
      }

      ctx.fillStyle = tagCol;
      ctx.fillText(tag, lx, ly);

      const tagW = ctx.measureText(tag).width + 14;

      // Handwriting text with live voice sync
      const fullTxt = r.txt || '';
      const charCount = Math.floor(fullTxt.length * rP);
      const visibleTxt = fullTxt.substring(0, charCount);

      ctx.fillStyle = textCol;
      ctx.font = '20px Kalam, sans-serif';
      ctx.fillText(visibleTxt, lx + tagW, ly - 2);

      // Pointer dot if currently writing
      if (rP > 0 && rP < 1) {
        const txtW = ctx.measureText(visibleTxt).width;
        ctx.fillStyle = '#fbbf24';
        ctx.beginPath();
        ctx.arc(lx + tagW + txtW + 6, ly + 9, 2.2, 0, Math.PI * 2);
        ctx.fill();
      }

      ly += 42;
    });
    ctx.restore();

    // 6. Watermarks (Subtle horizontal centered & bottom-right)
    ctx.save();
    ctx.fillStyle = 'rgba(255, 255, 255, 0.04)';
    ctx.font = 'bold 36px Inter, sans-serif';
    ctx.textAlign = 'center';
    ctx.textBaseline = 'middle';
    ctx.fillText('jhadekartik', W / 2, H / 2);

    ctx.fillStyle = 'rgba(255, 255, 255, 0.20)';
    ctx.font = '13px Inter, sans-serif';
    ctx.textAlign = 'right';
    ctx.textBaseline = 'bottom';
    ctx.fillText('jhadekartik', W - 18, H - 12);
    ctx.restore();
  };

  function drawFrame(ctx, t) {
    if (!ctx) {
      const c = document.querySelector('canvas');
      if (c) ctx = c.getContext('2d');
    }
    if (!ctx) return;
    window.renderFrame(ctx, t);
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
  var EDIT = window.EDIT;
})();
"""
