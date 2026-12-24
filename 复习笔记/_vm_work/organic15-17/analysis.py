"""Make the per-question reading index, preserving the distinction between the key and commentary."""
from pathlib import Path
import csv, html, json, hashlib, re
from urllib.parse import quote
from collections import Counter
import fitz
HERE=Path(__file__).resolve().parent
DEST=HERE.parents[1]
BANK=DEST.parent/'化学真题逐题索引'
DB={x['id']:x for x in map(json.loads,(BANK/'questions.jsonl').open()) if x['id']==x['canonical_id'] and x['answer_kind']!='withdrawn'}
BASE='https://github.com/ASH19900601/caie-9701-chemistry/blob/main/'
S1='https://github.com/Origami0410/Chem/blob/claude/pensive-newton-xu8g8s/chem9701_p1/CIE_9701_AS_P1_Topical_2020-2026.pdf'
S2='https://github.com/Origami0410/Chem/blob/claude/skill-review-3omjs4/9701_P2_SQ/deliverables/9701_P2_SQ_by_Unit_2020-2026_Mark_Schemes.pdf'
H=html.escape
def rows(file,header=True):
    data=list(csv.reader((HERE/file).open(),delimiter='\t'))
    return data[int(header):]
guides={g:(s,t) for g,s,t in rows('guides.tsv',False)}
def link(href,label):
    return f'<a href="{H(href)}" target="_blank" rel="noopener">{H(label)}</a>'
def links(x):
    out=[]
    for kind,title in [('qp','题面'),('ms','评分' if x['paper_type']=='P2' else '答案')]:
        if x[kind+'_source'].startswith('https:'):
            out.append(link(x[kind+'_source'],'外部 MS 第 '+str(x['ms_pages'][0])+' 页'))
            continue
        for im in x[kind+'_images']:
            assert (BANK/im).is_file(),im
            out.append(link(BASE+quote(BANK.name+'/'+im),title+' '+Path(im).stem[2:]))
    return '　'.join(out)
style="""<!doctype html><html lang="zh-CN"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><style>
*{box-sizing:border-box}body{max-width:1020px;margin:auto;padding:1.2rem;color:#172e48;background:#f4f7fb;font:16px/1.58 system-ui,sans-serif}
h1{color:#094d8a;font-size:1.7rem;margin:.3em 0}h2{font-size:1.15rem;margin:1em 0 .4em}b,a{color:#124e8a}label,small,aside{color:#49617c;font-size:.92em}
a{margin-right:.5em}summary{padding:.7rem;cursor:pointer}details{border:1px solid #d7e0ea;border-radius:8px;margin:.55rem 0;background:white}
summary span{font-size:.9em;color:#006967;float:right;margin-left:.4em}summary div{padding-left:1.3em;font-size:.94rem}
section{padding:.1rem 1.15rem .7rem}pre{white-space:pre-wrap;overflow-wrap:anywhere;font:1em/1.5 Georgia,serif}
section div{margin:.55em 0;padding:.5em .8em;background:#edf4fc}p{margin:.65rem 0}nav{position:sticky;top:0;display:flex;gap:6px;flex-wrap:wrap;align-items:center;background:#f4f7fb;padding:.6em 0;border-bottom:2px solid #064f93}
input,select{font:inherit;min-width:0;border:1px solid #9bacbe;padding:.36em .25em;border-radius:5px;color:#14385a;background:white}
input{flex:1 1 145px}em{color:#954320;font-style:normal}h3{font-size:1em;color:#06685d}footer{overflow-wrap:anywhere;font-size:.8rem}
@media(max-width:580px){body{padding:.6rem}summary span{float:none;display:block}nav{position:static}}@media print{nav{display:none}}
</style>"""
js=r"""</main><script>
const $=id=>document.getElementById(id), rs=Array.from(document.querySelectorAll('main>details'));
const norm=s=>s.normalize('NFKC').toLowerCase().replace(/\s+/g,'');
const content=rs.map(x=>norm(x.textContent));
function filter(){let count=0;const q=norm($('q').value);rs.forEach((r,i)=>{
r.hidden=!content[i].includes(q)||['kind','src','st','pg'].some(k=>$(k).value&&!r.dataset[k].split(',').includes($(k).value));if(!r.hidden)count++});
$('num').textContent=count+' / '+rs.length+' 条'}
document.querySelectorAll('input,select').forEach(el=>el.oninput=filter);filter();
</script></html>"""
def selector(id,label,values):
    return '<select aria-label="'+label+'" id="'+id+'"><option value="">'+label+'</option>'+''.join(f'<option value="{i}">{i}</option>' for i in values)+'</select>'
def build(c):
    f=next(DEST.glob(f'主题{c}_*.pdf'))
    title=f'主题 {c}　{f.stem.split("_")[1]}'
    pages=len(fitz.open(f))
    sig=hashlib.sha256(f.read_bytes()).hexdigest()
    rr=rows(f'T{c}_index.tsv')
    tagged=[r[0] for r in rr if r[1]=='标签']
    assert set(tagged)=={i for i,q in DB.items() if any(v.split('.')[0]==str(c) for v in q['topics'])}
    assert len(rr)==len(set(r[0] for r in rr))
    supp=[r for r in rows('2026.tsv') if r[0]==str(c)]
    num=Counter(DB[k]['paper_type'] for k in tagged)
    out=[style,f'<title>{title} · 逐题分析</title><small>9701 AS CHEMISTRY　/　2025–2027 考纲</small><h1>{title}　逐题分析</h1>',
      f'<p>主库标签 {len(tagged)} 条（P1 {num["P1"]}、P2 {num["P2"]}），另补查 {len(rr)-len(tagged)} 条，2026 年另列 {len(supp)} 条。跨章节记录可能重叠。'
      f'{link(BASE+quote("复习笔记/"+f.name),"对应 PDF")}共 {pages} 页。</p>',
      '<aside>依主库逐题索引、旧稿分类和本次跨章补查编排。展开后先看题干，再核本章规则与答案。摘要、页码和解题思路为编者整理。P1 官方只给选项，旧 Section B 的组合以该卷题头为准。表格、图式和评分限制请以原页为准。这里的数量表示索引范围，尚未对照最终 PDF 逐一独立作答全部原卷，不能当作满分覆盖率。2026 年另用补充题集，不计入正文角标。</aside>',
      '<nav><input aria-label="搜索题号或关键词" id="q" placeholder="题号、关键词或考纲小项">',
      selector('kind','卷别',['P1','P2']),selector('src','来源',['标签','补查','2026']),selector('pg','笔记页',range(1,pages+1)),selector('st','范围',sorted({r[4] for r in rr})+['补充卷']),'<small id="num"></small></nav><main>']
    for key,src,goals,pp,state,note in rr:
        x=DB[key]
        assert pp=='-' or all(1<=int(i)<=pages for i in pp.split(','))
        ty=x['paper_type']
        focus=x['focus']
        if '更正摘要' in note:focus='相同条件下比较卤代烃的取代速率和醇的产率。'
        if '旧摘要的“伯仲”' in note:focus='比较伯、叔卤代烃取代机理及烷基诱导效应。'
        pg='不入正文' if pp=='-' else '笔记 p. '+pp.replace(',','、')
        out.append(f'<details data-kind="{ty}" data-src="{src}" data-st="{state}" data-pg="{pp}"><summary><span>{src}　{state}　{pg}</span><b>{key}</b>　{H(x["reference"])}<div>{H(focus)}</div></summary><section>')
        out.append(f'<small>{ty}　{H(str(x["marks"]))} 分　主库标签 {H(" / ".join(x["topics"]))}　{links(x)}</small>')
        text=(x['context']+'\n'+x['question_text']).strip()
        out.append(f'<h3>题设与问题</h3><pre>{H(text)}</pre>')
        for g in goals.split(','):
            p,t=guides[g]
            out.append(f'<div><b>{H(g)}</b>　{H(t)}</div>')
        if note:out.append(f'<p><b>本题补注　</b>{H(note)}</p>')
        label={'blank':'评分图空白，以下仅为题面推导','external_ms':'补充评分页的索引整理','key':'官方答案字母','ms':'P2 评分索引文字，图示和限制见评分页'}[x['answer_kind']]
        out.append(f'<details><summary>{label}</summary><section><pre>{H(x["answer"])}</pre></section></details></section></details>')
    for _,key,pp,slot,a,reason in supp:
        ty='P2' if a=='MS' else 'P1'
        name='评分册' if ty=='P2' else '选择题册'
        out.append(f'<details data-kind="{ty}" data-src="2026" data-st="补充卷" data-pg="{pp}"><summary><span>2026　补充卷　笔记 p. {pp}</span><b>{key}</b>　{ty}</summary><section>{link(S2 if ty=="P2" else S1,name+"第 "+slot+" 页")}<p><b>{a}　</b>{H(reason)}</p></section></details>')
    out.append(f'<footer>对应 PDF 的 SHA-256　{sig}</footer>'+js)
    (DEST/f'主题{c}_逐题分析.html').write_text(''.join(out))
    print(c,len(rr),len(supp),sig[:12])
if __name__=='__main__':
    for c in (15,16,17):build(c)
