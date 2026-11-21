"""
Renders videos/tangent_trial_9x16/story.js at full 1080x1920 (9:16 portrait)
without clipping at 720p, muxing with videos/tangent_trial_shared/voiceover.wav.
"""
import asyncio
import base64
import functools
import http.server
import subprocess
import threading
from pathlib import Path
from playwright.async_api import async_playwright

ROOT = Path(__file__).resolve().parent.parent
WORK = ROOT / "videos" / "tangent_trial_9x16"
VO = ROOT / "videos" / "tangent_trial_shared" / "voiceover.wav"
OUT = WORK / "final.mp4"


def start_server(directory: Path):
    handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(directory))
    httpd = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
    port = httpd.server_address[1]
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    return httpd, f"http://127.0.0.1:{port}"


async def main():
    story_js = (WORK / "story.js").read_text()
    html = f"""<!doctype html>
<html>
<head>
<meta charset="utf-8">
<link rel="stylesheet" href="/ai-video-editor/assets/fonts/fonts.css">
<style>html, body {{ margin: 0; padding: 0; background: #000; overflow: hidden; }}</style>
</head>
<body>
<canvas id="c" width="1080" height="1920" style="width:1080px;height:1920px;display:block;"></canvas>
<script>
{story_js}
const canvas = document.getElementById('c');
const ctx = canvas.getContext('2d');
window.renderAt = (t) => {{
  window.EDIT.draw(ctx, t, 1080, 1920);
  return canvas.toDataURL('image/jpeg', 0.92);
}};
</script>
</body>
</html>"""
    html_path = WORK / "render_9x16.html"
    html_path.write_text(html)

    httpd, base_url = start_server(ROOT)
    try:
        async with async_playwright() as p:
            launch_args = ["--force-color-profile=srgb", "--disable-background-timer-throttling", "--disable-renderer-backgrounding", "--allow-file-access-from-files"]
            try:
                browser = await p.chromium.launch(channel="chromium", args=launch_args)
            except Exception:
                chrome_path = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
                browser = await p.chromium.launch(executable_path=chrome_path if Path(chrome_path).exists() else None, args=launch_args)
            page = await browser.new_page(viewport={"width": 1200, "height": 900}, device_scale_factor=1)
            await page.goto(f"{base_url}/videos/tangent_trial_9x16/render_9x16.html")
            dur = float(await page.evaluate("async () => { await document.fonts.ready; return window.EDIT.D; }"))
            await page.evaluate("""async () => {
                await Promise.all([
                    document.fonts.load('700 22px "Kalam"'),
                    document.fonts.load('600 20px "Kalam"'),
                    document.fonts.load('700 15px "Inter"'),
                    document.fonts.load('800 13px "Inter"'),
                ]);
            }""")
            fps = 30
            total_frames = int(round(dur * fps))
            print(f"Rendering {total_frames} frames ({dur:.2f}s) at 1080x1920...", flush=True)

            cmd = [
                "ffmpeg", "-y",
                "-f", "image2pipe", "-vcodec", "mjpeg", "-r", str(fps), "-i", "-",
                "-i", str(VO),
                "-c:v", "libopenh264", "-pix_fmt", "yuv420p", "-b:v", "2500k",
                "-c:a", "aac", "-b:a", "192k",
                "-shortest", str(OUT),
            ]
            proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
            for f in range(total_frames):
                t = f / fps
                data_url = await page.evaluate(f"window.renderAt({t:.6f})")
                jpg = base64.b64decode(data_url.split(",", 1)[1])
                proc.stdin.write(jpg)
                if (f + 1) % 300 == 0 or f + 1 == total_frames:
                    print(f"  {f + 1}/{total_frames} frames", flush=True)
            proc.stdin.close()
            rc = proc.wait()
            if rc != 0:
                raise RuntimeError(proc.stderr.read().decode())
            await browser.close()
    finally:
        httpd.shutdown()
    print(f"Done: {OUT}")


if __name__ == "__main__":
    asyncio.run(main())
