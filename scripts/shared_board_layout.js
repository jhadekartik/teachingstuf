// Locked Shared Half-Screen Blackboard Layout Engine (Unit 3 Proven + Hard Clipping)
// Usage: Include inside generated story.js; provide `renderDiagram(ctx, s, rx, ry, rw, rh, t, hookEnd)`

const BOARD_LAYOUT = (function () {
  const W = 1280, H = 720;
  const MODE_COLORS = {
    CONCEPT:  { bg: 'rgba(16, 185, 129, 0.16)', fg: '#10b981' },
    EXAMPLE:  { bg: 'rgba(56, 189, 248, 0.16)', fg: '#38bdf8' },
    EXERCISE: { bg: 'rgba(245, 158, 11, 0.16)', fg: '#f59e0b' },
    ACTIVITY: { bg: 'rgba(168, 85, 247, 0.16)', fg: '#a855f7' },
    SUMMARY:  { bg: 'rgba(251, 191, 36, 0.16)', fg: '#fbbf24' }
  };

  function clamp(v, a, b) { return Math.max(a, Math.min(b, v)); }
  function lerp(a, b, t) { return a + (b - a) * t; }
  function easeOut(t) { return 1 - Math.pow(1 - clamp(t, 0, 1), 3); }

  function rRect(ctx, x, y, w, h, r) {
    ctx.beginPath();
    ctx.moveTo(x + r, y);
    ctx.arcTo(x + w, y, x + w, y + h, r);
    ctx.arcTo(x + w, y + h, x, y + h, r);
    ctx.arcTo(x, y + h, x, y, r);
    ctx.arcTo(x, y, x + w, y, r);
    ctx.closePath();
  }

  // Stacked vertical textbook fraction helpers (e.g., 1/4 or 180°/3 -> numerator over horizontal bar over denominator)
  const FRAC_RE = /(^|[^a-zA-Z0-9_/])(\d+°?|[a-zA-Z])\/(\d+|[a-zA-Z])(?=$|[^a-zA-Z0-9_/])/g;

  function hasFrac(str) {
    FRAC_RE.lastIndex = 0;
    return FRAC_RE.test(String(str || ''));
  }

  function tokenizeFracs(str) {
    const out = []; let last = 0; FRAC_RE.lastIndex = 0; let m;
    while ((m = FRAC_RE.exec(str)) !== null) {
      const pre = m[1] || '', start = m.index + pre.length;
      if (start > last) out.push({ t: 'txt', s: str.slice(last, start) });
      out.push({ t: 'frac', n: m[2], d: m[3], raw: m[2] + '/' + m[3] });
      last = start + m[2].length + 1 + m[3].length;
    }
    if (last < str.length) out.push({ t: 'txt', s: str.slice(last) });
    return out;
  }

  function drawLineWithFracs(ctx, lineStr, x0, ly, sz, col, maxChars) {
    const sub = maxChars >= lineStr.length ? lineStr : lineStr.slice(0, maxChars);
    if (!hasFrac(sub)) {
      ctx.font = `${sz}px Kalam, cursive, sans-serif`;
      ctx.fillStyle = col; ctx.textAlign = 'left'; ctx.textBaseline = 'top';
      ctx.fillText(sub, x0, ly);
      return x0 + ctx.measureText(sub).width;
    }
    const toks = tokenizeFracs(sub);
    const fsz = Math.max(10, Math.round(sz * 0.72));
    const midY = ly + sz * 0.62;
    let cx = x0;
    for (const tk of toks) {
      if (tk.t === 'txt') {
        ctx.font = `${sz}px Kalam, cursive, sans-serif`;
        ctx.fillStyle = col; ctx.textAlign = 'left'; ctx.textBaseline = 'middle';
        ctx.fillText(tk.s, cx, midY);
        cx += ctx.measureText(tk.s).width;
      } else {
        ctx.font = `bold ${fsz}px Kalam, cursive, sans-serif`;
        const nw = ctx.measureText(tk.n).width, dw = ctx.measureText(tk.d).width;
        const bw = Math.max(nw, dw) + 6;
        const fx = cx + bw / 2 + 1;
        ctx.fillStyle = col; ctx.textAlign = 'center'; ctx.textBaseline = 'bottom';
        ctx.fillText(tk.n, fx, midY - 1.5);
        ctx.save(); ctx.strokeStyle = col; ctx.lineWidth = 1.6; ctx.lineCap = 'round';
        ctx.beginPath(); ctx.moveTo(fx - bw / 2, midY); ctx.lineTo(fx + bw / 2, midY); ctx.stroke(); ctx.restore();
        ctx.textBaseline = 'top';
        ctx.fillText(tk.d, fx, midY + 1.5);
        cx += bw + 3;
      }
    }
    return cx;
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

  // Wrapped, panel-safe diagram header helper (never crosses x = 724)
  function drawDiagramTitle(ctx, title, rx, ry, rw, color) {
    ctx.save();
    ctx.font = 'bold 14px Inter, sans-serif';
    ctx.fillStyle = color || '#38bdf8';
    ctx.textAlign = 'center';
    ctx.textBaseline = 'top';
    const lines = wrapLines(ctx, title, rw - 24);
    let y = ry + 8;
    for (const ln of lines) {
      ctx.fillText(ln, rx + rw / 2, y);
      y += 18;
    }
    ctx.restore();
    return y; // returns next safe Y below title
  }

  function renderSlide(ctx, s, t, headerText, renderDiagramFn) {
    ctx.save();
    ctx.fillStyle = '#000000';
    ctx.fillRect(0, 0, W, H);

    // Subtle centered horizontal watermark
    ctx.save();
    ctx.font = 'bold 54px Inter, system-ui, sans-serif';
    ctx.fillStyle = 'rgba(255, 255, 255, 0.04)';
    ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
    ctx.fillText('jhadekartik', W / 2, H / 2);
    ctx.restore();

    // Top bar (y = 0..46)
    ctx.fillStyle = 'rgba(255, 255, 255, 0.03)';
    ctx.fillRect(0, 0, W, 46);
    ctx.strokeStyle = 'rgba(148, 163, 184, 0.18)'; ctx.lineWidth = 1;
    ctx.beginPath(); ctx.moveTo(0, 46); ctx.lineTo(W, 46); ctx.stroke();

    ctx.font = 'bold 12px Inter, system-ui, sans-serif';
    ctx.fillStyle = '#94a3b8'; ctx.textAlign = 'left'; ctx.textBaseline = 'middle';
    ctx.fillText(headerText || '', 26, 23);

    const mc = MODE_COLORS[s.mode] || MODE_COLORS.CONCEPT;
    ctx.font = 'bold 11.5px Inter, system-ui, sans-serif';
    const modeW = ctx.measureText(s.mode || 'CONCEPT').width + 20, pillX = W - 24 - modeW;
    ctx.fillStyle = mc.bg; rRect(ctx, pillX, 11, modeW, 24, 12); ctx.fill();
    ctx.fillStyle = mc.fg; ctx.textAlign = 'center'; ctx.fillText(s.mode || 'CONCEPT', pillX + modeW / 2, 23.5);
    if (s.badge) {
      ctx.font = 'bold 11.5px Inter, system-ui, sans-serif'; ctx.fillStyle = '#cbd5e1'; ctx.textAlign = 'right';
      ctx.fillText(s.badge, pillX - 14, 23.5);
    }

    // Full-screen-to-side diagram transition + hard clip guard
    const hookEnd = s.hookEnd || 0, hasHook = hookEnd > 0.05;
    let sideFrac = 1.0;
    if (hasHook) sideFrac = easeOut(clamp((t - (hookEnd - 0.15)) / 0.65, 0, 1));

    const rx = lerp(90, 742, sideFrac), ry = 62, rw = lerp(1100, 514, sideFrac), rh = lerp(622, 636, sideFrac);
    if (typeof renderDiagramFn === 'function') {
      ctx.save();
      ctx.beginPath();
      ctx.rect(rx - 4, ry - 4, rw + 8, rh + 8);
      ctx.clip();
      renderDiagramFn(ctx, s, rx, ry, rw, rh, t, hookEnd);
      ctx.restore();
    }

    // Left handwriting panel (x = 28..706) with hard clip guard + auto-shrink
    const leftAlpha = hasHook ? clamp((sideFrac - 0.30) / 0.70, 0, 1) : 1.0;
    if (leftAlpha > 0.02) {
      ctx.save();
      ctx.globalAlpha = leftAlpha;
      ctx.strokeStyle = 'rgba(148, 163, 184, 0.28)'; ctx.lineWidth = 1.4; ctx.setLineDash([6, 6]);
      ctx.beginPath(); ctx.moveTo(724, 58); ctx.lineTo(724, H - 14); ctx.stroke(); ctx.setLineDash([]);

      ctx.beginPath();
      ctx.rect(0, 48, 718, H - 48);
      ctx.clip();

      const leftX = 28, leftMaxW = 678;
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
      for (const sz of [20, 19, 18, 17, 16, 15, 14]) {
        for (const gap of (sz <= 16 ? [9, 6] : [11])) {
          const baseLh = sz + 5, tmp = []; let yy = yCur;
          for (const r of rows) {
            ctx.font = 'bold 11px Inter, system-ui, sans-serif';
            const tagW = Math.max(78, Math.ceil(ctx.measureText(r.tag).width + 14));
            ctx.font = `${sz}px Kalam, cursive, sans-serif`;
            const lines = wrapLines(ctx, r.txt, leftMaxW - tagW - 8);
            const lineYs = []; let rH = 0;
            for (const ln of lines) {
              const stepH = hasFrac(ln) ? baseLh + 11 : baseLh;
              lineYs.push({ y: yy + rH, h: stepH });
              rH += stepH;
            }
            tmp.push({ tagW, lines, lineYs, y: yy, h: Math.max(baseLh, rH) });
            yy += Math.max(baseLh, rH) + gap;
          }
          chosenSZ = sz; chosenGap = gap; layout = tmp;
          if (yy - gap <= 702) break;
        }
        const last = layout[layout.length - 1];
        if ((last ? last.y + last.h : yCur) <= 702) break;
      }

      for (let i = 0; i < rows.length; i++) {
        const r = rows[i], lo = layout[i];
        if (!lo) continue;
        const rDur = Math.max(0.45, (r.t1 - r.t0) * 0.92);
        const p = clamp((t - r.t0) / rDur, 0, 1);
        if (p <= 0.005) continue;

        let tagCol = '#38bdf8', txtCol = '#f8fafc';
        if (r.type === 'formula') { tagCol = '#fbbf24'; txtCol = '#fde047'; }
        else if (r.type === 'ans' || r.type === 'answer') { tagCol = '#34d399'; txtCol = '#4ade80'; }
        else if (r.type === 'warn') { tagCol = '#fb7185'; txtCol = '#fda4af'; }

        ctx.save(); ctx.globalAlpha = leftAlpha * clamp(p * 5, 0, 1);
        ctx.font = 'bold 11px Inter, system-ui, sans-serif'; ctx.fillStyle = tagCol; ctx.textAlign = 'left'; ctx.textBaseline = 'top';
        ctx.fillText(r.tag, leftX, lo.y + 4);

        const totalChars = lo.lines.reduce((acc, s0) => acc + s0.length, 0);
        const targetChars = Math.max(1, Math.round(totalChars * p));
        let drawn = 0, penX = leftX + lo.tagW + 8, penY = lo.y + chosenSZ * 0.55;

        for (let li = 0; li < lo.lines.length; li++) {
          const lineStr = lo.lines[li], ly = lo.lineYs[li].y, rem = targetChars - drawn;
          if (rem <= 0) break;
          penX = drawLineWithFracs(ctx, lineStr, leftX + lo.tagW + 8, ly, chosenSZ, txtCol, rem);
          penY = ly + lo.lineYs[li].h * 0.5;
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

    // Bottom-right watermark
    ctx.save();
    ctx.font = 'bold 13px Inter, system-ui, sans-serif';
    ctx.fillStyle = 'rgba(255, 255, 255, 0.20)';
    ctx.textAlign = 'right'; ctx.textBaseline = 'bottom';
    ctx.fillText('jhadekartik', W - 14, H - 8);
    ctx.restore();
    ctx.restore();
  }

  return { wrapLines, drawDiagramTitle, renderSlide, rRect, clamp, lerp, easeOut };
})();
