"""Print the editable, self-contained HTML notes for topics 1 to 3."""
import argparse
from collections import Counter
import os
from pathlib import Path
import re
import unicodedata

import fitz
from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
STYLE = """
@page {size:A4;margin:14mm 16mm 17mm;
 @bottom-left {content:"9701 AS CHEMISTRY    /    TOPIC %02d";font:8pt "Liberation Sans";color:#61788d;}
 @bottom-right {content:counter(page)"    /    "counter(pages);font:8pt "Liberation Sans";color:#61788d;}}
body {font-family:"Liberation Serif","Noto Serif CJK SC","DejaVu Sans","Noto Sans Math",serif;}
.sheet {padding:0; margin:0}
figure img {max-height:178mm;max-width:90%%;width:auto;height:auto;object-fit:contain;}
tr {break-inside:avoid}
.box:has(figure) {break-inside:auto}
h2,h3,h4 {break-after:avoid;}
"""
TABLES = """
body {line-height:1.365}
td,th {padding:3pt 5pt}
table {break-inside:auto}
thead {display:table-header-group}
figure {break-inside:avoid}
"""


def counts(s):
    return Counter(re.sub(r'\s+', '', unicodedata.normalize('NFKC', s)))


def build(browser, topic):
    filename, = HERE.parents[1].glob(f'主题{topic}_*.html')
    p = browser.new_page(locale='zh-CN')
    p.emulate_media(media='print')
    p.set_content(filename.read_text(encoding='utf-8'))
    p.add_style_tag(content=STYLE % topic)
    if topic == 2:
        p.add_style_tag(content=TABLES)
    p.evaluate('document.fonts.ready')
    p.evaluate('Promise.all([...document.images].map(img => img.decode()))')
    expected = p.locator('.sheet').inner_text()
    data = p.pdf(prefer_css_page_size=True, print_background=True, outline=True)
    with fitz.open(stream=data, filetype='pdf') as doc:
        contents = ''.join(g.get_text() for g in doc)
        assert not counts(expected) - counts(contents), topic
        assert '\ufffd' not in contents
        images = sum(len(g.get_image_info()) for g in doc)
        assert images == p.locator('img').count()
        for i, g in enumerate(doc, 1):
            words = [v for v in g.get_text('words') if v[1] < 794]
            assert words and min(v[0] for v in words) > 24 and max(v[2] for v in words) < 570, (topic,i)
        print(filename.name, len(doc), 'pages,', images, 'images')
    p.close()
    (HERE/f'9701_T{topic:02d}.pdf').write_bytes(data)


if __name__ == '__main__':
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('topics', nargs='*', type=int)
    requested = cli.parse_args().topics or (1, 2, 3)
    with sync_playwright() as engine:
        browser = engine.chromium.launch(executable_path=os.getenv('CHROMIUM', '/usr/bin/chromium'),
                                         args=['--disable-dev-shm-usage'])
        for topic in requested:
            assert 1 <= topic <= 3
            build(browser, topic)
        browser.close()
