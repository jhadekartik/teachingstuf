# Class 10 Physics Video & Shorts Production Rules (Locked Standard)

All future Physics units (Light, Human Eye, Electricity, Magnetic Effects) MUST strictly follow every rule below.

---

## 1. Visual Standard — Live 3D WebGL + Dark-Stage Semi-3D Diagrams
- **FORBIDDEN**:
  - White textbook scans or pasted white-background pages.
  - Static un-animated drawings for optical/electrical/magnetic phenomena.
- **REQUIRED**:
  - **Style Name**: **Dark-Stage Semi-3D Physics / Optics Vector Illustration** (`16:9` landscape, `#121b28` dark navy background, crisp white `#FFFFFF` & cyan `#38BDF8` labels) paired with **Three.js / WebGL 3D models** (running natively in Playwright Chromium) where 3D rotation helps (e.g., 3D Human Eye, 3D Electric Motor, 3D Solenoid, 3D Prism).
  - **Zoom-In / Zoom-Out + Pointer Ring + Flow Particles**: Smoothly zoom into key regions (focal point, retina, commutator, split ring), pulse a highlight ring, and animate travelling photons / electrons / magnetic field arrows.
  - **100% NCERT Coverage**: Every ray diagram, circuit diagram, formula derivation (vertical step-by-step like `VIDEO_PRODUCTION_RULES.md`), numericals (with vertical stacked fractions), in-text questions, and exercises.

---

## 2. Parallel Long-Render + Batch-Shorts Workflow
1. Generate all Dark-Stage Semi-3D illustrations + `thumbnail_chX.jpg`.
2. Build `story.js` + audio (`timings.json`), verify `contact.png`, and **launch the 1080p long video render in the background**.
3. While the long video renders, scaffold, synthesize TTS, render in parallel, and upload **5–10 Shorts (`< 60s`)** — and hardlink all final Shorts MP4s into `videos/shorts_chX_<topic>/ALL_SHORTS_MP4/` for instant access.
