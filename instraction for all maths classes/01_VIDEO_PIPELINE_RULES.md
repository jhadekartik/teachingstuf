# Maths Chalkboard Video Production Rules (Locked Standard)

All future Maths classes and chapters (Class 8, Class 9, Class 10, Class 11/12) MUST follow every rule below so every video matches our perfected standard with zero rework.

---

## 1. Visual Style & Chalkboard Aesthetic
- **Resolution & Frame Rate**: Render `1280x720` @ `30 fps`, then upscale cleanly to `1920x1080` (`Full HD`) via `ffmpeg` (`scale=1920:1080:flags=lanczos`, `h264_videotoolbox -b:v 6000k`, `-c:a copy`).
- **Pure Matte Chalkboard Surface**: Background `#050505` edge-to-edge.
- **Keep It Clean — Strictly Forbidden UI Elements**:
  - **NO spotlight overlays** on the board.
  - **NO dark brown highlight cards / translucent brown info panels**.
  - **NO yellow chalk dot cursor** trailing characters.
  - **NO underline lines cutting across final answer text**.
  - **NO `\n` inside right-panel `drawPillBox` titles/single-line badges** (keep right-panel cards spacious with clean Canvas spacing).
- **Fonts**: Handwritten cursive `"Kalam"` (`400` & `700`) for all chalkboard text, questions, formulas, and solutions; `"Inter"` (`600`–`800`) ONLY for crisp uppercase row tag pills (`QUESTION`, `THEOREM 1.1`, `SOLVE`, `EXAM TRICK ★`, `TRAP ⚠️`) and top header pill.
- **Watermark**: Subtle low-opacity `jhadekartik` (`0.045`) positioned safely without obscuring active text or diagrams.

---

## 2. True Mathematical Symbols Everywhere (Never `sqrt` Text!)
- **Visible Board Text (`text`, `subtitle`, right-panel canvas labels)**: ALWAYS use proper mathematical Unicode symbols — students get confused by code text like `sqrt(2)`!
  - Roots: `√2`, `√3`, `√5`, `√p`, `√q`, `√x`, `√(b² − 4ac)`
  - Powers & Subscripts: `²`, `³`, `⁴`, `ⁿ`, `ᵐ`, `ˣ`, `⁻¹`, `log₂(5)`, `log₁₀(x)`, `a₁`, `Sₙ`, `x̄`
  - Operators & Relations: `×`, `÷`, `−`, `±`, `⇒`, `⇔`, `≠`, `≤`, `≥`, `≈`, `∴`, `∈`, `∉`, `π`, `θ`, `Δ`, `✔`, `★`
- **Audio Narration (`tts_say` / `intro_say`)**: Write clean natural English words (e.g., `"square root of 2"`, `"a squared"`, `"log 5 to base 2"`, `"implies"`) so TTS pronounces math cleanly, **completely separate** from the chalkboard display `text`.

---

## 3. Downward Step-by-Step Board-Exam Answers (Zero Horizontal Packing!)
Students copy directly from the board onto their exam answer sheets.
- **FORBIDDEN**: Packing sub-parts or multiple algebraic steps horizontally side-by-side on one line separated by spaces, `;`, or `|` (e.g., NEVER write `(i) ...   (ii) ...   (iii) ...` crammed across one wrapped line).
- **REQUIRED**:
  1. Write **each sub-question (`(i)`, `(ii)`, `(iii)`...)** and **each algebraic simplification step** on its own line using explicit `\n` breaks inside `text` rows!
  2. Follow clean exam flow: **Question → Given / Assume → Formula / Theorem → Substitution → Step-by-step downward simplification (`=`, `⇒`) → Conclusion (`∴ ... ✔`)**.
  3. **Include EVERY Textbook Item**: All Theorems + Proofs, Worked Examples, *Do This*, *Try This*, *Think & Discuss*, *Notes / Exam Traps*, and **every sub-part of every Exercise** without skipping.

### Required Newline-Aware Canvas Renderer Logic
Whenever creating a `make_*_story.py` script from the `ch9_p1` / `ch1_p3` template, ensure `head_js` includes ALL 4 downward-layout patches (reference: `videos/maths_chapter1_real_numbers_part3_16x9/make_ch1_part3_story.py`):
1. `wrapTextLines(ctx, text, maxW, font)` splits `String(text || '').split('\n')` into explicit paragraphs FIRST before word-wrapping long paragraphs within `maxW`.
2. `renderHandwrittenWrapped(ctx, text, x, centerY, maxW, progress, color, baseFont, maxRowH)` scales font (`0.88` for `>2` lines, `0.80` for `>6` lines), computes dynamic `lineGap = lines.length <= 1 ? 21.5 : Math.min(22, Math.max(15.5, ((maxRowH || lines.length * 22) - 6) / lines.length))`, and computes `totalLen` over `lines` so `progress = 1` reveals 100% of every line.
3. `computeRowUnit(ctx, r, pw)` uses the matching font shrink and returns `lines.length <= 1 ? 1.04 : (lines.length * 0.72 + 0.36)`.
4. `drawLeftBoard` computes top-aligned pill badge Y (`const tagY = Math.min(rowCenterY, curY + 20);`) so tags stay aligned neatly with the first line of multi-line step-down solutions, and passes `rowH` to `renderHandwrittenWrapped`.

---

## 4. Per-Row Audio Synthesis & Cue Locking (`build_audio.py`)
- Engine: `edge_tts` with voice **`en-IN-PrabhatNeural`**, rate **`+2%`**.
- Target sample format: `48000 Hz`, `2 channels (stereo)`, `16-bit PCM` WAV (`cut.wav` & `cut.mp4`).
- Default timing constants:
  - `ROW_GAP_SEC = 0.14`
  - `INTRO_GAP_SEC = 0.16`
  - `PAGE_GAP_SEC = 0.35`
  - `BEAT_TAIL_SEC = 0.45`
- Lock every micro-cue (`introStart..introEnd`, each row `start..end`, `pageStart..pageEnd`) into `timings.json` so chalkboard handwriting traces 1:1 with the spoken explanation.

---

## 5. Mandatory Pre-Render Verification & Delivery Workflow
1. Validate data & generate story: `python3 <chapter>_data.py && python3 make_<chapter>_story.py`
2. Check zero `sqrt(` visible text remains in left-board rows.
3. Run timing/span integrity check: `python3 ai-video-editor/scripts/render.py videos/<dir> --check`
4. Render end-of-page stills (`pageEnd - 0.15` for every page) with `--stills ...` and **visually inspect EVERY PNG with `read_file`** to confirm:
   - Zero overlapping or clipped lines
   - True `√`, superscript, subscript, and log symbols everywhere
   - Clean downward step-by-step alignment on both Left Board and Right Visual Panels
5. Launch full parallel render (`--workers 4`), export `final.mp4` -> `videos/<name>_16x9.mp4`, delete `.chunks/`, upscale cleanly to `videos/<name>_1080p.mp4` (`h264_videotoolbox -b:v 6000k`), verify via `ls -lh` + `ffprobe`.
6. Deliver **Student Study Guide** (`.md`), **YouTube Upload Guide** (titles, description, timestamps), **Preview Carousel** of key boards, and **Handwritten Chalkboard Notes PDFs** via [`02_HANDWRITTEN_NOTES_TEMPLATE.py`](./02_HANDWRITTEN_NOTES_TEMPLATE.py).
