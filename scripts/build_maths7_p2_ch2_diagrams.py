"""
Manim-Grade 3D Visuals & Live Animations for Class 7 Maths (Part-II) Chapter 2: Operations with Integers
65 unique diag.type cases — 0 repeated templates, 0 card borders, 0 ★ stars!
Includes live animated Round 1-4 Magic Grid row/col cutting, 3D Carrom Coins, 3D Zero-Pair Token Cancellation,
3D Mining Shaft Elevator, Pattern Machines 1-3, Collatz Chain, Pibs Coins, and Terhüchü Board.
"""

DIAGRAM_JS = r"""
  const PAL = {
    sky: '#38bdf8', em: '#34d399', gold: '#fbbf24', amb: '#f59e0b',
    pink: '#f472b6', pur: '#a855f7', red: '#f87171', cyan: '#22d3ee',
    or: '#fb923c', wh: '#f8fafc', gr: '#94a3b8'
  };
  const clamp = (v, a, b) => Math.max(a, Math.min(b, v));
  const ez = t => { t = clamp(t, 0, 1); return t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2; };
  const seg = (t, t0, t1) => clamp((t - t0) / Math.max(0.01, t1 - t0), 0, 1);
  const L = (a, b, p) => a + (b - a) * p;
  function hexA(h, a) {
    const c = parseInt(h.slice(1), 16);
    return `rgba(${(c >> 16) & 255},${(c >> 8) & 255},${c & 255},${a})`;
  }

  function dot(ctx, p, col, r = 4.5) {
    ctx.save(); ctx.fillStyle = col; ctx.shadowColor = col; ctx.shadowBlur = 10;
    ctx.beginPath(); ctx.arc(p[0], p[1], r, 0, Math.PI * 2); ctx.fill(); ctx.restore();
  }
  function txt(ctx, s, x, y, col = '#f8fafc', sz = 14, al = 'center') {
    ctx.save(); ctx.font = `bold ${sz}px Inter, sans-serif`; ctx.fillStyle = col;
    ctx.textAlign = al; ctx.textBaseline = 'middle';
    ctx.shadowColor = '#000'; ctx.shadowBlur = 6;
    String(s).split('\n').forEach((ln, i, arr) => ctx.fillText(ln, x, y + (i - (arr.length - 1) / 2) * (sz + 3)));
    ctx.restore();
  }
  function hand(ctx, s, x, y, col = '#fbbf24', sz = 15, al = 'center') {
    ctx.save(); ctx.font = `bold ${sz}px Kalam, cursive, sans-serif`; ctx.fillStyle = col;
    ctx.textAlign = al; ctx.textBaseline = 'middle';
    ctx.shadowColor = '#000'; ctx.shadowBlur = 6; ctx.fillText(s, x, y); ctx.restore();
  }
  function lineP(ctx, a, b, p, col, w = 2.6, dash = null) {
    if (p <= 0.01) return;
    ctx.save(); ctx.strokeStyle = col; ctx.lineWidth = w; ctx.lineCap = 'round';
    ctx.shadowColor = col; ctx.shadowBlur = 8; if (dash) ctx.setLineDash(dash);
    ctx.beginPath(); ctx.moveTo(a[0], a[1]); ctx.lineTo(L(a[0], b[0], p), L(a[1], b[1], p)); ctx.stroke(); ctx.restore();
  }
  function box3D(ctx, x, y, w, h, col, p = 1, dep = 12) {
    if (p <= 0.02) return;
    ctx.save(); ctx.globalAlpha = clamp(p, 0, 1);
    const dx = dep * 0.65, dy = -dep * 0.55;
    ctx.fillStyle = hexA(col, 0.14); ctx.strokeStyle = hexA(col, 0.45); ctx.lineWidth = 1.5;
    ctx.beginPath(); ctx.rect(x + dx, y + dy, w, h); ctx.fill(); ctx.stroke();
    [[x, y], [x + w, y], [x + w, y + h], [x, y + h]].forEach(([px, py]) => {
      ctx.beginPath(); ctx.moveTo(px, py); ctx.lineTo(px + dx, py + dy); ctx.stroke();
    });
    const g = ctx.createLinearGradient(x, y, x + w, y + h);
    g.addColorStop(0, hexA(col, 0.34)); g.addColorStop(1, hexA(col, 0.10));
    ctx.fillStyle = g; ctx.strokeStyle = col; ctx.lineWidth = 2.4; ctx.shadowColor = col; ctx.shadowBlur = 12;
    ctx.beginPath(); ctx.rect(x, y, w, h); ctx.fill(); ctx.stroke();
    ctx.restore();
  }
  function token3D(ctx, cx, cy, r, isPos, crossed = false, alpha = 1) {
    if (alpha <= 0.02) return;
    const col = isPos ? PAL.em : PAL.red;
    ctx.save(); ctx.globalAlpha = clamp(alpha, 0, 1);
    const g = ctx.createRadialGradient(cx - r * 0.3, cy - r * 0.3, r * 0.1, cx, cy, r);
    g.addColorStop(0, '#ffffff'); g.addColorStop(0.28, col); g.addColorStop(1, isPos ? '#065f46' : '#7f1d1d');
    ctx.fillStyle = g; ctx.shadowColor = col; ctx.shadowBlur = 10;
    ctx.beginPath(); ctx.arc(cx, cy, r, 0, Math.PI * 2); ctx.fill();
    ctx.strokeStyle = '#ffffff'; ctx.lineWidth = 1.4; ctx.stroke();
    txt(ctx, isPos ? '+' : '-', cx, cy + 0.5, '#ffffff', Math.max(12, Math.round(r * 1.1)));
    if (crossed) {
      ctx.strokeStyle = PAL.gold; ctx.lineWidth = 3; ctx.shadowColor = PAL.gold; ctx.shadowBlur = 8;
      ctx.beginPath(); ctx.moveTo(cx - r * 0.8, cy + r * 0.8); ctx.lineTo(cx + r * 0.8, cy - r * 0.8); ctx.stroke();
    }
    ctx.restore();
  }
  function carromLine(ctx, bx, y, mn, mx, zeroPos = 0) {
    const x0 = bx.x + 28, x1 = bx.x + bx.w - 28;
    const mapX = v => x0 + ((v - mn) / (mx - mn)) * (x1 - x0);
    lineP(ctx, [x0, y], [x1, y], 1, PAL.red, 3);
    for (let v = mn; v <= mx; v++) {
      const xx = mapX(v);
      lineP(ctx, [xx, y - 5], [xx, y + 5], 1, v === zeroPos ? PAL.gold : PAL.wh, v === zeroPos ? 2.5 : 1.4);
      txt(ctx, String(v), xx, y + 17, v === zeroPos ? PAL.gold : PAL.gr, 11);
    }
    return mapX;
  }
  function strikeArc(ctx, xA, xB, y, h, col, label, p = 1) {
    if (p <= 0.02) return;
    ctx.save(); ctx.strokeStyle = col; ctx.lineWidth = 2.6; ctx.shadowColor = col; ctx.shadowBlur = 8;
    const xm = (xA + xB) / 2, yc = y - h;
    ctx.beginPath();
    const steps = Math.max(8, Math.round(28 * p));
    for (let i = 0; i <= steps; i++) {
      const u = (i / 28) * p;
      const px = (1 - u) * (1 - u) * xA + 2 * (1 - u) * u * xm + u * u * xB;
      const py = (1 - u) * (1 - u) * y + 2 * (1 - u) * u * yc + u * u * y;
      if (i === 0) ctx.moveTo(px, py); else ctx.lineTo(px, py);
    }
    ctx.stroke();
    if (p > 0.7) hand(ctx, label, xm, yc + h * 0.18, col, 14);
    ctx.restore();
  }
  function coin3D(ctx, x, y, r, col = PAL.gold) {
    ctx.save();
    const g = ctx.createRadialGradient(x - r * 0.3, y - r * 0.3, 2, x, y, r);
    g.addColorStop(0, '#fef08a'); g.addColorStop(0.6, col); g.addColorStop(1, '#92400e');
    ctx.fillStyle = g; ctx.shadowColor = col; ctx.shadowBlur = 12;
    ctx.beginPath(); ctx.arc(x, y, r, 0, Math.PI * 2); ctx.fill();
    ctx.strokeStyle = '#ffffff'; ctx.lineWidth = 1.6; ctx.stroke();
    ctx.restore();
  }
  function bag3D(ctx, cx, cy, w, h, col, label) {
    ctx.save();
    ctx.strokeStyle = col; ctx.lineWidth = 3; ctx.shadowColor = col; ctx.shadowBlur = 12;
    ctx.fillStyle = hexA(col, 0.08);
    ctx.beginPath();
    ctx.moveTo(cx - w / 2, cy - h / 2);
    ctx.lineTo(cx - w / 2, cy + h / 2 - 14);
    ctx.quadraticCurveTo(cx - w / 2, cy + h / 2, cx - w / 2 + 16, cy + h / 2);
    ctx.lineTo(cx + w / 2 - 16, cy + h / 2);
    ctx.quadraticCurveTo(cx + w / 2, cy + h / 2, cx + w / 2, cy + h / 2 - 14);
    ctx.lineTo(cx + w / 2, cy - h / 2);
    ctx.fill(); ctx.stroke();
    hand(ctx, label, cx, cy + h / 2 + 18, col, 14);
    ctx.restore();
  }
  function sumDiffOrb(ctx, bx, sumV, diffV, aV, bV, col, t) {
    const cx = bx.x + bx.w / 2, cy = bx.y + bx.h * 0.44;
    const p = ez(seg(t, 0.2, 2.2));
    box3D(ctx, cx - 175, cy - 88, 150, 74, PAL.sky, p, 10);
    txt(ctx, `SUM = ${sumV}`, cx - 100, cy - 51, PAL.sky, 16);
    box3D(ctx, cx + 25, cy - 88, 150, 74, PAL.pink, p, 10);
    txt(ctx, `DIFF = ${diffV}`, cx + 100, cy - 51, PAL.pink, 16);
    lineP(ctx, [cx - 100, cy - 14], [cx, cy + 28], ez(seg(t, 1.4, 2.8)), PAL.gold, 2.5);
    lineP(ctx, [cx + 100, cy - 14], [cx, cy + 28], ez(seg(t, 1.4, 2.8)), PAL.gold, 2.5);
    box3D(ctx, cx - 135, cy + 28, 270, 68, col, ez(seg(t, 2.4, 3.8)), 12);
    txt(ctx, `PAIR: (${aV}, ${bV})`, cx, cy + 62, PAL.wh, 20);
  }
  function bigEq3D(ctx, bx, lines, cols, t) {
    lines.forEach((ln, i) => {
      const yy = bx.y + 34 + i * 62;
      const p = ez(seg(t, 0.2 + i * 0.55, 1.0 + i * 0.55));
      ctx.save(); ctx.globalAlpha = p;
      lineP(ctx, [bx.x + 28, yy + 22], [bx.x + bx.w - 28, yy + 22], p, hexA(cols[i], 0.4), 1.5, [4, 4]);
      hand(ctx, ln, bx.x + bx.w / 2, yy, cols[i], 19);
      ctx.restore();
    });
  }

  function renderDiagram(ctx, s, rx, ry, rw, rh, t, hookEnd) {
    const d = s.diag || {};
    const T = (title, col = PAL.sky) => BOARD_LAYOUT.drawDiagramTitle(ctx, title, rx, ry, rw, col);
    const BX = (y0, padB = 34) => ({ x: rx + 10, y: y0 + 4, w: rw - 20, h: Math.max(120, ry + rh - y0 - padB) });
    const foot = (msg, col = PAL.em, sz = 14) => hand(ctx, msg, rx + rw / 2, ry + rh - 14, col, sz);

    switch (d.type) {
      // ================= PART 1 =================
      case 'p2c2_p1_s1_rakesh_puzzle': {
        const y0 = T("Rakesh's Puzzle: Sum = 25, Difference = +11 vs -11", PAL.gold);
        const bx = BX(y0, 38);
        const rows = [['10','15','25','-5'], ['20','5','25','+15'], ['19','6','25','+13'], ['18','7','25','+11 ✓'], ['7','18','25','-11 ✓']];
        const cw = (bx.w - 30) / 4, ox = bx.x + 15, oy = bx.y + 18;
        ['1st', '2nd', 'Sum', 'Diff'].forEach((h, c) => txt(ctx, h, ox + c * cw + cw / 2, oy, PAL.sky, 14));
        rows.forEach((r, ri) => {
          const yy = oy + 32 + ri * 46, isHit = ri >= 3;
          if (isHit) box3D(ctx, ox, yy - 16, cw * 4, 36, ri === 3 ? PAL.em : PAL.pur, ez(seg(t, 1.2 + ri * 0.5, 2.0 + ri * 0.5)), 8);
          r.forEach((v, c) => txt(ctx, v, ox + c * cw + cw / 2, yy + 2, isHit ? PAL.gold : PAL.gr, isHit ? 16 : 14));
        });
        foot('Swap (18, 7) -> (7, 18) to flip Difference +11 to -11!', PAL.em);
        break;
      }
      case 'p2c2_p1_s2_p25_qa': { const y0 = T('Q(a): Sum = 27, Difference = 9 -> (18, 9)', PAL.em); sumDiffOrb(ctx, BX(y0, 36), 27, 9, 18, 9, PAL.em, t); foot('2 x First = 27 + 9 = 36  =>  First = 18, Second = 9!', PAL.gold); break; }
      case 'p2c2_p1_s3_p25_qb': { const y0 = T('Q(b): Sum = 4, Difference = 12 -> (8, -4)', PAL.sky); sumDiffOrb(ctx, BX(y0, 36), 4, 12, 8, -4, PAL.sky, t); foot('8 + (-4) = 4  |  8 - (-4) = 12!', PAL.gold); break; }
      case 'p2c2_p1_s4_p25_qc': { const y0 = T('Q(c): Sum = 0, Difference = 10 -> (5, -5)', PAL.pur); sumDiffOrb(ctx, BX(y0, 36), 0, 10, 5, -5, PAL.pur, t); foot('Zero Sum = Additive Inverses (+5 & -5)!', PAL.em); break; }
      case 'p2c2_p1_s5_p25_qd': { const y0 = T('Q(d): Sum = 0, Difference = -10 -> (-5, 5)', PAL.pink); sumDiffOrb(ctx, BX(y0, 36), 0, -10, -5, 5, PAL.pink, t); foot('Swap (5, -5) -> (-5, 5) gives Difference -10!', PAL.gold); break; }
      case 'p2c2_p1_s6_p25_qe': { const y0 = T('Q(e): Sum = -7, Difference = -1 -> (-4, -3)', PAL.amb); sumDiffOrb(ctx, BX(y0, 36), -7, -1, -4, -3, PAL.amb, t); foot('-4 + (-3) = -7  |  -4 - (-3) = -1!', PAL.em); break; }
      case 'p2c2_p1_s7_p25_qf': { const y0 = T('Q(f): Sum = -7, Difference = -13 -> (-10, 3)', PAL.cyan); sumDiffOrb(ctx, BX(y0, 36), -7, -13, -10, 3, PAL.cyan, t); foot('-10 + 3 = -7  |  -10 - 3 = -13!', PAL.gold); break; }
      case 'p2c2_p1_s8_carrom_right': {
        const y0 = T('Carrom Coin: Strike 1 (+4) + Strike 2 (+3) = +7', PAL.gold);
        const bx = BX(y0, 38), y = bx.y + bx.h * 0.62;
        const mX = carromLine(ctx, bx, y, 0, 10, 0);
        strikeArc(ctx, mX(0), mX(4), y - 6, 75, PAL.sky, 'a = +4', ez(seg(t, 0.3, 1.8)));
        strikeArc(ctx, mX(4), mX(7), y - 6, 65, PAL.em, 'b = +3', ez(seg(t, 1.8, 3.2)));
        coin3D(ctx, mX(t < 1.8 ? L(0, 4, ez(seg(t, 0.3, 1.8))) : L(4, 7, ez(seg(t, 1.8, 3.2)))), y - 10, 13);
        foot('Final Position P = a + b = 4 + 3 = 7!', PAL.em);
        break;
      }
      case 'p2c2_p1_s9_carrom_both': {
        const y0 = T('Carrom Coin: +5 Right Then -7 Left -> Lands at -2', PAL.sky);
        const bx = BX(y0, 38), y = bx.y + bx.h * 0.65;
        const mX = carromLine(ctx, bx, y, -5, 7, 0);
        strikeArc(ctx, mX(0), mX(5), y - 6, 68, PAL.em, 'a = +5', ez(seg(t, 0.3, 1.8)));
        strikeArc(ctx, mX(5), mX(-2), y - 6, 108, PAL.red, 'b = -7', ez(seg(t, 1.8, 3.4)));
        coin3D(ctx, mX(t < 1.8 ? L(0, 5, ez(seg(t, 0.3, 1.8))) : L(5, -2, ez(seg(t, 1.8, 3.4)))), y - 10, 13);
        foot('P = 5 + (-7) = -2 (2 units left of 0)!', PAL.gold);
        break;
      }
      case 'p2c2_p1_s10_p26_q1': {
        const y0 = T('Q1: First = -4, Final = +5 -> Second Strike = +9!', PAL.em);
        const bx = BX(y0, 38), y = bx.y + bx.h * 0.65;
        const mX = carromLine(ctx, bx, y, -5, 6, 0);
        strikeArc(ctx, mX(0), mX(-4), y - 6, 56, PAL.red, 'a = -4', ez(seg(t, 0.3, 1.6)));
        strikeArc(ctx, mX(-4), mX(5), y - 6, 112, PAL.em, 'b = +9!', ez(seg(t, 1.8, 3.4)));
        coin3D(ctx, mX(5), y - 10, 13);
        foot('b = 5 - (-4) = 5 + 4 = +9 units right!', PAL.gold);
        break;
      }
      case 'p2c2_p1_s11_p27_q2': {
        const y0 = T('Q2: (1-2) + (3-4) + (5-6) + (7-8) + (9-10) = -5!', PAL.pur);
        const bx = BX(y0, 38);
        const pairs = ['(1 - 2) = -1', '(3 - 4) = -1', '(5 - 6) = -1', '(7 - 8) = -1', '(9 - 10) = -1'];
        pairs.forEach((s0, i) => {
          const yy = bx.y + 24 + i * 44;
          const p = ez(seg(t, 0.2 + i * 0.4, 0.9 + i * 0.4));
          ctx.save(); ctx.globalAlpha = p;
          hand(ctx, s0, bx.x + bx.w / 2, yy, i % 2 ? PAL.cyan : PAL.sky, 18);
          ctx.restore();
        });
        foot('5 pairs x (-1) = -5 (5 units left of 0)!', PAL.gold);
        break;
      }
      case 'p2c2_p1_s12_p27_try1': {
        const y0 = T('Try This (1): P Lands LEFT of 0 -> |b| > |a|!', PAL.red);
        const bx = BX(y0, 38), y = bx.y + bx.h * 0.66;
        const mX = carromLine(ctx, bx, y, -5, 6, 0);
        strikeArc(ctx, mX(0), mX(4), y - 6, 62, PAL.sky, 'a (+ve)', 1);
        strikeArc(ctx, mX(4), mX(-3), y - 6, 108, PAL.red, 'b (-ve)', 1);
        coin3D(ctx, mX(-3), y - 10, 13); txt(ctx, 'P', mX(-3), y + 32, PAL.red, 14);
        foot('a > 0, b < 0, and |b| > |a|!', PAL.gold);
        break;
      }
      case 'p2c2_p1_s13_p27_try2': {
        const y0 = T('Try This (2): P Lands RIGHT of 0 -> |a| > |b|!', PAL.em);
        const bx = BX(y0, 38), y = bx.y + bx.h * 0.66;
        const mX = carromLine(ctx, bx, y, -3, 7, 0);
        strikeArc(ctx, mX(0), mX(6), y - 6, 102, PAL.em, 'a (+ve)', 1);
        strikeArc(ctx, mX(6), mX(2), y - 6, 58, PAL.pink, 'b (-ve)', 1);
        coin3D(ctx, mX(2), y - 10, 13); txt(ctx, 'P', mX(2), y + 32, PAL.em, 14);
        foot('a > 0, b < 0, and |a| > |b|!', PAL.gold);
        break;
      }
      case 'p2c2_p1_s14_p27_try3': {
        const y0 = T('Try This (3): P Lands Back on 0 -> |a| = |b|!', PAL.gold);
        const bx = BX(y0, 38), y = bx.y + bx.h * 0.66;
        const mX = carromLine(ctx, bx, y, -6, 4, 0);
        strikeArc(ctx, mX(0), mX(-4), y - 6, 78, PAL.pink, 'a (-ve)', 1);
        strikeArc(ctx, mX(-4), mX(0), y - 6, 108, PAL.sky, 'b (+ve)', 1);
        coin3D(ctx, mX(0), y - 10, 13); txt(ctx, 'P=0', mX(0), y + 32, PAL.gold, 13);
        foot('a < 0, b > 0, and |a| = |b| (Opposites)!', PAL.em);
        break;
      }
      case 'p2c2_p1_s15_token_sub': {
        const y0 = T('Token Subtraction: (+7) - (+18) = -11 (11 Zero Pairs!)', PAL.em);
        const bx = BX(y0, 38); const r = 10, dx = 24, ox = bx.x + 36, y1 = bx.y + 72, y2 = bx.y + 185;
        txt(ctx, 'Add 11 Zero Pairs -> 18 Greens & 11 Reds:', bx.x + bx.w / 2, y1 - 36, PAL.sky, 13);
        const cut = t > 2.2;
        for (let i = 0; i < 18; i++) token3D(ctx, ox + i * dx, y1, r, true, cut, 1);
        for (let i = 7; i < 18; i++) token3D(ctx, ox + i * dx, y1 + 28, r, false, false, 1);
        txt(ctx, 'After Removing 18 Greens -> 11 Reds Remain:', bx.x + bx.w / 2, y2 - 22, PAL.gold, 13);
        for (let i = 0; i < 11; i++) token3D(ctx, ox + 7 * dx + i * dx, y2 + 10, r, false, false, ez(seg(t, 2.2, 3.6)));
        foot('11 Red Tokens Remain  =>  7 - 18 = -11!', PAL.gold);
        break;
      }
      case 'p2c2_p1_s16_math_talk_inv': {
        const y0 = T('Subtraction = Adding Additive Inverse!', PAL.gold);
        const bx = BX(y0, 38);
        bigEq3D(ctx, bx, [
          'a - b  =  a + (-b)',
          '7 - 18  =  7 + (-18)  =  -11',
          '4 - (-12)  =  4 + 12  =  +16',
          'Removing Reds = Adding Greens!'
        ], [PAL.sky, PAL.red, PAL.em, PAL.gold], t);
        foot('Minus of a Minus Always Turns Into Plus!', PAL.em);
        break;
      }

      // ================= PART 2 =================
      case 'p2c2_p2_s1_bag_pos_mult': {
        const y0 = T('Empty Bag Model: 4 x (-2) = Place 2 Reds, 4 Times', PAL.red);
        const bx = BX(y0, 38); const cx = bx.x + bx.w / 2, cy = bx.y + bx.h * 0.48;
        bag3D(ctx, cx, cy, 280, 140, PAL.red, '4 x (-2) = -8');
        for (let c = 0; c < 4; c++) {
          const xx = cx - 96 + c * 64, a = ez(seg(t, 0.4 + c * 0.5, 1.1 + c * 0.5));
          token3D(ctx, xx, cy - 26, 15, false, false, a);
          token3D(ctx, xx, cy + 20, 15, false, false, a);
        }
        foot('4 groups of 2 red tokens = -8!', PAL.gold);
        break;
      }
      case 'p2c2_p2_s2_bag_neg_pos': {
        const y0 = T('(-4) x 2: Remove 2 Greens From 4 Zero-Pair Groups!', PAL.amb);
        const bx = BX(y0, 38); const cx = bx.x + bx.w / 2, cy = bx.y + bx.h * 0.48;
        bag3D(ctx, cx, cy, 310, 145, PAL.amb, '(-4) x 2 = -8');
        const cut = t > 1.8;
        for (let c = 0; c < 4; c++) {
          const xx = cx - 105 + c * 70;
          token3D(ctx, xx - 14, cy - 26, 12, true, cut, 1); token3D(ctx, xx + 14, cy - 26, 12, false, false, 1);
          token3D(ctx, xx - 14, cy + 20, 12, true, cut, 1); token3D(ctx, xx + 14, cy + 20, 12, false, false, 1);
        }
        foot('Remove 8 Greens -> 8 Reds (-8) Left in Bag!', PAL.red);
        break;
      }
      case 'p2c2_p2_s3_bag_neg_neg': {
        const y0 = T('(-4) x (-2): Remove 2 Reds -> +8 Greens Remain!', PAL.em);
        const bx = BX(y0, 38); const cx = bx.x + bx.w / 2, cy = bx.y + bx.h * 0.48;
        bag3D(ctx, cx, cy, 310, 145, PAL.em, '(-4) x (-2) = +8');
        const cut = t > 1.8;
        for (let c = 0; c < 4; c++) {
          const xx = cx - 105 + c * 70;
          token3D(ctx, xx - 14, cy - 26, 12, true, false, 1); token3D(ctx, xx + 14, cy - 26, 12, false, cut, 1);
          token3D(ctx, xx - 14, cy + 20, 12, true, false, 1); token3D(ctx, xx + 14, cy + 20, 12, false, cut, 1);
        }
        foot('Negative x Negative = POSITIVE (+8)!', PAL.gold);
        break;
      }
      case 'p2c2_p2_s4_q1a': {
        const y0 = T('Q1(a): 3 x (-2) -> Place 2 Reds, 3 Times = -6', PAL.red);
        const bx = BX(y0, 38); const cx = bx.x + bx.w / 2, cy = bx.y + bx.h * 0.48;
        bag3D(ctx, cx, cy, 240, 140, PAL.red, '3 x (-2) = -6');
        for (let c = 0; c < 3; c++) { token3D(ctx, cx - 64 + c * 64, cy - 24, 15, false); token3D(ctx, cx - 64 + c * 64, cy + 22, 15, false); }
        foot('6 Red Tokens = -6!', PAL.gold); break;
      }
      case 'p2c2_p2_s5_q1b': {
        const y0 = T('Q1(b): (-5) x (-2) -> Remove 2 Reds, 5 Times = +10', PAL.em);
        const bx = BX(y0, 38); const cx = bx.x + bx.w / 2, cy = bx.y + bx.h * 0.48;
        bag3D(ctx, cx, cy, 340, 145, PAL.em, '(-5) x (-2) = +10');
        for (let c = 0; c < 5; c++) {
          const xx = cx - 120 + c * 60;
          token3D(ctx, xx - 12, cy - 24, 11, true, false); token3D(ctx, xx + 12, cy - 24, 11, false, true);
          token3D(ctx, xx - 12, cy + 20, 11, true, false); token3D(ctx, xx + 12, cy + 20, 11, false, true);
        }
        foot('10 Green Tokens Remain = +10!', PAL.gold); break;
      }
      case 'p2c2_p2_s6_q1c': {
        const y0 = T('Q1(c): (-4) x (-1) -> Remove 1 Red, 4 Times = +4', PAL.sky);
        const bx = BX(y0, 38); const cx = bx.x + bx.w / 2, cy = bx.y + bx.h * 0.48;
        bag3D(ctx, cx, cy, 290, 130, PAL.sky, '(-4) x (-1) = +4');
        for (let c = 0; c < 4; c++) { const xx = cx - 96 + c * 64; token3D(ctx, xx - 13, cy, 13, true, false); token3D(ctx, xx + 13, cy, 13, false, true); }
        foot('4 Green Tokens Remain = +4!', PAL.em); break;
      }
      case 'p2c2_p2_s7_q1d': {
        const y0 = T('Q1(d): (-7) x 3 -> Remove 3 Greens, 7 Times = -21', PAL.pink);
        const bx = BX(y0, 38); const cx = bx.x + bx.w / 2, cy = bx.y + bx.h * 0.48;
        bag3D(ctx, cx, cy, 360, 160, PAL.pink, '(-7) x 3 = -21');
        for (let c = 0; c < 7; c++) for (let r = 0; r < 3; r++) {
          const xx = cx - 132 + c * 44, yy = cy - 44 + r * 42;
          token3D(ctx, xx - 9, yy, 8, true, true); token3D(ctx, xx + 9, yy, 8, false, false);
        }
        foot('21 Red Tokens Remain = -21!', PAL.gold); break;
      }
      case 'p2c2_p2_s8_q2a': { const y0 = T('Q2(a): (-123) x 456 = -56,088', PAL.red); bigEq3D(ctx, BX(y0, 36), ['123 x 456 = 56,088', 'Signs: (-) x (+)', 'Product = -56,088'], [PAL.sky, PAL.amb, PAL.red], t); foot('Opposite Signs -> Negative!', PAL.gold); break; }
      case 'p2c2_p2_s9_q2b': { const y0 = T('Q2(b): (-123) x (-456) = +56,088', PAL.em); bigEq3D(ctx, BX(y0, 36), ['123 x 456 = 56,088', 'Signs: (-) x (-)', 'Product = +56,088'], [PAL.sky, PAL.gold, PAL.em], t); foot('Same Signs -> Positive!', PAL.em); break; }
      case 'p2c2_p2_s10_q2c': { const y0 = T('Q2(c): 123 x (-456) = -56,088', PAL.pink); bigEq3D(ctx, BX(y0, 36), ['123 x 456 = 56,088', 'Signs: (+) x (-)', 'Product = -56,088'], [PAL.sky, PAL.amb, PAL.pink], t); foot('Opposite Signs -> Negative!', PAL.gold); break; }
      case 'p2c2_p2_s11_q3_equiv_sets': {
        const y0 = T('Q3: All 3 Token Sets Equal -2! (4 x (-2) = -8)', PAL.cyan);
        const bx = BX(y0, 38); const ox = bx.x + 70;
        const rowT = (lbl, reds, greens, yy) => {
          txt(ctx, lbl, ox - 32, yy, PAL.gold, 15);
          for (let i = 0; i < reds; i++) token3D(ctx, ox + i * 26, yy, 10, false);
          for (let i = 0; i < greens; i++) token3D(ctx, ox + reds * 26 + 10 + i * 26, yy, 10, true);
          txt(ctx, '= -2', bx.x + bx.w - 46, yy, PAL.em, 15);
        };
        rowT('(a)', 2, 0, bx.y + 62);
        rowT('(b)', 4, 2, bx.y + 132);
        rowT('(c)', 6, 4, bx.y + 202);
        foot('Adding Zero Pairs Never Changes the Value (-2)!', PAL.gold); break;
      }
      case 'p2c2_p2_s12_patterns_table3': {
        const y0 = T('Patterns in Multiplication: The 4 Sign Rules!', PAL.gold);
        const bx = BX(y0, 38);
        const pts = [['(+3) x (+3) = +9', PAL.em], ['(-3) x (-3) = +9', PAL.em], ['(+3) x (-3) = -9', PAL.red], ['(-3) x (+3) = -9', PAL.red]];
        pts.forEach(([s0, c], i) => {
          const yy = bx.y + 24 + i * 62;
          box3D(ctx, bx.x + 50, yy, bx.w - 100, 44, c, ez(seg(t, 0.2 + i * 0.4, 0.9 + i * 0.4)), 10);
          txt(ctx, s0, bx.x + bx.w / 2, yy + 22, PAL.wh, 17);
        });
        foot('Same Signs = (+)   |   Opposite Signs = (-)!', PAL.gold); break;
      }
      case 'p2c2_p2_s13_p33_abc': { const y0 = T('pp. 33-34 (a)-(c): Products', PAL.sky); bigEq3D(ctx, BX(y0, 36), ['(a) 4 x (-3) = -12', '(b) (-6) x (-3) = +18', '(c) (-5) x (-1) = +5'], [PAL.red, PAL.em, PAL.em], t); foot('Check signs first, then multiply magnitudes!', PAL.gold); break; }
      case 'p2c2_p2_s14_p34_def': { const y0 = T('p. 34 (d)-(f): Products', PAL.pink); bigEq3D(ctx, BX(y0, 36), ['(d) (-8) x 4 = -32', '(e) (-9) x 10 = -90', '(f) 10 x (-17) = -170'], [PAL.red, PAL.pink, PAL.or], t); foot('All 3 have opposite signs -> All Negative!', PAL.gold); break; }

      // ================= PART 3 =================
      case 'p2c2_p3_s1_one_negone': { const y0 = T('1 x a = a   &   (-1) x a = -a', PAL.sky); bigEq3D(ctx, BX(y0, 36), ['1 x (-5) = -5   (Identity)', '(-1) x 7 = -7   (Sign Flip)', '(-1) x (-5) = +5   (Sign Flip)'], [PAL.sky, PAL.red, PAL.em], t); foot('Multiplying by -1 gives the Additive Inverse!', PAL.gold); break; }
      case 'p2c2_p3_s2_commutative_tbl': { const y0 = T('Commutative Law: a x b = b x a', PAL.em); bigEq3D(ctx, BX(y0, 36), ['-30 x 12 = -360  |  12 x -30 = -360', '-15 x -8 = 120  |  -8 x -15 = 120', '14 x -5 = -70  |  -5 x 14 = -70'], [PAL.sky, PAL.em, PAL.gold], t); foot('Swapping factors NEVER changes the product!', PAL.em); break; }
      case 'p2c2_p3_s3_brahmagupta': {
        const y0 = T('Brahmagupta (628 CE): Fortune (Dhana) & Debt (Rna)', PAL.gold);
        const bx = BX(y0, 38);
        bigEq3D(ctx, bx, ['Fortune x Fortune = Fortune (+)', 'Debt x Debt = Fortune (+)', 'Debt x Fortune = Debt (-)', 'Fortune x Debt = Debt (-)'], [PAL.em, PAL.sky, PAL.red, PAL.pink], t);
        foot('Brahmasphutasiddhanta 18.30-32 (628 CE)!', PAL.gold); break;
      }
      case 'p2c2_p3_s4_ex1_mala_mcq': {
        const y0 = T('Ex 1: Mala 50-MCQ Scoreboard (+5 / -2)', PAL.sky);
        const bx = BX(y0, 38);
        bigEq3D(ctx, bx, ['30 Correct: 30 x (+5) = +150', '20 Wrong: 20 x (-2) = -40', 'Mala Score = 150 - 40 = 110', 'Max = +250  |  Min = -100'], [PAL.em, PAL.red, PAL.gold, PAL.sky], t);
        foot('50 MCQs: Range [-100, +250], Mala = 110!', PAL.em); break;
      }
      case 'p2c2_p3_s5_ex2a_elevator': {
        const y0 = T('Ex 2(a): Mine Shaft Elevator (0 m -> -180 m)', PAL.amb);
        const bx = BX(y0, 38); const sx = bx.x + bx.w * 0.45, yTop = bx.y + 34, yBot = bx.y + bx.h - 24;
        const y0m = L(yTop, yBot, 0.25), yEnd = L(yTop, yBot, 0.88);
        lineP(ctx, [bx.x + 30, y0m], [bx.x + bx.w - 30, y0m], 1, PAL.em, 3);
        txt(ctx, 'Ground (0 m)', bx.x + 88, y0m - 12, PAL.em, 12);
        box3D(ctx, sx - 26, y0m, 52, yBot - y0m, PAL.gr, 1, 10);
        const curY = L(y0m, yEnd, ez(seg(t, 0.4, 3.6)));
        box3D(ctx, sx - 18, curY - 14, 36, 28, PAL.gold, 1, 6);
        txt(ctx, '-180 m', sx + 74, yEnd, PAL.red, 16);
        foot('60 min x (-3 m/min) = -180 m!', PAL.gold); break;
      }
      case 'p2c2_p3_s6_ex2b_elevator15': {
        const y0 = T('Ex 2(b): Elevator From +15 m After 45 Min -> -120 m', PAL.pink);
        const bx = BX(y0, 38); const sx = bx.x + bx.w * 0.45, yTop = bx.y + 26, yBot = bx.y + bx.h - 24;
        const y0m = L(yTop, yBot, 0.34), y15 = L(yTop, yBot, 0.14), yEnd = L(yTop, yBot, 0.86);
        lineP(ctx, [bx.x + 30, y0m], [bx.x + bx.w - 30, y0m], 1, PAL.em, 3);
        txt(ctx, '+15 m', sx + 68, y15, PAL.sky, 14); txt(ctx, '0 m', bx.x + 65, y0m - 12, PAL.em, 12);
        box3D(ctx, sx - 26, y15, 52, yBot - y15, PAL.gr, 1, 10);
        const curY = L(y15, yEnd, ez(seg(t, 0.4, 3.6)));
        box3D(ctx, sx - 18, curY - 14, 36, 28, PAL.pink, 1, 6);
        txt(ctx, '-120 m', sx + 74, yEnd, PAL.red, 16);
        foot('15 + 45 x (-3) = 15 - 135 = -120 m!', PAL.gold); break;
      }
      case 'p2c2_p3_s7_magic_grid_cut': {
        const y0 = T('Magic Grid: Live Round 1-4 Row & Column Cutting!', PAL.pink);
        const bx = BX(y0, 38);
        const G = [[8, -4, 12, -6], [-28, 14, -42, 21], [12, -6, 18, -9], [20, -10, 30, -15]];
        const cs = 58, sz = cs * 4, ox = bx.x + (bx.w - sz) / 2, oy = bx.y + 18;
        box3D(ctx, ox, oy, sz, sz, PAL.pink, 1, 12);
        const rounds = [
          { r: 0, c: 3, col: PAL.or,   t0: 0.4, v: '-6' },
          { r: 1, c: 1, col: PAL.pur,  t0: 2.0, v: '14' },
          { r: 3, c: 0, col: PAL.red,  t0: 3.6, v: '20' },
          { r: 2, c: 2, col: PAL.cyan, t0: 5.2, v: '18' },
        ];
        for (let r = 0; r < 4; r++) for (let c = 0; c < 4; c++) {
          const xx = ox + c * cs, yy = oy + r * cs;
          ctx.save(); ctx.strokeStyle = hexA(PAL.pink, 0.55); ctx.lineWidth = 1.2; ctx.strokeRect(xx, yy, cs, cs); ctx.restore();
          txt(ctx, String(G[r][c]), xx + cs / 2, yy + cs / 2, PAL.wh, 18);
        }
        rounds.forEach((rd, idx) => {
          const pC = ez(seg(t, rd.t0, rd.t0 + 0.65)), pCut = ez(seg(t, rd.t0 + 0.55, rd.t0 + 1.3));
          const cx = ox + rd.c * cs + cs / 2, cy = oy + rd.r * cs + cs / 2;
          if (idx < 3 && pCut > 0.02) {
            lineP(ctx, [ox - 10, cy], [ox + sz + 10, cy], pCut, rd.col, 3.2);
            lineP(ctx, [cx, oy - 10], [cx, oy + sz + 10], pCut, rd.col, 3.2);
          }
          if (pC > 0.02) {
            ctx.save(); ctx.strokeStyle = rd.col; ctx.lineWidth = 3.4; ctx.shadowColor = rd.col; ctx.shadowBlur = 12;
            ctx.beginPath(); ctx.arc(cx, cy, 22, -Math.PI / 2, -Math.PI / 2 + Math.PI * 2 * pC); ctx.stroke(); ctx.restore();
          }
        });
        foot('Circled: (-6) x 14 x 20 x 18 = -30,240!', PAL.gold);
        break;
      }
      case 'p2c2_p3_s8_magic_grid_secret': {
        const y0 = T('Magic Grid Secret: Row [2, -7, 3, 5] x Col [4, -2, 6, -3]', PAL.gold);
        const bx = BX(y0, 38);
        const rf = [2, -7, 3, 5], cf = [4, -2, 6, -3];
        const cs = 48, ox = bx.x + (bx.w - cs * 4) / 2 + 16, oy = bx.y + 44;
        cf.forEach((v, c) => txt(ctx, String(v), ox + c * cs + cs / 2, oy - 20, PAL.sky, 15));
        rf.forEach((v, r) => txt(ctx, String(v), ox - 24, oy + r * cs + cs / 2, PAL.em, 15));
        box3D(ctx, ox, oy, cs * 4, cs * 4, PAL.gold, 1, 10);
        for (let r = 0; r < 4; r++) for (let c = 0; c < 4; c++) {
          ctx.save(); ctx.strokeStyle = hexA(PAL.gold, 0.35); ctx.strokeRect(ox + c * cs, oy + r * cs, cs, cs); ctx.restore();
          txt(ctx, String(rf[r] * cf[c]), ox + c * cs + cs / 2, oy + r * cs + cs / 2, PAL.wh, 14);
        }
        foot('(-210) x (144) = -30,240 FOR EVERY VALID PICK!', PAL.em);
        break;
      }

      // ================= PART 4 =================
      case 'p2c2_p4_s1_division_rules': { const y0 = T('Division = Reverse Multiplication', PAL.sky); bigEq3D(ctx, BX(y0, 36), ['(-100) ÷ 25 = -4   (25 x -4 = -100)', '(-100) ÷ (-4) = +25   (-4 x 25 = -100)', '50 ÷ (-25) = -2   (-25 x -2 = 50)', 'Same Signs = +  |  Opposite = -'], [PAL.red, PAL.em, PAL.pink, PAL.gold], t); foot('Just like multiplication: Same = +, Opposite = -!', PAL.gold); break; }
      case 'p2c2_p4_s2_p39_q1ab': { const y0 = T('p. 39 Q1(a)-(b): Products', PAL.em); bigEq3D(ctx, BX(y0, 36), ['(a) 14 x (-15) = -(140 + 70) = -210', '(b) (-16) x (-5) = +(16 x 5) = +80'], [PAL.red, PAL.em], t); foot('Answers: -210 and +80!', PAL.gold); break; }
      case 'p2c2_p4_s3_p39_q1cd': { const y0 = T('p. 39 Q1(c)-(d): Quotients', PAL.pur); bigEq3D(ctx, BX(y0, 36), ['(c) 36 ÷ (-18) = -(36 / 18) = -2', '(d) (-46) ÷ (-23) = +(46 / 23) = +2'], [PAL.red, PAL.em], t); foot('Answers: -2 and +2!', PAL.gold); break; }
      case 'p2c2_p4_s4_p39_q2_freeze': {
        const y0 = T('Q2: Freezing Room (+32°C -> -18°C in 10 hrs)', PAL.cyan);
        const bx = BX(y0, 38); const tx = bx.x + bx.w * 0.35;
        box3D(ctx, tx - 14, bx.y + 24, 28, bx.h - 48, PAL.sky, 1, 8);
        txt(ctx, '+32°C (Start)', tx + 78, bx.y + 42, PAL.gold, 14);
        txt(ctx, '0°C', tx + 42, bx.y + bx.h * 0.52, PAL.wh, 13);
        txt(ctx, '-18°C (End)', tx + 78, bx.y + bx.h - 42, PAL.cyan, 15);
        hand(ctx, '10 x (-5°C) = -50°C', bx.x + bx.w * 0.72, bx.y + bx.h * 0.5, PAL.red, 16);
        foot('32 + (-50) = -18°C!', PAL.em); break;
      }
      case 'p2c2_p4_s5_p39_q3a': { const y0 = T('Q3(a): White (+8) vs Grey (-5) Cement', PAL.red); bigEq3D(ctx, BX(y0, 36), ['3,000 White x (+8) = +₹24,000', '5,000 Grey x (-5) = -₹25,000', 'Net = 24,000 - 25,000 = -₹1,000 (LOSS)'], [PAL.em, PAL.red, PAL.gold], t); foot('Net Loss = ₹1,000!', PAL.red); break; }
      case 'p2c2_p4_s6_p39_q3b': { const y0 = T('Q3(b): Break-Even White Cement Bags', PAL.em); bigEq3D(ctx, BX(y0, 36), ['6,400 Grey x (-5) = -₹32,000 Loss', 'Need +₹32,000 from White (+₹8/bag)', '32,000 ÷ 8 = 4,000 White Bags!'], [PAL.red, PAL.sky, PAL.em], t); foot('4,000 White Bags = Zero Profit, Zero Loss!', PAL.gold); break; }
      case 'p2c2_p4_s7_p39_q4abc': { const y0 = T('Q4(a)-(c): Missing Factors', PAL.sky); bigEq3D(ctx, BX(y0, 36), ['(a) (-3) x [-9] = 27', '(b) 5 x [-7] = -35', '(c) [7] x (-8) = -56'], [PAL.sky, PAL.pink, PAL.em], t); foot('Divide Product by Known Factor!', PAL.gold); break; }
      case 'p2c2_p4_s8_p39_q4def': { const y0 = T('Q4(d)-(f): Missing Factors & Dividends', PAL.pur); bigEq3D(ctx, BX(y0, 36), ['(d) [-11] x (-12) = 132', '(e) [-56] ÷ (-8) = 7', '(f) [-132] ÷ 12 = -11'], [PAL.sky, PAL.em, PAL.pink], t); foot('Multiply Quotient x Divisor for (e) & (f)!', PAL.gold); break; }
      case 'p2c2_p4_s9_assoc_many_neg': { const y0 = T('Associativity & Even/Odd Negative Rule', PAL.gold); bigEq3D(ctx, BX(y0, 36), ['(5 x -3) x 4 = 5 x (-3 x 4) = -60', '2 Negs: (-1)(-1) = +1 (EVEN -> +)', '3 Negs: (-1)(-1)(-1) = -1 (ODD -> -)'], [PAL.sky, PAL.em, PAL.red], t); foot('Count Negatives: EVEN = +, ODD = -!', PAL.em); break; }
      case 'p2c2_p4_s10_distributive_grid': {
        const y0 = T('Distributive Token Grid: 4 x (2 + (-3)) = 8 - 12 = -4', PAL.em);
        const bx = BX(y0, 38); const ox = bx.x + 86, oy = bx.y + 44;
        for (let r = 0; r < 4; r++) {
          for (let c = 0; c < 2; c++) token3D(ctx, ox + c * 34, oy + r * 38, 12, true);
          for (let c = 0; c < 3; c++) token3D(ctx, ox + 115 + c * 34, oy + r * 38, 12, false);
        }
        hand(ctx, '4 x 2 = +8', ox + 17, oy + 165, PAL.em, 15);
        hand(ctx, '4 x (-3) = -12', ox + 149, oy + 165, PAL.red, 15);
        foot('a x (b + c) = (a x b) + (a x c) = 8 + (-12) = -4!', PAL.gold); break;
      }
      case 'p2c2_p4_s11_machines_1_2': {
        const y0 = T('Pattern Machine 1 (a+b-c) & Machine 2 (-ab-c)', PAL.amb);
        const bx = BX(y0, 38);
        const drawM = (mx, col, title, rule, r1, r2) => {
          box3D(ctx, mx, bx.y + 18, bx.w / 2 - 24, 215, col, 1, 10);
          const cx = mx + (bx.w / 2 - 24) / 2;
          txt(ctx, title, cx, bx.y + 38, col, 15);
          txt(ctx, rule, cx, bx.y + 62, PAL.gold, 14);
          [r1, r2].forEach((row, ri) => {
            const yy = bx.y + 108 + ri * 58;
            row.slice(0, 3).forEach((v, ci) => {
              const rx0 = cx - 72 + ci * 42;
              box3D(ctx, rx0 - 16, yy - 14, 32, 28, PAL.wh, 1, 4);
              txt(ctx, String(v), rx0, yy, PAL.wh, 12);
            });
            txt(ctx, '->', cx + 40, yy, col, 14);
            txt(ctx, String(row[3]), cx + 70, yy, PAL.em, 15);
          });
        };
        drawM(bx.x + 12, PAL.sky, 'MACHINE 1', 'a + b - c', [5, 8, 3, 10], [-10, -12, -9, -13]);
        drawM(bx.x + bx.w / 2 + 12, PAL.or, 'MACHINE 2', '-(a x b) - c', [4, 8, -3, -29], [-10, -12, -9, -111]);
        foot('Machine 1 Blank = -13  |  Machine 2 Blank = -111!', PAL.gold); break;
      }

      // ================= PART 5 =================
      case 'p2c2_p5_s1_p42_q1': { const y0 = T('p. 42 Q1: Multi-Step Products', PAL.em); bigEq3D(ctx, BX(y0, 36), ['(a) (-5) x (18 - 3) = -75', '(b) (-7) x 4 x (-1) = +28', '(c) (-2)(-1)(-5)(-3) = +30 (4 negs!)'], [PAL.red, PAL.em, PAL.sky], t); foot('Count negative signs first!', PAL.gold); break; }
      case 'p2c2_p5_s2_p42_q2': { const y0 = T('p. 42 Q2: Integer Divisions', PAL.sky); bigEq3D(ctx, BX(y0, 36), ['(a) (-27) ÷ 9 = -3', '(b) 84 ÷ (-4) = -21', '(c) (-56) ÷ (-2) = +28'], [PAL.red, PAL.pink, PAL.em], t); foot('Same = +, Opposite = -!', PAL.gold); break; }
      case 'p2c2_p5_s3_p42_q3': { const y0 = T('p. 42 Q3: Product With (-1)', PAL.pur); bigEq3D(ctx, BX(y0, 36), ['(a) -27 x (-1) = 27  |  (b) 31 x (-1) = -31', '(c) 1 x (-1) = -1  |  (d) -1 x (-1) = 1', '(e) 0 x (-1) = 0'], [PAL.sky, PAL.em, PAL.gold], t); foot('Multiplying by -1 flips the sign!', PAL.em); break; }
      case 'p2c2_p5_s4_p42_q4': { const y0 = T('p. 42 Q4: Factor Out (-1) Trick!', PAL.gold); bigEq3D(ctx, BX(y0, 36), ['S = 47 - 56 + 14 - 8 + 2 - 8 + 5 = -4', 'Target = (-1) x S', '= (-1) x (-4) = +4!'], [PAL.sky, PAL.amb, PAL.em], t); foot('Flipping every sign flips -4 to +4!', PAL.em); break; }
      case 'p2c2_p5_s5_p42_q5_collatz': {
        const y0 = T('Q5: Modified Integer Collatz Chain -> 4 -> 2 -> 1', PAL.cyan);
        const bx = BX(y0, 38);
        bigEq3D(ctx, bx, ['-7 -> 22 -> 11 -> -32 -> -16 -> -8', '-> -4 -> -2 -> -1 -> 4 -> 2 -> 1', '-21 -> 64 -> 32 -> 16 -> 8 -> 4 -> 2 -> 1', '-6 -> -3 -> 10 -> 5 -> -14 -> -7 ... -> 1'], [PAL.sky, PAL.em, PAL.gold, PAL.pink], t);
        foot('Even: n/2  |  Odd: -3n + 1!', PAL.gold); break;
      }
      case 'p2c2_p5_s6_p43_q6a_anita': { const y0 = T('Q6(a): Anita Score (+4 / -2)', PAL.em); bigEq3D(ctx, BX(y0, 36), ['15 Correct x (+4) = +60', 'Wrong Marks = 40 - 60 = -20', 'Incorrect = (-20) ÷ (-2) = 10', 'Total Questions = 15 + 10 = 25!'], [PAL.em, PAL.red, PAL.sky, PAL.gold], t); foot('10 Incorrect & 25 Total Questions!', PAL.em); break; }
      case 'p2c2_p5_s7_p43_q6b_anil': { const y0 = T('Q6(b): Anil Score (-10) & Unanswered', PAL.pink); bigEq3D(ctx, BX(y0, 36), ['5 Correct x (+4) = +20', 'Wrong Marks = -10 - 20 = -30', 'Incorrect = (-30) ÷ (-2) = 15', 'Attempted = 5 + 15 = 20 -> Left 5!'], [PAL.sky, PAL.red, PAL.pink, PAL.gold], t); foot('15 Incorrect & 5 Left Unanswered!', PAL.gold); break; }
      case 'p2c2_p5_s8_p43_q7_q8': { const y0 = T('Q7 Machine 3 (a - bc) & Q8 Temp (-12°C)', PAL.amb); bigEq3D(ctx, BX(y0, 36), ['Machine 3: a - (b x c)', '(-16) - (-6 x -9) = -16 - 54 = -70', 'Q8 Temp: 8 + 4 x (-5) = -12°C'], [PAL.sky, PAL.or, PAL.cyan], t); foot('Q7 Blank = -70  |  Q8 = -12°C!', PAL.em); break; }
      case 'p2c2_p5_s9_p43_q9': { const y0 = T('Q9: 3 Consecutive Integers', PAL.pur); bigEq3D(ctx, BX(y0, 36), ['(a) (-3) x (-2) x (-1) = -6', '(b) 4 x 5 x 6 = 120'], [PAL.red, PAL.em], t); foot('(-3, -2, -1) and (4, 5, 6)!', PAL.gold); break; }

      // ================= PART 6 =================
      case 'p2c2_p6_s1_p44_q10_pibs': {
        const y0 = T('Q10: Alien Pibs Coins (+13 & -9) Make ANY Integer!', PAL.gold);
        const bx = BX(y0, 38); const cx = bx.x + bx.w / 2;
        coin3D(ctx, cx - 105, bx.y + 56, 26, PAL.em); txt(ctx, '+13', cx - 105, bx.y + 56, '#000', 16);
        coin3D(ctx, cx + 105, bx.y + 56, 26, PAL.red); txt(ctx, '-9', cx + 105, bx.y + 56, '#fff', 16);
        txt(ctx, '7(+13) + 10(-9) = 91 - 90 = +1!\n\n(a)+20: 5,5  |  (b)+40: 10,10  |  (c)-50: 1,7\n(d)+8: 2,2  |  (e)+10: 7,9  |  (f)-2: 4,6\n(h) 1568 = 122(+13) + 2(-9) YES!', cx, bx.y + 180, PAL.wh, 14);
        foot('Since +1 is possible, 1568 is ALSO possible!', PAL.em); break;
      }
      case 'p2c2_p6_s2_p44_q11': { const y0 = T('Q11(a)-(d): Bracketed Divisions', PAL.sky); bigEq3D(ctx, BX(y0, 36), ['(a) (32 x -18) ÷ (-36) = +16', '(b) 32 ÷ (-36 x -18) = 4/81', '(c) (25 x -12) ÷ (45 x -27) = 20/81', '(d) (280 x -7) ÷ (-8 x -35) = -7'], [PAL.em, PAL.sky, PAL.pur, PAL.red], t); foot('Cancel common factors before multiplying!', PAL.gold); break; }
      case 'p2c2_p6_s3_p44_q12': { const y0 = T('Q12: Increasing Order (-370,272 -> +370,272)', PAL.pink); bigEq3D(ctx, BX(y0, 36), ['(e) -370,272  <  (a) -1,412', '<  (b) +716  <  (c) +1,412', '<  (f) +335,472  <  (d) +370,272'], [PAL.red, PAL.sky, PAL.em], t); foot('Order: (e) < (a) < (b) < (c) < (f) < (d)!', PAL.gold); break; }
      case 'p2c2_p6_s4_p44_q13_q14': { const y0 = T('Q13 & Q14: Distributive Shortcuts', PAL.em); bigEq3D(ctx, BX(y0, 36), ['Q13(a) -532656 + 972 = -531,684', 'Q13(b) -532656 + 548 = -532,108', 'Q13(c) -531684 + 547 = -531,137', 'Q14: -207 x (33 - 7) = -5,382'], [PAL.sky, PAL.em, PAL.pur, PAL.gold], t); foot('Adjust by 1 group instead of multiplying 3-digit numbers!', PAL.gold); break; }
      case 'p2c2_p6_s5_p44_q15_q16': { const y0 = T('Q15 Max (+60) / Min (-60) & Q16 Blanks', PAL.amb); bigEq3D(ctx, BX(y0, 36), ['MAX: ((-2) - (3 + 5)) x (-6) = +60!', 'MIN: ((3 - (-2)) + 5) x (-6) = -60!', 'Q16(a) 0 + (-6)x6 = -36 (5 ways!)', 'Q16(b) (5-1)x3 = 12 | (c) 1-(3-1) = -1'], [PAL.em, PAL.red, PAL.sky, PAL.gold], t); foot('Perfect +60 / -60 Symmetry!', PAL.em); break;
      }
      case 'p2c2_p6_s6_exam_pyqs': { const y0 = T('3 Classic CBSE / KV Exam PYQs', PAL.gold); bigEq3D(ctx, BX(y0, 36), ['PYQ 1: 53x(-9+109) = 5,300', 'PYQ 2: (-20) ÷ (-2) = 10 Wrong', 'PYQ 3: (-360 m) ÷ (-6 m/min) = 60 min'], [PAL.sky, PAL.pink, PAL.em], t); foot('Distributive + Test + Elevator = Full Marks!', PAL.gold); break; }
      case 'p2c2_p6_s7_summary_terhuchu': {
        const y0 = T('Terhüchü Board (Assam & Nagaland) — 16 Squares + Triangles', PAL.em);
        const bx = BX(y0, 38); const sz = 164, ox = bx.x + (bx.w - sz) / 2, oy = bx.y + 44, cs = sz / 4;
        box3D(ctx, ox, oy, sz, sz, PAL.gold, 1, 10);
        for (let i = 0; i <= 4; i++) {
          lineP(ctx, [ox + i * cs, oy], [ox + i * cs, oy + sz], 1, PAL.wh, 1.4);
          lineP(ctx, [ox, oy + i * cs], [ox + sz, oy + i * cs], 1, PAL.wh, 1.4);
        }
        // Diagonals + corner triangles
        lineP(ctx, [ox, oy], [ox + sz, oy + sz], 1, PAL.gr, 1.2);
        lineP(ctx, [ox + sz, oy], [ox, oy + sz], 1, PAL.gr, 1.2);
        lineP(ctx, [ox + sz / 2, oy - 32], [ox + sz / 2 - 26, oy], 1, PAL.sky, 1.8);
        lineP(ctx, [ox + sz / 2, oy - 32], [ox + sz / 2 + 26, oy], 1, PAL.sky, 1.8);
        lineP(ctx, [ox + sz / 2, oy + sz + 32], [ox + sz / 2 - 26, oy + sz], 1, PAL.red, 1.8);
        lineP(ctx, [ox + sz / 2, oy + sz + 32], [ox + sz / 2 + 26, oy + sz], 1, PAL.red, 1.8);
        for (let c = 0; c < 4; c++) { dot(ctx, [ox + c * cs + cs / 2, oy], PAL.sky, 5.5); dot(ctx, [ox + c * cs + cs / 2, oy + sz], PAL.red, 5.5); }
        foot('Jump Over Opponent Coins to Capture All 9!', PAL.gold); break;
      }
      default: { const y0 = T('Operations with Integers', PAL.sky); box3D(ctx, rx + 80, y0 + 40, rw - 160, rh - 140, PAL.sky, 1, 12); break; }
    }
  }
"""
