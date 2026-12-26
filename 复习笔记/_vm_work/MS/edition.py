"""Rebuild and/or validate the annotated edition of topics 9 to 13."""
import argparse, hashlib, re, subprocess, sys, tempfile
from pathlib import Path
import fitz
from lxml import html
from build import SOURCES, BASE, HERE, DB, read, generate, layout, legend
from evidence import index

BASE_COMMIT='32061108682a870ded90c21b2690443a2242ea2b'
NAMES={9:'周期性',10:'第2族',11:'第17族',12:'氮与硫',13:'有机化学基础'}
def source(c, filename, folder, custom):
    if custom:
        return custom
    if c==12:
        return HERE.parent/'C12/v3.pdf'
    path=folder/filename
    if c in (10,11,13):
        # These chapters have edited source drafts and new marker locations.
        subprocess.run([sys.executable, str(HERE.parent/f'C{c}/chapter{c}.py'),
                        '--output', str(path)], check=True, stdout=subprocess.DEVNULL)
        return path
    path.write_bytes(subprocess.check_output(
        ['git','show',f'{BASE_COMMIT}:{BASE.name}/{filename}'],cwd=BASE))
    return path

def visible(s):
    return ''.join(s.split())

def inspect_pdf(c, before, pdf, rows):
    with fitz.open(before) as src, fitz.open(pdf) as dst:
        assert len(src)==len(dst)=={9:7,10:5,11:5,12:10,13:12}[c]
        assert src.get_toc()==dst.get_toc()
        for a,b in zip(src,dst):
            n=b.number+1
            pts=[r for r in rows if r['p']==n]
            layout(a,pts)
            assert a.rect==b.rect and len(a.get_images())==len(b.get_images()),n
            # Compare every original glyph, allowing differences in inter-word spacing.
            old=visible(a.get_text().replace('非MS',''))
            tags=[]
            for t in b.get_texttrace():
                if t['font'] not in ('Helvetica-Bold','Droid Sans Fallback Regular'):continue
                text=''.join(chr(char[0]) for char in t['chars'])
                assert b.rect.contains(fitz.Rect(t['bbox'])),(c,n,text)
                tags.append(text)
            expected=[legend] if n==1 else []
            for r in pts:
                expected.extend(['MS',str(r['n'])] if r['n'] else [r['origin'],'无','MS'])
            assert tags==expected,(c,n,tags[:5],expected[:5])
            new=visible(''.join(s['text'] for block in b.get_text('dict')['blocks']
                for l in block.get('lines',[]) for s in l['spans']
                if 'Droid' not in s['font'] and s['font']!='Helvetica-Bold'))
            assert old==new and '�' not in new and '非MS' not in new,(c,n)
            assert b.get_pixmap(matrix=fitz.Matrix(1,1)).width>580

def inspect_html(c, htmlpath, rows):
    h=html.fromstring(htmlpath.read_text(encoding='utf-8'))
    cards=h.xpath('//main/details')
    assert len(cards)==len(rows)
    for i,(d,r) in enumerate(zip(cards,rows),1):
        assert d.get('data-origin')==r['origin'] and d.get('id')==f'p{i}'
        assert d.get('data-p')==str(r['p'])
        assert d.xpath('./summary/b')[0].text_content()==('MS'+str(r['n']) if r['n'] else r['origin']+' · 无 MS')
        assert d.get('data-k')==('y' if r['n'] else 'n')
        assert r['prompt'] in d.xpath('./summary')[0].text_content()
        assert len(d.xpath('./section/div[@class="book"]'))==len([k for k in r['src'] if k!='自拟'])
        from urllib.parse import unquote
        for block,src in zip(d.xpath('./section/div[@class="book"]'),[z for z in r['src'] if z!='自拟']):
            path,page=SOURCES[src]
            assert unquote(block.xpath('./a/@href')[0]).endswith('/main/'+path)
            assert f'第 {page} 页' in block.text_content()
        refs=r['refs']
        assert len(set(refs))==len(refs)
        assert all(DB[key]['answer'].strip() and DB[key]['paper_type']=='P2' for key in refs)
        papers={DB[k]['paper'] for k in refs}
        assert len(papers)==r['n']==len(d.xpath('./section/h3'))
        assert papers=={x.text_content().split()[0] for x in d.xpath('./section/h3')}
        assert len(refs)==len(d.xpath('./section/article'))
        assert {DB[k]['reference'] for k in refs}==set(d.xpath('./section/article/strong/text()'))
        assert all(a.xpath('./a[starts-with(text(),"QP")]') and a.xpath('./a[contains(text(),"MS")]') for a in d.xpath('./section/article'))
        assert r['raw'] in d.xpath('./section/aside')[0].text_content()
    print('T%d'%c,len(rows),'markers,',sum(bool(r['n']) for r in rows),'supported,',
          len({q for r in rows for q in r['refs']}),'P2 items')

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('topics',nargs='*',type=int)
    ap.add_argument('--rebuild',action='store_true',help='regenerate PDF and HTML after checking')
    ap.add_argument('--input',type=Path,help='provide unmarked PDF instead of git or archived v3')
    args=ap.parse_args()
    if args.input and len(args.topics)!=1:ap.error('use --input with one topic')
    for path in set(f for f,_ in SOURCES.values()):
        with fitz.open(BASE.parent/path) as doc:
            assert all(1<=page<=len(doc) for f,page in SOURCES.values() if f==path)
    for c in args.topics or NAMES:
        name=f'主题{c}_{NAMES[c]}.pdf'
        htmlname=f'主题{c}_MS出处.html'
        with tempfile.TemporaryDirectory() as folder:
            folder=Path(folder)
            src=source(c,name,folder,args.input)
            pdf=BASE/name
            evidence=BASE/htmlname
            rows=read(c)
            if args.rebuild:
                pdf,evidence=folder/'result.pdf',folder/'index.html'
                generate(c,src,pdf,False)
                index(c,evidence)
            inspect_pdf(c,src,pdf,rows)
            inspect_html(c,evidence,rows)
            print(hashlib.sha256(pdf.read_bytes()).hexdigest(),name)
            if args.rebuild:
                (BASE/name).write_bytes(pdf.read_bytes())
                (BASE/htmlname).write_bytes(evidence.read_bytes())
if __name__=='__main__':main()
