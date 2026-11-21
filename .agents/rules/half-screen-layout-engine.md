# Mandatory Half-Screen Layout & Zero-Overlap Engine Standard

> [!CAUTION]
> **NEVER write a custom `renderSlide` text/diagram loop from scratch.**
> Every unit (Class 1–10, HCF & LCM, and all future chapters) MUST use the locked half-screen layout engine in `scripts/shared_board_layout.js` (derived from the proven Unit 3 engine + strict `ctx.clip()` panel isolation).

## 1. Strict Screen Geometry (`1280×720` Logical → `1920×1080` Render)
- **Top Bar:** `y = 0..46` (Left: Course/Chapter title; Right: Section badge + Mode Pill).
- **Left Handwriting Panel:** `x = 28..706` (`leftMaxW = 678px`), `y = 64..702`.
- **Vertical Dashed Divider:** `x = 724` (`y = 58..706`).
- **Right Diagram Panel:** `x = 742..1256` (`rw = 514px`), `y = 62..698` (`rh = 636px`).

## 2. Mandatory Left-Panel Text Rules (Zero Overflow Across `x = 724`)
1. **Word-Wrap Every Text Element (`wrapLines`):**
   - `s.title` MUST wrap inside `leftMaxW` (`21px` bold `Kalam`).
   - `s.q` MUST wrap inside `leftMaxW` (`15.5px` `Kalam`).
   - Every row `r.txt` MUST wrap inside `leftMaxW - tagW - 8`, where `tagW = Math.max(78, Math.ceil(ctx.measureText(r.tag).width + 14))`.
2. **Auto-Shrink Loop (`20 → 19 → 18 → 17 → 16 → 15px`):**
   - Automatically measure all wrapped rows and shrink font size down to `15px` (and gap `10 → 6px` if needed) so all rows fit cleanly above `y = 702`.
   - If even `15px` overflows `y = 702`, **split the question across 2 slides** during the pre-render audit.
3. **Hard `ctx.clip()` Guard:**
   - Wrap the entire left panel in `ctx.save(); ctx.beginPath(); ctx.rect(0, 48, 718, H - 48); ctx.clip(); ... ctx.restore();` so **zero pixels** can ever cross `x = 724`.

## 3. Mandatory Right-Panel Diagram Rules (Full-Scale, Never Floating Small)
1. **Full-Board-to-Right-Panel (`fullToSide`) Hook Scaling:**
   - When `hookEnd > 0`:
     `rx = lerp(90, 742, sideFrac)`, `ry = 62`, `rw = lerp(1100, 514, sideFrac)`, `rh = lerp(622, 636, sideFrac)`.
   - Diagrams MUST scale and center dynamically using `rx, ry, rw, rh` (`cx = rx + rw / 2`, `cy = ry + rh / 2`) — never hardcoded small offsets that float awkwardly in the middle.
2. **Diagram Title Wrapping & Hard `ctx.clip()` Guard:**
   - Wrap every diagram header/title inside `rw - 20` using `wrapLines` — never draw an unwrapped wide title centered at `cx` that spills past `x = 742`.
   - Wrap `renderDiagram(...)` inside `ctx.save(); ctx.beginPath(); ctx.rect(rx - 4, ry - 4, rw + 8, rh + 8); ctx.clip(); ... ctx.restore();` so **no diagram label or shape can ever cross `x = 724`**.

## 4. Automated Pre-Render Layout Gate (Hard Stop)
Before rendering any video:
1. Run `node --check story.js`.
2. Render stills (`--stills`) and inspect sample frames via `read_file` to verify **0px overlap** across `x = 724` and **full-scale diagram fill** inside `x = 742..1256`.


---

## 5. Mandatory `9:16` Vertical Shorts Layout (Visual STRICTLY TOP, Solving STRICTLY BOTTOM)
> [!CAUTION]
> **NEVER put solving on top and visual on bottom, and NEVER overlap text over the visual in `9:16` Shorts!**
- **TOP ZONE (`y = 8% .. 48%`):** Dedicated **Visual / 3D Diagram / Animation Area** (clipped cleanly inside the top half, `0px` overlap with solving text).
- **HORIZONTAL DIVIDER (`y = 49%`):** Subtle dashed divider separating Visual (Top) from Solving (Bottom).
- **BOTTOM ZONE (`y = 51% .. 88%`):** Dedicated **Step-by-Step Solving & `Kalam` Handwriting Area** with `wrapLines()`, auto-shrink, and `ctx.clip()` so solving never touches the top visual or bottom safe-zone captions.
- Always inspect a `9:16` still frame via `read_file` before rendering to verify **Visual = Top**, **Solving = Bottom**, and **0px overlap**.
