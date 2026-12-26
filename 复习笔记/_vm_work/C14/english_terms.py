"""Typeset the edited text in the original 13-page Hydrocarbons edition."""
import argparse
import csv
import hashlib
import io
import itertools
import os
from pathlib import Path
import subprocess

import fitz
from fontTools import subset
from fontTools.ttLib import TTFont


HERE = Path(__file__).resolve().parent
FILE = '主题14_烃.pdf'
ORIGINAL = '052559a14d7aacd908f4377a244742d09eb83d74'
ORIGINAL_SHA = 'd6890c15d246b606dce3fcfd892e80b4e056f9249a0466641a9f3c141baf111f'
# Original face and size, then the right edge of the text area.
STYLES = {
    'title': ('Fb', 18.2, 551), 'band': ('Fb', 14.25, 541),
    'sub': ('Fb', 13.35, 551), 'text': ('Fr', 10.35, 551),
    'box': ('Fr', 10.45, 539), 'explain': ('Fz', 10.35, 539),
    'warn': ('Fr', 10.4, 551),
}


def source(path):
    if path:
        data = path.read_bytes()
    else:
        data = subprocess.check_output(
            ['git', 'show', f'{ORIGINAL}:{HERE.parents[1].name}/{FILE}'], cwd=HERE)
    if hashlib.sha256(data).hexdigest() != ORIGINAL_SHA:
        raise ValueError('The input must be the original uploaded 13-page PDF.')
    return fitz.open(stream=data, filetype='pdf')


def read_plan():
    by_page = {}
    with (HERE/'terms.tsv').open(encoding='utf-8', newline='') as fp:
        for row in csv.DictReader(fp, delimiter='\t'):
            page, a, b = [int(row[k]) for k in ('page', 'first', 'last')]
            plan = by_page.setdefault(page, [])
            assert not plan or plan[-1][1] < a
            assert 0 <= a <= b and row['style'] in STYLES
            plan.append((a, b, row['style'], row['text'].split(r'\n')))
    assert set(by_page) == set(range(1, 14))
    return by_page


def prepare_fonts(doc, plan):
    fonts = {key: fitz.Font(fontbuffer=doc.extract_font(ref)[3])
             for ref, _, _, _, key, *_ in doc[0].get_fonts()}
    root = Path(os.environ.get('CHEM_FONT_ROOT', '/usr/share/fonts'))/'opentype/noto'
    # The embedded CJK fonts are subsets. Use an extra subset only for missing characters.
    extra = {}
    for key, weight in [('Fh', 'Regular'), ('Fj', 'Bold')]:
        missing = {ch for items in plan.values() for _, _, style, lines in items
                   if (STYLES[style][0] in ('Fb', 'Fz')) == (key == 'Fj')
                   for line in lines for ch in line if ord(ch) >= 11904
                   and not fonts[key].has_glyph(ord(ch))}
        if missing:
            font = TTFont(root/f'NotoSansCJK-{weight}.ttc', fontNumber=2)
            sub = subset.Subsetter(options=subset.Options(retain_gids=True))
            sub.populate(text=''.join(sorted(missing)))
            sub.subset(font)
            buf = io.BytesIO()
            font.save(buf)
            extra[key+'New'] = buf.getvalue()
            fonts[key+'New'] = fitz.Font(fontbuffer=buf.getvalue())
    return fonts, extra


def font_key(ch, face, fonts):
    is_bold = face in ('Fb', 'Fz')
    if ord(ch) >= 11904:
        name = 'Fj' if is_bold else 'Fh'
        if not fonts[name].has_glyph(ord(ch)):
            name += 'New'
    elif fonts[face].has_glyph(ord(ch)):
        name = face
    else:
        name = 'Fe' if is_bold else 'Fd'
    assert fonts[name].has_glyph(ord(ch)), (ch, name)
    return name


def typeset(row, style, string, fonts, top):
    face, pt, right = STYLES[style]
    x, y = row['chars'][0][2]
    rgb = ' '.join(f'{v:.8f}' for v in row['color'])
    commands = ['q', f'{rgb} rg']
    for key, run in itertools.groupby(string, key=lambda ch: font_key(ch, face, fonts)):
        font = fonts[key]
        chars = list(run)
        cjk = key.startswith(('Fh', 'Fj'))
        size = pt * .94 if cjk else pt
        gids = ''.join(f'{font.has_glyph(ord(ch)):04x}' for ch in chars)
        commands.append(f'BT 1 0 0 1 {x:.6f} {top-y:.6f} Tm /{key} {size:.4f} Tf [<{gids}>]TJ ET')
        x += sum(.95 if cjk else font.glyph_advance(ord(ch)) for ch in chars) * pt
    assert x <= right + .1, (style, round(x - right, 2), string)
    return ('\n'.join(commands) + '\nQ\n').encode('ascii')


def content_rows(page):
    refs = page.get_contents()
    # Each original text operation is one isolated PDF stream.
    numbers = [i for i, ref in enumerate(refs) if b'BT' in page.parent.xref_stream(ref)]
    trace = page.get_texttrace()
    assert len(numbers) == len(trace)
    return refs, dict(zip(numbers, trace))


def edit(doc, plan):
    fonts, extra = prepare_fonts(doc, plan)
    for page in doc:
        for key, data in extra.items():
            page.insert_font(fontname=key, fontbuffer=data)
        refs, runs = content_rows(page)
        for first, last, style, lines in reversed(plan[page.number+1]):
            ys = {}
            for i in range(first, last+1):
                span = runs[i]  # An intervening shape or non-text stream must not be removed.
                ys.setdefault(round(span['chars'][0][2][1], 2), span)
            assert len(ys) == len(lines), (page.number+1, first)
            new = []
            for pos, line in zip(ys.values(), lines):
                ref = doc.get_new_xref()
                doc.update_object(ref, '<<>>')
                doc.update_stream(ref, typeset(pos, style, line, fonts, page.rect.height))
                new.append(ref)
            refs[first:last+1] = new
        doc.xref_set_key(page.xref, 'Contents', '['+' '.join(f'{x} 0 R' for x in refs)+']')
    doc.set_metadata({'title': '主题 14    Hydrocarbons | AS Chemistry 9701',
                      'subject': '2025–2027 · Hydrocarbons'})


def text(run):
    return ''.join(chr(ch[0]) for ch in run['chars'])


def verify(original, output, plan):
    assert len(original) == len(output) == 13 and original.get_toc() == output.get_toc()
    for a, b in zip(original, output):
        refs, runs = content_rows(a)
        changes = plan[a.number+1]
        replaced = {i for start, end, _, _ in changes for i in range(start, end+1)}
        starts = {start: lines for start, _, _, lines in changes}
        expected = ''.join(''.join(starts[i]) if i in starts else text(run)
                           for i, run in runs.items() if i not in replaced or i in starts)
        actual = ''.join(text(run) for run in b.get_texttrace())
        assert expected == actual and '\ufffd' not in actual, a.number+1
        assert a.rect == b.rect and len(a.get_images()) == len(b.get_images())
        # All original vector paths and all untouched text streams must survive byte for byte.
        keep = iter(original.xref_stream(ref) for i, ref in enumerate(refs) if i not in replaced)
        wanted = next(keep, None)
        for ref in b.get_contents():
            stream = output.xref_stream(ref)
            if stream == wanted:
                wanted = next(keep, None)
            else:
                assert b'BT' in stream
        assert wanted is None and len(a.get_drawings()) == len(b.get_drawings())
        assert b.get_pixmap().width > 580
    print('Verified', len(output), 'pages and', sum(map(len, plan.values())), 'edited blocks.')


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('--input', type=Path, help='User upload, required only without git history')
    cli.add_argument('--output', type=Path, default=HERE.parents[1]/FILE)
    cli.add_argument('--check', action='store_true', help='Check the existing output without writing')
    args = cli.parse_args()
    plan = read_plan()
    with source(args.input) as original:
        if args.check:
            with fitz.open(args.output) as existing:
                verify(original, existing, plan)
        else:
            with source(args.input) as work:
                edit(work, plan)
                result = work.tobytes(deflate=True, garbage=4, no_new_id=True)
            with fitz.open(stream=result, filetype='pdf') as final:
                verify(original, final, plan)
            args.output.write_bytes(result)


if __name__ == '__main__':
    main()
