import json
from pathlib import Path
import subprocess
from scripts.build_maths7_ch4_engine import ENGINE_JS

VIDEO_DIR = Path("videos")

def main():
    for pnum in range(1, 7):
        pdir = VIDEO_DIR / f"maths7_ch4_part{pnum}_16x9"
        meta_file = pdir / "slides_meta.json"
        if not meta_file.exists():
            print(f"ERROR: {meta_file} not found!")
            continue

        with open(meta_file, "r", encoding="utf-8") as f:
            compiled_slides = json.load(f)

        total_dur = compiled_slides[-1]["t1"]
        part_label_str = f"PART {pnum}"

        story_js_content = (
            ENGINE_JS
            .replace("__PART_LABEL__", json.dumps(part_label_str))
            .replace("__SLIDES__", json.dumps(compiled_slides, ensure_ascii=False))
            .replace("__TOTAL_DUR__", str(total_dur))
        )

        assert "__PART_LABEL__" not in story_js_content
        assert "__SLIDES__" not in story_js_content
        assert "__TOTAL_DUR__" not in story_js_content

        story_path = pdir / "story.js"
        story_path.write_text(story_js_content, encoding="utf-8")
        subprocess.run(["node", "--check", str(story_path)], check=True)
        print(f"Updated and verified story.js for Part {pnum} (Total duration: {total_dur:.1f}s)")

if __name__ == '__main__':
    main()
