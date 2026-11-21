---
description: Standard visual template for all future Mathematics coordinate, polynomial, linear/quadratic graph, and NCERT plotting videos (16:9 & 9:16 Shorts).
---

# Maths Video Standard: REAL GRAPH PAPER Style

Whenever creating Mathematics graph/coordinate/polynomial/equation videos or Shorts in this workspace, **always** use the **Real Graph Paper** visual style instead of flat boxes or floating neon pills:

## Required Visual Structure (Right Board in 16:9 / Middle Stage in 9:16)
1. **Outer White Frame**: `2.8px`–`3px` `#ffffff` border around the graph card (`rx, ry, rw, rh`), dark `#041226` / `rgba(255,255,255,0.03)` interior.
2. **Header**:
   - Bold `Cabin Sketch` uppercase white title (`REAL GRAPH PAPER: <TOPIC>`).
   - Crisp `Kalam` `#94a3b8` 1-line subtitle (`Plotting <equation> ...`).
3. **Top Coordinate Table Box** (`rgba(56, 189, 248, 0.08)` fill, `1.5px #38bdf8` border):
   - Yellow (`#facc15`) `Cabin Sketch` table header (`Table ...: Coordinates for ...`).
   - Evenly spaced columns listing `(x, y)` pairs cleanly (never overlapping).
4. **Real Graph Paper Grid** (`#041226` background, `2.5px #38bdf8` border):
   - **Minor 10px grid lines**: `rgba(14, 165, 233, 0.14)`, `lineWidth = 0.8`.
   - **Major 30px (1 cm) grid lines**: `rgba(14, 165, 233, 0.40)`, `lineWidth = 1.4`.
   - **Pure white `2.2px` axes**: `X'—O—X` and `Y—O—Y'` with white tick marks and `#94a3b8` numeric graduation labels.
   - **Exact coordinate mapping**: `originX = gx - xRange[0] * scaleX`, `originY = gy + yRange[1] * scaleY` (supports both symmetric and asymmetric ranges).
5. **Plotted Points & Callouts**:
   - Clipped to `(gx + 2, gy + 2, gw - 4, gh - 4)` so lines never spill outside the graph paper.
   - Pulsing target ring (`drawTargetBox`) with a dark-navy boxed callout (`rgba(15, 23, 42, 0.94)`) for key zeros/intercepts/intersections — positioned with explicit offsets so labels never overlap.
6. **Bottom Takeaway Banner** (`rgba(56, 189, 248, 0.14)` fill, `1.5px #38bdf8` border):
   - 1-line `Kalam` `#38bdf8` summary takeaway at the bottom of the white card.

## Reference Implementations in Workspace
- **16:9 Engine**: [build_maths9_ch2_part3_realistic_engine.py](file:///Users/jhadekartik/Downloads/animationonpeaks/scripts/build_maths9_ch2_part3_realistic_engine.py) (`drawRealisticGraphPaper`, `drawTableCard`, `drawTargetBox`, `drawCardFrame`)
- **Original Class 10 Reference**: [story.js](file:///Users/jhadekartik/Downloads/animationonpeaks/videos/maths_polynomials_geometry_ex3_2_16x9/story.js)
- **9:16 Shorts Builder**: [build_shorts.py](file:///Users/jhadekartik/Downloads/animationonpeaks/videos/maths9_ch2_shorts/build_shorts.py) (includes `720x1280` `ctx.canvas` + `setTransform(1,0,0,1,0,0)` fix)


## Direct-on-Black-Board Writing Rule (No Card Boxes)
- **NEVER wrap explanation/solution points in bordered rounded-rectangle cards** (`rRect` + `fill` + `stroke` boxes around every row).
- Write all steps, formulas, and labels **directly on the pure `#000000` black background** (clean chalkboard/marker style: colored label + crisp white/bright text, optional thin left accent line or subtle active highlight without heavy boxes).


## Preview-Before-Upload Rule (user request)
- NEVER upload any video (YouTube / Drive / Instagram) until the user has previewed the rendered file and explicitly approved it.
- After rendering, share the local final_pub.mp4 path + key stills + thumbnail, then STOP and wait for approval.


## Universal Chapter Workflow & Style Standard (All Subjects, From Unit 6 Onward)
1. **Step 1 — Universal Textbook PDF Teaching Content Analysis (Mandatory Before Planning/Rendering):**
   - Read the entire uploaded PDF and output the 6-category breakdown: (1) Teaching Lessons, (2) Practical Activities, (3) Worked Examples, (4) Exercise Questions & Subparts, (5) Theorems, Formulas & Proofs, (6) Chapter Test Blueprint.
   - For large units, split into **4 parts** covering every single concept, real-life example, activity/Think & Reflect, worked example, exercise question, subpart, theorem, and proof — verify against the checklist before rendering.
2. **16:9 Safe Bounds & No Card Boxes:**
   - Every title, formula, diagram, label, and step MUST stay strictly inside `1920x1080` safe margins (never clip or go off-screen).
   - **No HTML/CSS/canvas card boxes, green boxes, or yellow boxes** around text rows, formulas, or answers. Write directly on the pure `#000000` black board.
3. **Documentary + Calm Problem-Solving Vibe:**
   - **Concept / Story / Real-Life Sections:** Documentary-style engaging narration with real-life examples, rich documentary audio/SFX, and **fast diagram & pen-box drawing**.
   - **Problem-Solving Sections:** Calm, focused teaching vibe — **silent/minimal background audio during step-by-step solving** (no distracting SFX clutter while writing calculation steps).
4. **YouTube Upload Package (After Preview Approval):**
   - Always craft a **long, structured YouTube description** with **chapter timestamps**, **concept & problem summary**, and **comprehensive tags**.
