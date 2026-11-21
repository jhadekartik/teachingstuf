"""Chalkboard & Real Graph Paper Engine for Class 9 Maths Ch 13: Two Variables, One Line (1920x1080)."""
import json


def make_story_js(pages, dur, header_text):
    pages_json = json.dumps(pages, ensure_ascii=False)
    header_json = json.dumps(header_text, ensure_ascii=False)
    return f"""(function() {{
  const PAGES = {pages_json};
  const TOTAL_DUR = {dur:.3f};
  const HEADER_TEXT = {header_json};

  const MOODS = {{
    concept:  {{ label: "CONCEPT",  color: "#10b981", bg: "rgba(16,185,129,0.16)" }},
    example:  {{ label: "EXAMPLE",  color: "#38bdf8", bg: "rgba(56,189,248,0.16)" }},
    exercise: {{ label: "EXERCISE", color: "#f59e0b", bg: "rgba(245,158,11,0.16)" }},
    activity: {{ label: "ACTIVITY", color: "#a855f7", bg: "rgba(168,85,247,0.16)" }},
    summary:  {{ label: "SUMMARY",  color: "#fbbf24", bg: "rgba(251,191,36,0.16)" }}
  }};

  function clamp(v, a, b) {{ return Math.max(a, Math.min(b, v)); }}
  function lerp(a, b, t) {{ return a + (b - a) * t; }}
  function easeOut(t) {{ t = clamp(t, 0, 1); return 1 - Math.pow(1 - t, 3); }}

  function wrapLines(ctx, text, maxW, font) {{
    ctx.save();
    ctx.font = font;
    const words = (text || "").split(/\\s+/).filter(Boolean);
    const lines = [];
    let cur = "";
    for (const w of words) {{
      const test = cur ? cur + " " + w : w;
      if (ctx.measureText(test).width <= maxW) cur = test;
      else {{
        if (cur) lines.push(cur);
        cur = w;
      }}
    }}
    if (cur) lines.push(cur);
    ctx.restore();
    return lines;
  }}

  function drawClippedHandwriting(ctx, text, x, y, font, color, prog) {{
    if (prog <= 0.005) return {{ endX: x, endY: y }};
    ctx.save();
    ctx.font = font;
    const fullW = ctx.measureText(text).width;
    const visW = fullW * clamp(prog, 0, 1);
    ctx.beginPath();
    ctx.rect(x - 4, y - 34, visW + 6, 48);
    ctx.clip();
    ctx.fillStyle = color;
    ctx.textBaseline = "alphabetic";
    ctx.fillText(text, x, y);
    ctx.restore();
    return {{ endX: x + visW, endY: y - 4 }};
  }}

  function drawLineSeg(ctx, x1, y1, x2, y2, prog, color, lw, dash) {{
    const p = clamp(prog, 0, 1);
    if (p <= 0) return;
    ctx.save();
    ctx.strokeStyle = color || "#e2e8f0";
    ctx.lineWidth = lw || 2.2;
    ctx.lineCap = "round";
    if (dash) ctx.setLineDash(dash);
    ctx.beginPath();
    ctx.moveTo(x1, y1);
    ctx.lineTo(lerp(x1, x2, p), lerp(y1, y2, p));
    ctx.stroke();
    ctx.restore();
  }}

  function drawLabel(ctx, text, x, y, color, size, align) {{
    ctx.save();
    ctx.font = "700 " + (size || 14) + "px Inter, sans-serif";
    ctx.fillStyle = color || "#f8fafc";
    ctx.textAlign = align || "center";
    ctx.textBaseline = "middle";
    ctx.fillText(text, x, y);
    ctx.restore();
  }}

  function drawDot(ctx, x, y, color, r) {{
    ctx.save();
    ctx.fillStyle = color || "#fbbf24";
    ctx.beginPath();
    ctx.arc(x, y, r || 4.5, 0, Math.PI * 2);
    ctx.fill();
    ctx.restore();
  }}

  function drawTargetBox(ctx, px, py, label, color, elapsed) {{
    const pulse = 7 + 2.5 * Math.sin(elapsed * 5);
    ctx.save();
    ctx.strokeStyle = color || "#fbbf24";
    ctx.lineWidth = 2;
    ctx.beginPath();
    ctx.arc(px, py, pulse, 0, Math.PI * 2);
    ctx.stroke();
    drawDot(ctx, px, py, color || "#fbbf24", 4.2);

    ctx.font = "700 12px Inter, sans-serif";
    const tw = ctx.measureText(label).width + 14;
    const bx = clamp(px + 10, 756, 1244 - tw);
    const by = clamp(py - 26, 196, 620);
    ctx.fillStyle = "rgba(15, 23, 42, 0.94)";
    ctx.fillRect(bx, by, tw, 22);
    ctx.strokeStyle = color || "#fbbf24";
    ctx.lineWidth = 1.2;
    ctx.strokeRect(bx, by, tw, 22);
    ctx.fillStyle = color || "#fbbf24";
    ctx.textAlign = "center";
    ctx.textBaseline = "middle";
    ctx.fillText(label, bx + tw / 2, by + 11);
    ctx.restore();
  }}

  function drawRealisticGraphPaper(ctx, rx, ry, rw, rh, p, elapsed, cfg) {{
    // 1. Outer white frame
    ctx.save();
    ctx.fillStyle = "#041226";
    ctx.fillRect(rx, ry, rw, rh);
    ctx.strokeStyle = "#ffffff";
    ctx.lineWidth = 2.8;
    ctx.strokeRect(rx, ry, rw, rh);

    // 2. Header
    ctx.font = "700 16px 'Cabin Sketch', Inter, sans-serif";
    ctx.fillStyle = "#ffffff";
    ctx.textAlign = "left";
    ctx.textBaseline = "top";
    ctx.fillText("REAL GRAPH PAPER: " + (cfg.title || "LINEAR GRAPH"), rx + 14, ry + 10);

    ctx.font = "400 13px Kalam, cursive";
    ctx.fillStyle = "#94a3b8";
    ctx.fillText(cfg.subtitle || "", rx + 14, ry + 31);

    // 3. Top Coordinate Table Box
    const tx = rx + 14, ty = ry + 54, tw = rw - 28, th = 64;
    ctx.fillStyle = "rgba(56, 189, 248, 0.08)";
    ctx.fillRect(tx, ty, tw, th);
    ctx.strokeStyle = "#38bdf8";
    ctx.lineWidth = 1.5;
    ctx.strokeRect(tx, ty, tw, th);

    ctx.font = "700 13px 'Cabin Sketch', Inter, sans-serif";
    ctx.fillStyle = "#facc15";
    ctx.fillText(cfg.tableTitle || "Coordinate Table:", tx + 10, ty + 6);

    const cols = cfg.tableCols || [];
    if (cols.length > 0) {{
      const colW = (tw - 60) / cols.length;
      ctx.font = "700 12px Inter, sans-serif";
      ctx.fillStyle = "#94a3b8";
      ctx.fillText("x", tx + 14, ty + 27);
      ctx.fillText("y", tx + 14, ty + 45);
      ctx.textAlign = "center";
      cols.forEach((c, idx) => {{
        const cx = tx + 52 + colW * (idx + 0.5);
        ctx.fillStyle = "#f8fafc";
        ctx.fillText(String(c[0]), cx, ty + 27);
        ctx.fillStyle = "#38bdf8";
        ctx.fillText(String(c[1]), cx, ty + 45);
      }});
      ctx.textAlign = "left";
    }}

    // 4. Graph Paper Grid
    const gx = rx + 14, gy = ry + 128, gw = rw - 28, gh = rh - 180;
    ctx.fillStyle = "#041226";
    ctx.fillRect(gx, gy, gw, gh);

    // Minor 10px grid
    ctx.strokeStyle = "rgba(14, 165, 233, 0.14)";
    ctx.lineWidth = 0.8;
    ctx.beginPath();
    for (let x = gx; x <= gx + gw; x += 10) {{ ctx.moveTo(x, gy); ctx.lineTo(x, gy + gh); }}
    for (let y = gy; y <= gy + gh; y += 10) {{ ctx.moveTo(gx, y); ctx.lineTo(gx + gw, y); }}
    ctx.stroke();

    // Major 30px grid
    ctx.strokeStyle = "rgba(14, 165, 233, 0.40)";
    ctx.lineWidth = 1.4;
    ctx.beginPath();
    for (let x = gx; x <= gx + gw; x += 30) {{ ctx.moveTo(x, gy); ctx.lineTo(x, gy + gh); }}
    for (let y = gy; y <= gy + gh; y += 30) {{ ctx.moveTo(gx, y); ctx.lineTo(gx + gw, y); }}
    ctx.stroke();

    ctx.strokeStyle = "#38bdf8";
    ctx.lineWidth = 2.4;
    ctx.strokeRect(gx, gy, gw, gh);

    const xr = cfg.xRange || [-5, 7];
    const yr = cfg.yRange || [-4, 8];
    const scaleX = gw / (xr[1] - xr[0]);
    const scaleY = gh / (yr[1] - yr[0]);
    const originX = gx - xr[0] * scaleX;
    const originY = gy + yr[1] * scaleY;
    const toPx = (x, y) => [originX + x * scaleX, originY - y * scaleY];

    // Axes (clipped)
    ctx.save();
    ctx.beginPath();
    ctx.rect(gx + 2, gy + 2, gw - 4, gh - 4);
    ctx.clip();

    ctx.strokeStyle = "#ffffff";
    ctx.lineWidth = 2.2;
    ctx.beginPath();
    ctx.moveTo(gx, originY); ctx.lineTo(gx + gw, originY);
    ctx.moveTo(originX, gy); ctx.lineTo(originX, gy + gh);
    ctx.stroke();

    ctx.font = "600 10px Inter, sans-serif";
    ctx.fillStyle = "#94a3b8";
    ctx.textAlign = "center";
    ctx.textBaseline = "top";
    const stepX = Math.max(1, Math.ceil((xr[1] - xr[0]) / 10));
    for (let v = Math.ceil(xr[0]); v <= Math.floor(xr[1]); v += stepX) {{
      if (v === 0) continue;
      const px = originX + v * scaleX;
      ctx.fillText(String(v), px, clamp(originY + 4, gy + 4, gy + gh - 14));
    }}
    ctx.textAlign = "right";
    ctx.textBaseline = "middle";
    const stepY = Math.max(1, Math.ceil((yr[1] - yr[0]) / 10));
    for (let v = Math.ceil(yr[0]); v <= Math.floor(yr[1]); v += stepY) {{
      if (v === 0) continue;
      const py = originY - v * scaleY;
      ctx.fillText(String(v), clamp(originX - 5, gx + 22, gx + gw - 4), py);
    }}

    // Lines
    const lines = cfg.lines || [];
    lines.forEach((ln, idx) => {{
      const lp = clamp((p - idx * 0.2) * 1.6, 0, 1);
      let x1, y1, x2, y2;
      if (ln.vertX != null) {{
        x1 = x2 = ln.vertX; y1 = yr[0]; y2 = yr[1];
      }} else {{
        x1 = xr[0]; y1 = ln.m * x1 + ln.b;
        x2 = xr[1]; y2 = ln.m * x2 + ln.b;
      }}
      const p1 = toPx(x1, y1), p2 = toPx(x2, y2);
      drawLineSeg(ctx, p1[0], p1[1], p2[0], p2[1], lp, ln.color || "#34d399", 2.8);
    }});

    // Points
    const pts = cfg.pts || [];
    pts.forEach((pt, idx) => {{
      if (p < 0.35 + idx * 0.1) return;
      const [px, py] = toPx(pt.x, pt.y);
      drawTargetBox(ctx, px, py, pt.label || ("(" + pt.x + ", " + pt.y + ")"), pt.color || "#fbbf24", elapsed);
    }});
    ctx.restore();

    // 5. Bottom Takeaway Banner
    const by = ry + rh - 42;
    ctx.fillStyle = "rgba(56, 189, 248, 0.14)";
    ctx.fillRect(rx + 14, by, rw - 28, 30);
    ctx.strokeStyle = "#38bdf8";
    ctx.lineWidth = 1.4;
    ctx.strokeRect(rx + 14, by, rw - 28, 30);
    ctx.font = "400 14px Kalam, cursive";
    ctx.fillStyle = "#38bdf8";
    ctx.textAlign = "center";
    ctx.textBaseline = "middle";
    ctx.fillText(cfg.takeaway || "", rx + rw / 2, by + 15);
    ctx.restore();
  }}

  function drawDiagram(ctx, kind, x, y, w, h, p, elapsed, extra) {{
    if (kind === "real_graph" && extra) {{
      drawRealisticGraphPaper(ctx, x, y, w, h, p, elapsed, extra);
      return;
    }}
    const cx = x + w / 2, cy = y + h / 2;

    if (kind === "slope_tri") {{
      drawLabel(ctx, (extra && extra.title) || "Slope = Rise / Run", cx, y + 24, "#fbbf24", 16);
      const A = [cx - 140, cy + 95], B = [cx + 120, cy - 85], P = [B[0], A[1]];
      drawLineSeg(ctx, A[0], A[1], P[0], P[1], p * 1.5, "#38bdf8", 2.6, [6, 4]);
      drawLineSeg(ctx, P[0], P[1], B[0], B[1], clamp((p - 0.2) * 1.6, 0, 1), "#4ade80", 2.6, [6, 4]);
      drawLineSeg(ctx, A[0], A[1], B[0], B[1], clamp((p - 0.35) * 1.6, 0, 1), "#fbbf24", 3.2);
      drawDot(ctx, A[0], A[1], "#f8fafc", 5);
      drawDot(ctx, B[0], B[1], "#f8fafc", 5);
      drawLabel(ctx, (extra && extra.p1) || "A(x1, y1)", A[0] - 10, A[1] + 22, "#cbd5e1", 13);
      drawLabel(ctx, (extra && extra.p2) || "B(x2, y2)", B[0] - 10, B[1] - 20, "#cbd5e1", 13);
      drawLabel(ctx, (extra && extra.run) || "Run = x2 - x1", (A[0] + P[0]) / 2, P[1] + 22, "#38bdf8", 14);
      drawLabel(ctx, (extra && extra.rise) || "Rise = y2 - y1", P[0] + 62, (P[1] + B[1]) / 2, "#4ade80", 14);
      drawLabel(ctx, (extra && extra.footer) || "m = (y2 - y1) / (x2 - x1)", cx, y + h - 24, "#fbbf24", 15);
      return;
    }}

    if (kind === "consistency_cases") {{
      drawLabel(ctx, "3 Cases for a Pair of Linear Equations", cx, y + 22, "#fbbf24", 16);
      const boxes = [
        {{ title: "1. Unique Solution", sub: "a1/a2 != b1/b2", col: "#34d399", type: "int", cy: y + 115 }},
        {{ title: "2. Infinitely Many", sub: "a1/a2 = b1/b2 = c1/c2", col: "#38bdf8", type: "coinc", cy: y + 265 }},
        {{ title: "3. No Solution", sub: "a1/a2 = b1/b2 != c1/c2", col: "#f87171", type: "par", cy: y + 415 }}
      ];
      boxes.forEach((b, idx) => {{
        const sp = clamp((p - idx * 0.2) * 2, 0, 1);
        drawLabel(ctx, b.title + " (" + b.sub + ")", cx, b.cy - 44, b.col, 14);
        if (b.type === "int") {{
          drawLineSeg(ctx, cx - 110, b.cy + 30, cx + 110, b.cy - 25, sp, "#34d399", 2.4);
          drawLineSeg(ctx, cx - 110, b.cy - 25, cx + 110, b.cy + 30, sp, "#fbbf24", 2.4);
          if (sp > 0.6) drawDot(ctx, cx, b.cy + 2.5, "#ffffff", 5);
        }} else if (b.type === "coinc") {{
          drawLineSeg(ctx, cx - 110, b.cy + 20, cx + 110, b.cy - 20, sp, "#38bdf8", 4.5);
          drawLineSeg(ctx, cx - 110, b.cy + 20, cx + 110, b.cy - 20, sp, "#fbbf24", 1.8, [6, 6]);
        }} else {{
          drawLineSeg(ctx, cx - 110, b.cy + 15, cx + 110, b.cy - 25, sp, "#f87171", 2.4);
          drawLineSeg(ctx, cx - 110, b.cy + 40, cx + 110, b.cy, sp, "#fb923c", 2.4);
        }}
      }});
      return;
    }}

    if (kind === "shape_puzzle") {{
      drawLabel(ctx, "Shape Grid Puzzle (p. 106)", cx, y + 26, "#fbbf24", 16);
      const grid = [
        ["T", "R", "T", "R", "28"],
        ["H", "R", "H", "R", "30"],
        ["C", "T", "C", "C", "18"],
        ["C", "R", "C", "C", "20"],
        ["?", "30", "23", "22", ""]
      ];
      const cs = 62, sx = cx - 155, sy = y + 80;
      const cols = {{ T: "#34d399", R: "#fb923c", H: "#f87171", C: "#facc15" }};
      for (let r = 0; r < 5; r++) {{
        for (let c = 0; c < 5; c++) {{
          const ch = grid[r][c];
          if (!ch) continue;
          const x0 = sx + c * cs, y0 = sy + r * cs;
          if (r < 4 && c < 4) {{
            ctx.strokeStyle = "#38bdf8"; ctx.lineWidth = 1.5;
            ctx.strokeRect(x0 + 4, y0 + 4, cs - 8, cs - 8);
            drawLabel(ctx, ch, x0 + cs / 2, y0 + cs / 2, cols[ch], 20);
          }} else {{
            drawLabel(ctx, ch, x0 + cs / 2, y0 + cs / 2, "#fbbf24", 16);
          }}
        }}
      }}
      drawLabel(ctx, "T=5, R=9, H=6, C=4 -> Col 1 = 23", cx, y + h - 30, "#4ade80", 15);
      return;
    }}

    if (kind === "stool_cats") {{
      drawLabel(ctx, "Height of the Stool Puzzle (Ex 13.5 Q9)", cx, y + 26, "#fbbf24", 16);
      drawLabel(ctx, "Left:  Stool + Cat - Kitten? No: S + C = 85 + K", cx, cy - 55, "#38bdf8", 14);
      drawLabel(ctx, "Right: Stool + K = 25 + C", cx, cy - 20, "#4ade80", 14);
      drawLabel(ctx, "Add both equations: 2S + C + K = 110 + C + K", cx, cy + 25, "#fde047", 15);
      drawLabel(ctx, "2S = 110  =>  Stool Height = 55 cm", cx, cy + 68, "#4ade80", 18);
    }}
  }}

  function drawFrame(ctx, t) {{
    const W = ctx.canvas.width, H = ctx.canvas.height;
    ctx.save();
    ctx.fillStyle = "#000000";
    ctx.fillRect(0, 0, W, H);
    ctx.scale(W / 1280, H / 720);

    // Subtle center watermark
    ctx.save();
    ctx.translate(640, 380);
    ctx.rotate(-0.28);
    ctx.font = "700 54px Inter, sans-serif";
    ctx.fillStyle = "rgba(255,255,255,0.04)";
    ctx.textAlign = "center";
    ctx.fillText("jhadekartik", 0, 0);
    ctx.restore();

    let pg = PAGES[PAGES.length - 1];
    for (const p of PAGES) {{
      if (t >= p.t0 && t < p.t1) {{ pg = p; break; }}
    }}
    const elapsed = t - pg.t0;
    const dur = Math.max(0.1, pg.t1 - pg.t0);
    const p = clamp(elapsed / dur, 0, 1);

    // Top bar (y=0..46)
    ctx.fillStyle = "rgba(15,23,42,0.85)";
    ctx.fillRect(0, 0, 1280, 46);
    ctx.fillStyle = "rgba(148,163,184,0.22)";
    ctx.fillRect(0, 45, 1280, 1);

    ctx.font = "700 13px Inter, sans-serif";
    ctx.fillStyle = "#94a3b8";
    ctx.textAlign = "left";
    ctx.textBaseline = "middle";
    ctx.fillText(HEADER_TEXT, 24, 23);

    const mood = MOODS[pg.mood] || MOODS.concept;
    ctx.font = "700 12px Inter, sans-serif";
    const pillW = ctx.measureText(mood.label).width + 24;
    const badgeW = pg.badge ? ctx.measureText(pg.badge).width + 22 : 0;
    const rx = 1256 - pillW - (badgeW ? badgeW + 10 : 0);

    ctx.fillStyle = mood.bg;
    ctx.fillRect(rx, 11, pillW, 24);
    ctx.strokeStyle = mood.color;
    ctx.lineWidth = 1.2;
    ctx.strokeRect(rx, 11, pillW, 24);
    ctx.fillStyle = mood.color;
    ctx.textAlign = "center";
    ctx.fillText(mood.label, rx + pillW / 2, 23);

    if (pg.badge) {{
      const bx = rx + pillW + 10;
      ctx.fillStyle = "rgba(148,163,184,0.12)";
      ctx.fillRect(bx, 11, badgeW, 24);
      ctx.fillStyle = "#cbd5e1";
      ctx.fillText(pg.badge, bx + badgeW / 2, 23);
    }}

    const hasDiag = !!pg.diagram;
    const textMaxW = hasDiag ? 674 : 1216;
    const leftX = 28;

    if (hasDiag) {{
      ctx.save();
      ctx.strokeStyle = "rgba(148,163,184,0.22)";
      ctx.lineWidth = 1.5;
      ctx.setLineDash([6, 6]);
      ctx.beginPath();
      ctx.moveTo(724, 58);
      ctx.lineTo(724, 692);
      ctx.stroke();
      ctx.restore();
    }}

    // Title
    ctx.font = "700 22px Kalam, cursive";
    ctx.fillStyle = "#fbbf24";
    ctx.textAlign = "left";
    ctx.textBaseline = "alphabetic";
    ctx.fillText(pg.title || "", leftX, 82);

    // Question / Prompt statement
    let curY = 108;
    if (pg.question) {{
      const qFont = "400 16px Kalam, cursive";
      const qLines = wrapLines(ctx, pg.question, textMaxW, qFont).slice(0, 4);
      ctx.font = qFont;
      ctx.fillStyle = "#e2e8f0";
      for (const ql of qLines) {{
        ctx.fillText(ql, leftX, curY);
        curY += 22;
      }}
      curY += 8;
    }}

    // Rows (live voice-synced handwriting with safe horizontal wrapping)
    const rows = pg.rows || [];
    const availH = 684 - curY;

    const styleColors = {{
      step: "#f8fafc",
      formula: "#fde047",
      answer: "#4ade80",
      note: "#cbd5e1",
      warn: "#f87171"
    }};
    const labelColors = {{
      step: "#38bdf8",
      formula: "#fbbf24",
      answer: "#34d399",
      note: "#94a3b8",
      warn: "#f87171"
    }};

    function buildWrappedRows(fontSize) {{
      const out = [];
      const bodyFont = "400 " + fontSize + "px Kalam, cursive";
      for (const r of rows) {{
        let labelW = 0;
        if (r.label) {{
          ctx.font = "700 12px Inter, sans-serif";
          labelW = ctx.measureText(r.label.toUpperCase()).width + 12;
        }}
        const lines = wrapLines(ctx, r.text || "", Math.max(120, textMaxW - labelW), bodyFont);
        out.push({{ r: r, labelW: labelW, lines: lines.length ? lines : [""] }});
      }}
      return out;
    }}

    let sz = 19;
    let wrapped = buildWrappedRows(sz);
    let totalVisualLines = wrapped.reduce((acc, item) => acc + item.lines.length, 0);
    while (sz > 14 && totalVisualLines * (sz * 1.44) > availH) {{
      sz -= 1;
      wrapped = buildWrappedRows(sz);
      totalVisualLines = wrapped.reduce((acc, item) => acc + item.lines.length, 0);
    }}
    let lineH = Math.max(19, Math.floor(availH / Math.max(1, totalVisualLines)));
    lineH = Math.min(lineH, sz * 1.55);

    let penPos = null;
    for (const item of wrapped) {{
      const r = item.r;
      const nLines = item.lines.length;
      if (t < r.t0) {{ curY += lineH * nLines; continue; }}
      const rowDur = Math.max(0.45, (r.t1 - r.t0) * 0.92);
      const rp = clamp((t - r.t0) / rowDur, 0, 1);
      const st = r.style || "step";

      if (r.label) {{
        ctx.font = "700 12px Inter, sans-serif";
        ctx.fillStyle = labelColors[st] || "#38bdf8";
        ctx.fillText(r.label.toUpperCase(), leftX, curY);
      }}

      const drawX = leftX + item.labelW;
      const bodyFont = "400 " + sz + "px Kalam, cursive";
      for (let li = 0; li < nLines; li++) {{
        const segStart = li / nLines;
        const segEnd = (li + 1) / nLines;
        const lp = clamp((rp - segStart) / (segEnd - segStart), 0, 1);
        const pos = drawClippedHandwriting(ctx, item.lines[li], drawX, curY, bodyFont, styleColors[st] || "#f8fafc", lp);
        if (lp > 0 && lp < 0.99) penPos = pos;
        curY += lineH;
      }}
    }}

    if (penPos) {{
      ctx.save();
      ctx.fillStyle = "#fbbf24";
      ctx.beginPath();
      ctx.arc(penPos.endX, penPos.endY, 2.2, 0, Math.PI * 2);
      ctx.fill();
      ctx.restore();
    }}

    if (hasDiag) {{
      drawDiagram(ctx, pg.diagram, 742, 66, 514, 614, easeOut(clamp(p * 1.4, 0, 1)), elapsed, pg.extra);
    }}

    // Bottom-right watermark & progress
    ctx.font = "600 13px Inter, sans-serif";
    ctx.fillStyle = "rgba(255,255,255,0.20)";
    ctx.textAlign = "right";
    ctx.fillText("jhadekartik", 1256, 704);

    ctx.fillStyle = "rgba(255,255,255,0.12)";
    ctx.fillRect(0, 716, 1280, 4);
    ctx.fillStyle = mood.color;
    ctx.fillRect(0, 716, 1280 * clamp(t / TOTAL_DUR, 0, 1), 4);

    ctx.restore();
  }}

  function score(k) {{
    for (const pg of PAGES) {{
      if (pg.t0 > 0.2) {{
        k.hiss(pg.t0, {{ color: "pink", dur: 0.22, filter: "bandpass", ff: 750, q: 1.1, gain: 0.03, a: 0.04, hold: 0.08, bus: "fx" }});
      }}
      if (pg.mood === "concept" || pg.mood === "summary") {{
        k.voice(pg.t0 + 0.05, {{ f: "E5", dur: 0.35, gain: 0.025, a: 0.02, hold: 0.08, bus: "fx" }});
      }}
    }}
  }}

  window.EDIT = {{
    D: TOTAL_DUR,
    SPANS: [[0, TOTAL_DUR]],
    draw: drawFrame,
    score: score
  }};
}})();
"""
