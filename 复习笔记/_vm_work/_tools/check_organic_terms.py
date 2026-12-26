"""Locate Chinese organic terms in current study notes, excluding historical research.

Run with Python 3, PyMuPDF and lxml. Reports list candidates for editorial review.
A clean result cannot establish completeness or validate a chemistry answer.
"""
import argparse
from pathlib import Path
import re
import unicodedata

import fitz
from lxml import html

WORK = Path(__file__).resolve().parents[1]
NOTES = WORK.parent
# Match names inside compounds too. Joining line fragments catches wrapped terms.
NAMES = re.compile(
    r'醇|醛|酯|酮|胺|酰|醚|酚|腈|烷|烯|炔|烃|苯|酸酐|碘仿|卤代|卤烷|[氯溴氟碘]代'
    r'|[甲乙丙丁戊己庚辛壬癸](?:酸|基|二酸)|[乳草蚁醋]酸|柠檬酸|丙三醇|甘油'
    r'|氨基酸|蛋白质|多肽|肽键|油脂|脂肪酸|葡萄糖|蔗糖|乳糖|石油|原油|汽油'
    r'|有机(?:化学|物|化合物|分子|溶剂|产物|层|相|合成)|官能团|羟基|羧基|羰基|氰基|氨基|硝基'
    r'|碳[链架]|支链|直链|侧链|取代基|同系物|键线式|结构简式|骨架式|饱和烃'
    r'|手性|立体异构|异构体|同分异构|对映体|顺反异构|顺式|反式|消旋|旋光性|光学活性'
    r'|碳正离子|碳负离子|自由基|亲核|亲电|均裂|异裂|诱导效应|脱羧|卤化反应|裂化'
    r'|加成反应|取代反应|消去反应|聚合|单体|重复单元|加聚|缩聚|银镜|斐林|菲林|托伦'
)
ORGANIC_CHAPTERS = re.compile(
    r'加成|取代|消去|缩合|单键|双键|[叁三]键|基团|[πσ]键|不饱和|通式|开链|(?<![断切])开环|立体构型'
    r'|异构|支化|骨架|主链|侧基|溴水|分子式|最简式|实验式|结构式|水解|加氢|氢化'
    r'|氧化断裂|脱水|回流|蒸馏|机理|过渡态|中间体|裂解|馏分|分馏|衍生物|主产物|副产物'
    r'|红外光谱|质谱|波数|分子离子|碎片离子|基峰'
)


def pdf_path(topic):
    if topic <= 3:
        return WORK / 'early-pdf' / f'9701_T{topic:02}.pdf'
    file, = NOTES.glob(f'主题{topic}_*.pdf')
    return file


def candidates(topic, where, text):
    text = re.sub(r'\s+', '', unicodedata.normalize('NFKC', text))
    if '\ufffd' in text or '\x00' in text:
        yield f'{where} unreadable character'
    patterns = (NAMES, ORGANIC_CHAPTERS) if topic >= 13 else (NAMES,)
    for pattern in patterns:
        for match in pattern.finditer(text):
            s, e = match.span()
            yield f'{where}  {match[0]}  {text[max(0, s-18):e+18]}'


def check(topics):
    pages = web = 0
    hits = []
    for topic in topics:
        with fitz.open(pdf_path(topic)) as doc:
            pages += len(doc)
            for i, page in enumerate(doc, 1):
                hits.extend(candidates(topic, f'T{topic:02} p.{i}', page.get_text()))
            headings = [title for _, title, _ in doc.get_toc()]
            for title in [doc.metadata['title'], *headings]:
                hits.extend(candidates(topic, f'T{topic:02} title', title or ''))
        if topic <= 8 or topic == 11:
            file, = (p for p in NOTES.glob(f'主题{topic}_*.html')
                     if not p.name.endswith(('_逐题分析.html', '_MS出处.html')))
            tree = html.fromstring(file.read_text(encoding='utf-8'))
            text = tree.xpath('//body//text()[not(ancestor::script or ancestor::style)] | //img/@alt')
            hits.extend(candidates(topic, file.name, ' '.join(text)))
            web += 1
    print(f'{len(topics)} PDFs, {pages} pages, {web} HTML notes, {len(hits)} candidates')
    for hit in hits:
        print(hit)
    return int(bool(hits))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('topics', type=int, nargs='*')
    chosen = sorted(set(parser.parse_args().topics or range(1, 23)))
    if not all(1 <= c <= 22 for c in chosen):
        parser.error('AS topics must be between 1 and 22')
    raise SystemExit(check(chosen))
