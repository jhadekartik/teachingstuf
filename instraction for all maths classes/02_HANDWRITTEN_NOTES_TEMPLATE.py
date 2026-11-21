#!/usr/bin/env python3
"""
Reusable Handwritten Chalkboard Notes PDF Builder (All Maths Classes)
---------------------------------------------------------------------
Generates A4 portrait dark chalkboard (#050505) student notes & 1-page formula
cheat sheet PDFs matching our animated Maths video series:
  - Embedded Kalam (400 & 700), Cabin Sketch & Inter directly from ai-video-editor/assets/fonts/fonts.css
  - Downward step-by-step exam solutions
  - Colored tag pills (QUESTION, THEOREM, SOLVE, EXAM TRICK, TRAP)
  - Vector SVG diagrams styled on pure dark chalkboard
  - 100% offline Playwright Chromium A4 PDF rendering

Usage:
  Import `render_handwritten_pdf` and `CHALKBOARD_CSS` into a per-chapter notes script,
  or adapt the `SAMPLE_COMPLETE_BODY` / `SAMPLE_CHEAT_BODY` blocks below for any unit.
"""
from pathlib import Path
import re
from playwright.sync_api import sync_playwright

WORKSPACE_ROOT = Path("/Users/jhadekartik/Downloads/animationonpeaks")
FONTS_CSS_PATH = WORKSPACE_ROOT / "ai-video-editor/assets/fonts/fonts.css"
CHROME_EXEC = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"


def load_video_fonts_css() -> str:
    raw = FONTS_CSS_PATH.read_text()
    return "\n".join(
        m.group(0)
        for m in re.finditer(r"@font-face\s*\{[^}]*\}", raw)
        if any(k in m.group(0) for k in ("'Kalam'", "'Cabin Sketch'", "'Inter'"))
    )


CHALKBOARD_CSS = (
    load_video_fonts_css()
    + """
@page {
  size: A4 portrait;
  margin: 11mm 10mm 13mm 10mm;
}
* { box-sizing: border-box; }
html, body {
  margin: 0;
  padding: 0;
  background: #050505;
  color: #f1f5f9;
  font-family: "Kalam", cursive;
  font-size: 10.6pt;
  line-height: 1.42;
  -webkit-print-color-adjust: exact;
  print-color-adjust: exact;
}
.chalk-bg {
  position: fixed;
  top: -25mm;
  left: -25mm;
  right: -25mm;
  bottom: -25mm;
  background: #050505;
  z-index: -1;
}
h1, h2, h3, h4 {
  font-family: "Kalam", cursive;
  margin: 0;
  page-break-after: avoid;
  break-after: avoid;
}
p { margin: 0 0 5px 0; }
.eq   { color: #fde047; font-weight: 700; }
.hl   { color: #38bdf8; font-weight: 700; }
.ans  { color: #34d399; font-weight: 700; }
.warn { color: #fca5a5; font-weight: 700; }
.dim  { color: #94a3b8; }

.hero {
  background: linear-gradient(180deg, #0b101b 0%, #070a10 100%);
  border: 1.5px solid rgba(56, 189, 248, 0.35);
  border-radius: 12px;
  padding: 12px 16px;
  margin-bottom: 10px;
  break-inside: avoid;
}
.hero-top {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 4px;
}
.blue-pill {
  display: inline-block;
  background: #0284c7;
  color: #ffffff;
  font-family: "Inter", sans-serif;
  font-weight: 800;
  font-size: 7.4pt;
  letter-spacing: 0.7px;
  padding: 2.5px 9px;
  border-radius: 99px;
  text-transform: uppercase;
}
.brand {
  font-family: "Kalam", cursive;
  color: rgba(226, 232, 240, 0.45);
  font-size: 9pt;
  font-weight: 700;
}
.hero h1 {
  color: #fde047;
  font-size: 19pt;
  font-weight: 700;
  line-height: 1.15;
  margin-bottom: 2px;
}
.hero .sub {
  color: #cbd5e1;
  font-size: 9.8pt;
}

.part-banner {
  background: #09111e;
  border: 1px solid rgba(56, 189, 248, 0.35);
  border-left: 5px solid #0284c7;
  padding: 7px 12px;
  border-radius: 0 10px 10px 0;
  margin: 11px 0 8px 0;
  break-inside: avoid;
  page-break-after: avoid;
}
.part-banner .ptag {
  font-family: "Inter", sans-serif;
  font-size: 7.2pt;
  font-weight: 800;
  letter-spacing: 0.9px;
  color: #38bdf8;
  text-transform: uppercase;
}
.part-banner h2 {
  font-size: 13.5pt;
  color: #fde047;
  line-height: 1.2;
}

.board {
  background: #07090e;
  border: 1px solid rgba(148, 163, 184, 0.22);
  border-radius: 10px;
  padding: 8px 11px;
  margin: 5px 0 7px 0;
  break-inside: avoid;
}
.board-head {
  display: flex;
  justify-content: space-between;
  align-items: center;
  border-bottom: 1px solid rgba(148, 163, 184, 0.16);
  padding-bottom: 3px;
  margin-bottom: 6px;
}
.board-head .btitle {
  color: #38bdf8;
  font-size: 11.2pt;
  font-weight: 700;
}
.bstatus {
  font-family: "Inter", sans-serif;
  font-size: 6.8pt;
  font-weight: 800;
  letter-spacing: 0.6px;
  padding: 2px 7px;
  border-radius: 5px;
  text-transform: uppercase;
}
.st-sol { background: rgba(6, 78, 59, 0.55); color: #34d399; border: 1px solid rgba(52, 211, 153, 0.35); }
.st-con { background: rgba(12, 74, 110, 0.55); color: #38bdf8; border: 1px solid rgba(56, 189, 248, 0.35); }

.row {
  display: flex;
  align-items: flex-start;
  gap: 8px;
  margin-bottom: 5px;
}
.row:last-child { margin-bottom: 0; }
.tag {
  flex: 0 0 92px;
  font-family: "Inter", sans-serif;
  font-size: 6.7pt;
  font-weight: 800;
  letter-spacing: 0.3px;
  text-align: center;
  padding: 3px 4px;
  border-radius: 5px;
  margin-top: 3px;
  text-transform: uppercase;
}
.t-q     { background: rgba(120, 53, 15, 0.6);  color: #fde047; border: 1px solid rgba(250, 204, 21, 0.3); }
.t-thm   { background: rgba(113, 63, 18, 0.65); color: #fcd34d; border: 1px solid rgba(251, 191, 36, 0.35); }
.t-solve { background: rgba(49, 46, 129, 0.6);  color: #c4b5fd; border: 1px solid rgba(167, 139, 250, 0.3); }
.t-proof { background: rgba(12, 74, 110, 0.6);  color: #7dd3fc; border: 1px solid rgba(56, 189, 248, 0.3); }
.t-trick { background: rgba(124, 45, 18, 0.6);  color: #fdba74; border: 1px solid rgba(251, 146, 60, 0.35); }
.t-trap  { background: rgba(127, 29, 29, 0.65); color: #fca5a5; border: 1px solid rgba(248, 113, 113, 0.4); }

.rtext { flex: 1; font-size: 10.3pt; color: #f1f5f9; }
.rtext.gold { color: #fde047; font-weight: 700; }
.rtext.cyan { color: #7dd3fc; }

.panel-box { border-radius: 9px; padding: 7px 11px; margin: 5px 0 7px 0; break-inside: avoid; }
.p-blue  { background: #081224; border: 1.2px solid rgba(56, 189, 248, 0.55); }
.p-amber { background: #141006; border: 1.2px solid rgba(250, 204, 21, 0.55); }
.p-green { background: #071711; border: 1.2px solid rgba(52, 211, 153, 0.55); }
.p-red   { background: #1a0b0e; border: 1.2px solid rgba(248, 113, 113, 0.55); }
.p-title { font-family: "Inter", sans-serif; font-size: 7.8pt; font-weight: 800; letter-spacing: 0.5px; margin-bottom: 3px; text-transform: uppercase; }

table {
  width: 100%;
  border-collapse: collapse;
  margin: 5px 0 8px 0;
  font-family: "Kalam", cursive;
  font-size: 9.8pt;
  background: #080d17;
  border: 1px solid rgba(56, 189, 248, 0.4);
  break-inside: avoid;
}
th { background: #0c1f3a; color: #38bdf8; text-align: left; padding: 4.5px 8px; font-weight: 700; border-bottom: 1px solid rgba(56, 189, 248, 0.35); }
td { border-top: 1px solid rgba(148, 163, 184, 0.16); padding: 4px 8px; color: #f1f5f9; vertical-align: top; }
tr:nth-child(even) td { background: rgba(15, 23, 42, 0.45); }

.grid2 { display: grid; grid-template-columns: 1fr 1fr; gap: 8px; align-items: start; }
.svg-wrap { background: #080c14; border: 1.2px solid rgba(56, 189, 248, 0.4); border-radius: 10px; padding: 7px 8px 5px 8px; text-align: center; break-inside: avoid; margin: 5px 0 7px 0; }
.svg-cap { font-size: 9.2pt; color: #fde047; margin-top: 2px; font-weight: 700; }
.page-break { page-break-before: always; break-before: page; }
"""
)


def render_handwritten_pdf(html_body: str, out_pdf: Path, footer_title: str, extra_css: str = "") -> None:
    """Compile semantic handwritten chalkboard HTML body into a crisp A4 PDF."""
    out_pdf.parent.mkdir(parents=True, exist_ok=True)
    html = f"""<!doctype html>
<html>
<head><meta charset="utf-8"><style>{CHALKBOARD_CSS}\n{extra_css}</style></head>
<body><div class="chalk-bg"></div>{html_body}</body>
</html>"""
    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path=CHROME_EXEC)
        page = browser.new_page()
        page.set_content(html, wait_until="load")
        page.pdf(
            path=str(out_pdf),
            format="A4",
            print_background=True,
            display_header_footer=True,
            header_template="<div></div>",
            footer_template=(
                '<div style="width:100%;font-size:8.5px;color:#94a3b8;padding:0 11mm;'
                'display:flex;justify-content:space-between;font-family:sans-serif;">'
                f"<span>{footer_title}</span>"
                '<span>Page <span class="pageNumber"></span> of <span class="totalPages"></span></span>'
                "</div>"
            ),
        )
        browser.close()
