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
out = here.parents[1] / "主题11_逐题分析.html"

def table(name):
    with (here / name).open(encoding="utf-8", newline="") as fh:
        yield from csv.DictReader(fh, delimiter="\t")

with (archive / "questions.jsonl").open(encoding="utf-8") as fh:
    records = [json.loads(line) for line in fh]
source = {row['id']: row for row in records}
dups = {x['canonical_id']: x for x in records if x['id'] != x['canonical_id']}
base='https://github.com/ASH19900601/caie-9701-chemistry/blob/5260a862f54eb535bcb40b224d33b9e7d6bb8693/'+urllib.parse.quote('化学真题逐题索引/')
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
from collections import Counter
guide={q['key']:q for q in table('guides.tsv')}
items=list(table('questions.tsv'))
title=['','物理性质、键强与沸点','氧化还原、置换与分层','卤化氢、银盐与氨水','卤化物与浓硫酸','歧化、漂白与净水']
status={'A':'可作答','C':'需其他章节','D':'特定题设或旧要求'}
filters=(sel('part','全部卷型',[(v,v)for v in ['P1','P2']])
 +sel('year','全部年份',[(n,n)for n in range(2025,2014,-1)])
 +sel('origin','全部来源',[('b','本章标签'),('x','跨章补查')])
 +sel('page','全部笔记页',[(n,'第 '+str(n)+' 页 · '+title[n])for n in range(1,len(title))])
 +sel('area','全部考点',[(v,q['topic'])for v,q in guide.items()])
 +sel('result','全部复核结果',status.items())
 +sel('mode','全部记录',[('e','评分需留意'),('p','含离线原图')]))
style="""
*{box-sizing:border-box}body{margin:0;background:#f3f6fa;color:#172d46;font:15px/1.65 -apple-system,BlinkMacSystemFont,"Segoe UI","Noto Sans CJK SC",Arial,sans-serif}main{max-width:1010px;margin:auto;padding:28px 25px 70px}
header{border-top:4px solid #1653bc;background:white;padding:24px 30px 21px}small{color:#1555a4;font-weight:700;font-size:12px;letter-spacing:1px}
h1{font-size:29px;line-height:1.25;margin:8px 0 14px;color:#123761}p{margin:6px 0}
header p,aside{font-size:14px;color:#405773}b{color:#104789}header summary{font-weight:bold;color:#135158;cursor:pointer;margin:12px 0 4px}a{color:#0b5998;text-underline-offset:3px}aside{background:#fff8ea;padding:10px 14px;margin:11px 0 3px;border-left:3px solid #d29742}
form{margin:16px 0 0;padding:14px;display:flex;gap:8px;flex-wrap:wrap;background:#e1eaf7}input,button,select{font:inherit;color:#14375d;border-radius:5px;border:1px solid #bbcbdd;padding:7px 10px;background:white;min-width:0}
input{flex:1 1 70%}button{background:#154fac;color:white;border:1px solid #154fac;cursor:pointer}select{flex:auto;font-size:14px}nav{font-size:13px;color:#435b78;display:flex;align-items:center;gap:8px;justify-content:space-between;padding:10px 3px}nav a{text-decoration:none;font-weight:600}
article{scroll-margin-top:12px;background:white;border-bottom:1px solid #d8e2ee;padding:13px 17px 12px;border-left:3px solid transparent}article:has(details[open]){border-left-color:#1a55ad}article[hidden]{display:none}
article>details>summary{cursor:pointer;list-style:none;display:grid;grid-template-columns:185px minmax(0,1fr) 73px;align-items:start;column-gap:12px}
summary::-webkit-details-marker{display:none}article summary:hover b{color:#1a60cd}
.ref{font-size:13px;line-height:1.6}.ref b{font-size:13px;display:block}.ref span,.note span{font-size:12px;color:#5f728d}.ref span{white-space:nowrap}.note{display:flex;flex-direction:column;gap:4px;line-height:1.55;overflow-wrap:anywhere}
.note span{color:#00635e}.result{display:flex;flex-direction:column;text-align:right;font-size:13px;color:#1c557c}.result:after{content:"展开 ＋";font-size:12px;color:#547291}article>details[open]>summary .result:after{content:"收起 −"}
.anal{margin-top:11px;border-top:1px dashed #c6d6e3;padding:7px 2px 0}.anal>p{color:#234663;font-size:14px}.anal summary{color:#284c7a;cursor:pointer;font-weight:bold;margin:7px 0}.cite{display:flex;flex-wrap:wrap;gap:8px 14px;margin:10px 0;font-size:13px}.badge{font-style:normal;color:#a23d1d;font-weight:bold}
.detail{white-space:pre-wrap;overflow-wrap:anywhere;background:#f6f8fb;border-radius:5px;padding:11px;font:15px/1.6 Georgia,"Noto Sans CJK SC",serif;color:#1d3651}
.img{max-width:100%;height:auto;border:1px solid #dce6ef}figure{margin:8px 0}.src{color:#526780;font-size:12px}
.copy{color:#576c84;font-size:13px}.note em{font-style:normal;color:#805114}.badge{margin-left:10px}.pagehint{font-weight:600;color:#05655c}.ref,.note{min-width:0}.detail{word-break:normal}.anal summary{list-style:revert}.detail,.cite,.ref,.note{overflow-wrap:anywhere}.img{display:block;margin:auto;width:100%}.src a{display:inline-block;margin-right:6px}select{max-width:100%}header summary:after{content:" ＋"}header details[open]>summary:after{content:" −"}:target{outline:2px solid #3277d3}
@media(max-width:680px){main{padding:10px 9px 35px}header{padding:16px}h1{font-size:23px}form{padding:10px;gap:6px}select{font-size:13px;padding:8px 4px}input{font-size:16px;max-width:100%}article{padding:12px 10px}.ref span{white-space:normal}article>details>summary{grid-template-columns:1fr auto;gap:3px 5px}.ref{grid-column:1}.ref b{display:inline-block;margin-right:7px}.note{grid-column:1/3;grid-row:2}.result{grid-column:2;grid-row:1;flex-direction:row;gap:6px;align-items:baseline}.result:after{content:"＋"}article>details[open]>summary .result:after{content:"−"}}
@media print{main{padding:0}header{padding:0;border:0}form,nav,aside,.result:after,.anal,header details{display:none}body{font-size:10pt;background:white}article{break-inside:avoid;padding:7pt}article>details>summary{grid-template-columns:130pt 1fr 42pt}}
"""
js="""
const form=document.getElementById('filters');
const rows=Array.from(document.querySelectorAll('article'));
const stats=document.querySelector('output');
const fields=['part','year','origin','page','mode','result','area'];
const clean=t=>t.normalize('NFKC').toLowerCase().replace(/[–−]/g,'-');
const data=rows.map(r=>[r,clean(r.dataset.key+' '+r.querySelector('summary').textContent)]);
function refresh(){
 const vs=fields.map(f=>form.elements[f].value);
 const q=clean(form.elements.term.value).trim().split(/\\s+/).filter(Boolean);
 let n=0, p=0;
 for(const [r,hay] of data){
 const ok=vs.every((v,j)=>!v||([3,4,6].includes(j)?r.dataset[fields[j]].includes(v):r.dataset[fields[j]]===v))&&q.every(t=>hay.includes(t));
 r.hidden=!ok;
 if(ok){n++;if(r.dataset.part==='P1')p++}
 }
 stats.textContent=n?('共 '+n+' 条　P1 '+p+'　P2 '+(n-p)):'没有匹配项，请减少筛选条件';
}
document.addEventListener('toggle',e=>{
 const d=e.target;
 if(d.tagName==='DETAILS'&&d.open&&d.dataset.src){
  const img=d.querySelector('img');
  if(!img.getAttribute('src'))img.src='data:image/png;base64,'+document.getElementById(d.dataset.src).textContent;
 }
},true);
form.addEventListener('input',refresh);form.addEventListener('change',refresh);
form.addEventListener('submit',e=>{e.preventDefault();refresh()});
form.addEventListener('reset',()=>setTimeout(refresh,0));refresh();
"""

def order(q):
 x=source[q['question_id']]
 return (-x['year'],['O/N','M/J','F/M'].index(x['season']),x['component'],int(x['question'].split('(')[0]))
seen=set()
bank={}
rows=[]
counts=Counter()
for r in sorted(items,key=order):
 k=r['key']
 x=source[r['question_id']]
 assert x['id']==x['canonical_id'] and x['answer_kind'] in ('key','ms')
 assert x['id'] not in seen
 seen.add(x['id'])
 pp=x['paper_type']=='P1'
 o='b' if r['coverage']=='tag' else 'x'
 v='本章' if o=='b' else '跨章'
 verdict=r['result']
 counts[o,x['paper_type'],verdict]+=1
 other=dups.get(x['id'])
 orig=x['reference']
 main=r['analysis'].strip()
 pics=r['offline_images'].split(',') if r['offline_images'] else []
 marked=r['flag']=='1'
 flag=('e' if marked else '')+('p' if pics else '')
 msg='<i class="badge">评分需留意</i>' if marked else ''
 res='答案 '+x['answer'] if pp else str(x['marks'])+' 分'
 topics=[guide[i] for i in r['guides']]
 assert list(dict.fromkeys(t['page']for t in topics))==r['pages'].split(',')
 theme='、'.join(t['topic']for t in topics)
 summary='笔记 p.'+r['pages'].replace(',','、')+'　'+theme+'　'
 stat=esc(status[verdict])if verdict=='A' else '<em>'+esc(status[verdict])+'</em>'
 term=txt(' '.join([k,x['id'],orig,other['id']+' '+other['reference']if other else '',x['question_text'],main,theme,' '.join(x['topics']),x['context'],x['answer']]))
 row=f'''<article id="r{k}" data-origin="{o}" data-key="{term}" data-part="{x['paper_type']}" data-page="{r['pages']}" data-year="{x['year']}" data-mode="{flag}" data-result="{verdict}" data-area="{r['guides']}">
<details><summary><span class="ref"><b>{esc(orig)}</b><span>{x['paper_type']} · {v}　主考点 {x['primary']}</span></span>
<span class="note">{txt(main)}<span>{summary}{stat}{msg}</span></span><span class="result">{res}</span></summary>
<div class="anal">'''
 for g in topics:
  row+='<p><b>p.'+g['page']+'　'+g['unit']+'　'+g['topic']+'</b>　'+g['guide']+'</p>'
 row+='<div class="cite">'+refpic(x)+'</div>'
 if other:row+='<div class="src">同卷 '+esc(other['reference'])+'　'+refpic(other)+'</div>'
 def figure(file):
  assert file in x['qp_images']+x['ms_images']
  if file not in bank:bank[file]='pic'+str(len(bank))
  typ='题面' if '/qp' in file else '评分'
  return ('<details data-src="'+bank[file]+'"><summary>查看离线'+typ+'原页 · p.'+str(int(Path(file).stem[2:]))+
          '</summary><figure><img class="img" alt="'+esc(orig)+' '+typ+'"></figure></details>')
 for f in pics:
  if '/qp' in f: row+=figure(f)
 if x['context'].strip():
  cap='本题选项组合'if pp and 'Section B'in x['context'] else '共用题干'
  row+='<details'+(' open'if cap=='本题选项组合' else '')+'><summary>'+cap+'</summary><div class="detail">'+txt(x['context'])+'</div></details>'
 row+='<div class="src">题面转录　'+x['id']+'　·　'+k+'</div><div class="detail">'+txt(x['question_text'])+'</div>'
 label='P1 官方答案键' if pp else 'P2 评分标准转录'
 row+='<p><b>'+label+'</b></p><div class="detail">'+txt(x['answer'])+'</div>'
 for f in pics:
  if '/ms' in f:row+=figure(f)
 rows.append(row+'</div></details></article>')
def num(origin,part='*',code='*'):
 return sum(n for (o,p,c),n in counts.items() if all(a==b or b=='*'for a,b in [(o,origin),(p,part),(c,code)]))
def ntext(o):
 return f'{num(o)} 项（P1 {num(o,"P1")}、P2 {num(o,"P2")}）'
assert num('b')==287 and num('x')==172
head=f'''<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>主题 11 · 第 17 族逐题分析 | AS Chemistry 9701</title><style>{style}</style></head><body id="top"><main>
<header><small>CAIE 9701　 /　 2015–2025　 /　 PAPER 1 + PAPER 2</small>
<h1>第 17 族 · 逐题分析</h1>
<p>对应 5 页背诵稿。收录本章 {ntext('b')}，另补查跨章 {ntext('x')}。展开可查看题干、答案或评分标准及原页链接。</p>
<p><b>本章复核</b>　{num('b','*','A')} 项可用笔记、题给条件和基础方法作答，{num('b','*','C')} 项还需其他章节，{num('b','*','D')} 项涉及旧考纲或特定假设。</p>
<details><summary>收录范围与核对方法</summary>
<p>以项目题库的 5,934 条记录为起点，保留任一考点属于 11.1–11.4 的题目。原始 333 项中合并 46 项相同试卷记录，另一卷号可在对应条目中查看。不同卷中相似的题仍分别保留。结构题按小问计，统计未按分值加权。</p>
<p>另从其他标签补查卤素分子的作用力、卤化氢平衡、银盐检验、卤离子转移电子、含氯物种的氧化数及歧化的迁移题。仅把卤代烃作为背景且不使用本章规律的题不计入。跨章项独立统计。</p>
<p>“可作答”表示能从成稿写出一条完整的作答路径。另两类在解析中给出所缺的知识或条件。中文解题推理与英文评分转录分列。P1 官方只给选项，旧卷组合题按各自题面解码。复核结果用于查缺补漏，不能换算为考试成绩。</p>
<p>用题号（如 w25_24/Q1）、年份、卷号或考点查找，组合筛选可缩小范围。题目可同时关联多页，筛选结果按独立题目计数。内嵌 {len(bank)} 张题面和评分原页，浏览器启用脚本后可离线查看。转录中上下标、曲线和表格以原图为准。外部原页链接需联网。</p>
<p>资料　{link('README.md','题库说明')}　{link('questions.jsonl','原始索引')}　{link('校勘说明.md','校勘说明')}</p></details>
<aside>稀氨水中 AgBr 只部分溶解。查“评分需留意”可对照浓度、题表预填内容、需写出的物态和旧卷要求。</aside></header>
<form id="filters"><input name="term" type="search" aria-label="搜索" placeholder="题号、卷号、考点或英文题干"><button type="reset">重置</button><div style="flex-basis:100%;height:0"></div>{filters}</form>
<nav><output aria-live="polite">共 {len(rows)} 条　P1 {num('*','P1')}　P2 {num('*','P2')}</output><a href="#top">回到顶部 ↑</a></nav>'''
images=''.join('<script type="application/octet-stream" id="'+id+'">'+base64.b64encode((archive/name).read_bytes()).decode('ascii')+'</script>'for name,id in bank.items())
out.write_text(head+''.join(rows)+'<nav><span>CAIE 9701　·　Topic 11</span><a href="#top">回到顶部 ↑</a></nav></main>'+images+'<script>'+js+'</script></body></html>',encoding='utf-8')
print(len(rows),len(bank),counts,out.stat().st_size)
