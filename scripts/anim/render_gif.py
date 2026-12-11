"""Render the README GIFs from the site's animated SVGs to looping GIFs on the brand black.

Each frame inlines the SVG, pauses every CSS animation at an exact time via the
Web Animations API, and is screenshotted by headless Chrome; ffmpeg builds the GIF.

Usage: python3 scripts/anim/render_gif.py [name ...]   (needs Chrome, ffmpeg, Pillow)
"""
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile
import os

CHROME = os.getenv("CHROME", "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")
SITE = pathlib.Path(__file__).resolve().parents[2]
ANIM = SITE / "media/derived/anim"
OUT = SITE / "media/derived/readme"
TMP = pathlib.Path(tempfile.gettempdir()) / "qls-readme-gif"
FPS = 8
BG = "#050505"

# name: (source svg, output width px, loop seconds)
JOBS = {
    "hero": ("hero-home.svg", 640, 5.4),
    "software": ("hero-software.svg", 480, 6.0),
    "ai-ml": ("hero-ai-ml.svg", 480, 4.0),
    "trading": ("hero-trading.svg", 480, 3.0),
    "enterprise": ("hero-enterprise.svg", 480, 4.8),
    "blockchain": ("hero-blockchain.svg", 480, 9.0),
    "admission": ("admission.svg", 720, 3.0),
    "method": ("sec/hero-method.svg", 560, 4.0),
    "references": ("sec/hero-references.svg", 560, 6.8),
    "engagement": ("sec/hero-engagement.svg", 320, 4.8),
}

PAD = 0


def sheet(svg_text, w, h, n, d):
    """One Chrome launch: every frame is a paused copy on a grid; crop afterwards."""
    from PIL import Image
    cols = max(1, min(n, 8000 // w))
    rows = -(-n // cols)
    cells = "".join(f"<div data-t='{round(i * 1000 / FPS)}'>{svg_text}</div>" for i in range(n))
    html = d / "sheet.html"
    html.write_text(
        "<!doctype html><html><head><meta charset='utf-8'><style>"
        f"html,body{{margin:0;background:{BG}}}"
        f"body{{display:grid;grid-template-columns:repeat({cols},{w}px);width:{cols * w}px}}"
        f"div{{width:{w}px;height:{h}px;overflow:hidden}}"
        f"svg{{display:block;width:{w}px;height:{h}px}}"
        "</style></head><body>" + cells +
        "<script>document.getAnimations().forEach(function(a){var c=a.effect.target.closest('[data-t]');"
        "a.pause();a.currentTime=+c.dataset.t;});</script></body></html>",
        encoding="utf-8")
    png = d / "sheet.png"
    subprocess.run([
        CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars",
        f"--window-size={cols * w},{rows * h}", "--virtual-time-budget=2000",
        f"--screenshot={png}", html.as_uri()],
        check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    img = Image.open(png).convert("RGB")
    for i in range(n):
        x, y = (i % cols) * w, (i // cols) * h
        img.crop((x, y, x + w, y + h)).save(d / f"f{i:03d}.png")


def render(name, src, width, loop):
    svg_text = (ANIM / src).read_text(encoding="utf-8")
    vw, vh = (float(x) for x in re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', svg_text).groups())
    w, h = width, round(width * vh / vw)
    svg_text = re.sub(r'\s(width|height)="[^"]*"', "", svg_text, count=2)
    d = TMP / name
    shutil.rmtree(d, ignore_errors=True)
    d.mkdir(parents=True)
    n = round(loop * FPS)
    sheet(svg_text, w, h, n, d)
    OUT.mkdir(parents=True, exist_ok=True)
    gif = OUT / f"{name}.gif"
    subprocess.run([
        "ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", str(d / "f%03d.png"),
        "-vf", "split[a][b];[a]palettegen=max_colors=64:stats_mode=full[p];"
               "[b][p]paletteuse=dither=none:diff_mode=rectangle",
        "-loop", "0", str(gif)], check=True)
    return f"{name}.gif {w + 2 * PAD}x{h + 2 * PAD} {n}f {gif.stat().st_size // 1024}KB"


if __name__ == "__main__":
    names = sys.argv[1:] or list(JOBS)
    for nm in names:
        print(render(nm, *JOBS[nm]), flush=True)
