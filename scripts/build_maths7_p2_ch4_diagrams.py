"""
Manim-Grade 3D Visuals, Crisp Tables & Exact Place-Value Long Division for Class 7 Maths (Part-II) Chapter 4
26 unique diag.type cases — 0 repeated templates, 0 card borders, 0 ★ stars!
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
  function box3D(ctx, x, y, w, h, col, p = 1, dep = 10) {
    if (p <= 0.02) return;
    ctx.save(); ctx.globalAlpha = clamp(p, 0, 1);
    const dx = dep * 0.65, dy = -dep * 0.55;
    ctx.fillStyle = hexA(col, 0.14); ctx.strokeStyle = hexA(col, 0.45); ctx.lineWidth = 1.4;
    ctx.beginPath(); ctx.rect(x + dx, y + dy, w, h); ctx.fill(); ctx.stroke();
    [[x, y], [x + w, y], [x + w, y + h], [x, y + h]].forEach(([px, py]) => {
      ctx.beginPath(); ctx.moveTo(px, py); ctx.lineTo(px + dx, py + dy); ctx.stroke();
    });
    const g = ctx.createLinearGradient(x, y, x + w, y + h);
    g.addColorStop(0, hexA(col, 0.34)); g.addColorStop(1, hexA(col, 0.10));
    ctx.fillStyle = g; ctx.strokeStyle = col; ctx.lineWidth = 2.2; ctx.shadowColor = col; ctx.shadowBlur = 10;
    ctx.beginPath(); ctx.rect(x, y, w, h); ctx.fill(); ctx.stroke();
    ctx.restore();
  }
  function table3D(ctx, ox, oy, colWidths, rowH, headers, rows, col, sz = 12) {
    const totW = colWidths.reduce((a, b) => a + b, 0);
    const totH = rowH * (rows.length + 1);
    box3D(ctx, ox, oy, totW, totH, col, 1, 8);
    ctx.save();
    ctx.fillStyle = hexA(col, 0.28); ctx.fillRect(ox, oy, totW, rowH);
    let cx = ox;
    headers.forEach((h, ci) => {
      txt(ctx, h, cx + colWidths[ci] / 2, oy + rowH / 2, PAL.gold, sz);
      if (ci > 0) lineP(ctx, [cx, oy], [cx, oy + totH], 1, hexA(col, 0.45), 1.2);
      cx += colWidths[ci];
    });
    rows.forEach((r, ri) => {
      const yy = oy + (ri + 1) * rowH;
      lineP(ctx, [ox, yy], [ox + totW, yy], 1, hexA(col, 0.45), 1.2);
      cx = ox;
      r.forEach((val, ci) => {
        txt(ctx, String(val), cx + colWidths[ci] / 2, yy + rowH / 2, ci === r.length - 1 ? PAL.em : PAL.wh, sz);
        cx += colWidths[ci];
      });
    });
    ctx.restore();
  }
  function bigEq3D(ctx, bx, lines, cols, t) {
    lines.forEach((ln, i) => {
      const yy = bx.y + 34 + i * 58;
      const p = ez(seg(t, 0.2 + i * 0.5, 1.0 + i * 0.5));
      ctx.save(); ctx.globalAlpha = p;
      lineP(ctx, [bx.x + 24, yy + 22], [bx.x + bx.w - 24, yy + 22], p, hexA(cols[i], 0.4), 1.5, [4, 4]);
      hand(ctx, ln, bx.x + bx.w / 2, yy, cols[i], 17);
      ctx.restore();
    });
  }

  function renderDiagram(ctx, s, rx, ry, rw, rh, t, hookEnd) {
    const d = s.diag || {};
    const T = (title, col = PAL.sky) => BOARD_LAYOUT.drawDiagramTitle(ctx, title, rx, ry, rw, col);
    const BX = (y0, padB = 34) => ({ x: rx + 10, y: y0 + 4, w: rw - 20, h: Math.max(120, ry + rh - y0 - padB) });
    const foot = (msg, col = PAL.em, sz = 14) => hand(ctx, msg, rx + rw / 2, ry + rh - 14, col, sz);

    switch (d.type) {
      case 'p2c4_p1_s1_jonali_spices': {
        const y0 = T("Jonali & Pallabi's Table + Spices in kg", PAL.em);
        const bx = BX(y0, 38);
        table3D(ctx, bx.x + 12, bx.y + 18, [105, 105], 30, ['Fraction', 'Decimal'],
          [['3/10', '0.3'], ['4/100', '0.04'], ['67/1000', '0.067'], ['457/100', '4.57'], ['71/100', '0.71'], ['43/100', '0.43'], ['9/100', '0.09']], PAL.em, 12);
        table3D(ctx, bx.x + 244, bx.y + 44, [112, 118], 36, ['Spice (g)', 'In kg'],
          [['50 g', '0.05 kg'], ['100 g', '0.1 kg'], ['25 g', '0.025 kg'], ['250 g', '0.25 kg']], PAL.sky, 12);
        foot('Denominators 10, 100, 1000 -> Direct Decimals!', PAL.gold); break;
      }
      case 'p2c4_p1_s2_p68_table': {
        const y0 = T('p. 68 Table: Expanding the Numerator', PAL.sky);
        const bx = BX(y0, 38);
        table3D(ctx, bx.x + 8, bx.y + 28, [86, 152, 140, 76], 48,
          ['Fraction', 'Expanded', 'Place Sums', 'Decimal'],
          [
            ['254/1000', '2/10+5/100+4/1000', '0.2+0.05+0.004', '0.254'],
            ['847/10000', '8/100+4/1000+7/10000', '0.08+0.004+0.0007', '0.0847'],
            ['173/100', '1 + 7/10 + 3/100', '1 + 0.7 + 0.03', '1.73'],
            ['23/1000', '2/100 + 3/1000', '0.02 + 0.003', '0.023']
          ], PAL.em, 11);
        foot('Every place value maps cleanly to a decimal digit!', PAL.gold); break;
      }
      case 'p2c4_p1_s3_div_10_1000': {
        const y0 = T('Divide by 10, 100, 1000 -> Jump LEFT!', PAL.gold);
        bigEq3D(ctx, BX(y0, 36), ['123 ÷ 10 = 12.3  (1 jump left)', '24 ÷ 100 = 0.24  (2 jumps left)', '12 ÷ 1000 = 0.012  (3 jumps left)', '12345 ÷ 1000 = 12.345'], [PAL.sky, PAL.em, PAL.pink, PAL.gold], t);
        foot('Count zeroes in divisor -> jump decimal point LEFT!', PAL.em); break;
      }
      case 'p2c4_p2_s1_ex1_4': {
        const y0 = T('Ex 1-4: Decimal Multiplication via Fractions', PAL.sky);
        bigEq3D(ctx, BX(y0, 36), ['Ex 1: 5 x 9.5 = 475/10 = ₹47.5', 'Ex 2: 12.5 x 7.5 = 9375/100 = 93.75 km', 'Ex 3: 0.827 x 2 x 6 = 9.924 km', 'Ex 4: 5.7 x 13.3 = 75.81 sq cm'], [PAL.sky, PAL.em, PAL.pur, PAL.gold], t);
        foot('Convert to fractions over 10/100/1000 & multiply!', PAL.gold); break;
      }
      case 'p2c4_p2_s2_dp_table_ex5': {
        const y0 = T('Decimal Places Table & Ex 5 (5.8 x 1.24 = 7.192)', PAL.em);
        const bx = BX(y0, 38);
        table3D(ctx, bx.x + 14, bx.y + 18, [180, 88, 92, 84], 36, ['Example', 'Mult. dp', 'M-cand dp', 'Prod dp'],
          [['9.5 x 5 = 47.5', '1', '0', '1'], ['12.5 x 7.5 = 93.75', '1', '1', '2'], ['1.64 x 6 = 9.84', '2', '0', '2'], ['5.7 x 13.35 = 76.095', '1', '2', '3']], PAL.em, 12);
        hand(ctx, '5.8 (1 dp) x 1.24 (2 dp) = 7.192 (3 dp)!', bx.x + bx.w / 2, bx.y + 225, PAL.gold, 16);
        foot('Total Decimal Places = Sum of Both Factors!', PAL.em); break;
      }
      case 'p2c4_p2_s3_prod_size_table': {
        const y0 = T('p. 72 Product Size Table (3 Situations)', PAL.pur);
        const bx = BX(y0, 38);
        table3D(ctx, bx.x + 12, bx.y + 34, [96, 175, 180], 54, ['Situation', 'Numbers', 'Result vs Factors'],
          [['Sit. 1', 'Both > 1 (3.4x6.5)', '22.1 > BOTH'], ['Sit. 2', 'Both 0..1 (0.75x0.4)', '0.3 < BOTH'], ['Sit. 3', 'Mixed (0.75x5)', '3.75 In Between']], PAL.pur, 12);
        foot('Multiplying by <1 Shrinks; by >1 Grows!', PAL.gold); break;
      }
      case 'p2c4_p2_s4_p73_q1_4': {
        const y0 = T('p. 73 Q1-Q4: Products & Meenu Bill', PAL.sky);
        bigEq3D(ctx, BX(y0, 36), ['Q1: 2.4  |  2.1  |  0.45', 'Q2: 164.04  |  15.651  |  0.09936', 'Q3: 3 x 1.65 = 4.95 m', 'Q4: 4(15.50) + 3(2.75) = ₹70.25'], [PAL.sky, PAL.pink, PAL.em, PAL.gold], t);
        foot('Watch 5 decimal places in 0.432 x 0.23 = 0.09936!', PAL.gold); break;
      }
      case 'p2c4_p2_s5_p73_q5_10': {
        const y0 = T('p. 74 Q10 Complete Table (x10, x100, x1000)', PAL.gold);
        const bx = BX(y0, 38);
        table3D(ctx, bx.x + 20, bx.y + 20, [96, 110, 110, 116], 34, ['Number', 'x 10', 'x 100', 'x 1000'],
          [['5.7', '57', '570', '5700'], ['23.02', '230.2', '2302', '23020'], ['0.92', '9.2', '92', '920'], ['0.306', '3.06', '30.6', '306'], ['24.67', '246.7', '2467', '24670']], PAL.gold, 12);
        foot('Q5: 5.22 cm | Q6: ₹127.125 | Q7: ₹320!', PAL.em); break;
      }
      case 'p2c4_p3_s1_ex6_7_table': {
        const y0 = T('p. 75 Complete Table (÷10, ÷100, ÷1000, ÷10000)', PAL.em);
        const bx = BX(y0, 38);
        table3D(ctx, bx.x + 8, bx.y + 24, [76, 86, 94, 98, 106], 34, ['Dec', '÷ 10', '÷ 100', '÷ 1000', '÷ 10000'],
          [['18.7', '1.87', '0.187', '0.0187', '0.00187'], ['21.1', '2.11', '0.211', '0.0211', '0.00211'], ['0.13', '0.013', '0.0013', '0.00013', '0.000013'], ['214.6', '21.46', '2.146', '0.2146', '0.02146'], ['58', '5.8', '0.58', '0.058', '0.0058']], PAL.em, 11);
        foot('Ex 7: 29÷2 = 14.5 m  |  29÷4 = 7.25 m!', PAL.gold); break;
      }
      case 'p2c4_p3_s2_1324_div_4': {
        const y0 = T('Place-Value Regrouping & Down-by-Down: 1324 ÷ 4 = 331', PAL.gold);
        const bx = BX(y0, 38);
        // Left: 13 Hundreds regrouping tree (exact NCERT Image 0!)
        txt(ctx, '13 Hundreds + 2 Tens + 4 Ones', bx.x + 125, bx.y + 22, PAL.red, 13);
        const pts = [40, 95, 150, 205];
        pts.forEach(px => {
          lineP(ctx, [bx.x + 125, bx.y + 34], [bx.x + px, bx.y + 92], 1, PAL.sky, 1.8);
          box3D(ctx, bx.x + px - 22, bx.y + 94, 44, 42, PAL.sky, 1, 5);
          txt(ctx, '3 H\n3 T\n1 O', bx.x + px, bx.y + 115, PAL.wh, 10);
        });
        lineP(ctx, [bx.x + 125, bx.y + 34], [bx.x + 248, bx.y + 92], 1, PAL.gold, 1.8);
        txt(ctx, '1 H\nrem', bx.x + 248, bx.y + 110, PAL.gold, 11);
        // Right: Exact Th H T O Down-by-Down Long Division (NCERT Image 1!)
        const lx = bx.x + 286, ly = bx.y + 24;
        txt(ctx, 'Th   H   T   O', lx + 92, ly, PAL.red, 13);
        txt(ctx, '4) 1324 (0 + 3 + 3 + 1', lx + 78, ly + 28, PAL.wh, 14);
        txt(ctx, '- 12', lx + 34, ly + 54, PAL.sky, 14); lineP(ctx, [lx + 16, ly + 66], [lx + 72, ly + 66], 1, PAL.wh, 1.5);
        txt(ctx, '12', lx + 46, ly + 80, PAL.red, 14);
        txt(ctx, '- 12', lx + 46, ly + 104, PAL.sky, 14); lineP(ctx, [lx + 28, ly + 116], [lx + 84, ly + 116], 1, PAL.wh, 1.5);
        txt(ctx, '04', lx + 58, ly + 130, PAL.wh, 14);
        txt(ctx, '- 4', lx + 58, ly + 154, PAL.sky, 14); lineP(ctx, [lx + 40, ly + 166], [lx + 92, ly + 166], 1, PAL.wh, 1.5);
        txt(ctx, '0', lx + 64, ly + 180, PAL.em, 15);
        foot('1324 ÷ 4 = 331 (Exact Down-by-Down Th H T O)!', PAL.em); break;
      }
      case 'p2c4_p3_s3_1325_div_4': {
        const y0 = T('1325 ÷ 4 = 331.25 (Regroup Ones -> Tenths -> Hundredths)', PAL.em);
        const bx = BX(y0, 38); const lx = bx.x + 92, ly = bx.y + 22;
        txt(ctx, 'Th  H  T  O  .  1/10  1/100', lx + 128, ly, PAL.gold, 13);
        txt(ctx, '4) 1325 (0 + 3 + 3 + 1 . 2 + 5', lx + 128, ly + 26, PAL.wh, 14);
        const steps = [['-12', 44, PAL.sky], ['05 -> rem 1 One', 72, PAL.wh], ['-4', 96, PAL.sky], ['10  -> Tenths (Place . !)', 124, PAL.red], ['-8', 148, PAL.sky], ['20  -> Hundredths', 176, PAL.gold], ['-20 -> 0', 202, PAL.em]];
        steps.forEach(([st, dy, col]) => txt(ctx, st, lx + 128, ly + dy, col, 13));
        foot('1325 ÷ 4 = 331.25  (Verified: 33125/100)!', PAL.gold); break;
      }
      case 'p2c4_p3_s4_ex9_10_11': {
        const y0 = T('Ex 9: 8) 237 (0 2 9 . 6 2 5  with Place-Value Arrows!', PAL.sky);
        const bx = BX(y0, 38); const lx = bx.x + 36, ly = bx.y + 20;
        txt(ctx, 'H  T  O  .  Tenths  Hund.  Thous.', lx + 178, ly, PAL.gold, 12);
        txt(ctx, '8) 237 (0 2 9 . 6   2   5', lx + 138, ly + 26, PAL.wh, 14);
        const rows = [
          ['16', '-> Tens', PAL.sky], ['77 / -72', '-> Ones', PAL.em],
          ['50 / -48', '-> Tenths', PAL.pur], ['20 / -16', '-> Hundredths', PAL.amb], ['40 / -40 -> 0', '-> Thousandths', PAL.pink]
        ];
        rows.forEach(([num, lbl, col], i) => {
          const yy = ly + 58 + i * 36;
          txt(ctx, num, lx + 78, yy, PAL.wh, 13, 'left');
          lineP(ctx, [lx + 195, yy], [lx + 245, yy], 1, PAL.cyan, 2.2);
          txt(ctx, lbl, lx + 255, yy, col, 13, 'left');
        });
        foot('Ex 9: 29.625  |  Ex 10: 2.375 kg  |  Ex 11: 0.012!', PAL.gold); break;
      }
      case 'p2c4_p3_s5_p83_q1_4': {
        const y0 = T('p. 83 Q1-Q4: Decimals & Shift Patterns', PAL.pur);
        bigEq3D(ctx, BX(y0, 36), ['Q1: 18/5=3.6 | 415/4=103.75 | 1217/2=608.5 | 4827/8=603.375', 'Q2: (a) 381.5 (iii)   |   (b) 445.875 (iii)', 'Q3 (÷4): 33 -> 3.3 -> 0.33 -> 0.033', 'Q4 (÷8): 15.75 -> 1.575 -> 0.1575 -> 0.01575 -> 0.001575'], [PAL.sky, PAL.gold, PAL.em, PAL.pink], t);
        foot('All p. 83 exercises verified!', PAL.em); break;
      }
      case 'p2c4_p4_s1_ex12_13': {
        const y0 = T('Decimal Divisors: Multiply Both by 10 or 100!', PAL.sky);
        bigEq3D(ctx, BX(y0, 36), ['126 ÷ 2.5 = 1260 ÷ 25 = 50.4 km/h', '4.68 ÷ 1.3 = 46.8 ÷ 13 = 3.6', '4.68 ÷ 0.13 = 468 ÷ 13 = 36'], [PAL.sky, PAL.em, PAL.gold], t);
        foot('Convert divisor into a whole number first!', PAL.gold); break;
      }
      case 'p2c4_p4_s2_cyclic_142857': {
        const y0 = T('1 ÷ 7 Remainder Loop & Magic Cyclic 142857!', PAL.pink);
        const bx = BX(y0, 38); const cx = bx.x + bx.w / 2, cy = bx.y + 100, r = 64;
        const rems = [1, 3, 2, 6, 4, 5];
        rems.forEach((v, i) => {
          const a = -Math.PI / 2 + (i * Math.PI * 2) / 6;
          const x = cx + Math.cos(a) * r, y = cy + Math.sin(a) * r;
          dot(ctx, [x, y], PAL.gold, 14); txt(ctx, String(v), x, y, '#000', 14);
        });
        txt(ctx, '1÷7 = 0.142857...\n142857 x 7 = 999,999!', cx, bx.y + 215, PAL.em, 15);
        foot('10÷3 = 3.333... | 142857 Cycles on x1..x6!', PAL.gold); break;
      }
      case 'p2c4_p4_s3_quotient_table': {
        const y0 = T('Dividend, Divisor & Quotient Table (p. 86)', PAL.gold);
        const bx = BX(y0, 38);
        table3D(ctx, bx.x + 12, bx.y + 34, [130, 145, 165], 54, ['Divisor', 'Example', 'Quotient vs Dividend'],
          [['Divisor > 1', '128 ÷ 4 = 32', 'SMALLER (< 128)'], ['0 < Div < 1', '128 ÷ 0.4 = 320', 'LARGER (> 128)'], ['Divisor = 1', '128 ÷ 1 = 128', 'EQUAL (= 128)']], PAL.gold, 12);
        foot('Dividing by <1 makes the Quotient GROW!', PAL.em); break;
      }
      case 'p2c4_p4_s4_p86_q1_5': {
        const y0 = T('pp. 86-87 Q1-Q5: Quotients & 156x12 = 1872', PAL.sky);
        bigEq3D(ctx, BX(y0, 36), ['Q1: 0.4, 3.25, 0.08, 0.625 | Q2: 20.72, 3.77', 'Q3: 18.72, 156, 1.2, 0.01872', 'Q4: 1000, 0.1, 10, 0.1, 10, 100', 'Q5: 1.64, 16.4, 164 (24.6÷1.5 = 2.46÷0.15!)'], [PAL.sky, PAL.em, PAL.gold, PAL.pink], t);
        foot('All Q1-Q5 answers verified!', PAL.gold); break;
      }
      case 'p2c4_p4_s5_p87_q6_10': {
        const y0 = T('p. 87 Q6-Q10 & Powers of 1/2^n and 1/5^n', PAL.em);
        bigEq3D(ctx, BX(y0, 36), ['Q6: 0.8 m | Q7: 17.4 cm | Q8: 375 ml', 'Q9: 18.61 km/l | Q10: 0.9 kg flour', '1/2^5 = 0.03125   |   1/5^5 = 0.00032', '2 x 5 = 10 -> Complementary Decimal Twins!'], [PAL.sky, PAL.em, PAL.gold, PAL.pur], t);
        foot('2 and 5 are decimal partners (2 x 5 = 10)!', PAL.gold); break;
      }
      case 'p2c4_p5_s1_leap_4yr': {
        const y0 = T('4.4 Look Before You Leap! Year 1-8 Table', PAL.gold);
        const bx = BX(y0, 38);
        table3D(ctx, bx.x + 8, bx.y + 24, [55, 55, 55, 55, 55, 55, 55, 55], 38,
          ['Y1', 'Y2', 'Y3', 'Y4', 'Y5', 'Y6', 'Y7', 'Y8'],
          [['365', '365', '365', '366', '365', '365', '365', '366']], PAL.gold, 12);
        txt(ctx, '100 Calendar Years = 36,525 days\n100 Earth Revolutions = 36,524.22 days\nDifference = +0.78 days (Overcompensated!)', bx.x + bx.w / 2, bx.y + 175, PAL.wh, 14);
        foot('0.2422 x 100 = 24.22 days drift without leap years!', PAL.em); break;
      }
      case 'p2c4_p5_s2_100_400_yr': {
        const y0 = T('100th-Year & 400th-Year Adjustments', PAL.sky);
        bigEq3D(ctx, BX(y0, 36), ['Skip 100th yr: 24 leap + 76 normal = 36,524 days', '1000 yrs: 3,65,240 vs 3,65,242.2 (-2.2 d short!)', 'Keep 400th yr (÷400): 242 leap yrs in 1000', 'Total = 3,65,242 days (only 0.2 d off!)'], [PAL.sky, PAL.red, PAL.em, PAL.gold], t);
        foot('400th-year rule makes 1000 yrs accurate to 0.2 days!', PAL.em); break;
      }
      case 'p2c4_p5_s3_10000yr_india': {
        const y0 = T('10,000 Years (+2 Days) & Indian Panchanga', PAL.pur);
        bigEq3D(ctx, BX(y0, 36), ['10,000 Cal Yrs = 36,52,420 days', '10,000 Earth Yrs = 36,52,422 days', 'Gap = 2 days -> Add 1 day every 5,000 yrs!', 'India: Adhika Masa aligns Lunar & Solar years!'], [PAL.sky, PAL.gold, PAL.em, PAL.pink], t);
        foot('Indian astronomy aligned calendars centuries ago!', PAL.gold); break;
      }
      case 'p2c4_p6_s1_p93_q1_4': {
        const y0 = T('p. 93 Q1-Q4: Chips, Arrows, Bananas & Shelf', PAL.em);
        bigEq3D(ctx, BX(y0, 36), ['Q1: Chips ₹0.302/g < Chikki ₹0.336/g (Cheaper!)', 'Q2: Arrows = 3.16  &  2.162', 'Q3: 175 - 90 = ₹85 Profit', 'Q4: 160 ÷ 2.5 = 64 Books (0 cm left!)'], [PAL.em, PAL.sky, PAL.gold, PAL.pink], t);
        foot('Questions 1 to 4 verified!', PAL.gold); break;
      }
      case 'p2c4_p6_s2_p94_q5_8': {
        const y0 = T('p. 94 Q5 Complete Metric Table & Q6-Q8', PAL.sky);
        const bx = BX(y0, 38);
        table3D(ctx, bx.x + 12, bx.y + 18, [144, 144, 152], 42, ['Length', 'Mass / Len', 'Length / Vol'],
          [['5.5 km = 5500 m', '35 cm = 0.35 m', '14.5 cm = 145 mm'], ['68 g = 0.068 kg', '9.02 m = 9020 mm', '125.5 ml = 0.1255 l']], PAL.sky, 11);
        txt(ctx, 'Q6 Patiganita: 2.5 & 17.214... | Q8: 21, 21, 2100, 0.21, 2100, 21', bx.x + bx.w / 2, bx.y + 190, PAL.gold, 13);
        foot('Complete Metric Table + Sridharacharya solved!', PAL.em); break;
      }
      case 'p2c4_p6_s3_p94_q9_11': {
        const y0 = T('p. 94 Q9 Complete 5x5 (a ÷ b) Grid Table', PAL.gold);
        const bx = BX(y0, 38);
        table3D(ctx, bx.x + 8, bx.y + 14, [64, 76, 76, 76, 76, 82], 32, ['b \\ a', '1517', '151.7', '15.17', '1.517', '15170'],
          [['37', '41', '4.1', '0.41', '0.041', '410'], ['3.7', '410', '41', '4.1', '0.41', '4100'], ['0.37', '4100', '410', '41', '4.1', '41000'], ['0.037', '41000', '4100', '410', '41', '410000'], ['370', '4.1', '0.41', '0.041', '0.0041', '41']], PAL.gold, 10);
        foot('Q10 Max=442.8, Min=10.32 | Q11: f < c < a < e < d < b!', PAL.em, 13); break;
      }
      case 'p2c4_p6_s4_exam_pyqs': {
        const y0 = T('3 Classic CBSE / KV Exam PYQs', PAL.gold);
        bigEq3D(ctx, BX(y0, 36), ['PYQ 1: 43.2 ÷ 2.4 = 432 ÷ 24 = 18 km/l', 'PYQ 2: 12.5 ÷ 2.5 = 5 Sides (Pentagon)', 'PYQ 3: 5.5 x ₹42.50 = ₹233.75 -> ₹266.25 Back'], [PAL.sky, PAL.em, PAL.pink], t);
        foot('Mileage + Polygon + Bill = Full Marks!', PAL.gold); break;
      }
      case 'p2c4_p6_s5_summary_hidato': {
        const y0 = T('Hidato Solved Path (1 -> 40) & Chapter 4 Summary', PAL.em);
        const bx = BX(y0, 38); const cs = 36, ox = bx.x + (bx.w - cs * 6) / 2, oy = bx.y + 12;
        const G = [
          [32,33,35,36,37,0],[31,34,24,22,38,0],[30,25,23,21,12,39],
          [0,26,20,13,40,11],[27,28,14,19,9,10],[0,15,16,18,8,2],[0,0,17,7,1,0],[0,0,0,0,5,4]
        ];
        for (let r = 0; r < 6; r++) for (let c = 0; c < 6; c++) {
          const v = G[r][c]; if (!v) continue;
          const xx = ox + c * cs, yy = oy + r * cs;
          box3D(ctx, xx, yy, cs - 2, cs - 2, v === 1 || v === 40 ? PAL.pink : PAL.sky, 1, 4);
          txt(ctx, String(v), xx + cs / 2 - 1, yy + cs / 2 - 1, PAL.wh, 11);
        }
        foot('Connect 1 -> 40 via Adjacent/Diagonal Steps!', PAL.gold); break;
      }
      default: { const y0 = T('Another Peek Beyond the Point', PAL.sky); box3D(ctx, rx + 80, y0 + 40, rw - 160, rh - 140, PAL.sky, 1, 12); break; }
    }
  }
"""
