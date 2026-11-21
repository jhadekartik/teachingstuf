---
description: Mandatory permanent standard for ALL educational video production, voiceover, handwriting sync, layout, diagrams, watermarks, thumbnails, and YouTube uploads in this workspace.
trigger: always_on
---

# Mandatory Video Production Standard (READ THIS FILE 2 TIMES BEFORE EVERY UNIT)

> [!CAUTION]
> **READ THIS ENTIRE FILE 2 TIMES BEFORE STARTING ANY NEW UNIT.**
> **ZERO-ERROR POLICY:** Even **ONE** error (skipped subpart, paired questions on 1 slide, reused diagram template, overlapping label, or missing textbook figure) = **FULL REGENERATION AGAIN** from scratch. Verify **3 TIMES** before rendering!

Whenever the user asks to create a new chapter/unit video, **STOP and check every rule below 2 times before writing any code or rendering**:

## 1. Mandatory Pre-Start Workflow (Checklist + PYQ Research First)
1. **Append-Only Rule File Protection:** Whenever updating this `.md` rule file, **NEVER delete or remove existing rules** — only append, strengthen, or clarify them.
2. **Read the entire uploaded NCERT/textbook PDF** (every page, example, Think & Reflect, activity, exercise, subpart, theorem, and summary) **without missing even a single dot**, because these videos shape students' futures and one missed detail or mistake can cost them exam marks.
3. **Dispatch PYQ Research Agent & Add Star (`★`) Priority:** Before presenting the checklist, send a `research` subagent to collect **Previous Year Questions (PYQs)** and high-weightage exam questions for the chapter/class. Mark all high-weightage textbook topics, formulas, and PYQs with a **Star (`★ IMPORTANT` / `★ PYQ`)** in the checklist and on the slides.
4. **Present the complete Checklist first** (matching the chapter's exact counts of topics, subtopics, worked examples, exercise sets, end-of-chapter questions, activities, formulas, and `★` PYQs) and **wait for user confirmation** before building or rendering.
5. Whenever the user says **"remember this"** or adds a correction, **immediately append it to this rule file** so it is never forgotten.

## 1A. Professor-Grade Teaching, Hooks, Live Cutting & 4K Visuals
1. **Think Like a Caring Maths Professor Teaching Kids:**
   - Teach patiently so even a student who hates or fears maths falls in love with it and understands every step deeply.
   - **Never Skip Explaining a Formula:** Even if you are applying the **same formula for the 10th time** in a chapter, explicitly state it aloud and write it on the board (*"Here we are using this formula: ..."*) so every student builds rock-solid exam habits.
2. **Engaging Hooks & Fun Middle Breaks (`faceless-shorts` Style):**
   - Open concepts with an intriguing **story hook / real-world puzzle** and weave **fun, relatable mini-moments in the middle** so students stay hooked from start to finish.
3. **Live Cutting, Folding & Step-by-Step Visuals:**
   - Whenever the textbook has a **paper-cutting, folding, or dissection activity** (or a visual proof), **animate the live cutting, folding, and moving pieces step by step** on screen — never just show static before/after shapes.
4. **Full Skills (`manimce`, `scientific-3d-visualization`, `anidoodle`) + 4K Transparent Blackboard Art:**
   - Actively use Manim, 2D + 3D visualization skills, and custom animations matched to each topic and question.
   - Whenever a custom object/illustration image is needed on the `#000000` blackboard, generate it in **4K with a transparent (or pure `#000000` seamless) background** so it sits naturally on the blackboard with zero card borders.

## 1B. MANDATORY PRE-RENDER QUALITY GATE (HARD STOP — NEVER SKIP)
Before generating TTS or rendering ANY video, run an automated check on all slide definitions and **DO NOT RENDER** unless ALL of the following pass:
1. **Long, Exam-Ready Step-by-Step Answers (Minimum 5 Rows Per Slide):**
   - **NEVER** use a 3-row (`GIVEN` / `METHOD` / `ANSWER`) condensed template!
   - Every numerical, example, and exercise slide MUST have **at least 5–7+ separate down-by-down rows**: `GIVEN` → `TO FIND` → `FORMULA` → `STEP 1 (Substitution)` → `STEP 2 (Calculation)` → `STEP 3 (if needed)` → `FINAL ANSWER (with Units & Concluding Line)`.
   - Every concept slide MUST have **at least 5 separate rows**: `IDEA` → `WHY IT WORKS` → `FORMULA / RULE` → `WORKED MINI-EXAMPLE` → `EXAM TIP`.
   - Split long multi-subpart questions across 2 dedicated slides instead of squeezing or skipping steps.
2. **Zero Repeated Generic Diagrams (Custom 3D / Question-Specific Art Every Time):**
   - **NEVER** reuse generic bar/box templates (`bar_model_dual`, `compound_bars`, etc.) across different questions or on consecutive slides.
   - Every single question must have its own **creative, story-matched 3D visual** (e.g., 10×10 3D grids, 3D buses, 3D coin stacks, 3D price tags, 3D water tanks, 3D scoreboards, 3D trees, 3D dials, 3D brick walls, 3D scales, 3D batteries, 3D train carriages, 3D pyramids) built with the actual numbers from that question.
3. **Full School-Grade Teachability:** Every voiceover line must explain *why* each step happens so a student can both **understand the concept** and **copy the exact solution in an exam for 100% marks**.

## 2. Voiceover & Audio Rules
- **Default Voice:** `en-IN-PrabhatNeural` (`RATE = "-3%"`) via `edge-tts` — **never** switch voices unless the user explicitly asks.
- **Silence Trimming:** Trim leading/trailing silence with `ffmpeg silenceremove` so speech starts immediately on pen onset.
- **Audio Vibe:**
  - **Concept / Summary slides:** Subtle documentary whoosh & soft chime cues.
  - **Problem-Solving / Exercise slides:** Calm, focused silent vibe (soft whoosh on page turn only, no distracting SFX during steps).

## 3. Live Writing-Voice Sync & Pen Size (CRITICAL)
- **Write WHILE Speaking (Never Print Before Reading):**
  - Never cap row writing duration at `3.0s`!
  - Use `dur = Math.max(0.45, (r.t1 - r.t0) * 0.92)` so handwriting + the small pointer dot (`r = 2.2`, `#fbbf24`) write **live in sync with the voiceover** from start to finish of every row.
- **Smaller, Crisp Pen & Font Size:**
  - Title handwriting: `22px` (`Kalam`, `#fbbf24`).
  - Subtitle / Question: `16px` (`Kalam`, `#94a3b8`).
  - Body handwriting & Numericals (`SZ`): start at `20px` (or `21px` for short numericals so numbers are bold and easy to read; auto-shrink down to `15px` only if needed, and split onto 2 slides rather than making numericals tiny).

## 4. Presentation Layout, Top Mode Pill & Half-Screen Split
- **Resolution:** Always render at `1920×1080` (`30fps`). Generate `cut.mp4` at `1920×1080` (`libopenh264`) and pass `--height 1080` to `ai-video-editor/scripts/render.py` so zero cropping occurs.
- **Top Bar (`y = 0..46`):**
  - Left: `CLASS <N> <SUBJECT> • CH <X> (PART <P>): <TOPIC>`
  - Right: Prominent **Mode Pill** (`CONCEPT` in emerald `#10b981`, `EXAMPLE` in sky `#38bdf8`, `EXERCISE` in amber `#f59e0b`, `ACTIVITY` in purple `#a855f7`, `SUMMARY` in gold `#fbbf24`) + section badge.
  - **Always** show `CONCEPT` at the top while explaining concepts!
- **Half-Screen Split:**
  - When a diagram/graph is present: Left panel (`x = 28..706`) for handwriting, dashed vertical divider at `x = 724`, Right panel (`x = 742..1256`) for the diagram/graph.
  - When no diagram is needed: full-width (`x = 28..1248`) for clean step-by-step solving.
  - **Full-Screen-to-Side Concept Diagram Animation:** On `CONCEPT` slides, first present and animate the 2D/3D diagram **full-screen** on the pure `#000000` board while introducing the visual idea, then smoothly transition it into the **right-hand panel (`x = 742..1256`)** as the step-by-step handwriting begins on the left.

## 5. NO Green Boxes, NO Yellow Boxes, NO Blue Cards, NO Card Boxes (STRICT)
- **NEVER** draw green boxes, yellow boxes (`drawPenBox`), blue gradient cards (`draw3DCard`), outlined text rectangles (`drawBrick`/`strokeRect`/`roundRect` around text), or rounded-rectangle card boxes around diagrams, formulas, steps, flowcharts, or final answers anywhere on the board (neither left panel nor right diagram panel!).
- **Write & Draw Directly on the Pure `#000000` Blackboard:** Only draw cell borders when the textbook object itself is a mathematical grid/pyramid (e.g., a Number Pyramid, Calendar Grid, or Shape Grid). For all other steps, timelines, tricks, and word problems, write `Kalam` text + draw arrows/illustrations **directly on `#000000`** with **zero** enclosing boxes or borders!
- Write **directly on the pure `#000000` black board** using clean color hierarchy:
  - Section/Step label: crisp uppercase `Inter` (`#38bdf8` for steps, `#fbbf24` for formula, `#34d399` for final answer).
  - Text: crisp `Kalam` handwriting (`#f8fafc` for steps, `#fde047` for formula, `#4ade80` for final answer).

## 6. Formula-First, 1-Question-Per-Slide & Full Exam-Ready Answers (MANDATORY)
- **1 Question = 1 Full Dedicated Slide (NEVER Bundle Questions, Even If Small):**
  - **NEVER** group multiple questions (`Q1–Q4`, `Q1–Q2`, etc.) onto a single slide. Every single Worked Example, Exercise question, and End-of-Chapter question — **even small/short ones** — MUST have its own dedicated full-page slide (or 2 slides if a long proof needs more room). Total video length is never an issue; clarity and full-mark step-by-step presentation come first.
- **Verbatim Question from PDF FIRST:**
  - Always read and display the **exact question statement from the uploaded PDF** on the board **before** writing the formula or starting the solution steps.
- **Full Exam-Ready Answer Format (Write to Score Full Marks):**
  - Every solution must be written completely as a student writes in an exam — **never** condensed 1-line summaries:
    - **Book-Exact Methods + Exam Paper Format:** Always solve using the exact methods taught in the NCERT book (e.g., Bar Models, Equivalent Fractions, Decimal Multiplication, Proportional Reasoning) alongside full exam-paper steps so students score 100% marks.
    - For **proofs**: **Given** → **To Prove** → **Construction** (if needed) → **Formula / Theorem** → **Step-by-Step Proof with Reasons in Brackets** (e.g., `(Alternate interior angles)`, `(SAS Congruence)`, `(CPCT)`).
    - For **numericals**: **Given** → **Formula** → **Every Substitution & Calculation Step** → **Final Answer with Units**.
- **Down-by-Down Vertical Layout (NEVER Side-by-Side):**
  - Write steps and subparts **one below another (down by down)**, never squeezed side-by-side on the same horizontal line (e.g., never put `(i) ...   (ii) ...` on the same row).

## 7. Diagrams, 3D Visuals, Graphs & Watermarks
- **Skills to Use (Multi-Skill Topic-Matched Pipeline & Merge):**
  - Do **not** force every diagram through one rigid template. For each topic, subject, and question, pick the clearest skill(s) from all installed tools and GitHub/workspace skill packs:
    - **`ai-video-editor` (`chalk-talk`, `clean-tech`, `data-story`, etc.):** Live voice-synced chalkboard solving & step-by-step exam proofs.
    - **`manimce-best-practices` / `manim-composer` / `manimgl-best-practices`:** Precision mathematical geometry, `ThreeDScene`, live cutting/dissection, angle/pie-sector animations, and algebraic transformations.
    - **`faceless-shorts` / `skills faceless`:** Engaging real-world hooks and fun middle story breaks.
    - **`scientific-3d-visualization` / `physics-chemistry-3d` / `anidoodle` / `huashu-art-motion` / `ncert-biology-animated-explainer`:** 3D real-world models, physics/chemistry/biology scenes, and custom motion graphics.
  - Render specialized clips in their best-fit skill(s) and **merge (`ffmpeg`)** them cleanly with the chalkboard segments into one unified `1920×1080` video.
- **Zero Text-Only Right Panels (Rich 3D/Visual Graphics on EVERY Slide):**
  - **NEVER** put a text-only `concept_steps` list in the right diagram panel. Every single slide (concepts, examples, and exercises) MUST feature a rich, custom animated visual or 3D-perspective graphic (e.g., 3D isometric area/volume blocks, extruded algebraic tiles, animated cut-and-move geometric proofs, 3D coin pyramids, interactive grid highlights) drawn directly on pure `#000000` with zero card/box borders.
- **Graphs:** Always follow `.agents/rules/maths-real-graph-paper.md` (**Real Graph Paper** style with minor/major grid, axes, and `(x, y)` table).
- **Diagrams (Custom Question-Specific Art Every Time — NEVER Repeat Generic Templates):** Draw crisp, accurate, **custom question-specific** vector/3D diagrams and illustrations for **every single question** (never reuse a generic `ratio_bars` or repeated template across different questions!). Make each question's visual fresh, distinct, and directly matched to the actual object/story in that question (e.g., scaled rectangles, lemonade glasses, brick walls, house floorplans, school buses, density cubes, acre grids, water taps, coins, tractors, etc.) directly on pure `#000000` with zero card boxes. **Even if no diagram is printed in the textbook, always add a custom animated visual/3D diagram on the right panel to help students visualise every concept and question.**
- **STRICT NO-USELESS-BARS RULE (Story-Matched Visuals or Ask User for Images):**
  - **NEVER** draw generic bar/column/box charts for questions that are **not** about bar graphs or frequency tables (e.g., never use bars for wrestlers' weights, natural numbers, or word problems). Only use bar charts when the question itself is a bar/frequency chart!
  - For real-world story questions (wrestlers, coconut trees, shoes, darts, maps, etc.), create a **true story-matched illustration/3D scene** (or generate a 4K transparent/`#000000` image, or **ask the user to generate and provide the image** before rendering).
- **Smooth Multi-Color 3D Visuals & Anti-Aliased Rendering:** Every diagram must use smooth, anti-aliased 3D shading, vibrant multi-color palettes (sky blue, emerald, amber, purple, gold, magenta), smooth beveled/extruded 3D solids, and fluid frame-by-frame motion — never flat or choppy shapes.
- **Fast RunPod GPU Parallel Batching (Don't Waste GPU Time):** Always run RunPod GPU renders in **2 parallel batches of 3 parts** (`Parts 1–3` concurrently at `--workers 16`, then `Parts 4–6` concurrently at `--workers 16`) so the full chapter finishes in ~5–6 minutes without hitting container Chromium limits.
- **Watermarks:** Subtle **horizontal centered** watermark (`jhadekartik`, `alpha = 0.04`, **not diagonal**) + small bottom-right watermark (`jhadekartik`, `alpha = 0.20`, `13px`).

## 8. Thumbnails & Upload Rules
- **Distinct Thumbnail Per Part:** Every part must have its own unique 16:9 thumbnail.
- **Mandatory Class + Chapter Name on EVERY Thumbnail:**
  - Every thumbnail MUST clearly display **`CLASS <N> <SUBJECT> • CHAPTER <X>`** AND the **Full Chapter Name** (e.g., `INTRODUCTION TO PROBABILITY`), plus the Part number/topic.
- **Pre-Upload Verification:**
  - Always verify `1920,1080` via `ffprobe` and visually inspect extracted frames with `read_file` before uploading.
  - Follow the Preview-Before-Upload rule unless the user explicitly says to upload directly.
  - When uploading via `scripts/youtube_upload.py` and `scripts/gdrive_upload.py`, include full structured descriptions, tags, and custom thumbnails.

## 9. Full School Curriculum Standard (Class 1 to Class 8 — Zero-Tolerance Enforcement)
We are building a **complete, proper school** covering **Class 8 (6 units), Class 7, Class 6, Class 5, Class 4, Class 3, Class 2, and Class 1** unit-by-unit from the full textbook PDFs:
1. **Never Skip Any Single Textbook Point:** Every concept, subtopic, worked example, activity, *Think & Reflect* / *Math Talk*, and every exercise question (including every subpart) in the uploaded textbook PDF MUST be solved.
2. **Never Condense Answers (Zero 3-Row Shortcuts):** Every single question across Class 1–8 MUST be solved with **5–7+ full down-by-down exam-paper steps** (`GIVEN` → `TO FIND` → `FORMULA` → `SUBSTITUTION` → `STEP-BY-STEP CALCULATION` → `FINAL ANSWER WITH UNITS`), written so any student can learn the concept and write the exact solution in an exam for 100% marks.
3. **Never Repeat Generic Diagrams:** Every single slide across Class 1–8 MUST have a **unique, story-matched 3D visual** (`0` consecutive duplicates, `0` repeated generic bar/box templates).
4. **Automated Pre-Render Audit Required (3-Time Verification):** Before generating TTS or rendering ANY unit in Class 1–8, run an automated Python check verifying:
   - `100%` textbook coverage (every word, concept, example, activity, *Math Talk*, *Try This*, exercise question, and subpart).
   - **Strict 1 Question / 1 Subpart Per Slide:** NEVER pair two questions or subparts (`Q2 & Q3`, `Q4 & Q5`, `(1–3)`, etc.) onto a single slide. Every single question and subpart MUST have its own dedicated full-screen slide.
   - `min(rows) >= 5` (5–7+ full down-by-down exam-paper rows per slide, zero 3-row shortcuts).
   - **ZERO Diagram Template Reuse Across ANY Slides:** Every single slide in the unit must have its own unique, question-specific 2D + 3D visual (`len(unique_diag_types) == total_slides`, `0` consecutive duplicates, `0` reused generic templates).
   - **Dynamic `tagW` Label Spacing:** Always measure each step label's rendered width + padding so no label ever touches the `Kalam` handwriting.
   - **Pre-Batch Smoke Check (`edit.json` & `story.js`):** Always include `"style": "chalk-talk"` in `edit.json`, verify `story.js` syntax (`node --check story.js`) and placeholders (`__PART_LABEL__`, `__SLIDES__`, `__TOTAL_DUR__`), and auto-scale textbook unit dimensions into clean pixel ranges (`70–200 px`) inside diagrams.
   - **Diagram Text-to-Shape Padding:** Keep clear spacing between diagram labels (side lengths, vertex letters, equations) and 2D/3D shapes so no label overlaps a square, cube, or triangle edge.
   - **Test-Frame Check Before Full 1080p Batch:** Render/inspect sample frames **before** launching the full multi-part `1080p` batch so any layout or label overlap is caught in seconds instead of after a 45-minute render.
   - **YouTube Description Sanitization:** Never allow `<` or `>` in YouTube descriptions (`assert "<" not in desc and ">" not in desc`) — use `→` or words (`less than`, `greater than`) instead.
   - If any check fails (even **1 error**), **fix and regenerate fully before rendering**.

## 10. Full-GPU Fast RunPod Rendering Rule (Minimum GPU Cost & Time)
1. **Use Full GPU From the Start (Never Waste CPU/Time):** On the shared RunPod GPU (`z43myex0hu6mxs`), always configure `/root/project2/ai-video-editor/scripts/render.py` to:
   - Use **GPU-accelerated Chromium Canvas2D** (`--enable-gpu-rasterization --enable-accelerated-2d-canvas --ignore-gpu-blocklist` with Vulkan/EGL) instead of CPU software rasterization.
   - Use **`h264_nvenc`** hardware video encoding (`-preset p4 -cq 19`).
   - **Skip redundant `cut.mp4` per-frame decoding** when the background is pure `#000000` black.
2. **Safe Max-Speed Batching (No Chromium Crash):** Never exceed safe concurrent Chromium worker limits (`2` parts in parallel at `--workers 12` each, or `1` part at `--workers 24`–`32`), so renders never crash mid-batch and finish in minimum billable GPU time.
3. **Zero Idle GPU Billing:** Always do all TTS, `build_*.py`, 3-time audits, and local test-frame checks **before** starting the Pod; start the Pod only for rendering, `rsync` `final.mp4` back immediately, and run `runpod_auto.mjs stop --job project2` right away.

## 11. "See → Feel → Solve" 3-Layer Pedagogy & YouTube Reach Standard (Class 7 & Beyond)
1. **3-Layer "See → Feel → Solve" Teaching Flow:**
   - **Layer 1 — "Real-Life Why?" (First 20–30s Hook):** Never open a topic with a raw formula. Open each part/concept with a relatable real-world visual puzzle (*tiling a floor, sharing chocolate, folding paper, painting a wall*) so students understand *why* the maths exists.
   - **Layer 2 — "Live Movement" (Voice-Synced Diagram Progression):** Animate every geometric line, cut, angle arc, grid count, and sliding/rotating piece **at the exact timestamp the voiceover explains it**, rather than showing the final static diagram all at once.
   - **Layer 3 — "Clean Exam Blackboard":** Transition cleanly into step-by-step `Kalam` handwriting on pure `#000000` so students know the exact exam-paper format for 100% marks.
2. **4 Student-Friendly Teaching Habits:**
   - **Consistent Color Meaning:** Sky Blue (`#38bdf8`) = Given/Step label, Yellow (`#fde047`/`#fbbf24`) = Formula/Rule, White (`#f8fafc`) = Working steps, Emerald Green (`#4ade80`/`#34d399`) = Final Answer + Units, Amber/Red = *"Common Exam Mistake ⚠️"* callout.
   - **1 Clear Thought Per Line + Breathing Pauses:** Keep spoken sentences crisp and unhurried with a brief `~0.4s` pause after formulas and key deductions.
   - **"3-Second Pause & Guess" Prompts:** On 1–2 approachable questions per part, prompt *"Pause for 3 seconds — what should the next step be?"* before revealing the answer.
   - **20-Second Memory Recap:** Close each part with 1 clean visual summary of all formulas covered in that part.
3. **YouTube Reach, SEO & Shorts Funnel (Mandatory on Every Upload):**
   - **Search-First Titles (`< 100` chars):** Front-load what students search (`Topic + Class + NCERT`), not just chapter/part numbers.
   - **Timestamped Chapters + Formula Summary:** Auto-extract `00:00` Video Chapters from `story.js` into every description (with zero `<` or `>`), plus `15+` targeted tags and `defaultLanguage="en-IN"` / `defaultAudioLanguage="en-IN"`.
   - **Playlists & 1 `9:16` Short Per Part:** Add every part in order to its Class/Chapter Playlist, pair each part with 1 fast 30–45s `9:16` visual proof/trick Short linking to the full video, and put a bold 2–3 word curiosity/exam hook on every thumbnail.

## 12. The Chapter 3 3D Realism & Zero-Template Diagram Recipe (Mandatory Graphic Standard)
Whenever building mathematical diagrams and physics/real-world objects on the `#000000` blackboard, follow these **7 exact rules** that produced the Chapter 3 realistic 3D visuals:
1. **Specular 3D Primitives Instead of Flat Shapes (`draw3DSphere`, `draw3DCylinder`, `draw3DBox`, `drawRealisticRuler`):** Every object uses multi-stop linear/radial metallic, glass, or wood-grain gradients, specular highlight streaks (`rgba(255,255,255,0.28)`), and drop-shadow bevels (`#713f12` / `#0f172a`) directly on `#000000` (zero card borders).
2. **Authentic Physical Geometry for Rulers & Instruments:** `drawRealisticRuler` uses a 3-tier tick hierarchy (`1.0` major = `42%` height, `0.5` half-unit = `29%`, `0.1` tenth = `18%`), embossed number shadows (`rgba(254,249,195,0.72)` at `+0.7px`), proportional end-padding (`padL` and `padR` scaled by `span` so zoomed `.0..0.4` segments fill the ruler bar), `hideNumbers` support when drawing decimal tick labels, and smart unit-label placement (`cm` / `units` auto-shifts cleanly above the ruler if `lastTickX` is close).
3. **Exact Textbook Visual Reproduction + 3D Upgrade:** Extract and inspect every figure from the uploaded NCERT PDF (`fitz` / `read_file`) before coding, then recreate the textbook's exact visual logic (e.g., 3-stage left-to-right decimal comparison `[6].456` → `[6.4]56` → `[6.45]6`, number-line drop-arrow boxes `a..h`, anatomical honeybee brackets, realistic screw threads and pencil ferrules).
4. **Zero Generic Bar Templates (Unique `diag.type` Per Slide Enforced by Audit):** Hard-ban horizontal/vertical comparison bars (`bar_model`, `ratio_bars`). Every slide must have its own unique `case '<diag.type>':` with story-matched objects (beakers, gold abacus rods, mechanical odometer wheels, microscope dishes, 3D pan balances, archery targets, 3D base-10 cubes).
5. **Staggered Callout Tiers & Non-Crossing Leader Arrows:** Alternate callout heights (`rowA` vs `rowB`) and set `textAlign: 'right'` or `'left'` away from adjacent vertical arrow shafts so no arrow shaft ever pierces a label.
6. **Full-Board-to-Right-Panel (`fullToSide`) Hook Animation:** Concept slides open full-screen (`scale = 1.32` centered on `#000000`) during the hook narration (`hookEnd`), then smoothly ease (`easeInOut`) into the right panel (`x = 742..1256`) as live `Kalam` handwriting begins on the left.
7. **Mandatory Pre-Render Contact Sheet + Post-Render `-ss 25` Inspection:** Render every slide into a contact sheet (`render.py --stills`) and inspect with `read_file` before GPU rendering, then re-inspect extracted `1080p` frames after encoding and fix even a `3px` overlap before upload.

## 13. Iterative Visual Refinement & Strict "Never Accept Mediocre Diagrams" Rule (MANDATORY)
1. **Never Accept a Rough or Flat Diagram (Zero Shortcuts on Organic & Real Figures):**
   - Whenever drawing human anatomy (hands, fingers, faces, bodies), animals, plants, or real-world tools, **NEVER** use quick geometric placeholders (such as boxy `rRect` sausage fingers or flat block palms).
   - Every single organic or real-world object MUST receive the same hyper-detailed treatment as the honeybee: 3D anatomical contours, multi-stop radial/linear skin & light gradients, natural crease lines, knuckles/joints, fingernails, and directional specular highlights.
2. **Iterative Screenshot-Check-Refine Loop (Keep Polishing Until It Looks Masterpiece-Grade):**
   - After writing any new diagram code, **ALWAYS render a still screenshot immediately and visually inspect it via `read_file`**.
   - If ANY element looks basic, cartoonish, flat, misaligned, or crowded: **DO NOT STOP AND DO NOT PROCEED TO TTS/RENDERING**.
   - **Keep modifying, adding detail, re-screenshotting, and checking in an iterative loop** until the diagram looks realistic, crisp, and high production value.
3. **Pre-Batch Visual Quality Gate:**
   - No unit or video part is allowed to be batched or sent to RunPod GPU until every individual diagram passes visual inspection with zero rough placeholders.

---

> [!IMPORTANT]
> **FINAL CHECK (READ THIS FILE 2 TIMES — TOP & BOTTOM):**
> Did you read all rules 2 times, verify the textbook 3 times, give every single question/subpart its own dedicated slide, build a unique question-specific 2D + 3D diagram for every slide with zero template reuse, and visually inspect the rendered frames? **One error = full regeneration again!**


## 14. Locked Half-Screen Layout & Shared Engine Enforcement (Zero Overlap Guarantee)
- **ALWAYS** follow `.agents/rules/half-screen-layout-engine.md` and reuse `scripts/shared_board_layout.js` (`BOARD_LAYOUT.renderSlide`, `BOARD_LAYOUT.wrapLines`, `BOARD_LAYOUT.drawDiagramTitle`).
- **NEVER** write raw single-line `ctx.fillText` for left-panel rows or unwrapped diagram titles.
- Every left-panel line wraps strictly inside `x = 28..706` with auto-shrink (`20→15px`) and hard `ctx.clip()` at `x = 718`.
- Every right-panel diagram scales `1100×622 → 514×636` (`fullToSide`), wraps titles inside `rw - 24`, and runs inside a hard `ctx.clip()` on `x = 742..1256`.


## 15. Mandatory All-Parts Stills & 2-Time Self-Compare Realism Upgrade Rule
1. **Generate & Send Verification Stills for ALL Parts (Never Just a Subset):**
   - Before any full 1080p render, render `--stills` contact sheets for **EVERY single part** in the unit (e.g., Parts 1, 2, 3, 4, 5, and 6 — never skip any part) and present all of them in a visual review artifact for the user.
2. **2-Pass Self-Compare & Diagram Realism Upgrade Loop:**
   - After generating the first still screenshots, **inspect every frame yourself via `read_file`** and ask honestly: *"Can these diagrams and animations look even more realistic, 3D, and engaging?"*
   - Perform **at least 2 iterative test-and-compare passes**: upgrade flat/simple shapes into richer 3D shading, smoother motion, clearer callouts, and textbook-exact visual details, re-screenshot, compare before vs after, and lock in the best version before full 1080p rendering.


## 16. Mandatory `9:16` Vertical Shorts Layout (Visual STRICTLY TOP, Solving STRICTLY BOTTOM)
- In **EVERY `9:16` Short / Reel**, the **Visual / 3D Diagram / Animation MUST sit in the TOP half** (`y = 8%..48%`), and the **Step-by-Step Solving MUST sit cleanly in the BOTTOM half** (`y = 51%..88%`) — **NEVER** reversed and **NEVER** overlapping.
- Both halves MUST use `wrapLines()` + `ctx.clip()` + pre-render `read_file` still inspection (see `.agents/rules/half-screen-layout-engine.md` Section 5).


## 17. Mandatory Chapter 7 Pro-Level Manim 3D Visual Standard (LOCKED FOR ALL FUTURE UNITS)
Per explicit user approval ("use this full same again for all units"), **EVERY future unit** MUST reuse the exact Chapter 7 Manim 3D visual engine standard (`scripts/build_maths7_ch7_diagrams.py` + `scripts/shared_board_layout.js`):
1. **Deep 3D Extruded Crystal Prisms (`prism()`):** Extruded depth (`depth = 18`), multi-stop glass-gem gradients, outer Manim neon glow (`shadowBlur = 12`), top-left specular highlight streaks, and glossy 3D vertex spheres (`dot()`) on pure `#000000`.
2. **Neon Radial-Halo Circles & Arcs (`arcAnim()` / `circ()`):** Soft radial gradient wash + glowing neon dashed strokes (`shadowBlur = 10`) with live animated metallic 3D instruments (compass, golden bevelled ruler, sliding set square, protractor, brass-pinned hinged 3D sticks with reach arcs, unfolding 3D solids).
3. **Auto-Fit Coordinate Engine (`makeFit`):** Automatically fits every geometric figure strictly inside `(rx, ry, rw, rh)` with generous padding and `BOARD_LAYOUT.drawDiagramTitle` so zero labels or shapes ever clip or overlap.
4. **100% Exact Audio-Video Sync (`vo_dur`):** Probe concatenated `voiceover.mp3` via `ffprobe` and scale all slide/row timestamps by `vo_dur / cur_t` so `EDIT.D` matches `cut.mp4` to the millisecond (zero warnings, zero last-row cutoffs).
5. **Fast GPU Rendering by Default:** Always render full `1920×1080 @ 30fps` chapters on the RunPod GPU (`h264_nvenc` + parallel batches) and stop the Pod immediately after `rsync`ing `final.mp4` back.


## 18. Mandatory Stacked Vertical Textbook Fractions in Left-Panel Steps (NEVER Inline `1/2` Slashes!)
Per explicit user correction ("why your step the divistion is like this 1/2 make proper how we write in book 1 dash and 2 from next time use like this"):
- **NEVER** render fractions as flat inline slashes (`1/2`, `1/4`, `3/5`, `a/b`) in left-panel step-by-step handwriting!
- **ALWAYS** render fractions in proper **textbook / exam-paper stacked vertical format**: numerator cleanly centered above a horizontal fraction bar (`—`), with denominator cleanly centered below (e.g., $\frac{1}{4} + \frac{1}{4} + \frac{1}{4}\text{ km}$), with automatic extra line-height padding so stacked fractions never touch the row above or below.
- Implemented natively inside `scripts/shared_board_layout.js` so every future unit across Class 1–8 renders stacked fractions automatically!


## 19. Real 3D Diagram & Animation-Driven Thumbnails (MANDATORY — ZERO GENERIC CLIPART)
- **Every YouTube Thumbnail MUST Use the Real Rendered 3D Diagram / Animation From That Part:**
  - **NEVER** draw flat generic PIL vector clipart on thumbnails.
  - For every part of every chapter (Class 1–8), extract the **hero rendered 3D Manim diagram or full-screen hook still** directly from that part's own rendered frames (`stills/still_*.png`), crop the pure `#000000` 3D graphic cleanly (removing top/bottom text bars so only the glowing 3D artwork appears), and composite it seamlessly onto the `#000000` thumbnail canvas on the right side with a subtle radial glow + bold, high-contrast YouTube title typography on the left (`CLASS <N> MATHS • CHAPTER <X>`, Full Chapter Name, bold 2–3 word hook, and `PART <P>`).
  - Visually inspect the generated thumbnails with `read_file` before uploading so every thumbnail looks like a pro 3Blue1Brown / Manim YouTube cover.


## 20. Zero Stars (`★`) on Video Screens & Animations (STRICT)
- **NEVER** render any star symbol (`★`, `☆`, or decorative sparkle stars) on slide titles, top-right section badges, or anywhere on the video screen/animations.
- Keep `★` priority markers strictly inside the pre-start **text Checklist** for planning only; on-screen titles and badges must use clean plain text (e.g., `PYQ`, `IMPORTANT`, `EXAM TRAP`) with **zero** star characters.
