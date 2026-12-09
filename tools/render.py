"""Render an infographic HTML file to a LinkedIn-ready PNG at 2x.

Canvas size is read from the .canvas element: 1080x1080 (square, tools/square.css, current default)
or 1080x1350 (old portrait, tools/base.css).

Usage: python3 tools/render.py posts/<slug>/image.html posts/<slug>/image.png
Exits non-zero if the content overflows the canvas, so overflow is caught before posting.
"""
import shutil
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

W, H = 1080, 1350


def find_chrome():
    for name in ("google-chrome", "chromium", "chromium-browser"):
        path = shutil.which(name)
        if path:
            return path
    return None


def main(src, out):
    src = Path(src).resolve()
    with sync_playwright() as p:
        chrome = find_chrome()
        browser = p.chromium.launch(executable_path=chrome) if chrome else p.chromium.launch()
        page = browser.new_page(viewport={"width": W, "height": H}, device_scale_factor=2)
        page.goto(src.as_uri())
        page.wait_for_timeout(300)
        page.evaluate("document.fonts.ready")
        w, h = page.evaluate("() => { const c = document.querySelector('.canvas'); return [c.offsetWidth, c.offsetHeight]; }")
        page.set_viewport_size({"width": w, "height": h})
        page.wait_for_timeout(200)
        overflow = page.evaluate(
            """() => {
                const c = document.querySelector('.canvas') || document.body;
                const bad = [];
                document.querySelectorAll('.canvas *').forEach(el => {
                    if (el.scrollWidth > el.clientWidth + 2 && getComputedStyle(el).overflow !== 'visible') bad.push(el.className);
                });
                return {h: c.scrollHeight, w: c.scrollWidth, bad};
            }"""
        )
        page.screenshot(path=out, clip={"x": 0, "y": 0, "width": w, "height": h})
        browser.close()
    if overflow["h"] > h + 1 or overflow["w"] > w + 1:
        print(f"OVERFLOW: content is {overflow['w']}x{overflow['h']}, canvas is {w}x{h}. Shorten text.")
        sys.exit(2)
    print(f"OK: wrote {out}")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
