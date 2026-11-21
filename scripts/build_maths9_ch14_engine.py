"""Chalkboard Engine for Class 9 Maths Ch 14: Math of Space (Surface Area & Volume).
Features fast, zero-lag custom 3D vector diagrams + live voice-synced handwriting on #000000.
"""
import json


def make_story_js(header_text, pages_json, total_dur):
    pages_str = json.dumps(pages_json, ensure_ascii=False)
    header_str = json.dumps(header_text, ensure_ascii=False)
    return f"""// Class 9 Maths Ch 14: Math of Space (Surface Area & Volume) — 1920x1080
const HEADER_TEXT = {header_str};
const PAGES = {pages_str};
const TOTAL_DUR = {total_dur:.3f};

const MOODS = {{
  concept:  {{ pill: "CONCEPT",  color: "#10b981", bg: "rgba(16,185,129,0.14)" }},
  example:  {{ pill: "EXAMPLE",  color: "#38bdf8", bg: "rgba(56,189,248,0.14)" }},
  exercise: {{ pill: "EXERCISE", color: "#f59e0b", bg: "rgba(245,158,11,0.14)" }},
  activity: {{ pill: "ACTIVITY", color: "#a855f7", bg: "rgba(168,85,247,0.14)" }},
  summary:  {{ pill: "SUMMARY",  color: "#fbbf24", bg: "rgba(251,191,36,0.14)" }},
}};

function easeOut(x) {{
  const c = Math.max(0, Math.min(1, x));
  return 1 - Math.pow(1 - c, 3);
}}

function roundRect(ctx, x, y, w, h, r) {{
  ctx.beginPath();
  ctx.moveTo(x + r, y);
  ctx.arcTo(x + w, y, x + w, y + h, r);
  ctx.arcTo(x + w, y + h, x, y + h, r);
  ctx.arcTo(x, y + h, x, y, r);
  ctx.arcTo(x, y, x + w, y, r);
  ctx.closePath();
}}

function wrapLines(ctx, text, maxW) {{
  const words = String(text || "").split(/\\s+/);
  const lines = [];
  let cur = "";
  for (const w of words) {{
    const test = cur ? cur + " " + w : w;
    if (ctx.measureText(test).width <= maxW) {{
      cur = test;
    }} else {{
      if (cur) lines.push(cur);
      cur = w;
    }}
  }}
  if (cur) lines.push(cur);
  return lines.length ? lines : [""];
}}

function drawWatermark(ctx, W, H) {{
  ctx.save();
  ctx.translate(W * 0.5, H * 0.55);
  ctx.rotate(-0.32);
  ctx.font = "800 54px Inter, sans-serif";
  ctx.fillStyle = "rgba(255,255,255,0.04)";
  ctx.textAlign = "center";
  ctx.textBaseline = "middle";
  ctx.fillText("jhadekartik", 0, 0);
  ctx.restore();

  ctx.save();
  ctx.font = "600 13px Inter, sans-serif";
  ctx.fillStyle = "rgba(255,255,255,0.20)";
  ctx.textAlign = "right";
  ctx.textBaseline = "bottom";
  ctx.fillText("jhadekartik", W - 20, H - 14);
  ctx.restore();
}}

function drawTopBar(ctx, W, pg) {{
  const mood = MOODS[pg.mood] || MOODS.concept;
  ctx.fillStyle = "#070b14";
  ctx.fillRect(0, 0, W, 46);
  ctx.strokeStyle = "rgba(56,189,248,0.28)";
  ctx.lineWidth = 1;
  ctx.beginPath(); ctx.moveTo(0, 46); ctx.lineTo(W, 46); ctx.stroke();

  ctx.font = "700 14px Inter, sans-serif";
  ctx.fillStyle = "#94a3b8";
  ctx.textAlign = "left";
  ctx.textBaseline = "middle";
  ctx.fillText(HEADER_TEXT, 26, 23);

  // Badge on right
  ctx.font = "700 13px Inter, sans-serif";
  const bw = ctx.measureText(pg.badge).width + 24;
  const bx = W - 26 - bw;
  ctx.fillStyle = "rgba(255,255,255,0.06)";
  roundRect(ctx, bx, 10, bw, 26, 6);
  ctx.fill();
  ctx.strokeStyle = "rgba(255,255,255,0.16)";
  ctx.stroke();
  ctx.fillStyle = "#e2e8f0";
  ctx.textAlign = "center";
  ctx.fillText(pg.badge, bx + bw / 2, 23);

  // Mode pill
  ctx.font = "800 12px Inter, sans-serif";
  const pw = ctx.measureText(mood.pill).width + 24;
  const px = bx - 10 - pw;
  ctx.fillStyle = mood.bg;
  roundRect(ctx, px, 10, pw, 26, 6);
  ctx.fill();
  ctx.strokeStyle = mood.color;
  ctx.lineWidth = 1.5;
  roundRect(ctx, px, 10, pw, 26, 6);
  ctx.stroke();
  ctx.fillStyle = mood.color;
  ctx.fillText(mood.pill, px + pw / 2, 23);
  ctx.textAlign = "left";
}}

// ---- Fast 3D Diagram Helpers (animate cleanly in 0.65s, zero lag) ----
function drawCuboid3D(ctx, cx, cy, l, w, h, col, labels, p) {{
  ctx.save();
  ctx.globalAlpha = p;
  const dx = w * 0.45, dy = -w * 0.32;
  const x0 = cx - l / 2 - dx * 0.3, y0 = cy - h / 2 + dy * 0.3;

  // Back dashed edges
  ctx.strokeStyle = "rgba(148,163,184,0.45)";
  ctx.lineWidth = 1.5;
  ctx.setLineDash([5, 5]);
  ctx.beginPath();
  ctx.moveTo(x0 + dx, y0 + h + dy); ctx.lineTo(x0, y0 + h);
  ctx.moveTo(x0 + dx, y0 + h + dy); ctx.lineTo(x0 + dx, y0 + dy);
  ctx.moveTo(x0 + dx, y0 + h + dy); ctx.lineTo(x0 + l + dx, y0 + h + dy);
  ctx.stroke();
  ctx.setLineDash([]);

  // Front face fill
  ctx.fillStyle = "rgba(56,189,248,0.08)";
  ctx.fillRect(x0, y0, l, h);

  // Visible edges
  ctx.strokeStyle = col;
  ctx.lineWidth = 2.4;
  ctx.strokeRect(x0, y0, l, h);
  ctx.beginPath();
  ctx.moveTo(x0, y0); ctx.lineTo(x0 + dx, y0 + dy);
  ctx.lineTo(x0 + l + dx, y0 + dy); ctx.lineTo(x0 + l, y0);
  ctx.moveTo(x0 + l + dx, y0 + dy); ctx.lineTo(x0 + l + dx, y0 + h + dy);
  ctx.lineTo(x0 + l, y0 + h);
  ctx.stroke();

  if (labels) {{
    ctx.font = "700 15px Inter, sans-serif";
    ctx.fillStyle = "#fde047";
    ctx.textAlign = "center";
    if (labels.l) ctx.fillText(labels.l, x0 + l / 2, y0 + h + 22);
    if (labels.h) ctx.fillText(labels.h, x0 - 22, y0 + h / 2);
    if (labels.w) ctx.fillText(labels.w, x0 + l + dx / 2 + 22, y0 + h + dy / 2 + 12);
  }}
  ctx.restore();
}}

function drawCylinder3D(ctx, cx, cy, rx, ry, h, col, labels, p) {{
  ctx.save();
  ctx.globalAlpha = p;
  const topY = cy - h / 2, botY = cy + h / 2;

  // Body fill
  ctx.fillStyle = "rgba(52,211,153,0.08)";
  ctx.beginPath();
  ctx.ellipse(cx, topY, rx, ry, 0, Math.PI, 2 * Math.PI);
  ctx.lineTo(cx + rx, botY);
  ctx.ellipse(cx, botY, rx, ry, 0, 0, Math.PI);
  ctx.closePath();
  ctx.fill();

  // Back arc of bottom ellipse (dashed)
  ctx.strokeStyle = "rgba(148,163,184,0.45)";
  ctx.lineWidth = 1.6;
  ctx.setLineDash([5, 5]);
  ctx.beginPath();
  ctx.ellipse(cx, botY, rx, ry, 0, Math.PI, 2 * Math.PI);
  ctx.stroke();
  ctx.setLineDash([]);

  // Visible cylinder
  ctx.strokeStyle = col;
  ctx.lineWidth = 2.5;
  ctx.beginPath();
  ctx.ellipse(cx, topY, rx, ry, 0, 0, 2 * Math.PI);
  ctx.stroke();
  ctx.beginPath();
  ctx.moveTo(cx - rx, topY); ctx.lineTo(cx - rx, botY);
  ctx.moveTo(cx + rx, topY); ctx.lineTo(cx + rx, botY);
  ctx.stroke();
  ctx.beginPath();
  ctx.ellipse(cx, botY, rx, ry, 0, 0, Math.PI);
  ctx.stroke();

  // Radius & height lines
  ctx.strokeStyle = "#fbbf24";
  ctx.lineWidth = 2;
  ctx.beginPath(); ctx.moveTo(cx, topY); ctx.lineTo(cx + rx, topY); ctx.stroke();
  ctx.font = "700 15px Inter, sans-serif";
  ctx.fillStyle = "#fde047";
  ctx.textAlign = "center";
  ctx.fillText(labels.r || "r", cx + rx / 2, topY - 12);
  ctx.fillStyle = "#38bdf8";
  ctx.fillText(labels.h || "h", cx + rx + 26, cy);
  ctx.restore();
}}

function drawCone3D(ctx, cx, cy, rx, ry, h, col, labels, p) {{
  ctx.save();
  ctx.globalAlpha = p;
  const apexY = cy - h / 2, baseY = cy + h / 2;

  ctx.fillStyle = "rgba(251,191,36,0.08)";
  ctx.beginPath();
  ctx.moveTo(cx, apexY);
  ctx.lineTo(cx - rx, baseY);
  ctx.ellipse(cx, baseY, rx, ry, 0, Math.PI, 0, true);
  ctx.closePath();
  ctx.fill();

  // Back arc
  ctx.strokeStyle = "rgba(148,163,184,0.45)";
  ctx.lineWidth = 1.6;
  ctx.setLineDash([5, 5]);
  ctx.beginPath(); ctx.ellipse(cx, baseY, rx, ry, 0, Math.PI, 2 * Math.PI); ctx.stroke();
  // Height + radius inside
  ctx.strokeStyle = "#38bdf8";
  ctx.beginPath(); ctx.moveTo(cx, apexY); ctx.lineTo(cx, baseY); ctx.lineTo(cx + rx, baseY); ctx.stroke();
  ctx.setLineDash([]);

  // Slant edges + front arc
  ctx.strokeStyle = col;
  ctx.lineWidth = 2.6;
  ctx.beginPath();
  ctx.moveTo(cx - rx, baseY); ctx.lineTo(cx, apexY); ctx.lineTo(cx + rx, baseY);
  ctx.stroke();
  ctx.beginPath(); ctx.ellipse(cx, baseY, rx, ry, 0, 0, Math.PI); ctx.stroke();

  ctx.font = "700 15px Inter, sans-serif";
  ctx.fillStyle = "#38bdf8"; ctx.textAlign = "right";
  ctx.fillText(labels.h || "h", cx - 10, cy + 10);
  ctx.fillStyle = "#fde047"; ctx.textAlign = "center";
  ctx.fillText(labels.r || "r", cx + rx / 2, baseY + 22);
  ctx.fillStyle = "#4ade80"; ctx.textAlign = "left";
  ctx.fillText(labels.l || "l", cx + rx / 2 + 12, cy - 10);
  ctx.restore();
}}

function drawSphere3D(ctx, cx, cy, R, col, labels, p, isHemi) {{
  ctx.save();
  ctx.globalAlpha = p;
  if (isHemi) {{
    const baseY = cy + 20;
    ctx.fillStyle = "rgba(168,85,247,0.10)";
    ctx.beginPath(); ctx.arc(cx, baseY, R, Math.PI, 0); ctx.closePath(); ctx.fill();
    ctx.strokeStyle = col; ctx.lineWidth = 2.6;
    ctx.beginPath(); ctx.arc(cx, baseY, R, Math.PI, 0); ctx.stroke();
    ctx.beginPath(); ctx.ellipse(cx, baseY, R, R * 0.28, 0, 0, 2 * Math.PI); ctx.stroke();
    ctx.strokeStyle = "#fbbf24"; ctx.lineWidth = 2;
    ctx.beginPath(); ctx.moveTo(cx, baseY); ctx.lineTo(cx + R, baseY); ctx.stroke();
    ctx.fillStyle = "#fde047"; ctx.font = "700 15px Inter, sans-serif"; ctx.textAlign = "center";
    ctx.fillText(labels.r || "r", cx + R / 2, baseY - 12);
  }} else {{
    const g = ctx.createRadialGradient(cx - R * 0.3, cy - R * 0.3, R * 0.1, cx, cy, R);
    g.addColorStop(0, "rgba(56,189,248,0.28)");
    g.addColorStop(1, "rgba(14,165,233,0.04)");
    ctx.fillStyle = g;
    ctx.beginPath(); ctx.arc(cx, cy, R, 0, Math.PI * 2); ctx.fill();
    ctx.strokeStyle = col; ctx.lineWidth = 2.6;
    ctx.beginPath(); ctx.arc(cx, cy, R, 0, Math.PI * 2); ctx.stroke();

    ctx.strokeStyle = "rgba(148,163,184,0.45)"; ctx.lineWidth = 1.6; ctx.setLineDash([5, 5]);
    ctx.beginPath(); ctx.ellipse(cx, cy, R, R * 0.28, 0, Math.PI, 2 * Math.PI); ctx.stroke();
    ctx.setLineDash([]);
    ctx.strokeStyle = col; ctx.lineWidth = 1.8;
    ctx.beginPath(); ctx.ellipse(cx, cy, R, R * 0.28, 0, 0, Math.PI); ctx.stroke();

    ctx.strokeStyle = "#fbbf24"; ctx.lineWidth = 2.2;
    ctx.beginPath(); ctx.moveTo(cx, cy); ctx.lineTo(cx + R, cy); ctx.stroke();
    ctx.fillStyle = "#fff"; ctx.beginPath(); ctx.arc(cx, cy, 3.5, 0, Math.PI * 2); ctx.fill();
    ctx.fillStyle = "#fde047"; ctx.font = "700 15px Inter, sans-serif"; ctx.textAlign = "center";
    ctx.fillText(labels.r || "r", cx + R / 2, cy - 12);
  }}
  ctx.restore();
}}

function drawDiagram(ctx, pg, t, slideT0) {{
  const d = pg.diagram;
  if (!d) return;
  const ex = pg.extra || {{}};
  const p = easeOut((t - slideT0) / 0.65);

  // Dashed divider
  ctx.save();
  ctx.strokeStyle = "rgba(148,163,184,0.22)";
  ctx.lineWidth = 1.5;
  ctx.setLineDash([6, 6]);
  ctx.beginPath(); ctx.moveTo(724, 64); ctx.lineTo(724, 690); ctx.stroke();
  ctx.restore();

  const RX = 742, RW = 514, CX = RX + RW / 2;
  ctx.save();
  ctx.font = "700 17px Inter, sans-serif";
  ctx.fillStyle = "#fbbf24";
  ctx.textAlign = "center";
  ctx.fillText(ex.title || "3D Geometry Visual", CX, 88);
  if (ex.subtitle) {{
    ctx.font = "500 13px Inter, sans-serif";
    ctx.fillStyle = "#94a3b8";
    ctx.fillText(ex.subtitle, CX, 112);
  }}
  ctx.restore();

  if (d === "cuboid_cube") {{
    drawCuboid3D(ctx, CX - 105, 290, 150, 72, 96, "#38bdf8", ex.cuboid || {{l:"l",w:"w",h:"h"}}, p);
    drawCuboid3D(ctx, CX + 135, 295, 95, 50, 95, "#34d399", ex.cube || {{l:"a",w:"a",h:"a"}}, p);
  }} else if (d === "cuboid") {{
    drawCuboid3D(ctx, CX, 310, 210, 95, 130, "#38bdf8", ex.labels || {{l:"l",w:"w",h:"h"}}, p);
  }} else if (d === "cube") {{
    drawCuboid3D(ctx, CX, 310, 150, 80, 150, "#34d399", ex.labels || {{l:"a",w:"a",h:"a"}}, p);
  }} else if (d === "painted_cube") {{
    ctx.save(); ctx.globalAlpha = p;
    const gx = CX - 110, gy = 175, sz = 42;
    for (let r = 0; r < 5; r++) {{
      for (let c = 0; c < 5; c++) {{
        const isC = (r === 0 || r === 4) && (c === 0 || c === 4);
        const isE = !isC && (r === 0 || r === 4 || c === 0 || c === 4);
        ctx.fillStyle = isC ? "rgba(251,191,36,0.35)" : (isE ? "rgba(56,189,248,0.28)" : "rgba(52,211,153,0.22)");
        ctx.strokeStyle = isC ? "#fbbf24" : (isE ? "#38bdf8" : "#34d399");
        ctx.lineWidth = 1.6;
        ctx.fillRect(gx + c * sz, gy + r * sz, sz - 2, sz - 2);
        ctx.strokeRect(gx + c * sz, gy + r * sz, sz - 2, sz - 2);
      }}
    }}
    ctx.font = "600 13px Inter, sans-serif"; ctx.textAlign = "left";
    ctx.fillStyle = "#fbbf24"; ctx.fillText("Corner (3 faces): 8", CX - 135, 425);
    ctx.fillStyle = "#38bdf8"; ctx.fillText("Edge (2 faces): 12 x 3 = 36", CX - 135, 448);
    ctx.fillStyle = "#34d399"; ctx.fillText("Face Center (1 face): 6 x 9 = 54", CX - 135, 471);
    ctx.fillStyle = "#94a3b8"; ctx.fillText("Inner (0 faces): 3^3 = 27", CX - 135, 494);
    ctx.restore();
  }} else if (d === "cylinder") {{
    drawCylinder3D(ctx, CX - (ex.unroll ? 105 : 0), 310, 78, 22, 180, "#34d399", ex.labels || {{r:"r",h:"h"}}, p);
    if (ex.unroll) {{
      ctx.save(); ctx.globalAlpha = p;
      const rx = CX + 20, ry = 220, rw = 190, rh = 180;
      ctx.fillStyle = "rgba(56,189,248,0.10)";
      ctx.fillRect(rx, ry, rw, rh);
      ctx.strokeStyle = "#38bdf8"; ctx.lineWidth = 2.2;
      ctx.strokeRect(rx, ry, rw, rh);
      ctx.font = "700 15px Inter, sans-serif"; ctx.fillStyle = "#fde047"; ctx.textAlign = "center";
      ctx.fillText("2πr", rx + rw / 2, ry + rh + 22);
      ctx.fillStyle = "#38bdf8";
      ctx.fillText("h", rx + rw + 18, ry + rh / 2);
      ctx.restore();
    }}
  }} else if (d === "cone") {{
    drawCone3D(ctx, CX - (ex.unroll ? 95 : 0), 310, 86, 22, 190, "#fbbf24", ex.labels || {{r:"r",h:"h",l:"l"}}, p);
    if (ex.unroll) {{
      ctx.save(); ctx.globalAlpha = p;
      const sx = CX + 70, sy = 250, R = 140;
      ctx.fillStyle = "rgba(251,191,36,0.12)";
      ctx.beginPath(); ctx.moveTo(sx, sy); ctx.arc(sx, sy, R, 0.15, 1.35); ctx.closePath(); ctx.fill();
      ctx.strokeStyle = "#fbbf24"; ctx.lineWidth = 2.4; ctx.stroke();
      ctx.font = "700 14px Inter, sans-serif"; ctx.fillStyle = "#fde047"; ctx.textAlign = "center";
      ctx.fillText("l", sx + 70, sy + 10);
      ctx.fillText("s = 2πr", sx + 85, sy + 145);
      ctx.restore();
    }}
  }} else if (d === "pyramid") {{
    ctx.save(); ctx.globalAlpha = p;
    const ax = CX, ay = 185, by = 400;
    const p1 = [CX - 110, by + 25], p2 = [CX + 40, by + 45], p3 = [CX + 120, by - 15], p4 = [CX - 30, by - 35];
    ctx.strokeStyle = "rgba(148,163,184,0.45)"; ctx.lineWidth = 1.6; ctx.setLineDash([5, 5]);
    ctx.beginPath(); ctx.moveTo(p1[0], p1[1]); ctx.lineTo(p4[0], p4[1]); ctx.lineTo(p3[0], p3[1]);
    ctx.moveTo(ax, ay); ctx.lineTo(p4[0], p4[1]);
    ctx.moveTo(ax, ay); ctx.lineTo(CX + 5, by + 5);
    ctx.stroke(); ctx.setLineDash([]);
    ctx.strokeStyle = "#a855f7"; ctx.lineWidth = 2.4;
    ctx.beginPath();
    ctx.moveTo(p1[0], p1[1]); ctx.lineTo(p2[0], p2[1]); ctx.lineTo(p3[0], p3[1]);
    ctx.moveTo(ax, ay); ctx.lineTo(p1[0], p1[1]);
    ctx.moveTo(ax, ay); ctx.lineTo(p2[0], p2[1]);
    ctx.moveTo(ax, ay); ctx.lineTo(p3[0], p3[1]);
    ctx.stroke();
    ctx.font = "700 14px Inter, sans-serif"; ctx.fillStyle = "#fde047"; ctx.textAlign = "center";
    ctx.fillText("Apex", ax, ay - 12);
    ctx.fillStyle = "#38bdf8"; ctx.fillText("h", ax + 16, 300);
    ctx.restore();
  }} else if (d === "sphere") {{
    drawSphere3D(ctx, CX, 315, 118, "#38bdf8", ex.labels || {{r:"r"}}, p, false);
    if (ex.tight_cyl) {{
      ctx.save(); ctx.globalAlpha = p * 0.85;
      ctx.strokeStyle = "#34d399"; ctx.lineWidth = 1.8; ctx.setLineDash([6, 4]);
      ctx.strokeRect(CX - 118, 315 - 118, 236, 236);
      ctx.setLineDash([]);
      ctx.font = "600 13px Inter, sans-serif"; ctx.fillStyle = "#34d399"; ctx.textAlign = "left";
      ctx.fillText("h = 2r", CX + 126, 315);
      ctx.restore();
    }}
  }} else if (d === "hemisphere") {{
    drawSphere3D(ctx, CX, 315, 125, "#a855f7", ex.labels || {{r:"r"}}, p, true);
  }} else if (d === "crow_glass") {{
    drawCylinder3D(ctx, CX, 320, 74, 18, 210, "#94a3b8", {{r:"4 cm",h:"25 cm"}}, p);
    ctx.save(); ctx.globalAlpha = p;
    // Water level at 16cm -> 20cm
    ctx.fillStyle = "rgba(56,189,248,0.28)";
    ctx.fillRect(CX - 72, 295, 144, 128);
    ctx.fillStyle = "rgba(74,222,128,0.28)";
    ctx.fillRect(CX - 72, 260, 144, 35);
    ctx.font = "600 13px Inter, sans-serif"; ctx.fillStyle = "#4ade80"; ctx.textAlign = "right";
    ctx.fillText("20 cm (Target)", CX - 82, 265);
    ctx.fillStyle = "#38bdf8";
    ctx.fillText("16 cm (Initial)", CX - 82, 302);
    // Marbles at bottom
    for (let i = -2; i <= 2; i++) {{
      ctx.fillStyle = "#fbbf24";
      ctx.beginPath(); ctx.arc(CX + i * 22, 412, 9, 0, Math.PI * 2); ctx.fill();
    }}
    ctx.restore();
  }} else if (d === "summary_5") {{
    ctx.save(); ctx.globalAlpha = p;
    drawCuboid3D(ctx, CX - 130, 225, 85, 40, 58, "#38bdf8", {{}}, 1);
    drawCylinder3D(ctx, CX + 10, 225, 36, 11, 80, "#34d399", {{}}, 1);
    drawCone3D(ctx, CX + 145, 225, 38, 11, 82, "#fbbf24", {{}}, 1);
    drawSphere3D(ctx, CX - 65, 410, 52, "#38bdf8", {{}}, 1, false);
    drawSphere3D(ctx, CX + 95, 410, 54, "#a855f7", {{}}, 1, true);
    ctx.restore();
  }}

  if (ex.takeaway) {{
    ctx.save(); ctx.globalAlpha = p;
    ctx.font = "600 14px Inter, sans-serif";
    ctx.fillStyle = "#38bdf8";
    ctx.textAlign = "center";
    ctx.fillText(ex.takeaway, CX, 560);
    ctx.restore();
  }}
}}

function drawBoard(ctx, t) {{
  const CW = ctx.canvas.width, CH = ctx.canvas.height;
  const W = 1280, H = 720;
  ctx.save();
  ctx.fillStyle = "#000000";
  ctx.fillRect(0, 0, CW, CH);
  ctx.scale(CW / W, CH / H);

  let pgIdx = 0;
  for (let i = 0; i < PAGES.length; i++) {{
    if (t >= PAGES[i].t0) pgIdx = i;
  }}
  const pg = PAGES[pgIdx];

  drawWatermark(ctx, W, H);
  drawTopBar(ctx, W, pg);

  const hasDiag = !!pg.diagram;
  const LX = 28;
  const LW = hasDiag ? 678 : 1220;

  // Title
  ctx.font = "700 22px Kalam, cursive";
  ctx.fillStyle = "#fbbf24";
  ctx.textAlign = "left";
  ctx.textBaseline = "top";
  ctx.fillText(pg.title, LX, 58);

  // Verbatim Question
  ctx.font = "400 16px Kalam, cursive";
  ctx.fillStyle = "#94a3b8";
  const qLines = wrapLines(ctx, pg.question, LW);
  let y = 90;
  for (const ql of qLines) {{
    ctx.fillText(ql, LX, y);
    y += 22;
  }}
  y += 10;

  // Compute safe font size so all rows fit above y=700
  let sz = 19;
  let allBlocks = [];
  while (sz >= 14) {{
    ctx.font = `400 ${{sz}}px Kalam, cursive`;
    const lh = sz + 7;
    let testY = y;
    const blocks = [];
    for (const r of pg.rows) {{
      ctx.font = "700 12px Inter, sans-serif";
      const lblW = ctx.measureText(r.label.toUpperCase()).width + 14;
      ctx.font = `400 ${{sz}}px Kalam, cursive`;
      const lines = wrapLines(ctx, r.text, LW - lblW);
      blocks.push({{ r, lblW, lines, y0: testY, lh }});
      testY += lines.length * lh + 8;
    }}
    if (testY <= 696 || sz === 14) {{
      allBlocks = blocks;
      break;
    }}
    sz -= 1;
  }}

  // Draw rows live in sync with voiceover
  for (const b of allBlocks) {{
    const r = b.r;
    if (t < r.t0) continue;
    const dur = Math.max(0.45, (r.t1 - r.t0) * 0.92);
    const prog = Math.min(1, (t - r.t0) / dur);

    const lblCol = r.style === "formula" ? "#fbbf24" : (r.style === "answer" ? "#34d399" : "#38bdf8");
    const txtCol = r.style === "formula" ? "#fde047" : (r.style === "answer" ? "#4ade80" : "#f8fafc");

    ctx.font = "700 12px Inter, sans-serif";
    ctx.fillStyle = lblCol;
    ctx.textBaseline = "top";
    ctx.fillText(r.label.toUpperCase(), LX, b.y0 + 4);

    ctx.font = `400 ${{sz}}px Kalam, cursive`;
    ctx.fillStyle = txtCol;
    const fullText = b.lines.join(" ");
    const nChars = Math.floor(fullText.length * prog);
    let shown = 0;
    let penX = LX + b.lblW, penY = b.y0;
    for (let li = 0; li < b.lines.length; li++) {{
      const lineStr = b.lines[li];
      const ly = b.y0 + li * b.lh;
      const take = Math.max(0, Math.min(lineStr.length, nChars - shown));
      const sub = lineStr.slice(0, take);
      if (sub) {{
        ctx.fillText(sub, LX + b.lblW, ly);
        penX = LX + b.lblW + ctx.measureText(sub).width + 3;
        penY = ly + sz * 0.55;
      }}
      shown += lineStr.length + 1;
    }}
    if (prog < 1) {{
      ctx.fillStyle = "#fbbf24";
      ctx.beginPath(); ctx.arc(penX, penY, 2.2, 0, Math.PI * 2); ctx.fill();
    }}
  }}

  if (hasDiag) {{
    drawDiagram(ctx, pg, t, pg.t0);
  }}

  // Bottom progress bar
  ctx.fillStyle = "rgba(255,255,255,0.08)";
  ctx.fillRect(0, H - 4, W, 4);
  ctx.fillStyle = (MOODS[pg.mood] || MOODS.concept).color;
  ctx.fillRect(0, H - 4, W * Math.min(1, t / TOTAL_DUR), 4);
  ctx.restore();
}}

window.EDIT = {{
  D: TOTAL_DUR,
  SPANS: [[0, TOTAL_DUR]],
  draw(ctx, t) {{ drawBoard(ctx, t); }},
  score(k) {{
    for (const pg of PAGES) {{
      if (pg.t0 > 0.2) {{
        k.hiss(pg.t0, {{ color: "pink", dur: 0.22, filter: "bandpass", ff: 750, q: 1.1, gain: 0.03, a: 0.04, hold: 0.08, bus: "fx" }});
      }}
      if (pg.mood === "concept" || pg.mood === "summary") {{
        k.voice(pg.t0 + 0.05, {{ f: "E5", dur: 0.35, gain: 0.025, a: 0.02, hold: 0.08, bus: "fx" }});
      }}
    }}
  }}
}};
"""
