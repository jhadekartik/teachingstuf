"""Generate creative, eye-catching 1920x1080 YouTube thumbnails for Class 9 Maths Ch 9 via Playwright."""

from pathlib import Path
from playwright.sync_api import sync_playwright

OUT_DIR = Path(
    "/Users/jhadekartik/.gemini/antigravity/brain/3d6c1e72-f86c-4340-a0e6-7e61ccc88d4a"
)

COMMON_CSS = """
  * { box-sizing: border-box; margin: 0; padding: 0; }
  body {
    width: 1920px;
    height: 1080px;
    overflow: hidden;
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
    background: #050814;
    color: #ffffff;
    position: relative;
  }
  .bg-mesh {
    position: absolute; inset: 0;
    background:
      radial-gradient(circle at 18% 22%, rgba(56, 189, 248, 0.24) 0%, transparent 45%),
      radial-gradient(circle at 82% 28%, rgba(251, 191, 36, 0.22) 0%, transparent 45%),
      radial-gradient(circle at 72% 82%, rgba(16, 185, 129, 0.20) 0%, transparent 48%),
      linear-gradient(135deg, #060918 0%, #0b1128 52%, #070b1a 100%);
  }
  .grid-overlay {
    position: absolute; inset: 0;
    background-image:
      linear-gradient(rgba(148, 163, 184, 0.06) 1px, transparent 1px),
      linear-gradient(90deg, rgba(148, 163, 184, 0.06) 1px, transparent 1px);
    background-size: 48px 48px;
    mask-image: radial-gradient(ellipse at center, black 45%, transparent 95%);
  }
  .float-sym {
    position: absolute;
    font-weight: 800;
    color: rgba(255, 255, 255, 0.045);
    user-select: none;
    pointer-events: none;
  }
  .container {
    position: relative;
    z-index: 2;
    width: 100%;
    height: 100%;
    padding: 68px 82px;
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 48px;
  }
  .left {
    width: 53%;
    display: flex;
    flex-direction: column;
    align-items: flex-start;
  }
  .top-pill {
    display: inline-flex;
    align-items: center;
    gap: 14px;
    padding: 14px 28px;
    border-radius: 999px;
    font-size: 28px;
    font-weight: 800;
    letter-spacing: 2px;
    text-transform: uppercase;
    margin-bottom: 34px;
    box-shadow: 0 12px 35px rgba(0, 0, 0, 0.45);
  }
  .pill-dot {
    width: 14px; height: 14px; border-radius: 50%;
  }
  .kicker {
    font-size: 32px;
    font-weight: 800;
    letter-spacing: 4px;
    text-transform: uppercase;
    color: #94a3b8;
    margin-bottom: 14px;
  }
  h1 {
    font-size: 104px;
    line-height: 1.03;
    font-weight: 900;
    letter-spacing: -1.5px;
    text-transform: uppercase;
    text-shadow: 0 10px 32px rgba(0, 0, 0, 0.65);
    margin-bottom: 30px;
  }
  .part-banner {
    display: inline-flex;
    align-items: center;
    gap: 18px;
    padding: 20px 34px;
    border-radius: 22px;
    font-size: 36px;
    font-weight: 900;
    letter-spacing: 0.5px;
    margin-bottom: 34px;
    box-shadow: 0 18px 42px rgba(0, 0, 0, 0.5);
  }
  .chips {
    display: flex;
    flex-wrap: wrap;
    gap: 16px;
  }
  .chip {
    padding: 13px 24px;
    border-radius: 14px;
    background: rgba(15, 23, 42, 0.78);
    border: 2px solid rgba(148, 163, 184, 0.28);
    font-size: 25px;
    font-weight: 700;
    color: #e2e8f0;
    backdrop-filter: blur(10px);
  }
  .right {
    width: 45%;
    height: 100%;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    position: relative;
  }
  .brand-tag {
    position: absolute;
    bottom: 28px;
    right: 42px;
    font-size: 22px;
    font-weight: 700;
    letter-spacing: 1.5px;
    color: rgba(255, 255, 255, 0.42);
  }
"""

PART1_HTML = f"""<!DOCTYPE html>
<html>
<head><meta charset="utf-8"><style>{COMMON_CSS}
  .top-pill {{
    background: linear-gradient(90deg, rgba(16, 185, 129, 0.22), rgba(56, 189, 248, 0.22));
    border: 2.5px solid #34d399;
    color: #6ee7b7;
  }}
  .pill-dot {{ background: #34d399; box-shadow: 0 0 16px #34d399; }}
  .hl-gold {{
    background: linear-gradient(90deg, #fde047 0%, #fbbf24 50%, #f59e0b 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    filter: drop-shadow(0 6px 24px rgba(251, 191, 36, 0.35));
  }}
  .hl-cyan {{
    background: linear-gradient(90deg, #67e8f9 0%, #38bdf8 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    filter: drop-shadow(0 6px 24px rgba(56, 189, 248, 0.35));
  }}
  .part-banner {{
    background: linear-gradient(135deg, #f59e0b 0%, #fbbf24 100%);
    color: #090d16;
    border: 3px solid #fef08a;
  }}
  .logic-stage {{
    width: 100%;
    padding: 36px;
    border-radius: 36px;
    background: linear-gradient(160deg, rgba(15, 23, 42, 0.88), rgba(9, 13, 28, 0.94));
    border: 2.5px solid rgba(56, 189, 248, 0.38);
    box-shadow: 0 30px 80px rgba(0, 0, 0, 0.65), 0 0 60px rgba(56, 189, 248, 0.14);
    display: flex;
    flex-direction: column;
    gap: 22px;
    transform: rotate(-1.2deg);
  }}
  .card-box {{
    padding: 26px 30px;
    border-radius: 24px;
    display: flex;
    align-items: center;
    justify-content: space-between;
  }}
  .card-p {{
    background: linear-gradient(135deg, rgba(14, 116, 144, 0.38), rgba(15, 23, 42, 0.85));
    border: 2.5px solid #38bdf8;
    box-shadow: 0 0 28px rgba(56, 189, 248, 0.2);
  }}
  .card-q {{
    background: linear-gradient(135deg, rgba(180, 83, 9, 0.38), rgba(15, 23, 42, 0.85));
    border: 2.5px solid #fbbf24;
    box-shadow: 0 0 28px rgba(251, 191, 36, 0.2);
  }}
  .card-label {{
    font-size: 22px;
    font-weight: 800;
    letter-spacing: 2px;
    text-transform: uppercase;
    margin-bottom: 6px;
  }}
  .card-expr {{
    font-size: 46px;
    font-weight: 900;
    letter-spacing: 0.5px;
  }}
  .badge-mini {{
    padding: 12px 22px;
    border-radius: 16px;
    font-size: 26px;
    font-weight: 900;
  }}
  .swap-row {{
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 18px;
    padding: 6px 0;
  }}
  .swap-pill {{
    padding: 12px 28px;
    border-radius: 999px;
    background: linear-gradient(90deg, #10b981, #06b6d4);
    color: #041014;
    font-size: 25px;
    font-weight: 900;
    letter-spacing: 1.5px;
    box-shadow: 0 0 28px rgba(16, 185, 129, 0.45);
  }}
  .tri-strip {{
    margin-top: 6px;
    padding: 20px 26px;
    border-radius: 22px;
    background: rgba(2, 6, 23, 0.72);
    border: 2px solid rgba(148, 163, 184, 0.25);
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 20px;
  }}
</style></head>
<body>
  <div class="bg-mesh"></div>
  <div class="grid-overlay"></div>
  <div class="float-sym" style="top: 60px; left: 46%; font-size: 130px;">⇒</div>
  <div class="float-sym" style="bottom: 40px; left: 38%; font-size: 140px;">⇔</div>
  <div class="float-sym" style="top: 90px; right: 70px; font-size: 110px;">△</div>

  <div class="container">
    <div class="left">
      <div class="top-pill"><span class="pill-dot"></span>CLASS 9 MATHS • CHAPTER 9</div>
      <div class="kicker">NCERT PART II • LOGIC &amp; PROOFS</div>
      <h1>
        <span class="hl-cyan">PROPOSITIONS</span><br>
        &amp; THEIR<br>
        <span class="hl-gold">CONVERSES</span>
      </h1>
      <div class="part-banner">PART 1 • CONCEPTS &amp; ALL EXAMPLES</div>
      <div class="chips">
        <div class="chip">✓ If–Then Statements</div>
        <div class="chip">✓ Counterexamples</div>
        <div class="chip">✓ Examples 1–5 Solved</div>
      </div>
    </div>

    <div class="right">
      <div class="logic-stage">
        <div class="card-box card-p">
          <div>
            <div class="card-label" style="color:#7dd3fc;">Original Statement</div>
            <div class="card-expr">If <span style="color:#38bdf8;">P</span> , then <span style="color:#fbbf24;">Q</span></div>
          </div>
          <div class="badge-mini" style="background:rgba(56,189,248,0.2); color:#7dd3fc; border:2px solid #38bdf8;">P ⇒ Q</div>
        </div>

        <div class="swap-row">
          <div class="swap-pill">⇅ FLIP TO GET CONVERSE</div>
        </div>

        <div class="card-box card-q">
          <div>
            <div class="card-label" style="color:#fde68a;">Converse Statement</div>
            <div class="card-expr">If <span style="color:#fbbf24;">Q</span> , then <span style="color:#38bdf8;">P</span></div>
          </div>
          <div class="badge-mini" style="background:rgba(251,191,36,0.2); color:#fde047; border:2px solid #fbbf24;">Q ⇒ P</div>
        </div>

        <div class="tri-strip">
          <svg width="130" height="96" viewBox="0 0 130 96">
            <polygon points="65,10 16,84 114,84" fill="rgba(52,211,153,0.14)" stroke="#34d399" stroke-width="4" stroke-linejoin="round"/>
            <line x1="34" y1="45" x2="46" y2="51" stroke="#fbbf24" stroke-width="3.5" stroke-linecap="round"/>
            <line x1="96" y1="45" x2="84" y2="51" stroke="#fbbf24" stroke-width="3.5" stroke-linecap="round"/>
            <path d="M 32 84 A 18 18 0 0 0 26 69" fill="none" stroke="#38bdf8" stroke-width="3.5"/>
            <path d="M 98 84 A 18 18 0 0 1 104 69" fill="none" stroke="#38bdf8" stroke-width="3.5"/>
            <circle cx="65" cy="10" r="5" fill="#f8fafc"/>
            <circle cx="16" cy="84" r="5" fill="#f8fafc"/>
            <circle cx="114" cy="84" r="5" fill="#f8fafc"/>
          </svg>
          <div style="flex:1;">
            <div style="font-size:26px; font-weight:900; color:#f8fafc; margin-bottom:4px;">Always True or False?</div>
            <div style="font-size:22px; font-weight:700; color:#34d399;">✓ True Converse &nbsp;•&nbsp; <span style="color:#fb7185;">✗ Counterexample</span></div>
          </div>
        </div>
      </div>
    </div>
  </div>
  <div class="brand-tag">jhadekartik • Class 9 Maths</div>
</body>
</html>
"""

PART2_HTML = f"""<!DOCTYPE html>
<html>
<head><meta charset="utf-8"><style>{COMMON_CSS}
  .bg-mesh {{
    background:
      radial-gradient(circle at 20% 20%, rgba(245, 158, 11, 0.25) 0%, transparent 45%),
      radial-gradient(circle at 82% 28%, rgba(16, 185, 129, 0.24) 0%, transparent 45%),
      radial-gradient(circle at 70% 84%, rgba(56, 189, 248, 0.20) 0%, transparent 48%),
      linear-gradient(135deg, #070917 0%, #11132b 52%, #070b18 100%);
  }}
  .top-pill {{
    background: linear-gradient(90deg, rgba(245, 158, 11, 0.24), rgba(251, 191, 36, 0.20));
    border: 2.5px solid #fbbf24;
    color: #fde047;
  }}
  .pill-dot {{ background: #fbbf24; box-shadow: 0 0 16px #fbbf24; }}
  .hl-amber {{
    background: linear-gradient(90deg, #fde047 0%, #fb923c 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    filter: drop-shadow(0 6px 24px rgba(251, 146, 60, 0.35));
  }}
  .hl-emerald {{
    background: linear-gradient(90deg, #6ee7b7 0%, #10b981 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    filter: drop-shadow(0 6px 24px rgba(16, 185, 129, 0.35));
  }}
  .part-banner {{
    background: linear-gradient(135deg, #10b981 0%, #34d399 100%);
    color: #03150e;
    border: 3px solid #a7f3d0;
  }}
  .proof-stage {{
    width: 100%;
    padding: 36px;
    border-radius: 36px;
    background: linear-gradient(160deg, rgba(15, 23, 42, 0.90), rgba(9, 13, 28, 0.95));
    border: 2.5px solid rgba(251, 191, 36, 0.42);
    box-shadow: 0 30px 80px rgba(0, 0, 0, 0.68), 0 0 60px rgba(245, 158, 11, 0.15);
    display: flex;
    flex-direction: column;
    gap: 24px;
    transform: rotate(1.1deg);
  }}
  .stage-header {{
    display: flex;
    align-items: center;
    justify-content: space-between;
  }}
  .solved-badge {{
    padding: 10px 24px;
    border-radius: 999px;
    background: linear-gradient(90deg, #f59e0b, #ef4444);
    color: #fff;
    font-size: 24px;
    font-weight: 900;
    letter-spacing: 1px;
    box-shadow: 0 0 24px rgba(239, 68, 68, 0.45);
  }}
  .q-grid {{
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 16px;
  }}
  .q-pill {{
    padding: 18px 22px;
    border-radius: 18px;
    font-size: 24px;
    font-weight: 800;
    display: flex;
    align-items: center;
    justify-content: space-between;
  }}
  .q-true {{
    background: rgba(16, 185, 129, 0.14);
    border: 2px solid #34d399;
    color: #a7f3d0;
  }}
  .q-false {{
    background: rgba(244, 63, 94, 0.14);
    border: 2px solid #fb7185;
    color: #fecdd3;
  }}
</style></head>
<body>
  <div class="bg-mesh"></div>
  <div class="grid-overlay"></div>
  <div class="float-sym" style="top: 70px; left: 45%; font-size: 120px;">✓</div>
  <div class="float-sym" style="bottom: 45px; left: 39%; font-size: 135px;">∠</div>

  <div class="container">
    <div class="left">
      <div class="top-pill"><span class="pill-dot"></span>CLASS 9 MATHS • CHAPTER 9</div>
      <div class="kicker">EXERCISE 9.1 FULL SOLUTIONS</div>
      <h1>
        <span class="hl-amber">PROPOSITIONS</span><br>
        &amp; THEIR<br>
        <span class="hl-emerald">CONVERSES</span>
      </h1>
      <div class="part-banner">PART 2 • Q1 TO Q17 STEP-BY-STEP</div>
      <div class="chips">
        <div class="chip">✓ All 17 Questions</div>
        <div class="chip">✓ Every Subpart</div>
        <div class="chip">✓ Chapter Summary</div>
      </div>
    </div>

    <div class="right">
      <div class="proof-stage">
        <div class="stage-header">
          <span style="font-size:26px; font-weight:900; color:#fde047; letter-spacing:1.5px;">PROOF &amp; LOGIC LAB</span>
          <span class="solved-badge">100% SOLVED</span>
        </div>

        <div style="display:flex; align-items:center; justify-content:center; padding: 14px; border-radius:24px; background:rgba(2,6,23,0.72); border:2px solid rgba(148,163,184,0.22);">
          <svg width="430" height="230" viewBox="0 0 430 230">
            <polygon points="215,22 65,200 365,200" fill="rgba(56,189,248,0.10)" stroke="#e2e8f0" stroke-width="4" stroke-linejoin="round"/>
            <line x1="215" y1="22" x2="215" y2="140" stroke="#38bdf8" stroke-width="3.5" stroke-dasharray="8 6"/>
            <line x1="65" y1="200" x2="215" y2="140" stroke="#fbbf24" stroke-width="3.5"/>
            <line x1="365" y1="200" x2="215" y2="140" stroke="#34d399" stroke-width="3.5"/>
            <circle cx="215" cy="140" r="9" fill="#fb7185" stroke="#fff" stroke-width="2.5"/>
            <text x="208" y="14" fill="#f8fafc" font-size="22" font-weight="800">A</text>
            <text x="42" y="214" fill="#f8fafc" font-size="22" font-weight="800">B</text>
            <text x="374" y="214" fill="#f8fafc" font-size="22" font-weight="800">C</text>
            <text x="228" y="146" fill="#fda4af" font-size="22" font-weight="900">I (Incentre)</text>
          </svg>
        </div>

        <div class="q-grid">
          <div class="q-pill q-true"><span>Converse True</span><span>✓</span></div>
          <div class="q-pill q-false"><span>Counterexample</span><span>✗</span></div>
          <div class="q-pill" style="background:rgba(56,189,248,0.14); border:2px solid #38bdf8; color:#bae6fd;"><span>Q1 – Q17</span><span>★</span></div>
          <div class="q-pill" style="background:rgba(251,191,36,0.14); border:2px solid #fbbf24; color:#fde68a;"><span>Rule First</span><span>⇒</span></div>
        </div>
      </div>
    </div>
  </div>
  <div class="brand-tag">jhadekartik • Class 9 Maths</div>
</body>
</html>
"""


def main():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": 1920, "height": 1080})

        for name, html in [
            ("ch9_part1_thumbnail.jpg", PART1_HTML),
            ("ch9_part2_thumbnail.jpg", PART2_HTML),
        ]:
            page.set_content(html, wait_until="load")
            out_path = OUT_DIR / name
            page.screenshot(path=str(out_path), type="jpeg", quality=95)
            print("Saved:", out_path)

        browser.close()


if __name__ == "__main__":
    main()
