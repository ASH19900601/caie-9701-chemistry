"""Standalone, searchable index. Uses the same rows that are placed on the PDF."""
from build import SOURCES,BASE,BANK,DB,read,Path,html,sys
from urllib.parse import quote
import json
from collections import defaultdict
H=html.escape
url='https://github.com/ASH19900601/caie-9701-chemistry/blob/main/'+quote(BANK.name)+'/'
template="""<!DOCTYPE html><html lang="zh-Hans"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>主题 {} · 文字题出处</title><style>
*{{box-sizing:border-box}}body{{margin:auto;padding:1em;color:#17283d;font:16px/1.6 system-ui,sans-serif;background:#f6f8fb;max-width:970px}}header{{padding:4px 6px}}h1{{font-size:1.7rem;color:#104579;margin:.45rem 0}}small,aside{{color:#50647d;font-size:.87rem}}nav{{display:flex;flex-wrap:wrap;position:sticky;top:0;background:#f6f8fb;gap:.5rem;padding:.65em 0;align-items:center;border-bottom:2px solid #1456a4}}input,select{{font:inherit;min-width:0;background:white;border:1px solid #adbed1;border-radius:.4rem;padding:.33em}}input{{flex:1 1 170px}}details{{margin:.5em 0;background:white;border:1px solid #dee7f1;border-radius:.5rem}}summary{{cursor:pointer;padding:.65rem}}b{{display:inline-block;float:right;color:#006365;margin-left:.55em}}b.z{{color:#a34313}}section{{padding:0 1em .6em;overflow-wrap:anywhere}}summary span{{display:inline-block;color:#50647d;font-size:.82rem;min-width:4.5em}}article{{border-top:1px solid #d8e3ed;padding:.55em .25em}}a,h3{{color:#1453a1}}a{{margin-left:.65rem}}pre{{white-space:pre-wrap;margin:.2em 0;font: .94rem/1.5 Georgia,serif}}mark{{background:#e5f3fb}}p{{margin:.5em 0}}h3{{font-size:.94rem;margin:.6rem 0 .2rem}}sup{{font-size:.78em}}@media print{{nav{{display:none}}}}
</style><header><small>CAIE 9701　 /　 2015–2025　 /　 Paper 2</small><h1>主题 {}　文字题出处</h1>
<p>只列定义、文字描述及解释。按笔记页码和出现顺序排列。点开可看评分文字、题号、SME 或课本页码。链接打开仓库原件，需联网。p. 是笔记页码，其后是原稿行号。跨行句按末行定位。</p>
<p><strong>MS³</strong> 表示 3 份独立 P2 评分文件支持这个作答点。同卷多处只计一份。<strong>无 MS</strong> 表示在所用索引中未找到直接给分的文字。前面的 SME、课本或自拟标明依据。无角标的结构、客观数据和操作步骤不参与统计。</p>
<aside>主依据指可追溯的内容依据。译文、压缩句及同一理由在不同例子中的应用不保证逐字相同。若原稿中某句或其限定条件在 MS、SME 和课本中都找不到直接文字，按自拟处理。自拟条目下的资料仅供查阅相关原理。仅画图、填名称、写方程式、P1 选项和题干给定均不能证明文字答案获分。请连同 AND、OR、ALLOW 等条件阅读。用下拉框筛选主依据，也可搜索正文、题号和资料名称。</aside>
</header><nav><input type="search" id="q" placeholder="查来源、原文、题号" aria-label="搜索"><select id="page" aria-label="页码"><option value="">全部页</option>{}</select><select id="kind" aria-label="依据"><option value="">全部标记</option><option value="y">有 MS</option><option value="n">全部无 MS</option><option value="SME">SME · 无 MS</option><option value="课本">课本 · 无 MS</option><option value="自拟">自拟 · 无 MS</option></select><small id="stat"></small></nav><main>"""
end="""</main><script>
const el=x=>document.getElementById(x),rows=Array.from(document.querySelectorAll('main>details'));
const norm=s=>s.normalize('NFKC').toLowerCase().replace(/\\s/g,'');
const values=rows.map(r=>norm(r.textContent));
function update(){let n=0;rows.forEach((r,i)=>{r.hidden=(el('page').value&&r.dataset.p!==el('page').value)||(el('kind').value&&el('kind').value!==r.dataset.k&&el('kind').value!==r.dataset.origin)||!values[i].includes(norm(el('q').value));if(!r.hidden)n++;});el('stat').textContent=n+' / '+rows.length+' 个标记'}
document.querySelectorAll('input,select').forEach(e=>e.oninput=update);update()
</script></html>"""
def links(q,kind):
    if q[kind+'_source'].startswith('https'):
        return '<a href="'+H(q[kind+'_source'])+'" target="_blank" rel="noopener">外部补页 MS '+str(q['ms_pages'][0])+'</a>'
    parts=[]
    for im in q[kind+'_images']:
        assert (BANK/im).exists(),im
        parts.append(f'<a href="{url+quote(im)}" target="_blank" rel="noopener">{kind.upper()} {Path(im).stem[2:]}</a>')
    return ''.join(parts)
def index(c,dest):
    rows=read(c)
    out=[template.format(c,c,''.join(f'<option value="{i}">第 {i} 页</option>' for i in sorted({r['p'] for r in rows})))]

    for i,r in enumerate(rows,1):
        n,s=r['n'],r['raw']
        start,last,prev,pg=r['start'],r['stop'],r['j'],r['p']
        part=H(r['prompt'])
        tag=f'<b>MS<sup>{n}</sup></b>' if n else '<b class="z">'+r['origin']+' · 无 MS</b>'
        out.append(f"""<details id="p{i}" data-origin="{r['origin']}" data-p="{pg}" data-k="{'y' if n else 'n'}"><summary>{tag}<span>p.{pg} · {prev}</span>{part}</summary><section>""")
        out.append(f'<aside>PDF 原行　{H(s[:start])}<mark>{H(s[start:last])}</mark>{H(s[last:])}</aside>')
        out.append('<p>主依据　<strong>'+r['origin']+'</strong></p>')
        if r['origin']=='自拟' and len(r['src'])>1:out.append('<aside>下列资料只支持相关原理或部分条件。</aside>')
        for code in r['src']:
            if code=='自拟':continue
            path,pgno=SOURCES[code]
            label=('SME · '+Path(path).stem.replace('-',' ').title() if code.startswith('S') else '课本 · 印刷第 '+code[1:]+' 页')
            href='https://github.com/ASH19900601/caie-9701-chemistry/blob/main/'+quote(path)
            out.append(f'<div class="book"><a href="{href}" target="_blank" rel="noopener">{H(label)}　↗</a>　分卷 PDF 第 {pgno} 页</div>')
        if r['note']:out.append('<p>'+H(r['note'])+'</p>')
        papers=defaultdict(list)
        for key in r['refs']:papers[DB[key]['paper']].append(DB[key])
        assert len(papers)==n
        if not n:out.append('<p>在所用的 P2 评分索引中没有找到可直接计入的记录。请保留笔记里的条件和解释。</p>')
        for paper,qs in papers.items():
            out.append(f'<h3>{H(paper)}　·　计 1 份</h3>')
            for q in qs:
                out.append('<article><strong>'+H(q['reference'])+'</strong>　'+H(q['id'])+links(q,'qp')+links(q,'ms')+'<aside>索引摘要　'+H(q['focus'])+'</aside><pre>'+H(q['answer'])+'</pre><details><summary>查看索引题干</summary><section><pre>'+H((q['context']+'\n'+q['question_text']).strip())+'</pre></section></details></article>')
        out.append('</section></details>')
    out.append(end);dest.write_text(''.join(out))
    print(c,len(rows),sum(bool(r['n']) for r in rows),len(set(key for r in rows for key in r['refs'])))
if __name__=='__main__':index(int(sys.argv[1]),Path(sys.argv[2]))
