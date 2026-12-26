const $=id=>document.getElementById(id)
function esc(t){return String(t??'').replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;').replaceAll('"','&quot;')}
function rich(s){return esc(s).replace(/ ?MS(\d+)\b/g,' <span class="ms">MS<sup>$1</sup></span>').replace(/(SME|课本)? ?无\s*MS/g,'<span class="ms">$&</span>')}
const glyphs={
 label:'M3 4h9l9 9-8 8-10-10z M8 8a1 1 0 1 1-2 0 1 1 0 0 1 2 0',
 network:'M6 7 12 4 19 8 M6 7v9l6 4 7-4V8 M6 7l6 5 7-4 M12 12v8',
 route:'M5 7v9a4 4 0 0 0 8 0V8a4 4 0 1 1 8 0v8m-3-3 3 3 2-3 M2 5a3 3 0 1 0 6 0 3 3 0 1 0-6 0',
 flask:'M9 3h6m-5 0v7L4 19q-1 2 2 2h12q3 0 2-2l-6-9V3M8 14h8',
 quiz:'M8 3h8v4H8z M8 5H5v16h14V5h-3M8 14l3 3 5-6',
 book:'M12 6C9 4 5 4 2 5v15c3-1 7-1 10 1 3-2 7-2 10-1V5c-3-1-7-1-10 1v15',
 star:'M12 2.5l3 6.1 6.8 1-4.9 4.7 1.1 6.8-6-3.2-6 3.2 1.1-6.8-4.9-4.7 6.8-1z',
 help:'M21.5 12a9.5 9.5 0 1 0-19 0 9.5 9.5 0 1 0 19 0M9.2 9a2.8 2.8 0 0 1 5.6 0c0 2-2.8 2.1-2.8 4m0 3.4v.15',
 search:'M17 10a7 7 0 1 0-14 0 7 7 0 1 0 14 0m-2 5 6 6',down:'m6 9 6 6 6-6',
 filter:'M3 6h18M6 12h12m-9 6h6',bond:'M6 15l5-7 7 7M6 15a2.5 2.5 0 1 0 0 .01M12 6a2.5 2.5 0 1 0 0 .01M21 16a2.5 2.5 0 1 0 0 .01',
 list:'M8 5h13M8 12h13M8 19h13M3 5h.5M3 12h.5M3 19h.5',
 undo:'M3 10a9 9 0 1 1 2 8M3 4v6h6',minus:'M5 12h14',plus:'M5 12h14M12 5v14',fit:'M3 9V4h5M16 4h5v5M21 15v5h-5M8 20H3v-5',
 prev:'m15 5-7 7 7 7',next:'m9 5 7 7-7 7',x:'m6 6 12 12M18 6 6 18',arrow:'M2 12h19m-6-6 6 6-6 6',
 expand:'M5 14l7-7 7 7',collapse:'M5 9l7 7 7-7'
}
const ico=k=>'<svg aria-hidden="true" viewBox="0 0 24 24" class="ico"><path '+(k==='star'?'data-star ':'')+'d="'+glyphs[k]+'"/></svg>'
const btn=(action,label,cls='',hint='')=>'<button class="'+cls+'" data-do="'+action+'"'+(hint?' title="'+esc(hint)+'" aria-label="'+esc(hint)+'"':'')+'>'+label+'</button>'
const ib=(k,icon,label,on=false)=>btn(k,ico(icon),'icon'+(on?' active':''),label)
const tag=(s,x='')=>'<span class="tag '+x+'">'+esc(s)+'</span>'
const titles=['','Atomic structure','Atoms, molecules and stoichiometry','Chemical bonding','','','','Equilibria','','','','Group 17','Nitrogen and sulfur','Introduction to organic chemistry','Hydrocarbons','Halogen compounds','Hydroxy compounds','Carbonyl compounds','Carboxylic acids and derivatives','Nitrogen compounds','Polymerisation','Organic synthesis','Analytical techniques']
const tabs={map:['network','反应网络'],paths:['route','合成路径'],tests:['flask','Chemical tests'],quiz:['quiz','自测']}
const defaults=()=>({mode:'map',labels:'types',locate:false,prevLocate:false,node:'',edge:'',test:'',query:'',topic:'',type:'',reagent:'',ext:false,display:false,panel:'',last:'',big:false,from:'ene',to:'ac',start:'',goal:'',route:0,quiz:[],qi:0,known:0,reveal:false})
let state=defaults(),saved=[]
try{saved=JSON.parse(localStorage.getItem('atlas:9701:saved')||'[]').filter(id=>R[id])}catch{}
let timer
function toast(t){clearTimeout(timer);$('toast').textContent=t;$('toast').className='show';timer=setTimeout(()=>$('toast').className='',2400)}
const norm=s=>String(s).normalize('NFKC').toLowerCase().replace(/[‐–—−-]/g,'').replace(/['’′·\s.,()]/g,'').replace(/≡/g,'#')
const same=(s,q)=>norm(s).includes(norm(q))
const formula=k=>D.paths.compounds[k][1]
const name=i=>N[i].name
const names=ids=>ids.map(name).join(' + ')
const lhs=r=>r.id==='crack'?'Longer-chain alkane':names(r.a)
const rhs=r=>r.id==='hot'?'Carboxylic acid / Ketone / CO₂ + H₂O':r.id==='crack'?'Shorter alkene + alkane':names(r.b)
const short=r=>lhs(r)+(r.rev?' ⇌ ':' → ')+rhs(r)
const desc=(r)=>r.title&&r.title!==r.type?r.title+' · '+r.type:r.type
const filtered=()=>state.query||state.topic||state.type||state.reagent
const opts=(items,sel='')=>items.map(([v,t])=>'<option value="'+esc(v)+'" '+(sel===v?'selected':'')+'>'+esc(t)+'</option>').join('')
const fields=['reagent','cat','solvent','add','after']
const methodText=m=>fields.map(k=>m[k]||'').join(' ')
const aliases={
 'K₂Cr₂O₇':'potassium dichromate(VI) dichromate','KMnO₄':'potassium manganate(VII) permanganate','H₂SO₄':'sulfuric acid sulphuric acid',
 'H₃PO₄':'phosphoric acid','NaBH₄':'sodium borohydride sodium tetrahydridoborate','LiAlH₄':'lithium aluminium hydride lithium tetrahydridoaluminate','NaOH':'sodium hydroxide','KOH':'potassium hydroxide','KCN':'potassium cyanide','HCN':'hydrogen cyanide','NH₃':'ammonia','AgNO₃':'silver nitrate','PCl₅':'phosphorus(V) chloride phosphorus pentachloride','SOCl₂':'thionyl chloride','HCl':'hydrochloric acid','Br₂':'bromine','HBr':'hydrogen bromide','Al₂O₃':'aluminium oxide alumina','Na₂CO₃':'sodium carbonate'}
const topicHas=r=>!state.topic||[...r.sy,...r.src].some(x=>x.split('.')[0]===state.topic)
const reagents=['K₂Cr₂O₇','KMnO₄','NaBH₄','LiAlH₄','H₂','H₂O','Br₂','Cl₂','HX','KCN','HCN','NH₃','NaOH','KOH','H₂SO₄','H₃PO₄','HCl','Al₂O₃','Na(s)','Na₂CO₃','NaHCO₃','Mg','PCl₃','PCl₅','SOCl₂','O₂','ethanol','dry ether','Ni','Pt','KCl','HBr','AgNO₃','2,4-DNPH','Tollens','Fehling','I₂']
function reagentOK(m,v=state.reagent){
 if(!v)return true
 let raw=methodText(m)+' '+(m.name||'')+' '+(m.label||'')
 if(v==='Na(s)')return /^Na(\(s\))?$/.test(m.reagent)||/sodium metal/i.test(raw)
 // Require boundaries between formulae (H₂ must not match H₂SO₄; KCN ≠ HCN).
 return new RegExp('(^|[^a-z0-9])'+v.normalize('NFKC').replace(/[.*+?^{}()|[\]\\]/g,'\\$&')+'(?![a-z0-9])','i').test(raw.normalize('NFKC'))
}
function nodeOK(k,q=state.query){
 if(!q)return true
 let n=N[k];return same([n.name,n.tag,n.group,n.formula,n.example].join(' '),q)
}
function searchOK(r,isTest=false){
 let q=state.query
 if(!q)return true
 let methods=isTest?[r]:r.methods
 let formulaQuery=reagents.find(k=>norm(k)===norm(q))
 if(formulaQuery&&formulaQuery!=='ethanol')return methods.some(m=>reagentOK(m,formulaQuery))
 if(['oh','cn','nh2','c=o','cooh','c#n','cho'].includes(norm(q))){
  const groups={'oh':['oh','di','p','s','t','hn','ha','br','hs'],'cn':['cn','hn','dn'],'c#n':['cn','hn','dn'],'c=o':['al','ke','ac','es','da','cy','ha'],'nh2':['am'],'cooh':['ac','da','ha'],'cho':['al']}
  return (r.nodes||pair(r)).some(k=>groups[norm(q)].includes(k))
 }
 if(Object.keys(N).some(k=>nodeOK(k,q)&&(isTest?testOn(r,k):related(r,k))))return true
 let list=[r.type,r.name,r.title,r.group,r.tag,r.scope,r.carbon,...methods.map(m=>[methodText(m),m.label,m.conditions].join(' '))]
 for(let [f,a]of Object.entries(aliases))if(methods.some(m=>reagentOK(m,f)))list.push(a)
 if(r.mech)list.push(D.mech[r.mech].title)
 return list.some(s=>s&&same(s,q))
}
function matches(){return rx.filter(r=>(!r.ext||state.ext)&&topicHas(r)&&(!state.type||r.type===state.type)&&r.methods.some(m=>reagentOK(m))&&searchOK(r))}
function testOn(t,k){return t.nodes.includes(k)||(k==='oh'&&alc.some(a=>t.nodes.includes(a)))}
function testMatch(){return D.tests.filter(t=>topicHas(t)&&reagentOK(t)&&searchOK(t,true))}
const refs=arr=>'<div class="row">'+[...new Set(arr)].map(ref=>btn('page:'+ref,(ref.startsWith('AS.')?'AS':'T'+ref.split('.')[0])+' · p.'+ref.split('.')[1],'src')).join('')+'</div>'
const pages=Object.keys(D.images).filter(k=>k.includes('.')).sort((a,b)=>{const p=s=>s.startsWith('AS.')?0:Number(s.split('.')[0]);return p(a)-p(b)||+a.split('.')[1]-b.split('.')[1]})
const syllabus=code=>{const n=+code.split('.')[0];return n===13?(code.startsWith('13.1')?30:(code.startsWith('13.3')||code.startsWith('13.4'))?32:31):n===14?(code.startsWith('14.2.4')||code.startsWith('14.2.5')||code.startsWith('14.2.3')?34:33):({15:34,16:35,17:36,18:code.startsWith('18.2')?37:36,19:37,20:37,21:38,22:38})[n]||29}
const fold=(title,html,open=false)=>'<details'+(open?' open':'')+'><summary>'+esc(title)+'</summary>'+html+'</details>'
const img=k=>'<button class="figure" data-do="figure:'+k+'"><img src="'+D.images[k]+'" alt="查看原笔记插图 · '+k+'"></button>'
const prose=(a=[],cls='')=>a.map(s=>s[0]==='#'?img(s.slice(1)):'<p class="'+cls+'">'+rich(s)+'</p>').join('')
const section=(label,arr,cls='')=>arr?.length?'<h3>'+label+'</h3>'+prose(arr,cls):''
function note(k,open=false){
 let g=D.info[k]
 return g?fold(g.title,prose(g.lines)+refs(g.src),open):''
}
const entry=(action,title,sub='',extra='',active=false)=>btn(action,extra+'<span style="flex:1">'+title+(sub?'<small>'+sub+'</small>':'')+'</span>'+ico('next'),'entry'+(active?' active':''))
function sources(r){
 return '<h3>Source · 原笔记</h3>'+refs(r.src)+'<h3>AS syllabus · 2025–2027</h3><div class="row">'+r.sy.map(code=>btn('page:AS.'+syllabus(code),esc(code),'src')).join('')+'</div>'
}
function reconcile(id){
 return D.issues.filter(([ids])=>!id||ids.split(' ').includes(id)).map(([,title,txt,src])=>'<h3>'+title+'</h3><p>'+txt+'</p>'+refs(src.split(' '))).join('')
}
function medium(m,detail=true,stepId=''){
 return '<div class="method">'+(m.reagent?'<h4>Reagents</h4><div class="reagent">'+rich(m.reagent)+'</div>':'')+
 (m.conditions?'<h4>Conditions</h4><div class="condition">'+rich(m.conditions)+'</div>':'')+
 [['cat','Catalyst'],['solvent','Solvent'],['add','Additional reagent'],['after','Subsequent step'],['other','Other products']].filter(([k])=>m[k]).map(([k,label])=>'<div class="meta"><strong>'+label+'</strong><span>'+rich(m[k])+'</span></div>').join('')+
 (!detail&&['base','rbase'].includes(stepId)?prose(m.notes):'')+
 (detail?section('Equation',m.eq,'eq')+section('Observations',m.obs)+prose(m.notes)+(m.extra?.length?fold('引申 · 此方法',prose(m.extra),state.ext):''):'')+'</div>'
}
const methodName=m=>m.label||[m.reagent,m.solvent,m.cat].filter(Boolean).join(' · ')
function overview(r,k=''){
 const inb=k&&linked(k,r.b),text=k&&r.id!=='crack'?(inb?lhs(r)+' → '+rhs(r):rhs(r)):short(r)
 return entry('edge:'+r.id,esc(text),esc(desc(r))+'<br>'+[...new Set(r.methods.filter(m=>reagentOK(m)).map(m=>[m.reagent,m.solvent,m.cat,m.conditions,m.after].filter(Boolean).join(' · ')))].slice(0,2).map(esc).join('<br>')+(r.methods.length>2?' · '+r.methods.length+' 种方法':''),k?'<span class="dir '+(inb?'':'plus')+'">'+ico('arrow')+'</span>':'')
}
function nodeButtons(arr){
 return '<div class="row">'+arr.map(k=>btn('node:'+k,name(k),'chip')).join('')+'</div>'
}
function detail(r,quiz=false){
 const me=D.mech[r.mech],audit=reconcile(r.id),n=r.methods.length
 const methods=r.methods.map((m,i)=>[m,i]).sort((a,b)=>Number(reagentOK(b[0]))-Number(reagentOK(a[0])))
 let html='<div class="row">'+tag(r.ext?'引申':'基础')+tag(r.carbon,r.carbon.includes('+')?'accent':'subtle')+(r.rev?tag('⇌ Reversible','accent'):['base','rbase'].includes(r.id)?tag('Irreversible','accent'):'')+'</div><h1>'+esc(r.title||r.type)+'</h1>'+
 '<p class="chem">'+esc(short(r))+'</p>'+(r.title?'<p class="hint">Reaction type · '+esc(r.type)+'</p>':'')+
 (r.scope?'<p>'+rich(r.scope)+'</p>':'')

 html+=methods.map(([m,i])=>(n>1?'<h3>方法 '+(i+1)+'　'+esc(methodName(m))+(state.reagent&&reagentOK(m)?' '+tag('筛选匹配'):'')+'</h3>':m.label?'<h3>'+esc(m.label)+'</h3>':'')+medium(m)).join('')
 html+=note('raw-'+r.id)
 if(r.other)html+='<h3>Other products'+(r.id==='rac'?' · [H] equation':'')+'</h3><p>'+rich(r.other)+'</p>'
 html+=section('Equation',r.eq,'eq')+section('Observations',r.obs)
 if(['base','nbase','rbase'].includes(r.id))html+=entry('edge:'+(r.id==='rbase'?'hacid':'acidify'),'下一步 · Acidification',r.id==='rbase'?'Hydroxy carboxylate → Hydroxy acid':'Carboxylate salt → Carboxylic acid')
 if(r.id==='est'||r.id==='acid')html+=entry('edge:'+(r.id==='est'?'acid':'est'),'⇌ '+(r.id==='est'?'Acid hydrolysis':'Esterification'),'查看另一方向的试剂和条件')
 let model=['vdi','bdi','diCN'].includes(r.id)?D.mech[r.id==='diCN'?'sncn':'sn']:null
 html+=me?fold('Mechanism · '+me.title,prose(me.lines)+refs(me.src)):model?fold('Mechanism · 每个 C–X 位点', '<p class="hint">15.1.5–6 要求掌握 SN1 与 SN2。下图是原笔记的单个位点示例。</p>'+prose(model.lines)+refs(model.src)):'<p class="hint">AS 考纲不要求掌握此 reaction mechanism</p>'
 if(r.id==='poly')html+=note('pol',true)
 if(['cyc','ring','rbase','hacid'].includes(r.id))html+=note('cy',true)
 html+=section('Notes',r.notes)
 if(['opal','sok','pac','aac','rac','rap','rks'].includes(r.id))html+=note('redox')
 if(r.id==='hot')html+=note('chain')
 if(r.id==='sod')html+=note('sodium',true)
 if(r.extra?.length)html+=fold('引申与辅助理解',prose(r.extra),state.ext)
 if(r.id==='rks')html+=note('ir')
 if(r.id==='est')html+=note('ir2')
 if(audit)html+=fold('笔记与考纲核查',audit)
 if(!quiz)html+='<h3>Starting material</h3>'+nodeButtons(r.a)+'<h3>Products'+(r.id==='hot'?' · 按 C=C 两端分别判断':'')+'</h3>'+nodeButtons(r.b)
 return html+sources(r)
}
function nodePanel(k){
 const n=N[k],rows=matches(),from=rows.filter(r=>linked(k,r.b)),to=rows.filter(r=>linked(k,r.a))
 let t='<h1>'+n.name+'</h1><div class="hint">'+esc(n.group)+'</div><div class="node-display '+n.family+'"><strong>'+esc(n.formula)+'</strong>'+display(k)+'<small>Displayed formula · '+esc(n.example)+'</small></div>'
 if(k==='oh'||alc.includes(k))t+=nodeButtons(['oh',...alc].filter(a=>a!==k))+'<p class="hint">共用路线经 Alcohol 显示。根据实际结构判断 –OH 的位置、相邻 C 上的 H 和产物类别。</p>'
 if(k==='rx')t+='<div class="eq">1°　RCH₂X　 · 　2°　R₂CHX　 · 　3°　R₃CX</div>'
 if(k==='t')t+=note('t',true)
 if(k==='ha')t+='<p class="notice">比较 T19 p.4 的 2-hydroxy acid 与 T18 p.6 的 HOCH₂CH₂CH₂COOH。–OH 的位置不同。</p>'
 let count=D.tests.filter(r=>testOn(r,k)).length
 t+='<div class="actions">'+btn('start:'+k,ico('route')+'从这里找路径','outline')+(count?btn('testnode:'+k,ico('flask')+'相关检验 '+count,'outline'):'')+'</div>'
 for(let [label,arr,colour] of [['How to prepare this compound',from,''],['Reactions of this compound',to,'accent']]){
  t+='<h2>'+label+' '+tag(arr.length,colour)+'</h2>'+(arr.map(r=>overview(r,k)).join('')||'<p class="hint">当前范围没有收录该方向的独立反应。</p>')
 }
 if(k!=='t')t+=note(k)
 if(k==='p')t+=note('contrast')+note('switch')
 if(k==='rx')t+=refs(['15.1','15.2','15.3','21.2','AS.34'])
 if(k==='es')t+=note('split')
 if(k==='di')t+=refs(['16.2','16.4'])
 return t+'<h3>Source · 原笔记</h3>'+refs(n.src)
}
function matrix(){
 let g=D.info.matrix,t='<table>'
 for(let i=0;i<28;i+=4){let c=i?'td':'th';t+='<tr>'+g.lines.slice(i,i+4).map(v=>'<'+c+'>'+esc(v)+'</'+c+'>').join('')+'</tr>'}
 return fold('检验对照表 · Simple compounds',t+'</table>'+prose(g.lines.slice(28))+refs(g.src))
}
function testPanel(){
 let one=D.tests.find(t=>t.id===state.test)
 if(one)return '<h1>'+one.name+'</h1><p class="hint">'+rich(one.group)+'</p>'+medium(one,false)+
 section('Positive observation',one.pos,'eq')+section('Negative / comparison',one.neg)+section('Equation',one.eq,'eq')+
 section('Notes',one.notes)+(one.extra?.length?fold('引申与辅助理解',prose(one.extra),state.ext):'')+matrix()+sources(one)
 let arr=testMatch().filter(r=>!state.node||testOn(r,state.node))
 return '<h1>'+(state.node?name(state.node):'Chemical tests')+'</h1>'+prose(D.info.test.lines,'hint')+
 (state.node?btn('alltests','查看全部检验','outline'):'')+
 '<p class="hint">点选物质查看阳性、阴性和干扰对照。高亮仅表示与检验相关。</p>'+matrix()+arr.map(t=>entry('test:'+t.id,t.name,esc(t.group))).join('')+(arr.length?'':empty())
}
function empty(){return '<div class="notice">当前条件下没有匹配项。</div>'+btn('clear','清空筛选','outline')}
function listPanel(){
 if(state.panel==='saved')return '<h1>我的收藏</h1>'+saved.map(id=>overview(R[id])).join('')+(saved.length?'':'<p>打开反应详情，点星标收藏。收藏保存在当前浏览器。</p>')
 const arr=matches(),linkedTests=state.query&&!state.type?testMatch():[],names=visibleNodes.filter(k=>nodeOK(k)&&arr.some(r=>related(r,k)))
 return '<h1>反应清单 '+tag(arr.length)+'</h1>'+(filtered()?btn('clear','清空筛选','outline'):'')+
 (names.length&&state.query?'<h3>匹配的物质</h3>'+nodeButtons(names):'')+
 (linkedTests.length?btn('mode:tests','Chemical tests · '+linkedTests.length+' 项匹配 '+ico('next'),'outline full'):'')+
 (arr.length?arr.map(r=>overview(r)).join(''):linkedTests.length?'':empty())
}
const C=D.paths.compounds,steps=D.paths.steps
const belongs=(id,group)=>C[id][0]===group||(group==='oh'&&[...alc,'di'].includes(C[id][0]))
const compounds=k=>Object.keys(C).filter(id=>belongs(id,k))
let pathsCache='',routes=[]
function currentRoute(){
 let key=[state.from,state.to,state.start,state.goal,state.ext].join('.')
 if(key!==pathsCache){
  routes=[];pathsCache=key
  const queue=(state.start?[state.start]:compounds(state.from)).map(id=>({x:id,chain:[],seen:[id]}))
  let found=new Set()
  for(let i=0;i<queue.length&&i<4000&&routes.length<90;i++){
   let {x,chain,seen}=queue[i]
   for(const step of steps){
    const [a,b,id,m,note]=step
    if(a!==x||seen.includes(b)||(!state.ext&&R[id].ext))continue
    if(chain.length&&['acid','base'].includes(chain.at(-1)[2])&&id==='est')continue
    if(chain.length&&chain.at(-1)[2]==='neutral'&&id==='acidify')continue
    let path=chain.concat([step])
    if(state.goal?b===state.goal:belongs(b,state.to)){
     const fingerprint=path.map(p=>p[2]+p[3]).join('/')+'-'+path[0][0]+'-'+b
     if(!found.has(fingerprint)){found.add(fingerprint);routes.push(path)}
    }else if(path.length<6&&id!=='est'&&!note.includes('少量副产物')&&!['gas','pol'].includes(C[b][0])){
     queue.push({x:b,chain:path,seen:[...seen,b]})
    }
   }
  }
  let score=path=>path.length+path.filter(p=>p[4].includes('少量副产物')).length*7+path.filter(p=>p[2]==='rad').length*.5
  routes.sort((a,b)=>score(a)-score(b))
  const patterns=new Set(),diverse=[],rest=[]
  for(let path of routes){
   let sig=path.map(s=>s[2]).join('/')
   if(patterns.has(sig))rest.push(path)
   else{patterns.add(sig);diverse.push(path)}
  }
  routes=diverse.concat(rest).slice(0,30)
  if(state.from==='al'&&state.to==='es'&&(!state.start||state.start==='propanal')&&(!state.goal||state.goal==='propylprop')){
   let split=[['propanal','pracid'],['propanal','p1ol'],['pracid','propylprop']].map(([x,y])=>steps.find(s=>s[0]===x&&s[1]===y))
   if(split.every(Boolean)){split.split=true;routes.unshift(split)}
  }
 }
 if(state.route>=routes.length)state.route=0
 return routes[state.route]
}
const pickList=(label,id,items,value)=>'<label class="picker">'+label+'<select id="'+id+'">'+opts(items,value)+'</select></label>'
function pathPanel(){
 const route=currentRoute(),cats=visibleNodes.map(k=>[k,name(k)]).sort((a,b)=>a[1].localeCompare(b[1]))
 let p='<h1>合成路径</h1><div class="row path-controls"><div style="flex:1;min-width:0">'+pickList('Starting material','from',cats,state.from)+'</div>'+btn('swap','⇄','outline','交换起点与终点')+'<div style="flex:1;min-width:0">'+pickList('Target product','to',cats,state.to)+'</div></div>'
 p+=fold('限定具体结构'+(state.start||state.goal?' · 已限定':''),pickList('起点','start',[['','全部示例'],...compounds(state.from).map(c=>[c,formula(c)])],state.start)+pickList('终点','goal',[['','全部示例'],...compounds(state.to).map(c=>[c,formula(c)])],state.goal),!!(state.start||state.goal))
 p+='<p class="hint">按具体结构连接，最多 6 步。示例包含笔记原题和按所列规则推演的应用。每步列出一种方法，点开可查看完整条件与限制。</p>'
 if(route){
  let index=state.route
  p+=pickList('切换路线 · '+routes.length+' 个示例','route',routes.map((a,i)=>[String(i),(i+1)+' · '+(a.split?'分两份制备 propyl propanoate':a.length+' 步 · '+[a[0][0],...a.map(step=>step[1])].map(formula).join(' → '))]),String(index))
  p+='<div class="actions">'+btn('routePrev',ico('prev')+'上一条','outline')+tag((index+1)+' / '+routes.length)+btn('routeNext','下一条'+ico('next'),'outline')+'</div>'
  if(route.split)p+=note('split',true)
  route.forEach(([x,y,id,idx,qual,src],i)=>{
   let r=R[id],m=r.methods[idx]
   p+='<h3>'+(route.split?['A ·','B ·','A + B ·'][i]:('0'+(i+1)+' ·'))+' '+esc(r.type)+'</h3><div class="chem">'+esc(formula(x))+' → '+esc(formula(y))+'</div>'
   if(qual)p+='<p class="hint">'+esc(qual)+'</p>'
   p+=medium(m,false,id)+'<div class="row">'+btn('edge:'+id,'完整反应 '+ico('next'),'chip')+refs([src])+'</div>'
  })
 }else p+='<div class="notice">当前例库未收录这两个结构之间的路线。可更换具体结构或显示引申。未收录不代表反应不可行。</div>'
 return p+'<h3>笔记中的路线比较</h3>'+note('contrast')+note('switch')+note('chain')+(route?.split?'':note('split'))
}
function startQuiz(){
 state.quiz=matches().map(r=>r.id)
 for(let i=state.quiz.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[state.quiz[j],state.quiz[i]]=[state.quiz[i],state.quiz[j]]}
 state.qi=state.known=0;state.reveal=false;state.edge=state.quiz[0]||'';state.panel='quiz'
}
function quizPanel(){
 let size=state.quiz.length,i=state.qi,r=R[state.edge]
 if(!size)return empty()
 if(!r)return '<h1>本轮完成</h1><p>已掌握 '+state.known+' / '+size+' 条反应。</p>'+btn('retry','重新自测','filled')
 let p='<div class="row">'+tag((i+1)+' / '+size)+tag('已掌握 '+state.known,'subtle')+'</div>'
 if(!state.reveal)return p+(['carb','metal','neutral'].includes(r.id)?'<h3>'+esc(r.type)+'</h3>':'')+'<h2>'+esc(lhs(r))+'</h2><div class="chem">↓</div><h2>'+esc(rhs(r))+'</h2><p>回忆 reaction type、reagents 和完整 conditions。是否有 catalyst、solvent 或后续处理？</p>'+btn('show','查看答案','filled full')+'<p class="hint">点图中其他箭头可以指定下一道自测。</p>'
 return p+'<div class="actions">'+btn('again','再复习','outline')+btn('knew','已掌握 '+ico('next'),'filled')+'</div>'+detail(r,true)
}
const panelLabels={node:'物质详情',edge:'反应详情',list:'全部反应',tests:'Chemical tests',paths:'Reaction pathway finder',quiz:'自测',saved:'收藏'}
function controls(){
 document.querySelectorAll('nav button').forEach(el=>{let active=el.dataset.do==='mode:'+state.mode;el.classList.toggle('on',active);el.setAttribute('aria-pressed',active)})
 $('ext').setAttribute('aria-checked',String(state.ext))
 for(let key of ['displayed','condensed']){
  let active=(state.display&&focusOn()!=='steps')===(key==='displayed')
  $(key).classList.toggle('on',active);$(key).setAttribute('aria-pressed',active)
 }
 const testMode=state.mode==='tests'
 const bank=testMode?D.tests:rx.filter(r=>state.ext||!r.ext)
 const choices=reagents.filter(v=>bank.some(r=>(r.methods||[r]).some(m=>reagentOK(m,v))))
 if(!choices.includes(state.reagent))state.reagent=''
 if($('reagent').dataset.list!==choices.join(' ')){
  $('reagent').innerHTML=opts([['','Reagent'],...choices.map(v=>[v,v])])
  $('reagent').dataset.list=choices.join(' ')
 }
 for(let key of ['topic','type','reagent','query']){
  let e=$(key)
  if(e.value!==state[key])e.value=state[key]
  e.parentElement.classList.toggle('changed',!!state[key])
 }
 let isTests=state.mode==='tests'
 $('typeBox').hidden=isTests
 let amount=isTests?testMatch().length:matches().length
 $('list').innerHTML=ico('list')+(isTests?'检验清单':'反应清单')+'<span class="count">'+amount+'</span>'
 const local=focusKind()
 const shortNote=state.mode==='paths'?'示例结构 · 最多 6 步':isTests?'点击物质查看相关检验':state.mode==='quiz'?'先回忆，再核对':state.display?'Displayed formula · 示例结构':''
 $('context').innerHTML=local?
   '<div class="view-switch" role="group" aria-label="局部和全图切换"><button data-do="locate" aria-pressed="'+!state.locate+'" '+(!state.locate?'disabled':'')+'>'+(local==='compound'?'只看相关':local==='steps'?'逐步路线':'单步反应')+'</button><button data-do="locate" aria-pressed="'+state.locate+'" '+(state.locate?'disabled':'')+'>全图位置</button></div>':
   state.mode==='map'?
   '<div class="view-switch label-switch" role="group" aria-label="箭头标签">'+
   [['types','反应类型'],['tips','试剂提示'],['none','隐藏']].map(([key,label])=>
    '<button data-do="labels:'+key+'" aria-pressed="'+(state.labels===key)+'" aria-label="'+label+'"><span>'+label.slice(0,-2)+'</span>'+label.slice(-2)+'</button>'
   ).join('')+'</div>':esc(shortNote)
 let group=(k,v)=>'<span class="'+k+'"><em></em>'+v+'</span>'
 $('legend').innerHTML=state.node&&!isTests&&!state.edge?'<span style="color:#275ee7">'+ico('arrow')+'制备</span><span style="color:#c8427b">'+ico('arrow')+'反应</span>':group('blue','Hydrocarbons / R–X')+group('pink','O-containing')+group('violet','N-containing')
 if(focusOn()==='reaction')$('legend').innerHTML='<span>点物质看相关反应</span>'
 if(focusOn()==='steps')$('legend').innerHTML='<span>逐步路线使用具体简式</span><span>点箭头查条件</span>'
 else if(state.display)$('legend').innerHTML+='<span class="independent">展开式为各类物质的独立示例</span>'
 if(!isTests&&!focusOn())$('legend').innerHTML+='<span><b></b>Alcohol 分类</span><span style="color:#b63970">⇌ 可逆</span>'
}
function panel(){
 let p=state.panel,k=state.edge
 $('panel').hidden=!p;$('panel').dataset.kind=p;$('panel').classList.toggle('big',state.big)
 if(!p){$('detail').innerHTML='';return}
 let back=(p==='edge'&&state.last)||(p==='tests'&&state.test)
 $('panelhead').innerHTML=(back?ib('back','prev','返回'):'')+'<strong>'+panelLabels[p]+'</strong>'+
 ((p==='edge'||(p==='quiz'&&state.reveal))?ib('favorite','star',saved.includes(k)?'取消收藏':'收藏反应',saved.includes(k)):'')+
 ib('expand',state.big?'collapse':'expand','切换面板高度')+ib('close','x','关闭面板')
 $('detail').innerHTML=p==='node'?nodePanel(state.node):p==='edge'?detail(R[k]):p==='tests'?testPanel():p==='paths'?pathPanel():p==='quiz'?quizPanel():listPanel()
 $('detail').scrollTop=0
}
function paint(reset=false){
 const prev=layoutKey,before=[view.clientWidth,view.clientHeight]
 controls();graph();panel()
 if(reset||prev!==layoutKey||before[0]!==view.clientWidth||before[1]!==view.clientHeight)reframe()
}
function clean(){
 state.topic=state.type=state.reagent=state.query=''
}
function cancel(){
 state.edge=state.test=state.node=state.last=state.panel='';state.big=state.locate=state.prevLocate=false
}
function mode(m){
 if(state.mode==='tests'&&m!=='tests'&&state.reagent&&!rx.some(r=>r.methods.some(x=>reagentOK(x))))state.reagent=''
 if(m==='tests'&&state.reagent&&!D.tests.some(t=>reagentOK(t)))state.reagent=''
 cancel()
 state.mode=m
 if(m==='paths')clean()
 if(m==='tests')state.type=''
 if(m==='quiz')startQuiz()
 else if(m!=='map')state.panel=m
 paint()
}
function chooseNode(k,c=''){
 if(state.mode==='tests'){
  state.node=state.node===k?'':k;state.test='';state.panel='tests'
 }else if(state.mode==='paths'&&state.panel==='paths'){
  state.from=k;state.start=c;state.route=0;toast('起点已设为 '+(c?formula(c):name(k)))
 }else{
  let clear=state.node===k&&!state.edge
  cancel();state.mode='map';state.node=clear?'':k;state.panel=clear?'':'node'
 }
 paint()
}
function edge(k){
 if(state.mode==='quiz'){
  let j=state.quiz.indexOf(k)
  if(j<0){toast('请在筛选范围内选题');return}
  if(state.qi>=state.quiz.length)startQuiz()
  j=state.quiz.indexOf(k)
  if(j<state.qi){state.quiz.splice(state.qi,0,k)}else [state.quiz[state.qi],state.quiz[j]]=[k,state.quiz[state.qi]]
  state.edge=k;state.reveal=false;paint();return
 }
 if(!R[k])return
 state.big=false
 if(state.panel!=='edge'){state.last=state.panel;state.prevLocate=state.locate}
 state.locate=false
 const adjust=R[k].ext&&!state.ext
 if(adjust)state.ext=true
 state.panel='edge';state.edge=k
 paint(adjust)
}
function pick(el){
 const n=el.closest('[data-node]'),e=el.closest('[data-edge]')
 if(n){if(state.mode==='quiz')return;chooseNode(n.dataset.node,n.dataset.compound)}
 else if(e)edge(e.dataset.edge)
 else if(state.mode==='map'){cancel();paint()}
}
function filterChange(){
 state.node=state.test=state.edge=state.last=''
 if(state.mode==='paths')state.mode='map'
 if(state.mode==='quiz')startQuiz()
 else state.panel=state.mode==='tests'?'tests':filtered()?'list':''
 paint()
}
function updateSaved(){
 const id=state.edge,exists=saved.includes(id)
 saved=exists?saved.filter(s=>s!==id):[id,...saved]
 let local=true
 try{localStorage.setItem('atlas:9701:saved',JSON.stringify(saved))}catch{local=false}
 const b=$('panelhead').querySelector('[data-do="favorite"]')
 if(b)b.outerHTML=ib('favorite','star',exists?'收藏反应':'取消收藏',!exists)
 toast((exists?'已取消收藏':'已收藏')+(local?'':' · 仅本次打开有效'))
}
let pageIndex=0,pageZoom=1,modalReturn='',figureId=''
function dialog(title,html){
 const d=$('modal')
 d.className='';$('modalhead').innerHTML='<strong>'+title+'</strong>'+ib('dismiss','x','关闭')
 $('modalbody').innerHTML=html;$('modalbody').scrollTop=0
 if(!d.open)d.showModal()
}
function book(){
 modalReturn='book'
 const topics=[...new Set(pages.map(x=>x.split('.')[0]))]
 dialog('原笔记与 AS syllabus', '<h1>资料库</h1><p class="hint">所有页面已嵌入文件。点页码查看原图，可放大查看图中的 charges 与 curly arrows。</p>'+
 topics.sort((a,b)=>(a==='AS'?0:a<13?+a+30:+a)-(b==='AS'?0:b<13?+b+30:+b)).map(k=>'<h3>'+(k==='AS'?'9701 syllabus · 2025–2027':'T'+k+'　'+titles[k])+'</h3>'+refs(pages.filter(p=>p.startsWith(k+'.')))).join(''))
}
function paper(ref,reset=true){
 if(reset)pageZoom=1
 if(!$('modal').open)modalReturn=''
 if(ref.includes('.')){pageIndex=pages.indexOf(ref);figureId=''}else figureId=ref
 if(!D.images[ref]){toast('未收录本页');return}
 let optsList=pages.map(s=>[s,(s.startsWith('AS.')?'AS':'T'+s.split('.')[0])+' · p.'+s.split('.')[1]])
 $('modal').className='paper'
 $('modalhead').innerHTML=(modalReturn?ib('returnModal','prev','返回目录'):'')+'<strong>'+(figureId?'笔记原图':'原文')+'</strong>'+
 (figureId?'':ib('paperPrev','prev','上一页')+'<select id="pageSelect" aria-label="选择页面">'+opts(optsList,ref)+'</select>'+ib('paperNext','next','下一页'))+ib('paperSm','minus','缩小原图')+ib('paperLg','plus','放大原图')+ib('dismiss','x','关闭')
 $('modalbody').innerHTML='<img id="scan" style="width:'+(100*pageZoom)+'%" src="'+D.images[ref]+'" alt="'+esc(ref)+'">'
 $('modalbody').scrollTo(0,0)
 if(!$('modal').open)$('modal').showModal()
}
function help(){
 modalReturn='help'
 dialog('使用说明与核查记录','<h1>Reaction Atlas</h1><p>CAIE AS Chemistry 9701 · 2025–2027</p>'+
 '<div class="row">'+tag(Object.keys(N).length+' 类物质')+tag(rx.length+' 条反应')+tag(D.tests.length+' 项检验')+'</div>'+
 '<h3>怎样读图</h3><p>总览默认在每条反应箭头上显示英文 reaction type。点「试剂提示」切换为简短提示，点「隐藏」收起标签。点箭头或标签看单步反应及完整条件。灰色虚线仅连接 Alcohol 和它的三个类别。双指缩放、单指拖动。查看详情后返回原图时保留手动放大的位置。点百分比重新适应屏幕。按 / 搜索，Esc 返回。「恢复全图」清空筛选并回到基础视图。</p>'+
 '<p>点物质进入「只看相关」。左侧蓝色箭头显示制备，右侧粉色箭头显示该物质的反应。每行可以单独点开。切换到「全图位置」可在原图定位，其余物质淡出，无关连线隐藏。</p>'+
 '<p>虚线连接 Alcohol 与三种类别。平行的相反箭头各有自己的条件，详情标有 ⇌ 的反应可逆。+ ROH 表示共同参与的 alcohol。M 表示 reactive metal。C=C cleavage 的不同产物归在 Alkene 旁的虚线框，按两端结构分别判断。点开可见各类产物和条件。短标签仅供定位。</p>'+
 '<p>简式中 R 可代表相应的有机部分，具体范围见原页。部分节点展示代表式，如 poly(ethene)。展开式为各类物质独立的结构示例。逐步合成用路线中的实际简式，点物质可将其设为起点。颜色按学习分组，多官能团结构可能跨组。</p>'+
 '<h3>考纲与来源</h3><p>基础图收录 AS 核心转换及必要中间步骤。引申开放笔记中的应用实例。详情按学习用途折叠补充说明，考纲条款与原页分别可查。AS 未指定的机制不作必背推导。</p>'+
 '<p>MS 上标沿用笔记各句所列独立 P2 评分文件数，不能用作全库题频。例如 T21 p.1 的 bromine water 颜色句保留 MS¹⁰，旧清单未列 w22_22/Q3(a)(i) 的同类答案。未计数的简表和条件不补造上标。</p>'+
 '<p>路径按结构匹配示例，配套来源可能是通则。使用代表性试剂，并明确并行制备、额外底物及副产物。题目指定底物时请限定具体结构。筛选应用于反应清单及自测，合成路径独立按起终点与引申开关查找。</p>'+
 '<p>本文件供考前学习。选中原页放大核对所有表格、结构图和条件。</p><h2>已核对的差异</h2>'+reconcile())
}
function act(action){
 let [a,k]=action.split(':')
 switch(a){
 case 'mode':mode(k);return
 case 'node':chooseNode(k);return
 case 'edge':edge(k);return
 case 'labels':state.labels=k;paint();return
 case 'locate':state.locate=!state.locate;paint(true);return
 case 'help':help();return
 case 'book':book();return
 case 'favorite':updateSaved();return
 case 'saveList':cancel();state.mode='map';state.panel='saved';break
 case 'fit':if(overviewKey())overviewCamera=null;frame();return
 case 'plus':zoom(1.26);return
 case 'minus':zoom(1/1.26);return
 case 'reset':overviewCamera=null;state=defaults();paint(true);return
 case 'displayed':case 'condensed':
  if(a==='displayed'&&focusOn()==='steps'){
   state.locate=true;toast('全图显示各类物质的展开式示例，逐步路线使用具体结构简式')
  }
  state.display=a==='displayed';paint(true);return
 case 'ext':
  state.ext=!state.ext
  if(!state.ext){
   let ids=new Set([...rx.filter(r=>!r.ext).flatMap(pair),'t'])
   if(!ids.has(state.from)){state.from='ene';state.start=''}
   if(!ids.has(state.to)){state.to='ac';state.goal=''}
   if((state.node&&!ids.has(state.node))||R[state.edge]?.ext){state.edge=state.node='';state.panel=state.mode==='map'?'':state.mode}
  }
  if(state.mode==='quiz')startQuiz()
  state.route=0;paint(true);return
 case 'clear':clean();filterChange();return
 case 'list':
  if(state.mode==='tests'){state.node=state.test='';state.panel='tests'}
  else{let open=state.panel!=='list';cancel();state.mode='map';state.panel=open?'list':''}
  break
 case 'testnode':clean();cancel();state.node=k;state.mode=state.panel='tests';break
 case 'alltests':state.test=state.node='';clean();break
 case 'test':state.test=k;break
 case 'start':state.from=k;state.to=k==='ac'?'p':'ac';state.route=0;state.start=state.goal='';mode('paths');return
 case 'routePrev':case 'routeNext':state.route=(state.route+(a==='routePrev'?-1:1)+routes.length)%routes.length;break
 case 'swap':[state.from,state.to]=[state.to,state.from];[state.start,state.goal]=[state.goal,state.start];state.route=0;break
 case 'retry':startQuiz();break
 case 'show':state.reveal=true;break
 case 'again':case 'knew':
  if(a==='knew')state.known++
  state.reveal=false;state.qi++;state.edge=state.quiz[state.qi]||'';break
 case 'back':
  if(state.test)state.test=''
  else{state.edge='';state.panel=state.last;state.last='';state.locate=state.prevLocate;state.big=false}
  break
 case 'close':mode('map');return
 case 'expand':state.big=!state.big;$('panel').classList.toggle('big',state.big);$('panelhead').querySelector('[data-do=expand]').innerHTML=ico(state.big?'collapse':'expand');return
 case 'dismiss':$('modal').close();return
 case 'returnModal':if(modalReturn==='book')book();else help();return
 case 'page':case 'figure':paper(k);return
 case 'paperPrev':case 'paperNext':paper(pages[(pageIndex+(a==='paperPrev'?-1:1)+pages.length)%pages.length],false);return
 case 'paperLg':case 'paperSm':pageZoom=Math.max(.6,Math.min(3,pageZoom+(a==='paperLg'?.25:-.25)));$('scan').style.width=pageZoom*100+'%';return
 }
 paint()
}
document.addEventListener('click',ev=>{
 let b=ev.target.closest('[data-do]')
 if(b)act(b.dataset.do)
 if(ev.target===$('modal')){let rect=$('modal').getBoundingClientRect();if(ev.clientX<rect.left||ev.clientX>rect.right||ev.clientY<rect.top||ev.clientY>rect.bottom)$('modal').close()}
})
document.addEventListener('keydown',ev=>{
 if($('modal').open)return
 if(ev.key==='Escape'){act(state.test||state.last?'back':'close');$('query').blur()}
 if(ev.key==='/'&&ev.target!==$('query')){ev.preventDefault();$('query').focus()}
})
$('query').addEventListener('input',e=>{state.query=e.target.value;filterChange()})
document.addEventListener('change',e=>{
 let k=e.target.id,v=e.target.value
 if(['topic','type','reagent'].includes(k)){state[k]=v;filterChange()}
 if(['from','to','start','goal','route'].includes(k)){
  state[k]=k==='route'?+v:v
  if(k==='from')state.start=''
  if(k==='to')state.goal=''
  if(k!=='route')state.route=0
  paint()
 }
 if(k==='pageSelect')paper(v)
})
$('defs').innerHTML=Object.entries({idle:'#688abf',selected:'#275ee7',in:'#275ee7',out:'#df4d91'}).map(([name,c])=>'<marker id="arrow-'+name+'" markerUnits="userSpaceOnUse" markerWidth="14" markerHeight="14" refX="11.7" refY="6" orient="auto" viewBox="0 0 13 12"><path fill="'+c+'" d="M0 0L12 6 0 12 2.2 6Z"/></marker>').join('')
document.querySelectorAll('[data-icon]').forEach(el=>el.innerHTML=ico(el.dataset.icon))
$('nav').innerHTML=Object.entries(tabs).map(([m,[icon,label]])=>btn('mode:'+m,ico(icon)+label)).join('')
$('topic').innerHTML=opts([['','Topic'],...Array.from({length:10},(_,i)=>[''+(i+13),'Topic '+(i+13)])])
$('type').innerHTML=opts([['','Reaction type'],...[...new Set(rx.map(r=>r.type))].sort().map(k=>[k,k])])
$('reagent').innerHTML=opts([['','Reagent'],...reagents.map(k=>[k,k])])
paint(true)
