#!/usr/bin/env python3
"""
Builds `videos/history_ch1_trial_nationalism_16x9/history_ch1_engine.js`
Self-contained 2D+3D Documentary Canvas Engine for Class 10 History Chapter 1:
The Rise of Nationalism in Europe (Section 1: 1789 - 1804 - 1815 - 1848).
"""
import base64
import os

OUT_DIR = "videos/history_ch1_trial_nationalism_16x9"
os.makedirs(OUT_DIR, exist_ok=True)


def b64_png(path):
    with open(path, "rb") as f:
        return "data:image/png;base64," + base64.b64encode(f.read()).decode("ascii")


SORRIEU_B64 = b64_png("assets/history_ch1/sorrieu_liberty_3d.png")
NAPOLEON_B64 = b64_png("assets/history_ch1/napoleon_code_3d.png")

ENGINE_JS = r"""// History Ch 1 (Section 1) — Cinematic 2D + 3D Documentary Engine
(function () {
  const ASSETS = {
    sorrieu: "__SORRIEU_B64__",
    napoleon: "__NAPOLEON_B64__"
  };

  const IMG_CACHE = {};
  Object.keys(ASSETS).forEach((k) => {
    const im = new Image();
    im.src = ASSETS[k];
    IMG_CACHE[k] = im;
  });

  function clamp(v, lo, hi) { return Math.max(lo, Math.min(hi, v)); }
  function easeOut(t) { t = clamp(t, 0, 1); return 1 - Math.pow(1 - t, 3); }

  function drawCirclePoint(ctx, x, y, label, sub, color, t, pulsePhase) {
    const p = 0.5 + 0.5 * Math.sin(t * 4.0 + (pulsePhase || 0));
    ctx.save();
    ctx.beginPath();
    ctx.arc(x, y, 8 + p * 7, 0, Math.PI * 2);
    ctx.strokeStyle = color;
    ctx.globalAlpha = 0.45 + 0.35 * p;
    ctx.lineWidth = 2;
    ctx.stroke();

    ctx.beginPath();
    ctx.arc(x, y, 4.5, 0, Math.PI * 2);
    ctx.fillStyle = color;
    ctx.globalAlpha = 1;
    ctx.fill();

    if (label) {
      ctx.font = '700 12.5px "Inter", sans-serif';
      const tw = ctx.measureText(label).width;
      const bw = Math.max(tw + 18, sub ? ctx.measureText(sub).width + 18 : 0);
      const bh = sub ? 38 : 24;
      const bx = x + 14;
      const by = y - bh / 2;
      ctx.fillStyle = 'rgba(15, 23, 42, 0.88)';
      ctx.strokeStyle = color;
      ctx.lineWidth = 1.4;
      ctx.beginPath();
      ctx.roundRect(bx, by, bw, bh, 6);
      ctx.fill();
      ctx.stroke();

      ctx.fillStyle = '#f8fafc';
      ctx.textAlign = 'left';
      ctx.textBaseline = 'middle';
      ctx.fillText(label, bx + 9, sub ? by + 13 : by + bh / 2);
      if (sub) {
        ctx.font = '500 10.5px "Inter", sans-serif';
        ctx.fillStyle = '#cbd5e1';
        ctx.fillText(sub, bx + 9, by + 28);
      }
    }
    ctx.restore();
  }

  function drawCard(ctx, x, y, w, h, title, body, accent, alpha) {
    ctx.save();
    ctx.globalAlpha = clamp(alpha, 0, 1);
    ctx.fillStyle = 'rgba(15, 23, 42, 0.85)';
    ctx.strokeStyle = accent || '#f59e0b';
    ctx.lineWidth = 1.6;
    ctx.beginPath();
    ctx.roundRect(x, y, w, h, 10);
    ctx.fill();
    ctx.stroke();

    ctx.fillStyle = accent || '#fbbf24';
    ctx.font = '700 13px "Inter", sans-serif';
    ctx.textAlign = 'left';
    ctx.textBaseline = 'top';
    ctx.fillText(title, x + 14, y + 11);

    ctx.fillStyle = '#e2e8f0';
    ctx.font = '500 12px "Inter", sans-serif';
    const lines = String(body || '').split('\n');
    lines.forEach((ln, idx) => {
      ctx.fillText(ln, x + 14, y + 32 + idx * 17);
    });
    ctx.restore();
  }

  function drawImageCentered(ctx, key, cx, cy, maxW, maxH, floatAmp, t, glowColor) {
    const im = IMG_CACHE[key];
    if (!im || !im.complete || !im.naturalWidth) return;
    const sc = Math.min(maxW / im.naturalWidth, maxH / im.naturalHeight);
    const dw = im.naturalWidth * sc;
    const dh = im.naturalHeight * sc;
    const dy = Math.sin(t * 1.5) * (floatAmp || 5);

    ctx.save();
    const grad = ctx.createRadialGradient(cx, cy, dw * 0.08, cx, cy, dw * 0.65);
    grad.addColorStop(0, glowColor || 'rgba(245, 158, 11, 0.22)');
    grad.addColorStop(1, 'rgba(0, 0, 0, 0)');
    ctx.fillStyle = grad;
    ctx.beginPath();
    ctx.arc(cx, cy, dw * 0.68, 0, Math.PI * 2);
    ctx.fill();

    ctx.drawImage(im, cx - dw / 2, cy - dh / 2 + dy, dw, dh);
    ctx.restore();
    return { x: cx - dw / 2, y: cy - dh / 2 + dy, w: dw, h: dh };
  }

  function drawTimelineBar(ctx, vx, vy, vw, activeYear, t) {
    const years = [
      { y: '1789', lbl: 'French Rev.' },
      { y: '1790s', lbl: 'Jacobin Armies' },
      { y: '1804', lbl: 'Napoleonic Code' },
      { y: '1813', lbl: 'Leipzig' },
      { y: '1815', lbl: 'Vienna' },
      { y: '1848', lbl: "Sorrieu's Dream" }
    ];
    const barY = vy + 18;
    const leftX = vx + 45;
    const rightX = vx + vw - 45;
    ctx.save();
    ctx.strokeStyle = 'rgba(255,255,255,0.18)';
    ctx.lineWidth = 3;
    ctx.beginPath();
    ctx.moveTo(leftX, barY);
    ctx.lineTo(rightX, barY);
    ctx.stroke();

    years.forEach((item, i) => {
      const px = leftX + (i / (years.length - 1)) * (rightX - leftX);
      const isActive = item.y === activeYear;
      ctx.beginPath();
      ctx.arc(px, barY, isActive ? 7 + Math.sin(t * 5) * 1.5 : 4.5, 0, Math.PI * 2);
      ctx.fillStyle = isActive ? '#fbbf24' : '#475569';
      ctx.fill();
      if (isActive) {
        ctx.strokeStyle = 'rgba(251, 191, 36, 0.45)';
        ctx.lineWidth = 6;
        ctx.stroke();
      }
      ctx.font = isActive ? '700 12px "Inter", sans-serif' : '500 11px "Inter", sans-serif';
      ctx.fillStyle = isActive ? '#fbbf24' : '#94a3b8';
      ctx.textAlign = 'center';
      ctx.fillText(item.y, px, barY - 12);
      ctx.font = '500 10px "Inter", sans-serif';
      ctx.fillStyle = isActive ? '#f8fafc' : '#64748b';
      ctx.fillText(item.lbl, px, barY + 17);
    });
    ctx.restore();
  }

  // Scene 1: Sorrieu's 1848 Utopian Vision
  function drawSorrieu1848(ctx, vx, vy, vw, vh, prog, t) {
    drawTimelineBar(ctx, vx, vy, vw, '1848', t);
    const cy = vy + vh * 0.56;
    const imgCx = vx + vw * 0.28;
    const box = drawImageCentered(ctx, 'sorrieu', imgCx, cy, vw * 0.44, vh * 0.78, 5, t, 'rgba(251, 191, 36, 0.24)');

    if (box) {
      drawCirclePoint(ctx, box.x + box.w * 0.31, box.y + box.h * 0.14, 'Torch of Enlightenment', 'Reason & Liberty', '#fbbf24', t, 0);
      drawCirclePoint(ctx, box.x + box.w * 0.67, box.y + box.h * 0.56, 'Charter of Rights', 'Citizen Freedoms', '#38bdf8', t, 1.5);
      drawCirclePoint(ctx, box.x + box.w * 0.25, box.y + box.h * 0.88, 'Shattered Absolutism', 'Fall of Monarchy', '#ef4444', t, 3.0);
    }

    // Right side: Procession of Nations + Key Terms
    const rx = vx + vw * 0.54;
    const rw = vw * 0.44;
    const p1 = easeOut(prog * 2.2);
    drawCard(
      ctx, rx, vy + 58, rw, 94,
      "FRÉDÉRIC SORRIEU (1848) — UTOPIAN VISION",
      "• Print: 'Democratic and Social Republics'\n• Utopian: Ideal society unlikely to exist in reality\n• Heavens: Christ, saints & angels = Fraternity",
      '#fbbf24', p1
    );

    const nations = [
      { flag: ['#2563eb', '#ffffff', '#dc2626'], name: '1. USA & Switzerland', note: 'Already Nation-States (past the statue)', col: '#10b981' },
      { flag: ['#1d4ed8', '#ffffff', '#dc2626'], name: '2. France (Tricolour)', note: 'Just reached the Statue of Liberty', col: '#38bdf8' },
      { flag: ['#111827', '#dc2626', '#facc15'], name: '3. Germany (Black-Red-Gold)', note: '1848 hope to unite into a democratic nation', col: '#f59e0b' },
      { flag: ['#7c3aed', '#ffffff', '#ef4444'], name: '4. Austria, Poland, Italy, England, Russia', note: 'Marching behind in distinct national costumes', col: '#c084fc' }
    ];
    nations.forEach((n, idx) => {
      const ny = vy + 166 + idx * 66;
      const np = easeOut((prog - 0.12 * idx) * 2.0);
      ctx.save();
      ctx.globalAlpha = clamp(np, 0, 1);
      ctx.fillStyle = 'rgba(15, 23, 42, 0.82)';
      ctx.strokeStyle = n.col;
      ctx.lineWidth = 1.3;
      ctx.beginPath();
      ctx.roundRect(rx, ny, rw, 56, 8);
      ctx.fill();
      ctx.stroke();

      // Mini tricolour flag
      n.flag.forEach((fc, fi) => {
        ctx.fillStyle = fc;
        ctx.fillRect(rx + 12 + fi * 9, ny + 14, 9, 26);
      });
      ctx.fillStyle = '#f8fafc';
      ctx.font = '700 12.5px "Inter", sans-serif';
      ctx.textAlign = 'left';
      ctx.fillText(n.name, rx + 50, ny + 22);
      ctx.fillStyle = '#cbd5e1';
      ctx.font = '500 11.5px "Inter", sans-serif';
      ctx.fillText(n.note, rx + 50, ny + 41);
      ctx.restore();
    });
  }

  // Scene 2: Ernst Renan (1882) & Plebiscite
  function drawRenanNation(ctx, vx, vy, vw, vh, prog, t) {
    drawTimelineBar(ctx, vx, vy, vw, '1848', t);
    const lx = vx + 26;
    const lw = vw * 0.44;
    const rx = vx + vw * 0.51;
    const rw = vw * 0.46;

    drawCard(
      ctx, lx, vy + 64, lw, 118,
      "ERNST RENAN (1882) — 'WHAT IS A NATION?'",
      "Sorbonne University Lecture:\nCriticised the idea that a nation is formed only\nby common language, race, religion, or territory.",
      '#38bdf8', 1
    );

    const myths = ['Common Language Alone', 'Same Race / Ethnicity', 'Single Religion', 'Physical Territory Only'];
    myths.forEach((m, i) => {
      const my = vy + 196 + i * 48;
      ctx.save();
      ctx.fillStyle = 'rgba(127, 29, 29, 0.35)';
      ctx.strokeStyle = '#ef4444';
      ctx.lineWidth = 1.2;
      ctx.beginPath();
      ctx.roundRect(lx, my, lw, 38, 7);
      ctx.fill();
      ctx.stroke();
      ctx.fillStyle = '#fca5a5';
      ctx.font = '700 13px "Inter", sans-serif';
      ctx.fillText('✕  NOT Enough: ' + m, lx + 14, my + 24);
      ctx.restore();
    });

    const pillars = [
      { t: '1. Shared Heroic Past & Glory', s: 'Common struggles, triumphs & sacrifices' },
      { t: '2. Common Will in the Present', s: 'Desire to live together & achieve great deeds' },
      { t: '3. "A Nation is a Daily Plebiscite"', s: 'Direct vote/consent of all people to accept or reject' },
      { t: '4. Guarantee of Liberty', s: 'Nations prevent one single law/master ruling the world' }
    ];
    pillars.forEach((p, i) => {
      const py = vy + 64 + i * 86;
      const al = easeOut((prog - i * 0.14) * 2.2);
      drawCard(ctx, rx, py, rw, 74, p.t, p.s, '#10b981', al);
    });
  }

  // Scene 3: French Revolution 1789 & Collective Identity
  function drawFrenchRev1789(ctx, vx, vy, vw, vh, prog, t) {
    drawTimelineBar(ctx, vx, vy, vw, '1789', t);
    // Top sovereignty transfer banner
    const bx = vx + 28, by = vy + 62, bw = vw - 56;
    ctx.save();
    ctx.fillStyle = 'rgba(127, 29, 29, 0.35)';
    ctx.strokeStyle = '#ef4444';
    ctx.beginPath();
    ctx.roundRect(bx, by, bw * 0.38, 66, 10);
    ctx.fill(); ctx.stroke();
    ctx.fillStyle = '#fecaca';
    ctx.font = '700 14px "Inter", sans-serif';
    ctx.textAlign = 'center';
    ctx.fillText('BEFORE 1789: ABSOLUTE MONARCHY', bx + bw * 0.19, by + 26);
    ctx.font = '500 12px "Inter", sans-serif';
    ctx.fillText('Sovereignty locked with the King', bx + bw * 0.19, by + 48);

    // Animated arrow
    const pulse = 0.5 + 0.5 * Math.sin(t * 5);
    ctx.strokeStyle = '#fbbf24';
    ctx.lineWidth = 4;
    ctx.beginPath();
    ctx.moveTo(bx + bw * 0.40, by + 33);
    ctx.lineTo(bx + bw * 0.58, by + 33);
    ctx.stroke();
    ctx.fillStyle = '#fbbf24';
    ctx.font = '700 12px "Inter", sans-serif';
    ctx.fillText('1789 TRANSFER', bx + bw * 0.49, by + 20 - pulse * 2);

    ctx.fillStyle = 'rgba(16, 185, 129, 0.22)';
    ctx.strokeStyle = '#10b981';
    ctx.lineWidth = 1.6;
    ctx.beginPath();
    ctx.roundRect(bx + bw * 0.60, by, bw * 0.40, 66, 10);
    ctx.fill(); ctx.stroke();
    ctx.fillStyle = '#a7f3d0';
    ctx.font = '700 14px "Inter", sans-serif';
    ctx.fillText('AFTER 1789: FRENCH CITIZENS', bx + bw * 0.80, by + 26);
    ctx.font = '500 12px "Inter", sans-serif';
    ctx.fillText('Citizens constitute the Nation & shape destiny', bx + bw * 0.80, by + 48);
    ctx.restore();

    // 6 Collective Identity Grid
    const steps = [
      { h: '1. La Patrie & Le Citoyen', b: 'Fatherland & Citizen — equal rights\nunder a single Constitution', c: '#38bdf8' },
      { h: '2. New Tricolour Flag', b: 'Replaced the old Royal Standard\n(Blue • White • Red)', c: '#f8fafc' },
      { h: '3. National Assembly', b: 'Estates General elected by active\ncitizens & renamed', c: '#fbbf24' },
      { h: '4. Hymns, Oaths & Martyrs', b: 'Composed & commemorated in the\nname of the Nation', c: '#f472b6' },
      { h: '5. Uniform Laws & Measures', b: 'Centralised administration; internal\ncustoms duties abolished', c: '#10b981' },
      { h: '6. Common Language + Export', b: 'Parisian French promoted; Jacobin\nclubs spread ideas abroad (1790s)', c: '#c084fc' }
    ];
    const colW = (bw - 24) / 3;
    const rowH = 112;
    steps.forEach((st, idx) => {
      const col = idx % 3;
      const row = Math.floor(idx / 3);
      const sx = bx + col * (colW + 12);
      const sy = by + 84 + row * (rowH + 14);
      const al = easeOut((prog - idx * 0.1) * 2.2);
      drawCard(ctx, sx, sy, colW, rowH, st.h, st.b, st.c, al);
    });
  }

  // Scene 4: Napoleonic Code (1804)
  function drawNapoleonCode1804(ctx, vx, vy, vw, vh, prog, t) {
    drawTimelineBar(ctx, vx, vy, vw, '1804', t);
    const imgCx = vx + vw * 0.29;
    const cy = vy + vh * 0.57;
    const box = drawImageCentered(ctx, 'napoleon', imgCx, cy, vw * 0.48, vh * 0.72, 4, t, 'rgba(245, 158, 11, 0.25)');
    if (box) {
      drawCirclePoint(ctx, box.x + box.w * 0.30, box.y + box.h * 0.56, 'Civil Code of 1804', 'Uniform Legal System', '#fbbf24', t, 0);
      drawCirclePoint(ctx, box.x + box.w * 0.62, box.y + box.h * 0.24, 'Equality Before Law', 'No Birth Privileges', '#38bdf8', t, 1.4);
      drawCirclePoint(ctx, box.x + box.w * 0.74, box.y + box.h * 0.80, 'Exported to Europe', 'Dutch, Swiss, Italy, Germany', '#10b981', t, 2.8);
    }

    const rx = vx + vw * 0.55;
    const rw = vw * 0.43;
    const reforms = [
      { t: '1. Legal Equality & Property', b: 'Abolished privileges based on birth;\nestablished equality before law & right to property', c: '#fbbf24' },
      { t: '2. End of Feudalism & Serfdom', b: 'Simplified administrative divisions; freed\npeasants from serfdom & manorial dues', c: '#10b981' },
      { t: '3. Guild Restrictions Removed', b: 'Towns opened for free trade; transport\nand communication systems improved', c: '#38bdf8' },
      { t: '4. Common Currency & Weights', b: 'Standardised weights, measures & a common\nnational currency boosted business & trade', c: '#c084fc' }
    ];
    reforms.forEach((rf, i) => {
      const ry = vy + 62 + i * 86;
      const al = easeOut((prog - i * 0.14) * 2.1);
      drawCard(ctx, rx, ry, rw, 76, rf.t, rf.b, rf.c, al);
    });
  }

  // Scene 5: 1813-1815 Mixed Reactions & Hostility
  function drawEurope1815Hostility(ctx, vx, vy, vw, vh, prog, t) {
    drawTimelineBar(ctx, vx, vy, vw, '1815', t);
    const lx = vx + 26;
    const lw = vw * 0.45;
    const rx = vx + vw * 0.50;
    const rw = vw * 0.47;

    drawCard(
      ctx, lx, vy + 64, lw, 130,
      "1790s–1815: INITIAL ENTHUSIASM",
      "• French armies welcomed as 'Harbingers of Liberty'\n  in Holland, Switzerland, Brussels, Mainz, Milan & Warsaw\n• Fig. 4 (Zweibrücken): Tree of Liberty planted\n  (ironic satire — French soldiers taking carts & harassing)",
      '#10b981', 1
    );

    drawCard(
      ctx, lx, vy + 210, lw, 145,
      "1813: COURIER OF RHINELAND (LEIPZIG)",
      "• After losing the Battle of Leipzig (1813),\n  Napoleon retreats back to France\n• Each letter dropping from his bag bears\n  the name of a territory he lost!",
      '#f59e0b', easeOut(prog * 1.8)
    );

    const warnings = [
      { t: '1. INCREASED TAXATION', b: 'Heavy taxes levied across conquered European regions\nto fund Napoleon\'s continuous wars' },
      { t: '2. STRICT CENSORSHIP', b: 'Freedom of press & speech crushed; no criticism\nof French rule allowed' },
      { t: '3. FORCED CONSCRIPTION', b: 'Local men forcefully drafted into French armies\nto conquer the rest of Europe' }
    ];
    warnings.forEach((w, i) => {
      const wy = vy + 64 + i * 100;
      const al = easeOut((prog - i * 0.15) * 2.0);
      drawCard(ctx, rx, wy, rw, 86, '⚠  ' + w.t, w.b, '#ef4444', al);
    });
  }

  // Compact right-pane visual for Q&A split-screen mode (vw < 700)
  function drawCompactRightQA(ctx, sceneName, vx, vy, vw, vh, prog, t) {
    if (sceneName === 'napoleon_code_1804') {
      drawImageCentered(ctx, 'napoleon', vx + vw * 0.5, vy + vh * 0.30, vw * 0.90, vh * 0.48, 4, t, 'rgba(245, 158, 11, 0.25)');
      const pills = [
        '1. Equality Before Law & No Birth Privileges',
        '2. Abolished Feudalism, Serfdom & Manorial Dues',
        '3. Guild Restrictions Removed + Better Transport',
        '4. Standardised Weights & Common Currency'
      ];
      pills.forEach((p, i) => {
        const py = vy + vh * 0.58 + i * 42;
        ctx.save();
        ctx.fillStyle = 'rgba(15, 23, 42, 0.88)';
        ctx.strokeStyle = '#fbbf24';
        ctx.lineWidth = 1.2;
        ctx.beginPath();
        ctx.roundRect(vx + 8, py, vw - 16, 34, 7);
        ctx.fill(); ctx.stroke();
        ctx.fillStyle = '#f8fafc';
        ctx.font = '600 11.5px "Inter", sans-serif';
        ctx.textAlign = 'left';
        ctx.textBaseline = 'middle';
        ctx.fillText(p, vx + 18, py + 17);
        ctx.restore();
      });
    } else {
      drawImageCentered(ctx, 'sorrieu', vx + vw * 0.5, vy + vh * 0.31, vw * 0.82, vh * 0.50, 4, t, 'rgba(56, 189, 248, 0.24)');
      const pills = [
        '1. La Patrie (Fatherland) & Le Citoyen (Citizen)',
        '2. New Tricolour Flag & Elected National Assembly',
        '3. New Hymns, Oaths & Martyrs Commemorated',
        '4. Uniform Laws, Weights & Parisian French'
      ];
      pills.forEach((p, i) => {
        const py = vy + vh * 0.58 + i * 42;
        ctx.save();
        ctx.fillStyle = 'rgba(15, 23, 42, 0.88)';
        ctx.strokeStyle = '#38bdf8';
        ctx.lineWidth = 1.2;
        ctx.beginPath();
        ctx.roundRect(vx + 8, py, vw - 16, 34, 7);
        ctx.fill(); ctx.stroke();
        ctx.fillStyle = '#f8fafc';
        ctx.font = '600 11.5px "Inter", sans-serif';
        ctx.textAlign = 'left';
        ctx.textBaseline = 'middle';
        ctx.fillText(p, vx + 18, py + 17);
        ctx.restore();
      });
    }
  }

  window.HIST_CH1 = {
    draw: function (ctx, sceneName, vx, vy, vw, vh, prog, t, opts) {
      opts = opts || {};
      ctx.save();
      if (vw < 700) {
        drawCompactRightQA(ctx, sceneName, vx, vy, vw, vh, prog, t);
      } else if (sceneName === 'sorrieu_1848_dream') {
        drawSorrieu1848(ctx, vx, vy, vw, vh, prog, t);
      } else if (sceneName === 'renan_nation_plebiscite') {
        drawRenanNation(ctx, vx, vy, vw, vh, prog, t);
      } else if (sceneName === 'french_rev_1789') {
        drawFrenchRev1789(ctx, vx, vy, vw, vh, prog, t);
      } else if (sceneName === 'napoleon_code_1804') {
        drawNapoleonCode1804(ctx, vx, vy, vw, vh, prog, t);
      } else if (sceneName === 'europe_1815_hostility') {
        drawEurope1815Hostility(ctx, vx, vy, vw, vh, prog, t);
      } else {
        drawSorrieu1848(ctx, vx, vy, vw, vh, prog, t);
      }
      ctx.restore();
    }
  };
})();
"""

out_js = ENGINE_JS.replace("__SORRIEU_B64__", SORRIEU_B64).replace("__NAPOLEON_B64__", NAPOLEON_B64)
out_path = os.path.join(OUT_DIR, "history_ch1_engine.js")
with open(out_path, "w") as f:
    f.write(out_js)

print(f"Wrote {out_path} ({os.path.getsize(out_path):,} bytes)")
