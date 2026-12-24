"""Build the five-chapter source audit from the validated position and source tables."""
from build import BASE, DB, SOURCES, read
from html import escape as H
from urllib.parse import quote
from pathlib import Path
from collections import Counter
from lxml import html
from itertools import chain
import sys

DEST=BASE/'主题9-13_文字题来源核查.html'
NAMES={9:'周期性',10:'第 2 族',11:'第 17 族',12:'氮与硫',13:'有机化学基础'}
KINDS=['MS','SME','课本','自拟']
URL='https://github.com/ASH19900601/caie-9701-chemistry/blob/main/'
HEADER="""<!doctype html><html lang="zh-Hans"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>9701 · 文字题来源核查</title>
<style>
*{box-sizing:border-box}body{font:16px/1.58 system-ui,sans-serif;color:#19344b;margin:0 auto;max-width:940px;background:#f5f7fa;padding:1.2rem}header{border-top:4px solid #175e93}h1{font-size:1.6em;margin:.4em 0}h2{font-size:1.2em}small{color:#52667a}
table{width:100%;background:white;border-collapse:collapse}td,th{padding:.45em;text-align:right;border-bottom:1px solid #d2dce4}td:first-child,th:first-child{text-align:left}tr:last-child{background:#e8f2f8;font-weight:bold}th{color:#155288}
nav{display:flex;flex-wrap:wrap;position:sticky;top:0;gap:.4em;align-items:center;background:#f5f7fa;padding:.8em 0;border-bottom:2px solid #185a89}input,select{font:inherit;padding:.34rem;border:1px solid #bdcddd;border-radius:5px;background:white;min-width:0}input{flex:1 1 10em}article{background:white;margin:.7rem 0;border:1px solid #dde5ed;border-radius:6px;padding:.7em 1em;overflow-wrap:anywhere}article p{margin:.36rem 0}b{color:#006366;float:right;margin-left:.5em}article[data-kind="自拟"] b{color:#a44118}a{color:#0c548a}summary{cursor:pointer}details{margin:.3rem 0}pre{white-space:pre-wrap;font: .96em/1.45 Georgia,serif}aside{color:#405c74;font-size:.9em}
@media(max-width:550px){body{padding:.6em}table{font-size:.8em}td,th{padding:.3em}article{padding:.55em}}@media print{nav{position:static}article{break-inside:avoid}}
</style>
<header><small>CAIE AS CHEMISTRY 9701　 /　 主题 9–13　 /　 2015–2025 索引</small>
<h1>文字题来源核查</h1>
<p>默认显示原稿中没有查到直接文字依据的部分。它们暂按「自拟」处理，可能是旧稿推导、特定情境下的补充或原始来源未留痕。展开筛选框可切换到全部条目。</p>
<table><tr><th>主题</th><th>MS</th><th>SME</th><th>课本</th><th>自拟</th><th>合计</th></tr>"""
NAV="""</table>
<p>每处按主依据统计一次。MS 的上标按同一作答点对应的独立 P2 评分文件计数，同卷多问合并。无 MS 表示所用索引未查到该点的直接文字评分。方法、结构式和客观数据不列入本表。</p>
<small>题号和内容取自原有主库索引。文字可有节译，MS 例子可来自相同理由的其他物质。本轮沿用旧索引，未重新逐题回卷。来源链接打开 GitHub 原件，需联网。</small>
</header>
<nav><select id="kind" aria-label="主依据"><option value="自拟">自拟 · 无 MS</option><option value="">全部依据</option><option value="MS">有 MS</option><option value="SME">SME · 无 MS</option><option value="课本">课本 · 无 MS</option><option value="no">全部无 MS</option></select>
<select id="topic" aria-label="章节"><option value="">全部章节</option>"""
END=r"""</main><script>
const el=id=>document.getElementById(id),cards=Array.from(document.querySelectorAll('article'));
const norm=s=>s.normalize('NFKC').toLowerCase().replace(/\s/g,'');
const search=cards.map(r=>norm(r.textContent));
function refresh(){
 const k=el('kind').value,t=el('topic').value,q=norm(el('query').value);
 let count=0;
 cards.forEach((r,i)=>{r.hidden=(k==='no'?r.dataset.kind==='MS':k&&k!==r.dataset.kind)||(t&&t!==r.dataset.topic)||!search[i].includes(q);if(!r.hidden)count++});
 el('count').textContent=count+' / '+cards.length+' 处';
}
document.querySelectorAll('input,select').forEach(e=>e.oninput=refresh);refresh();
</script></html>"""
def markup():
    parts=[HEADER]
    by={c:read(c) for c in NAMES}
    for c,items in [*by.items(),(0,list(chain.from_iterable(by.values())))]:
        count=Counter(r['origin'] for r in items)
        title=f'{c}　{NAMES[c]}' if c else '合计'
        parts.append(f'<tr><td>{title}</td>'+''.join(f'<td>{count[k]}</td>' for k in KINDS)+f'<td>{len(items)}</td></tr>')
    parts.append(NAV)
    for c,name in NAMES.items():parts.append(f'<option value="{c}">{c}　{name}</option>')
    parts.append('</select><input type="search" aria-label="检索" id="query" placeholder="查原句、考点或题号"><small id="count"></small></nav><main>')
    for c,items in by.items():
        for r in items:
            origin=r['origin']
            label=f'MS<sup>{r["n"]}</sup>' if r['n'] else origin+' · 无 MS'
            parts.append(f'<article data-topic="{c}" data-kind="{origin}"><b>{label}</b><small>主题 {c}　/　第 {r["p"]} 页　·　原稿第 {r["j"]} 行</small><p>{H(r["prompt"])}</p>')
            if r['note']:parts.append('<aside>'+H(r['note'])+'</aside>')
            links=[]
            for x in r['src']:
                if x=='自拟':continue
                path,page=SOURCES[x]
                text=('课本第 '+x[1:]+' 页' if x.startswith('B') else 'SME · '+Path(path).stem.replace('-',' ').title())+f'（分卷第 {page} 页）'
                links.append('<a target="_blank" rel="noopener" href="'+URL+quote(path)+'">'+H(text)+'</a>')
            if links:parts.append('<p><small>'+('相关资料，仅为背景　' if origin=='自拟' else '')+'　'.join(links)+'</small></p>')
            if r['refs']:
                parts.append(f'<details><summary>查看 {len(r["refs"])} 条小问的评分记录</summary>')
                for key in r['refs']:
                    q=DB[key]
                    parts.append('<strong>'+H(key)+'</strong><pre>'+H(q['answer'])+'</pre>')
                parts.append('</details>')
            parts.append('</article>')
    return ''.join(parts)+END

if __name__=='__main__':
    data=markup()
    if '--rebuild' in sys.argv:DEST.write_text(data,encoding='utf8')
    assert DEST.read_text(encoding='utf8')==data
    h=html.fromstring(data)
    rows=list(chain.from_iterable(read(c) for c in NAMES))
    cards=h.xpath('//article')
    assert len(cards)==len(rows)
    for card,r in zip(cards,rows):
        assert card.get('data-kind')==r['origin']
        assert card.get('data-topic')==str(r['c'])
        assert card.xpath('./p')[0].text_content()==r['prompt']
        assert card.xpath('.//strong/text()')==r['refs']
    print('Verified',len(rows),'items',Counter(r['origin'] for r in rows))
