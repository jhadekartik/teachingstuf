# Reference Code Map & Chapter Build Commands

## 1. Golden Reference Implementations (Do Not Reinvent Layout!)

| Component | Golden Reference File | Purpose |
| :--- | :--- | :--- |
| **Audio Cue Synthesizer** | `videos/maths_chapter1_real_numbers_part3_16x9/build_audio.py` | `edge_tts` (`en-IN-PrabhatNeural`, `+2%`, `48kHz stereo`), per-row `timings.json`, `cut.wav`, `cut.mp4`. |
| **Structured Data Module** | `videos/maths_chapter1_real_numbers_part3_16x9/ch1_part3_data.py` | Beats -> Pages -> Rows (`tag`, `text` with `\n` downward steps & `√` symbols, separate natural-speech `tts_say`). |
| **Chalkboard Story Generator** | `videos/maths_chapter1_real_numbers_part3_16x9/make_ch1_part3_story.py` | Canvas `1280x720` engine with clean `#050505` board, zero spotlights/brown boxes/dots/underlines, newline-aware downward renderer, custom `drawRightVisual` diagrams & tables. |
| **Bundled Handwritten Fonts** | `ai-video-editor/assets/fonts/fonts.css` | Offline base64 `@font-face` for `Kalam` (400 & 700), `Cabin Sketch`, and `Inter`. |
| **Frame & Video Renderer** | `ai-video-editor/scripts/render.py` | Uses `/Applications/Google Chrome.app/Contents/MacOS/Google Chrome` for `--check`, `--stills`, and `--workers 4`. |
| **Handwritten Notes PDF Sample** | `notes/01_real_numbers/` (`01_Real_Numbers_Complete_Notes.pdf`, `01_Real_Numbers_Formula_Cheat_Sheet.pdf`) | Proven `Kalam` handwritten A4 `#050505` chalkboard PDF + `.md` companion format. |
| **Reusable PDF Builder Module** | `instraction for all maths classes/02_HANDWRITTEN_NOTES_TEMPLATE.py` | Direct import helper (`render_handwritten_pdf`, `CHALKBOARD_CSS`) for every future Maths chapter notes booklet. |

---

## 2. Standard Chapter Execution Commands

```bash
# Step 1: Synthesize voiceover & lock per-row timestamps
python3 videos/<chapter_dir>/build_audio.py

# Step 2: Generate story.js & edit.json (check zero 'sqrt(' text on left board)
python3 videos/<chapter_dir>/<data>.py && python3 videos/<chapter_dir>/make_<chapter>_story.py

# Step 3: Validate timing & render end-of-page stills for visual audit
python3 ai-video-editor/scripts/render.py videos/<chapter_dir> --check
python3 ai-video-editor/scripts/render.py videos/<chapter_dir> --stills <comma_separated_page_ends>

# Step 4: Render 720p video across 4 workers
python3 ai-video-editor/scripts/render.py videos/<chapter_dir> --workers 4

# Step 5: Export clean 720p, remove .chunks/, and hardware-upscale to 1080p
cp videos/<chapter_dir>/final.mp4 videos/<chapter_name>_16x9.mp4
rm -rf videos/<chapter_dir>/.chunks
ffmpeg -y -i videos/<chapter_name>_16x9.mp4 -vf scale=1920:1080:flags=lanczos -c:v h264_videotoolbox -b:v 6000k -c:a copy videos/<chapter_name>_1080p.mp4
```

---

## 3. Pre-Delivery Verification Checklist (Every Maths Chapter)
- [ ] Zero `sqrt(...)` text visible anywhere — `√` used everywhere on board & notes.
- [ ] All multi-part & multi-step answers formatted vertically downward line-by-line (`\n`), never crammed horizontally.
- [ ] Every textbook item included: Theorems, Examples, *Do This*, *Try This*, *Think & Discuss*, *Notes*, and full Exercises.
- [ ] All page-end stills inspected visually before running `--workers 4`.
- [ ] Both `16x9.mp4` (`720p`) and `1080p.mp4` verified with `ffprobe`.
- [ ] Handwritten Chalkboard Notes (`Complete_Notes.pdf` + `1-Page Formula Cheat Sheet PDF` + `.md`) created in `notes/<chapter>/` and inspected visually page-by-page.
