"""Combine topics 13–22 with nested bookmarks, preserving each original page."""
import argparse
from pathlib import Path

import fitz


ROOT = Path(__file__).resolve().parents[2]
OUTPUT = ROOT / '9701_T13-T22.pdf'
TITLES = (
    'Introduction to organic chemistry', 'Hydrocarbons', 'Halogen compounds',
    'Hydroxy compounds', 'Carbonyl compounds', 'Carboxylic acids and derivatives',
    'Nitrogen compounds', 'Polymerisation', 'Organic synthesis', 'Analytical techniques',
)


def sources():
    for i, title in enumerate(TITLES, 13):
        file, = ROOT.glob(f'主题{i}_*.pdf')
        yield i, title, file


def compile_book():
    toc, labels = [], []
    with fitz.open() as doc:
        for topic, title, path in sources():
            start = len(doc)
            with fitz.open(path) as part:
                doc.insert_pdf(part)
                toc.append([1, f'{topic}   {title}', start + 1])
                toc.extend([level + 1, text, start + idx] for level, text, idx in part.get_toc())
            labels.append(dict(startpage=start, prefix=f'T{topic}-', style='D', firstpagenum=1))
        doc.set_toc(toc, collapse=1)
        doc.set_page_labels(labels)
        doc.set_pagemode('UseOutlines')
        doc.set_metadata({'title': 'CAIE AS Chemistry 9701  |  Topics 13–22',
                          'subject': 'Organic chemistry and analytical techniques  |  2025–2027'})
        return doc.tobytes(garbage=4, deflate=True, use_objstms=1, no_new_id=True)


def verify(data):
    with fitz.open(stream=data, filetype='pdf') as book:
        start = 0
        actual_toc = book.get_toc()
        expected_toc = []
        for topic, title, path in sources():
            with fitz.open(path) as part:
                expected_toc.append([1, f'{topic}   {title}', start + 1])
                for level, text, idx in part.get_toc():
                    expected_toc.append([level + 1, text, start + idx])
                for idx, original in enumerate(part):
                    copy = book[start + idx]
                    assert copy.get_label() == f'T{topic}-{idx+1}'
                    assert original.rect == copy.rect
                    assert original.get_text() == copy.get_text()
                    assert original.get_pixmap(dpi=108).digest == copy.get_pixmap(dpi=108).digest
                start += len(part)
        assert len(book) == start and actual_toc == expected_toc
        print(len(book), 'pages,', len(actual_toc), 'bookmarks, all pages match')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true', help='Only verify the saved edition')
    args = parser.parse_args()
    data = OUTPUT.read_bytes() if args.check else compile_book()
    verify(data)
    if not args.check:
        OUTPUT.write_bytes(data)
