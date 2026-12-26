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
// The map has fixed ports on each side of a card. The short, independent
// parallel segments are intentional: opposite directions have different data.
const svg=document.getElementById('atlas'),view=document.getElementById('viewport'),scene=document.getElementById('scene')
const alc=['p','s','t']
const linked=(k,arr)=>arr.includes(k)||(alc.includes(k)&&arr.includes('oh'))||(k==='oh'&&arr.some(x=>alc.includes(x)))
const related=(r,k)=>linked(k,r.a)||linked(k,r.b)
const pair=(r)=>r.a.concat(r.b)
let cam={x:0,y:0,k:1},fitScale=1,visibleNodes=[],tall=false,coords={},bounds
const W=238,HW=W/2
function cardH(){return tall?158:(state.display?150:106)}
const xy=p=>p.join(' ')
const oriented=([x,y])=>tall?[y,x]:[x,y]
const orient=()=>view.clientHeight>view.clientWidth*.97
// Position ports in the logical orientation before transposing the network.
function board(){
 const w=tall?cardH():W,h=tall?W:cardH()
 const X=w+(tall?164:172),Y=h+(tall?187:174)
 const plus=state.ext
 const places={
  am:[0,0],cn:[1.05,0],ac:[2.18,0],al:[4.24,0],hn:[5.29,0],
  cut:[0,1.06],rx:[1.05,1.06],salt:[2.18,1.06],es:[3.19,1.06],p:[3.19,0],
  vic:[plus?-.30:0,2.24],ene:[1.05,2.24],alk:[2.18,2.24],oh:[3.29,2.24],s:[4.30,2.24],ke:[4.30,1.06],
  di:[plus?-.57:0,3.24],pol:[1.58,3.24],gas:[2.61,3.24],t:[3.87,3.24],ox:plus?[4.77,3.24]:[5.29,2.24],
  br:[.47,3.24],dn:[-1.35,2.24],da:[-1.35,1.06],ha:[5.64,1.06],cy:[5.64,2.24],hs:[5.64,3.24]
 }
 const point=([a,b])=>[a*X,b*Y]
 let loc=Object.fromEntries(Object.entries(places).map(([k,p])=>[k,point(p)]))
 coords=Object.fromEntries(Object.entries(loc).map(([k,p])=>[k,oriented(p)]))
 function port(k,side,d=0){
  const [x,y]=loc[k],dx=w/2,dy=h/2
  if(side==='L'||side==='R')return [x+(side==='R'?1:-1)*(dx+7),y+d*dy]
  return [x+dx*d,y+(side==='B'?1:-1)*(dy+7)]
 }
 const list=[]
 function wire(id,a,side,u,b,end,v,txt='',via=[],f=.5,aux=false){
  const route=[port(a,side,u),...via,port(b,end,v)].map(oriented)
  list.push({id,a,b,route,txt,f,aux})
 }
 // Nitrogen compounds and acids
 wire('ammo','rx','T',-.72,'am','B',.45,'NH₃')
 wire('cyan','rx','T',0,'cn','B',0,'+1 C')
 wire('nac','cn','R',0,'ac','L',0,'H⁺')
 wire('nbase','cn','B',.65,'salt','L',-.58,'OH⁻')
 wire('base','es','L',0,'salt','R',0,'OH⁻')
 let upper=-h/2-49
 wire('aac','al','T',0,'ac','T',0,'[O]',[[loc.al[0],upper],[loc.ac[0],upper]])
 wire('ahcn','al','R',0,'hn','L',0,'+1 C')
 wire('khcn','ke','T',.32,'hn','B',-.45,'+1 C')
 // Reducible groups
 wire('opal','p','R',-.42,'al','L',-.42,'[O]')
 wire('rap','al','L',.42,'p','R',.42,'2[H]')
 wire('sok','s','T',-.56,'ke','B',-.56,'[O]')
 wire('rks','ke','B',.56,'s','T',.56,'2[H]')
 wire('pac','p','L',-.44,'ac','R',-.44,'2[O]')
 wire('rac','ac','R',.32,'p','L',.32,'4[H]')
 // Separate neutralisation, metal, carbonate and acidification routes.
 for(let [id,txt,offset] of [['metal','M',-.78],['neutral','OH⁻',-.38],['carb','CO₃²⁻',.02],['acidify','H⁺',.42]]){
  if(id==='acidify')wire(id,'salt','T',offset,'ac','B',offset,txt)
  else wire(id,'ac','B',offset,'salt','T',offset,txt)
 }
 wire('est','ac','B',.82,'es','T',-.62,'+ ROH',[[loc.ac[0]+.56*w,.73*Y],[loc.es[0]-.56*w,.73*Y]],.54)
 wire('acid','es','T',.51,'ac','R',.84,'H⁺',[[loc.es[0]+.255*w,.48*Y],[loc.es[0]-.29*w,.48*Y]],.42)
 wire('est','oh','T',-.53,'es','B',-.53,'',[],.5,true)
 wire('acid','es','B',-.09,'oh','T',-.09,'',[],.5,true)
 wire('base','es','B',.35,'oh','T',.35,'',[],.5,true)
 // Hydrocarbons, halogen and hydroxy compounds
 wire('hx','ene','T',-.44,'rx','B',-.44,'HX')
 wire('elim','rx','B',.21,'ene','T',.21,'− HX')
 wire('x2','ene','L',0,'vic','R',0,'X₂')
 wire('vdi','vic','B',-.13,'di','T',-.15,'OH⁻')
 wire('cold','ene','L',.75,'di','T',.75,'[O]')
 wire('hot','ene','T',-.78,'cut','B',.40,'')
 wire('hydrogen','ene','R',-.44,'alk','L',-.44,'H₂')
 wire('crack','alk','L',.44,'ene','R',.44,'Cracking')
 wire('rad','alk','T',-.64,'rx','B',.78,'UV',[[1.66*X,1.895*Y],[1.33*X,1.895*Y]])
 wire('poly','ene','B',.75,'pol','T',-.19,'Polymer')
 wire('burn','alk','B',0,'gas','T',0,'O₂')
 wire('dispose','pol','R',0,'gas','L',0)
 wire('oburn','oh','B',-.79,'gas','T',.57,'O₂')
 if(plus)wire('sod','oh','R',.68,'ox','T',0,'Na',[[3.96*X,2.73*Y],[4.60*X,2.73*Y]])
 else wire('sod','oh','R',.72,'ox','B',0,'Na',[[3.96*X,2.73*Y],[5.29*X,2.73*Y]])
 wire('sub','rx','R',-.48,'oh','L',-.61,'OH⁻(aq)',[[1.75*X,1.53*Y],[2.66*X,1.53*Y]])
 wire('hal','oh','L',.17,'rx','R',.40,'–OH → X',[[2.52*X,1.745*Y],[1.54*X,1.745*Y]])
 // The return lanes run below the combustion cluster, never across it.
 for(const [id,txt,d] of [['hydrate','H₂O',0],['dry','− H₂O',1]]){
  const i=1.05
  const level=loc.gas[1]+h/2+39+d*45,first=i*X+(.25-.48*d)*w/2,end=3.29*X+(-.29+.5*d)*w/2
  let a=port('ene','B',.25-.48*d)
  let b=port('oh','B',-.29+.5*d)
  const route=[a,[first,level],[end,level],b]
  if(d)route.reverse()
  list.push({id,a:d?'oh':'ene',b:d?'ene':'oh',route:route.map(oriented),txt,f:.51})
 }
 wire('family','oh','B',.69,'t','T',-.2)
 wire('family','oh','R',0,'s','L',0)
 wire('family','oh','T',.80,'p','B',.36,'',[[3.72*X,1.7*Y],[3.72*X,.54*Y]])
 // Additional applications
 wire('diCN','vic','L',0,'dn','R',0,'+2 C')
 wire('dacid','dn','T',0,'da','B',0,'H⁺')
 wire('bwater','ene','B',-.65,'br','T',.26,'Br₂(aq)')
 wire('bdi','br','L',0,'di','R',0)
 wire('hac','hn','B',.4,'ha','T',-.25,'H⁺')
 wire('cyc','ha','B',-.52,'cy','T',-.52,'− H₂O')
 wire('ring','cy','T',.49,'ha','B',.49,'+ H₂O')
 wire('rbase','cy','B',0,'hs','T',0,'OH⁻')
 let side=loc.hs[0]+w/2+54
 wire('hacid','hs','R',0,'ha','R',0,'H⁺',[[side,loc.hs[1]],[side,loc.ha[1]]])
 return list
}
function bend(pts){
 let d='M'+xy(pts[0])
 for(let i=1;i<pts.length-1;i++){
  let v=pts[i],p=pts[i-1],q=pts[i+1]
  const len=z=>Math.hypot(z[0]-v[0],z[1]-v[1])
  let n=Math.min(29,len(p)*.46,len(q)*.46)
  if(n>0){
   const u=z=>v.map((x,j)=>x+(z[j]-x)*n/len(z))
   d+=' L'+xy(u(p))+' Q'+xy(v)+' '+xy(u(q))
  }
 }
 return d+' L'+xy(pts[pts.length-1])
}
function card(k,at,extra='',opts={}){
 const [x,y]=at,n=N[k],typeView=state.display,h=opts.h||cardH(),w=W,cut=k==='cut'
 const title=opts.alias||(cut?'C=C cleavage':n.name)
 const sz=Math.min(focusOn()?22.7:24,(w-16)/Math.max(1,title.length*.51))
 const attrs=cut?'data-edge="hot"':'data-node="'+k+'"'
 const classes=(cut?'outcome violet':'node '+n.family)+' '+extra
 let yName=typeView&&!cut&&!opts.complete?-Math.min(50,h/2-23):-8
 let nameTag=svgLabel(0,yName,title,'node-name',sz)
 let lines
 if(cut)lines=svgLabel(0,21,'RCOOH / R₂C=O / CO₂ + H₂O','cut-result',16)
 else if(opts.complete)lines=svgLabel(0,23,'CO₂ + H₂O','formula',22)
 else if(typeView){
  const area=Math.min(102,h-42)
  lines=display(k,'x="-108" y="'+(yName+8)+'" width="216" height="'+area+'"')
 }else lines=svgLabel(0,23,n.formula,'formula',focusOn()?21:23)
 if(opts.hub&&h>245){
  // Anchor the central functional group while the banks grow independently.
  nameTag=svgLabel(0,-70,title,'node-name',sz)
  lines=display(k,'x="-110" y="-55" width="220" height="112"')+svgLabel(0,86,n.formula,'formula',22)
 }
 return '<g transform="translate('+x+' '+y+')" class="'+classes+'" '+attrs+' tabindex="0" role="button" aria-label="'+esc(cut?short(R.hot):title)+'"><rect class="box" x="'+-w/2+'" y="'+-h/2+'" width="'+w+'" height="'+h+'" rx="16"/>'+nameTag+lines+'</g>'
}
// The board names each conversion once. Use the same terms as the detail
// cards, splitting long names only at word boundaries. Multiple reactants
// and co-products on the locator map do not create additional reactions.
function typeLines(r){
 if(r.type==='Esterification')return [r.type,'(condensation)']
 if(r.type==='Hydrolysis')return r.title.split(' ')
 if(r.id==='hydrogen')return ['Addition /','reduction']
 if(r.id==='sub')return [r.type+' (hydrolysis)']
 if(r.id==='hydrate')return [r.type]
 const lines=r.type.split(' ')
 if(['vdi','bdi'].includes(r.id))lines.push('(hydrolysis)')
 return lines
}
const labelMetrics=document.createElement('canvas').getContext('2d')
function typeMark(id,x,y,role,attr){
 const r=R[id],rows=typeLines(r)
 const turn=tall?['hydrate','dry','sub','hal','aac'].includes(id):
   ['metal','neutral','carb','acidify','hacid'].includes(id)
 const size=id==='neutral'?20:21
 labelMetrics.font='bold '+size+'px Arial, sans-serif'
 let wide=Math.ceil(Math.max(...rows.map(t=>labelMetrics.measureText(t).width)))+12
 const step=size*1.08,h=step*rows.length+6
 const text=rows.map((t,i)=>'<text y="'+((i-(rows.length-1)/2)*step+size*.34)+'" font-size="'+size+'">'+esc(t)+'</text>').join('')
 return '<g class="edge-label reaction-type '+role+(r.rev?' equilibrium':'')+'"'+attr+' transform="translate('+x+' '+y+')'+(turn?' rotate(-90)':'')+'"><rect x="'+(-wide/2)+'" y="'+(-h/2)+'" rx="7" width="'+wide+'" height="'+h+'"/>'+text+'</g>'
}
function graphic(){
 let lines=[],labels=[],cards=[]
 const link=({id,route,txt,f,aux,showType},role='idle',flags='')=>{
  const family=id==='family'
  const cls='wire '+role+(family?' family':'')+(aux?' aux':'')+(R[id]?.ext?' extension':'')+flags
  const attr=family?'':' data-edge="'+id+'"'
  const path=bend(route)
  lines.push('<g class="'+cls+'"'+attr+(family?'':' tabindex="0" role="button" aria-label="'+esc(short(R[id])+(showType?' · '+typeLines(R[id]).join(' '):''))+'"')+'><path class="under" d="'+path+'"/><path d="'+path+'" class="line" '+(family?'':'marker-end="url(#arrow-'+role+')"')+' />'+(family?'':'<path d="'+path+'" class="target"/>')+'</g>')
  if((!txt&&!showType)||state.mode==='quiz')return
  const el=document.createElementNS('http://www.w3.org/2000/svg','path')
  el.setAttribute('d',path)
  let {x,y}=el.getPointAtLength(el.getTotalLength()*f)
  if(showType){labels.push(typeMark(id,x,y,role,attr));return}
  const sz=16.6,wide=Math.max(32,txt.length*sz*.515+12)
  const badge=txt.includes('+1')||txt.includes('+2')?' growth':R[id].rev?' equilibrium':''
  labels.push('<g transform="translate('+x+' '+y+')" class="edge-label '+role+badge+'"'+attr+'><rect x="'+(-wide/2)+'" y="-13" rx="10" width="'+wide+'" height="26"/><text y="5" font-size="'+sz+'">'+txt+'</text></g>')
 }
 return {cards,link,draw:()=>{
  scene.innerHTML=lines.join('')+labels.join('')+cards.join('')
  bounds=scene.getBBox()
 }}
}
// In focus view each conversion has its own row. The left and right banks
// connect to a shared compound, never to each other or to a different step.
function focusKind(){
 if(state.mode==='paths'&&state.panel==='paths'&&currentRoute())return 'steps'
 if(state.mode==='map'&&state.panel==='node')return 'compound'
 if(state.mode!=='quiz'&&state.panel==='edge')return 'reaction'
 return ''
}
let layoutKey=''
const focusOn=()=>!state.locate&&focusKind()
function svgLabel(x,y,text,style,size){
 return '<text x="'+x+'" y="'+y+'" class="'+style+'" font-size="'+size+'">'+esc(text)+'</text>'
}
function focusWords(r,k,inbound){
 const side=inbound?r.b:r.a
 const co=side.find(x=>!linked(k,[x]))
 let qualifier=co?'+ '+name(co):''
 if(k==='oh'&&side.some(x=>alc.includes(x)))qualifier=name(side.find(x=>alc.includes(x)))
 if(alc.includes(k)&&side.includes('oh')&&!qualifier)qualifier='Alcohol 共用'
 let title=r.title||r.type
 if(r.id==='crack'){
  title=r.type
  qualifier=inbound?'Longer-chain alkane':'Shorter alkene + alkane'
 }
 if(r.id==='hot')qualifier='按 C=C 两端判断'
 if(r.id==='est')title=r.type
 if(title.length>25)title=r.type
 // These cues are indexes only. Complete wording stays in the detail pane.
 if(!qualifier){
  if(r.carbon.startsWith('+'))qualifier=r.carbon
  else qualifier=({opal:'[O]',pac:'2[O]',sok:'[O]',aac:'[O]',rac:'4[H]',rap:'2[H]',rks:'2[H]',sub:'NaOH(aq) / KOH(aq)',elim:'NaOH / KOH · ethanol',metal:'Na / Mg',neutral:'NaOH(aq)',carb:'Na₂CO₃(aq) / NaHCO₃'})[r.id]||''
 }
 if(r.rev)title='⇌ '+title
 return [title,qualifier]
}
// Keep whole co-reactant/product sets together, with one arrow per record.
function groupBracket(x,y,h,d){
 return '<path class="group-bracket" d="M'+(x+6*d)+' '+(y-h/2)+' h'+(-6*d)+' v'+h+' h'+(6*d)+'"/>'
}
function focusLink(g,r,x1,x2,y,role,words){
 const text=words[0],small=words[1]
 const style='flow-label '+role,w=x2-x1,x=(x1+x2)/2
 const fit=(s,base)=>Math.min(base,(w-9)/Math.max(1,[...s].reduce((n,c)=>n+(/[\u3400-\u9fff]/.test(c)?1.06:/[WM]/.test(c)?.92:/[A-Z0-9]/.test(c)?.68:/[li .]/.test(c)?.32:.54),0)))
 const markup='<g class="row-hit" data-edge="'+r.id+'"><rect x="'+x1+'" y="'+(y-36)+'" width="'+w+'" height="72" fill="transparent"/>'+
  svgLabel(x,y-7,text,style,fit(text,19))+(small?svgLabel(x,y+28,small,'qualifier',fit(small,17)):'')+'</g>'
 g.link({id:r.id,route:[[x1,y+5],[x2,y+5]],txt:''},role)
 g.cards.push(markup)
}
function compoundView(g,k,rows){
 const banks=[rows.filter(r=>linked(k,r.b)),rows.filter(r=>linked(k,r.a))]
 const cH=state.display?120:76,gap=16,space=220,x=W+space
 const bankRows=banks.map((group,j)=>group.map(r=>{
  const keys=r.id==='hot'&&j?['cut']:j?r.b:r.a
  return {r,keys,height:cH*keys.length+(keys.length-1)*32}
 }))
 const heights=bankRows.map(set=>set.reduce((n,d)=>n+d.height+gap,0)-gap)
 const midH=Math.max(166,...heights)
 g.cards.push(card(k,[0,0],'chosen hub',{h:midH,hub:true}))
 for(let j=0;j<2;j++){
  if(!bankRows[j].length)continue
  const sign=j?1:-1,role=j?'out':'in'
  const X=sign*x
  let top=-heights[j]/2
  const heading=(j?'反应':'制备')+'  ·  '+banks[j].length
  g.cards.push(svgLabel(sign*(x+HW+HW)/2,top-19,heading,'bank-title '+role,21))
  for(let {r,keys,height} of bankRows[j]){
   const y=top+height/2
   keys.forEach((v,i)=>{
    let cy=top+cH/2+i*(cH+32)
    g.cards.push(card(v,[X,cy],'terminal',{h:cH,complete:v==='gas'&&r.id==='oburn'}))
    if(i)g.cards.push(svgLabel(X,cy-cH/2-8,'+','sum',25))
   })
   const words=focusWords(r,k,!j)
   if(keys.length>1)g.cards.push(groupBracket(sign*(x-HW-14),y,height-24,sign))
   const pad=keys.length>1?22:8
   focusLink(g,r,j?HW+8:-x+HW+pad,j?x-HW-pad:-HW-8,y,role,words)
   top+=height+gap
  }
 }
 g.draw()
}
// A reaction is read as a single step. Plus signs and alternatives belong
// to the same record. Displayed formulas remain representative structures.
function reactionView(g,r){
 const h=state.display?160:103,x=275
 let start=r.a,end=r.id==='hot'?[...r.b,'carbon']:r.b
 function stack(ids,side){
  let gap=44,span=ids.length*h+gap*(ids.length-1)
  const head=(side<0?'Starting material':'Product')+(ids.length>1?'s':'')
  g.cards.push(svgLabel(x*side,-span/2-20,head,'bank-title '+(side<0?'in':'out'),20))
  if(ids.length>1)g.cards.push(groupBracket(side*(x-HW-18),0,span-30,side))
  for(let [i,k] of ids.entries()){
   const y=(i-(ids.length-1)/2)*(h+gap)
   if(i)g.cards.push(svgLabel(x*side,y-h/2-14,r.id==='hot'?'或':'+','sum',r.id==='hot'?19:27))
   if(k==='carbon'){
    g.cards.push('<g class="carbon-end" data-edge="hot"><rect class="box" rx="16" x="'+(x-HW)+'" y="'+(y-h/2)+'" width="'+W+'" height="'+h+'"/>'+svgLabel(x,y+8,'CO₂ + H₂O','end-text',23)+'</g>')
   }else{
    let alias=r.id==='crack'?(side<0?'Longer-chain alkane':'Shorter '+name(k).toLowerCase()):''
    g.cards.push(card(k,[x*side,y],'terminal',{h,alias,complete:k==='gas'&&r.id==='oburn'}))
   }
  }
 }
 stack(start,-1);stack(end,1)
 const desc=r.id==='hot'?'按 C=C 两端分别判断':r.rev?'⇌  可逆':r.carbon.startsWith('+')?r.carbon:''
 focusLink(g,r,-x+HW+(start.length>1?28:10),x-HW-(end.length>1?28:10),0,'selected',[r.title&&r.title.length<26&&r.id!=='est'?r.title:r.type,desc])
 g.draw()
}

// Read concrete routes from the checked step list, including the two
// independent aliquots in T21. No inference from mere graph reachability.
function pathView(g,route){
 const cx=302,ww=306,h=96,dist=139,splitGap=44
 function specific(id,x,y){
  const [k,form]=C[id],n=N[k]
  const sz=Math.min(23.5,(ww-20)/Math.max(1,form.length*.65))
  return '<g transform="translate('+x+' '+y+')" class="node step-card '+n.family+'" data-node="'+k+'" data-compound="'+id+'" tabindex="0" role="button" aria-label="'+esc(n.name+' · '+form)+'"><rect class="box" x="'+-ww/2+'" y="'+-h/2+'" width="'+ww+'" height="'+h+'" rx="16"/>'+svgLabel(0,-10,n.name,'node-name',21)+svgLabel(0,24,form,'step-formula',sz)+'</g>'
 }
 for(let [i,step] of route.entries()){
  let [a,b,id,m,qual]=step
  const r=R[id],y=i*dist,split=route.split&&i===2
  const count=route.split?['A','B','A + B'][i]:'0'+(i+1)
  const align=split?y+(h+splitGap)/2:y
  g.cards.push(specific(a,-cx,y))
  if(split){
   g.cards.push(groupBracket(-cx+ww/2+15,align,h*2+splitGap-23,-1))
   g.cards.push(svgLabel(-cx,y+h/2+splitGap/2+8,'+','sum',26))
   g.cards.push(specific(route[1][1],-cx,y+h+splitGap))
  }
  g.cards.push(specific(b,cx,align))
  g.cards.push('<g class="step-number"><circle cx="-508" cy="'+align+'" r="30"/>'+svgLabel(-508,align+6,count,'',19)+'</g>')
  const heading=(r.rev?'⇌  ':'')+(r.title&&r.title.length<26&&id!=='est'?r.title:r.type)
  const sub=split?r.carbon:(qual&&qual.length<25?qual:r.carbon)
  focusLink(g,r,-cx+ww/2+(split?24:10),cx-ww/2-10,align,'selected',[heading,sub])
 }
 g.draw()
}

function graph(){
 tall=orient()
 const useTests=state.mode==='tests',qz=state.mode==='quiz',usePaths=state.mode==='paths'
 const active=useTests?testMatch():matches(),nav=state.node,focus=state.edge
 const walk=usePaths?currentRoute():null
 let all=rx.filter(r=>!r.ext||state.ext),full=new Set(all.flatMap(pair))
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
 const drawing=graphic()
 const local=focusOn()
 layoutKey=[local||'map',local?focus||nav:'',state.display,state.ext,local&&state.query,local==='steps'?walk.map(s=>s.slice(0,4).join(',')).join('/'):null].join('-')
 if(local==='steps'){pathView(drawing,walk);return}
 if(local==='compound'){compoundView(drawing,nav,span);return}
 if(local==='reaction'){reactionView(drawing,R[focus]);return}
 const wires=board()
 for(let w of wires){
  const {id,a,b,aux}=w,family=id==='family'
  if(useTests)continue
  let hit=family?lit.has(b)&&lit.has(a):keyIds.has(id)
  if(!hit&&!(qz&&!family&&active.some(r=>r.id===id)))continue
  if(aux&&(!dim||(!walk&&!nav&&!focus)||qz))continue
  let role=hit&&dim&&!family?(nav&&!focus&&!walk?(linked(nav,R[id].a)?'out':'in'):'selected'):'idle'
  if(!tall&&['hx','elim','cyc','ring'].includes(id))w.f=.33
  if(tall&&id==='base')w.f=.38
  if(!tall&&id==='dispose')w.f=.47
  if(id==='neutral')w.f=.47
  if(tall&&['opal','rap','pac','rac','crack','hydrogen'].includes(id))w.f=.34
  if(tall&&id==='rad')w.f=.705
  if(tall&&id==='vdi'&&state.ext)w.f=.46
  w.showType=!qz&&!family&&!aux&&state.labels==='types'
  if(state.labels!=='tips')w.txt=''
  drawing.link(w,role,hit?'':' faded')
 }
 for(let k of visibleNodes){
  const selected=k===nav,light=lit.has(k)
  drawing.cards.push(card(k,coords[k],[dim&&!light?'muted':'',selected?'chosen':'',light&&dim?'bright':''].join(' ')))
 }
 if(!useTests&&(keyIds.has('hot')||qz&&active.some(r=>r.id==='hot')))drawing.cards.push(card('cut',coords.cut,dim&&!keyIds.has('hot')?'muted':''))
 drawing.draw()
 // Keep absolute node locations stable when a filter hides the outer
 // connections, and leave space for optional labels in both orientations.
 const envelope=wires.filter(w=>!R[w.id]?.ext||state.ext).flatMap(w=>w.route)
 const both=visibleNodes.flatMap(k=>[[coords[k][0]-HW,coords[k][1]-cardH()/2],[coords[k][0]+HW,coords[k][1]+cardH()/2]])
 const xs=envelope.map(p=>p[0]),ys=envelope.map(p=>p[1])
 const range=(list,axis,pad)=>{
  const x=both.map(p=>p[axis])
  const lo=Math.min(...x,Math.min(...list)-pad)
  return [lo,Math.max(...x,Math.max(...list)+pad)-lo]
 }
 const [x,width]=range(xs,0,22),[y,height]=range(ys,1,14)
 bounds={x,y,width,height}
}
// A reader may be comparing adjacent arrows at high magnification. Keep
// their place after inspecting a substance/step on the same size overview.
let overviewCamera=null
function overviewKey(){
 return state.mode==='map'&&!state.panel&&!filtered()?
  [view.clientWidth,view.clientHeight,state.ext,state.display].join('/'):''
}
function move(manual=false){
 if(manual&&overviewKey())overviewCamera={key:overviewKey(),cam:{...cam}}
 scene.setAttribute('transform','translate('+cam.x+' '+cam.y+') scale('+cam.k+')')
 document.getElementById('percent').textContent=Math.round(cam.k/fitScale*100)+'%'
}
function frame(){
 if(!bounds)return
 const {x,y,width,height}=bounds
 let w=view.clientWidth-(view.clientWidth<600?20:42),h=view.clientHeight-30
 fitScale=Math.max(.02,Math.min(focusOn()?1.28:3,w/width,h/height))
 cam.k=fitScale
 cam.x=view.clientWidth/2-(x+width/2)*cam.k
 cam.y=view.clientHeight/2-(y+height/2)*cam.k
 if(overviewCamera&&overviewKey()){
  if(overviewKey()===overviewCamera.key)cam={...overviewCamera.cam}
  else overviewCamera=null
 }
 move()
}
function zoom(m,x=view.clientWidth/2,y=view.clientHeight/2){
 let k=Math.max(fitScale*.55,Math.min(Math.max(4,fitScale*8),cam.k*m))
 cam.x=x-(x-cam.x)*k/cam.k;cam.y=y-(y-cam.y)*k/cam.k;cam.k=k;move(true)
}
let pointers=new Map(),origin=null,moved=false
const distance=ps=>Math.hypot(ps[0].x-ps[1].x,ps[0].y-ps[1].y)
function here(ev){let rect=svg.getBoundingClientRect();return {x:ev.clientX-rect.left,y:ev.clientY-rect.top}}
const centroid=ps=>ps.reduce((o,p)=>({x:o.x+p.x/ps.length,y:o.y+p.y/ps.length}),{x:0,y:0})
// Pointerup redraws the diagram and may open a sheet beneath the finger.
// Browsers can retarget their follow-up compatibility click to a newly
// exposed button. Only consume clicks whose pointer began on this SVG.
// A new pointerdown elsewhere or a keyboard click always works immediately.
let diagramPointer=false
document.addEventListener('pointerdown',e=>{diagramPointer=svg.contains(e.target)},true)
document.addEventListener('click',e=>{
 if(!diagramPointer||!e.detail)return
 diagramPointer=false
 e.preventDefault()
 e.stopImmediatePropagation()
},true)
svg.addEventListener('pointerdown',ev=>{
 if(ev.button!==0)return
 if(!pointers.size){origin={...here(ev),target:ev.target,kind:ev.pointerType};moved=false}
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
 else move(true)
})
// Use the closest visible stroke in screen space. A fixed hit path alone
// becomes too small when the whole iPad overview is scaled to fit.
function tapElement(p){
 if(p.target.closest('[data-node],.outcome,.edge-label,.row-hit,.carbon-end')||p.kind==='mouse')return p.target
 const radius=17
 const {left,top}=svg.getBoundingClientRect()
 const x=p.x+left,y=p.y+top
 let best=radius**2,choice=p.target
 for(let path of scene.querySelectorAll('.wire[data-edge] .line')){
  let box=path.getBoundingClientRect()
  if(x<box.left-radius||x>box.right+radius||y<box.top-radius||y>box.bottom+radius)continue
  const matrix=path.getScreenCTM(),n=path.getTotalLength()
  const count=Math.max(1,Math.min(800,Math.ceil(n*cam.k/4)))
  let prev=path.getPointAtLength(0).matrixTransform(matrix)
  for(let i=1;i<=count;i++){
   const q=path.getPointAtLength(n*i/count).matrixTransform(matrix)
   const dx=q.x-prev.x,dy=q.y-prev.y
   const t=Math.min(1,Math.max(0,((x-prev.x)*dx+(y-prev.y)*dy)/(dx*dx+dy*dy||1)))
   const d=(x-prev.x-t*dx)**2+(y-prev.y-t*dy)**2
   if(d<best){choice=path;best=d}
   prev=q
  }
 }
 return choice
}
function finish(ev){
 if(!pointers.has(ev.pointerId))return
 pointers.delete(ev.pointerId)
 if(!pointers.size){
  svg.classList.remove('dragging')
  if(!moved&&ev.type==='pointerup')pick(tapElement(origin))
  origin=null
 }
}
for(const name of ['pointerup','pointercancel','lostpointercapture'])svg.addEventListener(name,finish)
svg.addEventListener('wheel',ev=>{
 ev.preventDefault()
 const pt=here(ev)
 if(ev.ctrlKey||ev.metaKey||ev.deltaMode||Math.abs(ev.deltaY)>=48&&!ev.deltaX&&Number.isInteger(ev.deltaY))zoom(Math.exp(-Math.max(-2,Math.min(2,ev.deltaY*.006))),pt.x,pt.y)
 else{cam.x-=ev.deltaX;cam.y-=ev.deltaY;move(true)}
},{passive:false})
svg.addEventListener('keydown',e=>{if(['Enter',' '].includes(e.key)){e.preventDefault();pick(e.target)}})
function reframe(){if(visibleNodes.length){if(tall!==orient())graph();frame()}}
new ResizeObserver(reframe).observe(view);window.addEventListener('resize',reframe)
