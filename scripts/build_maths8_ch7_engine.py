#!/usr/bin/env python3
"""Shared 1920x1080 Canvas Engine for Class 8 Maths • Chapter 7: Proportional Reasoning-1.
Pure #000000 black screen, ZERO card/box borders, unique question-specific 3D & animated
diagrams on every slide, bold readable numericals, live voice-synced handwriting.
"""

import json

JS_ENGINE = r"""
(function() {
const W = 1280, H = 720;

const MODE_COLORS = {
  CONCEPT:  { pill: '#10b981', text: '#052e16' },
  EXAMPLE:  { pill: '#38bdf8', text: '#082f49' },
  EXERCISE: { pill: '#f59e0b', text: '#451a03' },
  ACTIVITY: { pill: '#a855f7', text: '#2e1065' },
  SUMMARY:  { pill: '#fbbf24', text: '#451a03' },
};

function clamp(v, a, b) { return Math.max(a, Math.min(b, v)); }
function easeOut(u) { u = clamp(u, 0, 1); return 1 - Math.pow(1 - u, 3); }

function wrapText(ctx, text, maxW, font) {
  ctx.font = font;
  const words = String(text || '').split(/\s+/);
  const lines = [];
  let cur = '';
  for (const w of words) {
    const test = cur ? cur + ' ' + w : w;
    if (ctx.measureText(test).width <= maxW) {
      cur = test;
    } else {
      if (cur) lines.push(cur);
      cur = w;
    }
  }
  if (cur) lines.push(cur);
  return lines;
}

function drawPenDot(ctx, x, y) {
  ctx.save();
  ctx.fillStyle = 'rgba(251,191,36,0.28)';
  ctx.beginPath(); ctx.arc(x, y, 5.2, 0, Math.PI * 2); ctx.fill();
  ctx.fillStyle = '#fbbf24';
  ctx.beginPath(); ctx.arc(x, y, 2.2, 0, Math.PI * 2); ctx.fill();
  ctx.restore();
}

function drawTopBar(ctx, slide) {
  ctx.fillStyle = '#070b14';
  ctx.fillRect(0, 0, W, 46);
  ctx.strokeStyle = 'rgba(56,189,248,0.22)';
  ctx.lineWidth = 1;
  ctx.beginPath(); ctx.moveTo(0, 46); ctx.lineTo(W, 46); ctx.stroke();

  ctx.font = '700 13px Inter, sans-serif';
  ctx.fillStyle = '#e2e8f0';
  ctx.textBaseline = 'middle';
  ctx.textAlign = 'left';
  ctx.fillText(`CLASS 8 MATHS • CH 7 (PART ${PART_NUM}): ${PART_TITLE}`, 24, 23);

  const mode = (slide.mode || 'CONCEPT').toUpperCase();
  const mc = MODE_COLORS[mode] || MODE_COLORS.CONCEPT;
  ctx.font = '800 12px Inter, sans-serif';
  const mw = ctx.measureText(mode).width + 24;
  const sec = slide.sec || '';
  const sw = sec ? ctx.measureText(sec).width + 22 : 0;

  let rx = W - 20;
  if (sec) {
    rx -= sw;
    ctx.strokeStyle = 'rgba(148,163,184,0.35)';
    ctx.lineWidth = 1;
    ctx.beginPath(); ctx.roundRect(rx, 11, sw, 24, 6); ctx.stroke();
    ctx.fillStyle = '#cbd5e1';
    ctx.textAlign = 'center';
    ctx.fillText(sec, rx + sw / 2, 23);
    rx -= 10;
  }
  rx -= mw;
  ctx.fillStyle = mc.pill;
  ctx.beginPath(); ctx.roundRect(rx, 11, mw, 24, 6); ctx.fill();
  ctx.fillStyle = mc.text;
  ctx.textAlign = 'center';
  ctx.fillText(mode, rx + mw / 2, 23);
}

function drawWatermarks(ctx) {
  ctx.save();
  ctx.font = '800 62px Inter, sans-serif';
  ctx.fillStyle = 'rgba(255,255,255,0.04)';
  ctx.textAlign = 'center';
  ctx.textBaseline = 'middle';
  ctx.fillText('jhadekartik', W / 2, H / 2);

  ctx.font = '600 13px Inter, sans-serif';
  ctx.fillStyle = 'rgba(255,255,255,0.20)';
  ctx.textAlign = 'right';
  ctx.textBaseline = 'bottom';
  ctx.fillText('jhadekartik', W - 18, H - 14);
  ctx.restore();
}

function drawIsoBlock(ctx, x, y, w, h, depth, topCol, frontCol, sideCol, label, alpha) {
  ctx.save();
  ctx.globalAlpha = clamp(alpha, 0, 1);
  const dx = depth * 0.65, dy = -depth * 0.42;
  ctx.fillStyle = frontCol;
  ctx.fillRect(x, y, w, h);
  ctx.strokeStyle = 'rgba(255,255,255,0.35)';
  ctx.lineWidth = 1.2;
  ctx.strokeRect(x, y, w, h);

  ctx.fillStyle = topCol;
  ctx.beginPath();
  ctx.moveTo(x, y); ctx.lineTo(x + dx, y + dy);
  ctx.lineTo(x + w + dx, y + dy); ctx.lineTo(x + w, y);
  ctx.closePath(); ctx.fill(); ctx.stroke();

  ctx.fillStyle = sideCol;
  ctx.beginPath();
  ctx.moveTo(x + w, y); ctx.lineTo(x + w + dx, y + dy);
  ctx.lineTo(x + w + dx, y + h + dy); ctx.lineTo(x + w, y + h);
  ctx.closePath(); ctx.fill(); ctx.stroke();

  if (label) {
    ctx.fillStyle = '#ffffff';
    ctx.font = '700 14px Inter, sans-serif';
    ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
    ctx.fillText(label, x + w / 2, y + h / 2);
  }
  ctx.restore();
}

// 1. tiger_frames: Proportional vs Distorted Image Frames (A, B, C, D, E)
function drawTigerFrames(ctx, d, rx, ry, rw, rh, prog) {
  const frames = d.frames || [
    { lbl: 'A (60×40)', w: 120, h: 80, x: 40, y: 80, ok: true, sub: '3:2' },
    { lbl: 'C (30×20)', w: 60, h: 40, x: 200, y: 100, ok: true, sub: '3:2' },
    { lbl: 'D (90×60)', w: 180, h: 120, x: 295, y: 60, ok: true, sub: '3:2' },
    { lbl: 'B (40×20)', w: 80, h: 40, x: 70, y: 245, ok: false, sub: '2:1 (Stretched)' },
    { lbl: 'E (60×60)', w: 120, h: 120, x: 260, y: 220, ok: false, sub: '1:1 (Squished)' },
  ];
  frames.forEach((f, i) => {
    const u = easeOut((prog - i * 0.12) * 2.8);
    const fx = rx + f.x, fy = ry + f.y;
    const col = f.ok ? '#10b981' : '#f43f5e';
    ctx.save();
    ctx.globalAlpha = u;
    ctx.fillStyle = f.ok ? 'rgba(16,185,129,0.16)' : 'rgba(244,63,94,0.16)';
    ctx.fillRect(fx, fy, f.w, f.h);
    ctx.strokeStyle = col;
    ctx.lineWidth = 2;
    ctx.strokeRect(fx, fy, f.w, f.h);
    // Tiger-stripe motif inside
    ctx.strokeStyle = 'rgba(251,191,36,0.45)';
    ctx.lineWidth = 2;
    for (let sx = 12; sx < f.w - 8; sx += 16) {
      ctx.beginPath();
      ctx.moveTo(fx + sx, fy + 6);
      ctx.lineTo(fx + sx - 4, fy + f.h - 6);
      ctx.stroke();
    }
    ctx.fillStyle = '#f8fafc';
    ctx.font = '700 13px Inter, sans-serif';
    ctx.textAlign = 'center';
    ctx.fillText(f.lbl, fx + f.w / 2, fy + f.h + 18);
    ctx.fillStyle = col;
    ctx.font = '700 12px Inter, sans-serif';
    ctx.fillText(f.sub, fx + f.w / 2, fy + f.h + 35);
    ctx.restore();
  });
}

// 2. lemonade_glasses: Visual Glasses & Sugar Spoons
function drawLemonadeGlasses(ctx, d, rx, ry, rw, rh, prog) {
  const cx = rx + rw / 2;
  const drawGlass = (x, y, a) => {
    ctx.save(); ctx.globalAlpha = a;
    ctx.fillStyle = 'rgba(250,204,21,0.75)';
    ctx.beginPath();
    ctx.moveTo(x - 10, y - 16); ctx.lineTo(x + 10, y - 16);
    ctx.lineTo(x + 7, y + 14); ctx.lineTo(x - 7, y + 14);
    ctx.closePath(); ctx.fill();
    ctx.strokeStyle = '#e2e8f0'; ctx.lineWidth = 1.5; ctx.stroke();
    ctx.restore();
  };
  // Top group: 6 glasses -> 10 spoons
  for (let i = 0; i < 6; i++) drawGlass(rx + 65 + i * 34, ry + 105, easeOut((prog - i * 0.04) * 3));
  ctx.save();
  ctx.globalAlpha = easeOut((prog - 0.25) * 3);
  ctx.fillStyle = '#fde047'; ctx.font = '700 16px Inter, sans-serif'; ctx.textAlign = 'left';
  ctx.fillText('6 Glasses  →  10 Spoons Sugar', rx + 265, ry + 105);
  ctx.restore();

  // Arrow x3
  ctx.save();
  ctx.globalAlpha = easeOut((prog - 0.4) * 3);
  ctx.fillStyle = '#38bdf8'; ctx.font = '800 18px Inter, sans-serif'; ctx.textAlign = 'center';
  ctx.fillText('↓  × 3  (Same Sweetness Factor)  ↓', cx, ry + 185);
  ctx.restore();

  // Bottom group: 18 glasses (2 rows of 9) -> 30 spoons
  for (let r = 0; r < 2; r++) {
    for (let c = 0; c < 9; c++) {
      drawGlass(rx + 48 + c * 26, ry + 245 + r * 40, easeOut((prog - 0.5 - (r*9+c)*0.015) * 3));
    }
  }
  ctx.save();
  ctx.globalAlpha = easeOut((prog - 0.7) * 3);
  ctx.fillStyle = '#4ade80'; ctx.font = '800 17px Inter, sans-serif'; ctx.textAlign = 'left';
  ctx.fillText('18 Glasses  →  30 Spoons Sugar', rx + 275, ry + 265);
  ctx.restore();
}

// 3. compound_wall: Nitin (60 ft, 3 bags) vs Hari (40 ft, 2 bags)
function drawCompoundWall(ctx, d, rx, ry, rw, rh, prog) {
  const u1 = easeOut(prog * 2.5);
  const u2 = easeOut((prog - 0.3) * 2.5);
  drawIsoBlock(ctx, rx + 50, ry + 95, 270, 52, 18, 'rgba(245,158,11,0.5)', 'rgba(180,83,9,0.7)', 'rgba(120,53,15,0.8)', 'Nitin Wall: 60 ft  (3 Cement Bags)', u1);
  drawIsoBlock(ctx, rx + 50, ry + 215, 180, 52, 18, 'rgba(56,189,248,0.5)', 'rgba(2,132,199,0.7)', 'rgba(3,105,161,0.8)', 'Hari Wall: 40 ft  (2 Cement Bags)', u2);
  ctx.save();
  ctx.globalAlpha = easeOut((prog - 0.6) * 3);
  ctx.fillStyle = '#4ade80'; ctx.font = '800 17px Inter, sans-serif'; ctx.textAlign = 'center';
  ctx.fillText('60 : 3 = 20 : 1   AND   40 : 2 = 20 : 1', rx + rw / 2, ry + 340);
  ctx.fillStyle = '#fde047'; ctx.font = '600 15px Inter, sans-serif';
  ctx.fillText('Both walls are EQUALLY STRONG!', rx + rw / 2, ry + 372);
  ctx.restore();
}

// 4. coffee_cups: 3 Filter Coffee Cups (Regular, Stronger, Lighter)
function drawCoffeeCups(ctx, d, rx, ry, rw, rh, prog) {
  const cups = [
    { lbl: 'Regular', dec: 15, milk: 35, x: rx + 100, col: '#92400e' },
    { lbl: 'Stronger', dec: 20, milk: 30, x: rx + 255, col: '#451a03' },
    { lbl: 'Lighter', dec: 10, milk: 40, x: rx + 410, col: '#d97706' },
  ];
  cups.forEach((c, i) => {
    const u = easeOut((prog - i * 0.16) * 2.8);
    ctx.save(); ctx.globalAlpha = u;
    const cy = ry + 190;
    // Milk part
    ctx.fillStyle = '#f8fafc';
    ctx.fillRect(c.x - 36, cy - 80, 72, 80);
    // Decoction part (bottom)
    const dh = (c.dec / 50) * 80;
    ctx.fillStyle = c.col;
    ctx.fillRect(c.x - 36, cy - dh, 72, dh);
    ctx.strokeStyle = '#cbd5e1'; ctx.lineWidth = 2;
    ctx.strokeRect(c.x - 36, cy - 80, 72, 80);
    // Handle
    ctx.beginPath(); ctx.arc(c.x + 42, cy - 40, 14, -Math.PI/2, Math.PI/2); ctx.stroke();

    ctx.fillStyle = '#fbbf24'; ctx.font = '800 15px Inter, sans-serif'; ctx.textAlign = 'center';
    ctx.fillText(c.lbl, c.x, cy + 24);
    ctx.fillStyle = '#38bdf8'; ctx.font = '700 14px Inter, sans-serif';
    ctx.fillText(`${c.dec} : ${c.milk}`, c.x, cy + 46);
    ctx.restore();
  });
  ctx.save();
  ctx.globalAlpha = easeOut((prog - 0.65) * 3);
  ctx.fillStyle = '#4ade80'; ctx.font = '700 15px Inter, sans-serif'; ctx.textAlign = 'center';
  ctx.fillText('Regular = 3:7  |  > 3:7 Stronger  |  < 3:7 Lighter', rx + rw / 2, ry + 310);
  ctx.restore();
}

// 5. brick_wall: Actual Grey & Coloured Brick Wall Patterns (a) and (b)
function drawBrickWall(ctx, d, rx, ry, rw, rh, prog) {
  const variant = d.variant || 'a';
  const bw = 38, bh = 18;
  const ox = rx + 65, oy = ry + 110;
  if (variant === 'a') {
    // 3 rows of 10 bricks repeating block of 5: row0(2red,3grey), row1(2red,3grey), row2(1red,4grey) -> wait: 1 block = 3+2+1=6 red, 2+3+4=9 grey
    const pat = [
      [1,1,1,0,0],
      [0,1,1,0,0],
      [0,0,1,0,0],
    ];
    for (let r = 0; r < 3; r++) {
      for (let c = 0; c < 10; c++) {
        const isRed = pat[r][c % 5] === 1;
        const x = ox + c * bw + (r % 2) * (bw * 0.4);
        const y = oy + r * bh;
        ctx.save();
        ctx.globalAlpha = easeOut((prog - c * 0.04) * 3);
        ctx.fillStyle = isRed ? '#ef4444' : '#64748b';
        ctx.fillRect(x + 1, y + 1, bw - 2, bh - 2);
        ctx.restore();
      }
    }
    ctx.save(); ctx.globalAlpha = easeOut((prog - 0.6) * 3);
    ctx.fillStyle = '#fde047'; ctx.font = '700 16px Inter, sans-serif'; ctx.textAlign = 'center';
    ctx.fillText('1 Repeating Block: 9 Grey : 6 Red = 3 : 2', rx + rw / 2, oy + 120);
    ctx.restore();
  } else {
    // (b) 16 grey : 12 brown = 4 : 3
    const pat = [
      [0,1,1,0,0,0,0],
      [1,0,0,1,0,0,0],
      [1,0,0,1,0,0,0],
      [0,1,1,0,0,0,0],
    ];
    for (let r = 0; r < 4; r++) {
      for (let c = 0; c < 10; c++) {
        const isBr = pat[r][c % 7] === 1;
        const x = ox + c * bw + (r % 2) * (bw * 0.4);
        const y = oy + r * bh;
        ctx.save();
        ctx.globalAlpha = easeOut((prog - c * 0.04) * 3);
        ctx.fillStyle = isBr ? '#d97706' : '#64748b';
        ctx.fillRect(x + 1, y + 1, bw - 2, bh - 2);
        ctx.restore();
      }
    }
    ctx.save(); ctx.globalAlpha = easeOut((prog - 0.6) * 3);
    ctx.fillStyle = '#fde047'; ctx.font = '700 16px Inter, sans-serif'; ctx.textAlign = 'center';
    ctx.fillText('1 Repeating Block: 16 Grey : 12 Brown = 4 : 3', rx + rw / 2, oy + 135);
    ctx.restore();
  }
}

// 6. human_body: Proportional Human / Crane Figure
function drawHumanBody(ctx, d, rx, ry, rw, rh, prog) {
  const cx = rx + rw / 2;
  const u = easeOut(prog * 2.5);
  ctx.save(); ctx.globalAlpha = u;
  ctx.strokeStyle = '#38bdf8'; ctx.lineWidth = 3;
  // Head
  ctx.beginPath(); ctx.arc(cx, ry + 100, 22, 0, Math.PI * 2); ctx.stroke();
  // Torso
  ctx.fillStyle = 'rgba(16,185,129,0.35)';
  ctx.beginPath(); ctx.ellipse(cx, ry + 180, 24, 52, 0, 0, Math.PI * 2); ctx.fill(); ctx.stroke();
  // Arms
  ctx.beginPath(); ctx.moveTo(cx - 24, ry + 145); ctx.lineTo(cx - 75, ry + 205); ctx.stroke();
  ctx.beginPath(); ctx.moveTo(cx + 24, ry + 145); ctx.lineTo(cx + 75, ry + 205); ctx.stroke();
  // Legs
  ctx.beginPath(); ctx.moveTo(cx - 12, ry + 230); ctx.lineTo(cx - 22, ry + 320); ctx.stroke();
  ctx.beginPath(); ctx.moveTo(cx + 12, ry + 230); ctx.lineTo(cx + 22, ry + 320); ctx.stroke();

  ctx.fillStyle = '#fbbf24'; ctx.font = '700 15px Inter, sans-serif'; ctx.textAlign = 'center';
  ctx.fillText(d.note || 'Proportional Ratios = Realistic Scale!', cx, ry + 370);
  ctx.restore();
}

// 7. solar_orbit: Earth Orbiting Sun (940M km / 52 weeks)
function drawSolarOrbit(ctx, d, rx, ry, rw, rh, prog) {
  const cx = rx + rw / 2, cy = ry + 195;
  ctx.save();
  // Orbit ellipse
  ctx.strokeStyle = 'rgba(56,189,248,0.45)'; ctx.lineWidth = 2; ctx.setLineDash([6, 4]);
  ctx.beginPath(); ctx.ellipse(cx, cy, 175, 95, 0, 0, Math.PI * 2); ctx.stroke();
  ctx.setLineDash([]);
  // Sun
  ctx.fillStyle = '#fbbf24';
  ctx.beginPath(); ctx.arc(cx, cy, 34, 0, Math.PI * 2); ctx.fill();
  ctx.fillStyle = '#0f172a'; ctx.font = '800 13px Inter, sans-serif'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
  ctx.fillText('SUN', cx, cy);
  // Earth moving along orbit
  const ang = -Math.PI / 2 + prog * Math.PI * 2 * 0.85;
  const ex = cx + Math.cos(ang) * 175, ey = cy + Math.sin(ang) * 95;
  ctx.fillStyle = '#38bdf8';
  ctx.beginPath(); ctx.arc(ex, ey, 16, 0, Math.PI * 2); ctx.fill();
  ctx.fillStyle = '#4ade80'; ctx.font = '700 15px Inter, sans-serif';
  ctx.fillText('1 Year (52 wks) = 940,000,000 km', cx, cy + 145);
  ctx.fillStyle = '#fde047';
  ctx.fillText('1 Week ≈ 18,076,923 km', cx, cy + 175);
  ctx.restore();
}

// 8. house_floorplan: Mason's 2-Room House Floorplan (108 ft walls)
function drawHouseFloorplan(ctx, d, rx, ry, rw, rh, prog) {
  const ox = rx + 95, oy = ry + 95;
  const sc = 13; // 15 ft -> 195px, 12 ft -> 156px
  ctx.save();
  ctx.strokeStyle = '#38bdf8'; ctx.lineWidth = 4;
  ctx.globalAlpha = easeOut(prog * 2.5);
  // Top room: 15+9 = 24 ft wide? Wait: 9 + 15 = 24? In textbook: left 12ft, top 15ft, bottom-left 9ft, inner divider, bottom extension 6ft x 9ft
  ctx.strokeRect(ox, oy, 24 * sc * 0.65, 12 * sc); // main box
  // Inner dividing wall (12 ft)
  ctx.strokeStyle = '#fbbf24';
  ctx.beginPath(); ctx.moveTo(ox + 9 * sc * 0.65, oy); ctx.lineTo(ox + 9 * sc * 0.65, oy + 12 * sc); ctx.stroke();
  // Bottom extension (9 ft down, 6 ft wide)
  ctx.strokeStyle = '#38bdf8';
  ctx.strokeRect(ox + 9 * sc * 0.65, oy + 12 * sc, 6 * sc * 0.65, 9 * sc * 0.75);

  ctx.fillStyle = '#f8fafc'; ctx.font = '700 13px Inter, sans-serif'; ctx.textAlign = 'center';
  ctx.fillText('15 ft + 9 ft', ox + 120, oy - 14);
  ctx.fillText('12 ft', ox - 26, oy + 78);
  ctx.fillStyle = '#fbbf24';
  ctx.fillText('Inner 12 ft', ox + 9 * sc * 0.65, oy + 78);
  ctx.fillStyle = '#4ade80'; ctx.font = '800 15px Inter, sans-serif';
  ctx.fillText('Total Wall Length = 108 ft → 15,660 Bricks!', rx + rw / 2, ry + 375);
  ctx.restore();
}

// 9. speed_bike: Inverse Proportion (50 km/h vs 75 km/h)
function drawSpeedBike(ctx, d, rx, ry, rw, rh, prog) {
  const x0 = rx + 60, x1 = rx + rw - 60, y1 = ry + 135, y2 = ry + 235;
  ctx.save();
  ctx.strokeStyle = '#64748b'; ctx.lineWidth = 4;
  ctx.beginPath(); ctx.moveTo(x0, y1); ctx.lineTo(x1, y1); ctx.stroke();
  ctx.beginPath(); ctx.moveTo(x0, y2); ctx.lineTo(x1, y2); ctx.stroke();

  const p1 = x0 + (x1 - x0) * clamp(prog * 1.1, 0, 1);
  const p2 = x0 + (x1 - x0) * clamp(prog * 1.65, 0, 1);
  ctx.fillStyle = '#38bdf8'; ctx.beginPath(); ctx.arc(p1, y1, 12, 0, Math.PI * 2); ctx.fill();
  ctx.fillStyle = '#fbbf24'; ctx.beginPath(); ctx.arc(p2, y2, 12, 0, Math.PI * 2); ctx.fill();

  ctx.fillStyle = '#f8fafc'; ctx.font = '700 15px Inter, sans-serif'; ctx.textAlign = 'center';
  ctx.fillText('50 km/h → 2 hours (100 km)', rx + rw / 2, y1 - 24);
  ctx.fillText('75 km/h → 1 hr 20 min (Faster = LESS time!)', rx + rw / 2, y2 - 24);
  ctx.fillStyle = '#fb7185'; ctx.font = '800 16px Inter, sans-serif';
  ctx.fillText('INVERSE Proportion — NOT Rule of Three!', rx + rw / 2, y2 + 65);
  ctx.restore();
}

// 10. shampoo_bottles: Sachet vs Bottles
function drawShampooBottles(ctx, d, rx, ry, rw, rh, prog) {
  const items = [
    { lbl: 'Sachet', vol: '6 mL', pr: '₹2', w: 28, h: 38, col: '#a855f7' },
    { lbl: 'Small', vol: '180 mL', pr: '₹154', w: 42, h: 78, col: '#38bdf8' },
    { lbl: 'Medium', vol: '340 mL', pr: '₹276', w: 54, h: 108, col: '#10b981' },
    { lbl: 'Large', vol: '1000 mL', pr: '₹540', w: 70, h: 145, col: '#f59e0b' },
  ];
  const baseY = ry + 280;
  items.forEach((it, i) => {
    const u = easeOut((prog - i * 0.14) * 2.8);
    const x = rx + 85 + i * 105;
    drawIsoBlock(ctx, x - it.w/2, baseY - it.h, it.w, it.h, 14*u, it.col, it.col, '#1e293b', '', u);
    ctx.save(); ctx.globalAlpha = u;
    ctx.fillStyle = '#f8fafc'; ctx.font = '700 13px Inter, sans-serif'; ctx.textAlign = 'center';
    ctx.fillText(it.lbl, x, baseY + 22);
    ctx.fillStyle = '#fde047'; ctx.fillText(`${it.vol} | ${it.pr}`, x, baseY + 42);
    ctx.restore();
  });
}

// 11. counters_split: 12 split 3:1 or 42 split 4:3
function drawCountersSplit(ctx, d, rx, ry, rw, rh, prog) {
  const cx = rx + rw / 2;
  const left = d.left || 9, right = d.right || 3;
  const total = left + right;
  const cols = total <= 12 ? 4 : 7;
  const ox = cx - (cols * 32) / 2, oy = ry + 115;
  for (let i = 0; i < total; i++) {
    const r = Math.floor(i / cols), c = i % cols;
    const isL = i < left;
    ctx.save();
    ctx.globalAlpha = easeOut((prog - i * 0.015) * 3);
    ctx.fillStyle = isL ? '#38bdf8' : '#fbbf24';
    ctx.beginPath(); ctx.arc(ox + c * 32 + 16, oy + r * 32, 11, 0, Math.PI * 2); ctx.fill();
    ctx.restore();
  }
  ctx.save(); ctx.globalAlpha = easeOut((prog - 0.6) * 3);
  ctx.fillStyle = '#4ade80'; ctx.font = '800 16px Inter, sans-serif'; ctx.textAlign = 'center';
  ctx.fillText(d.note || `${left} : ${right}`, cx, oy + Math.ceil(total/cols) * 34 + 35);
  ctx.restore();
}

// 12. beaker_mix: Layered 3D Beakers / Buckets (Acid:Water, Paint, Rice:Dal)
function drawBeakerMix(ctx, d, rx, ry, rw, rh, prog) {
  const cx = rx + rw / 2;
  const layers = d.layers || [
    { lbl: 'Water (200 mL)', h: 150, col: 'rgba(56,189,248,0.65)' },
    { lbl: 'Acid (40 mL)', h: 30, col: 'rgba(244,63,94,0.75)' },
  ];
  const bw = 150, totalH = layers.reduce((s, l) => s + l.h, 0);
  let y = ry + 95;
  layers.forEach((l, i) => {
    const u = easeOut((prog - i * 0.2) * 2.5);
    drawIsoBlock(ctx, cx - bw / 2, y, bw, l.h, 20 * u, l.col, l.col, '#0f172a', l.lbl, u);
    y += l.h;
  });
  if (d.note) {
    ctx.save(); ctx.globalAlpha = easeOut((prog - 0.65) * 3);
    ctx.fillStyle = '#fde047'; ctx.font = '700 16px Inter, sans-serif'; ctx.textAlign = 'center';
    ctx.fillText(d.note, cx, y + 48);
    ctx.restore();
  }
}

// 13. city_density: 3D Bar Comparison (Delhi vs Mumbai)
function drawCityDensity(ctx, d, rx, ry, rw, rh, prog) {
  const baseY = ry + 300;
  const u1 = easeOut(prog * 2.5), u2 = easeOut((prog - 0.25) * 2.5);
  drawIsoBlock(ctx, rx + 110, baseY - 110 * u1, 95, 110 * u1, 24, '#38bdf8', '#0284c7', '#0369a1', '20,216/km²', u1);
  drawIsoBlock(ctx, rx + 295, baseY - 195 * u2, 95, 195 * u2, 24, '#f43f5e', '#e11d48', '#be123c', '36,364/km²', u2);
  ctx.save(); ctx.globalAlpha = easeOut((prog - 0.5) * 3);
  ctx.fillStyle = '#f8fafc'; ctx.font = '800 16px Inter, sans-serif'; ctx.textAlign = 'center';
  ctx.fillText('DELHI', rx + 157, baseY + 26);
  ctx.fillText('MUMBAI (More Crowded!)', rx + 342, baseY + 26);
  ctx.restore();
}

// 14. coin_alloy: 3D ₹10 Cupro-Nickel Coin Cutaway
function drawCoinAlloy(ctx, d, rx, ry, rw, rh, prog) {
  const cx = rx + rw / 2, cy = ry + 185, r = 95;
  const u = easeOut(prog * 2.5);
  ctx.save(); ctx.globalAlpha = u;
  // 3/4 Copper slice (270 deg)
  ctx.fillStyle = '#d97706';
  ctx.beginPath(); ctx.moveTo(cx, cy); ctx.arc(cx, cy, r, 0, Math.PI * 1.5); ctx.closePath(); ctx.fill();
  // 1/4 Nickel slice (90 deg)
  ctx.fillStyle = '#94a3b8';
  ctx.beginPath(); ctx.moveTo(cx, cy); ctx.arc(cx, cy, r, Math.PI * 1.5, Math.PI * 2); ctx.closePath(); ctx.fill();
  ctx.strokeStyle = '#ffffff'; ctx.lineWidth = 2; ctx.beginPath(); ctx.arc(cx, cy, r, 0, Math.PI * 2); ctx.stroke();

  ctx.fillStyle = '#ffffff'; ctx.font = '800 14px Inter, sans-serif'; ctx.textAlign = 'center';
  ctx.fillText('Copper (3 parts): 5.805 g = ₹5.26', cx, cy + 135);
  ctx.fillStyle = '#cbd5e1';
  ctx.fillText('Nickel (1 part): 1.935 g = ₹2.59  |  Total = ₹7.85', cx, cy + 162);
  ctx.restore();
}

// 15. tractor_oxen: Field Ploughing 4x Speed Comparison
function drawTractorOxen(ctx, d, rx, ry, rw, rh, prog) {
  const ox = rx + 65, w = 360;
  const pOx = clamp(prog * 0.4, 0, 1);
  const pTr = clamp(prog * 1.2, 0, 1);
  ctx.save();
  ctx.fillStyle = 'rgba(16,185,129,0.25)'; ctx.fillRect(ox, ry + 110, w * pOx, 38);
  ctx.strokeStyle = '#10b981'; ctx.strokeRect(ox, ry + 110, w, 38);
  ctx.fillStyle = '#f8fafc'; ctx.font = '700 15px Inter, sans-serif'; ctx.textAlign = 'center';
  ctx.fillText('Pair of Oxen: 6 hrs/acre × 20 = 120 hours', rx + rw / 2, ry + 92);

  ctx.fillStyle = 'rgba(251,191,36,0.35)'; ctx.fillRect(ox, ry + 220, w * pTr, 38);
  ctx.strokeStyle = '#fbbf24'; ctx.strokeRect(ox, ry + 220, w, 38);
  ctx.fillStyle = '#fde047';
  ctx.fillText('Tractor (4× faster): 1.5 hrs/acre × 20 = 30 hours', rx + rw / 2, ry + 202);
  ctx.restore();
}

// 16. binairo_grid: 6x6 Binairo / Takuzu Solved Grid
function drawBinairoGrid(ctx, d, rx, ry, rw, rh, prog) {
  const grid = d.grid || [
    '-||--|-',
  ];
  const rows = grid.length;
  const cell = 44;
  const ox = rx + (rw - rows * cell) / 2, oy = ry + 85;
  for (let r = 0; r < rows; r++) {
    for (let c = 0; c < rows; c++) {
      const ch = grid[r][c];
      const x = ox + c * cell, y = oy + r * cell;
      ctx.save();
      ctx.globalAlpha = easeOut((prog - (r * rows + c) * 0.015) * 3);
      ctx.strokeStyle = 'rgba(148,163,184,0.4)'; ctx.lineWidth = 1.2;
      ctx.strokeRect(x, y, cell, cell);
      ctx.strokeStyle = ch === '|' ? '#fb7185' : '#38bdf8';
      ctx.lineWidth = 3.5;
      ctx.beginPath();
      if (ch === '|') {
        ctx.moveTo(x + cell/2, y + 10); ctx.lineTo(x + cell/2, y + cell - 10);
      } else {
        ctx.moveTo(x + 10, y + cell/2); ctx.lineTo(x + cell - 10, y + cell/2);
      }
      ctx.stroke();
      ctx.restore();
    }
  }
  if (d.note) {
    ctx.save(); ctx.globalAlpha = easeOut((prog - 0.65) * 3);
    ctx.fillStyle = '#4ade80'; ctx.font = '700 14px Inter, sans-serif'; ctx.textAlign = 'center';
    ctx.fillText(d.note, rx + rw / 2, oy + rows * cell + 34);
    ctx.restore();
  }
}

// 17. ratio_bars: Custom Proportional Visual Bars (for remaining numerical/ratio questions)
function drawRatioBars(ctx, d, rx, ry, rw, rh, prog) {
  const bars = d.bars || [];
  let y = ry + 90;
  bars.forEach((b, i) => {
    const u = easeOut((prog - i * 0.16) * 2.5);
    const w = (b.w || 220) * u;
    drawIsoBlock(ctx, rx + 65, y, w, 34, 14 * u, b.col || '#38bdf8', b.col2 || '#0284c7', '#0f172a', '', u);
    ctx.save(); ctx.globalAlpha = u;
    ctx.fillStyle = '#f8fafc'; ctx.font = '700 14px Inter, sans-serif'; ctx.textAlign = 'left';
    ctx.fillText(b.lbl || '', rx + 65, y - 16);
    ctx.restore();
    y += 78;
  });
  if (d.note) {
    ctx.save(); ctx.globalAlpha = easeOut((prog - 0.65) * 3);
    ctx.fillStyle = '#fde047'; ctx.font = '700 15px Inter, sans-serif'; ctx.textAlign = 'center';
    ctx.fillText(d.note, rx + rw / 2, y + 14);
    ctx.restore();
  }
}

function drawHcfTileGrid(ctx, d, rx, ry, rw, rh, prog) {
  ctx.save();
  const colsA = 3, colsB = 4, rows = 6;
  const sz = 22, gap = 6;
  const startX = rx + 62, topY = ry + 84;
  ctx.font = '700 14px Inter, sans-serif';
  ctx.textAlign = 'center';
  ctx.fillStyle = '#38bdf8';
  ctx.fillText('18 = 6 × 3 (3 Groups)', startX + 1.5 * (sz + gap) - 3, topY - 22);
  ctx.fillStyle = '#fbbf24';
  ctx.fillText('24 = 6 × 4 (4 Groups)', startX + 190 + 2 * (sz + gap) - 3, topY - 22);
  for (let r = 0; r < rows; r++) {
    const p = clamp((prog * 1.4 - r * 0.08), 0, 1);
    if (p <= 0) continue;
    ctx.globalAlpha = p;
    for (let c = 0; c < colsA; c++) {
      const x = startX + c * (sz + gap), y = topY + r * (sz + gap);
      ctx.fillStyle = '#0284c7'; ctx.fillRect(x, y, sz, sz);
      ctx.fillStyle = '#38bdf8'; ctx.fillRect(x, y, sz, 4);
    }
    for (let c = 0; c < colsB; c++) {
      const x = startX + 190 + c * (sz + gap), y = topY + r * (sz + gap);
      ctx.fillStyle = '#d97706'; ctx.fillRect(x, y, sz, sz);
      ctx.fillStyle = '#fbbf24'; ctx.fillRect(x, y, sz, 4);
    }
  }
  ctx.globalAlpha = clamp((prog - 0.5) * 2, 0, 1);
  ctx.fillStyle = '#4ade80';
  ctx.font = '700 16px Inter, sans-serif';
  ctx.fillText('HCF = 6  ⇒  18 : 24 = 3 : 4', rx + rw / 2, topY + rows * (sz + gap) + 34);
  ctx.restore();
}

function drawProportionBalance(ctx, d, rx, ry, rw, rh, prog) {
  ctx.save();
  const cx = rx + rw / 2, cy = ry + 235;
  // Fulcrum triangle
  ctx.beginPath();
  ctx.moveTo(cx, cy); ctx.lineTo(cx - 28, cy + 54); ctx.lineTo(cx + 28, cy + 54); ctx.closePath();
  ctx.fillStyle = '#334155'; ctx.fill();
  ctx.strokeStyle = '#94a3b8'; ctx.lineWidth = 2; ctx.stroke();
  // Balanced horizontal beam
  const beamW = 310 * easeOut(clamp(prog * 1.6, 0, 1));
  ctx.strokeStyle = '#fbbf24'; ctx.lineWidth = 5;
  ctx.beginPath(); ctx.moveTo(cx - beamW / 2, cy); ctx.lineTo(cx + beamW / 2, cy); ctx.stroke();
  // Pans
  const lx = cx - 130, rxPan = cx + 130;
  [lx, rxPan].forEach((px, idx) => {
    ctx.strokeStyle = '#64748b'; ctx.lineWidth = 2;
    ctx.beginPath(); ctx.moveTo(px - 22, cy + 36); ctx.lineTo(px, cy); ctx.lineTo(px + 22, cy + 36); ctx.stroke();
    ctx.beginPath(); ctx.arc(px, cy + 38, 42, 0, Math.PI); ctx.strokeStyle = idx === 0 ? '#38bdf8' : '#34d399'; ctx.lineWidth = 3; ctx.stroke();
  });
  ctx.textAlign = 'center';
  ctx.font = '700 22px Kalam, cursive';
  ctx.fillStyle = '#38bdf8'; ctx.fillText('3 : 4', lx, cy - 22);
  ctx.fillStyle = '#34d399'; ctx.fillText('72 : 96', rxPan, cy - 22);
  // Multiplier bridge
  ctx.globalAlpha = clamp((prog - 0.3) * 2, 0, 1);
  ctx.strokeStyle = '#fde047'; ctx.setLineDash([5, 4]); ctx.lineWidth = 2;
  ctx.beginPath(); ctx.moveTo(lx + 15, cy - 55); ctx.quadraticCurveTo(cx, cy - 115, rxPan - 15, cy - 55); ctx.stroke();
  ctx.setLineDash([]);
  ctx.fillStyle = '#fde047'; ctx.font = '700 15px Inter, sans-serif';
  ctx.fillText('Both terms × 24', cx, cy - 95);
  ctx.fillStyle = '#4ade80';
  ctx.fillText('Cross Check: 3 × 96 = 288 = 4 × 72 ✓', cx, cy + 125);
  ctx.restore();
}

function drawAgeTimeline(ctx, d, rx, ry, rw, rh, prog) {
  ctx.save();
  const x0 = rx + 55, x1 = rx + rw - 55, y1 = ry + 135, y2 = ry + 250;
  const p = easeOut(clamp(prog * 1.3, 0, 1));
  const isUnknown = (d.title || '').includes('+x');
  const labels = isUnknown
    ? [['Neelima: 12 yrs', '12 + x = 24 (+12 yrs)', '#38bdf8'], ['Mother: 36 yrs', '36 + x = 48 (Ratio 1 : 2)', '#fbbf24']]
    : [['Neelima: 3 yrs', '3 + 9 = 12 yrs', '#38bdf8'], ['Mother: 27 yrs', '27 + 9 = 36 yrs', '#fbbf24']];
  [y1, y2].forEach((yy, i) => {
    const col = labels[i][2];
    ctx.strokeStyle = col; ctx.lineWidth = 4;
    ctx.beginPath(); ctx.moveTo(x0, yy); ctx.lineTo(x0 + (x1 - x0) * p, yy); ctx.stroke();
    ctx.fillStyle = col;
    ctx.beginPath(); ctx.arc(x0, yy, 9, 0, Math.PI * 2); ctx.fill();
    if (p > 0.6) {
      ctx.beginPath(); ctx.arc(x1, yy, 11, 0, Math.PI * 2); ctx.fill();
    }
    ctx.font = '700 15px Inter, sans-serif'; ctx.textAlign = 'left';
    ctx.fillStyle = '#f8fafc'; ctx.fillText(labels[i][0], x0, yy - 24);
    ctx.textAlign = 'right'; ctx.fillStyle = col; ctx.fillText(labels[i][1], x1, yy - 24);
  });
  ctx.globalAlpha = clamp((prog - 0.5) * 2, 0, 1);
  ctx.textAlign = 'center'; ctx.font = '700 15px Inter, sans-serif';
  ctx.fillStyle = isUnknown ? '#4ade80' : '#f87171';
  ctx.fillText(isUnknown ? 'Adding +12 to both: 24 : 48 = 1 : 2 ✓' : 'Adding +9 breaks ratio: 1:9 ≠ 1:3!', rx + rw / 2, ry + 340);
  ctx.restore();
}

function drawProportionCheck(ctx, d, rx, ry, rw, rh, prog) {
  ctx.save();
  const rows = [
    ['(i) 4:7  ::  12:21', 'Both 4:7', true],
    ['(ii) 8:3  vs  24:6', '8:3 ≠ 4:1', false],
    ['(iii) 7:12  vs  12:7', '7:12 ≠ 12:7', false],
    ['(iv) 21:6  ::  35:10', 'Both 7:2', true],
    ['(v) 4:6  vs  14:6', '2:3 ≠ 7:3', false],
    ['(vi) 24:8  ::  9:3', 'Both 3:1', true],
  ];
  rows.forEach((r, i) => {
    const p = clamp((prog * 1.6 - i * 0.12), 0, 1);
    if (p <= 0) return;
    ctx.globalAlpha = p;
    const yy = ry + 84 + i * 48;
    const col = r[2] ? '#34d399' : '#f87171';
    ctx.fillStyle = '#f8fafc'; ctx.font = '700 16px Kalam, cursive'; ctx.textAlign = 'left';
    ctx.fillText(r[0], rx + 42, yy);
    ctx.strokeStyle = col; ctx.lineWidth = 2;
    ctx.beginPath(); ctx.moveTo(rx + 235, yy + 10); ctx.lineTo(rx + 295, yy + 10); ctx.stroke();
    ctx.fillStyle = col; ctx.font = '700 15px Inter, sans-serif'; ctx.textAlign = 'left';
    ctx.fillText((r[2] ? '✓ ' : '✗ ') + r[1], rx + 305, yy + 2);
  });
  ctx.restore();
}

function drawMultiplierFan(ctx, d, rx, ry, rw, rh, prog) {
  ctx.save();
  const sx = rx + 95, cy = ry + 225;
  ctx.fillStyle = '#38bdf8';
  ctx.beginPath(); ctx.arc(sx, cy, 42, 0, Math.PI * 2); ctx.fill();
  ctx.fillStyle = '#000000'; ctx.font = '700 22px Kalam, cursive'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
  ctx.fillText('4 : 9', sx, cy);
  const targets = [['× 2', '8 : 18', '#34d399'], ['× 3', '12 : 27', '#fbbf24'], ['× 5', '20 : 45', '#a855f7'], ['× 10', '40 : 90', '#f472b6']];
  targets.forEach((t, i) => {
    const p = easeOut(clamp((prog * 1.5 - i * 0.14), 0, 1));
    if (p <= 0) return;
    const ty = ry + 95 + i * 82, tx = rx + rw - 115;
    ctx.globalAlpha = p;
    ctx.strokeStyle = t[2]; ctx.lineWidth = 3;
    ctx.beginPath(); ctx.moveTo(sx + 44, cy); ctx.lineTo(sx + 44 + (tx - sx - 90) * p, ty); ctx.stroke();
    ctx.fillStyle = t[2]; ctx.font = '700 14px Inter, sans-serif';
    ctx.fillText(t[0], (sx + tx) / 2 - 10, (cy + ty) / 2 - 12);
    ctx.font = '700 22px Kalam, cursive';
    ctx.fillText(t[1], tx, ty);
  });
  ctx.restore();
}

function drawGearReduction(ctx, d, rx, ry, rw, rh, prog) {
  ctx.save();
  const steps = [['18 : 24', 52, '#38bdf8', '÷ 2'], ['9 : 12', 40, '#fbbf24', '÷ 3'], ['3 : 4', 30, '#34d399', 'Simplest!']];
  steps.forEach((s, i) => {
    const p = clamp((prog * 1.5 - i * 0.2), 0, 1);
    if (p <= 0) return;
    ctx.globalAlpha = p;
    const cx = rx + 100 + i * 155, cy = ry + 205, rad = s[1];
    ctx.strokeStyle = s[2]; ctx.lineWidth = 4;
    ctx.beginPath(); ctx.arc(cx, cy, rad, 0, Math.PI * 2); ctx.stroke();
    for (let k = 0; k < 10; k++) {
      const a = k * (Math.PI * 2 / 10) + prog * (i % 2 === 0 ? 1 : -1);
      ctx.beginPath();
      ctx.moveTo(cx + Math.cos(a) * rad, cy + Math.sin(a) * rad);
      ctx.lineTo(cx + Math.cos(a) * (rad + 8), cy + Math.sin(a) * (rad + 8));
      ctx.stroke();
    }
    ctx.fillStyle = s[2]; ctx.font = '700 18px Kalam, cursive'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
    ctx.fillText(s[0], cx, cy);
    ctx.font = '700 14px Inter, sans-serif'; ctx.fillStyle = '#e2e8f0';
    ctx.fillText(s[3], cx, cy + rad + 28);
  });
  ctx.restore();
}

function drawTrairasikaCross(ctx, d, rx, ry, rw, rh, prog) {
  ctx.save();
  const lx = rx + 135, rx2 = rx + rw - 135, ty = ry + 135, by = ry + 265;
  ctx.textAlign = 'center';
  // 4 nodes
  const nodes = [
    [lx, ty, '120 Students', 'Pramana (a)', '#38bdf8'],
    [rx2, ty, '15 kg Rice', 'Phala (b)', '#fbbf24'],
    [lx, by, '80 Students', 'Ichchha (c)', '#34d399'],
    [rx2, by, 'x = 10 kg', 'Ichchhaphala (d)', '#4ade80'],
  ];
  nodes.forEach((n, idx) => {
    const p = clamp(prog * 1.6 - idx * 0.15, 0, 1);
    ctx.globalAlpha = p;
    ctx.fillStyle = n[4]; ctx.font = '700 13px Inter, sans-serif'; ctx.fillText(n[3], n[0], n[1] - 26);
    ctx.fillStyle = '#f8fafc'; ctx.font = '700 20px Kalam, cursive'; ctx.fillText(n[2], n[0], n[1]);
  });
  // Cross multiplication arrows
  const cp = easeOut(clamp((prog - 0.35) * 1.8, 0, 1));
  if (cp > 0) {
    ctx.globalAlpha = cp;
    ctx.strokeStyle = '#fde047'; ctx.lineWidth = 3;
    ctx.beginPath(); ctx.moveTo(lx + 45, ty + 14); ctx.lineTo(rx2 - 45, by - 14); ctx.stroke();
    ctx.strokeStyle = '#38bdf8';
    ctx.beginPath(); ctx.moveTo(rx2 - 45, ty + 14); ctx.lineTo(lx + 45, by - 14); ctx.stroke();
  }
  ctx.globalAlpha = clamp((prog - 0.6) * 2, 0, 1);
  ctx.fillStyle = '#fde047'; ctx.font = '700 16px Inter, sans-serif';
  ctx.fillText('a × d = b × c  ⇒  120x = 15 × 80  ⇒  x = 10 kg', rx + rw / 2, by + 68);
  ctx.restore();
}

function drawWeighingBags(ctx, d, rx, ry, rw, rh, prog) {
  ctx.save();
  const bags = [
    [rx + 145, '5 kg Bag', '₹350', '₹70 / kg ✓', '#34d399', 88],
    [rx + rw - 145, '3 kg Bag', '₹240', '₹80 / kg', '#f87171', 70],
  ];
  bags.forEach((b, i) => {
    const p = easeOut(clamp(prog * 1.4 - i * 0.2, 0, 1));
    ctx.globalAlpha = p;
    const x = b[0], y = ry + 185, s = b[5];
    // Sack silhouette
    ctx.fillStyle = b[4];
    ctx.beginPath();
    ctx.moveTo(x - s * 0.45, y + s * 0.7);
    ctx.quadraticCurveTo(x - s * 0.65, y, x - s * 0.25, y - s * 0.45);
    ctx.lineTo(x + s * 0.25, y - s * 0.45);
    ctx.quadraticCurveTo(x + s * 0.65, y, x + s * 0.45, y + s * 0.7);
    ctx.closePath(); ctx.fill();
    ctx.fillStyle = '#000000'; ctx.font = '700 17px Inter, sans-serif'; ctx.textAlign = 'center';
    ctx.fillText(b[1], x, y + 6);
    ctx.fillText(b[2], x, y + 30);
    ctx.fillStyle = b[4]; ctx.font = '700 16px Inter, sans-serif';
    ctx.fillText(b[3], x, y + s * 0.7 + 30);
  });
  ctx.globalAlpha = clamp((prog - 0.5) * 2, 0, 1);
  ctx.fillStyle = '#fde047'; ctx.font = '700 16px Inter, sans-serif'; ctx.textAlign = 'center';
  ctx.fillText('Unit Rate Comparison: ₹70/kg < ₹80/kg (5 kg pack is cheaper!)', rx + rw / 2, ry + 335);
  ctx.restore();
}

function drawRupeeNotesSplit(ctx, d, rx, ry, rw, rh, prog) {
  ctx.save();
  const startX = rx + 55, y = ry + 150;
  for (let i = 0; i < 5; i++) {
    const p = clamp(prog * 1.5 - i * 0.12, 0, 1);
    if (p <= 0) continue;
    ctx.globalAlpha = p;
    const x = startX + i * 82 + (i >= 2 ? 26 : 0);
    const col = i < 2 ? '#38bdf8' : '#fbbf24';
    ctx.fillStyle = col;
    ctx.fillRect(x, y, 68, 96);
    ctx.fillStyle = '#000000'; ctx.font = '700 14px Inter, sans-serif'; ctx.textAlign = 'center';
    ctx.fillText('₹900', x + 34, y + 52);
  }
  ctx.globalAlpha = clamp((prog - 0.45) * 2, 0, 1);
  ctx.textAlign = 'center'; ctx.font = '700 16px Inter, sans-serif';
  ctx.fillStyle = '#38bdf8'; ctx.fillText('2 Parts = ₹1,800', startX + 75, y + 130);
  ctx.fillStyle = '#fbbf24'; ctx.fillText('3 Parts = ₹2,700', startX + 305, y + 130);
  ctx.fillStyle = '#4ade80'; ctx.fillText('Total = 5 Parts = ₹4,500', rx + rw / 2, y + 175);
  ctx.restore();
}

function drawUnitRulerBridge(ctx, d, rx, ry, rw, rh, prog) {
  ctx.save();
  const units = [
    ['1 km', '1,000 m', '#38bdf8'],
    ['1 kg', '1,000 g', '#34d399'],
    ['1 Litre', '1,000 mL', '#fbbf24'],
    ['1 Hour', '60 min', '#a855f7'],
  ];
  units.forEach((u, i) => {
    const p = easeOut(clamp(prog * 1.5 - i * 0.15, 0, 1));
    if (p <= 0) return;
    ctx.globalAlpha = p;
    const yy = ry + 98 + i * 66;
    ctx.fillStyle = u[2]; ctx.font = '700 18px Kalam, cursive'; ctx.textAlign = 'right';
    ctx.fillText(u[0], rx + 145, yy);
    ctx.strokeStyle = u[2]; ctx.lineWidth = 4;
    ctx.beginPath(); ctx.moveTo(rx + 165, yy + 6); ctx.lineTo(rx + 165 + 170 * p, yy + 6); ctx.stroke();
    ctx.fillStyle = '#f8fafc'; ctx.textAlign = 'left';
    ctx.fillText('=  ' + u[1], rx + 350, yy);
  });
  ctx.restore();
}

function drawSchoolBuses(ctx, d, rx, ry, rw, rh, prog) {
  ctx.save();
  const labels = ['Bus 1: 54/54', 'Bus 2: 54/54', 'Bus 3: 54/54', 'Bus 4: 42 + 12 Vacant'];
  for (let i = 0; i < 4; i++) {
    const p = easeOut(clamp(prog * 1.5 - i * 0.15, 0, 1));
    if (p <= 0) continue;
    ctx.globalAlpha = p;
    const bx = rx + 58 + (i % 2) * 215, by = ry + 100 + Math.floor(i / 2) * 135;
    const col = i < 3 ? '#fbbf24' : '#34d399';
    // Bus body
    ctx.fillStyle = col;
    ctx.fillRect(bx, by, 175, 62);
    // Windows
    ctx.fillStyle = '#0f172a';
    for (let w = 0; w < 5; w++) ctx.fillRect(bx + 10 + w * 32, by + 10, 24, 20);
    // Wheels
    ctx.fillStyle = '#94a3b8';
    ctx.beginPath(); ctx.arc(bx + 36, by + 64, 11, 0, Math.PI * 2); ctx.fill();
    ctx.beginPath(); ctx.arc(bx + 138, by + 64, 11, 0, Math.PI * 2); ctx.fill();
    ctx.fillStyle = '#f8fafc'; ctx.font = '700 14px Inter, sans-serif'; ctx.textAlign = 'center';
    ctx.fillText(labels[i], bx + 88, by + 95);
  }
  ctx.globalAlpha = clamp((prog - 0.5) * 2, 0, 1);
  ctx.fillStyle = '#4ade80'; ctx.font = '700 15px Inter, sans-serif'; ctx.textAlign = 'center';
  ctx.fillText('204 ÷ 54 = 3 R 42  ⇒  4 Buses Needed (Not All Full!)', rx + rw / 2, ry + 355);
  ctx.restore();
}

function drawDensityCubes(ctx, d, rx, ry, rw, rh, prog) {
  ctx.save();
  const drawCube = (cx, cy, s, cTop, cLeft, cRight, lbl1, lbl2) => {
    const dh = s * 0.42;
    ctx.fillStyle = cTop;
    ctx.beginPath(); ctx.moveTo(cx, cy - s - dh); ctx.lineTo(cx + s, cy - s); ctx.lineTo(cx, cy - s + dh); ctx.lineTo(cx - s, cy - s); ctx.closePath(); ctx.fill();
    ctx.fillStyle = cLeft;
    ctx.beginPath(); ctx.moveTo(cx - s, cy - s); ctx.lineTo(cx, cy - s + dh); ctx.lineTo(cx, cy + dh); ctx.lineTo(cx - s, cy); ctx.closePath(); ctx.fill();
    ctx.fillStyle = cRight;
    ctx.beginPath(); ctx.moveTo(cx, cy - s + dh); ctx.lineTo(cx + s, cy - s); ctx.lineTo(cx + s, cy); ctx.lineTo(cx, cy + dh); ctx.closePath(); ctx.fill();
    ctx.fillStyle = '#f8fafc'; ctx.font = '700 16px Inter, sans-serif'; ctx.textAlign = 'center';
    ctx.fillText(lbl1, cx, cy + dh + 26);
    ctx.fillStyle = cTop; ctx.fillText(lbl2, cx, cy + dh + 50);
  };
  ctx.globalAlpha = easeOut(clamp(prog * 1.4, 0, 1));
  drawCube(rx + 150, ry + 235, 58, '#fbbf24', '#d97706', '#92400e', '1 Litre Gold', '19.3 kg');
  drawCube(rx + rw - 150, ry + 235, 58, '#38bdf8', '#0284c7', '#075985', '1 Litre Water', '1.0 kg');
  ctx.fillStyle = '#fde047'; ctx.font = '700 16px Inter, sans-serif'; ctx.textAlign = 'center';
  ctx.fillText('Gold is 19.3× heavier!  19.3 : 1 = 193 : 10', rx + rw / 2, ry + 345);
  ctx.restore();
}

function drawLandAcreGrid(ctx, d, rx, ry, rw, rh, prog) {
  ctx.save();
  const px = rx + 68, py = ry + 115, pw = 380, ph = 160;
  const p = easeOut(clamp(prog * 1.4, 0, 1));
  ctx.strokeStyle = '#38bdf8'; ctx.lineWidth = 3;
  ctx.strokeRect(px, py, pw * p, ph);
  // 2 full acres + 0.295 acre slice
  const w1 = pw * (43560 / 100000);
  if (p > 0.4) {
    ctx.fillStyle = 'rgba(16,185,129,0.28)'; ctx.fillRect(px, py, w1, ph);
    ctx.fillStyle = 'rgba(251,191,36,0.28)'; ctx.fillRect(px + w1, py, w1, ph);
    ctx.fillStyle = 'rgba(168,85,247,0.28)'; ctx.fillRect(px + 2 * w1, py, pw - 2 * w1, ph);
    ctx.strokeStyle = '#e2e8f0'; ctx.lineWidth = 2;
    ctx.beginPath(); ctx.moveTo(px + w1, py); ctx.lineTo(px + w1, py + ph); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(px + 2 * w1, py); ctx.lineTo(px + 2 * w1, py + ph); ctx.stroke();
  }
  ctx.fillStyle = '#f8fafc'; ctx.font = '700 14px Inter, sans-serif'; ctx.textAlign = 'center';
  ctx.fillText('1 Acre', px + w1 / 2, py + ph / 2);
  ctx.fillText('1 Acre', px + w1 * 1.5, py + ph / 2);
  ctx.fillText('0.3', px + 2 * w1 + (pw - 2 * w1) / 2, py + ph / 2);
  ctx.fillStyle = '#4ade80'; ctx.font = '700 16px Inter, sans-serif';
  ctx.fillText('100,000 ÷ 43,560 ≈ 2.30 Acres', rx + rw / 2, py + ph + 45);
  ctx.restore();
}

function drawWaterTapBucket(ctx, d, rx, ry, rw, rh, prog) {
  ctx.save();
  const cx = rx + rw / 2, by = ry + 195;
  // Tap pipe
  ctx.fillStyle = '#94a3b8';
  ctx.fillRect(cx - 80, ry + 95, 85, 18);
  ctx.fillRect(cx - 5, ry + 95, 18, 34);
  // Flowing water stream
  ctx.fillStyle = '#38bdf8';
  ctx.fillRect(cx + 1, ry + 129, 6, 75 * clamp(prog * 2, 0, 1));
  // Bucket
  ctx.strokeStyle = '#38bdf8'; ctx.lineWidth = 3;
  ctx.beginPath();
  ctx.moveTo(cx - 65, by); ctx.lineTo(cx - 48, by + 115);
  ctx.lineTo(cx + 48, by + 115); ctx.lineTo(cx + 65, by);
  ctx.stroke();
  const fillH = 100 * easeOut(prog);
  ctx.fillStyle = 'rgba(56,189,248,0.45)';
  ctx.fillRect(cx - 46, by + 113 - fillH, 92, fillH);
  ctx.fillStyle = '#fde047'; ctx.font = '700 16px Inter, sans-serif'; ctx.textAlign = 'center';
  ctx.fillText('500 mL in 15 s  ⇒  10,000 mL (10 L) in 300 s = 5 min', cx, by + 150);
  ctx.restore();
}

function drawDiagram(ctx, slide, rx, ry, rw, rh, prog) {
  const d = slide.diag || {};
  if (d.title) {
    ctx.save();
    ctx.fillStyle = '#38bdf8';
    ctx.font = '700 16px Inter, sans-serif';
    ctx.textAlign = 'center'; ctx.textBaseline = 'top';
    ctx.fillText(d.title, rx + rw / 2, ry + 12);
    ctx.restore();
  }
  switch (d.type) {
    case 'tiger_frames':      drawTigerFrames(ctx, d, rx, ry, rw, rh, prog); break;
    case 'lemonade_glasses':  drawLemonadeGlasses(ctx, d, rx, ry, rw, rh, prog); break;
    case 'compound_wall':     drawCompoundWall(ctx, d, rx, ry, rw, rh, prog); break;
    case 'coffee_cups':       drawCoffeeCups(ctx, d, rx, ry, rw, rh, prog); break;
    case 'brick_wall':        drawBrickWall(ctx, d, rx, ry, rw, rh, prog); break;
    case 'human_body':        drawHumanBody(ctx, d, rx, ry, rw, rh, prog); break;
    case 'solar_orbit':       drawSolarOrbit(ctx, d, rx, ry, rw, rh, prog); break;
    case 'house_floorplan':   drawHouseFloorplan(ctx, d, rx, ry, rw, rh, prog); break;
    case 'speed_bike':        drawSpeedBike(ctx, d, rx, ry, rw, rh, prog); break;
    case 'shampoo_bottles':   drawShampooBottles(ctx, d, rx, ry, rw, rh, prog); break;
    case 'counters_split':    drawCountersSplit(ctx, d, rx, ry, rw, rh, prog); break;
    case 'beaker_mix':        drawBeakerMix(ctx, d, rx, ry, rw, rh, prog); break;
    case 'city_density':      drawCityDensity(ctx, d, rx, ry, rw, rh, prog); break;
    case 'coin_alloy':        drawCoinAlloy(ctx, d, rx, ry, rw, rh, prog); break;
    case 'tractor_oxen':      drawTractorOxen(ctx, d, rx, ry, rw, rh, prog); break;
    case 'binairo_grid':      drawBinairoGrid(ctx, d, rx, ry, rw, rh, prog); break;
    case 'hcf_tile_grid':     drawHcfTileGrid(ctx, d, rx, ry, rw, rh, prog); break;
    case 'proportion_balance':drawProportionBalance(ctx, d, rx, ry, rw, rh, prog); break;
    case 'age_timeline':      drawAgeTimeline(ctx, d, rx, ry, rw, rh, prog); break;
    case 'proportion_check':  drawProportionCheck(ctx, d, rx, ry, rw, rh, prog); break;
    case 'multiplier_fan':    drawMultiplierFan(ctx, d, rx, ry, rw, rh, prog); break;
    case 'gear_reduction':    drawGearReduction(ctx, d, rx, ry, rw, rh, prog); break;
    case 'trairasika_cross':  drawTrairasikaCross(ctx, d, rx, ry, rw, rh, prog); break;
    case 'weighing_bags':     drawWeighingBags(ctx, d, rx, ry, rw, rh, prog); break;
    case 'rupee_notes_split': drawRupeeNotesSplit(ctx, d, rx, ry, rw, rh, prog); break;
    case 'unit_ruler_bridge': drawUnitRulerBridge(ctx, d, rx, ry, rw, rh, prog); break;
    case 'school_buses':      drawSchoolBuses(ctx, d, rx, ry, rw, rh, prog); break;
    case 'density_cubes':     drawDensityCubes(ctx, d, rx, ry, rw, rh, prog); break;
    case 'land_acre_grid':    drawLandAcreGrid(ctx, d, rx, ry, rw, rh, prog); break;
    case 'water_tap_bucket':  drawWaterTapBucket(ctx, d, rx, ry, rw, rh, prog); break;
    default:                  drawRatioBars(ctx, d, rx, ry, rw, rh, prog); break;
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
  ctx.textBaseline = 'top'; ctx.textAlign = 'left';
  for (const tl of wrapText(ctx, slide.title || '', leftW, '700 22px Kalam, cursive')) {
    ctx.fillText(tl, leftX, y); y += 28;
  }

  if (slide.sub) {
    y += 2;
    ctx.font = '600 16px Kalam, cursive';
    ctx.fillStyle = '#94a3b8';
    for (const sl of wrapText(ctx, slide.sub, leftW, '600 16px Kalam, cursive')) {
      ctx.fillText(sl, leftX, y); y += 21;
    }
  }
  y += 10;

  const rows = slide.rows || [];
  let sz = 21;
  let renderedLayout = [];
  for (; sz >= 15; sz--) {
    const lh = Math.round(sz * 1.38);
    let ty = y;
    const layout = [];
    for (const r of rows) {
      const lbl = r.lbl || '';
      let textX = leftX;
      if (lbl) {
        ctx.font = '800 12px Inter, sans-serif';
        textX = leftX + ctx.measureText(lbl).width + 12;
      }
      const lines = wrapText(ctx, r.text || '', leftW - (textX - leftX), `600 ${sz}px Kalam, cursive`);
      layout.push({ r, ty, textX, lines, lh });
      ty += lines.length * lh + 8;
    }
    if (ty <= H - 20 || sz === 15) { renderedLayout = layout; break; }
  }

  for (const item of renderedLayout) {
    const { r, ty, textX, lines, lh } = item;
    if (t < r.t0) continue;
    const dur = Math.max(0.45, (r.t1 - r.t0) * 0.92);
    const p = clamp((t - r.t0) / dur, 0, 1);

    if (r.lbl) {
      ctx.font = '800 12px Inter, sans-serif';
      ctx.fillStyle = r.lblColor || '#38bdf8';
      ctx.textAlign = 'left'; ctx.textBaseline = 'top';
      ctx.fillText(r.lbl, leftX, ty + 4);
    }

    const totalChars = lines.reduce((s, l) => s + l.length, 0);
    let charsToDraw = Math.floor(totalChars * p);
    let dotX = textX, dotY = ty + lh * 0.5;

    ctx.font = `600 ${sz}px Kalam, cursive`;
    ctx.fillStyle = r.color || '#f8fafc';
    ctx.textAlign = 'left'; ctx.textBaseline = 'top';

    lines.forEach((ln, li) => {
      if (charsToDraw <= 0) return;
      const take = Math.min(ln.length, charsToDraw);
      const sub = ln.slice(0, take);
      const ly = ty + li * lh;
      ctx.fillText(sub, textX, ly);
      dotX = textX + ctx.measureText(sub).width + 3;
      dotY = ly + lh * 0.45;
      charsToDraw -= take;
    });

    if (p > 0 && p < 0.995) drawPenDot(ctx, dotX, dotY);
  }

  if (hasDiag) {
    ctx.save();
    ctx.strokeStyle = 'rgba(148,163,184,0.28)';
    ctx.lineWidth = 1.5;
    ctx.setLineDash([6, 6]);
    ctx.beginPath(); ctx.moveTo(724, 58); ctx.lineTo(724, H - 18); ctx.stroke();
    ctx.restore();

    const sDur = Math.max(1.0, (slide.t1 - slide.t0) * 0.65);
    const dProg = clamp((t - slide.t0) / sDur, 0, 1);
    drawDiagram(ctx, slide, 742, 60, 514, H - 80, dProg);
  }
}

function renderFrame(ctx, t) {
  let active = SLIDES[SLIDES.length - 1];
  for (const s of SLIDES) {
    if (t >= s.t0 && t < s.t1) { active = s; break; }
  }
  drawSlide(ctx, active, t);
}

window.EDIT = {
  D: TOTAL_DUR,
  SPANS: [[0, TOTAL_DUR]],
  draw: renderFrame,
  score: function () { return 0; }
};
})();
"""

def make_story_js(slides, total_dur, part_title, part_num):
    return (
        f"const PART_TITLE = {json.dumps(part_title)};\n"
        f"const PART_NUM = {part_num};\n"
        f"const SLIDES = {json.dumps(slides, ensure_ascii=False, indent=2)};\n"
        f"const TOTAL_DUR = {total_dur:.3f};\n"
        + JS_ENGINE
    )
