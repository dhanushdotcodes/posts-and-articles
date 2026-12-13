#!/usr/bin/env python3
"""Render a fixed-size HTML design to a PNG at an exact pixel size.

Usage:
  python3 render.py design.html out.png --width 1500 --height 600 [--scale 1]

Needs: pip install playwright && playwright install chromium
"""
import argparse
import pathlib
import sys


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("html")
    p.add_argument("out")
    p.add_argument("--width", type=int, required=True)
    p.add_argument("--height", type=int, required=True)
    p.add_argument("--scale", type=float, default=1.0, help="device scale factor, 2 = retina export")
    a = p.parse_args()

    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        print("playwright is missing: pip install playwright && playwright install chromium", file=sys.stderr)
        return 1

    src = pathlib.Path(a.html).resolve()
    if not src.exists():
        print(f"not found: {src}", file=sys.stderr)
        return 1
    out = pathlib.Path(a.out).resolve()
    out.parent.mkdir(parents=True, exist_ok=True)

    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        page = browser.new_page(
            viewport={"width": a.width, "height": a.height},
            device_scale_factor=a.scale,
        )
        page.goto(src.as_uri())
        page.wait_for_load_state("networkidle")
        page.evaluate("document.fonts && document.fonts.ready")
        page.screenshot(path=str(out), clip={"x": 0, "y": 0, "width": a.width, "height": a.height})
        browser.close()

    print(f"saved {out} ({int(a.width * a.scale)}x{int(a.height * a.scale)})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
