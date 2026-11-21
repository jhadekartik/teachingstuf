# Class 10 Biology Video & Shorts Production Rules (Locked Standard)

All future Biology units (long-form masterclasses + 9:16 YouTube Shorts) MUST strictly follow every rule below. This standard is modeled directly on **Unit 5 (`science_chapter5_life_processes_16x9`)**.

---

## 1. Visual Standard — Dark-Stage 3D/Medical Illustrations (NO Textbook Vibe)
- **FORBIDDEN**:
  - Cropping/pasting raw textbook pages or white-background textbook scans.
  - White paper backgrounds (`#FFFFFF`) inside the dark chalkboard video.
  - Primitive stick-figure / basic geometric shapes in place of real anatomy (e.g., cylinder arms, plain circles for organs).
  - Text-only boxes where a diagram belongs.
- **REQUIRED**:
  - **Style Name**: **Dark-Stage Semi-3D Medical / Botanical Vector Illustration** (`16:9` landscape, deep dark navy/slate background `#121b28` / `#0f172a`, crisp white `#FFFFFF` and cyan `#38BDF8` callout labels with thin leader lines — zero white paper/textbook background).
  - Every biological figure/process MUST have a dedicated, high-resolution, custom-generated illustration in this exact style so it blends seamlessly into the dark chalkboard stage (`#050505` / `#111827`).
  - **100% Coverage**: Every topic & subtopic in the chapter (animals, plants, hormones, experiments, activities) must have its own matching diagram key — zero fallback text-only slides.

## 1B. Parallel Execution Workflow (Fastest Turnaround)
1. Generate all Dark-Stage Semi-3D illustrations + `thumbnail_chX.jpg` first.
2. Build `story.js` + audio (`timings.json`), verify `contact.png`, and **launch the 1080p long video render in the background**.
3. **While the long video renders**, immediately write all 10 Shorts specs (`specs/short1..10.json`), scaffold them, synthesize TTS, render Shorts in parallel, and upload them as each finishes.

---

## 2. Long-Form Masterclass Structure (16:9, 1080p)
- **Canvas**: `1280x720` rendered via Playwright Chromium, upscaled cleanly to `1920x1080` (`30 fps`, `h264` + `aac`) with `append_outro.py` (`subscribe.mov` outro).
- **Layout**:
  - **Left Column**: Teacher-Student dialogue + step-by-step explanation synced 1:1 with voice narration (`Kalam` / `Inter`, zero clipping, zero overflow).
  - **Right Stage**:
    - Top Big Caption (`ioBigCaption`)
    - Realistic Dark-Stage Diagram (`drawImgFit` with `464x280` frame) with **animated zoom-in / zoom-out** onto the exact part being explained, **pulsing highlight ring**, and **travelling impulse/flow dots** (matching the Shorts visual style)
    - Structured Concept Summary Card below the diagram (`464x126`)
    - Bottom Kinetic Keyword Bar (`drawKineticKeywordBar`)
- **Watermark**: Subtle centered `'j h a d e k a r t i k'` at low opacity.
- **Complete NCERT Coverage**:
  - Extract all pages from the NCERT PDF (`scripts/extract_pdf_text.swift`).
  - Cover every section, activity, "More to Know" box, **all in-text questions**, and **all end-of-chapter exercises** with clear board-exam style answers and real-life examples.
- **Audio & SFX**:
  - `edge-tts` (`en-IN-PrabhatNeural` for Teacher / `en-IN-NeerajaNeural` for Student) + `scripts/mix_lesson_audio.py` (60+ soft procedural SFX cues + ducked background music bed, loudnorm `-16 LUFS`).
- **Thumbnail**:
  - MUST generate a dedicated `1280x720` (`16:9`) high-contrast YouTube thumbnail (`thumbnail_chX.jpg`) before uploading, and pass `--thumbnail` to `scripts/youtube_upload.py`.

---

## 3. Pre-Render Inspection Checklist (Mandatory Before Final Render)
1. Render 6–8 stills across the full timeline + `contact.png` grid.
2. Visually inspect `contact.png` to verify:
   - Every section shows a dark-navy realistic diagram (zero white textbook boxes, zero text-only fallbacks).
   - Zero overlapping labels or clipped text.
   - Watermark is subtle and centered.
3. Verify `final_1080p.mp4` duration, audio sync, and `subscribe.mov` outro.

---

## 4. Side-by-Side YouTube Shorts Pipeline (9:16 Vertical, < 60s)
Build **10 topic Shorts + 1 chapter summary Short** using the **exact same realistic diagram assets** from the long video:
- **Project Scaffolding**: `videos/shorts_chX_<name>/make_short.py` + `shots_template.js` + `tts_short.py`.
- **Visual Design**:
  - Top pill badge (Topic/Step)
  - Centerpiece diagram card (`980x700`) with **animated zoom-into-focus** (`focus: [fx, fy, zoom]`), **pulsing highlight ring** (`ring: [rx, ry, radius]`), and **animated impulse path dots** (`path: [[x,y],...]`) pointing directly at the organ/structure being explained.
  - Bold kinetic title + sub-pill + word-synced yellow/white captions at the bottom (`1400px` Y).
- **Duration Rule**: Strictly **under 60.0s** (target `46s–54s`, `rate: +12%` to `+14%`) so YouTube classifies it as `#Shorts`.
- **Upload**: Upload directly as `public` via `scripts/youtube_upload.py` with `#Shorts` in title & tags and a link back to the full masterclass video.

---

## 5. Folder & File Blueprint for Next Biology Chapter
```text
videos/science_chapterX_<topic>_16x9/
  ├── assets/                  # Dark-navy (#121b28) realistic 16:9 diagrams + thumbnail_chX.jpg
  ├── chX_data.py              # Beats, teacher/student dialogue, board rows, visual keys
  ├── make_sci_chX_story.py    # Generates story.js, page.html, edit.json
  ├── build_audio.py           # Synthesizes TTS + timings.json
  ├── stills/                  # contact.png & verification stills
  └── final_1080p.mp4          # Final 1080p video with outro

videos/shorts_chX_<topic>/
  ├── make_short.py            # Scaffolds each short from specs/shortN.json
  ├── tts_short.py             # Exact per-line + word-boundary edge-tts
  ├── shots_template.js        # Zoom/ring/path diagram animation engine
  ├── specs/short1..10.json    # Scene & narration specs
  └── shortN_<slug>/renders/   # Final 1080x1920 MP4s (<60s) with subscribe.mov outro
```

## 5. Shorts & Long Video Outro + Distribution Rules
- **Shorts Outro:** Attach `subscribe.mov` at the end of every Short (fitted to 9:16 `1080x1920`) instead of a text or spoken "Subscribe to Angenzwadi" outro.
- **Distribution:** Upload Shorts to **both** YouTube Shorts (`Angenzwadi`) and Instagram Reels (`@angenzwadi` via Google Drive `--video-url`); upload Long 1080p Masterclasses to **YouTube only** (and back up to Google Drive `Long_1080p/`).
- **Cover Art:** Generate matching 16:9 YouTube thumbnail and 9:16 Instagram Reels cover for each chapter.
