"""Build the completely offline atlas from checked source PDFs and reaction records."""
from pathlib import Path
import base64, json, re, hashlib, tempfile, io, sys
from functools import lru_cache
import fitz
from PIL import Image

HERE = Path(__file__).resolve().parent
NOTES = HERE.parents[1]
output = NOTES/'9701_Reaction_Map.html'
CACHE = Path(tempfile.gettempdir())/'9701-atlas-cache'
CACHE.mkdir(exist_ok=True)
cross = '1.13 2.29 3.17 3.18 7.5 11.3 12.7 12.8'.split()
figs = {'br2':('14.8',80,337,552,466),'hbr':('14.8',80,572,552,702),
        'sn2':('15.4',105,357,548,483),'sn1':('15.5',80,392,550,482),
        'cn':('19.2',170,304,450,409),'nh':('19.1',102,407,522,494),
        'hcn':('17.3',87,292,550,439),'cyclic':('18.6',80,411,542,514),
        'pol':('20.1',47,395,547,656)}
@lru_cache(None)
def book(c):
    if c=='AS':
        path=next(NOTES.parent.glob('*2025-2027-syllabus*.pdf'))
    elif int(c)<4:
        path=HERE.parent/f'early-pdf/9701_T{int(c):02}.pdf'
    else:
        paths=list(NOTES.glob(f'主题{c}_*.pdf'))
        assert len(paths)==1,paths
        path=paths[0]
    return fitz.open(path),hashlib.sha256(path.read_bytes()).hexdigest()
def page(ref):
    c,p=ref.split('.')
    doc,sha=book(c)
    return doc[int(p)-1],sha

@lru_cache(None)
def lines(ref):
    return page(ref)[0].get_text().splitlines()
def quote(raw,refs):
    if isinstance(raw,list): return [quote(v,refs) for v in raw]
    if isinstance(raw,dict): return {k:quote(v,refs) for k,v in raw.items()}
    if not isinstance(raw,str) or not raw.startswith('@'):return raw
    ref,i,j=re.fullmatch(r'@(\d+\.\d+):(\d+)(?:-(\d+))?',raw).groups()
    if ref not in refs:refs.append(ref)
    values=lines(ref)
    assert 1<=int(i)<=int(j or i)<=len(values),raw
    s=' '.join(row.strip() for row in values[int(i)-1:int(j or i)])
    s=re.sub(r'(?<=[\u3400-\u9fff，。、；（）]) +(?=[\u3400-\u9fff，。、；（）])','',s)
    if raw in ['@17.2:34','@17.2:35']:
        s=re.sub('   +','  ·  ',s)
    return re.sub(' +',' ',s)
def expand(row):
    refs=row.get('src',[])[:]
    o=quote(row,refs)
    o['src']=list(dict.fromkeys(refs))
    return o
def webp(ref,box=()):
    p,sha=page(ref)
    scale=3.6 if box else 1280/p.rect.width
    name=f'{sha[:14]}-{ref}.{box}-{scale:.4f}-v2.webp'
    asset=CACHE/name
    if not asset.exists():
        pix=p.get_pixmap(matrix=fitz.Matrix(scale,scale),clip=fitz.Rect(box) if box else None,alpha=False)
        im=Image.frombytes('RGB',(pix.width,pix.height),pix.samples)
        im.save(asset,'WEBP',quality=92 if box else 79,method=5)
    return 'data:image/webp;base64,'+base64.b64encode(asset.read_bytes()).decode()
def images():
    refs=cross+[f'{c}.{p+1}' for c in range(13,23) for p in range(len(book(str(c))[0]))]+[f'AS.{i}' for i in range(29,39)]
    imgs={ref:webp(ref) for ref in refs}
    imgs.update({k:webp(ref,box) for k,(ref,*box) in figs.items()})
    print(len(refs),'pages +',len(figs),'figures',sum(map(len,imgs.values()))//1000,'kB')
    return imgs
def compile_data(img):
    import hydro,oxygen,tests,guide,paths
    rows=[expand(r) for r in hydro.rows+oxygen.rows]
    tests=[expand(t) for t in tests.rows]
    more=guide.more
    for r in rows:
        for ref in more.get(r['id'],[]):
            if ref not in r['src']:r['src'].append(ref)
        assert all(isinstance(r[k],list) and r[k] for k in ('sy','a','b','methods','src')),r['id']
        assert not set(r['a']+r['b'])-guide.nodes.keys(),r
        assert all('reagent' in m or 'conditions' in m for m in r['methods']),r
    notes={k:expand(n) for k,n in guide.support.items()}
    mech={k:expand(n) for k,n in guide.mechanisms.items()}
    assert all(r['mech'] in mech for r in rows if 'mech' in r)
    for t in tests:
        assert not set(t['nodes'])-guide.nodes.keys(),t['id']
    for entry in rows+tests+list(mech.values())+list(notes.values()):
        assert not set(entry['src'])-img.keys(),(entry.get('id'),set(entry['src'])-img.keys())
    assert len(set(x['id'] for x in rows+tests))==len(rows+tests)
    for n in guide.nodes.values():
        assert set(n['src'])<=img.keys(), n['id']
    for _,_,_,src in guide.issues:
        assert set(src.split())<=img.keys(),src
    for r in rows:
        for ref in notes.get('raw-'+r['id'],{}).get('src',[]):
            if ref not in r['src']:r['src'].append(ref)
    data=dict(nodes=guide.nodes,rx=rows,tests=tests,mech=mech,info=notes,issues=guide.issues,paths=paths.build(rows),images=img)
    assert {s[2] for s in data['paths']['steps']}=={r['id'] for r in rows}
    assert all(s[-1] in img for s in data['paths']['steps'])
    print(len(guide.nodes),'classes,',len(rows),'reactions,',sum(len(r['methods']) for r in rows),'methods,',len(tests),'tests')
    return data
if __name__=='__main__':
    img=images()
    if '--assets' in sys.argv:sys.exit(0)
    data=compile_data(img)
    html=(HERE/'shell.html').read_text()
    for marker,files in [('STYLE',['atlas.css']),('LOGIC',['graph.js','ui.js'])]:
        html=html.replace('/*'+marker+'*/','\n'.join((HERE/f).read_text() for f in files))
    html=html.replace('/*DATA*/',json.dumps(data,ensure_ascii=False,separators=(',',':')).replace('</','<\\/'))
    output.write_text(html)
    print(output,output.stat().st_size)
