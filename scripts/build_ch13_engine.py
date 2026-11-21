#!/usr/bin/env python3
"""Builds science_ch13_environment.js with embedded transparent 3D sprites."""
import base64
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
SPRITE_DIR = ROOT / "assets" / "ch13_named"

sprites = {}
for p in sorted(SPRITE_DIR.glob("*.png")):
    sprites[p.stem] = base64.b64encode(p.read_bytes()).decode("ascii")

JS_BODY = r'''// Interactive 2D + 3D Sprite Engine for Class 10 Science Chapter 13: Our Environment
(function (root) {
  "use strict";

  const SPRITE_B64 = __SPRITES_JSON__;
  const IMGS = {};
  if (typeof Image !== "undefined") {
    for (const [k, b64] of Object.entries(SPRITE_B64)) {
      const im = new Image();
      im.src = "data:image/png;base64," + b64;
      IMGS[k] = im;
    }
  }

  function drawSprite(ctx, name, cx, cy, maxW, maxH, bobAmp, t) {
    const im = IMGS[name];
    if (!im || !im.complete || !im.naturalWidth) return;
    const sc = Math.min(maxW / im.naturalWidth, maxH / im.naturalHeight);
    const w = im.naturalWidth * sc;
    const h = im.naturalHeight * sc;
    const dy = bobAmp ? Math.sin((t || 0) * 2.2 + cx * 0.01) * bobAmp : 0;
    ctx.drawImage(im, cx - w / 2, cy - h / 2 + dy, w, h);
  }

  function drawCirclePoint(ctx, x, y, r, color, t) {
    const pulse = 1 + 0.32 * Math.sin((t || 0) * 5);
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

  function drawHeader(ctx, W, title, sub) {
    ctx.save();
    ctx.fillStyle = "#38bdf8";
    ctx.font = "800 25px system-ui, -apple-system, sans-serif";
    ctx.textAlign = "center";
    ctx.fillText(title, W / 2, 38);
    if (sub) {
      ctx.fillStyle = "#cbd5e1";
      ctx.font = "600 16px system-ui, -apple-system, sans-serif";
      ctx.fillText(sub, W / 2, 64);
    }
    ctx.restore();
  }

  function drawEcosystem(ctx, W, H, t) {
    drawHeader(ctx, W, "13.1 Ecosystem: Biotic + Abiotic Components", "Natural (Forest, Pond)  |  Human-Made / Artificial (Garden, Aquarium)");
    drawSprite(ctx, "forest", 130, 185, 220, 175, 4, t);
    drawSprite(ctx, "pond", 365, 185, 220, 175, 4, t);
    drawSprite(ctx, "garden", 605, 185, 210, 175, 4, t);
    drawSprite(ctx, "aquarium", 190, 385, 240, 185, 5, t);
    drawSprite(ctx, "abiotic", 590, 385, 340, 185, 4, t);

    ctx.save();
    ctx.font = "800 16px system-ui, sans-serif";
    ctx.textAlign = "center";
    ctx.fillStyle = "#4ade80";
    ctx.fillText("Natural Ecosystems", 245, 282);
    ctx.fillStyle = "#facc15";
    ctx.fillText("Artificial (Garden & Aquarium)", 605, 282);
    ctx.fillStyle = "#38bdf8";
    ctx.fillText("Activity 13.1: Self-Sustaining Aquarium", 190, 492);
    ctx.fillStyle = "#f472b6";
    ctx.fillText("Abiotic: Sun, Water, Soil, Wind, Minerals", 590, 492);
    ctx.restore();
  }

  function drawDecomposers(ctx, W, H, t) {
    drawHeader(ctx, W, "Producers, Consumers & Decomposers (Activity 13.2)", "Decomposers Break Dead Organic Matter → Simple Inorganic Nutrients");
    drawSprite(ctx, "energy_10pct", 240, 235, 390, 210, 4, t);
    drawSprite(ctx, "decomposers", 615, 225, 330, 175, 5, t);
    drawCirclePoint(ctx, 615, 225, 12, "#a855f7", t);

    ctx.save();
    ctx.textAlign = "center";
    ctx.font = "800 18px system-ui, sans-serif";
    ctx.fillStyle = "#4ade80";
    ctx.fillText("Producers (Photosynthesis) → Consumers", 240, 368);
    ctx.fillStyle = "#c084fc";
    ctx.fillText("Decomposers: Bacteria & Fungi", 615, 345);
    ctx.fillStyle = "#fde047";
    ctx.font = "700 16px system-ui, sans-serif";
    ctx.fillText("Natural Soil Replenishment & Garbage Breakdown!", W / 2, 465);
    ctx.restore();
  }

  function drawFoodChainsWebs(ctx, W, H, t) {
    drawHeader(ctx, W, "13.1.1 Food Chains, Trophic Levels & Food Web (Fig. 13.1–13.3)", "1st: Producers → 2nd: Herbivores → 3rd: Small Carnivores → 4th: Top");
    drawSprite(ctx, "trophic_pyramid", 160, 290, 260, 290, 4, t);
    drawSprite(ctx, "food_chains", 445, 215, 320, 195, 3, t);
    drawSprite(ctx, "food_web", 625, 390, 330, 220, 4, t);
    drawCirclePoint(ctx, 160, 290 + Math.sin(t * 2) * 55, 8, "#facc15", t);

    ctx.save();
    ctx.textAlign = "center";
    ctx.font = "800 16px system-ui, sans-serif";
    ctx.fillStyle = "#4ade80"; ctx.fillText("Trophic Pyramid", 160, 465);
    ctx.fillStyle = "#38bdf8"; ctx.fillText("Food Chains (3–4 Steps Max)", 445, 332);
    ctx.fillStyle = "#f472b6"; ctx.fillText("Branching Food Web", 625, 505);
    ctx.restore();
  }

  function drawEnergy10Pct(ctx, W, H, t) {
    drawHeader(ctx, W, "10% Energy Law & Unidirectional Flow (Fig. 13.4)", "1% Sunlight Captured by Plants  |  Only 10% Transfers Up Each Level!");
    drawSprite(ctx, "energy_10pct", 310, 275, 440, 250, 5, t);
    drawSprite(ctx, "trophic_pyramid", 675, 285, 250, 270, 4, t);

    // Animated 10% example box
    ctx.save();
    ctx.fillStyle = "rgba(15, 23, 42, 0.9)";
    ctx.strokeStyle = "#38bdf8";
    ctx.lineWidth = 2.5;
    ctx.fillRect(60, 422, 720, 74);
    ctx.strokeRect(60, 422, 720, 74);
    ctx.fillStyle = "#fde047";
    ctx.font = "800 20px system-ui, sans-serif";
    ctx.textAlign = "center";
    ctx.fillText("10,000 J (Plants)  →  1,000 J (Deer)  →  100 J (Tiger)  →  10 J", 420, 454);
    ctx.fillStyle = "#4ade80";
    ctx.font = "700 16px system-ui, sans-serif";
    ctx.fillText("UNIDIRECTIONAL FLOW: Energy NEVER reverts back to Sun or previous level!", 420, 482);
    ctx.restore();
  }

  function drawBioMagnification(ctx, W, H, t) {
    drawHeader(ctx, W, "Biological Magnification (Activity 13.3, p. 212)", "Non-Degradable Pesticides Accumulate & Multiply Up the Food Chain!");
    drawSprite(ctx, "bio_mag", 250, 285, 340, 300, 4, t);
    drawCirclePoint(ctx, 250, 175, 13, "#ef4444", t);

    ctx.save();
    const bars = [
      ["Top Level (Humans / Eagle)", 0.95, "#ef4444", "MAX Toxins!"],
      ["Secondary Consumers (Big Fish)", 0.65, "#f97316", "High ppm"],
      ["Primary Consumers (Small Fish)", 0.38, "#facc15", "Medium ppm"],
      ["Producers / Water (Pesticides)", 0.16, "#38bdf8", "Trace ppm"],
    ];
    bars.forEach(([lbl, frac, col, tag], i) => {
      const y = 165 + i * 78;
      ctx.fillStyle = "#e2e8f0";
      ctx.font = "700 16px system-ui, sans-serif";
      ctx.textAlign = "left";
      ctx.fillText(lbl, 450, y);
      ctx.fillStyle = "#1e293b";
      ctx.fillRect(450, y + 10, 320, 26);
      const w = 320 * frac * (0.9 + 0.1 * Math.sin(t * 3 + i));
      ctx.fillStyle = col;
      ctx.fillRect(450, y + 10, w, 26);
      ctx.fillStyle = "#fff";
      ctx.font = "800 14px system-ui, sans-serif";
      ctx.fillText(tag, 460, y + 28);
    });
    ctx.restore();
  }

  function drawOzoneCFC(ctx, W, H, t) {
    drawHeader(ctx, W, "13.2.1 Ozone Layer (O₃) & CFC Depletion (p. 213)", "O₂ + UV → O + O  |  O + O₂ → O₃  |  1987 UNEP Freeze on CFCs");
    drawSprite(ctx, "ozone_earth", 230, 295, 360, 290, 4, t);
    drawSprite(ctx, "o3_mol", 545, 185, 195, 135, 6, t);
    drawSprite(ctx, "cfc_o2", 645, 355, 290, 170, 5, t);
    drawCirclePoint(ctx, 210, 195, 10, "#facc15", t);

    ctx.save();
    ctx.textAlign = "center";
    ctx.font = "800 18px system-ui, sans-serif";
    ctx.fillStyle = "#38bdf8";
    ctx.fillText("O₃ Shield Blocks UV (Prevents Skin Cancer)", 230, 472);
    ctx.fillStyle = "#f43f5e";
    ctx.fillText("CFCs (Refrigerants & Fire Extinguishers) Deplete O₃", 620, 472);
    ctx.restore();
  }

  function drawWasteManagement(ctx, W, H, t) {
    drawHeader(ctx, W, "13.2.2 Managing Garbage & Disposable Cups (pp. 214–215)", "Biodegradable (Enzymes Break Down) vs Non-Biodegradable (Plastics Persist)");
    drawSprite(ctx, "waste_items", 420, 178, 720, 145, 3, t);
    drawSprite(ctx, "bins_3", 235, 365, 320, 165, 4, t);

    ctx.save();
    ctx.fillStyle = "rgba(15, 23, 42, 0.9)";
    ctx.strokeStyle = "#4ade80";
    ctx.lineWidth = 2.5;
    ctx.fillRect(435, 285, 365, 185);
    ctx.strokeRect(435, 285, 365, 185);
    ctx.textAlign = "left";
    ctx.font = "800 17px system-ui, sans-serif";
    ctx.fillStyle = "#4ade80"; ctx.fillText("Think It Over: Train Tea Cups", 455, 320);
    ctx.font = "700 15px system-ui, sans-serif";
    ctx.fillStyle = "#fb7185"; ctx.fillText("✗ Plastic Cups: Non-biodegradable!", 455, 355);
    ctx.fillStyle = "#facc15"; ctx.fillText("✗ Clay Kulhads: Lose fertile top-soil!", 455, 390);
    ctx.fillStyle = "#38bdf8"; ctx.fillText("✓ Paper Cups: Biodegradable & safe!", 455, 425);
    ctx.fillStyle = "#cbd5e1"; ctx.fillText("Enzymes are specific (Can't digest coal!)", 455, 456);
    ctx.restore();
  }

  const SCENES = {
    ecosystem_components: drawEcosystem,
    producers_consumers_decomposers: drawDecomposers,
    food_chains_webs: drawFoodChainsWebs,
    energy_10_percent: drawEnergy10Pct,
    biological_magnification: drawBioMagnification,
    ozone_layer_cfcs: drawOzoneCFC,
    waste_management: drawWasteManagement,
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

    const refW = 840, refH = 520;
    const sc = Math.min(vw / refW, vh / refH);
    const ox = (vw - refW * sc) / 2;
    const oy = (vh - refH * sc) / 2;
    ctx.save();
    ctx.translate(ox, oy);
    ctx.scale(sc, sc);
    const fn = SCENES[sceneName] || drawEcosystem;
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

  root.CH13_ENV = { draw, drawCirclePoint, SCENES: Object.keys(SCENES) };
})(typeof window !== "undefined" ? window : globalThis);
'''

out = JS_BODY.replace("__SPRITES_JSON__", json.dumps(sprites))
target = ROOT / "videos" / "science_ch13_our_environment_16x9" / "science_ch13_environment.js"
target.write_text(out)
print(f"Wrote {target} ({len(out)} bytes, {len(sprites)} sprites embedded)")
