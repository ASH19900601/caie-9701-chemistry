"""Standalone, searchable index. Uses the same rows that are placed on the PDF."""
from build import BASE,BANK,DB,read,Path,html,sys
from urllib.parse import quote
import json
from collections import defaultdict
H=html.escape
url='https://github.com/ASH19900601/caie-9701-chemistry/blob/main/'+quote(BANK.name)+'/'
template="""<!DOCTYPE html><html lang="zh-Hans"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>主题 {} · MS 出处</title><style>
*{{box-sizing:border-box}}body{{margin:auto;padding:1em;color:#17283d;font:16px/1.6 system-ui,sans-serif;background:#f6f8fb;max-width:970px}}header{{padding:4px 6px}}h1{{font-size:1.7rem;color:#104579;margin:.45rem 0}}small,aside{{color:#50647d;font-size:.87rem}}nav{{display:flex;flex-wrap:wrap;position:sticky;top:0;background:#f6f8fb;gap:.5rem;padding:.65em 0;align-items:center;border-bottom:2px solid #1456a4}}input,select{{font:inherit;min-width:0;background:white;border:1px solid #adbed1;border-radius:.4rem;padding:.33em}}input{{flex:1 1 170px}}details{{margin:.5em 0;background:white;border:1px solid #dee7f1;border-radius:.5rem}}summary{{cursor:pointer;padding:.65rem}}b{{display:inline-block;float:right;color:#006365;margin-left:.55em}}b.z{{color:#a34313}}section{{padding:0 1em .6em;overflow-wrap:anywhere}}summary span{{display:inline-block;color:#50647d;font-size:.82rem;min-width:4.5em}}article{{border-top:1px solid #d8e3ed;padding:.55em .25em}}a,h3{{color:#1453a1}}a{{margin-left:.65rem}}pre{{white-space:pre-wrap;margin:.2em 0;font: .94rem/1.5 Georgia,serif}}mark{{background:#e5f3fb}}p{{margin:.5em 0}}h3{{font-size:.94rem;margin:.6rem 0 .2rem}}sup{{font-size:.78em}}@media print{{nav{{display:none}}}}
</style><header><small>CAIE 9701　 /　 2015–2025　 /　 Paper 2</small><h1>主题 {}　评分依据</h1>
<p>按 PDF 页码和原文顺序排列。点击知识点可查看卷别、题号、评分记录和原页。原页链接需联网。p. 表示 PDF 页码，后面的数字是底稿文字行号。多行句按角标落在的末行定位。</p>
<p>MS³ 表示有 3 份独立评分文件支持。一个卷别内的多个小问合算 1 份。同卷补页也只算 1 份。无 MS 表示现有索引未见该点直接给分，仍可能是考纲要求、选择题考点或必要推理。</p>
<aside>角标说明给分依据，不代表逐字引述、出现次数或分值。通用规则可由不同物质上明确给分的同一步骤支持。具体例子单独判断。题干预填、P1 字母、空白评分栏和单靠推导得到的答案不计。图示题按已有逐题留痕处理，点开相应原图可核对。评分记录中的 AND、OR、ALLOW 等须连同题目阅读。</aside>
</header><nav><input type="search" id="q" placeholder="查原文、题号或 MS 内容" aria-label="搜索"><select id="page" aria-label="页码"><option value="">全部页</option>{}</select><select id="kind" aria-label="依据"><option value="">全部标记</option><option value="y">有 MS</option><option value="n">无 MS</option></select><small id="stat"></small></nav><main>"""
end="""</main><script>
const el=x=>document.getElementById(x),rows=Array.from(document.querySelectorAll('main>details'));
const norm=s=>s.normalize('NFKC').toLowerCase().replace(/\\s/g,'');
const values=rows.map(r=>norm(r.textContent));
function update(){let n=0;rows.forEach((r,i)=>{r.hidden=(el('page').value&&r.dataset.p!==el('page').value)||(el('kind').value&&el('kind').value!==r.dataset.k)||!values[i].includes(norm(el('q').value));if(!r.hidden)n++;});el('stat').textContent=n+' / '+rows.length+' 个标记'}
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
    out=[template.format(c,c,''.join(f'<option value="{i}">第 {i} 页</option>' for i in range(1,rows[-1]['p']+1)))]
    last=prev=pg=0
    for r in rows:
        n,s=r['n'],r['raw']
        start=last if r['j']==prev and pg==r['p'] else 0
        last=r['stop']
        prev=r['j']
        pg=r['p']
        part=H(s[start:last].strip())
        if r['note'] and (len(part)<14 or part.endswith('。') and len(part)<19):part=H(r['note'].split('。')[0])+'　·　'+part
        tag=f'<b>MS<sup>{n}</sup></b>' if n else '<b class="z">无 MS</b>'
        out.append(f"""<details data-p="{pg}" data-k="{'y' if n else 'n'}"><summary>{tag}<span>p.{pg} · {prev}</span>{part}</summary><section>""")
        out.append(f'<aside>PDF 原行　{H(s[:start])}<mark>{H(s[start:last])}</mark>{H(s[last:])}</aside>')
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
