"""Render the standalone analysis from selected IDs in the existing 9701 archive."""
import base64
import csv
import html
import json
import re
import urllib.parse
from pathlib import Path

here = Path(__file__).resolve().parent
archive = here.parents[2] / "化学真题逐题索引"
out = here.parents[1] / "主题13_逐题分析.html"

def table(name):
    with (here / name).open(encoding="utf-8", newline="") as fh:
        yield from csv.DictReader(fh, delimiter="\t")

with (archive / "questions.jsonl").open(encoding="utf-8") as fh:
    records = [json.loads(line) for line in fh]
source = {row['id']: row for row in records}
dups = {x['canonical_id']: x for x in records if x['id'] != x['canonical_id']}
guides = {row['topic']: (int(row['page']), row['topic'], row['guide']) for row in table('guides.tsv')}
Q, cat, notes, offline, tagged = {}, {}, {}, {}, set()
for row in table('questions.tsv'):
    key = row['key']
    q = source[row['question_id']]
    if key in Q or q['id'] != q['canonical_id'] or q['answer_kind'] == 'withdrawn':
        raise ValueError(row)
    if row['coverage'] == 'tag':
        tagged.add(key)
    Q[key] = q
    cat[key] = guides[row['topic']]
    if row['analysis']:
        notes[key] = row['analysis']
    offline[key] = [p for p in row['offline_images'].split(',') if p]
    for image in offline[key]:
        if image not in q['qp_images'] + q['ms_images']:
            raise ValueError(image)
if len(Q) != 1140 or len(tagged) != 486:
    raise ValueError('Check the question counts in the header before publishing.')
base='https://github.com/ASH19900601/caie-9701-chemistry/blob/3df88b48db7c8df9023e93a09688cb1df52b3b7e/'+urllib.parse.quote('化学真题逐题索引/')
def link(f,t):
 return '<a href="'+base+urllib.parse.quote(f,safe='/')+'" target="_blank" rel="noopener noreferrer">'+t+'</a>'
def refpic(x):
 links=[]
 for k,t in [('qp_images','题面'),('ms_images','评分')]:
  for pt in x[k]:
   links.append(link(pt,t+' p.'+str(int(pt.split('/')[-1][2:-4]))))
 links.append(link(x['paper_text'],'整卷文本'))
 return '  '.join(links)
def esc(t):return html.escape(str(t),quote=True)
def txt(t):return esc(re.sub('[ \t\r]+',' ',re.sub('[\x00-\x08\x0b\x0c\x0e-\x1f]','',str(t))).strip())
def option(s,t):return '<option value="'+esc(s)+'">'+esc(t)+'</option>'
def sel(id,t,values):return '<select aria-label="'+t+'" id="'+id+'">'+option('',t)+''.join(option(*i)for i in values)+'</select>'
title=['','官能团与烃','分子式与结构式','命名与级别','同系列、断键与自由基','反应类型与配平','机理与弯箭','形状与杂化','轨道与共面','异构类型','顺反异构','光学异构','异构体计数']
filters=sel('part','全部卷型',[(x,x) for x in ['P1','P2']])+sel('year','全部年份',[(n,n) for n in range(2025,2014,-1)])+sel('origin','全部来源',[('b','本章标签'),('x','跨章补查')])+sel('page','全部笔记页',[(n,'第 '+str(n)+' 页 · '+title[n])for n in range(1,13)])+sel('mode','全部记录',[('d','有专项分析'),('e','评分需留意'),('p','含离线原图')])
style="""
*{box-sizing:border-box}body{margin:0;background:#f3f6fa;color:#172d46;font:15px/1.65 -apple-system,BlinkMacSystemFont,"Segoe UI","Noto Sans CJK SC",Arial,sans-serif}main{max-width:1010px;margin:auto;padding:28px 25px 70px}
header{border-top:4px solid #1653bc;background:white;padding:24px 30px 21px}small{color:#1555a4;font-weight:700;font-size:12px;letter-spacing:1px}
h1{font-size:29px;line-height:1.25;margin:8px 0 14px;color:#123761}p{margin:6px 0}
header p,aside{font-size:14px;color:#405773}b{color:#104789}header summary{font-weight:bold;color:#135158;cursor:pointer;margin:12px 0 4px}a{color:#0b5998;text-underline-offset:3px}aside{background:#fff8ea;padding:10px 14px;margin:11px 0 3px;border-left:3px solid #d29742}
form{margin:16px 0 0;padding:14px;display:flex;gap:8px;flex-wrap:wrap;background:#e1eaf7}input,button,select{font:inherit;color:#14375d;border-radius:5px;border:1px solid #bbcbdd;padding:7px 10px;background:white;min-width:0}
input{flex:1 1 70%}button{background:#154fac;color:white;border:1px solid #154fac;cursor:pointer}select{flex:auto;font-size:14px}nav{font-size:13px;color:#435b78;display:flex;align-items:center;gap:8px;justify-content:space-between;padding:10px 3px}nav a{text-decoration:none;font-weight:600}
article{background:white;border-bottom:1px solid #d8e2ee;padding:13px 17px 12px;border-left:3px solid transparent}article:has(details[open]){border-left-color:#1a55ad}article[hidden]{display:none}
article>details>summary{cursor:pointer;list-style:none;display:grid;grid-template-columns:181px 1fr 75px;align-items:start;column-gap:12px}
summary::-webkit-details-marker{display:none}article summary:hover b{color:#1a60cd}
.ref{font-size:13px;line-height:1.6}.ref b{font-size:13px;display:block}.ref span,.note span{font-size:12px;color:#5f728d}.ref span{white-space:nowrap}.note{display:flex;flex-direction:column;gap:4px;line-height:1.55;overflow-wrap:anywhere}
.note span{color:#00635e}.result{display:flex;flex-direction:column;text-align:right;font-size:13px;color:#1c557c}.result:after{content:"展开 ＋";font-size:12px;color:#547291}article>details[open]>summary .result:after{content:"收起 −"}
.anal{margin-top:11px;border-top:1px dashed #c6d6e3;padding:7px 2px 0}.anal>p{color:#234663;font-size:14px}.anal summary{color:#284c7a;cursor:pointer;font-weight:bold;margin:7px 0}.cite{display:flex;flex-wrap:wrap;gap:8px 14px;margin:10px 0;font-size:13px}.badge{font-style:normal;color:#a23d1d;font-weight:bold}
.detail{white-space:pre-wrap;overflow-wrap:anywhere;background:#f6f8fb;border-radius:5px;padding:11px;font:15px/1.6 Georgia,"Noto Sans CJK SC",serif;color:#1d3651}
.img{max-width:100%;height:auto;border:1px solid #dce6ef}figure{margin:8px 0}.src{color:#526780;font-size:12px}
:target{outline:2px solid #3277d3}
@media(max-width:680px){main{padding:10px 9px 35px}header{padding:16px}h1{font-size:23px}form{padding:10px;gap:6px}select{font-size:13px;padding:8px 4px}input{font-size:16px;max-width:100%}article{padding:12px 10px}article>details>summary{grid-template-columns:1fr auto;gap:3px 5px}.ref{grid-column:1}.ref b{display:inline-block;margin-right:7px}.note{grid-column:1/3;grid-row:2}.result{grid-column:2;grid-row:1;flex-direction:row;gap:6px;align-items:baseline}.result:after{content:"＋"}article>details[open]>summary .result:after{content:"−"}}
@media print{main{padding:0}header{padding:0;border:0}form,nav,aside,.result:after,.anal,header details{display:none}body{font-size:10pt;background:white}article{break-inside:avoid;padding:7pt}article>details>summary{grid-template-columns:130pt 1fr 42pt}}
"""
js="""
const form=document.getElementById('filters');
const rows=Array.from(document.querySelectorAll('article'));
const stats=document.querySelector('output');
const fields=['part','year','origin','page','mode'];
const clean=t=>t.normalize('NFKC').toLowerCase().replace(/[–−]/g,'-');
const data=rows.map(r=>[r,clean(r.dataset.key+' '+r.innerText.split('展开')[0]+' '+r.querySelector('summary').textContent)]);
function refresh(){
 const vs=fields.map(f=>form.elements[f].value);
 const q=clean(form.elements.term.value).trim().split(/\\s+/).filter(Boolean);
 let n=0, p=0;
 for(const [r,hay] of data){
 const ok=vs.every((v,j)=>!v||(j===4?r.dataset.mode.includes(v):r.dataset[fields[j]]===v))&&q.every(t=>hay.includes(t));
 r.hidden=!ok;
 if(ok){n++;if(r.dataset.part==='P1')p++}
 }
 stats.textContent=n?('共 '+n+' 条　P1 '+p+'　P2 '+(n-p)):'没有匹配项，请减少筛选条件';
}
form.addEventListener('input',refresh);form.addEventListener('change',refresh);
form.addEventListener('submit',e=>{e.preventDefault();refresh()});
form.addEventListener('reset',()=>setTimeout(refresh,0));refresh();
"""
js=js.replace("r.innerText.split('展开')[0]","r.querySelector('.ref').textContent")
head='''<!doctype html><html lang="zh-CN"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>主题 13 · 逐题分析 | AS Chemistry 9701</title><style>'''+style+'''</style><body id="top"><main>
<header><small>CAIE 9701　 /　 2015–2025　 /　 PAPER 1 + PAPER 2</small>
<h1>有机化学基础 · 逐题分析</h1>
<p>对应 12 页背诵稿。每行列出本题的判断依据，展开可查题干、评分记录和原卷页图。页码指向可复用的知识点，完整反应条件和检验现象需结合原章节。</p>
<details><summary>收录范围与核对方法</summary>
<p>从项目的 5,934 条题库记录中合并 O/N 同卷，按独立题号检索。保留第 13 章标签下可计分的 486 条（P1 251、P2 235），另收录跨章关联 654 条（P1 322、P2 332）。同卷的另一卷号附在展开项内。2016 F/M 22 Q5(b) 已撤题，未计入。</p>
<p>另查机理、电子对转移、官能团、键线式、键角、手性、对称性等设问和评分语句。跨章包含可直接迁移的成键与自由基题。只出现有机物名称、实质考其他知识的题不据此收录。交叉收录取决于考点判定，不能用此数推算出题概率。</p>
<p>检索基于题库的题干、共用条件、答案和逐题说明。题目摘要沿用并校订题库 focus 字段，展开项将本题与笔记页对应。P1 的官方依据是答案字母，中文理由为解析。P2 的评分转录可能丢失结构、上下标或表格位置。图形有疑义时以原图为准。只对部分图题与有疑义的评分页作了图像复核。</p>
<p>下方搜索支持卷号、题号、编号、中文要点及英文题干关键词，如 9701/22 2025、s25_11/Q39、手性、nucleophile。可用浏览器打印当前筛选的摘要。未启用脚本时可以直接浏览并展开各题。</p>
<p>来源　'''+link('README.md','题库说明')+'　'+link('questions.jsonl','逐题数据')+'　'+link('校勘说明.md','校勘说明')+'''。原卷链接需有该 GitHub 仓库的访问权限。</p></details>
<aside>评分需留意　2023 F/M 22 的醛异构分类与常规判法有差异。2024 M/J 21 有产物名称与结构图不一致的情况。另有 3 项外部评分稿整理、1 项空白评分栏推导。可筛选「评分需留意」逐条查看。</aside></header>
<form id="filters"><input name="term" type="search" aria-label="搜索" placeholder="题号、卷号、考点或英文题干"><button type="reset">重置</button><div style="flex-basis:100%;height:0"></div>'''+filters+'''</form>
<nav><output aria-live="polite">共 1140 条　P1 573　P2 567</output><a href="#top">回到顶部 ↑</a></nav>'''
seq=sorted(Q.items(),key=lambda item:(-item[1]['year'],['O/N','M/J','F/M'].index(item[1]['season']) if item[1]['season'] in ['O/N','M/J','F/M'] else 3,item[1]['component'],int(item[1]['question'].split('(')[0])))
rows=[]
aliases=0;totp=0
embedded=set()
for k,x in seq:
 p,title0,guide=cat[k];b=k in tagged;o='b' if b else 'x';v='本章' if b else '跨章'
 pp=x['paper_type']=='P1';res='答案 '+x['answer'] if pp else str(x['marks'])+' 分'
 other=dups.get(x['id']);aid=other['reference']+' '+other['id'] if other else ''
 orig=x['reference'];aliases+=bool(other)
 main=notes.get(k,x['focus']).strip().rstrip('。')+'。'
 term=txt(' '.join([x['id'],orig,aid,x['question_text'],x['focus'],title[p],title0,x['primary'],x['context'],x['answer']]))
 anomaly=(k in ('B343','T457') or x['answer_kind'] not in ('key','ms'))
 pics0=offline[k]
 totp+=bool(pics0)
 flags=('d' if k in notes else '')+('e' if anomaly else '')+('p' if pics0 else '')
 msg='<i class="badge">　评分需留意</i>' if anomaly else ''
 l1=f'<article id="r{k}" data-origin="{o}" data-key="{term}" data-page="{p}" data-year="{x["year"]}" data-part="{x["paper_type"]}" data-mode="{flags}"><details><summary><span class="ref"><b>{esc(orig)}</b><span>{x["paper_type"]} · {v}　原分类 {x["primary"]}</span></span><span class="note">{txt(main)}<span>笔记 p.{p}　{title0}{msg}</span></span><span class="result">{res}</span></summary><div class="anal">'
 info=f'<p><b>复习要点　</b>{esc(guide)}</p><div class="cite">{refpic(x)}</div>'
 if other:info+=f'<div class="src">同卷 {other["reference"]}　{refpic(other)}</div>'
 cont=x['context'].strip()
 if cont:info+='<details><summary>共用题干</summary><div class="detail">'+txt(cont)+'</div></details>'
 info+='<div class="src">题面转录　'+x['id']+'</div><div class="detail">'+txt(x['question_text'])+'</div>'
 desc={'key':'P1 官方答案键','ms':'P2 评分稿转录','external_ms':'外部评分稿的中文整理，题库未附对应评分页图','blank':'根据题面推导，原评分栏空白'}[x['answer_kind']]
 if k=='B343':desc+=' · 仅限此卷'
 if k=='T457':desc+=' · 产物名称与结构图冲突'
 info+='<p><b>'+desc+'</b></p><div class="detail">'+txt(x['answer'])+'</div>'
 for file in pics0:
  typ='题面' if '/qp' in file else '评分'
  # Shared scoring pages can serve more than one question.
  embedded.add(file)
  info+='<details><summary>查看离线'+typ+'原页 · '+file.split('/')[-1]+'</summary><figure><img loading="lazy" class="img" alt="'+file+'" src="data:image/png;base64,'+base64.b64encode((archive / file).read_bytes()).decode()+'"></figure></details>'
 rows.append(l1+info+'</div></details></article>')
text=head+''.join(rows)+'<nav><span>CAIE 9701　·　Topic 13</span><a href="#top">回到顶部 ↑</a></nav></main><script>'+js+'</script></body></html>'
out.write_text(text,encoding='utf-8')
print(len(rows),len(embedded),aliases,len(notes),out.stat().st_size)
