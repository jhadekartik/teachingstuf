#!/usr/bin/env python3
"""
1920x1080 (1280x720 logical, 1.5x HiDPI via --height 1080) Pure 3D Chalk-Talk Engine for
Class 8 Maths (Part-II) Chapter 1: Fractions in Disguise.
- Pure #000000 black board, ZERO card/box borders.
- Live voice-synced Kalam handwriting + small yellow pen dot (r=2.2).
- Pure 3D isometric bars, 3D glass cylinders, 3D glossy spheres, 3D extruded pies, 3D cubes & 3D charts.
- Horizontal centered (alpha=0.04) + bottom-right (alpha=0.20) 'jhadekartik' watermarks.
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

  // ===== PURE 3D PRIMITIVES =====
  function isoCube(ctx, cx, cy, s, cTop, cLeft, cRight) {
    const dh = s * 0.42;
    ctx.fillStyle = cTop;
    ctx.beginPath(); ctx.moveTo(cx, cy - s - dh); ctx.lineTo(cx + s, cy - s); ctx.lineTo(cx, cy - s + dh); ctx.lineTo(cx - s, cy - s); ctx.closePath(); ctx.fill();
    ctx.fillStyle = cLeft;
    ctx.beginPath(); ctx.moveTo(cx - s, cy - s); ctx.lineTo(cx, cy - s + dh); ctx.lineTo(cx, cy + dh); ctx.lineTo(cx - s, cy); ctx.closePath(); ctx.fill();
    ctx.fillStyle = cRight;
    ctx.beginPath(); ctx.moveTo(cx, cy - s + dh); ctx.lineTo(cx + s, cy - s); ctx.lineTo(cx + s, cy); ctx.lineTo(cx, cy + dh); ctx.closePath(); ctx.fill();
    ctx.strokeStyle = 'rgba(255,255,255,0.25)'; ctx.lineWidth = 1;
    ctx.beginPath();
    ctx.moveTo(cx - s, cy - s); ctx.lineTo(cx, cy - s + dh); ctx.lineTo(cx + s, cy - s);
    ctx.moveTo(cx, cy - s + dh); ctx.lineTo(cx, cy + dh);
    ctx.stroke();
  }

  function isoBar3D(ctx, x, y, w, h, d, cFront, cTop, cSide) {
    if (w < 2) w = 2;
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
    const g = ctx.createLinearGradient(x, y, x, y + h);
    g.addColorStop(0, cFront || '#38bdf8');
    g.addColorStop(1, cSide || '#0284c7');
    ctx.fillStyle = g;
    ctx.fillRect(x, y, w, h);
    ctx.strokeStyle = 'rgba(255,255,255,0.28)'; ctx.lineWidth = 1.2;
    ctx.beginPath();
    ctx.moveTo(x, y); ctx.lineTo(x + w, y); ctx.lineTo(x + w + dx, y + dy);
    ctx.moveTo(x + w, y); ctx.lineTo(x + w, y + h);
    ctx.stroke();
  }

  function sphere3D(ctx, x, y, r, colLight, colMid, colDark) {
    ctx.fillStyle = 'rgba(0,0,0,0.45)';
    ctx.beginPath(); ctx.ellipse(x + r * 0.15, y + r * 0.92, r * 0.75, r * 0.25, 0, 0, Math.PI * 2); ctx.fill();
    const g = ctx.createRadialGradient(x - r * 0.32, y - r * 0.32, r * 0.08, x, y, r);
    g.addColorStop(0, colLight);
    g.addColorStop(0.55, colMid);
    g.addColorStop(1, colDark);
    ctx.fillStyle = g;
    ctx.beginPath(); ctx.arc(x, y, r, 0, Math.PI * 2); ctx.fill();
    ctx.fillStyle = 'rgba(255,255,255,0.55)';
    ctx.beginPath(); ctx.ellipse(x - r * 0.30, y - r * 0.32, r * 0.22, r * 0.12, -0.5, 0, Math.PI * 2); ctx.fill();
  }

  function plaque3D(ctx, x, y, w, h, d, cFront, cTop, cSide) {
    isoBar3D(ctx, x, y, w, h, d, cFront, cTop, cSide);
  }

  function pie3D(ctx, cx, cy, rx, ry, depth, slices, prog) {
    const p = easeOut(prog);
    let ang = -Math.PI / 2;
    const total = slices.reduce((s, sl) => s + sl[1], 0) || 100;
    slices.forEach(sl => {
      const span = (sl[1] / total) * Math.PI * 2 * p;
      const a0 = ang, a1 = ang + span;
      ctx.fillStyle = sl[3] || '#0f172a';
      ctx.beginPath();
      ctx.ellipse(cx, cy, rx, ry, 0, a0, a1);
      ctx.ellipse(cx, cy + depth, rx, ry, 0, a1, a0, true);
      ctx.closePath(); ctx.fill();
      ang = a1;
    });
    ang = -Math.PI / 2;
    slices.forEach(sl => {
      const span = (sl[1] / total) * Math.PI * 2 * p;
      const a0 = ang, a1 = ang + span;
      ctx.fillStyle = sl[2];
      ctx.beginPath();
      ctx.moveTo(cx, cy);
      ctx.ellipse(cx, cy, rx, ry, 0, a0, a1);
      ctx.closePath(); ctx.fill();
      ctx.strokeStyle = 'rgba(0,0,0,0.55)'; ctx.lineWidth = 2; ctx.stroke();
      ang = a1;
    });
  }

  // ===== 26 BESPOKE 3D VISUALIZERS =====
  function drawPaintBeaker(ctx, d, rx, ry, rw, rh, prog) {
    ctx.save();
    const cx = rx + rw / 2 - 35, topY = ry + 95, bw = 156, bh = 225, er = 22;
    const p = easeOut(prog);
    const pct = (d.pct || 75) / 100;
    const redH = bh * pct * p, yelH = bh * (1 - pct) * p;

    ctx.strokeStyle = 'rgba(148,163,184,0.55)'; ctx.lineWidth = 2.5;
    ctx.beginPath(); ctx.ellipse(cx, topY, bw / 2, er, 0, Math.PI, 0); ctx.stroke();

    if (redH > 2) {
      const yBot = topY + bh, yTopR = yBot - redH;
      const gR = ctx.createLinearGradient(cx - bw / 2, 0, cx + bw / 2, 0);
      gR.addColorStop(0, '#991b1b'); gR.addColorStop(0.35, '#ef4444'); gR.addColorStop(0.85, '#dc2626'); gR.addColorStop(1, '#7f1d1d');
      ctx.fillStyle = gR;
      ctx.beginPath();
      ctx.moveTo(cx - bw / 2 + 2, yTopR);
      ctx.lineTo(cx - bw / 2 + 2, yBot);
      ctx.ellipse(cx, yBot, bw / 2 - 2, er, 0, Math.PI, 0, true);
      ctx.lineTo(cx + bw / 2 - 2, yTopR);
      ctx.closePath(); ctx.fill();
      ctx.fillStyle = '#f87171';
      ctx.beginPath(); ctx.ellipse(cx, yTopR, bw / 2 - 2, er, 0, 0, Math.PI * 2); ctx.fill();
    }

    if (yelH > 2) {
      const yBotY = topY + bh - redH, yTopY = yBotY - yelH;
      const gY = ctx.createLinearGradient(cx - bw / 2, 0, cx + bw / 2, 0);
      gY.addColorStop(0, '#a16207'); gY.addColorStop(0.35, '#facc15'); gY.addColorStop(1, '#854d0e');
      ctx.fillStyle = gY;
      ctx.beginPath();
      ctx.moveTo(cx - bw / 2 + 2, yTopY);
      ctx.lineTo(cx - bw / 2 + 2, yBotY);
      ctx.ellipse(cx, yBotY, bw / 2 - 2, er, 0, Math.PI, 0, true);
      ctx.lineTo(cx + bw / 2 - 2, yTopY);
      ctx.closePath(); ctx.fill();
      ctx.fillStyle = '#fef08a';
      ctx.beginPath(); ctx.ellipse(cx, yTopY, bw / 2 - 2, er, 0, 0, Math.PI * 2); ctx.fill();
    }

    ctx.strokeStyle = '#cbd5e1'; ctx.lineWidth = 2.5;
    ctx.beginPath(); ctx.moveTo(cx - bw / 2, topY); ctx.lineTo(cx - bw / 2, topY + bh);
    ctx.ellipse(cx, topY + bh, bw / 2, er, 0, Math.PI, 0, true);
    ctx.lineTo(cx + bw / 2, topY); ctx.stroke();
    ctx.beginPath(); ctx.ellipse(cx, topY, bw / 2, er, 0, 0, Math.PI * 2); ctx.stroke();
    ctx.fillStyle = 'rgba(255,255,255,0.16)';
    ctx.fillRect(cx - bw / 2 + 16, topY + 18, 12, bh - 26);

    ctx.font = '700 15px Inter, sans-serif'; ctx.textAlign = 'left';
    ctx.fillStyle = '#f87171'; ctx.fillText('Red: 3/4 = 75%', cx + bw / 2 + 22, topY + bh * 0.62);
    ctx.fillStyle = '#fde047'; ctx.fillText('Yellow: 1/4 = 25%', cx + bw / 2 + 22, topY + bh * 0.16);
    ctx.textAlign = 'center'; ctx.fillStyle = '#4ade80';
    ctx.fillText(d.note || '75% Red + 25% Yellow = 100%', rx + rw / 2, topY + bh + 60);
    ctx.restore();
  }

  function drawBarModelDual(ctx, d, rx, ry, rw, rh, prog) {
    ctx.save();
    if (d.bars && d.bars.length) {
      d.bars.forEach((b, i) => {
        const p = easeOut(clamp(prog * 1.5 - i * 0.12, 0, 1));
        if (p <= 0) return;
        ctx.globalAlpha = p;
        const yy = ry + 92 + i * 74;
        let lblSz = 14;
        ctx.font = `700 ${lblSz}px Inter, sans-serif`;
        while (lblSz > 11 && ctx.measureText(b.lbl).width > rw - 64) {
          lblSz -= 1;
          ctx.font = `700 ${lblSz}px Inter, sans-serif`;
        }
        ctx.fillStyle = '#e2e8f0'; ctx.textAlign = 'left'; ctx.textBaseline = 'bottom';
        ctx.fillText(b.lbl, rx + 36, yy - 12);
        const maxW = rw - 92;
        const bw = Math.min(maxW, (b.w || 220)) * p;
        isoBar3D(ctx, rx + 36, yy + 4, bw, 22, 13, b.col || '#38bdf8', '#e0f2fe', b.col2 || '#0284c7');
      });
    } else {
      const bx = rx + 42, bw = rw - 96, by = ry + 185, bh = 38;
      const parts = d.parts || 5, fillParts = d.fill || 2;
      const p = easeOut(prog);
      isoBar3D(ctx, bx, by, bw, bh, 18, 'rgba(30,41,59,0.85)', '#334155', '#0f172a');
      isoBar3D(ctx, bx, by, bw * (fillParts / parts) * p, bh, 18, d.fillCol || '#38bdf8', '#bae6fd', '#0284c7');
    }
    if (d.note) {
      ctx.globalAlpha = clamp((prog - 0.3) * 2, 0, 1);
      ctx.fillStyle = '#4ade80'; ctx.font = '700 14px Inter, sans-serif'; ctx.textAlign = 'center';
      ctx.fillText(d.note, rx + rw / 2, ry + rh - 24);
    }
    ctx.restore();
  }

  function drawFractionBridge(ctx, d, rx, ry, rw, rh, prog) {
    ctx.save();
    const p = easeOut(prog);
    if (d.left && d.mid && d.right) {
      const y = ry + 185;
      const cols = [['#38bdf8', '#0284c7'], ['#fbbf24', '#b45309'], ['#10b981', '#047857']];
      const lbls = [d.left, d.mid, d.right];
      lbls.forEach((txt, i) => {
        const sp = clamp(prog * 1.6 - i * 0.2, 0, 1);
        if (sp <= 0) return;
        ctx.globalAlpha = sp;
        const bx = rx + 26 + i * 155;
        plaque3D(ctx, bx, y, 126, 62, 16, cols[i][0], '#f8fafc', cols[i][1]);
        ctx.fillStyle = '#000000'; ctx.font = '800 16px Inter, sans-serif'; ctx.textAlign = 'center';
        ctx.fillText(txt, bx + 63, y + 36);
        if (i < 2) {
          ctx.fillStyle = '#fde047'; ctx.font = '800 22px Inter, sans-serif';
          ctx.fillText('→', bx + 140, y + 36);
        }
      });
    } else {
      const items = d.items || [['3/5', '60%', '×20'], ['7/14', '50%', '1/2'], ['9/20', '45%', '×5']];
      items.forEach((it, i) => {
        const sp = clamp(prog * 1.5 - i * 0.14, 0, 1);
        if (sp <= 0) return;
        ctx.globalAlpha = sp;
        const yy = ry + 95 + i * 68;
        plaque3D(ctx, rx + 42, yy, 96, 38, 12, '#38bdf8', '#bae6fd', '#0284c7');
        ctx.fillStyle = '#000'; ctx.font = '800 17px Inter, sans-serif'; ctx.textAlign = 'center';
        ctx.fillText(it[0], rx + 90, yy + 25);
        ctx.strokeStyle = '#fbbf24'; ctx.lineWidth = 3;
        ctx.beginPath(); ctx.moveTo(rx + 158, yy + 19); ctx.lineTo(rx + 158 + 115 * sp, yy + 19); ctx.stroke();
        ctx.fillStyle = '#fde047'; ctx.font = '700 13px Inter, sans-serif';
        ctx.fillText(it[2], rx + 215, yy + 8);
        plaque3D(ctx, rx + 292, yy, 118, 38, 12, '#10b981', '#a7f3d0', '#047857');
        ctx.fillStyle = '#000'; ctx.font = '800 17px Inter, sans-serif';
        ctx.fillText(it[1], rx + 351, yy + 25);
      });
    }
    if (d.note) {
      ctx.globalAlpha = p;
      ctx.fillStyle = '#4ade80'; ctx.font = '700 14px Inter, sans-serif'; ctx.textAlign = 'center';
      ctx.fillText(d.note, rx + rw / 2, ry + rh - 24);
    }
    ctx.restore();
  }

  function drawMarblesJar(ctx, d, rx, ry, rw, rh, prog) {
    ctx.save();
    const startX = rx + 125, startY = ry + 105, cols = 5, rows = 5;
    let idx = 0;
    for (let r = 0; r < rows; r++) {
      for (let c = 0; c < cols; c++) {
        const p = clamp(prog * 1.6 - idx * 0.03, 0, 1);
        if (p <= 0) { idx++; continue; }
        ctx.globalAlpha = p;
        const x = startX + c * 62, y = startY + r * 54;
        if (idx < (d.white || 15)) {
          sphere3D(ctx, x, y, 18, '#ffffff', '#e2e8f0', '#64748b');
        } else {
          sphere3D(ctx, x, y, 18, '#7dd3fc', '#0284c7', '#0c4a6e');
        }
        idx++;
      }
    }
    ctx.globalAlpha = clamp((prog - 0.45) * 2, 0, 1);
    ctx.fillStyle = '#4ade80'; ctx.font = '700 15px Inter, sans-serif'; ctx.textAlign = 'center';
    ctx.fillText(d.note || '15 White out of 25 = 15/25 = 60%', rx + rw / 2, ry + rh - 24);
    ctx.restore();
  }

  function drawSchoolWalkGrid(ctx, d, rx, ry, rw, rh, prog) {
    ctx.save();
    const x0 = rx + 65, y0 = ry + 95, cols = 10, rows = 8;
    let idx = 0;
    for (let r = 0; r < rows; r++) {
      for (let c = 0; c < cols; c++) {
        const p = clamp(prog * 1.5 - r * 0.08, 0, 1);
        if (p <= 0) { idx++; continue; }
        ctx.globalAlpha = p;
        const x = x0 + c * 40, y = y0 + r * 32;
        if (idx < (d.walk || 15)) {
          sphere3D(ctx, x, y, 10, '#fef08a', '#f59e0b', '#92400e');
        } else {
          sphere3D(ctx, x, y, 9, '#64748b', '#334155', '#0f172a');
        }
        idx++;
      }
    }
    ctx.globalAlpha = clamp((prog - 0.45) * 2, 0, 1);
    ctx.fillStyle = '#4ade80'; ctx.font = '700 15px Inter, sans-serif'; ctx.textAlign = 'center';
    ctx.fillText(d.note || '15 / 80 Walking = 18.75%', rx + rw / 2, ry + rh - 24);
    ctx.restore();
  }

  function drawRaceTrack(ctx, d, rx, ry, rw, rh, prog) {
    ctx.save();
    const x0 = rx + 46, bw = rw - 92, ty = ry + 205;
    isoBar3D(ctx, x0, ty, bw, 18, 22, '#334155', '#475569', '#0f172a');
    ctx.fillStyle = '#f8fafc'; ctx.font = '700 13px Inter, sans-serif'; ctx.textAlign = 'center';
    ctx.fillText('Start (0%)', x0, ty + 44); ctx.fillText('Finish (100%)', x0 + bw, ty + 44);
    const runners = [['A', 0.38, '#7dd3fc', '#0284c7', '#0c4a6e'], ['B', 0.55, '#6ee7b7', '#10b981', '#065f46'], ['C', 0.72, '#fde047', '#f59e0b', '#92400e'], ['D', 0.93, '#f9a8d4', '#ec4899', '#831843']];
    runners.forEach((rn, i) => {
      const p = easeOut(clamp(prog * 1.5 - i * 0.14, 0, 1));
      const px = x0 + bw * rn[1] * p;
      sphere3D(ctx, px, ty - 6, 15, rn[2], rn[3], rn[4]);
      ctx.fillStyle = '#000000'; ctx.font = '800 12px Inter, sans-serif'; ctx.fillText(rn[0], px, ty - 2);
      ctx.fillStyle = rn[2]; ctx.fillText(Math.round(rn[1] * 100) + '%', px, ty - 34);
    });
    if (d.note) {
      ctx.fillStyle = '#4ade80'; ctx.font = '700 14px Inter, sans-serif';
      ctx.fillText(d.note, rx + rw / 2, ry + rh - 24);
    }
    ctx.restore();
  }

  function drawBalanceCompare(ctx, d, rx, ry, rw, rh, prog) {
    ctx.save();
    const pairs = d.pairs || [];
    pairs.forEach((pr, i) => {
      const p = clamp(prog * 1.5 - i * 0.14, 0, 1);
      if (p <= 0) return;
      ctx.globalAlpha = p;
      const yy = ry + 86 + i * 68;
      if (Array.isArray(pr) && pr.length === 3) {
        plaque3D(ctx, rx + 36, yy, 162, 40, 12, '#38bdf8', '#bae6fd', '#0284c7');
        ctx.fillStyle = '#000'; ctx.font = '800 15px Inter, sans-serif'; ctx.textAlign = 'center';
        ctx.fillText(pr[0], rx + 117, yy + 25);
        ctx.fillStyle = '#fbbf24'; ctx.font = '800 22px Inter, sans-serif';
        ctx.fillText(pr[1], rx + 225, yy + 27);
        plaque3D(ctx, rx + 252, yy, 188, 40, 12, '#10b981', '#a7f3d0', '#047857');
        ctx.fillStyle = '#000'; ctx.font = '800 15px Inter, sans-serif';
        ctx.fillText(pr[2], rx + 346, yy + 25);
      } else {
        plaque3D(ctx, rx + 80, yy, rw - 160, 42, 12, pr[1] || '#38bdf8', '#f8fafc', '#0f172a');
        ctx.fillStyle = '#000'; ctx.font = '800 18px Inter, sans-serif'; ctx.textAlign = 'center';
        ctx.fillText(pr[0], rx + rw / 2, yy + 27);
      }
    });
    if (d.note) {
      ctx.globalAlpha = clamp((prog - 0.3) * 2, 0, 1);
      ctx.fillStyle = '#4ade80'; ctx.font = '700 14px Inter, sans-serif'; ctx.textAlign = 'center';
      ctx.fillText(d.note, rx + rw / 2, ry + rh - 24);
    }
    ctx.restore();
  }

  function drawBiscuitCubes(ctx, d, rx, ry, rw, rh, prog) {
    ctx.save();
    const p = easeOut(prog);
    ctx.globalAlpha = p;
    isoCube(ctx, rx + 145, ry + 235, 56, '#7dd3fc', '#0284c7', '#075985');
    isoCube(ctx, rx + rw - 145, ry + 235, 62, '#fde047', '#d97706', '#92400e');
    ctx.textAlign = 'center'; ctx.font = '700 15px Inter, sans-serif';
    ctx.fillStyle = '#38bdf8'; ctx.fillText('Variety 1: 9/34 = 26.47%', rx + 145, ry + 305);
    ctx.fillStyle = '#fbbf24'; ctx.fillText('Variety 2: 13/45 = 28.88%', rx + rw - 145, ry + 305);
    ctx.fillStyle = '#4ade80'; ctx.fillText(d.note || 'Per 100 makes comparison instant!', rx + rw / 2, ry + rh - 24);
    ctx.restore();
  }

  function drawWorldPct(ctx, d, rx, ry, rw, rh, prog) {
    ctx.save();
    const facts = d.facts || [['Human Body Water', '60%'], ['FIFA 2022 Viewers', '45%'], ['Sun Mass in Solar Sys', '99.86%'], ['Degraded Agri Land', '52%']];
    const cols = ['#38bdf8', '#34d399', '#fbbf24', '#f87171', '#a855f7'];
    const cols2 = ['#0284c7', '#059669', '#d97706', '#be123c', '#7e22ce'];
    facts.forEach((f, i) => {
      const p = easeOut(clamp(prog * 1.5 - i * 0.12, 0, 1));
      if (p <= 0) return;
      ctx.globalAlpha = p;
      const yy = ry + 82 + i * 62, bx = rx + 42, bw = rw - 96;
      ctx.fillStyle = '#f8fafc'; ctx.font = '700 14px Inter, sans-serif'; ctx.textAlign = 'left';
      ctx.fillText(f[0] + ' — ' + f[1], bx, yy - 10);
      const pctNum = parseFloat(String(f[1]).replace(/[^0-9.]/g, '')) || 50;
      const frac = Math.min(1, pctNum / 100);
      isoBar3D(ctx, bx, yy + 6, bw, 18, 12, '#1e293b', '#334155', '#0f172a');
      isoBar3D(ctx, bx, yy + 6, Math.max(24, bw * frac * p), 18, 12, cols[i % cols.length], '#f8fafc', cols2[i % cols2.length]);
    });
    if (d.note) {
      ctx.fillStyle = '#4ade80'; ctx.font = '700 13px Inter, sans-serif'; ctx.textAlign = 'center';
      ctx.fillText(d.note, rx + rw / 2, ry + rh - 22);
    }
    ctx.restore();
  }

  function drawBiscuitCompare(ctx, d, rx, ry, rw, rh, prog) {
    ctx.save();
    const p = easeOut(prog);
    ctx.globalAlpha = p;
    isoCube(ctx, rx + 145, ry + 225, 50, '#7dd3fc', '#0284c7', '#075985');
    isoCube(ctx, rx + rw - 145, ry + 225, 58, '#6ee7b7', '#059669', '#065f46');
    ctx.textAlign = 'center'; ctx.font = '700 15px Inter, sans-serif';
    ctx.fillStyle = '#38bdf8'; ctx.fillText('Madhu: 25% of 120 g = 30 g', rx + 145, ry + 292);
    ctx.fillStyle = '#34d399'; ctx.fillText('Madhav: 35% of 95 g = 33.25 g', rx + rw - 145, ry + 292);
    ctx.fillStyle = '#fde047'; ctx.fillText('Madhav ate 3.25 g more sugar!', rx + rw / 2, ry + rh - 24);
    ctx.restore();
  }

  function drawFdpTrio(ctx, d, rx, ry, rw, rh, prog) {
    ctx.save();
    const cx = rx + rw / 2, cy = ry + 215;
    const p = easeOut(prog);
    ctx.globalAlpha = p;
    ctx.strokeStyle = '#64748b'; ctx.lineWidth = 3;
    ctx.beginPath(); ctx.moveTo(cx, cy - 105); ctx.lineTo(cx - 145, cy + 85); ctx.lineTo(cx + 145, cy + 85); ctx.closePath(); ctx.stroke();
    sphere3D(ctx, cx, cy - 105, 22, '#bae6fd', '#38bdf8', '#0369a1');
    sphere3D(ctx, cx - 145, cy + 85, 22, '#fef08a', '#f59e0b', '#92400e');
    sphere3D(ctx, cx + 145, cy + 85, 22, '#a7f3d0', '#10b981', '#065f46');
    ctx.font = '700 16px Inter, sans-serif'; ctx.textAlign = 'center';
    ctx.fillStyle = '#38bdf8'; ctx.fillText('Fraction (1/4)', cx, cy - 138);
    ctx.fillStyle = '#fbbf24'; ctx.fillText('Decimal (0.25)', cx - 145, cy + 128);
    ctx.fillStyle = '#34d399'; ctx.fillText('Percent (25%)', cx + 145, cy + 128);
    if (d.note) {
      ctx.fillStyle = '#e2e8f0'; ctx.font = '700 13px Inter, sans-serif';
      ctx.fillText(d.note.slice(0, 62), rx + rw / 2, ry + rh - 22);
    }
    ctx.restore();
  }

  function drawKanjiBowl(ctx, d, rx, ry, rw, rh, prog) {
    ctx.save();
    pie3D(ctx, rx + rw / 2, ry + 205, 130, 74, 28, [
      ['Millet', 22.22, '#fbbf24', '#b45309'],
      ['Water', 77.78, '#38bdf8', '#0369a1'],
    ], prog);
    ctx.textAlign = 'center'; ctx.font = '700 15px Inter, sans-serif';
    ctx.fillStyle = '#fbbf24'; ctx.fillText('Millet: 2/9 = 22.22% (111.1 ml)', rx + rw / 2, ry + 340);
    ctx.fillStyle = '#38bdf8'; ctx.fillText('Water: 7/9 = 77.78% (388.9 ml)', rx + rw / 2, ry + 368);
    ctx.restore();
  }

  function drawHighway(ctx, d, rx, ry, rw, rh, prog) {
    ctx.save();
    const x0 = rx + 42, bw = rw - 84, y = ry + 205, p = easeOut(prog);
    isoBar3D(ctx, x0, y, bw * 0.4 * p, 22, 16, '#34d399', '#a7f3d0', '#059669');
    isoBar3D(ctx, x0 + bw * 0.4, y, bw * 0.6 * p, 22, 16, '#fbbf24', '#fef08a', '#b45309');
    ctx.fillStyle = '#f8fafc'; ctx.font = '700 14px Inter, sans-serif'; ctx.textAlign = 'center';
    ctx.fillText('Delhi (0%)', x0, y + 48);
    ctx.fillText('40% = 92 km', x0 + bw * 0.2, y - 28);
    ctx.fillStyle = '#fbbf24'; ctx.fillText('60% = 138 km', x0 + bw * 0.7, y - 28);
    ctx.fillStyle = '#4ade80'; ctx.fillText('Agra (230 km)', x0 + bw - 20, y + 48);
    ctx.restore();
  }

  function drawShopGauge(ctx, d, rx, ry, rw, rh, prog) {
    ctx.save();
    if (d.bars && d.bars.length) {
      drawBarModelDual(ctx, d, rx, ry, rw, rh, prog);
      ctx.restore();
      return;
    }
    const days = [['Day 1: ₹2000', 0.40, '#f87171', '#be123c'], ['Day 3: ₹5000', 1.0, '#38bdf8', '#0284c7'], ['Day 4: ₹6000', 1.2, '#34d399', '#059669'], ['Day 6: ₹9550', 1.91, '#fbbf24', '#d97706']];
    days.forEach((dy, i) => {
      const p = easeOut(clamp(prog * 1.5 - i * 0.14, 0, 1));
      if (p <= 0) return;
      ctx.globalAlpha = p;
      const yy = ry + 90 + i * 68, bx = rx + 42, bw = rw - 92;
      ctx.fillStyle = '#f8fafc'; ctx.font = '700 14px Inter, sans-serif'; ctx.textAlign = 'left';
      ctx.fillText(dy[0] + ' (' + Math.round(dy[1] * 100) + '%)', bx, yy - 12);
      isoBar3D(ctx, bx, yy + 6, bw * (dy[1] / 2.2) * p, 22, 14, dy[2], '#f8fafc', dy[3]);
    });
    ctx.restore();
  }

  function drawWheatSacks(ctx, d, rx, ry, rw, rh, prog) {
    ctx.save();
    const p = easeOut(prog);
    ctx.globalAlpha = p;
    isoCube(ctx, rx + 135, ry + 260, 44, '#fde047', '#ca8a04', '#854d0e');
    for (let i = 0; i < 3; i++) {
      isoCube(ctx, rx + rw - 145 + (i - 1) * 26, ry + 265 - i * 38, 44, '#6ee7b7', '#059669', '#065f46');
    }
    ctx.textAlign = 'center'; ctx.font = '700 15px Inter, sans-serif';
    ctx.fillStyle = '#fbbf24'; ctx.fillText('Last Year: 260 kg (100%)', rx + 135, ry + 318);
    ctx.fillStyle = '#34d399'; ctx.fillText('This Year: 650 kg (250%)', rx + rw - 145, ry + 318);
    ctx.restore();
  }

  function drawTestCompare(ctx, d, rx, ry, rw, rh, prog) {
    ctx.save();
    const p = easeOut(prog), bx = rx + 48, bw = rw - 108;
    ctx.fillStyle = '#38bdf8'; ctx.font = '700 15px Inter, sans-serif'; ctx.textAlign = 'left';
    ctx.fillText('English: 42 / 50 = 84%', bx, ry + 115);
    isoBar3D(ctx, bx, ry + 135, bw * 0.84 * p, 28, 16, '#38bdf8', '#bae6fd', '#0284c7');
    ctx.fillStyle = '#34d399';
    ctx.fillText('Science: 70 / 80 = 87.5%', bx, ry + 215);
    isoBar3D(ctx, bx, ry + 235, bw * 0.875 * p, 28, 16, '#10b981', '#a7f3d0', '#047857');
    ctx.fillStyle = '#fde047'; ctx.textAlign = 'center';
    ctx.fillText('87.5% > 84% ⇒ Science is better!', rx + rw / 2, ry + rh - 24);
    ctx.restore();
  }

  function drawKycPacks(ctx, d, rx, ry, rw, rh, prog) {
    ctx.save();
    const rows = [['Sugar', 66, 68], ['Milk', 20, 16], ['Badam', 8, 10], ['Chemicals', 6, 6]];
    rows.forEach((r, i) => {
      const p = easeOut(clamp(prog * 1.5 - i * 0.14, 0, 1));
      if (p <= 0) return;
      ctx.globalAlpha = p;
      const yy = ry + 90 + i * 68, bx = rx + 42, bw = rw - 100;
      ctx.fillStyle = '#f8fafc'; ctx.font = '700 13px Inter, sans-serif'; ctx.textAlign = 'left';
      ctx.fillText(r[0] + ': DEF ' + r[1] + '% vs Zacni ' + r[2] + '%', bx, yy - 10);
      isoBar3D(ctx, bx, yy + 4, bw * (r[1] / 100) * p, 14, 10, '#38bdf8', '#bae6fd', '#0284c7');
      isoBar3D(ctx, bx, yy + 26, bw * (r[2] / 100) * p, 14, 10, '#fbbf24', '#fef08a', '#b45309');
    });
    ctx.restore();
  }

  function drawSupplyChain(ctx, d, rx, ry, rw, rh, prog) {
    ctx.save();
    const nodes = [['Mfg', '₹230→₹253', '+10%', '#38bdf8', '#0284c7'], ['Wholesaler', '₹253→₹300', '+18.6%', '#fbbf24', '#b45309'], ['Kishanlal', '₹300→₹430', '+43.3%', '#10b981', '#047857']];
    nodes.forEach((n, i) => {
      const p = clamp(prog * 1.5 - i * 0.2, 0, 1);
      if (p <= 0) return;
      ctx.globalAlpha = p;
      const yy = ry + 95 + i * 88;
      plaque3D(ctx, rx + 46, yy, rw - 110, 52, 16, n[3], '#f8fafc', n[4]);
      ctx.fillStyle = '#000'; ctx.font = '800 15px Inter, sans-serif'; ctx.textAlign = 'left';
      ctx.fillText(n[0] + ': ' + n[1], rx + 62, yy + 32);
      ctx.textAlign = 'right'; ctx.fillText(n[2], rx + rw - 82, yy + 32);
    });
    ctx.restore();
  }

  function drawGstReceipt(ctx, d, rx, ry, rw, rh, prog) {
    ctx.save();
    const items = d.items || [['CFL Bulb × 3 @ ₹150', '₹450.00'], ['CGST 9%', '₹40.50'], ['SGST 9%', '₹40.50'], ['TOTAL', '₹531.00']];
    items.forEach((it, i) => {
      const p = clamp(prog * 1.5 - i * 0.16, 0, 1);
      if (p <= 0) return;
      ctx.globalAlpha = p;
      const yy = ry + 95 + i * 62;
      const isTot = i === items.length - 1;
      plaque3D(ctx, rx + 46, yy, rw - 108, 42, 12, isTot ? '#10b981' : '#334155', isTot ? '#a7f3d0' : '#475569', isTot ? '#047857' : '#0f172a');
      ctx.fillStyle = isTot ? '#000' : '#f8fafc'; ctx.font = '700 15px Inter, sans-serif';
      ctx.textAlign = 'left'; ctx.fillText(it[0], rx + 62, yy + 27);
      ctx.textAlign = 'right'; ctx.fillText(it[1], rx + rw - 78, yy + 27);
    });
    ctx.restore();
  }

  function drawCompoundBars(ctx, d, rx, ry, rw, rh, prog) {
    ctx.save();
    const vals = d.vals || [6000, 6600, 7200, 7800, 7260, 7986];
    const lbls = d.labels || ['Y0', 'Y1', 'S2', 'S3', 'C2', 'C3'];
    const maxV = Math.max(...vals) || 1;
    const n = vals.length;
    const step = (rw - 80) / n;
    const bw = Math.min(44, step - 18);
    const baseY = ry + 320;
    vals.forEach((v, i) => {
      const p = easeOut(clamp(prog * 1.5 - i * 0.08, 0, 1));
      if (p <= 0) return;
      const bh = Math.max(12, 210 * (v / maxV) * p);
      const bx = rx + 44 + i * step;
      const isHi = i >= n - 2;
      isoBar3D(ctx, bx, baseY - bh, bw, bh, 14, isHi ? '#10b981' : '#38bdf8', isHi ? '#a7f3d0' : '#bae6fd', isHi ? '#047857' : '#0369a1');
      ctx.fillStyle = '#e2e8f0'; ctx.font = '700 12px Inter, sans-serif'; ctx.textAlign = 'center';
      ctx.fillText(lbls[i] || '', bx + bw / 2, baseY + 22);
    });
    if (d.note) {
      ctx.fillStyle = '#4ade80'; ctx.font = '700 13px Inter, sans-serif'; ctx.textAlign = 'center';
      ctx.fillText(d.note, rx + rw / 2, ry + rh - 22);
    }
    ctx.restore();
  }

  function drawDepreciationCurve(ctx, d, rx, ry, rw, rh, prog) {
    ctx.save();
    const pts = d.pts || [1250, 1125, 1013, 911];
    const lbls = d.labels || ['Now', '1 Dec', '2 Dec', '3 Dec'];
    const maxV = Math.max(...pts) || 1;
    const baseY = ry + 310, step = (rw - 90) / pts.length;
    pts.forEach((v, i) => {
      const p = easeOut(clamp(prog * 1.5 - i * 0.14, 0, 1));
      if (p <= 0) return;
      const bh = Math.max(20, 190 * (v / maxV) * p);
      const bx = rx + 50 + i * step;
      isoBar3D(ctx, bx, baseY - bh, 46, bh, 16, '#f43f5e', '#fecdd3', '#9f1239');
      ctx.fillStyle = '#f8fafc'; ctx.font = '700 12px Inter, sans-serif'; ctx.textAlign = 'center';
      ctx.fillText(lbls[i] || '', bx + 23, baseY + 22);
    });
    if (d.note) {
      ctx.fillStyle = '#fde047'; ctx.font = '700 13px Inter, sans-serif'; ctx.textAlign = 'center';
      ctx.fillText(d.note, rx + rw / 2, ry + rh - 22);
    }
    ctx.restore();
  }

  function drawCakeCompare(ctx, d, rx, ry, rw, rh, prog) {
    ctx.save();
    const p = easeOut(prog);
    ctx.globalAlpha = p;
    pie3D(ctx, rx + 145, ry + 205, 86, 50, 24, [['Pay ₹112', 56, '#f59e0b', '#b45309'], ['Off ₹88', 44, '#334155', '#0f172a']], prog);
    pie3D(ctx, rx + rw - 145, ry + 205, 86, 50, 24, [['Pay ₹100', 50, '#10b981', '#047857'], ['Off ₹100', 50, '#334155', '#0f172a']], prog);
    ctx.textAlign = 'center'; ctx.font = '700 15px Inter, sans-serif';
    ctx.fillStyle = '#fbbf24'; ctx.fillText('Cakely 30%+20% = ₹112', rx + 145, ry + 305);
    ctx.fillStyle = '#34d399'; ctx.fillText('Cakify 50% off = ₹100', rx + rw - 145, ry + 305);
    ctx.restore();
  }

  function drawDotGridE(ctx, d, rx, ry, rw, rh, prog) {
    ctx.save();
    const ox = rx + 135, oy = ry + 95, cell = 58, p = easeOut(prog);
    isoBar3D(ctx, ox, oy, cell * 4, cell * 4, 14, '#0f172a', '#1e293b', '#020617');
    ctx.strokeStyle = '#64748b'; ctx.lineWidth = 2;
    ctx.strokeRect(ox, oy, cell * 4, cell * 4);
    ctx.fillStyle = 'rgba(16,185,129,0.78)';
    ctx.beginPath();
    ctx.moveTo(ox + cell * 2, oy + cell * 4);
    ctx.lineTo(ox + cell * 2, oy + cell * 2);
    ctx.lineTo(ox + cell * 2 * (1 - p), oy + cell * 4);
    ctx.closePath(); ctx.fill();
    for (let r = 0; r <= 4; r++) {
      for (let c = 0; c <= 4; c++) {
        sphere3D(ctx, ox + c * cell, oy + r * cell, 4, '#ffffff', '#cbd5e1', '#475569');
      }
    }
    ctx.fillStyle = '#4ade80'; ctx.font = '700 15px Inter, sans-serif'; ctx.textAlign = 'center';
    ctx.fillText('Region E = 2 / 16 = 12.5%', rx + rw / 2, oy + cell * 4 + 44);
    ctx.restore();
  }

  function drawChipsPie(ctx, d, rx, ry, rw, rh, prog) {
    ctx.save();
    const raw = d.slices || [['Potato 70%', 70, '#fbbf24'], ['Oil 24%', 24, '#38bdf8'], ['Salt 3%', 3, '#34d399'], ['Spices 3%', 3, '#f43f5e']];
    const darks = { '#fbbf24': '#b45309', '#38bdf8': '#0369a1', '#10b981': '#047857', '#34d399': '#047857', '#f43f5e': '#9f1239', '#f59e0b': '#b45309', '#a855f7': '#6b21a8', '#475569': '#1e293b' };
    const slices3D = raw.map(s => [s[0], s[1], s[2], darks[s[2]] || '#0f172a']);
    pie3D(ctx, rx + rw / 2, ry + 195, 136, 78, 28, slices3D, prog);
    ctx.font = '700 13px Inter, sans-serif'; ctx.textAlign = 'center';
    raw.forEach((s, i) => {
      ctx.fillStyle = s[2];
      ctx.fillText(s[0], rx + 115 + (i % 2) * 230, ry + 335 + Math.floor(i / 2) * 24);
    });
    ctx.restore();
  }

  function drawNssChart(ctx, d, rx, ry, rw, rh, prog) {
    ctx.save();
    const groups = [['Teen', 24, 29], ['Twenties', 26, 37], ['Thirties', 14, 25], ['Forties', 7, 14], ['Seniors', 2, 4]];
    groups.forEach((g, i) => {
      const p = easeOut(clamp(prog * 1.5 - i * 0.12, 0, 1));
      if (p <= 0) return;
      ctx.globalAlpha = p;
      const yy = ry + 84 + i * 58, bx = rx + 100, bw = rw - 150;
      ctx.fillStyle = '#e2e8f0'; ctx.font = '700 13px Inter, sans-serif'; ctx.textAlign = 'right';
      ctx.fillText(g[0], bx - 12, yy + 22);
      isoBar3D(ctx, bx, yy, bw * (g[1] / 40) * p, 14, 8, '#38bdf8', '#bae6fd', '#0284c7');
      isoBar3D(ctx, bx, yy + 20, bw * (g[2] / 40) * p, 14, 8, '#f59e0b', '#fef08a', '#b45309');
    });
    ctx.fillStyle = '#38bdf8'; ctx.font = '700 13px Inter, sans-serif'; ctx.textAlign = 'left';
    ctx.fillText('Blue = Female  |  Amber = Male (NSS Round 79)', rx + 50, ry + rh - 22);
    ctx.restore();
  }

  function drawChessKnights(ctx, d, rx, ry, rw, rh, prog) {
    ctx.save();
    const ox = rx + 105, oy = ry + 82, sz = 36, p = easeOut(prog);
    ctx.globalAlpha = p;
    for (let r = 0; r < 8; r++) {
      for (let c = 0; c < 8; c++) {
        const x = ox + c * sz, y = oy + r * sz;
        ctx.fillStyle = (r + c) % 2 === 0 ? '#e2e8f0' : '#334155';
        ctx.fillRect(x, y, sz, sz);
        if (r === 0) {
          sphere3D(ctx, x + sz / 2, y + sz / 2, 11, '#fef08a', '#f59e0b', '#92400e');
        }
      }
    }
    ctx.fillStyle = '#4ade80'; ctx.font = '700 14px Inter, sans-serif'; ctx.textAlign = 'center';
    ctx.fillText('8 Knights on Row 1 (or any same-color squares) = 0 attacks!', rx + rw / 2, oy + 8 * sz + 26);
    ctx.restore();
  }

  // ===== 13 NEW CREATIVE 3D STORY VISUALIZERS =====
  function drawGrid10x10_3D(ctx, d, rx, ry, rw, rh, prog) {
    ctx.save();
    const p = easeOut(prog);
    const pct = clamp(d.pct || 50, 0, 100);
    const filled = Math.round(pct * p);
    const cols = 10, rows = 10;
    const cell = 31, ox = rx + rw / 2 - (cols * cell) / 2, oy = ry + 95;
    for (let r = 0; r < rows; r++) {
      for (let c = 0; c < cols; c++) {
        const idx = r * 10 + c;
        const x = ox + c * cell, y = oy + r * cell;
        const isOn = idx < filled;
        const cFront = isOn ? (d.col || '#10b981') : '#1e293b';
        const cTop = isOn ? (d.topCol || '#6ee7b7') : '#334155';
        const cSide = isOn ? (d.sideCol || '#047857') : '#0f172a';
        isoBar3D(ctx, x, y, cell - 5, cell - 7, isOn ? 8 : 3, cFront, cTop, cSide);
      }
    }
    ctx.fillStyle = '#fde047'; ctx.font = '800 22px Inter, sans-serif'; ctx.textAlign = 'center';
    ctx.fillText(`${Math.round(pct * p)} / 100  =  ${Math.round(pct * p)}%`, rx + rw / 2, oy + rows * cell + 34);
    if (d.note) {
      ctx.fillStyle = '#4ade80'; ctx.font = '700 14px Inter, sans-serif';
      ctx.fillText(d.note, rx + rw / 2, oy + rows * cell + 68);
    }
    ctx.restore();
  }

  function drawBuses3D(ctx, d, rx, ry, rw, rh, prog) {
    ctx.save();
    const p = easeOut(prog);
    const totalBuses = d.buses || 4;
    const seatsPerBus = d.seats || 54;
    const people = d.people || 204;
    const busW = 190, busH = 62, gapX = 24, gapY = 44;
    const startX = rx + rw / 2 - busW - gapX / 2, startY = ry + 110;
    let remPeople = Math.round(people * p);
    for (let b = 0; b < totalBuses; b++) {
      const col = b % 2, row = Math.floor(b / 2);
      const bx = startX + col * (busW + gapX), by = startY + row * (busH + gapY);
      const occ = Math.min(seatsPerBus, Math.max(0, remPeople));
      remPeople -= occ;
      const fillFrac = occ / seatsPerBus;
      isoBar3D(ctx, bx, by, busW, busH, 16, '#1e293b', '#475569', '#0f172a');
      if (fillFrac > 0) {
        isoBar3D(ctx, bx + 4, by + 12, (busW - 8) * fillFrac, busH - 22, 10, '#0284c7', '#7dd3fc', '#0369a1');
      }
      // 3D wheels
      sphere3D(ctx, bx + 36, by + busH + 8, 11, '#94a3b8', '#334155', '#0f172a');
      sphere3D(ctx, bx + busW - 36, by + busH + 8, 11, '#94a3b8', '#334155', '#0f172a');
      ctx.fillStyle = '#f8fafc'; ctx.font = '700 13px Inter, sans-serif'; ctx.textAlign = 'center';
      ctx.fillText(`Bus ${b + 1}: ${occ}/${seatsPerBus} seats`, bx + busW / 2, by - 20);
    }
    ctx.fillStyle = '#fbbf24'; ctx.font = '800 17px Inter, sans-serif'; ctx.textAlign = 'center';
    ctx.fillText(`${totalBuses} Buses = ${totalBuses * seatsPerBus} Seats | Vacant = ${totalBuses * seatsPerBus - people}`, rx + rw / 2, ry + 365);
    if (d.note) {
      ctx.fillStyle = '#4ade80'; ctx.font = '700 14px Inter, sans-serif';
      ctx.fillText(d.note, rx + rw / 2, ry + 402);
    }
    ctx.restore();
  }

  function drawCoinsStack3D(ctx, d, rx, ry, rw, rh, prog) {
    ctx.save();
    const stacks = d.stacks || [
      { lbl: 'Start', val: 100, col: '#38bdf8', top: '#bae6fd' },
      { lbl: 'After', val: 120, col: '#fbbf24', top: '#fef08a' }
    ];
    const n = stacks.length;
    const maxV = Math.max(...stacks.map(s => s.val), 1);
    const spacing = Math.min(130, (rw - 80) / n);
    const baseX = rx + rw / 2 - ((n - 1) * spacing) / 2;
    const baseY = ry + 410;
    stacks.forEach((st, idx) => {
      const p = easeOut(clamp(prog * 1.4 - idx * 0.16, 0, 1));
      const coins = Math.max(2, Math.round((st.val / maxV) * 14 * p));
      const cx = baseX + idx * spacing;
      for (let c = 0; c < coins; c++) {
        const cy = baseY - c * 15;
        ctx.fillStyle = st.side || '#92400e';
        ctx.beginPath(); ctx.ellipse(cx, cy + 5, 34, 11, 0, 0, Math.PI * 2); ctx.fill();
        ctx.fillStyle = st.col || '#fbbf24';
        ctx.beginPath(); ctx.ellipse(cx, cy, 34, 11, 0, 0, Math.PI * 2); ctx.fill();
        ctx.fillStyle = st.top || '#fef08a';
        ctx.beginPath(); ctx.ellipse(cx - 4, cy - 1, 24, 6, 0, 0, Math.PI * 2); ctx.fill();
      }
      ctx.fillStyle = '#e2e8f0'; ctx.font = '700 13px Inter, sans-serif'; ctx.textAlign = 'center';
      ctx.fillText(st.lbl, cx, baseY + 26);
      ctx.fillStyle = '#fde047'; ctx.font = '800 14px Inter, sans-serif';
      ctx.fillText(String(st.valLbl || st.val), cx, baseY - coins * 15 - 22);
    });
    if (d.note) {
      ctx.fillStyle = '#4ade80'; ctx.font = '700 14px Inter, sans-serif'; ctx.textAlign = 'center';
      ctx.fillText(d.note, rx + rw / 2, ry + rh - 24);
    }
    ctx.restore();
  }

  function drawPriceTag3D(ctx, d, rx, ry, rw, rh, prog) {
    ctx.save();
    const p = easeOut(prog);
    const cx = rx + rw / 2;
    // 3D hanging price tag plaque
    isoBar3D(ctx, cx - 155, ry + 115, 310 * p, 125, 22, '#0284c7', '#7dd3fc', '#0369a1');
    sphere3D(ctx, cx - 125, ry + 145, 11, '#fef08a', '#fbbf24', '#92400e');
    if (p > 0.3) {
      ctx.fillStyle = '#f8fafc'; ctx.font = '800 22px Inter, sans-serif'; ctx.textAlign = 'center';
      ctx.fillText(d.topLbl || 'Marked Price', cx, ry + 145);
      ctx.fillStyle = '#fde047'; ctx.font = '800 26px Inter, sans-serif';
      ctx.fillText(d.topVal || '₹100', cx, ry + 185);
    }
    // Discount / Tax 3D badge arrow
    if (p > 0.5) {
      isoBar3D(ctx, cx - 110, ry + 275, 220, 44, 14, d.midCol || '#ef4444', '#fca5a5', '#991b1b');
      ctx.fillStyle = '#ffffff'; ctx.font = '800 16px Inter, sans-serif'; ctx.textAlign = 'center';
      ctx.fillText(d.midLbl || '-20% Discount', cx, ry + 288);
    }
    // Final Selling / Bill 3D plaque
    if (p > 0.7) {
      isoBar3D(ctx, cx - 155, ry + 355, 310, 95, 20, '#059669', '#6ee7b7', '#065f46');
      ctx.fillStyle = '#ffffff'; ctx.font = '700 16px Inter, sans-serif'; ctx.textAlign = 'center';
      ctx.fillText(d.botLbl || 'Final Price', cx, ry + 372);
      ctx.fillStyle = '#fef08a'; ctx.font = '800 26px Inter, sans-serif';
      ctx.fillText(d.botVal || '₹80', cx, ry + 402);
    }
    if (d.note) {
      ctx.fillStyle = '#4ade80'; ctx.font = '700 14px Inter, sans-serif'; ctx.textAlign = 'center';
      ctx.fillText(d.note, cx, ry + rh - 24);
    }
    ctx.restore();
  }

  function drawTankGauge3D(ctx, d, rx, ry, rw, rh, prog) {
    ctx.save();
    const cx = rx + rw / 2 - 40, topY = ry + 100, bw = 150, bh = 250, er = 22;
    const p = easeOut(prog);
    const pct = clamp(d.pct || 60, 0, 100) / 100;
    const liqH = bh * pct * p;
    ctx.strokeStyle = 'rgba(148,163,184,0.55)'; ctx.lineWidth = 2.5;
    ctx.beginPath(); ctx.ellipse(cx, topY, bw / 2, er, 0, Math.PI, 0); ctx.stroke();
    if (liqH > 2) {
      const yBot = topY + bh, yTop = yBot - liqH;
      const g = ctx.createLinearGradient(cx - bw / 2, 0, cx + bw / 2, 0);
      g.addColorStop(0, d.sideCol || '#0369a1'); g.addColorStop(0.35, d.col || '#38bdf8'); g.addColorStop(1, '#0c4a6e');
      ctx.fillStyle = g;
      ctx.beginPath();
      ctx.moveTo(cx - bw / 2 + 2, yTop);
      ctx.lineTo(cx - bw / 2 + 2, yBot);
      ctx.ellipse(cx, yBot, bw / 2 - 2, er, 0, Math.PI, 0, true);
      ctx.lineTo(cx + bw / 2 - 2, yTop);
      ctx.closePath(); ctx.fill();
      ctx.fillStyle = d.topCol || '#bae6fd';
      ctx.beginPath(); ctx.ellipse(cx, yTop, bw / 2 - 2, er, 0, 0, Math.PI * 2); ctx.fill();
    }
    ctx.strokeStyle = '#cbd5e1'; ctx.lineWidth = 2.5;
    ctx.beginPath(); ctx.moveTo(cx - bw / 2, topY); ctx.lineTo(cx - bw / 2, topY + bh);
    ctx.ellipse(cx, topY + bh, bw / 2, er, 0, Math.PI, 0, true);
    ctx.lineTo(cx + bw / 2, topY); ctx.stroke();
    ctx.beginPath(); ctx.ellipse(cx, topY, bw / 2, er, 0, 0, Math.PI * 2); ctx.stroke();
    // Tick marks
    [0.25, 0.5, 0.75, 1].forEach(tk => {
      const ty = topY + bh - bh * tk;
      ctx.strokeStyle = 'rgba(255,255,255,0.4)'; ctx.lineWidth = 1.5;
      ctx.beginPath(); ctx.moveTo(cx + bw / 2 + 6, ty); ctx.lineTo(cx + bw / 2 + 18, ty); ctx.stroke();
      ctx.fillStyle = '#94a3b8'; ctx.font = '700 12px Inter, sans-serif'; ctx.textAlign = 'left';
      ctx.fillText(`${Math.round(tk * 100)}%`, cx + bw / 2 + 24, ty - 6);
    });
    ctx.fillStyle = '#fde047'; ctx.font = '800 18px Inter, sans-serif'; ctx.textAlign = 'center';
    ctx.fillText(d.valLbl || `${Math.round(pct * 100 * p)}% Filled`, rx + rw / 2, topY + bh + 44);
    if (d.note) {
      ctx.fillStyle = '#4ade80'; ctx.font = '700 14px Inter, sans-serif';
      ctx.fillText(d.note, rx + rw / 2, topY + bh + 76);
    }
    ctx.restore();
  }

  function drawScoreboard3D(ctx, d, rx, ry, rw, rh, prog) {
    ctx.save();
    const p = easeOut(prog);
    const items = d.items || [{ lbl: 'A', pct: 80, sub: '40/50', col: '#38bdf8' }, { lbl: 'B', pct: 85, sub: '17/20', col: '#10b981' }];
    items.forEach((it, i) => {
      const y = ry + 115 + i * 145;
      isoBar3D(ctx, rx + 40, y, rw - 95, 64, 16, '#0f172a', '#334155', '#020617');
      const fw = (rw - 115) * clamp((it.pct || 50) / 100, 0, 1) * p;
      isoBar3D(ctx, rx + 50, y + 16, fw, 32, 10, it.col || '#38bdf8', '#bae6fd', '#0369a1');
      ctx.fillStyle = '#f8fafc'; ctx.font = '800 16px Inter, sans-serif'; ctx.textAlign = 'left';
      ctx.fillText(`${it.lbl}: ${it.sub}`, rx + 44, y - 24);
      ctx.fillStyle = '#fde047'; ctx.font = '800 18px Inter, sans-serif'; ctx.textAlign = 'right';
      ctx.fillText(`${Math.round((it.pct || 0) * p)}%`, rx + rw - 50, y - 24);
    });
    if (d.note) {
      ctx.fillStyle = '#4ade80'; ctx.font = '700 14px Inter, sans-serif'; ctx.textAlign = 'center';
      ctx.fillText(d.note, rx + rw / 2, ry + rh - 24);
    }
    ctx.restore();
  }

  function drawForestTrees3D(ctx, d, rx, ry, rw, rh, prog) {
    ctx.save();
    const p = easeOut(prog);
    const stages = d.stages || [{ lbl: 'Year 0', val: 100 }, { lbl: 'Year 1', val: 110 }, { lbl: 'Year 2', val: 121 }];
    const maxV = Math.max(...stages.map(s => s.val), 1);
    const spacing = Math.min(135, (rw - 80) / stages.length);
    const baseX = rx + rw / 2 - ((stages.length - 1) * spacing) / 2;
    const baseY = ry + 390;
    stages.forEach((st, i) => {
      const sp = easeOut(clamp(prog * 1.4 - i * 0.16, 0, 1));
      const h = (st.val / maxV) * 180 * sp;
      const cx = baseX + i * spacing;
      // 3D trunk
      isoBar3D(ctx, cx - 8, baseY - 35, 16, 35, 8, '#78350f', '#b45309', '#451a03');
      // 3D foliage spheres
      if (h > 10) {
        sphere3D(ctx, cx, baseY - 35 - h * 0.35, 28 * sp + 8, '#86efac', '#10b981', '#064e3b');
        sphere3D(ctx, cx, baseY - 35 - h * 0.65, 22 * sp + 6, '#bbf7d0', '#34d399', '#065f46');
      }
      ctx.fillStyle = '#e2e8f0'; ctx.font = '700 13px Inter, sans-serif'; ctx.textAlign = 'center';
      ctx.fillText(st.lbl, cx, baseY + 22);
      ctx.fillStyle = '#fde047'; ctx.font = '800 14px Inter, sans-serif';
      ctx.fillText(String(st.valLbl || st.val), cx, baseY - 35 - h * 0.7 - 34);
    });
    if (d.note) {
      ctx.fillStyle = '#4ade80'; ctx.font = '700 14px Inter, sans-serif'; ctx.textAlign = 'center';
      ctx.fillText(d.note, rx + rw / 2, ry + rh - 24);
    }
    ctx.restore();
  }

  function drawClockDial3D(ctx, d, rx, ry, rw, rh, prog) {
    ctx.save();
    const cx = rx + rw / 2, cy = ry + 265, r = 135;
    const p = easeOut(prog);
    const pct = clamp(d.pct || 50, 0, 100);
    // 3D outer bezel
    ctx.fillStyle = '#0f172a';
    ctx.beginPath(); ctx.arc(cx, cy + 12, r + 14, 0, Math.PI * 2); ctx.fill();
    ctx.fillStyle = '#1e293b';
    ctx.beginPath(); ctx.arc(cx, cy, r + 12, 0, Math.PI * 2); ctx.fill();
    ctx.fillStyle = '#020617';
    ctx.beginPath(); ctx.arc(cx, cy, r - 6, 0, Math.PI * 2); ctx.fill();
    // Glowing arc
    const a0 = -Math.PI / 2;
    const a1 = a0 + (pct / 100) * Math.PI * 2 * p;
    ctx.strokeStyle = d.col || '#10b981'; ctx.lineWidth = 22; ctx.lineCap = 'round';
    ctx.beginPath(); ctx.arc(cx, cy, r - 24, a0, a1); ctx.stroke();
    // Center 3D hub + needle
    const nx = cx + Math.cos(a1) * (r - 32), ny = cy + Math.sin(a1) * (r - 32);
    ctx.strokeStyle = '#fbbf24'; ctx.lineWidth = 5;
    ctx.beginPath(); ctx.moveTo(cx, cy); ctx.lineTo(nx, ny); ctx.stroke();
    sphere3D(ctx, cx, cy, 16, '#fef08a', '#fbbf24', '#92400e');
    ctx.fillStyle = '#f8fafc'; ctx.font = '800 30px Inter, sans-serif'; ctx.textAlign = 'center';
    ctx.fillText(`${Math.round(pct * p)}%`, cx, cy + 56);
    if (d.note) {
      ctx.fillStyle = '#4ade80'; ctx.font = '700 14px Inter, sans-serif';
      ctx.fillText(d.note, cx, cy + r + 52);
    }
    ctx.restore();
  }

  function drawBrickWall3D(ctx, d, rx, ry, rw, rh, prog) {
    ctx.save();
    const p = easeOut(prog);
    const cols = d.cols || 6, rows = d.rows || 4;
    const filled = Math.round((d.fill || Math.round(cols * rows * 0.5)) * p);
    const bw = 56, bh = 34, ox = rx + rw / 2 - (cols * bw) / 2, oy = ry + 125;
    for (let r = 0; r < rows; r++) {
      for (let c = 0; c < cols; c++) {
        const idx = r * cols + c;
        const x = ox + c * bw + (r % 2 === 1 ? 12 : 0), y = oy + r * (bh + 8);
        const on = idx < filled;
        isoBar3D(ctx, x, y, bw - 6, bh - 4, on ? 12 : 5, on ? (d.col || '#f59e0b') : '#1e293b', on ? '#fde68a' : '#334155', on ? '#b45309' : '#0f172a');
      }
    }
    ctx.fillStyle = '#fde047'; ctx.font = '800 18px Inter, sans-serif'; ctx.textAlign = 'center';
    ctx.fillText(d.valLbl || `${filled} / ${cols * rows} Tiles`, rx + rw / 2, oy + rows * (bh + 8) + 42);
    if (d.note) {
      ctx.fillStyle = '#4ade80'; ctx.font = '700 14px Inter, sans-serif';
      ctx.fillText(d.note, rx + rw / 2, oy + rows * (bh + 8) + 74);
    }
    ctx.restore();
  }

  function drawScaleLever3D(ctx, d, rx, ry, rw, rh, prog) {
    ctx.save();
    const cx = rx + rw / 2, cy = ry + 260;
    const p = easeOut(prog);
    const tilt = (d.tilt || 0) * p; // radians
    // Fulcrum 3D pyramid
    isoBar3D(ctx, cx - 22, cy + 10, 44, 95, 16, '#475569', '#94a3b8', '#1e293b');
    ctx.save();
    ctx.translate(cx, cy);
    ctx.rotate(tilt);
    isoBar3D(ctx, -180, -10, 360, 16, 12, '#cbd5e1', '#f8fafc', '#64748b');
    // Left 3D block
    isoBar3D(ctx, -165, -72, 96, 60, 18, d.lCol || '#38bdf8', '#bae6fd', '#0284c7');
    ctx.fillStyle = '#ffffff'; ctx.font = '800 15px Inter, sans-serif'; ctx.textAlign = 'center';
    ctx.fillText(d.lLbl || 'Left', -117, -48);
    // Right 3D block
    isoBar3D(ctx, 69, -72, 96, 60, 18, d.rCol || '#10b981', '#6ee7b7', '#047857');
    ctx.fillStyle = '#ffffff';
    ctx.fillText(d.rLbl || 'Right', 117, -48);
    ctx.restore();
    if (d.note) {
      ctx.fillStyle = '#4ade80'; ctx.font = '700 15px Inter, sans-serif'; ctx.textAlign = 'center';
      ctx.fillText(d.note, cx, ry + rh - 30);
    }
    ctx.restore();
  }

  function drawBattery3D(ctx, d, rx, ry, rw, rh, prog) {
    ctx.save();
    const p = easeOut(prog);
    const cells = d.cells || 5, fillCells = d.fill || 3;
    const cw = 54, ch = 120, gap = 10;
    const totalW = cells * (cw + gap) - gap;
    const ox = rx + rw / 2 - totalW / 2, oy = ry + 180;
    for (let i = 0; i < cells; i++) {
      const on = i < Math.round(fillCells * p);
      isoBar3D(ctx, ox + i * (cw + gap), oy, cw, ch, 18, on ? (d.col || '#10b981') : '#1e293b', on ? '#6ee7b7' : '#334155', on ? '#047857' : '#0f172a');
      ctx.fillStyle = '#f8fafc'; ctx.font = '700 13px Inter, sans-serif'; ctx.textAlign = 'center';
      ctx.fillText(`${Math.round(100 / cells)}%`, ox + i * (cw + gap) + cw / 2, oy + ch + 28);
    }
    ctx.fillStyle = '#fde047'; ctx.font = '800 20px Inter, sans-serif'; ctx.textAlign = 'center';
    ctx.fillText(d.valLbl || `${fillCells}/${cells} = ${Math.round((fillCells / cells) * 100)}%`, rx + rw / 2, oy - 48);
    if (d.note) {
      ctx.fillStyle = '#4ade80'; ctx.font = '700 14px Inter, sans-serif';
      ctx.fillText(d.note, rx + rw / 2, oy + ch + 72);
    }
    ctx.restore();
  }

  function drawTrainCarriages3D(ctx, d, rx, ry, rw, rh, prog) {
    ctx.save();
    const p = easeOut(prog);
    const n = d.cars || 4, fill = d.fill || 3;
    const cw = Math.min(82, (rw - 90) / n - 10), ch = 58;
    const ox = rx + rw / 2 - (n * (cw + 12)) / 2, oy = ry + 200;
    for (let i = 0; i < n; i++) {
      const x = ox + i * (cw + 12);
      const on = i < Math.round(fill * p);
      isoBar3D(ctx, x, oy, cw, ch, 16, on ? (d.col || '#a855f7') : '#1e293b', on ? '#e9d5ff' : '#334155', on ? '#6b21a8' : '#0f172a');
      sphere3D(ctx, x + 16, oy + ch + 8, 8, '#cbd5e1', '#475569', '#0f172a');
      sphere3D(ctx, x + cw - 16, oy + ch + 8, 8, '#cbd5e1', '#475569', '#0f172a');
    }
    ctx.fillStyle = '#fde047'; ctx.font = '800 18px Inter, sans-serif'; ctx.textAlign = 'center';
    ctx.fillText(d.valLbl || `${fill} of ${n} Equal Parts`, rx + rw / 2, oy - 45);
    if (d.note) {
      ctx.fillStyle = '#4ade80'; ctx.font = '700 14px Inter, sans-serif';
      ctx.fillText(d.note, rx + rw / 2, oy + ch + 55);
    }
    ctx.restore();
  }

  function drawPyramidBlocks3D(ctx, d, rx, ry, rw, rh, prog) {
    ctx.save();
    const p = easeOut(prog);
    const steps = d.steps || [
      { lbl: 'Base: 100', w: 260, col: '#38bdf8' },
      { lbl: '+10% -> 110', w: 290, col: '#10b981' },
      { lbl: '+10% -> 121', w: 325, col: '#fbbf24' }
    ];
    steps.forEach((st, i) => {
      const sp = easeOut(clamp(prog * 1.4 - i * 0.16, 0, 1));
      const y = ry + 125 + i * 86;
      const bw = Math.min(rw - 100, st.w || 240) * sp;
      const bx = rx + rw / 2 - bw / 2;
      isoBar3D(ctx, bx, y, bw, 42, 16, st.col || '#38bdf8', '#e0f2fe', st.col2 || '#0284c7');
      ctx.fillStyle = '#ffffff'; ctx.font = '800 15px Inter, sans-serif'; ctx.textAlign = 'center';
      if (sp > 0.4) ctx.fillText(st.lbl, rx + rw / 2, y + 14);
    });
    if (d.note) {
      ctx.fillStyle = '#4ade80'; ctx.font = '700 14px Inter, sans-serif'; ctx.textAlign = 'center';
      ctx.fillText(d.note, rx + rw / 2, ry + rh - 24);
    }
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
      case 'paint_beaker':     drawPaintBeaker(ctx, d, rx, ry, rw, rh, prog); break;
      case 'bar_model_dual':   drawBarModelDual(ctx, d, rx, ry, rw, rh, prog); break;
      case 'fraction_bridge':  drawFractionBridge(ctx, d, rx, ry, rw, rh, prog); break;
      case 'marbles_jar':      drawMarblesJar(ctx, d, rx, ry, rw, rh, prog); break;
      case 'school_walk_grid': drawSchoolWalkGrid(ctx, d, rx, ry, rw, rh, prog); break;
      case 'race_track':       drawRaceTrack(ctx, d, rx, ry, rw, rh, prog); break;
      case 'balance_compare':  drawBalanceCompare(ctx, d, rx, ry, rw, rh, prog); break;
      case 'biscuit_cubes':    drawBiscuitCubes(ctx, d, rx, ry, rw, rh, prog); break;
      case 'world_pct':        drawWorldPct(ctx, d, rx, ry, rw, rh, prog); break;
      case 'biscuit_compare':  drawBiscuitCompare(ctx, d, rx, ry, rw, rh, prog); break;
      case 'fdp_trio':         drawFdpTrio(ctx, d, rx, ry, rw, rh, prog); break;
      case 'kanji_bowl':       drawKanjiBowl(ctx, d, rx, ry, rw, rh, prog); break;
      case 'highway':          drawHighway(ctx, d, rx, ry, rw, rh, prog); break;
      case 'shop_gauge':       drawShopGauge(ctx, d, rx, ry, rw, rh, prog); break;
      case 'wheat_sacks':      drawWheatSacks(ctx, d, rx, ry, rw, rh, prog); break;
      case 'test_compare':     drawTestCompare(ctx, d, rx, ry, rw, rh, prog); break;
      case 'kyc_packs':        drawKycPacks(ctx, d, rx, ry, rw, rh, prog); break;
      case 'supply_chain':     drawSupplyChain(ctx, d, rx, ry, rw, rh, prog); break;
      case 'gst_receipt':      drawGstReceipt(ctx, d, rx, ry, rw, rh, prog); break;
      case 'compound_bars':    drawCompoundBars(ctx, d, rx, ry, rw, rh, prog); break;
      case 'depreciation':     drawDepreciationCurve(ctx, d, rx, ry, rw, rh, prog); break;
      case 'cake_compare':     drawCakeCompare(ctx, d, rx, ry, rw, rh, prog); break;
      case 'dot_grid_e':       drawDotGridE(ctx, d, rx, ry, rw, rh, prog); break;
      case 'chips_pie':        drawChipsPie(ctx, d, rx, ry, rw, rh, prog); break;
      case 'nss_chart':        drawNssChart(ctx, d, rx, ry, rw, rh, prog); break;
      case 'chess_knights':    drawChessKnights(ctx, d, rx, ry, rw, rh, prog); break;
      case 'grid_10x10_3d':    drawGrid10x10_3D(ctx, d, rx, ry, rw, rh, prog); break;
      case 'buses_3d':         drawBuses3D(ctx, d, rx, ry, rw, rh, prog); break;
      case 'coins_stack_3d':   drawCoinsStack3D(ctx, d, rx, ry, rw, rh, prog); break;
      case 'price_tag_3d':     drawPriceTag3D(ctx, d, rx, ry, rw, rh, prog); break;
      case 'tank_gauge_3d':    drawTankGauge3D(ctx, d, rx, ry, rw, rh, prog); break;
      case 'scoreboard_3d':    drawScoreboard3D(ctx, d, rx, ry, rw, rh, prog); break;
      case 'forest_trees_3d':  drawForestTrees3D(ctx, d, rx, ry, rw, rh, prog); break;
      case 'clock_dial_3d':    drawClockDial3D(ctx, d, rx, ry, rw, rh, prog); break;
      case 'brick_wall_3d':    drawBrickWall3D(ctx, d, rx, ry, rw, rh, prog); break;
      case 'scale_lever_3d':   drawScaleLever3D(ctx, d, rx, ry, rw, rh, prog); break;
      case 'battery_3d':       drawBattery3D(ctx, d, rx, ry, rw, rh, prog); break;
      case 'train_carriages_3d': drawTrainCarriages3D(ctx, d, rx, ry, rw, rh, prog); break;
      case 'pyramid_blocks_3d': drawPyramidBlocks3D(ctx, d, rx, ry, rw, rh, prog); break;
      default:                 drawBarModelDual(ctx, d, rx, ry, rw, rh, prog); break;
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

    if (slide.q) {
      ctx.font = '700 16px Kalam, cursive';
      ctx.fillStyle = '#94a3b8';
      const qLines = wrapLines(ctx, slide.q, leftW);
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
        const tagW = r.tag ? 105 : 0;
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
      // Soft page-turn whoosh at slide transitions
      if (sfx && typeof sfx.whoosh === 'function') {
        for (const s of SLIDES) {
          if (s.t0 > 0.5) sfx.whoosh(s.t0, 0.25, 0.12);
        }
      }
    }
  };
})();
"""
