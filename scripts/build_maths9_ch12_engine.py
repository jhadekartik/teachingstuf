"""Chalkboard & Geometry Engine for Class 9 Maths Ch 12: Quadrilaterals (1920x1080)."""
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

  function drawPoly(ctx, pts, prog, color, lw, fill) {{
    const p = clamp(prog, 0, 1);
    if (p <= 0 || pts.length < 2) return;
    const n = pts.length;
    ctx.save();
    if (fill && p > 0.85) {{
      ctx.save();
      ctx.globalAlpha = clamp((p - 0.85) / 0.15, 0, 1);
      ctx.fillStyle = fill;
      ctx.beginPath();
      ctx.moveTo(pts[0][0], pts[0][1]);
      for (let i = 1; i < n; i++) ctx.lineTo(pts[i][0], pts[i][1]);
      ctx.closePath();
      ctx.fill();
      ctx.restore();
    }}
    const totalSegs = n;
    const exact = p * totalSegs;
    for (let i = 0; i < totalSegs; i++) {{
      const sp = clamp(exact - i, 0, 1);
      if (sp > 0) {{
        const a = pts[i];
        const b = pts[(i + 1) % n];
        drawLineSeg(ctx, a[0], a[1], b[0], b[1], sp, color, lw);
      }}
    }}
    ctx.restore();
  }}

  function drawLabel(ctx, text, x, y, color, size, align) {{
    ctx.save();
    ctx.font = "700 " + (size || 15) + "px Inter, sans-serif";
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
    ctx.arc(x, y, r || 4, 0, Math.PI * 2);
    ctx.fill();
    ctx.restore();
  }}

  function drawTick(ctx, x1, y1, x2, y2, count, color) {{
    const mx = (x1 + x2) / 2, my = (y1 + y2) / 2;
    const dx = x2 - x1, dy = y2 - y1;
    const len = Math.hypot(dx, dy) || 1;
    const nx = -dy / len, ny = dx / len;
    const tx = dx / len, ty = dy / len;
    ctx.save();
    ctx.strokeStyle = color || "#fbbf24";
    ctx.lineWidth = 2;
    for (let i = 0; i < count; i++) {{
      const off = (i - (count - 1) / 2) * 5;
      ctx.beginPath();
      ctx.moveTo(mx + off * tx - 5 * nx, my + off * ty - 5 * ny);
      ctx.lineTo(mx + off * tx + 5 * nx, my + off * ty + 5 * ny);
      ctx.stroke();
    }}
    ctx.restore();
  }}

  function drawDiagram(ctx, kind, x, y, w, h, p, elapsed, extra) {{
    const cx = x + w / 2, cy = y + h / 2;
    const mode = (extra && extra.mode) || "";

    if (kind === "quad_types") {{
      if (mode === "non_examples") {{
        drawLabel(ctx, "Non-Examples of Quadrilaterals", cx, y + 26, "#f87171", 16);
        const items = [
          {{ name: "NOPE (3 sides)", pts: [[cx-170,y+110],[cx-120,y+60],[cx-70,y+110]], col: "#f87171" }},
          {{ name: "SILY (5 sides)", pts: [[cx+10,y+90],[cx+45,y+55],[cx+95,y+65],[cx+105,y+110],[cx+40,y+120]], col: "#fb923c" }},
          {{ name: "OPENS (not closed)", pts: [[cx-170,y+210],[cx-130,y+165],[cx-80,y+190],[cx-95,y+240]], open: true, col: "#facc15" }},
          {{ name: "CUTS (self-cross)", pts: [[cx+20,y+170],[cx+110,y+230],[cx+110,y+170],[cx+20,y+230]], col: "#c084fc" }},
          {{ name: "BENT (curved)", pts: [[cx-140,y+310],[cx-60,y+280],[cx-50,y+340],[cx-145,y+350]], col: "#38bdf8" }},
          {{ name: "DART (non-convex)", pts: [[cx+20,y+290],[cx+120,y+310],[cx+60,y+325],[cx+80,y+375]], col: "#34d399" }}
        ];
        items.forEach((it, idx) => {{
          const sp = clamp((p - idx * 0.1) * 2.2, 0, 1);
          if (it.open) {{
            for (let i = 0; i < it.pts.length - 1; i++) {{
              drawLineSeg(ctx, it.pts[i][0], it.pts[i][1], it.pts[i+1][0], it.pts[i+1][1], sp, it.col, 2.4);
            }}
          }} else {{
            drawPoly(ctx, it.pts, sp, it.col, 2.4);
          }}
          if (sp > 0.4) drawLabel(ctx, it.name, it.pts[0][0] + 42, it.pts[0][1] + 74, "#cbd5e1", 12);
        }});
      }} else if (mode === "venn") {{
        drawLabel(ctx, "Quadrilateral Family Tree", cx, y + 26, "#fbbf24", 16);
        const r = Math.min(w, h) * 0.42;
        ctx.save();
        ctx.strokeStyle = "#38bdf8"; ctx.lineWidth = 2.2;
        ctx.strokeRect(cx - r, cy - r * 0.72, r * 2, r * 1.44);
        drawLabel(ctx, "Quadrilaterals", cx, cy - r * 0.60, "#38bdf8", 13);
        ctx.strokeStyle = "#a855f7";
        ctx.strokeRect(cx - r * 0.82, cy - r * 0.44, r * 1.64, r * 1.05);
        drawLabel(ctx, "Trapeziums (1 pair ||)", cx, cy - r * 0.32, "#c084fc", 13);
        ctx.strokeStyle = "#10b981";
        ctx.strokeRect(cx - r * 0.64, cy - r * 0.18, r * 1.28, r * 0.72);
        drawLabel(ctx, "Parallelograms (2 pairs ||)", cx, cy - r * 0.06, "#34d399", 13);
        ctx.strokeStyle = "#fbbf24";
        ctx.beginPath(); ctx.ellipse(cx - r * 0.22, cy + r * 0.22, r * 0.34, r * 0.22, 0, 0, Math.PI * 2); ctx.stroke();
        drawLabel(ctx, "Rect", cx - r * 0.34, cy + r * 0.22, "#fde047", 12);
        ctx.strokeStyle = "#f472b6";
        ctx.beginPath(); ctx.ellipse(cx + r * 0.22, cy + r * 0.22, r * 0.34, r * 0.22, 0, 0, Math.PI * 2); ctx.stroke();
        drawLabel(ctx, "Rhombus", cx + r * 0.34, cy + r * 0.22, "#f9a8d4", 12);
        drawLabel(ctx, "Square", cx, cy + r * 0.22, "#4ade80", 13);
        ctx.restore();
      }} else {{
        drawLabel(ctx, "Convex vs Non-Convex", cx, y + 26, "#38bdf8", 16);
        const cPts = [[cx-180,cy-40],[cx-70,cy-70],[cx-40,cy+40],[cx-150,cy+60]];
        drawPoly(ctx, cPts, p * 1.4, "#34d399", 2.6, "rgba(52,211,153,0.12)");
        drawLineSeg(ctx, cPts[0][0], cPts[0][1], cPts[2][0], cPts[2][1], clamp((p-0.3)*2,0,1), "#fbbf24", 1.8, [5,4]);
        drawLineSeg(ctx, cPts[1][0], cPts[1][1], cPts[3][0], cPts[3][1], clamp((p-0.4)*2,0,1), "#fbbf24", 1.8, [5,4]);
        drawLabel(ctx, "Convex (diagonals inside)", cx - 110, cy + 95, "#34d399", 13);

        const nPts = [[cx+40,cy-60],[cx+180,cy-20],[cx+95,cy+5],[cx+130,cy+80]];
        drawPoly(ctx, nPts, p * 1.4, "#f87171", 2.6, "rgba(248,113,113,0.12)");
        drawLineSeg(ctx, nPts[1][0], nPts[1][1], nPts[3][0], nPts[3][1], clamp((p-0.4)*2,0,1), "#fbbf24", 1.8, [5,4]);
        drawLabel(ctx, "Non-Convex (1 diagonal outside)", cx + 110, cy + 108, "#f87171", 13);
      }}
      return;
    }}

    if (kind === "parallelogram_proof") {{
      const A = [cx - 140, cy + 85];
      const B = [cx + 95,  cy + 85];
      const C = [cx + 150, cy - 75];
      const D = [cx - 85,  cy - 75];
      const O = [(A[0] + C[0]) / 2, (A[1] + C[1]) / 2];
      drawPoly(ctx, [A, B, C, D], p * 1.5, "#38bdf8", 2.8, "rgba(56,189,248,0.10)");
      if (mode !== "no_diag") {{
        drawLineSeg(ctx, A[0], A[1], C[0], C[1], clamp((p - 0.25) * 2, 0, 1), "#fbbf24", 2.0, [6, 4]);
      }}
      if (mode === "diags" || mode === "rhombus" || mode === "rect" || mode === "square") {{
        drawLineSeg(ctx, B[0], B[1], D[0], D[1], clamp((p - 0.35) * 2, 0, 1), "#a855f7", 2.0, [6, 4]);
        if (p > 0.5) {{
          drawDot(ctx, O[0], O[1], "#4ade80", 4.5);
          drawLabel(ctx, "O", O[0], O[1] - 16, "#4ade80", 14);
        }}
      }}
      if (p > 0.2) {{
        drawLabel(ctx, "A", A[0] - 14, A[1] + 14, "#f8fafc", 16);
        drawLabel(ctx, "B", B[0] + 14, B[1] + 14, "#f8fafc", 16);
        drawLabel(ctx, "C", C[0] + 14, C[1] - 14, "#f8fafc", 16);
        drawLabel(ctx, "D", D[0] - 14, D[1] - 14, "#f8fafc", 16);
      }}
      if (p > 0.6) {{
        drawTick(ctx, A[0], A[1], B[0], B[1], 1, "#34d399");
        drawTick(ctx, D[0], D[1], C[0], C[1], 1, "#34d399");
        drawTick(ctx, A[0], A[1], D[0], D[1], 2, "#fbbf24");
        drawTick(ctx, B[0], B[1], C[0], C[1], 2, "#fbbf24");
      }}
      drawLabel(ctx, (extra && extra.caption) || "Parallelogram ABCD", cx, y + h - 24, "#94a3b8", 13);
      return;
    }}

    if (kind === "midpoint_triangle") {{
      const A = [cx - 10, y + 70];
      const B = [cx - 165, y + h - 80];
      const C = [cx + 155, y + h - 80];
      const D = [(A[0] + B[0]) / 2, (A[1] + B[1]) / 2];
      const E = [(A[0] + C[0]) / 2, (A[1] + C[1]) / 2];
      const F = [E[0] + (E[0] - D[0]), E[1]];
      drawPoly(ctx, [A, B, C], p * 1.5, "#38bdf8", 2.8, "rgba(56,189,248,0.09)");
      drawLineSeg(ctx, D[0], D[1], E[0], E[1], clamp((p - 0.3) * 2, 0, 1), "#4ade80", 2.8);
      if (mode === "proof") {{
        drawLineSeg(ctx, E[0], E[1], F[0], F[1], clamp((p - 0.45) * 2, 0, 1), "#fbbf24", 2.0, [5, 4]);
        drawLineSeg(ctx, C[0], C[1], F[0], F[1], clamp((p - 0.55) * 2, 0, 1), "#fbbf24", 2.0, [5, 4]);
        if (p > 0.65) drawLabel(ctx, "F", F[0] + 14, F[1], "#fbbf24", 15);
      }}
      if (mode === "four_tri") {{
        const M = [(B[0] + C[0]) / 2, (B[1] + C[1]) / 2];
        drawLineSeg(ctx, D[0], D[1], M[0], M[1], clamp((p - 0.4) * 2, 0, 1), "#fbbf24", 2.2);
        drawLineSeg(ctx, E[0], E[1], M[0], M[1], clamp((p - 0.5) * 2, 0, 1), "#fbbf24", 2.2);
        drawDot(ctx, M[0], M[1], "#fbbf24", 4);
        drawLabel(ctx, "F", M[0], M[1] + 18, "#fbbf24", 14);
      }}
      if (p > 0.25) {{
        drawDot(ctx, D[0], D[1], "#4ade80", 4.5);
        drawDot(ctx, E[0], E[1], "#4ade80", 4.5);
        drawLabel(ctx, "A", A[0], A[1] - 16, "#f8fafc", 16);
        drawLabel(ctx, "B", B[0] - 14, B[1] + 14, "#f8fafc", 16);
        drawLabel(ctx, "C", C[0] + 14, C[1] + 14, "#f8fafc", 16);
        drawLabel(ctx, "D", D[0] - 16, D[1], "#4ade80", 15);
        drawLabel(ctx, "E", E[0] + 16, E[1], "#4ade80", 15);
      }}
      drawLabel(ctx, "DE || BC  &  DE = 1/2 BC", cx, y + h - 26, "#4ade80", 14);
      return;
    }}

    if (kind === "centroid_medians") {{
      const A = [cx - 20, y + 65];
      const B = [cx - 165, y + h - 85];
      const C = [cx + 165, y + h - 85];
      const D = [(B[0] + C[0]) / 2, (B[1] + C[1]) / 2];
      const E = [(A[0] + C[0]) / 2, (A[1] + C[1]) / 2];
      const F = [(A[0] + B[0]) / 2, (A[1] + B[1]) / 2];
      const G = [(A[0] + B[0] + C[0]) / 3, (A[1] + B[1] + C[1]) / 3];
      drawPoly(ctx, [A, B, C], p * 1.5, "#38bdf8", 2.8, "rgba(56,189,248,0.08)");
      drawLineSeg(ctx, A[0], A[1], D[0], D[1], clamp((p - 0.2) * 2, 0, 1), "#fbbf24", 2.2);
      drawLineSeg(ctx, B[0], B[1], E[0], E[1], clamp((p - 0.35) * 2, 0, 1), "#a855f7", 2.2);
      drawLineSeg(ctx, C[0], C[1], F[0], F[1], clamp((p - 0.5) * 2, 0, 1), "#34d399", 2.2);
      if (p > 0.65) {{
        drawDot(ctx, G[0], G[1], "#f87171", 5.5);
        drawLabel(ctx, "G (Centroid)", G[0] + 54, G[1] - 12, "#f87171", 13);
      }}
      drawLabel(ctx, "A", A[0], A[1] - 16, "#f8fafc", 15);
      drawLabel(ctx, "B", B[0] - 14, B[1] + 14, "#f8fafc", 15);
      drawLabel(ctx, "C", C[0] + 14, C[1] + 14, "#f8fafc", 15);
      drawLabel(ctx, "D", D[0], D[1] + 16, "#fbbf24", 14);
      drawLabel(ctx, "E", E[0] + 15, E[1], "#a855f7", 14);
      drawLabel(ctx, "F", F[0] - 15, F[1], "#34d399", 14);
      drawLabel(ctx, "AG : GD = 2 : 1", cx, y + h - 26, "#fbbf24", 14);
      return;
    }}

    if (kind === "varignon_quad") {{
      const A = [cx - 140, cy - 90];
      const B = [cx + 120, cy - 115];
      const C = [cx + 165, cy + 70];
      const D = [cx - 95,  cy + 115];
      const P = [(A[0]+B[0])/2, (A[1]+B[1])/2];
      const Q = [(B[0]+C[0])/2, (B[1]+C[1])/2];
      const R = [(C[0]+D[0])/2, (C[1]+D[1])/2];
      const S = [(D[0]+A[0])/2, (D[1]+A[1])/2];
      drawPoly(ctx, [A, B, C, D], p * 1.5, "#94a3b8", 2.2);
      drawLineSeg(ctx, A[0], A[1], C[0], C[1], clamp((p - 0.25) * 2, 0, 1), "#38bdf8", 1.8, [5, 4]);
      drawLineSeg(ctx, B[0], B[1], D[0], D[1], clamp((p - 0.3) * 2, 0, 1), "#38bdf8", 1.8, [5, 4]);
      drawPoly(ctx, [P, Q, R, S], clamp((p - 0.45) * 2, 0, 1), "#4ade80", 2.8, "rgba(74,222,128,0.16)");
      drawLabel(ctx, "A", A[0]-14, A[1]-10, "#cbd5e1", 15);
      drawLabel(ctx, "B", B[0]+14, B[1]-10, "#cbd5e1", 15);
      drawLabel(ctx, "C", C[0]+14, C[1]+10, "#cbd5e1", 15);
      drawLabel(ctx, "D", D[0]-14, D[1]+10, "#cbd5e1", 15);
      if (p > 0.45) {{
        drawLabel(ctx, "P", P[0], P[1]-14, "#4ade80", 14);
        drawLabel(ctx, "Q", Q[0]+16, Q[1], "#4ade80", 14);
        drawLabel(ctx, "R", R[0], R[1]+16, "#4ade80", 14);
        drawLabel(ctx, "S", S[0]-16, S[1], "#4ade80", 14);
      }}
      drawLabel(ctx, "Varignon Parallelogram PQRS", cx, y + h - 24, "#4ade80", 14);
      return;
    }}

    if (kind === "tiling_some") {{
      drawLabel(ctx, (extra && extra.caption) || "Any Quadrilateral Tiles the Plane!", cx, y + 26, "#fbbf24", 15);
      const base = [[0,0],[78,-14],[94,52],[18,64]];
      const cols = ["#38bdf8","#34d399","#fbbf24","#a855f7"];
      let idx = 0;
      for (let gx = -1; gx <= 1; gx++) {{
        for (let gy = -1; gy <= 1; gy++) {{
          const ox = cx - 48 + gx * 96 + gy * 18;
          const oy = cy - 28 + gy * 68 - gx * 12;
          const flip = ((gx + gy) & 1) !== 0;
          const pts = base.map(([px, py]) => flip ? [ox + 88 - px, oy + 54 - py] : [ox + px, oy + py]);
          const sp = clamp((p - idx * 0.06) * 2.2, 0, 1);
          drawPoly(ctx, pts, sp, "#e2e8f0", 1.8, cols[idx % cols.length] + "33");
          idx++;
        }}
      }}
      drawLabel(ctx, "4 angles around each vertex sum to 360 deg", cx, y + h - 24, "#cbd5e1", 13);
      return;
    }}

    if (kind === "trapezium_mid") {{
      const A = [cx - 155, cy + 85];
      const B = [cx + 155, cy + 85];
      const C = [cx + 90,  cy - 85];
      const D = [cx - 110, cy - 85];
      const E = [(A[0]+D[0])/2, (A[1]+D[1])/2];
      const F = [(B[0]+C[0])/2, (B[1]+C[1])/2];
      drawPoly(ctx, [A, B, C, D], p * 1.5, "#38bdf8", 2.8, "rgba(56,189,248,0.10)");
      drawLineSeg(ctx, E[0], E[1], F[0], F[1], clamp((p - 0.35) * 2, 0, 1), "#4ade80", 2.8);
      drawLineSeg(ctx, A[0], A[1], C[0], C[1], clamp((p - 0.45) * 2, 0, 1), "#fbbf24", 1.8, [5, 4]);
      drawLabel(ctx, "A", A[0]-14, A[1]+14, "#f8fafc", 15);
      drawLabel(ctx, "B", B[0]+14, B[1]+14, "#f8fafc", 15);
      drawLabel(ctx, "C", C[0]+14, C[1]-14, "#f8fafc", 15);
      drawLabel(ctx, "D", D[0]-14, D[1]-14, "#f8fafc", 15);
      drawLabel(ctx, "E", E[0]-16, E[1], "#4ade80", 15);
      drawLabel(ctx, "F", F[0]+16, F[1], "#4ade80", 15);
      drawLabel(ctx, "EF || AB || DC,  EF = 1/2 (AB + DC)", cx, y + h - 24, "#4ade80", 13);
      return;
    }}

    if (kind === "shaded_square") {{
      const s = 135;
      const A = [cx - s, cy - s], B = [cx + s, cy - s], C = [cx + s, cy + s], D = [cx - s, cy + s];
      const P = [(A[0]+B[0])/2, A[1]], Q = [B[0], (B[1]+C[1])/2], R = [(C[0]+D[0])/2, C[1]], S = [A[0], (D[1]+A[1])/2];
      drawPoly(ctx, [A, B, C, D], p * 1.5, "#38bdf8", 2.6);
      drawLineSeg(ctx, A[0], A[1], Q[0], Q[1], clamp((p-0.25)*2,0,1), "#fbbf24", 2.2);
      drawLineSeg(ctx, B[0], B[1], R[0], R[1], clamp((p-0.35)*2,0,1), "#fbbf24", 2.2);
      drawLineSeg(ctx, C[0], C[1], S[0], S[1], clamp((p-0.45)*2,0,1), "#fbbf24", 2.2);
      drawLineSeg(ctx, D[0], D[1], P[0], P[1], clamp((p-0.55)*2,0,1), "#fbbf24", 2.2);
      if (p > 0.7) {{
        const I1 = [cx - s*0.2, cy - s*0.6], I2 = [cx + s*0.6, cy - s*0.2], I3 = [cx + s*0.2, cy + s*0.6], I4 = [cx - s*0.6, cy + s*0.2];
        drawPoly(ctx, [I1, I2, I3, I4], clamp((p-0.7)*3.3,0,1), "#4ade80", 2.4, "rgba(74,222,128,0.28)");
      }}
      drawLabel(ctx, "A", A[0]-14, A[1]-12, "#f8fafc", 15);
      drawLabel(ctx, "B", B[0]+14, B[1]-12, "#f8fafc", 15);
      drawLabel(ctx, "C", C[0]+14, C[1]+14, "#f8fafc", 15);
      drawLabel(ctx, "D", D[0]-14, D[1]+14, "#f8fafc", 15);
      drawLabel(ctx, "Inner Shaded Area = 1/5 of ABCD", cx, y + h - 22, "#4ade80", 14);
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
      drawDiagram(ctx, pg.diagram, 742, 118, 514, 552, easeOut(clamp(p * 1.4, 0, 1)), elapsed, pg.extra);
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
