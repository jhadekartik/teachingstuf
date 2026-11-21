#!/usr/bin/env python3
"""Builds physics_ch12_magnetism.js with embedded transparent 3D hand PNGs."""
import base64
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
rh_b64 = base64.b64encode((ROOT / "assets" / "right_hand_3d.png").read_bytes()).decode("ascii")
lh_b64 = base64.b64encode((ROOT / "assets" / "left_hand_3d.png").read_bytes()).decode("ascii")

JS_BODY = r'''// Interactive 2D + 3D Engine for Class 10 Physics Chapter 12: Magnetic Effects of Electric Current
(function (root) {
  "use strict";

  const RH_B64 = "__RH_B64__";
  const LH_B64 = "__LH_B64__";

  const imgRH = (typeof Image !== "undefined") ? new Image() : null;
  const imgLH = (typeof Image !== "undefined") ? new Image() : null;
  if (imgRH) imgRH.src = "data:image/png;base64," + RH_B64;
  if (imgLH) imgLH.src = "data:image/png;base64," + LH_B64;

  function drawCirclePoint(ctx, x, y, r, color, t) {
    const pulse = 1 + 0.35 * Math.sin(t * 5);
    ctx.save();
    ctx.beginPath();
    ctx.arc(x, y, r * pulse * 1.45, 0, Math.PI * 2);
    ctx.strokeStyle = color;
    ctx.globalAlpha = 0.38;
    ctx.lineWidth = 2.5;
    ctx.stroke();

    ctx.beginPath();
    ctx.arc(x, y, r, 0, Math.PI * 2);
    ctx.fillStyle = color;
    ctx.globalAlpha = 0.92;
    ctx.fill();
    ctx.restore();
  }

  function drawArrow(ctx, x1, y1, x2, y2, color, width, label, lx, ly) {
    ctx.save();
    ctx.strokeStyle = color;
    ctx.fillStyle = color;
    ctx.lineWidth = width || 3;
    ctx.lineCap = "round";
    ctx.beginPath();
    ctx.moveTo(x1, y1);
    ctx.lineTo(x2, y2);
    ctx.stroke();
    const ang = Math.atan2(y2 - y1, x2 - x1);
    const hl = 10 + (width || 3) * 1.2;
    ctx.beginPath();
    ctx.moveTo(x2, y2);
    ctx.lineTo(x2 - hl * Math.cos(ang - 0.45), y2 - hl * Math.sin(ang - 0.45));
    ctx.lineTo(x2 - hl * Math.cos(ang + 0.45), y2 - hl * Math.sin(ang + 0.45));
    ctx.closePath();
    ctx.fill();
    if (label) {
      ctx.font = "700 18px system-ui, -apple-system, sans-serif";
      ctx.textAlign = "center";
      ctx.fillText(label, lx !== undefined ? lx : (x1 + x2) / 2, ly !== undefined ? ly : y2 - 12);
    }
    ctx.restore();
  }

  function drawCompass(ctx, cx, cy, r, angleRad, label) {
    ctx.save();
    ctx.translate(cx, cy);
    ctx.beginPath();
    ctx.arc(0, 0, r, 0, Math.PI * 2);
    ctx.fillStyle = "#0b1220";
    ctx.fill();
    ctx.lineWidth = 2.5;
    ctx.strokeStyle = "#94a3b8";
    ctx.stroke();

    ctx.save();
    ctx.rotate(angleRad);
    // North red tip
    ctx.beginPath();
    ctx.moveTo(0, -r * 0.78);
    ctx.lineTo(r * 0.22, 0);
    ctx.lineTo(-r * 0.22, 0);
    ctx.closePath();
    ctx.fillStyle = "#ef4444";
    ctx.fill();
    // South white/blue tip
    ctx.beginPath();
    ctx.moveTo(0, r * 0.78);
    ctx.lineTo(r * 0.22, 0);
    ctx.lineTo(-r * 0.22, 0);
    ctx.closePath();
    ctx.fillStyle = "#e2e8f0";
    ctx.fill();
    ctx.beginPath();
    ctx.arc(0, 0, 3.5, 0, Math.PI * 2);
    ctx.fillStyle = "#facc15";
    ctx.fill();
    ctx.restore();

    if (label) {
      ctx.fillStyle = "#cbd5e1";
      ctx.font = "600 14px system-ui, sans-serif";
      ctx.textAlign = "center";
      ctx.fillText(label, 0, r + 18);
    }
    ctx.restore();
  }

  function drawFlowParticles(ctx, pts, t, color, count) {
    ctx.save();
    ctx.fillStyle = color;
    let total = 0;
    const segs = [];
    for (let i = 0; i < pts.length - 1; i++) {
      const dx = pts[i + 1][0] - pts[i][0];
      const dy = pts[i + 1][1] - pts[i][1];
      const len = Math.hypot(dx, dy);
      segs.push({ x1: pts[i][0], y1: pts[i][1], dx, dy, len });
      total += len;
    }
    const n = count || 12;
    for (let k = 0; k < n; k++) {
      let d = ((k / n + t * 0.25) % 1) * total;
      for (const s of segs) {
        if (d <= s.len) {
          const u = d / (s.len || 1);
          ctx.beginPath();
          ctx.arc(s.x1 + s.dx * u, s.y1 + s.dy * u, 4.2, 0, Math.PI * 2);
          ctx.fill();
          break;
        }
        d -= s.len;
      }
    }
    ctx.restore();
  }

  function drawHeader(ctx, W, title, sub) {
    ctx.save();
    ctx.fillStyle = "#38bdf8";
    ctx.font = "800 26px system-ui, -apple-system, sans-serif";
    ctx.textAlign = "center";
    ctx.fillText(title, W / 2, 42);
    if (sub) {
      ctx.fillStyle = "#cbd5e1";
      ctx.font = "600 17px system-ui, -apple-system, sans-serif";
      ctx.fillText(sub, W / 2, 68);
    }
    ctx.restore();
  }

  function drawOersted(ctx, W, H, t, opts) {
    const focus = opts.focus || "deflect";
    drawHeader(ctx, W, "Activity 12.1: Oersted's Experiment (1820)", "Electric Current Produces a Magnetic Field");
    const cx = W / 2, cy = H / 2 + 20;
    const x0 = cx - 220, x1 = cx + 220, y0 = cy - 130, y1 = cy + 130;

    // Circuit loop
    ctx.save();
    ctx.strokeStyle = "#fb923c";
    ctx.lineWidth = 5;
    ctx.strokeRect(x0, y0, x1 - x0, y1 - y0);

    // Resistor top
    ctx.fillStyle = "#000";
    ctx.fillRect(cx - 60, y0 - 15, 120, 30);
    ctx.strokeStyle = "#facc15";
    ctx.lineWidth = 3.5;
    ctx.beginPath();
    ctx.moveTo(cx - 58, y0);
    for (let i = 0; i < 6; i++) {
      ctx.lineTo(cx - 48 + i * 19, y0 + (i % 2 === 0 ? -12 : 12));
    }
    ctx.lineTo(cx + 58, y0);
    ctx.stroke();
    ctx.fillStyle = "#fde047";
    ctx.font = "700 16px system-ui, sans-serif";
    ctx.textAlign = "center";
    ctx.fillText("Resistor R", cx, y0 - 22);

    // Battery right
    ctx.fillStyle = "#000";
    ctx.fillRect(x1 - 18, cy - 30, 36, 60);
    ctx.strokeStyle = "#22d3ee";
    ctx.lineWidth = 4;
    ctx.beginPath();
    ctx.moveTo(x1 - 22, cy - 12); ctx.lineTo(x1 + 22, cy - 12);
    ctx.moveTo(x1 - 11, cy + 12); ctx.lineTo(x1 + 11, cy + 12);
    ctx.stroke();
    ctx.fillStyle = "#e2e8f0";
    ctx.fillText("+ Battery -", x1 + 64, cy + 5);

    // Plug Key bottom
    ctx.fillStyle = "#000";
    ctx.fillRect(cx - 24, y1 - 16, 48, 32);
    ctx.strokeStyle = "#4ade80";
    ctx.lineWidth = 3;
    ctx.beginPath(); ctx.arc(cx, y1, 14, 0, Math.PI * 2); ctx.stroke();
    const isReverse = (focus === "reverse");
    const switchOn = (focus !== "off");
    if (switchOn) {
      ctx.beginPath(); ctx.arc(cx, y1, 5, 0, Math.PI * 2);
      ctx.fillStyle = "#4ade80"; ctx.fill();
    }
    ctx.fillStyle = "#86efac";
    ctx.fillText(switchOn ? "Key K (CLOSED)" : "Key K (OPEN)", cx, y1 + 36);

    // Thick copper wire XY on left
    ctx.strokeStyle = "#f97316";
    ctx.lineWidth = 9;
    ctx.beginPath(); ctx.moveTo(x0, y0 + 25); ctx.lineTo(x0, y1 - 25); ctx.stroke();
    ctx.fillStyle = "#fff";
    ctx.fillText("X", x0 - 24, y0 + 35);
    ctx.fillText("Y", x0 - 24, y1 - 25);

    if (switchOn) {
      const pts = isReverse
        ? [[x0, y1], [x0, y0], [x1, y0], [x1, y1], [x0, y1]]
        : [[x0, y0], [x0, y1], [x1, y1], [x1, y0], [x0, y0]];
      drawFlowParticles(ctx, pts, t, "#38bdf8", 16);
    }

    // Compass near wire XY
    const targetAng = !switchOn ? 0 : (isReverse ? -0.95 : 0.95) * (0.85 + 0.12 * Math.sin(t * 4));
    drawCompass(ctx, x0 + 78, cy, 46, targetAng, "Compass Needle");
    if (switchOn) {
      drawCirclePoint(ctx, x0 + 78, cy, 10, "#facc15", t);
      ctx.fillStyle = "#facc15";
      ctx.font = "700 18px system-ui, sans-serif";
      ctx.fillText(isReverse ? "Deflects OPPOSITE!" : "Needle DEFLECTS!", x0 + 82, cy + 88);
    }
    ctx.restore();
  }

  function drawBarMagnet(ctx, W, H, t, opts) {
    const focus = opts.focus || "lines";
    drawHeader(ctx, W, "12.1 Magnetic Field & Field Lines (Fig. 12.2–12.4)", "N → S Outside  |  S → N Inside  |  Closed Curves");
    const cx = W / 2, cy = H / 2 + 15;

    // Field lines loops
    ctx.save();
    for (let k = 1; k <= 3; k++) {
      const rx = 140 + k * 46;
      const ry = 55 + k * 48;
      ctx.strokeStyle = k === 1 ? "#38bdf8" : (k === 2 ? "#22d3ee" : "#60a5fa");
      ctx.lineWidth = 2.6;
      // Upper loop
      ctx.beginPath();
      ctx.ellipse(cx, cy - ry * 0.48, rx, ry * 0.55, 0, Math.PI, 0, false);
      ctx.stroke();
      // Lower loop
      ctx.beginPath();
      ctx.ellipse(cx, cy + ry * 0.48, rx, ry * 0.55, 0, 0, Math.PI, false);
      ctx.stroke();
      // Arrows N (left) -> S (right)
      drawArrow(ctx, cx - 10, cy - ry * 1.03, cx + 18, cy - ry * 1.03, "#38bdf8", 2.5);
      drawArrow(ctx, cx - 10, cy + ry * 1.03, cx + 18, cy + ry * 1.03, "#38bdf8", 2.5);
    }

    // Iron filings sparkles
    if (focus === "filings") {
      for (let i = 0; i < 90; i++) {
        const a = (i / 90) * Math.PI * 2;
        const rad = 115 + (i % 5) * 34;
        const px = cx + Math.cos(a) * rad * 1.35;
        const py = cy + Math.sin(a) * rad * 0.72;
        ctx.fillStyle = "rgba(226, 232, 240, 0.75)";
        ctx.fillRect(px, py, 5, 2);
      }
    }

    // Bar Magnet 3D
    const mw = 230, mh = 56;
    const gradN = ctx.createLinearGradient(cx - mw / 2, cy - mh / 2, cx - mw / 2, cy + mh / 2);
    gradN.addColorStop(0, "#f87171"); gradN.addColorStop(1, "#991b1b");
    ctx.fillStyle = gradN;
    ctx.fillRect(cx - mw / 2, cy - mh / 2, mw / 2, mh);

    const gradS = ctx.createLinearGradient(cx, cy - mh / 2, cx, cy + mh / 2);
    gradS.addColorStop(0, "#60a5fa"); gradS.addColorStop(1, "#1e3a8a");
    ctx.fillStyle = gradS;
    ctx.fillRect(cx, cy - mh / 2, mw / 2, mh);

    ctx.strokeStyle = "#e2e8f0";
    ctx.lineWidth = 2;
    ctx.strokeRect(cx - mw / 2, cy - mh / 2, mw, mh);

    ctx.fillStyle = "#fff";
    ctx.font = "900 28px system-ui, sans-serif";
    ctx.textAlign = "center";
    ctx.fillText("N", cx - mw / 4, cy + 10);
    ctx.fillText("S", cx + mw / 4, cy + 10);

    // Internal S -> N arrow
    drawArrow(ctx, cx + 45, cy, cx - 45, cy, "#fde047", 3);

    // Orbiting compass needle along field line
    const ang = -Math.PI * 0.15 - 0.55 * Math.sin(t * 1.4);
    const compX = cx + Math.cos(ang) * 185;
    const compY = cy - 95 + Math.sin(ang) * 40;
    drawCompass(ctx, compX, compY, 24, ang + Math.PI / 2, "");

    if (focus === "poles") {
      drawCirclePoint(ctx, cx - mw / 2 - 12, cy, 12, "#facc15", t);
      ctx.fillStyle = "#fde047";
      ctx.font = "700 17px system-ui, sans-serif";
      ctx.fillText("Crowded Lines = Strongest Field!", cx, H - 36);
    } else if (focus === "no_cross") {
      ctx.fillStyle = "#f43f5e";
      ctx.font = "800 20px system-ui, sans-serif";
      ctx.fillText("✗ Two field lines NEVER intersect!", cx, H - 36);
    }
    ctx.restore();
  }

  function drawStraightWire(ctx, W, H, t, opts) {
    const focus = opts.focus || "circles";
    drawHeader(ctx, W, "12.2.1 Straight Conductor (Activities 12.4 & 12.5)", "Concentric Circles  |  B ∝ I  |  B ∝ 1/r");
    const cx = W / 2, cy = H / 2 + 25;

    ctx.save();
    // 3D Cardboard plane
    ctx.fillStyle = "rgba(51, 65, 85, 0.55)";
    ctx.strokeStyle = "#94a3b8";
    ctx.lineWidth = 2.5;
    ctx.beginPath();
    ctx.moveTo(cx - 240, cy + 75);
    ctx.lineTo(cx - 120, cy - 85);
    ctx.lineTo(cx + 240, cy - 85);
    ctx.lineTo(cx + 120, cy + 75);
    ctx.closePath();
    ctx.fill();
    ctx.stroke();

    // Concentric magnetic field ellipses
    const rev = (focus === "reverse");
    for (let k = 1; k <= 3; k++) {
      const rx = 55 * k;
      const ry = 24 * k;
      ctx.strokeStyle = k === 1 ? "#22d3ee" : (k === 2 ? "#38bdf8" : "#60a5fa");
      ctx.lineWidth = 3;
      ctx.beginPath();
      ctx.ellipse(cx, cy - 5, rx, ry, 0, 0, Math.PI * 2);
      ctx.stroke();
      const a = (t * (rev ? -1.8 : 1.8) + k) % (Math.PI * 2);
      const px = cx + rx * Math.cos(a);
      const py = cy - 5 + ry * Math.sin(a);
      drawCirclePoint(ctx, px, py, 5, "#facc15", t);
    }

    // Vertical Copper Wire
    ctx.strokeStyle = "#f97316";
    ctx.lineWidth = 10;
    ctx.beginPath(); ctx.moveTo(cx, cy - 170); ctx.lineTo(cx, cy + 160); ctx.stroke();

    if (rev) {
      drawArrow(ctx, cx + 22, cy - 135, cx + 22, cy - 55, "#4ade80", 4, "Current ↓", cx + 78, cy - 95);
    } else {
      drawArrow(ctx, cx + 22, cy - 55, cx + 22, cy - 135, "#4ade80", 4, "Current ↑", cx + 78, cy - 95);
    }

    // Point P (close) & Point Q (far)
    drawCompass(ctx, cx - 75, cy + 10, 20, rev ? 2.4 : -0.7, "P (Strong)");
    drawCompass(ctx, cx - 165, cy + 32, 20, rev ? 2.4 : -0.7, "Q (Weak)");

    ctx.fillStyle = "#e2e8f0";
    ctx.font = "700 17px system-ui, sans-serif";
    ctx.textAlign = "center";
    ctx.fillText("More Current → Bigger Deflection  |  Farther Distance → Smaller Deflection", cx, H - 28);
    ctx.restore();
  }

  function drawRightHandThumb3D(ctx, W, H, t, opts) {
    const isEx = (opts.focus === "example");
    drawHeader(ctx, W, isEx ? "Example 12.1: Power Line (East → West)" : "12.2.2 Right-Hand Thumb Rule (Fig. 12.7)",
      isEx ? "Clockwise from East End  |  Anti-Clockwise from West End" : "Thumb = Current (I)  |  Curled Fingers = Magnetic Field (B)");

    const cx = W / 2, cy = H / 2 + 25;
    ctx.save();

    // Back halves of 3D magnetic field rings
    for (let k = 1; k <= 3; k++) {
      const rx = 110 + k * 58;
      const ry = 36 + k * 20;
      ctx.strokeStyle = "rgba(56, 189, 248, 0.38)";
      ctx.lineWidth = 3.5;
      ctx.beginPath();
      ctx.ellipse(cx - 25, cy - 20, rx, ry, 0, Math.PI, Math.PI * 2);
      ctx.stroke();
    }

    // Draw transparent 3D Right Hand holding copper rod
    if (imgRH && imgRH.complete && imgRH.naturalWidth > 0) {
      const size = Math.min(W * 0.72, H * 0.78);
      ctx.drawImage(imgRH, cx - size * 0.44, cy - size * 0.50, size, size);
    }

    // Front halves of 3D magnetic field rings (bright cyan + animated particle)
    for (let k = 1; k <= 3; k++) {
      const rx = 110 + k * 58;
      const ry = 36 + k * 20;
      ctx.strokeStyle = k === 1 ? "#22d3ee" : "#38bdf8";
      ctx.lineWidth = 4.5;
      ctx.beginPath();
      ctx.ellipse(cx - 25, cy - 20, rx, ry, 0, 0, Math.PI);
      ctx.stroke();

      const a = (t * 2.2 + k * 1.4) % Math.PI;
      const px = (cx - 25) + rx * Math.cos(a);
      const py = (cy - 20) + ry * Math.sin(a);
      drawCirclePoint(ctx, px, py, 6, "#facc15", t);
    }

    drawArrow(ctx, cx - 105, cy - 75, cx - 105, cy - 165, "#4ade80", 5, "Thumb: Current (I)", cx - 185, cy - 125);
    drawArrow(ctx, cx + 115, cy + 45, cx + 180, cy + 25, "#38bdf8", 4, "Fingers: Field (B)", cx + 195, cy + 68);
    ctx.restore();
  }

  function drawCircularLoop(ctx, W, H, t, opts) {
    drawHeader(ctx, W, "12.2.3 Circular Loop (Activity 12.6, Fig. 12.8)", "Straight & Uniform at Centre  |  n Turns → n × Field");
    const cx = W / 2, cy = H / 2 + 20;
    ctx.save();

    // Horizontal cardboard
    ctx.fillStyle = "rgba(51, 65, 85, 0.5)";
    ctx.strokeStyle = "#94a3b8";
    ctx.lineWidth = 2;
    ctx.beginPath();
    ctx.moveTo(cx - 260, cy + 60);
    ctx.lineTo(cx - 170, cy - 45);
    ctx.lineTo(cx + 260, cy - 45);
    ctx.lineTo(cx + 170, cy + 60);
    ctx.closePath();
    ctx.fill();
    ctx.stroke();

    // Circular copper coil
    ctx.strokeStyle = "#f97316";
    ctx.lineWidth = 10;
    ctx.beginPath();
    ctx.ellipse(cx, cy - 15, 115, 130, 0, 0, Math.PI * 2);
    ctx.stroke();

    // Concentric loops around left & right legs + straight line through centre
    for (let r = 30; r <= 80; r += 25) {
      ctx.strokeStyle = "#38bdf8";
      ctx.lineWidth = 2.5;
      ctx.beginPath(); ctx.ellipse(cx - 115, cy + 5, r, r * 0.45, 0, 0, Math.PI * 2); ctx.stroke();
      ctx.beginPath(); ctx.ellipse(cx + 115, cy + 5, r, r * 0.45, 0, 0, Math.PI * 2); ctx.stroke();
    }
    // Straight center field lines
    for (let dx = -28; dx <= 28; dx += 28) {
      drawArrow(ctx, cx + dx, cy + 95, cx + dx, cy - 105, "#22d3ee", 3);
    }
    drawCirclePoint(ctx, cx, cy - 5, 10, "#facc15", t);

    ctx.fillStyle = "#fde047";
    ctx.font = "700 18px system-ui, sans-serif";
    ctx.textAlign = "center";
    ctx.fillText("Centre: Straight Parallel Lines (All sections add up!)", cx, H - 28);
    ctx.restore();
  }

  function drawSolenoid(ctx, W, H, t, opts) {
    const isEM = (opts.focus === "electromagnet");
    drawHeader(ctx, W, isEM ? "Electromagnet: Soft Iron Core in Solenoid (Fig. 12.11)" : "12.2.4 Solenoid Magnetic Field (Fig. 12.10)",
      "Uniform Parallel Field Inside  |  Acts Like Bar Magnet");
    const cx = W / 2, cy = H / 2 + 15;
    ctx.save();

    // Soft iron core if electromagnet
    if (isEM) {
      const grad = ctx.createLinearGradient(cx - 150, cy - 34, cx - 150, cy + 34);
      grad.addColorStop(0, "#cbd5e1"); grad.addColorStop(0.5, "#64748b"); grad.addColorStop(1, "#334155");
      ctx.fillStyle = grad;
      ctx.fillRect(cx - 165, cy - 34, 330, 68);
      ctx.fillStyle = "#fff";
      ctx.font = "800 17px system-ui, sans-serif";
      ctx.textAlign = "center";
      ctx.fillText("SOFT IRON CORE", cx, cy + 6);
    } else {
      // Uniform parallel lines inside
      for (let dy = -22; dy <= 22; dy += 22) {
        drawArrow(ctx, cx - 160, cy + dy, cx + 160, cy + dy, "#22d3ee", 3);
      }
    }

    // Outer loops
    ctx.strokeStyle = "#38bdf8";
    ctx.lineWidth = 2.5;
    for (let k = 1; k <= 2; k++) {
      ctx.beginPath(); ctx.ellipse(cx, cy - 75 - k * 28, 200 + k * 25, 45 + k * 20, 0, Math.PI, 0); ctx.stroke();
      ctx.beginPath(); ctx.ellipse(cx, cy + 75 + k * 28, 200 + k * 25, 45 + k * 20, 0, 0, Math.PI); ctx.stroke();
    }

    // Helical copper turns
    ctx.strokeStyle = "#f97316";
    ctx.lineWidth = 6;
    for (let i = -5; i <= 5; i++) {
      const x = cx + i * 26;
      ctx.beginPath();
      ctx.ellipse(x, cy, 12, 46, 0, -Math.PI / 2, Math.PI / 2);
      ctx.stroke();
    }

    ctx.fillStyle = "#f87171"; ctx.font = "900 24px system-ui, sans-serif"; ctx.fillText("N", cx - 190, cy + 8);
    ctx.fillStyle = "#60a5fa"; ctx.fillText("S", cx + 190, cy + 8);
    ctx.restore();
  }

  function drawFlemingsLeftHand3D(ctx, W, H, t, opts) {
    const isEx = (opts.focus === "example");
    drawHeader(ctx, W, isEx ? "Example 12.2: Electron vs Current Direction" : "12.3 Fleming's Left-Hand Rule & Activity 12.7",
      "Thumb = Force/Motion ↑  |  Forefinger = Field →  |  Middle = Current");

    const cx = W / 2, cy = H / 2 + 25;
    ctx.save();

    // Draw transparent 3D Left Hand
    if (imgLH && imgLH.complete && imgLH.naturalWidth > 0) {
      const size = Math.min(W * 0.68, H * 0.74);
      ctx.drawImage(imgLH, cx - size * 0.42, cy - size * 0.46, size, size);
    }

    // Glowing orthogonal arrows matching the 3D hand pose
    drawArrow(ctx, cx - 22, cy - 85, cx - 22, cy - 185, "#4ade80", 6, "FORCE (Thumb) ↑", cx - 22, cy - 198);
    drawArrow(ctx, cx + 105, cy - 22, cx + 225, cy - 22, "#38bdf8", 6, "FIELD (Forefinger) →", cx + 175, cy - 45);
    drawArrow(ctx, cx + 98, cy + 38, cx + 215, cy + 38, "#facc15", 6, "CURRENT (Middle)", cx + 170, cy + 68);

    // Mini Activity 12.7 indicator on bottom left
    const swing = Math.sin(t * 2.5) * 18;
    ctx.fillStyle = "rgba(15, 23, 42, 0.85)";
    ctx.strokeStyle = "#475569";
    ctx.lineWidth = 2;
    ctx.fillRect(24, H - 145, 195, 120);
    ctx.strokeRect(24, H - 145, 195, 120);
    ctx.fillStyle = "#cbd5e1";
    ctx.font = "700 13px system-ui, sans-serif";
    ctx.textAlign = "left";
    ctx.fillText(isEx ? "Ex 12.2: Electron ↓" : "Activity 12.7: Rod AB", 36, H - 122);
    ctx.fillStyle = "#facc15";
    ctx.fillText(isEx ? "Current I ↑ (Opposite)" : "Kick Left ↔ Right", 36, H - 100);
    ctx.strokeStyle = "#94a3b8";
    ctx.lineWidth = 6;
    ctx.beginPath(); ctx.moveTo(85 + swing, H - 55); ctx.lineTo(165 + swing, H - 55); ctx.stroke();
    drawCirclePoint(ctx, 125 + swing, H - 55, 7, "#ef4444", t);

    ctx.restore();
  }

  function drawMRI(ctx, W, H, t, opts) {
    drawHeader(ctx, W, "More to Know! Magnetism in Medicine (MRI)", "Weak Ion Currents → Magnetic Fields in Heart & Brain");
    const cx = W / 2, cy = H / 2 + 20;
    ctx.save();

    // MRI gantry rings
    for (let k = 0; k < 4; k++) {
      const r = 95 + k * 28;
      ctx.strokeStyle = k % 2 === 0 ? "#38bdf8" : "#a855f7";
      ctx.lineWidth = 4;
      ctx.beginPath();
      ctx.arc(cx, cy, r, 0, Math.PI * 2);
      ctx.stroke();
    }
    // Scanning beam
    const scanY = cy - 75 + ((t * 70) % 150);
    ctx.strokeStyle = "#4ade80";
    ctx.lineWidth = 3;
    ctx.beginPath(); ctx.moveTo(cx - 90, scanY); ctx.lineTo(cx + 90, scanY); ctx.stroke();

    // Heart & Brain icons inside
    ctx.fillStyle = "#f43f5e";
    ctx.font = "800 22px system-ui, sans-serif";
    ctx.textAlign = "center";
    ctx.fillText("HEART & BRAIN", cx, cy - 10);
    ctx.fillStyle = "#e2e8f0";
    ctx.font = "700 16px system-ui, sans-serif";
    ctx.fillText("MRI Diagnosis", cx, cy + 20);
    drawCirclePoint(ctx, cx, cy - 45, 8, "#facc15", t);

    ctx.fillStyle = "#cbd5e1";
    ctx.fillText("Nerve impulse field ≈ 1 billionth of Earth's magnetic field!", cx, H - 30);
    ctx.restore();
  }

  function drawDomesticCircuit(ctx, W, H, t, opts) {
    const focus = opts.focus || "normal";
    drawHeader(ctx, W, "12.4 Domestic Electric Circuits (Fig. 12.15)", "220 V, 50 Hz AC  |  Red: Live  |  Black: Neutral  |  Green: Earth");
    const cx = W / 2, cy = H / 2 + 20;
    ctx.save();

    const yE = cy - 95, yL = cy - 35, yN = cy + 35;
    const xStart = 55, xEnd = W - 55;

    // Green Earth Wire
    ctx.strokeStyle = "#22c55e";
    ctx.lineWidth = 4.5;
    ctx.beginPath(); ctx.moveTo(xStart, yE); ctx.lineTo(xEnd - 40, yE); ctx.stroke();

    // Red Live Wire
    ctx.strokeStyle = "#ef4444";
    ctx.lineWidth = 5;
    ctx.beginPath(); ctx.moveTo(xStart, yL); ctx.lineTo(xEnd - 40, yL); ctx.stroke();

    // Gray/Slate Neutral Wire (visible on pure black)
    ctx.strokeStyle = "#94a3b8";
    ctx.lineWidth = 5;
    ctx.beginPath(); ctx.moveTo(xStart, yN); ctx.lineTo(xEnd - 40, yN); ctx.stroke();

    // Labels on left
    ctx.font = "700 14px system-ui, sans-serif";
    ctx.textAlign = "left";
    ctx.fillStyle = "#4ade80"; ctx.fillText("Earth (Green)", xStart, yE - 10);
    ctx.fillStyle = "#f87171"; ctx.fillText("Live 220V (Red)", xStart, yL - 10);
    ctx.fillStyle = "#cbd5e1"; ctx.fillText("Neutral 0V (Black)", xStart, yN + 20);

    // Fuse Box
    const fx = xStart + 135;
    ctx.fillStyle = "#0f172a";
    ctx.strokeStyle = "#facc15";
    ctx.lineWidth = 2.5;
    ctx.fillRect(fx - 30, yL - 22, 60, 44);
    ctx.strokeRect(fx - 30, yL - 22, 60, 44);
    if (focus === "fault" && Math.sin(t * 6) > 0) {
      ctx.fillStyle = "#ef4444";
      ctx.textAlign = "center";
      ctx.fillText("MELT!", fx, yL + 5);
      drawCirclePoint(ctx, fx, yL, 14, "#f97316", t);
    } else {
      ctx.strokeStyle = "#fde047";
      ctx.beginPath(); ctx.moveTo(fx - 20, yL); ctx.lineTo(fx + 20, yL); ctx.stroke();
      ctx.fillStyle = "#fde047";
      ctx.textAlign = "center";
      ctx.fillText("Fuse", fx, yL - 28);
    }

    // Meter Box
    const mx = fx + 100;
    ctx.fillStyle = "#0f172a";
    ctx.strokeStyle = "#38bdf8";
    ctx.fillRect(mx - 34, yL - 24, 68, 92);
    ctx.strokeRect(mx - 34, yL - 24, 68, 92);
    ctx.fillStyle = "#38bdf8";
    ctx.fillText("Meter", mx, yL + 26);

    // Parallel Sockets (15A & 5A)
    const sx1 = mx + 135, sx2 = mx + 255;
    for (const [sx, lbl] of [[sx1, "15A Geyser"], [sx2, "5A Bulb"]]) {
      ctx.strokeStyle = "#e2e8f0";
      ctx.lineWidth = 2;
      ctx.beginPath(); ctx.arc(sx, yN + 55, 22, 0, Math.PI * 2); ctx.stroke();
      // Wires down to socket
      ctx.strokeStyle = "#22c55e"; ctx.beginPath(); ctx.moveTo(sx, yE); ctx.lineTo(sx, yN + 42); ctx.stroke();
      ctx.strokeStyle = "#ef4444"; ctx.beginPath(); ctx.moveTo(sx - 10, yL); ctx.lineTo(sx - 10, yN + 58); ctx.stroke();
      ctx.strokeStyle = "#94a3b8"; ctx.beginPath(); ctx.moveTo(sx + 10, yN); ctx.lineTo(sx + 10, yN + 58); ctx.stroke();
      ctx.fillStyle = "#facc15";
      ctx.fillText(lbl, sx, yN + 96);
    }

    if (focus === "fault") {
      drawCirclePoint(ctx, sx1 - 10, yL + 35, 12, "#ef4444", t);
      ctx.fillStyle = "#fb7185";
      ctx.font = "800 18px system-ui, sans-serif";
      ctx.fillText("Short-Circuit / Overload → Current Spikes → Fuse Melts!", cx, H - 24);
    } else {
      drawFlowParticles(ctx, [[xStart, yL], [xEnd - 40, yL]], t, "#facc15", 10);
    }
    ctx.restore();
  }

  const SCENES = {
    oersted_deflection: drawOersted,
    bar_magnet_field: drawBarMagnet,
    straight_wire_compass: drawStraightWire,
    right_hand_thumb_3d: drawRightHandThumb3D,
    circular_loop_coil: drawCircularLoop,
    solenoid_electromagnet: drawSolenoid,
    flemings_left_hand_3d: drawFlemingsLeftHand3D,
    mri_medicine: drawMRI,
    domestic_circuit: drawDomesticCircuit,
  };

  function draw(ctx, sceneName, vx, vy, vw, vh, prog, t, opts) {
    opts = opts || {};
    ctx.save();
    ctx.translate(vx || 0, vy || 0);
    ctx.beginPath();
    ctx.rect(0, 0, vw, vh);
    ctx.clip();
    ctx.fillStyle = "#000000";
    ctx.fillRect(0, 0, vw, vh);
    // Scale diagram to fit cleanly inside viewport (reference 840x520)
    const refW = 840, refH = 520;
    const sc = Math.min(vw / refW, vh / refH);
    const ox = (vw - refW * sc) / 2;
    const oy = (vh - refH * sc) / 2;
    ctx.save();
    ctx.translate(ox, oy);
    ctx.scale(sc, sc);
    const fn = SCENES[sceneName] || drawBarMagnet;
    fn(ctx, refW, refH, t || 0, opts);
    ctx.restore();

    if (!opts.skipWatermark) {
      ctx.save();
      ctx.globalAlpha = 0.08;
      ctx.fillStyle = "#ffffff";
      ctx.font = "700 28px system-ui, sans-serif";
      ctx.textAlign = "center";
      ctx.fillText("j h a d e k a r t i k", vw / 2, vh / 2);
      ctx.restore();
    }
    ctx.restore();
  }

  root.CH12_MAGNETISM = { draw, drawCirclePoint, SCENES: Object.keys(SCENES) };
})(typeof window !== "undefined" ? window : globalThis);
'''

out = JS_BODY.replace("__RH_B64__", rh_b64).replace("__LH_B64__", lh_b64)
target = ROOT / "videos" / "physics_ch12_part1_magnetism_concepts_16x9" / "physics_ch12_magnetism.js"
target.write_text(out)
print(f"Wrote {target} ({len(out)} bytes)")
