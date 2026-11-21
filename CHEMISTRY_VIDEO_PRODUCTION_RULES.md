# Class 10 Chemistry Video & Shorts Production Rules (Locked Standard)

All future Chemistry units (Chapters, Parts, and 9:16 Shorts) MUST strictly follow every rule below. This standard is derived from **Chapters 1–4 (`science_chapter1`–`science_chapter4` and `science_chapter3_metals_part1_remake_16x9`)**.

---

## 1. Visual Standard — Live 3D Lab Apparatus & Molecular Animations
- **FORBIDDEN**:
  - Static textbook scans, white-background pasted images, or unlabelled stick diagrams.
  - Floating bubbles or liquids escaping outside test tubes/beakers.
  - Unbalanced chemical equations or inline unformatted formulas where subscripts belong.
- **REQUIRED**:
  - **Live 3D Procedural Lab Apparatus** on the dark right-hand stage (`#050505` / `#0f172a` / `#111827`):
    - **3D Glassware & Stands**: Beakers, conical flasks, test tubes, delivery tubes, inverted gas jars, water troughs, retort stands, clamps, corks, and Bunsen burners with animated blue/orange flames.
    - **3D Physical Actions**: Properly pivoted 3D hammers striking downward (malleability), 3D knives cutting soft metals (Na/K), sandpaper polishing oxide layers, tongs holding Mg ribbon over flame, battery + switch + glowing bulb circuits (conductivity).
    - **3D Molecular & Atomic Visuals**: Radial-gradient 3D spheres (`draw3DSphere`) for atoms, ionic crystal lattices (`NaCl`), covalent electron-dot sharing (`CH₄`, `CO₂`, `H₂O`), and carbon allotropes (Diamond, Graphite, Fullerene).
    - **3D Reaction Effects**: Gas bubbles strictly clipped inside liquid boundaries, precipitate settling, litmus paper color shifts (red ↔ blue), pH scale gradients, and exothermic heat glow.
  - **Clean Balanced Chemical Equations**: Displayed prominently below or beside the apparatus with state symbols `(s)`, `(l)`, `(g)`, `(aq)`, proper subscripts (`H₂O`, `CO₂`, `CuSO₄`), and reaction conditions above arrows (`Δ`, `Sunlight`, `Conc. H₂SO₄`).

---

## 2. Complete NCERT Coverage & Part Splitting
- Extract every page of the NCERT chapter PDF using `scripts/extract_pdf_text.swift`.
- Split large Chemistry chapters into logical 20–30 min parts (e.g., Part 1: Properties & Activities, Part 2: Metallurgy/Compounds, Part 3: Exercises & Case Studies) OR one complete masterclass.
- Cover **every single NCERT Activity** (e.g., Activity 3.1–3.14), **every Figure**, **every Table**, **all in-text questions**, and **all end-of-chapter exercises**.
- Use real-life examples (e.g., rusting of iron gates, baking soda in kitchen, anodising of aluminum, soap micelles cleaning oil).

---

## 3. Canvas, Typography, Audio & Watermark
- **Canvas**: `1280x720` rendered in Playwright Chromium, upscaled to `1920x1080` (`30 fps`, `h264/aac`), ending with `subscribe.mov` via `scripts/append_outro.py`.
- **Shared Engine**: Reuse `head_js`, `shared_helpers_js`, `shared_chem_js`, `drawKineticKeywordBar`, and `tail_js` from `videos/science_chapter3_metals_part1_16x9/make_sci_ch3_part1_story.py`.
- **Audio**: Teacher (`en-IN-PrabhatNeural`) + Student (`en-IN-NeerajaNeural`) via `edge-tts`, mixed with `scripts/mix_lesson_audio.py` (whoosh, sizzle, bubbles, pop, chime, soft music bed).
- **Watermark**: Subtle centered `'j h a d e k a r t i k'` at low opacity (`0.045`–`0.17` depending on stage).
- **Thumbnail**: Always generate a `1280x720` (`16:9`) high-contrast Chemistry thumbnail (glowing 3D flasks/molecules + bold title + chapter badge) and pass `--thumbnail` on upload.

---

## 4. Pre-Render Inspection Checklist
1. Render stills across all activities/equations + `contact.png` grid.
2. Verify:
   - All chemical equations are balanced and formatted with subscripts.
   - Liquids, bubbles, and flames align accurately inside glassware/apparatus.
   - Zero overlapping labels or clipped right/bottom text.
   - Thumbnail exists and is verified visually.

---

## 5. Side-by-Side YouTube Shorts (9:16 Vertical, < 60s)
- **Side-by-Side Execution**: As soon as the long 1080p Chemistry video starts rendering in the background, immediately write, synthesize, render in parallel, and upload all 5–10 Chemistry Shorts so both long and short videos finish together.
- Extract 5–10 high-curiosity Chemistry hooks per chapter (e.g., *Why Sodium Explodes in Water*, *Pop Test for Hydrogen*, *Why Diamond is Hard & Graphite Conducts*, *How Soap Micelles Trap Dirt*).
- Keep each Short **strictly under 60.0s** (`45s–54s`) with kinetic captions, zoomed 3D apparatus/diagram centerpiece, and direct upload to YouTube as `#Shorts` linking back to the full lesson.

---

## 6. Folder Blueprint for Next Chemistry Chapter
```text
videos/science_chapterX_<topic>_partN_16x9/
  ├── chX_partN_data.py             # Beats, activities, equations, Q&A
  ├── make_sci_chX_partN_story.py   # Imports shared_chem_js + builds story.js
  ├── build_audio.py                # TTS + timings.json
  ├── stills/                       # contact.png & still checks
  ├── thumbnail_chX_partN.jpg       # 1280x720 YouTube thumbnail
  └── final_1080p.mp4               # Final 1080p video with outro
```
