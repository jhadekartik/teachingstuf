# Master Instructions for All Maths Classes (Videos + Handwritten Notes)

This folder locks the **exact Maths Chalkboard Video + Handwritten Board Notes pipeline** perfected in Class 10 Mathematics (Chapters 1–14) so you can pause Maths, work on other Class 10 subjects (e.g., Physical Science, Biology), and return later for **Class 9 Maths, Class 8 Maths, or Class 11/12 Maths** with **zero redesign needed**.

---

## Folder Contents

1. [`01_VIDEO_PIPELINE_RULES.md`](./01_VIDEO_PIPELINE_RULES.md)  
   Complete specification for `#050505` animated chalkboard videos: typography (`Kalam`), true math symbols (`√`, `²`, `³`, `⇒`, `log₂`), **downward step-by-step exam solutions**, newline-aware canvas renderer patches, per-row `edge_tts` locking, pre-render `--stills` visual audit, 4-worker render, and `1080p` export.
2. [`02_HANDWRITTEN_NOTES_TEMPLATE.py`](./02_HANDWRITTEN_NOTES_TEMPLATE.py)  
   Plug-and-play Python + Playwright Chrome generator that creates **Handwritten Chalkboard PDF Notes** (`Complete_Notes.pdf` + `1-Page Formula Cheat Sheet PDF`) using bundled `Kalam` cursive fonts on `#050505` chalkboard boards matching the videos.
3. [`03_REFERENCE_CODE_MAP.md`](./03_REFERENCE_CODE_MAP.md)  
   Exact file map of the golden reference chapter (`Chapter 1: Real Numbers Part 3` & `notes/01_real_numbers/`), exact CLI commands, and final quality checklist.

---

## How to Start Any New Maths Class / Chapter Later (1 Prompt)

Whenever you return for **Class 9 Maths** (or any Maths class), just upload the textbook chapter PDF and say:

> *"Follow the master instructions in `instraction for all maths classes/` and create Part 1 of Class 9 Maths Chapter X (videos + handwritten chalkboard notes) from this PDF."*

The agent should read [`01_VIDEO_PIPELINE_RULES.md`](./01_VIDEO_PIPELINE_RULES.md) and [`03_REFERENCE_CODE_MAP.md`](./03_REFERENCE_CODE_MAP.md), clone the Chapter 1 Part 3 audio/story scripts, populate the chapter's syllabus data, verify all page-end stills, render `720p` + `1080p` MP4s, and generate matching handwritten chalkboard notes using [`02_HANDWRITTEN_NOTES_TEMPLATE.py`](./02_HANDWRITTEN_NOTES_TEMPLATE.py).
