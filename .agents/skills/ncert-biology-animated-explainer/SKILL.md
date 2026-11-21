---
name: ncert-biology-animated-explainer
description: Create Grade Booster / high-clarity NCERT Biology & Science animated full-chapter explainer videos with custom 2D/3D anatomical illustrations, animated callout pointers, process flow arrows, and step-by-step NCERT narration.
---

# NCERT Biology Animated Explainer Skill

Use this skill when the user asks for an animated Biology or Science chapter video (e.g., *Life Processes*, *Control & Coordination*, *Heredity*) modeled after top NCERT animated YouTube explainers (`https://youtu.be/JzihOwFW3gI`).

## 1. Visual & Illustration Pipeline ("Perfect Images")
Top animated NCERT Biology channels combine:
1. **Dedicated per-topic anatomical/process illustrations** — never reuse generic slides. Generate **one custom, high-contrast 3D/vector illustration per biological structure or process** using `image-generator` (e.g., Leaf cross-section & Stomata, Amoeba phagocytosis, Human Alimentary Canal, Alveoli gas exchange, Human Heart double circulation, Nephron filtration, Xylem vs Phloem).
   - Prompt `image-generator` for: **clean pure-black `#000000` background**, **zero garbled text labels inside the image**, **crisp anatomical separation & vibrant color coding** (e.g., oxygenated blood in bright red, deoxygenated in cyan/blue, chlorophyll in emerald green, enzymes/ATP in gold).
   - All text labels, arrows, and callout badges are drawn **in code (`story.js` canvas)** on top of the clean illustration so every NCERT term (`Peristalsis`, `Trypsin`, `Alveoli`, `Bowman's Capsule`) is 100% spelled right and animates in sync with the narration!
2. **Real-Time Process Animations (Canvas + SVG/Manim-style):**
   - Animate blood flow particles along heart chambers (RA -> RV -> Lungs -> LA -> LV -> Body).
   - Animate bolus movement, enzyme pop-ins, gas diffusion (`O₂` in / `CO₂` out), and nephron filtration steps (`Glomerulus -> Bowman's Capsule -> Tubular Reabsorption -> Collecting Duct`).
3. **Interactive 3D Fallback (`scientific-3d-visualization`):**
   - When 3D rotation or interactive inspection helps, pair with `scientific-3d-visualization`.

## 2. Layout & Board Rules (Zero-Zoom Guarantee)
- **Stage:** Pure `#000000` background, `1920x1080` (`cut.mp4` MUST match `1920x1080` before `render.py --height 1080`; `1080x1920` for 9:16 Shorts/Reels).
- **Split or Spotlight Stage:**
  - Left/Top: Clean NCERT concept title, exam key points, chemical equations (e.g., `6CO₂ + 12H₂O → C₆H₁₂O₆ + 6O₂ + 6H₂O`), and board-exam answer bullets.
  - Right/Center: High-res custom anatomical illustration with animated pointer lines, glowing highlights, and flow arrows synced to the exact second of TTS narration.
- **Branding & Outro:**
  - Subtle single centered `jhadekartik` watermark.
  - Concatenate `assets/subscribe_1080p_16x9.mp4` at the end of 16:9 videos.
- **Verification:** Always `ffprobe` `final.mp4` (`1920,1080` or `1080,1920`) and inspect extracted PNG frames via `read_file` before uploading.

## 3. Chapter Pacing & Narration Rules
- Explain as if the student knows nothing yet: **Hook -> Real-life analogy -> Diagram walkthrough -> Step-by-step process -> NCERT Board Exam takeaway**.
- Cover every NCERT topic, activity/experiment (variegated leaf starch test, KOH CO₂ test, lime water CO₂ breath test), and diagram without skipping.
- Generate a custom high-CTR 16:9 thumbnail (`image-generator`) and attach via `--thumbnail` during YouTube upload (never use `<` or `>` in YouTube titles or descriptions).
