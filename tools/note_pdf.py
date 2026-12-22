"""Print an existing self-contained note, preserving the chemistry template's @page rules."""
import argparse
from pathlib import Path
from playwright.sync_api import sync_playwright

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("html", type=Path)
parser.add_argument("--channel", help="Use msedge or chrome instead of Playwright Chromium")
args = parser.parse_args()
source = args.html.resolve(strict=True)
with sync_playwright() as driver:
    browser = driver.chromium.launch(channel=args.channel, headless=True)
    page = browser.new_page(viewport={"width": 892, "height": 1040})
    page.goto(source.as_uri())
    page.evaluate("document.fonts.ready")
    missing = page.evaluate("""() => [...document.images].filter(i =>
        !i.complete || !i.naturalWidth || !i.src.startsWith('data:')).map(i => i.alt)""")
    if missing:
        raise ValueError(f"Check unembedded or missing figures: {missing}")
    dest = source.with_suffix(".pdf")
    page.pdf(path=str(dest), prefer_css_page_size=True, print_background=True, outline=True)
    browser.close()
    print(dest)
