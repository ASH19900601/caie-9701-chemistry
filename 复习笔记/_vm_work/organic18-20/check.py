"""Check files, references and locations. This is not a chemistry marking procedure."""
from analysis import *
import unicodedata
from lxml import html as lh
import re
def slim(s):
    return re.sub(r'\s+','',unicodedata.normalize('NFKC',s))
ref,src=json.loads((HERE/'refs.json').read_text())
counts=Counter()
bank_keys=set()
all_keys=set()
for c in (18,19,20):
    pdf=next(DEST.glob(f'主题{c}_*.pdf'))
    d=fitz.open(pdf)
    assert len(d)==len(d.get_toc())=={18:6,19:4,20:4}[c]
    chart=rows(f'C{c}.tsv')
    table=rows(f'T{c}_index.tsv')
    html1=(DEST/f'主题{c}_MS出处.html').read_text()
    html2=(DEST/f'主题{c}_逐题分析.html').read_text()
    h1=lh.fromstring(html1)
    h2=lh.fromstring(html2)
    assert len(h1.xpath('//main/details'))==len(chart)
    assert len(h2.xpath('//main/details'))==len(table)+sum(str(c)==t[0] for t in rows('2026.tsv'))
    assert hashlib.sha256(pdf.read_bytes()).hexdigest() in html2
    for i,p in enumerate(d,1):
        tx=p.get_text()
        assert '\ufffd' not in tx and '\x00' not in tx
        ws=p.get_text('words')
        assert all(w[0]>34 and w[2]<557 and w[1]>13 and w[3]<834 for w in ws),[w for w in ws if w[2]>=557 or w[0]<34]
        pv=[a for a in chart if a[0].startswith(str(i)+'.')]
        assert tx.count('MS')==len(pv)+(i==1),(c,i,tx.count('MS'),len(pv))
        for pos,t,origin,num,ids,codes,note in pv:
            counts[origin]+=1
            assert slim(t) in slim(tx),(c,pos,t)
            ev=[DB[k] for k in ids.split()]
            assert len({x['paper'] for x in ev})==int(num)
            assert all(x['answer_kind'] in ('ms','external_ms') and x['paper_type']=='P2' for x in ev)
            assert (bool(int(num))==(origin=='MS')) and (ev or codes)
            assert slim(t) in slim(h1.text_content())
            for key in codes.split():
                file,pg=src[key]
                with fitz.open(DEST.parent/file) as vol:
                    assert 1<=pg<=len(vol)
    for k,ty,sub,pp,state,note in table:
        all_keys.add(k)
        if ty=='标签':bank_keys.add(k)
        assert k in html2
        assert all(g in guides for g in sub.split(','))
        if DB[k]['answer_kind']=='blank':assert state=='评分缺图'
    print(c,len(d),'pages',len(chart),'markers',len(table),'index rows')
print(counts,'main distinct',len(bank_keys),'with extras',len(all_keys))
