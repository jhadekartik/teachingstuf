"""
Manim-Grade 3D Visuals, Dot Plots, Clustered Bar Graphs & Crisp Tables for Class 7 Maths (Part-II) Chapter 5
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
  function box3D(ctx, x, y, w, h, col, p = 1, dep = 8) {
    if (p <= 0.02) return;
    ctx.save(); ctx.globalAlpha = clamp(p, 0, 1);
    const dx = dep * 0.65, dy = -dep * 0.55;
    ctx.fillStyle = hexA(col, 0.14); ctx.strokeStyle = hexA(col, 0.45); ctx.lineWidth = 1.3;
    ctx.beginPath(); ctx.rect(x + dx, y + dy, w, h); ctx.fill(); ctx.stroke();
    [[x, y], [x + w, y], [x + w, y + h], [x, y + h]].forEach(([px, py]) => {
      ctx.beginPath(); ctx.moveTo(px, py); ctx.lineTo(px + dx, py + dy); ctx.stroke();
    });
    const g = ctx.createLinearGradient(x, y, x + w, y + h);
    g.addColorStop(0, hexA(col, 0.34)); g.addColorStop(1, hexA(col, 0.10));
    ctx.fillStyle = g; ctx.strokeStyle = col; ctx.lineWidth = 2.0; ctx.shadowColor = col; ctx.shadowBlur = 9;
    ctx.beginPath(); ctx.rect(x, y, w, h); ctx.fill(); ctx.stroke();
    ctx.restore();
  }
  function table3D(ctx, ox, oy, colWidths, rowH, headers, rows, col, sz = 11) {
    const totW = colWidths.reduce((a, b) => a + b, 0);
    const totH = rowH * (rows.length + 1);
    box3D(ctx, ox, oy, totW, totH, col, 1, 7);
    ctx.save();
    ctx.fillStyle = hexA(col, 0.28); ctx.fillRect(ox, oy, totW, rowH);
    ctx.strokeStyle = hexA(col, 0.55); ctx.lineWidth = 1.2;
    let cx = ox;
    for (let c = 0; c < colWidths.length; c++) {
      txt(ctx, headers[c], cx + colWidths[c] / 2, oy + rowH / 2, PAL.gold, sz);
      cx += colWidths[c];
      if (c < colWidths.length - 1) {
        ctx.beginPath(); ctx.moveTo(cx, oy); ctx.lineTo(cx, oy + totH); ctx.stroke();
      }
    }
    for (let r = 0; r < rows.length; r++) {
      const ry = oy + (r + 1) * rowH;
      ctx.beginPath(); ctx.moveTo(ox, ry); ctx.lineTo(ox + totW, ry); ctx.stroke();
      let rcx = ox;
      for (let c = 0; c < colWidths.length; c++) {
        const val = rows[r][c] !== undefined ? rows[r][c] : '';
        txt(ctx, val, rcx + colWidths[c] / 2, ry + rowH / 2, c === colWidths.length - 1 ? PAL.em : PAL.wh, sz);
        rcx += colWidths[c];
      }
    }
    ctx.restore();
  }
  function dotPlot3D(ctx, ox, oy, w, h, vmin, vmax, step, counts, col, titleStr, meanV = null, medV = null, t = 1) {
    txt(ctx, titleStr, ox + w / 2, oy + 10, col, 12);
    const axisY = oy + h - 22;
    lineP(ctx, [ox + 18, axisY], [ox + w - 18, axisY], 1, PAL.gr, 2);
    const mapX = v => ox + 26 + ((v - vmin) / (vmax - vmin)) * (w - 52);
    for (let v = vmin; v <= vmax + 0.001; v += step) {
      const px = mapX(v);
      lineP(ctx, [px, axisY - 4], [px, axisY + 4], 1, PAL.gr, 1.5);
      txt(ctx, String(Math.round(v * 10) / 10), px, axisY + 13, PAL.gr, 10);
    }
    const p = ez(seg(t, 0.05, 0.85));
    const entries = Object.entries(counts);
    entries.forEach(([k, cnt], idx) => {
      const val = parseFloat(k);
      const px = mapX(val);
      for (let c = 0; c < cnt; c++) {
        if ((idx / Math.max(1, entries.length)) <= p) {
          dot(ctx, [px, axisY - 12 - c * 13], col, 4.8);
        }
      }
    });
    if (meanV !== null) {
      const mx = mapX(meanV);
      lineP(ctx, [mx, oy + 20], [mx, axisY], 1, PAL.gold, 2);
      txt(ctx, `Mean=${meanV}`, mx - 4, oy + 26, PAL.gold, 10, 'right');
    }
    if (medV !== null) {
      const mdx = mapX(medV);
      lineP(ctx, [mdx, oy + 20], [mdx, axisY], 1, PAL.em, 2, [4, 3]);
      txt(ctx, `Med=${medV}`, mdx + 4, oy + 26, PAL.em, 10, 'left');
    }
  }
  function doubleBar3D(ctx, ox, oy, w, h, cats, v1, v2, maxV, yTicks, col1, col2, leg1, leg2, t = 1) {
    const px0 = ox + 46, py0 = oy + h - 28, pw = w - 62, ph = h - 54;
    txt(ctx, leg1, px0 + 30, oy + 12, col1, 11, 'left');
    box3D(ctx, px0 + 12, oy + 6, 12, 12, col1, 1, 3);
    txt(ctx, leg2, px0 + 165, oy + 12, col2, 11, 'left');
    box3D(ctx, px0 + 147, oy + 6, 12, 12, col2, 1, 3);
    lineP(ctx, [px0, py0], [px0 + pw, py0], 1, PAL.gr, 2);
    lineP(ctx, [px0, py0], [px0, py0 - ph], 1, PAL.gr, 2);
    yTicks.forEach(yt => {
      const yy = py0 - (yt / maxV) * ph;
      lineP(ctx, [px0, yy], [px0 + pw, yy], 1, hexA(PAL.gr, 0.22), 1);
      txt(ctx, String(yt), px0 - 8, yy, PAL.gr, 10, 'right');
    });
    const p = ez(seg(t, 0.05, 0.85));
    const slot = pw / cats.length;
    const bw = Math.min(20, slot * 0.34);
    cats.forEach((cat, i) => {
      const cx = px0 + slot * (i + 0.5);
      const h1 = (v1[i] / maxV) * ph * p;
      const h2 = (v2[i] / maxV) * ph * p;
      if (h1 > 1) box3D(ctx, cx - bw - 2, py0 - h1, bw, h1, col1, 1, 4);
      if (h2 > 1) box3D(ctx, cx + 2, py0 - h2, bw, h2, col2, 1, 4);
      txt(ctx, cat, cx, py0 + 13, PAL.wh, cats.length > 8 ? 9 : 10);
    });
  }
  function horizBar3D(ctx, ox, oy, w, h, labels, vals, maxV, colFn, t = 1) {
    const px0 = ox + 96, pw = w - 120, rh = Math.min(26, (h - 24) / labels.length);
    const p = ez(seg(t, 0.05, 0.85));
    labels.forEach((lb, i) => {
      const yy = oy + 12 + i * rh;
      txt(ctx, lb, px0 - 8, yy + rh * 0.42, PAL.wh, 10, 'right');
      const bw = Math.max(4, (vals[i] / maxV) * pw * p);
      const cc = colFn(i);
      box3D(ctx, px0, yy + 3, bw, rh - 7, cc, 1, 4);
      txt(ctx, String(vals[i]), px0 + bw + 8, yy + rh * 0.42, cc, 10, 'left');
    });
  }

  function renderDiagram(ctx, s, rx, ry, rw, rh, t, hookEnd) {
    const d = s.diag || {};
    const T = (txtStr, col = PAL.sky) => BOARD_LAYOUT.drawDiagramTitle(ctx, txtStr, rx, ry, rw, col);
    const BX = (y0, pad = 34) => ({ x: rx + 10, y: y0 + 6, w: rw - 20, h: Math.max(120, ry + rh - y0 - pad) });
    const foot = (msg, col = PAL.gold, sz = 13) => hand(ctx, msg, rx + rw / 2, ry + rh - 14, col, sz);

    switch (d.type) {
      case 'stat_bubbles_5_1': {
        const y0 = T('Statistical vs Non-Statistical Questions (p. 98)', PAL.sky);
        const bx = BX(y0, 38);
        table3D(ctx, bx.x + 8, bx.y + 12, [bx.w * 0.14, bx.w * 0.56, bx.w * 0.25], 34,
          ['Q', 'Question (p. 98 Math Talk)', 'Statistical?'],
          [['(a)', 'Price of a tennis ball in India', 'NO (Fixed)'],
           ['(b)', 'Ages of dogs on this street', 'YES (Varies)'],
           ['(c)', 'Fraction liking walking up hill', 'YES (Data)'],
           ['(d)', 'Do you like reading?', 'NO (1 Person)'],
           ['(e)', 'Bricks in this wall', 'NO (1 Count)'],
           ['(f)', 'Best bowler yesterday', 'NO (1 Fact)'],
           ['(g)', 'Barmer rainfall pattern last yr', 'YES (Varies)']], PAL.sky, 11);
        foot('Needs Data + Expects Variability = Statistical!', PAL.em); break;
      }
      case 'cricket_mean_table_5_2': {
        const y0 = T('Series 2 Runs & Arithmetic Mean (p. 99)', PAL.em);
        const bx = BX(y0, 38);
        table3D(ctx, bx.x + 10, bx.y + 16, [88, 44, 44, 44, 44, 44, 58, 72], 42,
          ['Player', 'M1', 'M2', 'M3', 'M4', 'M5', 'Total', 'Mean'],
          [['Shubman', '23', '7', '10', '52', '18', '110', '22*'],
           ['Yashasvi', '26', '53', '2', '—', '15', '96', '24']], PAL.em, 11);
        hand(ctx, 'Note: 110 ÷ 5 = 22 runs (Book prints 21 typo) | Yashasvi: 96 ÷ 4 = 24!', rx + rw / 2, bx.y + 185, PAL.gold, 13);
        doubleBar3D(ctx, bx.x + 18, bx.y + 215, bx.w - 36, 170, ['Series 1 Total', 'Series 2 Total', 'Series 2 Mean'], [128, 110, 22], [175, 96, 24], 200, [0, 50, 100, 150, 200], PAL.sky, PAL.pink, 'Shubman', 'Yashasvi', t);
        foot('Yashasvi (Mean 24) > Shubman (Mean 22) in Series 2!', PAL.gold); break;
      }
      case 'guava_fair_share_5_3': {
        const y0 = T('Fair-Share Guavas: Shreyas (5) vs Parag (6)', PAL.gold);
        const bx = BX(y0, 38);
        const g1 = [3, 8, 10, 5, 4], g2 = [5, 4, 6, 3, 4, 8];
        txt(ctx, 'Shreyas Group: 30 ÷ 5 = 6 Each', bx.x + bx.w * 0.25, bx.y + 18, PAL.em, 12);
        g1.forEach((v, i) => {
          const xx = bx.x + 28 + i * 36;
          for (let k = 0; k < v; k++) dot(ctx, [xx, bx.y + 175 - k * 14], PAL.em, 5.5);
          txt(ctx, String(v), xx, bx.y + 192, PAL.wh, 11);
        });
        txt(ctx, 'Parag Group: 30 ÷ 6 = 5 Each', bx.x + bx.w * 0.75, bx.y + 18, PAL.sky, 12);
        g2.forEach((v, i) => {
          const xx = bx.x + bx.w * 0.52 + i * 34;
          for (let k = 0; k < v; k++) dot(ctx, [xx, bx.y + 175 - k * 14], PAL.sky, 5.5);
          txt(ctx, String(v), xx, bx.y + 192, PAL.wh, 11);
        });
        table3D(ctx, bx.x + 16, bx.y + 220, [140, 150, 140], 34,
          ['Indian Term', 'Mathematician', 'Meaning'],
          [['Samarajju', 'Brahmagupta (628 CE)', 'Mean segment'],
           ['Samikarana', 'Mahaviracharya (850 CE)', 'Levelling'],
           ['Samamiti', 'Bhaskara II (1150 CE)', 'Equal measure']], PAL.gold, 11);
        foot('Fair-Share = Equal Height for Every Member!', PAL.em); break;
      }
      case 'race_enrolment_bars_5_4': {
        const y0 = T('p. 101 Q4 (100m Race) & Q5 (Enrolment)', PAL.pur);
        const bx = BX(y0, 38);
        doubleBar3D(ctx, bx.x + 12, bx.y + 10, bx.w - 24, 185,
          ['D1', 'D2', 'D3', 'D4', 'D5', 'D6', 'D7'],
          [17, 18, 17, 16, 19, 17, 18], [20, 18, 18, 17, 16, 16, 17],
          24, [0, 8, 16, 24], PAL.sky, PAL.or, 'Nikhil (17.43s)', 'Sunil (17.43s)', t);
        table3D(ctx, bx.x + 16, bx.y + 215, [110, 110, 110, 120], 36,
          ['Yr 1-2', 'Yr 3-4', 'Yr 5-6', 'Mean (÷6)'],
          [['1555, 1670', '1750, 2013', '2040, 2126', '1,859']], PAL.pur, 11);
        foot('Q1: 5 bounces | Q4: 17.43 s Tie | Q5: 1,859!', PAL.gold); break;
      }
      case 'onion_dot_plot_5_5': {
        const y0 = T('Onion Prices Dot Plot: Yahapur vs Wahapur (p. 103)', PAL.em);
        const bx = BX(y0, 38);
        const yCounts = {24:1, 25:1, 26:1, 28:1, 30:1, 35:1, 39:1, 43:1, 44:1, 49:1, 56:1, 59:1};
        const wCounts = {17:1, 19:1, 23:1, 30:1, 35:1, 38:1, 39:1, 42:2, 52:1, 53:1, 60:1};
        dotPlot3D(ctx, bx.x + 12, bx.y + 12, bx.w - 24, 165, 10, 60, 10, yCounts, PAL.em, 'Yahapur (Sum = ₹458, Range = 35)', 38.2, 37, t);
        dotPlot3D(ctx, bx.x + 12, bx.y + 195, bx.w - 24, 165, 10, 60, 10, wCounts, PAL.pur, 'Wahapur (Sum = ₹450, Range = 43)', 37.5, 38.5, t);
        foot('Yahapur Mean ₹38.17 > Wahapur ₹37.50 (Wahapur wider spread!)', PAL.gold); break;
      }
      case 'family_median_dotplot_5_6': {
        const y0 = T('Family Heights: Mean vs Median (p. 106)', PAL.gold);
        const bx = BX(y0, 38);
        dotPlot3D(ctx, bx.x + 12, bx.y + 12, bx.w - 24, 155, 115, 175, 10, {155:1, 160:1, 164:1, 165:1, 169:1, 173:1}, PAL.gold, 'Yaangba Family (Even n=6)', 164.3, 164.5, t);
        dotPlot3D(ctx, bx.x + 12, bx.y + 185, bx.w - 24, 155, 115, 175, 10, {118:1, 165:1, 170:1, 173:1, 175:1}, PAL.sky, 'Poovizhi Family (Odd n=5, Outlier 118)', 160.2, 170, t);
        foot('Outlier 118 pulls Mean down (160.2); Median stays 170 cm!', PAL.em); break;
      }
      case 'bookworm_dotplot_5_7': {
        const y0 = T('Bookworm (p. 107) & Newspaper Pages (p. 108)', PAL.pink);
        const bx = BX(y0, 38);
        dotPlot3D(ctx, bx.x + 12, bx.y + 10, bx.w - 24, 170, 0, 40, 5, {0:2, 1:1, 2:1, 3:1, 5:2, 6:1, 7:1, 8:2, 10:1, 12:1, 15:1, 40:1}, PAL.pink, 'Short Stories Read (15 Students, Outlier = 40)', 8.13, 6, t);
        dotPlot3D(ctx, bx.x + 12, bx.y + 195, bx.w - 24, 155, 5, 30, 5, {10:1, 16:2, 18:1, 20:1, 22:1, 26:1}, PAL.cyan, 'Newspaper Pages Mon-Sun (Balanced!)', 18.29, 18, t);
        foot('High Outlier -> Mean > Median | Balanced -> Mean ≈ Median!', PAL.gold); break;
      }
      case 'zero_vs_novalue_5_8': {
        const y0 = T('Zero vs No Value (p. 111) & 1-Min Estimate', PAL.cyan);
        const bx = BX(y0, 38);
        table3D(ctx, bx.x + 12, bx.y + 18, [120, 150, 95, 95], 40,
          ['Case', 'Scores', 'Count (n)', 'Mean'],
          [['0 Runs (M3)', '57, 13, 0, 84, 51, 27', '6 (0 counts!)', '38.67'],
           ['No Play (M5)', 'Did not play (—)', 'Excluded!', 'Divide by 6'],
           ['England 407/10', 'Median = 0 (6 zeroes)', '11 players', '35.27 (ex.19)']], PAL.cyan, 11);
        dotPlot3D(ctx, bx.x + 12, bx.y + 205, bx.w - 24, 150, 40, 70, 5, {45:1, 50:2, 55:2, 58:2, 59:3, 60:4, 62:2, 65:1, 70:1}, PAL.em, '1-Minute Eye-Close Estimates (Group A & B ~60s)', 59.3, 59.5, t);
        foot('0 is a real observation; "—" (Did not play) is NOT!', PAL.gold); break;
      }
      case 'date_palm_dotplot_5_9': {
        const y0 = T('Rintu Date-Palms (29 Trees) & Sumo vs Ballet (p. 113)', PAL.em);
        const bx = BX(y0, 38);
        dotPlot3D(ctx, bx.x + 12, bx.y + 10, bx.w - 24, 175, 40, 70, 5, {43:1,44:1,45:1,46:1,49:1,50:1,51:1,52:2,54:2,55:2,56:2,57:1,58:1,59:1,60:4,61:2,62:1,63:1,65:1,66:1,67:1}, PAL.em, 'Date-Palm Heights in Feet (13 trees < 55.9 ft)', 55.9, 56, t);
        table3D(ctx, bx.x + 16, bx.y + 205, [155, 135, 145], 38,
          ['Group', 'Mean Weight', 'Ratio'],
          [['Sumo Wrestlers (5)', '240.38 kg', '~5.67x'],
           ['Ballet Dancers (6)', '42.42 kg', '(~6 Times!)']], PAL.amb, 11);
        foot('Mean & Median ALWAYS stay between Min & Max!', PAL.gold); break;
      }
      case 'onion_double_bar_5_10': {
        const y0 = T('Double Column Graph: Yahapur vs Wahapur (p. 115)', PAL.sky);
        const bx = BX(y0, 38);
        doubleBar3D(ctx, bx.x + 12, bx.y + 14, bx.w - 24, 340,
          ['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'],
          [25,24,26,28,30,35,39,43,49,56,59,44],
          [19,17,23,30,38,35,42,39,53,60,52,42],
          65, [0, 10, 20, 30, 40, 50, 60], PAL.sky, PAL.red, 'Yahapur (₹)', 'Wahapur (₹)', t);
        foot('Scale: 1 Unit = ₹10 | Side-by-Side Comparison!', PAL.gold); break;
      }
      case 'rocket_clustered_bar_5_11': {
        const y0 = T('Worldwide Rocket Launches 2023 (p. 116-118)', PAL.amb);
        const bx = BX(y0, 38);
        horizBar3D(ctx, bx.x + 8, bx.y + 14, bx.w - 16, 330,
          ['SpaceX (USA)', 'CASC (China)', 'Other', 'Roscosmos', 'Rocket Lab', 'ULA / ISRO', 'Galactic / Exp', 'Arianespace'],
          [96, 45, 25, 19, 9, 7, 7, 3], 105,
          i => [PAL.sky, PAL.red, PAL.gr, PAL.cyan, PAL.em, PAL.gold, PAL.or, PAL.pink][i], t);
        foot('2023 Total ≈ 224 (200-400) | SpaceX Grew Every Year!', PAL.gold); break;
      }
      case 'daylight_clustered_bar_5_12': {
        const y0 = T('Average Daily Sunshine Hours: City 1 vs City 2 (p. 119)', PAL.or);
        const bx = BX(y0, 38);
        doubleBar3D(ctx, bx.x + 12, bx.y + 14, bx.w - 24, 340,
          ['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'],
          [6.8,9.2,12,14.7,17.3,18.8,17.9,15,13.1,10,7.4,6],
          [14.8,13.7,12.3,10.9,9.8,9.2,9.5,10.3,12.3,13.2,14.5,15.1],
          20, [0, 5, 10, 15, 20], PAL.or, PAL.sky, 'Helsinki (North)', 'Wellington (South)', t);
        foot('Opposite Hemispheres = Inverted Seasonal Daylight!', PAL.gold); break;
      }
      case 'cricket_overs_bar_5_13': {
        const y0 = T('20-Over Match: Key Overs (Scale 1 unit = 5 Runs, p. 122)', PAL.em);
        const bx = BX(y0, 38);
        doubleBar3D(ctx, bx.x + 12, bx.y + 14, bx.w - 24, 335,
          ['Ov 1', 'Ov 4', 'Ov 12', 'Ov 13', 'Ov 18', 'Ov 19', 'Ov 20'],
          [1, 7, 15, 6, 13, 18, 7],
          [10, 2, 5, 16, 17, 0, 0],
          20, [0, 5, 10, 15, 20], PAL.sky, PAL.red, 'Blue Team (~158)', 'Red Team (~168)', t);
        foot('Blue Ov 12 = 15 | Red Least = Ov 4 (2) | Red Won!', PAL.gold); break;
      }
      case 'animal_speeds_bar_5_14': {
        const y0 = T('Animal Speeds Infographic (Scale 1 unit = 16 kph, p. 123)', PAL.cyan);
        const bx = BX(y0, 38);
        horizBar3D(ctx, bx.x + 8, bx.y + 14, bx.w - 16, 330,
          ['Peregrine Falcon', 'Spine-tailed Swift', 'Sailfish (Water)', 'Cheetah (Land)', 'Free-tailed Bat', 'Ostrich / Dragonfly', 'Human (Land)', 'Gentoo Penguin', 'Humpback Whale', 'Tiger Beetle'],
          [322, 170, 109, 103, 96, 64, 37, 35, 26, 8], 340,
          i => i < 2 || i === 4 ? PAL.sky : (i === 2 || i === 7 || i === 8 ? PAL.cyan : PAL.or), t);
        foot('322 ≈ 2x170 | Sailfish (109) ≈ 4x Whale (26)!', PAL.gold); break;
      }
      case 'superpower_double_bar_5_15': {
        const y0 = T('p. 124 Q2: Superpower Survey (Grade 5 vs Grade 9)', PAL.pur);
        const bx = BX(y0, 38);
        doubleBar3D(ctx, bx.x + 12, bx.y + 14, bx.w - 24, 335,
          ['Aquatic (w)', 'Aerial (a)', 'Spaceborne (s)', 'None (n)'],
          [6, 12, 2, 5], [5, 7, 10, 3],
          14, [0, 2, 4, 6, 8, 10, 12, 14], PAL.sky, PAL.pink, 'Grade 5 (25)', 'Grade 9 (25)', t);
        foot('Scale: 1 Unit = 2 Students | G5 Aerial (12) vs G9 Space (10)!', PAL.gold); break;
      }
      case 'jodhpur_temp_bar_5_16': {
        const y0 = T('p. 124 Q3: Jodhpur Temperature (Scale 1 unit = 4°C)', PAL.or);
        const bx = BX(y0, 38);
        doubleBar3D(ctx, bx.x + 12, bx.y + 14, bx.w - 24, 335,
          ['12am', '3am', '6am', '9am', '12pm', '3pm', '6pm', '9pm'],
          [20, 18, 16, 20, 26, 34, 30, 24],
          [37, 34, 30, 33, 37, 43, 42, 39],
          48, [0, 8, 16, 24, 32, 40, 48], PAL.cyan, PAL.or, 'Day 1 (Winter)', 'Day 2 (Summer)', t);
        foot('Coolest at 6 am, Hottest at 3 pm | Jan/Feb vs May/Jun!', PAL.gold); break;
      }
      case 'ev_clustered_bar_5_17': {
        const y0 = T('pp. 124-125 Q4: EVs Registered (Scale 1 unit = 25,000)', PAL.em);
        const bx = BX(y0, 38);
        doubleBar3D(ctx, bx.x + 12, bx.y + 14, bx.w - 24, 335,
          ['UK', 'WB', 'AP', 'OD', 'AS', 'GJ', 'DL'],
          [16, 11, 30, 28, 40, 69, 62],
          [20, 43, 55, 62, 64, 78, 81],
          100, [0, 25, 50, 75, 100], PAL.sky, PAL.gold, '2022 (k)', '2024 (k)', t);
        foot('WB ~4x Growth | Gujarat 2023 = 89k | UK Still +Thousands!', PAL.gold); break;
      }
      case 'schools_dotplot_5_18': {
        const y0 = T('School A vs School B Heights (Grades 6-8, p. 126)', PAL.sky);
        const bx = BX(y0, 38);
        table3D(ctx, bx.x + 14, bx.y + 16, [110, 145, 145], 44,
          ['Grade (B/G)', 'School A Mean', 'School B Mean'],
          [['Grade 6 (B / G)', '134.8 / 137.8 cm', '149.8 / 150.2 cm'],
           ['Grade 7 (B / G)', '141.8 / 141.8 cm', '156.1 / 155.4 cm'],
           ['Grade 8 (B / G)', '149.4 / 147.8 cm', '156.1 / 156.8 cm']], PAL.sky, 11);
        doubleBar3D(ctx, bx.x + 18, bx.y + 215, bx.w - 36, 155,
          ['Gr 6 B', 'Gr 6 G', 'Gr 7 B', 'Gr 7 G', 'Gr 8 B', 'Gr 8 G'],
          [134.8, 137.8, 141.8, 141.8, 149.4, 147.8],
          [149.8, 150.2, 156.1, 155.4, 156.1, 156.8],
          170, [0, 50, 100, 150], PAL.or, PAL.cyan, 'School A', 'School B', t);
        foot('School B is ~12-15 cm taller in EVERY grade!', PAL.gold); break;
      }
      case 'india_heights_table_5_19': {
        const y0 = T('India Average Heights 1989 vs 2019 (p. 127)', PAL.gold);
        const bx = BX(y0, 38);
        table3D(ctx, bx.x + 10, bx.y + 12, [64, 90, 90, 90, 90], 34,
          ['Age', '1989 B/G', '1999 B/G', '2009 B/G', '2019 B/G'],
          [['5 yrs', '101.3 / 100', '102.4 / 101.7', '105.1 / 104', '107.1 / 107.2'],
           ['10 yrs', '127.5 / 127.3', '128.3 / 127.8', '129.4 / 129.9', '132.6 / 132.8'],
           ['11 yrs', '132.2 / 133.4', '132.8 / 133.6', '133.7 / 135.7', '137.0 / 138.6'],
           ['12 yrs', '137.7 / 139.0', '138.0 / 139.1', '138.9 / 141.1', '142.2 / 143.8'],
           ['13 yrs', '144.2 / 143.2', '144.3 / 143.1', '145.2 / 145.1', '148.4 / 147.7'],
           ['15 yrs', '155.4 / 148.5', '155.2 / 148.4', '156.3 / 150.1', '159.0 / 152.4'],
           ['19 yrs', '163.5 / 151.9', '164.2 / 152.4', '165.1 / 153.0', '166.5 / 155.2']], PAL.gold, 10);
        foot('Girls > Boys at Ages 10-12! Boys Peak Growth: 12->13 (+6.2 cm)!', PAL.em); break;
      }
      case 'pockets_dotplot_5_20': {
        const y0 = T('p. 129 Q1 Pockets & Q2 Player A, B, C', PAL.pink);
        const bx = BX(y0, 38);
        dotPlot3D(ctx, bx.x + 12, bx.y + 8, bx.w - 24, 125, 0, 7, 1, {3:2, 4:4, 5:4, 6:1}, PAL.sky, 'Boys Pockets (Range=3, Mean=4.36)', 4.36, 4, t);
        dotPlot3D(ctx, bx.x + 12, bx.y + 140, bx.w - 24, 125, 0, 7, 1, {1:1, 2:1, 3:2, 4:4, 5:1, 6:1}, PAL.pink, 'Girls Pockets (Range=5, Mean=3.6)', 3.6, 4, t);
        table3D(ctx, bx.x + 16, bx.y + 275, [100, 150, 85, 95], 30,
          ['Player', 'Game 1-4', 'Divisor', 'Mean'],
          [['A', '14, 16, 10, 10', '÷ 4', '12.50'],
           ['B', '0, 8, 6, 4', '÷ 4', '4.50'],
           ['C', '8, 11, —, 13', '÷ 3', '10.67']], PAL.em, 10);
        foot('Q1: None of (a)-(d) True | Q2: Player A Best (12.5)!', PAL.gold); break;
      }
      case 'colony_sports_bar_5_21': {
        const y0 = T('p. 130 Q4: Colony Sports Survey (1 unit = 200)', PAL.cyan);
        const bx = BX(y0, 38);
        doubleBar3D(ctx, bx.x + 12, bx.y + 14, bx.w - 24, 335,
          ['Cricket', 'Basketball', 'Swimming', 'Hockey', 'Athletics'],
          [1240, 470, 510, 430, 250], [620, 320, 320, 250, 105],
          1400, [0, 200, 400, 600, 800, 1000, 1200, 1400], PAL.sky, PAL.em, 'Watching', 'Participating', t);
        foot('Q3: GK Group 2 (75.67, Med 79) > G1 | Q4: Cricket #1!', PAL.gold); break;
      }
      case 'skyscrapers_bar_5_22': {
        const y0 = T('p. 131 Q8: Cities With Most Skyscrapers (>150m)', PAL.gold);
        const bx = BX(y0, 38);
        horizBar3D(ctx, bx.x + 8, bx.y + 14, bx.w - 16, 330,
          ['Hong Kong', 'Shenzhen', 'New York (Est)', 'Dubai', 'Tokyo (Est)', 'Kuala Lumpur', 'Mumbai', 'Melbourne', 'Moscow', 'London (Est)'],
          [553, 367, 295, 251, 172, 154, 86, 69, 46, 38], 580,
          i => i === 6 ? PAL.em : (i === 2 || i === 4 || i === 9 ? PAL.sky : PAL.gold), t);
        foot('Q8(b)(iii) INVALID: Count (>150m) ≠ Tallest Building!', PAL.red); break;
      }
      case 'sudoku_dotplot_5_23': {
        const y0 = T('p. 132 Q10: Aditi Sudoku Times (Week 1 vs Week 2)', PAL.pur);
        const bx = BX(y0, 38);
        dotPlot3D(ctx, bx.x + 12, bx.y + 12, bx.w - 24, 160, 200, 420, 20, {310:1,320:1,330:1,340:1,360:1,370:1,400:2,410:1}, PAL.or, 'Week 1 Times (Seconds)', 360, 360, t);
        dotPlot3D(ctx, bx.x + 12, bx.y + 190, bx.w - 24, 160, 200, 420, 20, {220:1,230:1,240:1,270:1,280:1,290:1,320:1,380:1}, PAL.em, 'Week 2 Times (Seconds) — Shifted Left!', 278.8, 275, t);
        foot('Practice Worked! Mean Improved by 81.25 Seconds!', PAL.gold); break;
      }
      case 'pyq_term_double_bar_5_24': {
        const y0 = T('PYQ 3: Term I vs Term II Marks (Double Bar Graph)', PAL.sky);
        const bx = BX(y0, 38);
        doubleBar3D(ctx, bx.x + 12, bx.y + 14, bx.w - 24, 335,
          ['English', 'Hindi', 'Maths', 'Science', 'S. Science'],
          [67, 72, 88, 81, 73], [70, 65, 95, 85, 75],
          100, [0, 20, 40, 60, 80, 100], PAL.sky, PAL.em, 'Term I', 'Term II (Mean=78)', t);
        foot('PYQ 1: x=26 | PYQ 2: Excluded=26 | PYQ 3: Maths +7, Hindi -7!', PAL.gold); break;
      }
      case 'summary_mindmap_5_25': {
        const y0 = T('Chapter 5 Mastery Map: Connecting the Dots...', PAL.gold);
        const bx = BX(y0, 38);
        table3D(ctx, bx.x + 12, bx.y + 18, [145, 290], 54,
          ['Concept', 'Exam Formula / Key Rule'],
          [['Stat Question', 'Needs data collection + expects variability'],
           ['Arithmetic Mean', 'Sum ÷ Count (0 counts; "—" excluded)'],
           ['Median', 'Sort first! Middle (odd) / Avg of 2 mid (even)'],
           ['Outliers', 'Pull Mean; Median resists extreme values'],
           ['Plots & Bars', 'Dot plots (spread); Clustered bars (scale!)']], PAL.gold, 11);
        foot('Every Data Story Starts With Asking the Right Question!', PAL.em); break;
      }
      case 'puzzle_lock_415_5_26': {
        const y0 = T("p. 135 Puzzle Time! 3-Digit Lock Code Cracked", PAL.em);
        const bx = BX(y0, 38);
        const digits = ['4', '1', '5'];
        const cols = [PAL.sky, PAL.gold, PAL.em];
        const bw = 74, gap = 22, sx = bx.x + (bx.w - (bw * 3 + gap * 2)) / 2;
        digits.forEach((dg, i) => {
          box3D(ctx, sx + i * (bw + gap), bx.y + 24, bw, 86, cols[i], 1, 10);
          txt(ctx, dg, sx + i * (bw + gap) + bw / 2, bx.y + 67, PAL.wh, 38);
        });
        table3D(ctx, bx.x + 14, bx.y + 138, [105, 325], 34,
          ['Hint', 'Logical Deduction'],
          [['0 3 6', 'Nothing correct -> Eliminate 0, 3, 6'],
           ['0 6 4', '4 is correct & wrongly placed -> 1st or 2nd'],
           ['2 6 5 & 2 7 1', '2 cannot be 1st -> 2 out -> 5 is 3rd!'],
           ['5 4 2', '5 (3rd) & 4 (not 2nd/3rd -> 1st!)'],
           ['2 7 1', '2 out, 7 not 2nd -> 1 is 2nd -> Code = 415!']], PAL.em, 10);
        foot('Click! Lock Opened With Code 4 - 1 - 5!', PAL.gold); break;
      }
      default: { const y0 = T('Connecting the Dots...', PAL.sky); box3D(ctx, rx + 80, y0 + 40, rw - 160, rh - 140, PAL.sky, 1, 12); break; }
    }
  }
"""
