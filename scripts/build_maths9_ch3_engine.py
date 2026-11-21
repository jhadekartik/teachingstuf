#!/usr/bin/env python3
"""
Dual-Mode Engine for Class 9 Maths Chapter 3: The World of Numbers
  - mode == "full"  : Full-screen Concept Explanation (pure #000000 black bg,
                      centered jhadekartik watermark, rich full-width visuals + bottom formula bar)
  - mode == "split" : Divided-Screen Problem Solving (Left step-by-step board +
                      Right Real Graph Paper / Real Number Line / Proof / Spiral visual)
"""
import os

ENGINE_JS = r"""
window.MATHS9_CH3_ENGINE = (function () {
  function clamp(v, lo, hi) { return Math.max(lo, Math.min(hi, v)); }
  function easeOut(x) { const c = clamp(x, 0, 1); return 1 - Math.pow(1 - c, 3); }
  function rRect(ctx, x, y, w, h, r) {
    ctx.beginPath();
    if (ctx.roundRect) ctx.roundRect(x, y, w, h, r);
    else ctx.rect(x, y, w, h);
  }
  function txt(ctx, s, x, y, col, size, align, weight, family) {
    ctx.save();
    ctx.fillStyle = col || '#ffffff';
    ctx.font = (weight || '600') + ' ' + (size || 15) + 'px ' + (family || '"Inter", sans-serif');
    ctx.textAlign = align || 'left';
    ctx.textBaseline = 'middle';
    ctx.fillText(s, x, y);
    ctx.restore();
  }

  // Real Graph Paper / Blueprint Grid Helper (from .agents/rules/maths-real-graph-paper.md)
  function drawGraphPaperBg(ctx, gx, gy, gw, gh) {
    ctx.save();
    ctx.fillStyle = '#041226';
    ctx.fillRect(gx, gy, gw, gh);
    ctx.strokeStyle = 'rgba(14, 165, 233, 0.14)';
    ctx.lineWidth = 0.8;
    for (let x = gx; x <= gx + gw; x += 10) { ctx.beginPath(); ctx.moveTo(x, gy); ctx.lineTo(x, gy + gh); ctx.stroke(); }
    for (let y = gy; y <= gy + gh; y += 10) { ctx.beginPath(); ctx.moveTo(gx, y); ctx.lineTo(gx + gw, y); ctx.stroke(); }
    ctx.strokeStyle = 'rgba(14, 165, 233, 0.40)';
    ctx.lineWidth = 1.4;
    for (let x = gx; x <= gx + gw; x += 30) { ctx.beginPath(); ctx.moveTo(x, gy); ctx.lineTo(x, gy + gh); ctx.stroke(); }
    for (let y = gy; y <= gy + gh; y += 30) { ctx.beginPath(); ctx.moveTo(gx, y); ctx.lineTo(gx + gw, y); ctx.stroke(); }
    ctx.strokeStyle = '#38bdf8';
    ctx.lineWidth = 2.5;
    ctx.strokeRect(gx, gy, gw, gh);
    ctx.restore();
  }

  function drawNumberLine(ctx, x, y, w, minV, maxV, marks, highlightPts, prog) {
    ctx.save();
    const toX = v => x + ((v - minV) / (maxV - minV)) * w;
    // Main white line + arrows
    ctx.strokeStyle = '#ffffff';
    ctx.lineWidth = 2.6;
    ctx.beginPath(); ctx.moveTo(x - 10, y); ctx.lineTo(x + w + 10, y); ctx.stroke();
    // Arrows
    ctx.beginPath(); ctx.moveTo(x - 10, y); ctx.lineTo(x, y - 6); ctx.moveTo(x - 10, y); ctx.lineTo(x, y + 6); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(x + w + 10, y); ctx.lineTo(x + w, y - 6); ctx.moveTo(x + w + 10, y); ctx.lineTo(x + w, y + 6); ctx.stroke();

    // Integer ticks
    for (let v = Math.ceil(minV); v <= Math.floor(maxV); v++) {
      const px = toX(v);
      ctx.strokeStyle = v === 0 ? '#facc15' : '#94a3b8';
      ctx.lineWidth = v === 0 ? 2.6 : 1.6;
      ctx.beginPath(); ctx.moveTo(px, y - 8); ctx.lineTo(px, y + 8); ctx.stroke();
      txt(ctx, String(v), px, y + 22, v === 0 ? '#facc15' : '#e2e8f0', 14, 'center', '700');
    }
    // Highlighted points
    (highlightPts || []).forEach((pt, idx) => {
      const p = clamp((prog - idx * 0.12) * 2.5, 0, 1);
      if (p <= 0.05) return;
      const px = toX(pt[0]);
      ctx.fillStyle = pt[2] || '#38bdf8';
      ctx.beginPath(); ctx.arc(px, y, 6 * easeOut(p), 0, Math.PI * 2); ctx.fill();
      ctx.strokeStyle = '#000000'; ctx.lineWidth = 1.5; ctx.stroke();
      const ly = idx % 2 === 0 ? y - 28 : y + 42;
      txt(ctx, pt[1], px, ly, pt[2] || '#38bdf8', 13.5, 'center', '800');
    });
    ctx.restore();
    return toX;
  }

  function drawWaterMark(ctx) {
    ctx.save();
    ctx.globalAlpha = 0.14;
    txt(ctx, 'jhadekartik', 640, 360, '#ffffff', 42, 'center', '800');
    ctx.restore();
  }

  // =========================================================
  // FULL-SCREEN CONCEPT EXPLANATIONS (mode === "full")
  // =========================================================
  function drawFullConcept(ctx, page, activeIdx, activeProg, t) {
    ctx.save();
    ctx.fillStyle = '#000000';
    ctx.fillRect(0, 72, 1280, 586);

    // Subtle full-screen grid
    ctx.strokeStyle = 'rgba(255,255,255,0.025)';
    ctx.lineWidth = 1;
    for (let x = 0; x <= 1280; x += 48) { ctx.beginPath(); ctx.moveTo(x, 72); ctx.lineTo(x, 658); ctx.stroke(); }
    for (let y = 72; y <= 658; y += 48) { ctx.beginPath(); ctx.moveTo(0, y); ctx.lineTo(1280, y); ctx.stroke(); }

    drawWaterMark(ctx);

    // Top Concept Banner
    txt(ctx, page.heading || '', 44, 96, '#38bdf8', 24, 'left', '700', '"Cabin Sketch", cursive');
    txt(ctx, page.subheading || '', 44, 122, '#94a3b8', 14.5, 'left', '600', '"Kalam", cursive');
    rRect(ctx, 1040, 84, 198, 30, 8);
    ctx.fillStyle = 'rgba(16,185,129,0.14)'; ctx.fill();
    ctx.strokeStyle = '#10b981'; ctx.lineWidth = 1.4; ctx.stroke();
    txt(ctx, 'FULL-SCREEN CONCEPT', 1139, 99, '#34d399', 12, 'center', '800');

    const vis = page.visual;
    const p1 = clamp(activeProg * 2.2, 0, 1);
    const p2 = clamp((activeProg - 0.2) * 2.2, 0, 1);

    if (vis === 'concept_dawn_bones') {
      // 3 Cards across full screen: 1-to-1 Pebbles -> Lebombo & Ishango Bones -> Indian Powers of 10
      const cards = [
        ['1. ONE-TO-ONE MATCHING', 'Saraswati River Herders', '1 Cow Out = 1 Pebble In Pot', 'Natural Numbers N = {1, 2, 3, ...}', '#facc15'],
        ['2. HISTORY IN BONE', 'Lebombo (35,000 yrs) & Ishango', '29 Notches | Primes: 11, 13, 17, 19', 'Doubling & Lunar Phase Counter', '#38bdf8'],
        ['3. INDIA: POWERS OF 10', 'Lothal, Vedas & Rigveda', '10^12 = Parardha (Vedas)', '10^53 = Tallakshana (Lalitavistara)', '#34d399'],
      ];
      cards.forEach((c, i) => {
        const cx = 44 + i * 404, cy = 152, cw = 384, ch = 350;
        const isAct = i === Math.min(2, activeIdx);
        ctx.fillStyle = isAct ? 'rgba(15, 23, 42, 0.92)' : 'rgba(10, 15, 26, 0.72)';
        ctx.strokeStyle = isAct ? c[4] : 'rgba(148,163,184,0.22)';
        ctx.lineWidth = isAct ? 2.6 : 1.2;
        rRect(ctx, cx, cy, cw, ch, 14); ctx.fill(); ctx.stroke();
        txt(ctx, c[0], cx + 20, cy + 32, c[4], 15, 'left', '800');
        txt(ctx, c[1], cx + 20, cy + 62, '#ffffff', 19, 'left', '800');
        // Visual inside each card
        if (i === 0) {
          for (let k = 0; k < 5; k++) {
            ctx.fillStyle = '#facc15';
            ctx.beginPath(); ctx.arc(cx + 56 + k * 64, cy + 160, 18, 0, Math.PI * 2); ctx.fill();
            txt(ctx, String(k + 1), cx + 56 + k * 64, cy + 160, '#000000', 16, 'center', '800');
          }
        } else if (i === 1) {
          // Carved bone illustration
          ctx.fillStyle = '#d6c4a0';
          rRect(ctx, cx + 40, cy + 135, 304, 52, 22); ctx.fill();
          ctx.strokeStyle = '#78350f'; ctx.lineWidth = 2;
          [11, 13, 17, 19].forEach((n, j) => {
            const bx = cx + 62 + j * 70;
            for (let m = 0; m < 6; m++) {
              ctx.beginPath(); ctx.moveTo(bx + m * 6, cy + 144); ctx.lineTo(bx + m * 6, cy + 178); ctx.stroke();
            }
            txt(ctx, String(n), bx + 15, cy + 206, '#38bdf8', 15, 'center', '800');
          });
        } else {
          // Powers of 10 ladder
          ['10^1 = 10', '10^3 = 1,000', '10^12 = Parardha', '10^53 = Tallakshana'].forEach((pw, j) => {
            txt(ctx, pw, cx + 30, cy + 124 + j * 28, '#34d399', 15, 'left', '700');
          });
        }
        txt(ctx, c[2], cx + 20, cy + 266, '#cbd5e1', 15, 'left', '600');
        txt(ctx, c[3], cx + 20, cy + 304, c[4], 15.5, 'left', '800');
      });

    } else if (vis === 'concept_shunya_integers') {
      // Full-screen Number Line + Bindu (Zero) + Fortunes (Dhana) vs Debts (Rina)
      drawGraphPaperBg(ctx, 44, 150, 1192, 210);
      drawNumberLine(ctx, 110, 255, 1060, -6, 6, null, [
        [-5, 'Debt -5', '#f87171'],
        [-3, '-3', '#f87171'],
        [0, 'SHUNYA (0)', '#facc15'],
        [4, '+4', '#34d399'],
        [5, 'Fortune +5', '#34d399'],
      ], p1);
      txt(ctx, '← DEBTS (Rina): Negative Integers', 280, 182, '#f87171', 16, 'center', '800');
      txt(ctx, 'FORTUNES (Dhana): Positive Integers →', 1000, 182, '#34d399', 16, 'center', '800');

      const rules = [
        ['BRAHMAGUPTA (628 CE)', 'a - a = 0  |  a + 0 = a  |  a × 0 = 0', '#facc15'],
        ['DEBT + DEBT = DEBT', '(-5) + (-4) = -9   (Owe ₹5 + ₹4 = ₹9)', '#f87171'],
        ['(-) × (-) = (+)', 'Removing 4 debts of ₹3 => +₹12 richer!', '#34d399'],
      ];
      rules.forEach((r, i) => {
        const rx = 44 + i * 404;
        ctx.fillStyle = 'rgba(15,23,42,0.9)'; ctx.strokeStyle = r[2]; ctx.lineWidth = 2;
        rRect(ctx, rx, 382, 384, 128, 12); ctx.fill(); ctx.stroke();
        txt(ctx, r[0], rx + 192, 418, r[2], 16, 'center', '800');
        txt(ctx, r[1], rx + 192, 464, '#ffffff', 15, 'center', '700');
      });

    } else if (vis === 'concept_rationals_density') {
      // Full-screen Q definition + Brahmagupta's Fraction Laws + Density Zoom
      drawGraphPaperBg(ctx, 44, 150, 1192, 185);
      drawNumberLine(ctx, 110, 245, 1060, 0, 3, null, [
        [1, '1', '#ffffff'],
        [1.25, '5/4 = 1.25', '#facc15'],
        [1.5, '3/2 = (1+2)/2', '#38bdf8'],
        [2, '2', '#ffffff'],
      ], p1);
      txt(ctx, 'DENSITY OF Q: Average (a + b) / 2 ALWAYS gives a Rational Number strictly between a and b!', 640, 174, '#facc15', 16, 'center', '800');

      const laws = [
        ['1. DEFINITION Q', 'p/q where p, q ∈ Z & q != 0', 'Co-prime simplest form', '#38bdf8'],
        ['2. ADD / SUBTRACT', 'a/b ± c/b = (a ± c)/b', 'Common denominator via LCM', '#34d399'],
        ['3. MULTIPLY / DIVIDE', '(a/b)×(c/d) = ac/bd', 'Divide = Multiply reciprocal', '#facc15'],
      ];
      laws.forEach((l, i) => {
        const lx = 44 + i * 404;
        ctx.fillStyle = 'rgba(15,23,42,0.9)'; ctx.strokeStyle = l[3]; ctx.lineWidth = 2;
        rRect(ctx, lx, 355, 384, 155, 12); ctx.fill(); ctx.stroke();
        txt(ctx, l[0], lx + 192, 388, l[3], 16, 'center', '800');
        txt(ctx, l[1], lx + 192, 430, '#ffffff', 17, 'center', '800');
        txt(ctx, l[2], lx + 192, 472, '#cbd5e1', 14.5, 'center', '600');
      });

    } else if (vis === 'concept_irrational_sqrt2') {
      // Full-screen: Left Baudhayana Square & Compass Arc for √2; Right Madhava π & Proof
      drawGraphPaperBg(ctx, 44, 150, 620, 360);
      const ox = 170, oy = 420, u = 150;
      ctx.strokeStyle = '#ffffff'; ctx.lineWidth = 2.4;
      ctx.beginPath(); ctx.moveTo(60, oy); ctx.lineTo(640, oy); ctx.stroke();
      for (let k = 0; k <= 2; k++) {
        ctx.beginPath(); ctx.moveTo(ox + k * u, oy - 7); ctx.lineTo(ox + k * u, oy + 7); ctx.stroke();
        txt(ctx, String(k), ox + k * u, oy + 22, '#e2e8f0', 14, 'center', '700');
      }
      // Unit square + diagonal √2
      ctx.fillStyle = 'rgba(250, 204, 21, 0.14)';
      ctx.strokeStyle = '#facc15'; ctx.lineWidth = 2.5;
      ctx.fillRect(ox, oy - u, u, u); ctx.strokeRect(ox, oy - u, u, u);
      ctx.strokeStyle = '#38bdf8'; ctx.lineWidth = 3.5;
      ctx.beginPath(); ctx.moveTo(ox, oy); ctx.lineTo(ox + u, oy - u); ctx.stroke();
      // Compass arc down to P(√2)
      const rad = u * Math.SQRT2;
      ctx.strokeStyle = '#34d399'; ctx.setLineDash([6, 4]); ctx.lineWidth = 2.6;
      ctx.beginPath(); ctx.arc(ox, oy, rad, -Math.PI / 4, 0); ctx.stroke();
      ctx.setLineDash([]);
      ctx.fillStyle = '#34d399';
      ctx.beginPath(); ctx.arc(ox + rad, oy, 7, 0, Math.PI * 2); ctx.fill();
      txt(ctx, 'P = √2 ≈ 1.414', ox + rad + 10, oy - 22, '#34d399', 15, 'left', '800');
      txt(ctx, '1', ox + u / 2, oy + 18, '#facc15', 14, 'center', '700');
      txt(ctx, '1', ox + u + 14, oy - u / 2, '#facc15', 14, 'left', '700');
      txt(ctx, 'd = √(1² + 1²) = √2', ox + u / 2 - 12, oy - u / 2 - 18, '#38bdf8', 15, 'center', '800');

      // Right proof & Pi box
      ctx.fillStyle = 'rgba(15,23,42,0.92)'; ctx.strokeStyle = '#f87171'; ctx.lineWidth = 2;
      rRect(ctx, 686, 150, 550, 175, 12); ctx.fill(); ctx.stroke();
      txt(ctx, 'HIPPASUS PROOF BY CONTRADICTION (√2 ∉ Q)', 708, 178, '#f87171', 16, 'left', '800');
      txt(ctx, '1. Assume √2 = p/q (co-prime)  =>  p² = 2q²', 708, 212, '#ffffff', 15, 'left', '600');
      txt(ctx, '2. p² even => p = 2k => 4k² = 2q² => q² = 2k² (q even!)', 708, 244, '#38bdf8', 15, 'left', '600');
      txt(ctx, '3. Both p, q share factor 2 — CONTRADICTION! √2 is Irrational', 708, 278, '#facc15', 15, 'left', '800');

      ctx.fillStyle = 'rgba(15,23,42,0.92)'; ctx.strokeStyle = '#34d399'; ctx.lineWidth = 2;
      rRect(ctx, 686, 342, 550, 168, 12); ctx.fill(); ctx.stroke();
      txt(ctx, 'MADHAVA (14th c.) & ARYABHATA (499 CE): π', 708, 370, '#34d399', 16, 'left', '800');
      txt(ctx, 'Aryabhata: π ≈ 3927 / 1250 = 3.1416 (asanna)', 708, 408, '#ffffff', 15, 'left', '600');
      txt(ctx, 'Madhava Series: π = 4 × (1 - 1/3 + 1/5 - 1/7 + ...)', 708, 444, '#facc15', 15.5, 'left', '800');
      txt(ctx, 'Lambert (1761): Proved π is Irrational!', 708, 478, '#cbd5e1', 14.5, 'left', '600');

    } else if (vis === 'concept_decimals_cyclic') {
      // Full-screen Terminating vs Repeating + Cyclic Wheel 142857
      const cols = [
        ['TERMINATING DECIMALS', 'q = 2^m × 5^n ONLY!', 'Example: 3/20 = 3/(2²×5) = 15/100 = 0.15', '#34d399'],
        ['REPEATING (NON-TERMINATING)', 'Other prime factors in q', 'Example: 5/11 = 0.4545... | 0.6̄ = 6/9 = 2/3', '#38bdf8'],
      ];
      cols.forEach((c, i) => {
        const cx = 44 + i * 390;
        ctx.fillStyle = 'rgba(15,23,42,0.9)'; ctx.strokeStyle = c[3]; ctx.lineWidth = 2;
        rRect(ctx, cx, 152, 370, 355, 14); ctx.fill(); ctx.stroke();
        txt(ctx, c[0], cx + 20, 188, c[3], 16, 'left', '800');
        txt(ctx, c[1], cx + 20, 230, '#ffffff', 18, 'left', '800');
        txt(ctx, c[2], cx + 20, 278, '#cbd5e1', 14.5, 'left', '600');
        if (i === 0) {
          txt(ctx, 'Case 1: 0.35 = 35/100 = 7/20', cx + 20, 340, '#34d399', 15, 'left', '700');
          txt(ctx, 'Prime factors of q: 2 and/or 5', cx + 20, 376, '#facc15', 15, 'left', '700');
        } else {
          txt(ctx, 'Case 2 (Pure): 0.45̄ => 99x = 45', cx + 20, 340, '#38bdf8', 15, 'left', '700');
          txt(ctx, 'Case 3 (Mixed): 0.16̄ => 90x = 15', cx + 20, 376, '#facc15', 15, 'left', '700');
        }
      });

      // Right: Animated Cyclic Wheel 142857!
      const wcx = 1030, wcy = 330, wr = 112;
      ctx.fillStyle = 'rgba(15,23,42,0.9)'; ctx.strokeStyle = '#facc15'; ctx.lineWidth = 2;
      rRect(ctx, 824, 152, 412, 355, 14); ctx.fill(); ctx.stroke();
      txt(ctx, 'CYCLIC GEM: 1/7 = 0.142857̄', wcx, 182, '#facc15', 17, 'center', '800');
      const digits = ['1', '4', '2', '8', '5', '7'];
      ctx.strokeStyle = 'rgba(56,189,248,0.45)'; ctx.lineWidth = 2.5;
      ctx.beginPath(); ctx.arc(wcx, wcy, wr, 0, Math.PI * 2); ctx.stroke();
      digits.forEach((d, idx) => {
        const ang = (Math.PI * 2 * idx) / 6 - Math.PI / 2 + t * 0.35;
        const dx = wcx + wr * Math.cos(ang), dy = wcy + wr * Math.sin(ang);
        ctx.fillStyle = '#041226'; ctx.strokeStyle = '#38bdf8'; ctx.lineWidth = 2;
        ctx.beginPath(); ctx.arc(dx, dy, 22, 0, Math.PI * 2); ctx.fill(); ctx.stroke();
        txt(ctx, d, dx, dy, '#ffffff', 18, 'center', '800');
      });
      txt(ctx, '×1..×6 just rotates the circle!', wcx, 480, '#34d399', 14.5, 'center', '700');

    } else {
      // concept_number_evolution: Nested Real Number System N ⊂ Z ⊂ Q ∪ I = R (+ i)
      ctx.fillStyle = 'rgba(15,23,42,0.88)'; ctx.strokeStyle = '#38bdf8'; ctx.lineWidth = 2.5;
      rRect(ctx, 44, 152, 820, 355, 16); ctx.fill(); ctx.stroke();
      txt(ctx, 'REAL NUMBERS (R) = RATIONAL (Q) ∪ IRRATIONAL (I)', 454, 180, '#facc15', 17, 'center', '800');

      // Rational box
      ctx.fillStyle = 'rgba(56,189,248,0.10)'; ctx.strokeStyle = '#38bdf8'; ctx.lineWidth = 2;
      rRect(ctx, 72, 206, 460, 280, 14); ctx.fill(); ctx.stroke();
      txt(ctx, 'RATIONAL NUMBERS (Q): p/q, q!=0', 302, 228, '#38bdf8', 15, 'center', '800');

      // Integers box
      ctx.fillStyle = 'rgba(52,211,153,0.12)'; ctx.strokeStyle = '#34d399';
      rRect(ctx, 98, 250, 408, 214, 12); ctx.fill(); ctx.stroke();
      txt(ctx, 'INTEGERS (Z): ..., -2, -1, 0, 1, 2, ...', 302, 274, '#34d399', 14.5, 'center', '800');

      // Natural box
      ctx.fillStyle = 'rgba(250,204,21,0.14)'; ctx.strokeStyle = '#facc15';
      rRect(ctx, 134, 300, 336, 138, 12); ctx.fill(); ctx.stroke();
      txt(ctx, 'NATURAL NUMBERS (N): {1, 2, 3, ...}', 302, 334, '#facc15', 15, 'center', '800');
      txt(ctx, '+ Zero (Shunya = 0)', 302, 376, '#ffffff', 14.5, 'center', '700');

      // Irrational box beside Q
      ctx.fillStyle = 'rgba(248,113,113,0.12)'; ctx.strokeStyle = '#f87171';
      rRect(ctx, 558, 206, 282, 280, 14); ctx.fill(); ctx.stroke();
      txt(ctx, 'IRRATIONAL (I)', 699, 232, '#f87171', 16, 'center', '800');
      txt(ctx, '√2 = 1.41421...', 699, 285, '#ffffff', 15, 'center', '700');
      txt(ctx, 'π = 3.14159...', 699, 325, '#ffffff', 15, 'center', '700');
      txt(ctx, '√3, √5, √10', 699, 365, '#ffffff', 15, 'center', '700');
      txt(ctx, 'Non-terminating,', 699, 412, '#cbd5e1', 13.5, 'center', '600');
      txt(ctx, 'Non-repeating!', 699, 436, '#cbd5e1', 13.5, 'center', '600');

      // Imaginary card on right
      ctx.fillStyle = 'rgba(168,85,247,0.14)'; ctx.strokeStyle = '#c084fc'; ctx.lineWidth = 2;
      rRect(ctx, 888, 152, 348, 355, 16); ctx.fill(); ctx.stroke();
      txt(ctx, 'BEYOND THE REAL LINE', 1062, 188, '#c084fc', 16, 'center', '800');
      txt(ctx, 'i = √(-1)', 1062, 270, '#ffffff', 36, 'center', '800');
      txt(ctx, 'Imaginary Numbers', 1062, 330, '#facc15', 17, 'center', '800');
      txt(ctx, 'Used in electronics,', 1062, 386, '#cbd5e1', 14, 'center', '600');
      txt(ctx, 'quantum mechanics &', 1062, 410, '#cbd5e1', 14, 'center', '600');
      txt(ctx, 'mobile phones!', 1062, 434, '#cbd5e1', 14, 'center', '600');
    }

    // Bottom Synced Key Explanation Bar (y: 526..634)
    const rows = page.rows || [];
    const r = rows[clamp(activeIdx, 0, Math.max(0, rows.length - 1))];
    if (r) {
      ctx.fillStyle = 'rgba(15, 23, 42, 0.94)';
      ctx.strokeStyle = '#38bdf8';
      ctx.lineWidth = 1.6;
      rRect(ctx, 44, 526, 1192, 108, 12); ctx.fill(); ctx.stroke();
      txt(ctx, r.tag || '', 66, 554, '#facc15', 15, 'left', '800');
      const lines = (r.text || '').split('\n').slice(0, 2);
      lines.forEach((ln, li) => {
        txt(ctx, ln, 66, 582 + li * 26, '#f8fafc', 15.5, 'left', '600', '"Kalam", cursive');
      });
      const caps = r.caps || [];
      if (caps.length) {
        const cap = caps[Math.min(caps.length - 1, Math.floor(activeProg * caps.length))];
        rRect(ctx, 976, 540, 240, 32, 8);
        ctx.fillStyle = 'rgba(56,189,248,0.16)'; ctx.fill();
        txt(ctx, cap, 1096, 556, '#38bdf8', 13.5, 'center', '800');
      }
    }
    ctx.restore();
  }

  // =========================================================
  // DIVIDED-SCREEN SOLVE VISUALS (mode === "split", Right Pane)
  // =========================================================
  function draw(ctx, visual, x, y, w, h, prog, t) {
    const rx = 736, ry = 132, rw = 516, rh = 466;
    ctx.save();
    ctx.fillStyle = 'rgba(255,255,255,0.03)';
    ctx.fillRect(rx, ry, rw, rh);
    ctx.strokeStyle = '#ffffff';
    ctx.lineWidth = 2.8;
    ctx.strokeRect(rx, ry, rw, rh);

    const p1 = clamp(prog * 2.4, 0, 1);

    if (visual === 'solve_ex3_1' || visual === 'solve_ex3_2' || visual === 'solve_ex3_3') {
      txt(ctx, 'REAL NUMBER LINE & ARITHMETIC CHECK', rx + 14, ry + 24, '#ffffff', 19, 'left', '700', '"Cabin Sketch", cursive');
      drawGraphPaperBg(ctx, rx + 14, ry + 48, rw - 28, 220);
      if (visual === 'solve_ex3_1') {
        drawNumberLine(ctx, rx + 44, ry + 160, rw - 88, 0, 20, null, [[11, '11', '#38bdf8'], [13, '13', '#38bdf8'], [17, '17', '#38bdf8'], [19, '19', '#facc15']], p1);
        txt(ctx, 'Lothal: 2 bags -> 15 ingots | 12 bags -> 6×15 = 90 ingots!', rx + rw / 2, ry + 320, '#34d399', 15, 'center', '700', '"Kalam", cursive');
        txt(ctx, 'Primes after 19: 23, 29, 31  |  Hand joints = 12 (Base-12)', rx + rw / 2, ry + 365, '#facc15', 14.5, 'center', '700', '"Kalam", cursive');
      } else if (visual === 'solve_ex3_2') {
        drawNumberLine(ctx, rx + 44, ry + 160, rw - 88, -12, 6, null, [[-11, 'Ladakh -11°C', '#38bdf8'], [0, '0°C', '#facc15'], [4, 'Noon +4°C', '#34d399']], p1);
        txt(ctx, 'Trader: -850 + 1200 - 450 = -₹100 (Net Debt)', rx + rw / 2, ry + 320, '#f87171', 15, 'center', '700', '"Kalam", cursive');
        txt(ctx, '(-12)×5 = -60 | (-8)×(-7) = +56 | 0-(-14) = +14', rx + rw / 2, ry + 365, '#34d399', 14.5, 'center', '700', '"Kalam", cursive');
      } else {
        drawNumberLine(ctx, rx + 44, ry + 160, rw - 88, -2, 4, null, [[-0.6, '-3/5', '#f87171'], [0.67, '2/3', '#38bdf8'], [1.25, '5/4', '#34d399'], [3, '9/3=3', '#facc15']], p1);
        txt(ctx, 'Q7 Distributive: 7/9 × (6/7 - 3/4) = 2/3 - 7/12 = 1/12', rx + rw / 2, ry + 320, '#38bdf8', 15, 'center', '700', '"Kalam", cursive');
        txt(ctx, 'Q8: 5/6(x + 3/5) = 5/6 x + 1/2 -> True for ALL x ∈ Q!', rx + rw / 2, ry + 365, '#facc15', 14.5, 'center', '700', '"Kalam", cursive');
      }
      ctx.fillStyle = 'rgba(56,189,248,0.14)'; ctx.fillRect(rx + 12, ry + rh - 42, rw - 24, 32);
      ctx.strokeStyle = '#38bdf8'; ctx.lineWidth = 1.5; ctx.strokeRect(rx + 12, ry + rh - 42, rw - 24, 32);
      txt(ctx, 'Step-by-Step NCERT Solution Verified ✔', rx + rw / 2, ry + rh - 26, '#38bdf8', 14, 'center', '700', '"Kalam", cursive');

    } else if (visual === 'solve_ex3_4' || visual === 'solve_ex3_5') {
      txt(ctx, visual === 'solve_ex3_4' ? 'REAL NUMBER LINE: EXERCISE 3.4' : 'DECIMAL & p/q VERIFIER: EX 3.5', rx + 14, ry + 24, '#ffffff', 19, 'left', '700', '"Cabin Sketch", cursive');
      drawGraphPaperBg(ctx, rx + 14, ry + 48, rw - 28, 220);
      if (visual === 'solve_ex3_4') {
        drawNumberLine(ctx, rx + 44, ry + 160, rw - 88, -2, 2, null, [[-1.25, '-5/4', '#f87171'], [0.67, '2/3', '#38bdf8'], [1.5, '1 1/2', '#34d399']], p1);
        txt(ctx, 'Q4 Tailor: 15 3/4 ÷ 2 1/4 = (63/4) ÷ (9/4) = 7 Kurtas!', rx + rw / 2, ry + 320, '#facc15', 15.5, 'center', '700', '"Kalam", cursive');
        txt(ctx, 'Q2 Between -1/2 & 1/4: -1/4, 0, 1/8', rx + rw / 2, ry + 365, '#34d399', 15, 'center', '700', '"Kalam", cursive');
      } else {
        drawNumberLine(ctx, rx + 44, ry + 160, rw - 88, 0, 2, null, [[0.35, '7/20=0.35', '#34d399'], [0.999, '0.9̄ = 1', '#facc15'], [1.01, '1.01001... (I)', '#f87171']], p1);
        txt(ctx, 'Q4 Proof: x = 0.999... => 10x - x = 9 => 9x = 9 => x = 1!', rx + rw / 2, ry + 320, '#facc15', 15, 'center', '700', '"Kalam", cursive');
        txt(ctx, '7/20 (2²×5) & 13/250 (2×5³) Terminate | 4/15 Repeats', rx + rw / 2, ry + 365, '#38bdf8', 14.5, 'center', '700', '"Kalam", cursive');
      }
      ctx.fillStyle = 'rgba(56,189,248,0.14)'; ctx.fillRect(rx + 12, ry + rh - 42, rw - 24, 32);
      ctx.strokeStyle = '#38bdf8'; ctx.lineWidth = 1.5; ctx.strokeRect(rx + 12, ry + rh - 42, rw - 24, 32);
      txt(ctx, 'Real Graph Paper Number Line Check ✔', rx + rw / 2, ry + rh - 26, '#38bdf8', 14, 'center', '700', '"Kalam", cursive');

    } else if (visual === 'solve_eoc_spiral') {
      // Fig 3.14 Square Root Spiral animated on Graph Paper!
      txt(ctx, 'FIG 3.14: THE SQUARE ROOT SPIRAL (Q16)', rx + 14, ry + 24, '#ffffff', 19, 'left', '700', '"Cabin Sketch", cursive');
      drawGraphPaperBg(ctx, rx + 14, ry + 48, rw - 28, 360);
      const cx = rx + rw / 2 + 10, cy = ry + 235, unit = 44;
      let px = cx + unit, py = cy;
      let ang = 0;
      const maxTri = Math.max(1, Math.min(12, Math.floor(p1 * 13)));
      const cols = ['#38bdf8', '#34d399', '#facc15', '#f87171', '#c084fc'];
      for (let n = 1; n <= maxTri; n++) {
        const hyp = Math.sqrt(n);
        const nx = cx + Math.cos(ang) * hyp * unit;
        const ny = cy - Math.sin(ang) * hyp * unit;
        const dAng = Math.atan2(1, hyp);
        const nextX = cx + Math.cos(ang + dAng) * Math.sqrt(n + 1) * unit;
        const nextY = cy - Math.sin(ang + dAng) * Math.sqrt(n + 1) * unit;
        ctx.fillStyle = cols[n % cols.length] + '33';
        ctx.strokeStyle = cols[n % cols.length];
        ctx.lineWidth = 2;
        ctx.beginPath(); ctx.moveTo(cx, cy); ctx.lineTo(nx, ny); ctx.lineTo(nextX, nextY); ctx.closePath();
        ctx.fill(); ctx.stroke();
        if (n <= 6) {
          txt(ctx, '√' + (n + 1), (cx + nextX) / 2, (cy + nextY) / 2, '#ffffff', 11.5, 'center', '800');
        }
        ang += dAng;
      }
      ctx.fillStyle = 'rgba(56,189,248,0.14)'; ctx.fillRect(rx + 12, ry + rh - 42, rw - 24, 32);
      ctx.strokeStyle = '#38bdf8'; ctx.lineWidth = 1.5; ctx.strokeRect(rx + 12, ry + rh - 42, rw - 24, 32);
      txt(ctx, 'Hypotenuses = √2, √3, √4, √5, ..., √(n+1)!', rx + rw / 2, ry + rh - 26, '#38bdf8', 14, 'center', '700', '"Kalam", cursive');

    } else {
      // EOC Q1-Q15 Graph Paper Verifier
      txt(ctx, 'REAL GRAPH PAPER: EOC VERIFICATION', rx + 14, ry + 24, '#ffffff', 19, 'left', '700', '"Cabin Sketch", cursive');
      drawGraphPaperBg(ctx, rx + 14, ry + 48, rw - 28, 220);
      drawNumberLine(ctx, rx + 44, ry + 160, rw - 88, 0, 4, null, [[0.532, '0.532', '#38bdf8'], [1.155, '1.15̄', '#34d399'], [2.236, '√5', '#facc15'], [3.5, '(a+b)/2', '#f87171']], p1);
      txt(ctx, '3/50 = 0.06 (Term)  |  2/9 = 0.2̄ (Repeat)  |  18/125 = 0.144 (3 dec)', rx + rw / 2, ry + 320, '#34d399', 14.5, 'center', '700', '"Kalam", cursive');
      txt(ctx, '*Q14: (x+y+z)² = 0 + 2(0) => x²+y²+z² = 0 => x = y = z = 0!', rx + rw / 2, ry + 365, '#facc15', 14.5, 'center', '700', '"Kalam", cursive');
      ctx.fillStyle = 'rgba(56,189,248,0.14)'; ctx.fillRect(rx + 12, ry + rh - 42, rw - 24, 32);
      ctx.strokeStyle = '#38bdf8'; ctx.lineWidth = 1.5; ctx.strokeRect(rx + 12, ry + rh - 42, rw - 24, 32);
      txt(ctx, 'Complete Chapter 3 Exercises Verified ✔', rx + rw / 2, ry + rh - 26, '#38bdf8', 14, 'center', '700', '"Kalam", cursive');
    }

    ctx.restore();
  }

  return { draw, drawFullConcept };
})();
"""


def write_engine(out_dir):
    os.makedirs(out_dir, exist_ok=True)
    p = os.path.join(out_dir, "maths9_ch3_engine.js")
    with open(p, "w", encoding="utf-8") as f:
        f.write(ENGINE_JS.strip() + "\n")
    print(f"[{out_dir}] Wrote maths9_ch3_engine.js ({len(ENGINE_JS):,} chars)")
