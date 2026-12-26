// Each atom is a separate SVG label. Lines stop at the periphery of the two atoms.
function molecule(id) {
 let atoms=[],bonds=[],extra='',span=31
 const A=(label,x,y,highlight=false)=>(atoms.push({label,x:x*span,y:y*span,highlight}),atoms.length-1)
 const link=(a,b,order=1)=>{bonds.push([a,b,order]);return b}
 const branch=(a,label,dx,dy,n=1,colour=true)=>link(a,A(label,atoms[a].x/span+dx,atoms[a].y/span+dy,colour),n)
 const H=(a,x,y)=>branch(a,'H',x,y,1,false)
 function methyl(c,d=1){H(c,0,-1);H(c,0,1);H(c,d,0)}
 function methylene(c){H(c,0,-1);H(c,0,1)}
 function acid(c,salt=false,ester=false){
  atoms[c].highlight=true;branch(c,'O',0,-1,2)
  let o=branch(c,salt?'O⁻':'O',1,0)
  if(ester)methyl(branch(o,'C',1,0,1,false))
  else if(salt) A('Na⁺',atoms[o].x/span+1.4,0)
  else H(o,1,0)
 }
 function nitrile(c,d=1){let n=branch(c,'C',d,0);branch(n,'N',d,0,3)}
 let l=A('C',0,0),r
 if(id==='gas'){branch(l,'O',1,0,2);branch(l,'O',-1,0,2)}
 else if(id==='cy'){
  let c=branch(l,'O',-1,0),a=branch(c,'C',-.38,1,1,false),b=branch(a,'C',.88,.68,1,false),e=branch(b,'C',.88,-.68,1,false)
  link(e,l);branch(l,'O',.42,-.94,2);H(a,-1,0);H(a,-.35,.94);H(b,-.66,.8);H(b,.66,.8);H(e,1,0);H(e,.35,.94)
 }
 else if(id==='t'){
  let a=branch(l,'C',-1,0,1,false),b=branch(l,'C',1,0,1,false),d=branch(l,'C',0,1,1,false)
  H(a,-1,0);H(a,0,-1);H(a,-.62,.8);H(b,1,0);H(b,0,-1);H(b,.62,.8)
  H(d,-.81,.58);H(d,.81,.58);H(d,0,1.18);H(branch(l,'O',0,-1),1,0)
 }
 else if(id==='hs'){
  methylene(l);H(branch(l,'O',-1,0),-1,0);let a=branch(l,'C',1,0,1,false);methylene(a)
  let b=branch(a,'C',1,0,1,false);methylene(b);let c=branch(b,'C',1,0);branch(c,'O',0,-1,2);branch(c,'O⁻',1,0)
 }
 else {
  r=link(l,A('C',1,0),id==='ene'?2:1)
  if(id==='ene'){
   atoms[l].highlight=atoms[r].highlight=true
   for(let i of [-1,1]){H(l,-.78,i*.67);H(r,.78,i*.67)}
  }else if(id==='pol'){
   methylene(l);methylene(r)
   extra='<path d="M-25 0 H-8 M39 0 H56 M-11 -40 H-16 V40 H-11 M42 -40 H47 V40 H42"/><text x="54" y="43" class="atom">n</text>'
   A('',-1,0);A('',2,0)
  }else if(id==='di'||id==='br'||id==='vic'){
   methylene(l);methylene(r);if(id==='di')H(branch(l,'O',-1,0),-1,0);else branch(l,'Br',-1,0)
   if(id==='vic')branch(r,'Br',1,0);else H(branch(r,'O',1,0),1,0)
  }else if(id==='dn'||id==='da'){
   methylene(l);methylene(r)
   if(id==='dn'){nitrile(l,-1);nitrile(r)}
   else {let c=branch(l,'C',-1,0);branch(c,'O',0,-1,2);H(branch(c,'O',-1,0),-1,0);acid(branch(r,'C',1,0))}
  }else {
   methyl(l,-1)
   if(id==='alk')methyl(r)
   if(['rx','oh','p','ox','am','cn'].includes(id)){
    methylene(r)
    if(id==='rx')branch(r,'Br',1,0)
    if(id==='cn')nitrile(r)
    if(id==='am'){let n=branch(r,'N',1,0);H(n,1,0);H(n,0,-1)}
    if(id==='oh'||id==='p')H(branch(r,'O',1,0),1,0)
    if(id==='ox'){branch(r,'O⁻',1,0);A('Na⁺',3.4,0)}
   } else if(['ac','salt','es'].includes(id))acid(r,id==='salt',id==='es')
   else if(id!=='alk'){
    if(['s','ha','hn'].includes(id)){H(r,0,1);H(branch(r,'O',0,-1),1,0)}
    else{branch(r,'O',0,-1,2);atoms[r].highlight=true}
    if(id==='ha'){let c=branch(r,'C',1,0);atoms[c].highlight=true;branch(c,'O',0,1,2);H(branch(c,'O',1,0),1,0)}
    else if(id==='hn')nitrile(r)
    else if(id==='al')H(r,1,0)
    else{let c=branch(r,'C',1,0,1,false);if(id==='s'){H(c,.72,-.69);H(c,0,1);H(c,1,.21)}else methyl(c)}
   }
  }
 }
 let xs=atoms.map(a=>a.x),ys=atoms.map(a=>a.y)
 let x=Math.min(...xs)-14,y=Math.min(...ys)-13,w=Math.max(...xs)+16-x,h=Math.max(...ys)+13-y
 if(id==='pol'){y=-50;h=104}
 let html=extra
 for(let[i,j,n]of bonds){
  const a=atoms[i],b=atoms[j],dx=b.x-a.x,dy=b.y-a.y,len=Math.hypot(dx,dy),u=dx/len,v=dy/len
  const offset=a.label.length>1?11:8,end=b.label.length>1?11:8
  for(let k=0;k<n;k++){let z=(k-(n-1)/2)*3.6
   html+='<path d="M'+(a.x+offset*u-z*v)+' '+(a.y+offset*v+z*u)+' L'+(b.x-end*u-z*v)+' '+(b.y-end*v+z*u)+'"/>'
  }
 }
 return {vb:[x,y,w,h].join(' '),html:html+atoms.map(a=>'<text class="atom '+(a.highlight?'mark':'')+'" x="'+a.x+'" y="'+(a.y+5)+'">'+a.label+'</text>').join('')}
}
const structures=Object.fromEntries(Object.keys(N).map(k=>[k,molecule(k)]))
function display(k,attrs=''){
 return '<svg class="structure" '+attrs+' viewBox="'+structures[k].vb+'" role="img" aria-label="'+esc(N[k].example)+'">'+structures[k].html+'</svg>'
}
// Fixed layout. Link endpoints are clipped to card outlines along each tangent.
const baseCoords={gas:[145,90],alk:[470,90],am:[795,90],cn:[1120,90],salt:[1445,90],
 pol:[145,310],ene:[470,310],rx:[795,310],es:[1120,310],ac:[1445,310],
 vic:[145,530],di:[470,530],oh:[795,530],p:[1120,530],al:[1445,530],
 ox:[145,750],t:[470,750],s:[795,750],ke:[1120,750],hn:[1445,750],
 dn:[-180,530],da:[-180,750],br:[-180,310],ha:[1770,750],cy:[1770,530],hs:[1770,310]}
// controls are pairs on the page, or a numeric normal distance from the straight path.
const wires=[
 ['burn','alk','gas',0,'O₂'],['dispose','pol','gas',0],['poly','ene','pol',0,'Polymer'],
 ['crack','alk','ene',55,'Cracking'],['hydrogen','ene','alk',55,'H₂'],
 ['rad','alk','rx',0,'UV'],['ammo','rx','am',0,'NH₃'],['cyan','rx','cn',0,'+1 C'],
 ['nbase','cn','salt',0,'OH⁻'],['nac','cn','ac',0,'H⁺'],
 ['base','es','salt',0,'OH⁻'],['hx','ene','rx',-46,'HX'],['elim','rx','ene',-46,'− HX'],
 ['x2','ene','vic',0,'X₂'],['vdi','vic','di',0,'OH⁻'],
 ['cold','ene','di',0,'[O]'],['hot','ene','ac',[[555,194],[630,194],[1200,194],[1295,194]],'C=C cleavage'],
 ['hot','ene','ke',[[555,194],[630,194],[965,194],[965,610],[965,642]],'',1],
 ['oburn','oh','gas',[[690,623],[13,623],[13,90]],'O₂'],
 ['sod','oh','ox',[[693,657],[257,657]],'Na'],
 ['hydrate','ene','oh',55,'Hydration'],['dry','oh','ene',55,'− H₂O'],
 ['sub','rx','oh',60,'OH⁻(aq)'],['hal','oh','rx',60,'–OH → X'],
 ['est','ac','es',46,'+ ROH'],['acid','es','ac',46,'H⁺ / H₂O'],
 ['est','oh','es',46,'',1],['acid','es','oh',46,'',1],['base','es','oh',0,'',1],
 ['metal','ac','salt',-141,'M'],['neutral','ac','salt',-46,'OH⁻'],['carb','ac','salt',46,'CO₃²⁻'],['acidify','salt','ac',-141,'H⁺'],
 ['pac','p','ac',-49,'2[O]'],['rac','ac','p',-49,'4[H]'],['aac','al','ac',0,'[O]'],
 ['opal','p','al',-43,'[O]'],['rap','al','p',-43,'2[H]'],['sok','s','ke',-43,'[O]'],['rks','ke','s',-43,'2[H]'],
 ['ahcn','al','hn',0,'+1 C'],['khcn','ke','hn',0,'+1 C'],
 ['diCN','vic','dn',0,'+2 C'],['dacid','dn','da',0,'Hydrolysis'],
 ['bwater','ene','br',[[345,405],[-60,405]],'Br₂(aq)'],['bdi','br','di',[[-59,431],[345,431]]],
 ['hac','hn','ha',0,'H⁺'],['cyc','ha','cy',-61,'− H₂O'],['ring','cy','ha',-61,'+ H₂O'],
 ['rbase','cy','hs',0,'Alkaline'],['hacid','hs','ha',[[1905,90+220],[1905,750]],'H⁺'],
 ['family','oh','p',0],['family','oh','s',0],['family','oh','t',0]
]
let coords=baseCoords,tall=false
function arrange(){
 tall=view.clientHeight>view.clientWidth*.97
 coords=tall?Object.fromEntries(Object.entries(baseCoords).map(([k,[x,y]])=>[k,[y*1.5,x*.82]])):baseCoords
}
const W=211,HW=W/2
function cardH(){return state.display?130:87}
const xy=p=>p.join(' ')
function clip(c,t,off=0){
 const dx=t[0]-c[0],dy=t[1]-c[1]
 const r=Math.max(Math.abs(dx)/HW,Math.abs(dy)/(cardH()/2))
 const d=1/r+off/Math.hypot(dx,dy)
 return [c[0]+dx*d,c[1]+dy*d]
}
function curve(a,b,control){
 const s=coords[a],t=coords[b]
 if(Array.isArray(control)){
  let points=[clip(s,control[0],4),...control,clip(t,control[control.length-1],6)]
  let d='M'+xy(points[0])
  for(let i=1;i<points.length-1;i++){
   let v=points[i],p=points[i-1],q=points[i+1],len=z=>Math.hypot(z[0]-v[0],z[1]-v[1]),n=Math.min(24,len(p)*.45,len(q)*.45)
   let u=z=>v.map((x,j)=>x+(z[j]-x)*n/len(z))
   d+=' L'+xy(u(p))+' Q'+xy(v)+' '+xy(u(q))
  }
  return d+' L'+xy(points[points.length-1])
 }
 let dx=t[0]-s[0],dy=t[1]-s[1],l=Math.hypot(dx,dy)
 let center=[s[0]+dx/2-control*dy/l,s[1]+dy/2+control*dx/l]
 let start=clip(s,center,4),end=clip(t,center,6)
 return 'M'+xy(start)+' Q'+xy(center)+' '+xy(end)
}
const svg=document.getElementById('atlas'),view=document.getElementById('viewport'),scene=document.getElementById('scene')
const alc=['p','s','t']
const linked=(k,arr)=>arr.includes(k)||(alc.includes(k)&&arr.includes('oh'))||(k==='oh'&&arr.some(x=>alc.includes(x)))
const related=(r,k)=>linked(k,r.a)||linked(k,r.b)
const pair=(r)=>r.a.concat(r.b)
let cam={x:0,y:0,k:1},fitScale=1,visibleNodes=[]
function graph(){
 arrange()
 const useTests=state.mode==='tests',qz=state.mode==='quiz',usePaths=state.mode==='paths'
 const active=useTests?testMatch():matches(),nav=state.node,focus=state.edge
 const walk=usePaths?currentRoute():null
 let all=rx.filter(r=>!r.ext||state.ext),allowed=new Set(all.map(r=>r.id)),full=new Set(all.flatMap(pair))
 full.add('t');visibleNodes=[...full]
 const direct=focus?[focus]:usePaths?(walk||[]).map(s=>s[2]):[]
 const focusTests=state.test?[state.test]:active.map(r=>r.id)
 const span=useTests?[]:direct.length?rx.filter(r=>direct.includes(r.id)):active.filter(r=>!nav||related(r,nav))
 const keyIds=new Set(span.map(r=>r.id))
 const lit=new Set(useTests?D.tests.filter(r=>focusTests.includes(r.id)&&(!nav||testOn(r,nav))).flatMap(t=>t.nodes):span.flatMap(pair))
 if(nav)lit.add(nav)
 if(walk&&!focus){
  lit.clear()
  for(let [x,y,id]of walk){
   lit.add(D.paths.compounds[x][0]);lit.add(D.paths.compounds[y][0])
   if(id==='hot'&&x!=='mebutene')continue
   for(let k of pair(R[id]))lit.add(k)
  }
 }
 if(state.query&&!focus&&!nav&&!useTests)for(let k of visibleNodes)if(nodeOK(k)&&active.some(r=>related(r,k)))lit.add(k)
 const dim=!!(nav||focus||direct.length||state.test||filtered()||useTests)
 if(lit.has('oh')&&!nav&&!focus&&!walk&&!useTests&&!state.query)alc.forEach(k=>lit.add(k))
 if(nav==='oh'&&!useTests)alc.forEach(k=>lit.add(k))
 let content='',labels=[],nodes=''
 let w=cardH(),typeView=state.display
 for(let [id,a,b,curveArgs,label,aux]of wires){
  let family=id==='family'
  if(useTests||(!family&&!allowed.has(id)))continue
  let hit=family?lit.has(b)&&lit.has(a):keyIds.has(id)
  if(aux&&!(hit&&(focus||nav||walk||filtered())))continue
  let role=hit&&dim&&!family?(nav&&!focus&&!walk?(linked(nav,R[id].a)?'out':'in'):'selected'):'idle'
  if(id==='hot'&&walk&&!focus&&walk.some(st=>st[2]==='hot')&&!lit.has(b))continue
  if(tall&&Array.isArray(curveArgs))curveArgs=curveArgs.map(([x,y])=>[y*1.5,x*.82]);else if(tall)curveArgs=-curveArgs
  const path=curve(a,b,curveArgs),atten=dim&&!hit?' faded':''
  const cls='wire '+role+atten+(family?' family':'')+(aux?' aux':'')+(R[id]?.ext?' extension':'')
  const attr=family?'':' data-edge="'+id+'"'
  content+='<g class="'+cls+'"'+attr+(family?'':' tabindex="0" role="button" aria-label="'+esc(short(R[id]))+'"')+'><path class="under" d="'+path+'"/><path d="'+path+'" class="line" '+(family?'':'marker-end="url(#arrow-'+role+')"')+' />'+(family?'':'<path d="'+path+'" class="target"/>')+'</g>'
  if(label&&!qz){
   if(id==='metal')label='M'
   if(id==='hot'&&walk&&walk.some(st=>st[2]==='hot'&&D.paths.compounds[st[1]][0]==='ke'))label='C=C cleavage'
   let el=document.createElementNS('http://www.w3.org/2000/svg','path')
   el.setAttribute('d',path)
   let point=el.getPointAtLength(el.getTotalLength()*({hot:.51,sod:.43,hacid:.5, bwater:.55}[id]||.5))
   let x=point.x,y=point.y
   if(!tall){
    if(id==='rad'){x+=43;y+=29}
    if(id==='cyan'){x-=42;y+=28}
    if(id==='hot'){x=1085;y=194}
    if(id==='ammo')y-=25
    if(id==='nac'){x-=42;y-=28}
    if(id==='base'){x-=42;y+=28}
    if(id==='sub')y-=14
    if(id==='hal'){y+=16;x+=5}
    if(id==='x2'&&state.ext){x-=50;y+=34}
    if(id==='bwater')x-=75
    if(id==='sod')x-=85
    if(id==='oburn'){x=370;y=623}
   }else{
    if(id==='rad'){x+=49;y+=40}
    if(id==='cyan'){x+=64;y-=51}
    if(id==='hot'){x=300;y=876}
    if(id==='nac'){x-=61;y-=50}
    if(id==='base'){x+=59;y-=48}
    if(id==='x2'&&state.ext){x+=62;y-=51}
    if(id==='sod')y-=85
    if(id==='oburn'){x=934.5;y=303}
    if(id==='hydrate')label='H₂O'
    if(id==='acid')label='H⁺'
    if(id==='est')label='+ ROH'
    if(id==='bwater')y-=45
   }
   const sz=label.length>11?13.8:15.3
   const wide=label.length>11?109:Math.max(30,label.length*sz*.51+14)
   const badge=label.includes('+1')||label.includes('+2')||id==='hot'?' growth':R[id].rev?' equilibrium':''
   labels.push('<g transform="translate('+x+' '+y+')" class="edge-label '+role+atten+badge+'"'+attr+'><rect x="'+(-wide/2)+'" y="-12" rx="10" width="'+wide+'" height="24"/><text y="5" font-size="'+sz+'">'+label+'</text></g>')
  }
 }
 for(let k of visibleNodes){
  let n=N[k],pos=coords[k],selected=k===nav,light=lit.has(k)
  let name=n.name,sz=Math.min(20.5,(W-18)/(name.length*.52))
  let centre=typeView?-(w/2)+24:-9
  let classes=['node',n.family,dim&&!light?'muted':'',selected?'chosen':'',light&&dim?'bright':''].join(' ')
  nodes+='<g transform="translate('+xy(pos)+')" class="'+classes+'" data-node="'+k+'" tabindex="0" role="button" aria-label="'+esc(n.name)+'"><rect class="box" x="'+-HW+'" y="'+-w/2+'" width="'+W+'" height="'+w+'" rx="16"/><text class="node-name" font-size="'+sz+'" y="'+centre+'">'+name+'</text>'+
    (typeView?display(k,'x="-97" y="-36" width="194" height="94"'):'<text class="formula" y="21">'+esc(n.formula)+'</text>')+'</g>'
 }
 scene.innerHTML=content+labels.join('')+nodes
}
function move(){
 scene.setAttribute('transform','translate('+cam.x+' '+cam.y+') scale('+cam.k+')')
 document.getElementById('percent').textContent=Math.round(cam.k/fitScale*100)+'%'
}
function frame(){
 let xs=visibleNodes.map(k=>coords[k][0]),ys=visibleNodes.map(k=>coords[k][1])
 let left=Math.min(...xs)-(tall?113:state.ext?115:145),right=Math.max(...xs)+(tall?113:state.ext?157:116)
 let top=Math.min(...ys)-(tall&&!state.ext?124:cardH()/2+10),bottom=Math.max(...ys)+(tall?(state.ext?132:120):cardH()/2+10)
 let w=view.clientWidth-26,h=view.clientHeight-20
 fitScale=Math.max(.02,Math.min(w/(right-left),h/(bottom-top)))
 cam.k=fitScale
 cam.x=view.clientWidth/2-(left+right)/2*cam.k
 cam.y=view.clientHeight/2-(top+bottom)/2*cam.k
 move()
}
function zoom(m,x=view.clientWidth/2,y=view.clientHeight/2){
 let k=Math.max(fitScale*.55,Math.min(Math.max(4,fitScale*8),cam.k*m))
 cam.x=x-(x-cam.x)*k/cam.k;cam.y=y-(y-cam.y)*k/cam.k;cam.k=k;move()
}
let pointers=new Map(),origin=null,moved=false
const distance=ps=>Math.hypot(ps[0].x-ps[1].x,ps[0].y-ps[1].y)
function here(ev){let rect=svg.getBoundingClientRect();return {x:ev.clientX-rect.left,y:ev.clientY-rect.top}}
const centroid=ps=>ps.reduce((o,p)=>({x:o.x+p.x/ps.length,y:o.y+p.y/ps.length}),{x:0,y:0})
svg.addEventListener('pointerdown',ev=>{
 if(ev.button!==0)return
 if(!pointers.size){origin={...here(ev),target:ev.target};moved=false}
 else moved=true
 pointers.set(ev.pointerId,here(ev));if(ev.isTrusted)svg.setPointerCapture(ev.pointerId)
})
svg.addEventListener('pointermove',ev=>{
 if(!pointers.has(ev.pointerId))return
 const old=[...pointers.values()],p=here(ev)
 if(Math.hypot(p.x-origin.x,p.y-origin.y)>5)moved=true
 if(!moved)return
 svg.classList.add('dragging')
 pointers.set(ev.pointerId,p)
 let ps=[...pointers.values()],a=centroid(old),b=centroid(ps)
 cam.x+=b.x-a.x;cam.y+=b.y-a.y
 if(ps.length>1)zoom(distance(ps)/Math.max(.01,distance(old)),b.x,b.y)
 else move()
})
function finish(ev){
 if(!pointers.has(ev.pointerId))return
 pointers.delete(ev.pointerId)
 if(!pointers.size){
  svg.classList.remove('dragging')
  if(!moved&&ev.type==='pointerup')pick(origin.target)
  origin=null
 }
}
for(const name of ['pointerup','pointercancel','lostpointercapture'])svg.addEventListener(name,finish)
svg.addEventListener('wheel',ev=>{
 ev.preventDefault()
 const pt=here(ev)
 if(ev.ctrlKey||ev.metaKey||ev.deltaMode||Math.abs(ev.deltaY)>=48&&!ev.deltaX&&Number.isInteger(ev.deltaY))zoom(Math.exp(-Math.max(-2,Math.min(2,ev.deltaY*.006))),pt.x,pt.y)
 else{cam.x-=ev.deltaX;cam.y-=ev.deltaY;move()}
},{passive:false})
svg.addEventListener('keydown',e=>{if(['Enter',' '].includes(e.key)){e.preventDefault();pick(e.target)}})
function reframe(){if(visibleNodes.length){if(tall!==(view.clientHeight>view.clientWidth*.97))graph();frame()}}
new ResizeObserver(reframe).observe(view);window.addEventListener('resize',reframe)
