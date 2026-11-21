"""
Manim-Grade 3D Visuals & Live Animations for Class 7 Maths (Part-II) Chapter 3: Finding Common Ground
26 unique diag.type cases — 0 repeated templates, 0 card borders, 0 ★ stars!
Includes 3D Tiling Floor (12x16), Jump Jackpot leaps, Prime Factorisation Ladders, Joint HCF+LCM Ladder,
Torans (6 & 8 cm), Blue Stars cycle, Mahaviracharya 1260 sum, and Mystery Colours 101-110 Prime-Factor Rings!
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
  function bigEq3D(ctx, bx, lines, cols, t) {
    lines.forEach((ln, i) => {
      const yy = bx.y + 34 + i * 62;
      const p = ez(seg(t, 0.2 + i * 0.55, 1.0 + i * 0.55));
      ctx.save(); ctx.globalAlpha = p;
      lineP(ctx, [bx.x + 28, yy + 22], [bx.x + bx.w - 28, yy + 22], p, hexA(cols[i], 0.4), 1.5, [4, 4]);
      hand(ctx, ln, bx.x + bx.w / 2, yy, cols[i], 18);
      ctx.restore();
    });
  }
  function primeRing(ctx, cx, cy, r, num, cols) {
    const n = cols.length;
    ctx.save();
    for (let i = 0; i < n; i++) {
      const a0 = -Math.PI / 2 + (i * 2 * Math.PI) / n + (n > 1 ? 0.06 : 0);
      const a1 = -Math.PI / 2 + ((i + 1) * 2 * Math.PI) / n - (n > 1 ? 0.06 : 0);
      ctx.strokeStyle = cols[i]; ctx.lineWidth = 7; ctx.shadowColor = cols[i]; ctx.shadowBlur = 8;
      ctx.beginPath(); ctx.arc(cx, cy, r, a0, a1); ctx.stroke();
    }
    ctx.restore();
    txt(ctx, String(num), cx, cy, PAL.wh, 13);
  }
  function ladder3D(ctx, cx, oy, steps, bot, col) {
    steps.forEach(([div, vals], i) => {
      const yy = oy + i * 36;
      txt(ctx, String(div), cx - 54, yy, PAL.gold, 15, 'right');
      txt(ctx, vals, cx - 28, yy, PAL.wh, 15, 'left');
      lineP(ctx, [cx - 42, yy - 14], [cx - 42, yy + 18], 1, col, 2);
      lineP(ctx, [cx - 42, yy + 18], [cx + 88, yy + 18], 1, col, 2);
    });
    txt(ctx, bot, cx - 28, oy + steps.length * 36, PAL.em, 15, 'left');
  }

  function renderDiagram(ctx, s, rx, ry, rw, rh, t, hookEnd) {
    const d = s.diag || {};
    const T = (title, col = PAL.sky) => BOARD_LAYOUT.drawDiagramTitle(ctx, title, rx, ry, rw, col);
    const BX = (y0, padB = 34) => ({ x: rx + 10, y: y0 + 4, w: rw - 20, h: Math.max(120, ry + rh - y0 - padB) });
    const foot = (msg, col = PAL.em, sz = 14) => hand(ctx, msg, rx + rw / 2, ry + rh - 14, col, sz);

    switch (d.type) {
      case 'p2c3_p1_s1_sameeksha_tiling': {
        const y0 = T('12 ft x 16 ft Floor -> 12 Square Tiles of 4 ft x 4 ft!', PAL.gold);
        const bx = BX(y0, 38); const cs = 54, ox = bx.x + (bx.w - cs * 4) / 2, oy = bx.y + 34;
        box3D(ctx, ox, oy, cs * 4, cs * 3, PAL.sky, 1, 14);
        const p = ez(seg(t, 0.3, 3.2));
        for (let r = 0; r < 3; r++) for (let c = 0; c < 4; c++) {
          const show = clamp(p * 12 - (r * 4 + c), 0, 1);
          if (show > 0.05) {
            ctx.save(); ctx.globalAlpha = show;
            ctx.fillStyle = hexA((r + c) % 2 ? PAL.sky : PAL.em, 0.25);
            ctx.fillRect(ox + c * cs + 2, oy + r * cs + 2, cs - 4, cs - 4);
            ctx.strokeStyle = PAL.gold; ctx.lineWidth = 1.6; ctx.strokeRect(ox + c * cs, oy + r * cs, cs, cs);
            txt(ctx, '4x4', ox + c * cs + cs / 2, oy + r * cs + cs / 2, PAL.wh, 12);
            ctx.restore();
          }
        }
        hand(ctx, '16 ft', ox + cs * 2, oy - 16, PAL.gold, 15);
        hand(ctx, '12 ft', ox + cs * 4 + 28, oy + cs * 1.5, PAL.sky, 15);
        foot('HCF(12, 16) = 4 ft  ->  3 x 4 = 12 Tiles!', PAL.em); break;
      }
      case 'p2c3_p1_s2_lekhana_rice': {
        const y0 = T('Lekhana: 84 kg & 108 kg -> 12 kg Equal Rice Bags!', PAL.em);
        const bx = BX(y0, 38); const cx = bx.x + bx.w / 2;
        box3D(ctx, cx - 155, bx.y + 34, 130, 86, PAL.sky, 1, 10); txt(ctx, 'Farm 1\n84 kg\n(7 x 12 kg)', cx - 90, bx.y + 77, PAL.wh, 14);
        box3D(ctx, cx + 25, bx.y + 34, 130, 86, PAL.em, 1, 10); txt(ctx, 'Farm 2\n108 kg\n(9 x 12 kg)', cx + 90, bx.y + 77, PAL.wh, 14);
        box3D(ctx, cx - 95, bx.y + 156, 190, 62, PAL.gold, 1, 10); txt(ctx, 'HCF = 12 kg / bag', cx, bx.y + 187, PAL.gold, 16);
        foot('7 + 9 = 16 Equal Bags (Minimum Count)!', PAL.gold); break;
      }
      case 'p2c3_p1_s3_jump_ab': {
        const y0 = T('Jump Jackpot: (a) 14 & 30 -> 2  |  (b) 7 & 11 -> 1', PAL.sky);
        bigEq3D(ctx, BX(y0, 36), ['(a) 14 & 30: Common = {1, 2} -> HCF = 2', '(b) 7 & 11: Both Prime -> HCF = 1 (Co-prime!)'], [PAL.sky, PAL.gold], t);
        foot('Longest Jump = HCF!', PAL.em); break;
      }
      case 'p2c3_p1_s4_jump_cd': {
        const y0 = T('Jump Jackpot: (c) 30 & 50 -> 10  |  (d) 28 & 42 -> 14', PAL.pur);
        bigEq3D(ctx, BX(y0, 36), ['(c) 30 & 50: Common {1,2,5,10} -> HCF = 10', '(d) 28 & 42: Common {1,2,7,14} -> HCF = 14', 'Jump j divides BOTH => Max j = HCF!'], [PAL.sky, PAL.em, PAL.gold], t);
        foot('HCF(30,50) = 10  |  HCF(28,42) = 14!', PAL.gold); break;
      }
      case 'p2c3_p2_s1_div_method': {
        const y0 = T('Division Method: 105 = 3x5x7  |  1200 = 2^4 x 3 x 5^2', PAL.gold);
        const bx = BX(y0, 38);
        ladder3D(ctx, bx.x + bx.w * 0.25, bx.y + 42, [[3, '105'], [5, '35']], '7', PAL.sky);
        ladder3D(ctx, bx.x + bx.w * 0.72, bx.y + 22, [[2, '1200'], [2, '600'], [2, '300'], [2, '150'], [3, '75'], [5, '25']], '5', PAL.em);
        foot('Collect Left Column + Bottom Prime!', PAL.em); break;
      }
      case 'p2c3_p2_s2_840_225': {
        const y0 = T('Subparts of Prime Factorisation (840 & 225)', PAL.sky);
        bigEq3D(ctx, BX(y0, 36), ['840 = 2^3 x 3 x 5 x 7', '28=2x2x7 (YES) | 27=3x3x3 (NO!)', '225 = 3^2 x 5^2 -> 9 Factors!'], [PAL.sky, PAL.gold, PAL.em], t);
        foot('225 Factors: 1, 3, 5, 9, 15, 25, 45, 75, 225!', PAL.gold); break;
      }
      case 'p2c3_p2_s3_90_105_132': {
        const y0 = T('p. 51 Factors: 90 (12), 105 (8) & 132 (12)', PAL.em);
        bigEq3D(ctx, BX(y0, 36), ['90 = 2 x 3^2 x 5 -> 12 Factors', '105 = 3 x 5 x 7 -> 8 Factors', '132 = 2^2 x 3 x 11 -> 12 Factors'], [PAL.sky, PAL.gold, PAL.em], t);
        foot('Every subpart gives an exact factor!', PAL.gold); break;
      }
      case 'p2c3_p2_s4_360_840_anshu': {
        const y0 = T("360 (24), 840 (32) & Anshu's Counterexample", PAL.red);
        bigEq3D(ctx, BX(y0, 36), ['360 = 2^3 x 3^2 x 5 -> 24 Factors', '840 = 2^3 x 3 x 5 x 7 -> 32 Factors', '96 = 2^5 x 3 (6 primes) vs 121 = 11x11 (2!)'], [PAL.sky, PAL.em, PAL.red], t);
        foot('121 > 96, yet 121 has FEWER prime factors!', PAL.gold); break;
      }
      case 'p2c3_p3_s1_ex1_2_3': {
        const y0 = T('Ex 1-3: Common Subparts & Co-Prime HCF', PAL.gold);
        bigEq3D(ctx, BX(y0, 36), ['Ex 1 (45, 75): 3x5 -> HCF = 15', 'Ex 2 (112, 84): 2x2x7 -> HCF = 28', 'Ex 3 (96, 275): No shared prime -> HCF = 1'], [PAL.em, PAL.sky, PAL.pink], t);
        foot('96 & 275 are Co-Prime (HCF = 1)!', PAL.em); break;
      }
      case 'p2c3_p3_s2_p53_ae': {
        const y0 = T('p. 53 (a)-(e): Common Factors & HCF', PAL.sky);
        bigEq3D(ctx, BX(y0, 36), ['(a) 50, 60 -> 10   |   (b) 140, 275 -> 5', '(c) 77, 725 -> 1   |   (d) 370, 592 -> 74', '(e) 81, 243 -> 81'], [PAL.sky, PAL.em, PAL.gold], t);
        foot('All 5 HCFs verified!', PAL.gold); break;
      }
      case 'p2c3_p3_s3_ex4_ex5': {
        const y0 = T('Min-Power HCF Rule: Ex 4 (30,72) & Ex 5 (225,750)', PAL.em);
        bigEq3D(ctx, BX(y0, 36), ['30 = 2x3x5  |  72 = 2^3x3^2 -> HCF = 2x3 = 6', '225 = 3^2x5^2  |  750 = 2x3x5^3 -> HCF = 3x5^2 = 75'], [PAL.sky, PAL.em], t);
        foot('Minimum power of each COMMON prime!', PAL.gold); break;
      }
      case 'p2c3_p3_s4_p54_q1abc': {
        const y0 = T('p. 54 Q1(a)-(c): HCFs', PAL.pur);
        bigEq3D(ctx, BX(y0, 36), ['(a) HCF(24, 180) = 2^2 x 3 = 12', '(b) HCF(42, 75, 24) = 3', '(c) HCF(240, 378) = 2 x 3 = 6'], [PAL.sky, PAL.gold, PAL.em], t);
        foot('Answers: 12, 3, and 6!', PAL.gold); break;
      }
      case 'p2c3_p3_s5_p54_q1de_q2': {
        const y0 = T('p. 54 Q1(d)-(e) & Composite Trap Q2', PAL.red);
        bigEq3D(ctx, BX(y0, 36), ['(d) HCF(400, 2500) = 100', '(e) HCF(300, 800) = 100', 'Q2: 72=6x12, 144=8x18 -> HCF = 72 (NOT 1!)'], [PAL.sky, PAL.em, PAL.red], t);
        foot('Always factorise to PRIMES first!', PAL.gold); break;
      }
      case 'p2c3_p4_s1_torans_gajak': {
        const y0 = T('Torans (6 & 8 cm -> 24 cm) & Gajak (7 & 10 -> 70 d)', PAL.gold);
        const bx = BX(y0, 38); const ox = bx.x + 36, uw = (bx.w - 72) / 24;
        for (let i = 0; i < 4; i++) { box3D(ctx, ox + i * 6 * uw, bx.y + 52, 6 * uw - 3, 30, PAL.sky, 1, 6); txt(ctx, '6', ox + (i * 6 + 3) * uw, bx.y + 67, PAL.wh, 12); }
        for (let i = 0; i < 3; i++) { box3D(ctx, ox + i * 8 * uw, bx.y + 108, 8 * uw - 3, 30, PAL.em, 1, 6); txt(ctx, '8', ox + (i * 8 + 4) * uw, bx.y + 123, PAL.wh, 12); }
        txt(ctx, 'LCM(6, 8) = 24 cm   |   LCM(7, 10) = 70 days', bx.x + bx.w / 2, bx.y + 190, PAL.gold, 16);
        foot('First alignment = Lowest Common Multiple (LCM)!', PAL.em); break;
      }
      case 'p2c3_p4_s2_idli_vada': {
        const y0 = T('Idli-Vada Game: First Common Multiple = LCM!', PAL.sky);
        bigEq3D(ctx, BX(y0, 36), ['(a) LCM(4, 6) = 12   |   (b) LCM(7, 11) = 77', '(c) LCM(14, 30) = 210   |   (d) LCM(15, 55) = 165'], [PAL.sky, PAL.em], t);
        foot('First "Idli-Vada" call = Exact LCM!', PAL.gold); break;
      }
      case 'p2c3_p4_s3_ex6_ex7': {
        const y0 = T('Max-Power LCM Rule: Ex 6 & Ex 7', PAL.em);
        bigEq3D(ctx, BX(y0, 36), ['14 = 2x7, 35 = 5x7 -> LCM = 2x5x7 = 70', '96 = 2^5 x 3, 360 = 2^3 x 3^2 x 5', 'LCM = 2^5 x 3^2 x 5 = 1,440!'], [PAL.sky, PAL.gold, PAL.em], t);
        foot('Maximum power of EVERY prime factor!', PAL.gold); break;
      }
      case 'p2c3_p4_s4_p58_ad': {
        const y0 = T('p. 58 (a)-(d): Four LCMs', PAL.pur);
        bigEq3D(ctx, BX(y0, 36), ['(a) LCM(30, 72) = 360   |   (b) LCM(36, 54) = 108', '(c) LCM(105, 195, 65) = 1,365', '(d) LCM(222, 370) = 1,110'], [PAL.sky, PAL.em, PAL.gold], t);
        foot('All 4 LCMs verified!', PAL.em); break;
      }
      case 'p2c3_p5_s1_generalisation': {
        const y0 = T('Algebraic Generalisations for HCF & LCM', PAL.gold);
        bigEq3D(ctx, BX(y0, 36), ['n & 5n: HCF = n, LCM = 5n', 'Consecutive (n, n+1): HCF = 1, LCM = n(n+1)', 'Consecutive Evens (2k, 2k+2): HCF = 2'], [PAL.sky, PAL.em, PAL.gold], t);
        foot('Co-primes: HCF = 1 & LCM = a x b!', PAL.em); break;
      }
      case 'p2c3_p5_s2_scaling_mult': {
        const y0 = T('Scaling Rule: HCF(ka, kb) = k x HCF(a, b)', PAL.sky);
        bigEq3D(ctx, BX(y0, 36), ['Doubling (270,50 -> 540,100): HCF 10 -> 20', '(a) 18x5 = 90   |   (b) 10x1 = 10', '(c) 5x1 = 5   |   (d) 12x4 = 48'], [PAL.gold, PAL.sky, PAL.em], t);
        foot('When remaining factors are co-prime, HCF = k!', PAL.gold); break;
      }
      case 'p2c3_p5_s3_joint_ladder': {
        const y0 = T('Efficient Joint Ladder: HCF & LCM in One Go!', PAL.em);
        const bx = BX(y0, 38);
        ladder3D(ctx, bx.x + bx.w * 0.25, bx.y + 40, [[10, '630, 770'], [7, '63, 77']], '9, 11', PAL.gold);
        ladder3D(ctx, bx.x + bx.w * 0.72, bx.y + 40, [[30, '90, 150']], '3, 5', PAL.sky);
        foot('HCF = Left Col | LCM = Left Col x Bottom Row!', PAL.gold); break;
      }
      case 'p2c3_p5_s4_hcf_lcm_prod': {
        const y0 = T('Golden Law: HCF(a, b) x LCM(a, b) = a x b', PAL.gold);
        bigEq3D(ctx, BX(y0, 36), ['105 x 95 = 5 x 1995 = 9,975', '45 x 105 = 15 x 315 = 4,725', '3-Number Trap (2, 4, 6): 2 x 12 = 24 ≠ 48!'], [PAL.em, PAL.sky, PAL.red], t);
        foot('Valid for 2 Numbers ONLY!', PAL.gold); break;
      }
      case 'p2c3_p6_s1_p63_q1_5': {
        const y0 = T('p. 63 Q1-Q5: Blue Stars (28) & 105 Cows', PAL.sky);
        bigEq3D(ctx, BX(y0, 36), ['Q1: 4,10,16,22,[28]  &  3,8,13,18,23,[28]', 'Q2: Neither Multiple Nor Factor (No, No)', 'Q5: LCM(3, 5, 7) = 105 Cows (< 200)!'], [PAL.sky, PAL.red, PAL.em], t);
        foot('Blue stars meet at 28th | 105 Karnataka cows!', PAL.gold); break;
      }
      case 'p2c3_p6_s2_p64_q6_10': {
        const y0 = T('p. 64 Q6-Q10: Box Cubes, 306/36 & Rem 10 ÷ 11', PAL.amb);
        bigEq3D(ctx, BX(y0, 36), ['Q6: 6, 3, 2 cm fit 12x18x36 | Q7: HCF=18', 'Q8: 420 x 5 = 2,100 (190x11 + 10!)', 'Q9: 36 (or 72)   |   Q10: m x n > both!'], [PAL.sky, PAL.gold, PAL.em], t);
        foot('Q8 = 2,100 | Q10 = Greater than both primes!', PAL.gold); break;
      }
      case 'p2c3_p6_s3_p64_q11_13': {
        const y0 = T('p. 64 Q11-Q13: Dog-Rabbit (75) & Mahaviracharya (= 1)', PAL.pink);
        bigEq3D(ctx, BX(y0, 36), ['Q11: 150 / (9 - 7) = 75 Leaps!', 'Q12: LCM(1..10) = 360 (or 2,520 with 7)', 'Q13 (850 CE): (672+63+245+220+60)/1260 = 1!'], [PAL.sky, PAL.gold, PAL.em], t);
        foot('Mahaviracharya 850 CE Sum = EXACTLY 1!', PAL.em); break;
      }
      case 'p2c3_p6_s4_exam_pyqs': {
        const y0 = T('3 Classic CBSE / KV Exam PYQs', PAL.gold);
        bigEq3D(ctx, BX(y0, 36), ['PYQ 1: HCF(700, 525) = 175 cm (12 Tiles)', 'PYQ 2: LCM(28,42,63) = 252s -> 10:04:12 a.m.', 'PYQ 3: (6 x 864) / 96 = 54'], [PAL.sky, PAL.em, PAL.pink], t);
        foot('Tiling + Traffic Lights + HCF x LCM = 100%!', PAL.gold); break;
      }
      case 'p2c3_p6_s5_summary_rings': {
        const y0 = T('Mystery Colours! Prime-Factor Rings for 101-110', PAL.gold);
        const bx = BX(y0, 38);
        const G = '#4ade80', P = '#f472b6', Y = '#facc15', B = '#38bdf8', R = '#ef4444';
        const rings = [
          [101, [R]], [102, [G, P, R]], [103, [R]], [104, [G, G, G, R]], [105, [P, Y, B]],
          [106, [G, R]], [107, [R]], [108, [G, G, P, P, P]], [109, [R]], [110, [G, Y, R]]
        ];
        rings.forEach(([num, cols], i) => {
          const r = Math.floor(i / 5), c = i % 5;
          primeRing(ctx, bx.x + 56 + c * 82, bx.y + 68 + r * 98, 26, num, cols);
        });
        foot('2=Green | 3=Pink | 5=Yellow | 7=Blue | >=11=Red!', PAL.em); break;
      }
      default: { const y0 = T('Finding Common Ground', PAL.sky); box3D(ctx, rx + 80, y0 + 40, rw - 160, rh - 140, PAL.sky, 1, 12); break; }
    }
  }
"""
