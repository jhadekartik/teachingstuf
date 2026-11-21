#!/usr/bin/env python3
"""Shared 1920x1080 Canvas Engine for Class 8 Maths Chapter 6: We Distribute, Yet Things Multiply.
Pure #000000 black screen, zero card/box borders, 3D isometric & animated visuals on every slide,
live voice-synced handwriting, horizontal centered watermark + bottom-right watermark.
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
  const leftLabel = `CLASS 8 MATHS • CH 6 (PART ${PART_NUM}): ${PART_TITLE}`;
  ctx.fillText(leftLabel, 24, 23);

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
    ctx.beginPath();
    ctx.roundRect(rx, 11, sw, 24, 6);
    ctx.stroke();
    ctx.fillStyle = '#cbd5e1';
    ctx.textAlign = 'center';
    ctx.fillText(sec, rx + sw / 2, 23);
    rx -= 10;
  }

  rx -= mw;
  ctx.fillStyle = mc.pill;
  ctx.beginPath();
  ctx.roundRect(rx, 11, mw, 24, 6);
  ctx.fill();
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

// =========================================================================
// 3D ISOMETRIC & ANIMATED DIAGRAM RENDERERS (PURE #000000, ZERO CARD BOXES)
// =========================================================================

// Helper: draw 3D isometric extruded block (top, front, right faces)
function drawIsoBlock(ctx, x, y, w, h, depth, topCol, frontCol, sideCol, label, subLabel, alpha) {
  ctx.save();
  ctx.globalAlpha = clamp(alpha, 0, 1);
  const dx = depth * 0.68;
  const dy = -depth * 0.45;

  // Front face
  ctx.fillStyle = frontCol;
  ctx.fillRect(x, y, w, h);
  ctx.strokeStyle = 'rgba(255,255,255,0.35)';
  ctx.lineWidth = 1.3;
  ctx.strokeRect(x, y, w, h);

  // Top face
  ctx.fillStyle = topCol;
  ctx.beginPath();
  ctx.moveTo(x, y);
  ctx.lineTo(x + dx, y + dy);
  ctx.lineTo(x + w + dx, y + dy);
  ctx.lineTo(x + w, y);
  ctx.closePath();
  ctx.fill();
  ctx.stroke();

  // Right side face
  ctx.fillStyle = sideCol;
  ctx.beginPath();
  ctx.moveTo(x + w, y);
  ctx.lineTo(x + w + dx, y + dy);
  ctx.lineTo(x + w + dx, y + h + dy);
  ctx.lineTo(x + w, y + h);
  ctx.closePath();
  ctx.fill();
  ctx.stroke();

  if (label) {
    ctx.fillStyle = '#ffffff';
    ctx.textAlign = 'center';
    ctx.textBaseline = 'middle';
    ctx.font = '700 15px Inter, sans-serif';
    ctx.fillText(label, x + w / 2, y + h / 2 - (subLabel ? 8 : 0));
  }
  if (subLabel) {
    ctx.fillStyle = '#fde047';
    ctx.font = '600 12px Inter, sans-serif';
    ctx.fillText(subLabel, x + w / 2, y + h / 2 + 11);
  }
  ctx.restore();
}

// Helper: draw 3D isometric cube
function drawIsoCube(ctx, cx, cy, sz, colTop, colLeft, colRight, label, alpha) {
  ctx.save();
  ctx.globalAlpha = clamp(alpha, 0, 1);
  const dx = sz * 0.866;
  const dy = sz * 0.5;

  // Top
  ctx.fillStyle = colTop;
  ctx.beginPath();
  ctx.moveTo(cx, cy - sz);
  ctx.lineTo(cx + dx, cy - dy);
  ctx.lineTo(cx, cy);
  ctx.lineTo(cx - dx, cy - dy);
  ctx.closePath();
  ctx.fill();
  ctx.strokeStyle = 'rgba(255,255,255,0.4)';
  ctx.lineWidth = 1.2;
  ctx.stroke();

  // Left
  ctx.fillStyle = colLeft;
  ctx.beginPath();
  ctx.moveTo(cx - dx, cy - dy);
  ctx.lineTo(cx, cy);
  ctx.lineTo(cx, cy + sz);
  ctx.lineTo(cx - dx, cy + dy);
  ctx.closePath();
  ctx.fill();
  ctx.stroke();

  // Right
  ctx.fillStyle = colRight;
  ctx.beginPath();
  ctx.moveTo(cx + dx, cy - dy);
  ctx.lineTo(cx, cy);
  ctx.lineTo(cx, cy + sz);
  ctx.lineTo(cx + dx, cy + dy);
  ctx.closePath();
  ctx.fill();
  ctx.stroke();

  if (label) {
    ctx.fillStyle = '#ffffff';
    ctx.font = '700 13px Inter, sans-serif';
    ctx.textAlign = 'center';
    ctx.textBaseline = 'middle';
    ctx.fillText(label, cx, cy - sz * 0.5);
  }
  ctx.restore();
}

// 1. area3d: 3D Extruded Area Model (2x2 or 1x2 or 1x3 blocks)
function drawArea3D(ctx, d, rx, ry, rw, rh, prog) {
  const blocks = d.blocks || [];
  const cols = d.cols || ['a', 'b'];
  const rows = d.rows || ['a', 'b'];
  const colW = d.colW || (cols.length === 3 ? [110, 95, 85] : [175, 115]);
  const rowH = d.rowH || (rows.length === 1 ? [150] : [155, 105]);
  const totalW = colW.reduce((s, v) => s + v, 0);
  const totalH = rowH.reduce((s, v) => s + v, 0);
  const ox = rx + (rw - totalW) / 2 - 12;
  const oy = ry + 78;

  // Top column headers
  let cx = ox;
  ctx.textAlign = 'center';
  ctx.textBaseline = 'middle';
  for (let c = 0; c < cols.length; c++) {
    const a = easeOut((prog - c * 0.08) * 3);
    ctx.save();
    ctx.globalAlpha = a;
    ctx.fillStyle = '#38bdf8';
    ctx.font = '700 15px Inter, sans-serif';
    ctx.fillText(cols[c], cx + colW[c] / 2, oy - 22);
    ctx.restore();
    cx += colW[c];
  }

  // Left row headers
  let cy = oy;
  for (let r = 0; r < rows.length; r++) {
    const a = easeOut((prog - r * 0.08) * 3);
    ctx.save();
    ctx.globalAlpha = a;
    ctx.fillStyle = '#fbbf24';
    ctx.font = '700 15px Inter, sans-serif';
    ctx.textAlign = 'right';
    ctx.fillText(rows[r], ox - 14, cy + rowH[r] / 2);
    ctx.restore();
    cy += rowH[r];
  }

  // Draw 3D blocks
  const palette = [
    ['rgba(56,189,248,0.48)', 'rgba(14,116,144,0.62)', 'rgba(8,51,68,0.72)'],
    ['rgba(16,185,129,0.48)', 'rgba(4,120,87,0.62)', 'rgba(6,78,59,0.72)'],
    ['rgba(245,158,11,0.48)', 'rgba(180,83,9,0.62)', 'rgba(120,53,15,0.72)'],
    ['rgba(168,85,247,0.48)', 'rgba(107,33,168,0.62)', 'rgba(59,7,100,0.72)'],
  ];

  let idx = 0;
  cy = oy;
  for (let r = 0; r < rows.length; r++) {
    cx = ox;
    for (let c = 0; c < cols.length; c++) {
      const b = blocks[idx] || { label: '' };
      const u = easeOut((prog - 0.12 - idx * 0.14) * 2.5);
      const pal = palette[idx % palette.length];
      const depth = 20 * u;
      drawIsoBlock(ctx, cx + 2, cy + 2, colW[c] - 4, rowH[r] - 4, depth, pal[0], pal[1], pal[2], b.label, b.sub, u);
      cx += colW[c];
      idx++;
    }
    cy += rowH[r];
  }

  if (d.eq) {
    const a = easeOut((prog - 0.65) * 3);
    ctx.save();
    ctx.globalAlpha = a;
    ctx.fillStyle = '#fde047';
    ctx.font = '700 16px Inter, sans-serif';
    ctx.textAlign = 'center';
    ctx.fillText(d.eq, rx + rw / 2, oy + totalH + 46);
    ctx.restore();
  }
}

// 2. diff3d: 3D Cut-and-Restore (a-b)^2 or Cut-and-Move (a^2 - b^2)
function drawDiff3D(ctx, d, rx, ry, rw, rh, prog) {
  const mode = d.variant || 'square_diff';
  const cx = rx + rw / 2;
  if (mode === 'square_diff') {
    const S = 220, B = 64, A = S - B;
    const ox = cx - S / 2 - 10, oy = ry + 68;
    // Main (a-b)^2 block
    drawIsoBlock(ctx, ox, oy, A, A, 18, 'rgba(16,185,129,0.52)', 'rgba(5,150,105,0.68)', 'rgba(6,78,59,0.75)', d.mainLbl || '(a−b)²', d.mainSub || '', easeOut(prog * 2.5));
    // Right strip (-ab)
    const u2 = easeOut((prog - 0.2) * 2.5);
    drawIsoBlock(ctx, ox + A + 4, oy, B - 4, A, 12 * u2, 'rgba(244,63,94,0.35)', 'rgba(190,18,60,0.45)', 'rgba(136,19,55,0.55)', d.strip1 || '−ab', '', u2);
    // Bottom strip (-ab)
    const u3 = easeOut((prog - 0.35) * 2.5);
    drawIsoBlock(ctx, ox, oy + A + 4, A, B - 4, 12 * u3, 'rgba(244,63,94,0.35)', 'rgba(190,18,60,0.45)', 'rgba(136,19,55,0.55)', d.strip2 || '−ab', '', u3);
    // Corner (+b^2 restored!)
    const u4 = easeOut((prog - 0.55) * 2.5);
    const lift = (1 - u4) * -18;
    drawIsoBlock(ctx, ox + A + 4, oy + A + 4 + lift, B - 4, B - 4, 22 * u4, 'rgba(251,191,36,0.65)', 'rgba(217,119,6,0.75)', 'rgba(146,64,14,0.85)', d.corner || '+b²', '', u4);

    ctx.save();
    ctx.globalAlpha = easeOut((prog - 0.65) * 3);
    ctx.fillStyle = '#fde047';
    ctx.font = '700 15px Inter, sans-serif';
    ctx.textAlign = 'center';
    ctx.fillText(d.eq || '(a−b)² = a² − 2ab + b²', cx, oy + S + 44);
    ctx.restore();
  } else {
    // a^2 - b^2: animated cut & move!
    const A = 180, B = 60, Hmain = A - B;
    const ox = cx - (A + B) / 2, oy = ry + 75;
    const slide = easeOut(clamp((prog - 0.35) * 2, 0, 1));
    // Top main rectangle: a x (a-b)
    drawIsoBlock(ctx, ox, oy, A, Hmain, 16, 'rgba(56,189,248,0.50)', 'rgba(14,116,144,0.65)', 'rgba(8,51,68,0.75)', d.topLbl || 'a(a−b)', '', easeOut(prog * 2.5));
    // Moving piece: b x (a-b) moves from bottom-left to right!
    const sx = ox + slide * (A + 6);
    const sy = oy + Hmain + 6 - slide * (Hmain + 6);
    const pw = A - B + slide * (B - (A - B));
    const ph = B - 6 + slide * (Hmain - (B - 6));
    drawIsoBlock(ctx, sx, sy, pw, ph, 16, 'rgba(245,158,11,0.55)', 'rgba(180,83,9,0.70)', 'rgba(120,53,15,0.80)', d.moveLbl || 'b(a−b)', '', easeOut((prog - 0.15) * 2.5));
    // Removed b^2 ghost outline
    ctx.save();
    ctx.strokeStyle = 'rgba(244,63,94,0.55)';
    ctx.setLineDash([4, 4]);
    ctx.strokeRect(ox + A - B, oy + Hmain + 6, B, B - 6);
    ctx.fillStyle = '#fda4af';
    ctx.font = '600 12px Inter, sans-serif';
    ctx.textAlign = 'center';
    ctx.fillText('−b²', ox + A - B / 2, oy + Hmain + B / 2 + 2);
    ctx.restore();

    ctx.save();
    ctx.globalAlpha = easeOut((prog - 0.65) * 3);
    ctx.fillStyle = '#4ade80';
    ctx.font = '700 15px Inter, sans-serif';
    ctx.textAlign = 'center';
    ctx.fillText(d.eq || 'a² − b² = (a + b)(a − b)', cx, oy + A + 42);
    ctx.restore();
  }
}

// 3. cube3d: 3D Isometric Cube Assembly for (a+b)^3 / a^3 - b^3 / polynomial products
function drawCube3D(ctx, d, rx, ry, rw, rh, prog) {
  const cx = rx + rw / 2;
  const oy = ry + 115;
  const items = d.items || [
    { lbl: 'a³', dx: 0, dy: 0, sz: 46, c: ['#38bdf8', '#0284c7', '#0369a1'] },
    { lbl: '3a²b', dx: -95, dy: 55, sz: 34, c: ['#10b981', '#059669', '#047857'] },
    { lbl: '3ab²', dx: 95, dy: 55, sz: 34, c: ['#f59e0b', '#d97706', '#b45309'] },
    { lbl: 'b³', dx: 0, dy: 115, sz: 24, c: ['#a855f7', '#9333ea', '#7e22ce'] },
  ];
  items.forEach((it, i) => {
    const u = easeOut((prog - i * 0.14) * 2.5);
    const lift = (1 - u) * -22;
    drawIsoCube(ctx, cx + it.dx, oy + it.dy + lift, it.sz, it.c[0], it.c[1], it.c[2], it.lbl, u);
  });
  if (d.eq) {
    ctx.save();
    ctx.globalAlpha = easeOut((prog - 0.65) * 3);
    ctx.fillStyle = '#fde047';
    ctx.font = '700 15px Inter, sans-serif';
    ctx.textAlign = 'center';
    ctx.fillText(d.eq, cx, oy + 195);
    ctx.restore();
  }
}

// 4. mult_shift: Animated Digit-Shift & Carry Visual for x11, x101, x1001, x99
function drawMultShift(ctx, d, rx, ry, rw, rh, prog) {
  const cx = rx + rw / 2;
  let y = ry + 82;
  const rows = d.rows || [];
  ctx.textAlign = 'center';
  ctx.textBaseline = 'middle';

  rows.forEach((r, i) => {
    const u = easeOut((prog - i * 0.16) * 2.8);
    ctx.save();
    ctx.globalAlpha = u;
    ctx.font = r.bold ? '800 22px "Courier New", monospace' : '600 20px "Courier New", monospace';
    ctx.fillStyle = r.color || '#f8fafc';
    ctx.fillText(r.text, cx, y);
    if (r.lineAfter) {
      ctx.strokeStyle = 'rgba(255,255,255,0.45)';
      ctx.lineWidth = 1.5;
      ctx.beginPath();
      ctx.moveTo(cx - 140, y + 20);
      ctx.lineTo(cx + 140, y + 20);
      ctx.stroke();
      y += 14;
    }
    ctx.restore();
    y += 38;
  });

  if (d.note) {
    ctx.save();
    ctx.globalAlpha = easeOut((prog - 0.7) * 3);
    ctx.fillStyle = '#4ade80';
    ctx.font = '700 15px Inter, sans-serif';
    ctx.fillText(d.note, cx, y + 22);
    ctx.restore();
  }
}

// 5. grid3x3: 3x3 Algebraic Multiplication Grid
function drawGrid3x3(ctx, d, rx, ry, rw, rh, prog) {
  const cx = rx + rw / 2;
  const cells = d.cells || [
    ['(p−1)(q−1)', '(p−1)q', '(p−1)(q+1)'],
    ['p(q−1)', 'pq', 'p(q+1)'],
    ['(p+1)(q−1)', '(p+1)q', '(p+1)(q+1)'],
  ];
  const cw = 136, ch = 58;
  const ox = cx - (cw * 3) / 2, oy = ry + 88;
  for (let r = 0; r < 3; r++) {
    for (let c = 0; c < 3; c++) {
      const idx = r * 3 + c;
      const u = easeOut((prog - idx * 0.07) * 3);
      const x = ox + c * cw, y = oy + r * ch;
      const isCenter = (r === 1 && c === 1);
      ctx.save();
      ctx.globalAlpha = u;
      ctx.fillStyle = isCenter ? 'rgba(251,191,36,0.22)' : 'rgba(56,189,248,0.10)';
      ctx.fillRect(x + 2, y + 2, cw - 4, ch - 4);
      ctx.strokeStyle = isCenter ? '#fbbf24' : 'rgba(56,189,248,0.45)';
      ctx.lineWidth = isCenter ? 2.2 : 1.2;
      ctx.strokeRect(x + 2, y + 2, cw - 4, ch - 4);
      ctx.fillStyle = isCenter ? '#fde047' : '#e2e8f0';
      ctx.font = isCenter ? '800 16px Inter, sans-serif' : '600 13px Inter, sans-serif';
      ctx.textAlign = 'center';
      ctx.textBaseline = 'middle';
      ctx.fillText(cells[r][c], x + cw / 2, y + ch / 2);
      ctx.restore();
    }
  }
  if (d.note) {
    ctx.save();
    ctx.globalAlpha = easeOut((prog - 0.7) * 3);
    ctx.fillStyle = '#34d399';
    ctx.font = '700 14px Inter, sans-serif';
    ctx.textAlign = 'center';
    ctx.fillText(d.note, cx, oy + ch * 3 + 38);
    ctx.restore();
  }
}

// 6. pattern_tiles: Animated 3D/2D Tile & Dot Sequences
function drawPatternTiles(ctx, d, rx, ry, rw, rh, prog) {
  const cx = rx + rw / 2;
  const steps = d.steps || [1, 2, 3, 4];
  const kind = d.kind || 'k2_2k';
  const startX = rx + 26;
  const spacing = (rw - 52) / steps.length;
  const baseY = ry + 185;

  steps.forEach((k, si) => {
    const u = easeOut((prog - si * 0.15) * 2.8);
    const sx = startX + si * spacing + spacing / 2;
    ctx.save();
    ctx.globalAlpha = u;

    if (kind === 'k2_2k') {
      // k x k square + 2k border dots
      const cell = 13;
      const w = (k + 1) * cell, h = (k + 1) * cell;
      const bx = sx - w / 2, by = baseY - h / 2;
      for (let r = 0; r <= k; r++) {
        for (let c = 0; c <= k; c++) {
          if (r === k && c === k) continue;
          const isCore = (r < k && c < k);
          ctx.fillStyle = isCore ? '#38bdf8' : '#fbbf24';
          ctx.beginPath();
          ctx.arc(bx + c * cell + cell / 2, by + r * cell + cell / 2, 4.5, 0, Math.PI * 2);
          ctx.fill();
        }
      }
      ctx.fillStyle = '#e2e8f0';
      ctx.font = '700 13px Inter, sans-serif';
      ctx.textAlign = 'center';
      ctx.fillText(`Step ${k}: ${k * k + 2 * k}`, sx, baseY + 75);
    } else if (kind === 'border_sq') {
      // (k+2)^2 - k^2 hollow square tiles
      const n = k + 2;
      const cell = 13;
      const bx = sx - (n * cell) / 2, by = baseY - (n * cell) / 2;
      for (let r = 0; r < n; r++) {
        for (let c = 0; c < n; c++) {
          if (r > 0 && r < n - 1 && c > 0 && c < n - 1) continue;
          ctx.fillStyle = 'rgba(244,114,182,0.75)';
          ctx.fillRect(bx + c * cell + 1, by + r * cell + 1, cell - 2, cell - 2);
          ctx.strokeStyle = '#fbcfe8';
          ctx.lineWidth = 0.8;
          ctx.strokeRect(bx + c * cell + 1, by + r * cell + 1, cell - 2, cell - 2);
        }
      }
      ctx.fillStyle = '#e2e8f0';
      ctx.font = '700 13px Inter, sans-serif';
      ctx.textAlign = 'center';
      ctx.fillText(`Step ${k}: ${4 * k + 4}`, sx, baseY + 75);
    } else if (kind === 'q11a') {
      // (y+2)^2 tiles
      const n = k + 2;
      const cell = 12;
      const bx = sx - (n * cell) / 2, by = baseY - (n * cell) / 2;
      for (let r = 0; r < n; r++) {
        for (let c = 0; c < n; c++) {
          ctx.fillStyle = 'rgba(250,204,21,0.75)';
          ctx.fillRect(bx + c * cell + 1, by + r * cell + 1, cell - 2, cell - 2);
        }
      }
      ctx.fillStyle = '#fde047';
      ctx.font = '700 13px Inter, sans-serif';
      ctx.textAlign = 'center';
      ctx.fillText(`Step ${k}: ${(k + 2) * (k + 2)}`, sx, baseY + 75);
    } else {
      // q11b: (y+1)^2 + y blue tiles
      const n = k + 1;
      const cell = 12;
      const bx = sx - (n * cell) / 2, by = baseY - ((n + 1) * cell) / 2;
      for (let r = 0; r < n; r++) {
        for (let c = 0; c < n; c++) {
          ctx.fillStyle = '#38bdf8';
          ctx.fillRect(bx + c * cell + 1, by + r * cell + 1, cell - 2, cell - 2);
        }
      }
      for (let c = 0; c < k; c++) {
        ctx.fillStyle = '#34d399';
        ctx.fillRect(bx + c * cell + 1, by + n * cell + 1, cell - 2, cell - 2);
      }
      ctx.fillStyle = '#38bdf8';
      ctx.font = '700 13px Inter, sans-serif';
      ctx.textAlign = 'center';
      ctx.fillText(`Step ${k}: ${(k + 1) * (k + 1) + k}`, sx, baseY + 80);
    }
    ctx.restore();
  });

  if (d.note) {
    ctx.save();
    ctx.globalAlpha = easeOut((prog - 0.68) * 3);
    ctx.fillStyle = '#4ade80';
    ctx.font = '700 15px Inter, sans-serif';
    ctx.textAlign = 'center';
    ctx.fillText(d.note, cx, baseY + 125);
    ctx.restore();
  }
}

// 7. park_plan: Dhauli Tiny Park 3D-Perspective Plan
function drawParkPlan(ctx, d, rx, ry, rw, rh, prog) {
  const cx = rx + rw / 2;
  const Wp = 360, Hp = 190;
  const ox = cx - Wp / 2, oy = ry + 92;

  // Outer tiled walking path (3D)
  drawIsoBlock(ctx, ox, oy, Wp, Hp, 16, 'rgba(245,158,11,0.32)', 'rgba(180,83,9,0.45)', 'rgba(120,53,15,0.55)', '', '', easeOut(prog * 2.5));

  // Two inner green g^2 squares
  const gs = 96;
  const gap = 52;
  const gx1 = ox + (Wp - 2 * gs - gap) / 2;
  const gx2 = gx1 + gs + gap;
  const gy = oy + (Hp - gs) / 2;
  const u2 = easeOut((prog - 0.25) * 2.5);
  drawIsoBlock(ctx, gx1, gy, gs, gs, 22 * u2, 'rgba(16,185,129,0.65)', 'rgba(5,150,105,0.80)', 'rgba(6,78,59,0.90)', 'g² sq. ft.', '', u2);
  drawIsoBlock(ctx, gx2, gy, gs, gs, 22 * u2, 'rgba(16,185,129,0.65)', 'rgba(5,150,105,0.80)', 'rgba(6,78,59,0.90)', 'g² sq. ft.', '', u2);

  // Dimension labels
  ctx.save();
  ctx.globalAlpha = easeOut((prog - 0.5) * 2.8);
  ctx.fillStyle = '#38bdf8';
  ctx.font = '700 14px Inter, sans-serif';
  ctx.textAlign = 'center';
  ctx.fillText('Length = 2g + 4w ft', cx, oy - 24);
  ctx.fillText('Breadth = g + 2w ft', cx, oy + Hp + 28);
  ctx.fillStyle = '#fde047';
  ctx.fillText('Path width = w ft  |  Tiled Area = 8w(w + g)', cx, oy + Hp + 56);
  ctx.restore();
}

// 8. l_region: Tadang/Yusuf, Slanting-Line Fig. 1, or Dashed L-Region
function drawLRegion(ctx, d, rx, ry, rw, rh, prog) {
  const cx = rx + rw / 2;
  const variant = d.variant || 'tad_yus';
  if (variant === 'tad_yus') {
    const S = 220, m = 58, n = S - m;
    const ox = cx - S / 2, oy = ry + 75;
    // 4 outer rectangles (m x n)
    const u = easeOut(prog * 2.5);
    drawIsoBlock(ctx, ox, oy, n, m, 14 * u, 'rgba(244,63,94,0.42)', 'rgba(190,18,60,0.55)', 'rgba(136,19,55,0.65)', 'mn', '', u);
    drawIsoBlock(ctx, ox + n, oy, m, n, 14 * u, 'rgba(244,63,94,0.42)', 'rgba(190,18,60,0.55)', 'rgba(136,19,55,0.65)', 'mn', '', u);
    drawIsoBlock(ctx, ox + m, oy + n, n, m, 14 * u, 'rgba(244,63,94,0.42)', 'rgba(190,18,60,0.55)', 'rgba(136,19,55,0.65)', 'mn', '', u);
    drawIsoBlock(ctx, ox, oy + m, m, n, 14 * u, 'rgba(244,63,94,0.42)', 'rgba(190,18,60,0.55)', 'rgba(136,19,55,0.65)', 'mn', '', u);
    // Inner square (n - m)^2
    const u2 = easeOut((prog - 0.35) * 2.5);
    drawIsoBlock(ctx, ox + m, oy + m, n - m, n - m, 24 * u2, 'rgba(251,191,36,0.65)', 'rgba(217,119,6,0.78)', 'rgba(146,64,14,0.88)', '(n−m)²', '', u2);
    ctx.save();
    ctx.globalAlpha = easeOut((prog - 0.65) * 3);
    ctx.fillStyle = '#fde047';
    ctx.font = '700 15px Inter, sans-serif';
    ctx.textAlign = 'center';
    ctx.fillText('(m + n)² − 4mn = (n − m)²', cx, oy + S + 44);
    ctx.restore();
  } else if (variant === 'fig1') {
    const W1 = 220, H1 = 175, yW = 52;
    const ox = cx - W1 / 2, oy = ry + 78;
    const u = easeOut(prog * 2.5);
    drawIsoBlock(ctx, ox, oy, W1, 36, 12 * u, 'rgba(250,204,21,0.48)', 'rgba(202,138,4,0.62)', 'rgba(133,77,14,0.72)', 'xy', '', u);
    drawIsoBlock(ctx, ox, oy + H1 + 36, W1, 36, 12 * u, 'rgba(250,204,21,0.48)', 'rgba(202,138,4,0.62)', 'rgba(133,77,14,0.72)', 'xy', '', u);
    drawIsoBlock(ctx, ox + (W1 - yW) / 2, oy + 36, yW, H1, 14 * u, 'rgba(250,204,21,0.48)', 'rgba(202,138,4,0.62)', 'rgba(133,77,14,0.72)', 'xy', '', u);
    const u2 = easeOut((prog - 0.3) * 2.5);
    drawIsoBlock(ctx, ox, oy + 36, (W1 - yW) / 2, H1, 20 * u2, 'rgba(56,189,248,0.52)', 'rgba(2,132,199,0.68)', 'rgba(3,105,161,0.78)', 'Shaded', '', u2);
    drawIsoBlock(ctx, ox + (W1 + yW) / 2, oy + 36, (W1 - yW) / 2, H1, 20 * u2, 'rgba(56,189,248,0.52)', 'rgba(2,132,199,0.68)', 'rgba(3,105,161,0.78)', 'Shaded', '', u2);
    ctx.save();
    ctx.globalAlpha = easeOut((prog - 0.65) * 3);
    ctx.fillStyle = '#4ade80';
    ctx.font = '700 15px Inter, sans-serif';
    ctx.textAlign = 'center';
    ctx.fillText('Shaded = x² − xy = x(x−y)  |  At x=8, y=3: 40 sq.u.', cx, oy + H1 + 108);
    ctx.restore();
  } else {
    // Dashed L-region: p x s outer minus (p-r)(s-r) dashed
    const Ws = 240, Hp = 180, rr = 65;
    const ox = cx - Ws / 2, oy = ry + 78;
    const u = easeOut(prog * 2.5);
    drawIsoBlock(ctx, ox, oy, Ws - rr, Hp - rr, 14 * u, 'rgba(56,189,248,0.35)', 'rgba(2,132,199,0.45)', 'rgba(3,105,161,0.55)', 'Dashed', '(p−r)(s−r)', u);
    const u2 = easeOut((prog - 0.25) * 2.5);
    drawIsoBlock(ctx, ox + Ws - rr, oy, rr, Hp, 20 * u2, 'rgba(244,114,182,0.58)', 'rgba(219,39,119,0.72)', 'rgba(157,23,77,0.82)', 'r×p', '', u2);
    drawIsoBlock(ctx, ox, oy + Hp - rr, Ws - rr, rr, 20 * u2, 'rgba(244,114,182,0.58)', 'rgba(219,39,119,0.72)', 'rgba(157,23,77,0.82)', 'r(s−r)', '', u2);
    ctx.save();
    ctx.globalAlpha = easeOut((prog - 0.65) * 3);
    ctx.fillStyle = '#fde047';
    ctx.font = '700 15px Inter, sans-serif';
    ctx.textAlign = 'center';
    ctx.fillText('Dashed = ps − pr − sr + r² = 13.75 sq. units', cx, oy + Hp + 42);
    ctx.restore();
  }
}

// 9. calendar2x2: February Calendar with Glowing Cross-Diagonals
function drawCalendar2x2(ctx, d, rx, ry, rw, rh, prog) {
  const cx = rx + rw / 2;
  const cw = 48, ch = 36;
  const ox = cx - (cw * 7) / 2, oy = ry + 78;
  const days = ['Su', 'M', 'Tu', 'W', 'Th', 'F', 'Sa'];
  ctx.textAlign = 'center';
  ctx.textBaseline = 'middle';

  days.forEach((dy, i) => {
    ctx.fillStyle = '#fbbf24';
    ctx.font = '700 13px Inter, sans-serif';
    ctx.fillText(dy, ox + i * cw + cw / 2, oy + 14);
  });

  let num = 1;
  for (let r = 0; r < 5; r++) {
    for (let c = 0; c < 7; c++) {
      if (r === 0 && c < 6) continue;
      if (num > 28) break;
      const x = ox + c * cw, y = oy + 28 + r * ch;
      const inBox = (num === 4 || num === 5 || num === 11 || num === 12);
      ctx.fillStyle = inBox ? 'rgba(56,189,248,0.22)' : 'rgba(255,255,255,0.03)';
      ctx.fillRect(x + 1, y + 1, cw - 2, ch - 2);
      ctx.strokeStyle = inBox ? '#38bdf8' : 'rgba(148,163,184,0.25)';
      ctx.lineWidth = inBox ? 2 : 1;
      ctx.strokeRect(x + 1, y + 1, cw - 2, ch - 2);
      ctx.fillStyle = inBox ? '#fde047' : '#cbd5e1';
      ctx.font = inBox ? '800 15px Inter, sans-serif' : '500 14px Inter, sans-serif';
      ctx.fillText(String(num), x + cw / 2, y + ch / 2);
      num++;
    }
  }

  // Animated diagonal lines over 4, 5, 11, 12
  if (prog > 0.35) {
    const u = easeOut((prog - 0.35) * 2.5);
    ctx.save();
    ctx.globalAlpha = u;
    ctx.strokeStyle = '#4ade80';
    ctx.lineWidth = 2.5;
    ctx.beginPath();
    ctx.moveTo(ox + 2 * cw + cw / 2, oy + 28 + ch + ch / 2);
    ctx.lineTo(ox + 3 * cw + cw / 2, oy + 28 + 2 * ch + ch / 2);
    ctx.stroke();

    ctx.strokeStyle = '#f43f5e';
    ctx.beginPath();
    ctx.moveTo(ox + 3 * cw + cw / 2, oy + 28 + ch + ch / 2);
    ctx.lineTo(ox + 2 * cw + cw / 2, oy + 28 + 2 * ch + ch / 2);
    ctx.stroke();

    ctx.fillStyle = '#fde047';
    ctx.font = '700 15px Inter, sans-serif';
    ctx.fillText('5×11 − 4×12 = 55 − 48 = 7  |  Always 7!', cx, oy + 240);
    ctx.restore();
  }
}

// 10. mistake_compare: Visual Mistake vs Correct Expansion
function drawMistakeCompare(ctx, d, rx, ry, rw, rh, prog) {
  const cx = rx + rw / 2;
  const items = d.items || [];
  let y = ry + 78;
  ctx.textAlign = 'center';
  ctx.textBaseline = 'middle';

  items.forEach((it, i) => {
    const u = easeOut((prog - i * 0.16) * 2.8);
    ctx.save();
    ctx.globalAlpha = u;
    ctx.fillStyle = '#fbbf24';
    ctx.font = '700 14px Inter, sans-serif';
    ctx.fillText(it.expr, cx, y);

    ctx.fillStyle = '#fb7185';
    ctx.font = '600 14px Inter, sans-serif';
    ctx.fillText('✗ Wrong: ' + it.wrong, cx, y + 22);

    ctx.fillStyle = '#4ade80';
    ctx.font = '700 15px Inter, sans-serif';
    ctx.fillText('✓ Correct: ' + it.right, cx, y + 46);
    ctx.restore();
    y += 86;
  });
}

// 11. balance_scale: 3D-Perspective Visual Scale / Number Line
function drawBalanceScale(ctx, d, rx, ry, rw, rh, prog) {
  const cx = rx + rw / 2;
  const cy = ry + 150;
  const tilt = (d.tilt || 0) * easeOut(prog * 2);

  ctx.save();
  // Fulcrum triangle
  ctx.fillStyle = '#38bdf8';
  ctx.beginPath();
  ctx.moveTo(cx, cy + 12);
  ctx.lineTo(cx - 24, cy + 56);
  ctx.lineTo(cx + 24, cy + 56);
  ctx.closePath();
  ctx.fill();

  // Beam
  ctx.translate(cx, cy);
  ctx.rotate(tilt);
  ctx.strokeStyle = '#fde047';
  ctx.lineWidth = 4;
  ctx.beginPath();
  ctx.moveTo(-150, 0);
  ctx.lineTo(150, 0);
  ctx.stroke();

  // Left & Right 3D pans
  drawIsoBlock(ctx, -185, -36, 90, 32, 12, 'rgba(56,189,248,0.55)', 'rgba(2,132,199,0.7)', 'rgba(3,105,161,0.8)', d.left || 'LHS', '', easeOut(prog * 2.5));
  drawIsoBlock(ctx, 95, -36, 90, 32, 12, 'rgba(16,185,129,0.55)', 'rgba(5,150,105,0.7)', 'rgba(6,78,59,0.8)', d.right || 'RHS', '', easeOut(prog * 2.5));
  ctx.restore();

  if (d.note) {
    ctx.save();
    ctx.globalAlpha = easeOut((prog - 0.55) * 2.8);
    ctx.fillStyle = '#fde047';
    ctx.font = '700 15px Inter, sans-serif';
    ctx.textAlign = 'center';
    ctx.fillText(d.note, cx, cy + 115);
    ctx.restore();
  }
}

// 12. coin_pyramid: 3D Metallic Coin Conjoin Puzzle
function drawCoinPyramid(ctx, d, rx, ry, rw, rh, prog) {
  const cx = rx + rw / 2;
  const oy = ry + 95;
  const r = 16;
  const gapX = 38, gapY = 34;

  // Draw 10-coin triangle (4 rows: 1, 2, 3, 4)
  // Top coin (row 0) and bottom-left & bottom-right corners (row 3, col 0 & 3) are the 3 moved coins!
  const moveU = easeOut(clamp((prog - 0.35) * 1.8, 0, 1));
  const coins = [];
  for (let row = 0; row < 4; row++) {
    for (let col = 0; col <= row; col++) {
      let x = cx + (col - row / 2) * gapX;
      let y = oy + row * gapY;
      let isMoved = false;
      if (row === 0 && col === 0) {
        // Move to very bottom tip (row 4 center)
        x = cx + moveU * 0;
        y = oy + moveU * (4 * gapY);
        isMoved = true;
      } else if (row === 3 && col === 0) {
        // Move to row 1 left
        x = x + moveU * (gapX * 0.5);
        y = y - moveU * (3 * gapY);
        isMoved = true;
      } else if (row === 3 && col === 3) {
        // Move to row 1 right
        x = x - moveU * (gapX * 0.5);
        y = y - moveU * (3 * gapY);
        isMoved = true;
      }
      coins.push({ x, y, isMoved });
    }
  }

  coins.forEach((cn, i) => {
    const a = easeOut((prog - i * 0.04) * 3);
    ctx.save();
    ctx.globalAlpha = a;
    // 3D coin edge
    ctx.fillStyle = cn.isMoved ? '#b45309' : '#475569';
    ctx.beginPath();
    ctx.arc(cn.x, cn.y + 4, r, 0, Math.PI * 2);
    ctx.fill();
    // 3D coin face
    ctx.fillStyle = cn.isMoved ? '#fbbf24' : '#cbd5e1';
    ctx.beginPath();
    ctx.arc(cn.x, cn.y, r, 0, Math.PI * 2);
    ctx.fill();
    ctx.strokeStyle = '#ffffff';
    ctx.lineWidth = 1.4;
    ctx.stroke();
    ctx.fillStyle = '#0f172a';
    ctx.font = '800 12px Inter, sans-serif';
    ctx.textAlign = 'center';
    ctx.textBaseline = 'middle';
    ctx.fillText('₹1', cn.x, cn.y);
    ctx.restore();
  });

  ctx.save();
  ctx.globalAlpha = easeOut((prog - 0.65) * 3);
  ctx.fillStyle = '#4ade80';
  ctx.font = '700 15px Inter, sans-serif';
  ctx.textAlign = 'center';
  ctx.fillText('10 coins → 3 moves  |  15 coins → 5 moves  |  ⌊n/3⌋!', cx, oy + 195);
  ctx.restore();
}

function drawDiagram(ctx, slide, rx, ry, rw, rh, prog) {
  const d = slide.diag || {};
  if (d.title) {
    ctx.save();
    ctx.fillStyle = '#38bdf8';
    ctx.font = '700 16px Inter, sans-serif';
    ctx.textAlign = 'center';
    ctx.textBaseline = 'top';
    ctx.fillText(d.title, rx + rw / 2, ry + 12);
    ctx.restore();
  }
  switch (d.type) {
    case 'area3d':          drawArea3D(ctx, d, rx, ry, rw, rh, prog); break;
    case 'diff3d':          drawDiff3D(ctx, d, rx, ry, rw, rh, prog); break;
    case 'cube3d':          drawCube3D(ctx, d, rx, ry, rw, rh, prog); break;
    case 'mult_shift':      drawMultShift(ctx, d, rx, ry, rw, rh, prog); break;
    case 'grid3x3':         drawGrid3x3(ctx, d, rx, ry, rw, rh, prog); break;
    case 'pattern_tiles':   drawPatternTiles(ctx, d, rx, ry, rw, rh, prog); break;
    case 'park_plan':       drawParkPlan(ctx, d, rx, ry, rw, rh, prog); break;
    case 'l_region':        drawLRegion(ctx, d, rx, ry, rw, rh, prog); break;
    case 'calendar2x2':     drawCalendar2x2(ctx, d, rx, ry, rw, rh, prog); break;
    case 'mistake_compare': drawMistakeCompare(ctx, d, rx, ry, rw, rh, prog); break;
    case 'balance_scale':   drawBalanceScale(ctx, d, rx, ry, rw, rh, prog); break;
    case 'coin_pyramid':    drawCoinPyramid(ctx, d, rx, ry, rw, rh, prog); break;
    default:                drawArea3D(ctx, d, rx, ry, rw, rh, prog); break;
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

  // Title (22px Kalam #fbbf24)
  ctx.font = '700 22px Kalam, cursive';
  ctx.fillStyle = '#fbbf24';
  ctx.textBaseline = 'top';
  ctx.textAlign = 'left';
  const titleLines = wrapText(ctx, slide.title || '', leftW, '700 22px Kalam, cursive');
  for (const tl of titleLines) {
    ctx.fillText(tl, leftX, y);
    y += 28;
  }

  // Subtitle / Verbatim Question (16px Kalam #94a3b8)
  if (slide.sub) {
    y += 2;
    ctx.font = '600 16px Kalam, cursive';
    ctx.fillStyle = '#94a3b8';
    const subLines = wrapText(ctx, slide.sub, leftW, '600 16px Kalam, cursive');
    for (const sl of subLines) {
      ctx.fillText(sl, leftX, y);
      y += 21;
    }
  }
  y += 10;

  // Auto-fit body font size from 20px down to 14px to stay in safe bounds
  const rows = slide.rows || [];
  let sz = 20;
  let renderedLayout = [];
  for (; sz >= 14; sz--) {
    const lh = Math.round(sz * 1.38);
    let ty = y;
    const layout = [];
    for (const r of rows) {
      const lbl = r.lbl || '';
      let textX = leftX;
      if (lbl) {
        ctx.font = '700 12px Inter, sans-serif';
        textX = leftX + ctx.measureText(lbl).width + 12;
      }
      const lines = wrapText(ctx, r.text || '', leftW - (textX - leftX), `600 ${sz}px Kalam, cursive`);
      layout.push({ r, ty, textX, lines, lh });
      ty += lines.length * lh + 8;
    }
    if (ty <= H - 22 || sz === 14) {
      renderedLayout = layout;
      break;
    }
  }

  // Draw live voice-synced handwriting rows
  for (const item of renderedLayout) {
    const { r, ty, textX, lines, lh } = item;
    if (t < r.t0) continue;
    const dur = Math.max(0.45, (r.t1 - r.t0) * 0.92);
    const p = clamp((t - r.t0) / dur, 0, 1);

    if (r.lbl) {
      ctx.font = '800 12px Inter, sans-serif';
      ctx.fillStyle = r.lblColor || '#38bdf8';
      ctx.textAlign = 'left';
      ctx.textBaseline = 'top';
      ctx.fillText(r.lbl, leftX, ty + 4);
    }

    const totalChars = lines.reduce((s, l) => s + l.length, 0);
    let charsToDraw = Math.floor(totalChars * p);
    let dotX = textX, dotY = ty + lh * 0.5;

    ctx.font = `600 ${sz}px Kalam, cursive`;
    ctx.fillStyle = r.color || '#f8fafc';
    ctx.textAlign = 'left';
    ctx.textBaseline = 'top';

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

    if (p > 0 && p < 0.995) {
      drawPenDot(ctx, dotX, dotY);
    }
  }

  if (hasDiag) {
    ctx.save();
    ctx.strokeStyle = 'rgba(148,163,184,0.28)';
    ctx.lineWidth = 1.5;
    ctx.setLineDash([6, 6]);
    ctx.beginPath();
    ctx.moveTo(724, 58);
    ctx.lineTo(724, H - 18);
    ctx.stroke();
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
