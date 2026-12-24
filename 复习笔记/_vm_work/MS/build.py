"""Regenerate marker PDFs and evidence from immutable source PDFs, not previously tagged PDFs."""
from pathlib import Path
from collections import defaultdict
import csv, re, sys, json, html, io
import fitz
from fontTools.ttLib import TTFont
from fontTools import subset
HERE=Path(__file__).resolve().parent
BASE=HERE.parents[1]
BANK=BASE.parent/'化学真题逐题索引'
DB={q['id']:q for q in map(json.loads,(BANK/'questions.jsonl').open()) if q['canonical_id']==q['id'] and q['answer_kind'] in ('ms','external_ms') and q['paper_type']=='P2'}
SOURCES={key:(path,int(i)) for key,path,i in list(csv.reader((HERE/'资料页.tsv').open(),delimiter='\t'))[1:]}
def read(c):
    out=[]
    for line,raw,end,note,refs,start,prompt,source,origin in list(csv.reader((HERE/f'C{c}.tsv').open(),delimiter='\t'))[1:]:
        refs=refs.split()
        pages={DB[q]['paper'] for q in refs}
        p,j=map(int,line.split('.'))
        source=source.split()
        assert origin in ('MS','SME','课本','自拟') and bool(refs)==(origin=='MS')
        assert prompt and (refs or source)
        assert len(source)==len(set(source))
        if refs:assert '自拟' not in source
        assert len(set(refs))==len(refs)
        if origin=='自拟':
            assert note and source[0]=='自拟'
        elif not refs:
            assert source[0].startswith('S' if origin=='SME' else 'B')
        for code in source:
            if code!='自拟':assert (BASE.parent/SOURCES[code][0]).is_file()
        assert 0<=int(start)<(raw.index(end)+len(end) if end else len(raw))
        out.append(dict(c=c,start=int(start),prompt=prompt,origin=origin,src=source,p=p,j=j,raw=raw,stop=raw.index(end)+len(end) if end else len(raw),n=len(pages),refs=refs,note=note))
    return out

def extract(p):
    result=[]
    for b in p.get_text('rawdict')['blocks']:
        for line in b.get('lines',[]):
            chars=[ch for span in line['spans'] for ch in span['chars']]
            s=''.join(ch['c'] for ch in chars).removesuffix(' 非MS').strip()
            if s:
                while chars[0]['c'].isspace():chars.pop(0)
                result.append((s,chars[:len(s)]))
    return result

def layout(p,rows):
    ll=extract(p)
    walls=[]
    for path in p.get_drawings():
        for item in path['items']:
            if item[0]=='re':
                x0,y0,x1,y1=item[1]
                if y1-y0>7:walls.extend([(x0,y0,y1),(x1,y0,y1)])
            if item[0]=='l' and abs(item[1].x-item[2].x)<.2 and abs(item[1].y-item[2].y)>7:
                walls.append((item[1].x,*sorted([item[1].y,item[2].y])))
    groups=defaultdict(list)
    for row in rows:groups[row['j']].append(row)
    moves=[]
    for j,pts in groups.items():
        s,chars=ll[j-1]
        assert pts[0]['raw']==s,(p.number+1,j,s,pts[0]['raw'])
        left,y=chars[0]['origin']
        right=chars[-1]['bbox'][2]
        limit=min([554]+[x-2 for x,y0,y1 in walls if y0<y-2<y1 and right-.6<x]+[cs[0]['origin'][0]-3 for k,(_,cs) in enumerate(ll,1) if k!=j and abs(cs[0]['origin'][1]-y)<7 and cs[0]['origin'][0]>right-.5])
        if right>555:limit=max(limit,right+19)
        before=0
        for pt in pts:
            pt['extra']=30.0 if not pt['n'] else (13.6 if pt['n']<10 else 16.6)
            if pt['stop']<len(chars):pt['extra']+=1.3
            assert before<pt["stop"],pt
            pt['part']=s[before:pt['stop']].strip()
            before=pt['stop']
        need=sum(r['extra'] for r in pts)
        scale=min(1,(limit-left-need)/(right-left))
        if scale<.84:
            for pt in pts:pt['extra']*=.86
            scale=min(1,(limit-left-.86*need)/(right-left))
            if scale<.8 and right-left<10:scale=.84
        if scale<.78:
            print('tight',pts[0]['c'],p.number+1,j,round(scale,2),round(limit),s)
        xshift=0
        for pt in pts:
            x=chars[pt['stop']-1]['bbox'][2]
            pt['x']=left+scale*(x-left)+xshift+1.9
            pt['y']=y-1.6
            pt['size']=.85 if pt['extra']<(29.9 if not pt['n'] else (13.5 if pt['n']<10 else 16.5)) else 1
            xshift+=pt['extra']
        if scale<.99999 or len(pts)>1 or pts[-1]['stop']<len(chars):
            moves.append((left,y,right,scale,[(chars[pt['stop']-1]['bbox'][2],pt['extra']) for pt in pts],chars))
    return moves

def remap(x,y,moves):
    for left,b,right,k,marks,cs in moves:
        if abs(b-y)<1.2 and left-.2<=x<right-.1:
            return left+(x-left)*k+sum(g for pos,g in marks if pos<=x+.18),k,cs
    return x,1,None

def adjust(p,moves,chrome):
    # Preserve original vector glyphs. Each source run uses an absolute text matrix.
    if chrome:
        def run(m):
            r=m[0]
            if '9.3299999 Tf' in r:
                return re.sub(r'<[A-Fa-f0-9]+> Tj','',r)
            a=re.search(r'1 0 0 -1 ([.0-9]+) ([.0-9]+) Tm',r)
            if not a:return r
            x0,y0=map(float,a.groups())
            y=(y0-1123*p.number)*.75
            x=x0
            if not any(abs(b-y)<1.2 for _,b,*_ in moves):return r
            def place(t):
                nonlocal x
                x+=float(t[1] or 0)
                nx,k,_=remap(x*.75,y,moves)
                return f'{k:.6f} 0 0 -1 {nx/.75:.5f} {y0:g} Tm '+t[2]
            return r[:a.end()]+re.sub(r'(?:([.0-9-]+) 0 Td )?(<[A-Fa-f0-9]+> Tj)',place,r[a.end():])
        ref=p.get_contents()[0]
        p.parent.update_stream(ref,re.sub('BT.*?ET',run,re.sub(r'(?s)(\.8784 .6275 .1882 RG.*?\n)S\n',r'\1n\n',p.read_contents().decode('latin1')),flags=re.S).encode('latin1'))
        return
    for ref in p.get_contents():
        r=p.parent.xref_stream(ref).decode('latin1')
        a=re.search(r'1 0 0 1 ([.0-9]+) ([.0-9]+) Tm',r)
        if not a:continue
        x,y=map(float,a.groups())
        nx,k,cs=remap(x,p.rect.height-y,moves)
        if cs is None:continue
        m=re.search(r'\[<([0-9A-Fa-f]+)>\]TJ',r)
        assert m
        i=min(range(len(cs)),key=lambda i:abs(cs[i]['origin'][0]-x))
        glyphs=re.findall('....',m[1])
        ops=[]
        for z,glyph in enumerate(glyphs):
            if i+z>=len(cs):break # trailing whitespace
            xt=cs[i+z]['origin'][0]
            new,sc,_=remap(xt,p.rect.height-y,moves)
            ops.append(f'{sc:.6f} 0 0 1 {new:.5f} {y:.5f} Tm [<{glyph}>]TJ')
        p.parent.update_stream(ref,(r[:m.start()]+'\n'.join(ops)+r[m.end():]).encode('latin1'))

legend='仅文字题   MS 上标为 P2 卷数（2015–25）  无 MS 见所标来源'
def cjk():
    f=TTFont(io.BytesIO(fitz.Font('cjk').buffer))
    sub=subset.Subsetter();sub.populate(text=legend+'无草稿待核课本自拟');sub.subset(f)
    buf=io.BytesIO();f.save(buf);return buf.getvalue()
font=cjk()
yes=(.005,.364,.367)
no=(.675,.229,.045)
def stamp(p,rows,draft):
    p.insert_font(fontname='Hanzi',fontbuffer=font)
    if p.number==0:
        p.insert_text((275,91 if rows[0]['c']==12 else 76),('待核稿    ' if draft else '')+legend,fontname='Hanzi',fontsize=7.55,color=(.23,.29,.37))
    for pt in rows:
        x,y,k,num=[pt[f] for f in ('x','y','size','n')]
        if not num:
            origin=pt['origin']
            if origin=='SME':p.insert_text((x,y),'SME',fontname='hebo',fontsize=5.5*k,color=(.12,.32,.59))
            else:p.insert_text((x,y),origin,fontname='Hanzi',fontsize=6.1*k,color=(.18,.32,.56) if origin=='课本' else (.72,.14,.11))
            p.insert_text((x+13.3*k,y),'无',fontname='Hanzi',fontsize=6*k,color=no)
        p.insert_text((x+(0 if num else 20*k),y),'MS',fontname='hebo',fontsize=5.65*k if not num else 6.05*k,color=yes if num else no)
        if num:p.insert_text((x+9.25*k,y-2.25*k),str(num),fontname='hebo',fontsize=5.2*k,color=yes)
def generate(c,source,dest,draft=True):
    rows=read(c)
    with fitz.open(source) as doc:
        for p in doc:
            selected=[r for r in rows if r['p']==p.number+1]
            moves=layout(p,selected)
            adjust(p,moves,c==12)
            stamp(p,selected,draft)
        data=doc.tobytes(deflate=True,garbage=4)
    dest.write_bytes(data)
    return rows
if __name__=='__main__':
    c=int(sys.argv[1])
    generate(c,Path(sys.argv[2]),Path(sys.argv[3]),'--verified' not in sys.argv)
