// Unit-test the published program using plain in-memory objects in Node.
// Does not start a browser or validate CSS, font metrics or touch delivery.
const fs = require("node:fs")
const vm = require("node:vm")
const assert = require("node:assert/strict")
// Run only on the trusted local site's generated HTML.
const html = fs.readFileSync(process.argv[2],"utf8")
const css = html.split('<style>')[1].split('</style>')[0]
assert(html.includes('viewport-fit=cover') && css.includes('100dvh'))
assert(!html.includes('data:image/webp;base64,'))
const program = html.split('<script>')[1].split('</script>')[0]
const blocks = {}
const cls={add(){},remove(){},toggle(){}}
function slot(id){
  return {id, classList:cls, parentElement:{classList:cls}, dataset:{}, value:'', style:{},
    hidden:false,innerHTML:'',clientWidth:1194,clientHeight:574,
    addEventListener(){}, setAttribute(k,v){this[k]=v}, removeAttribute(k){delete this[k]},
    querySelectorAll(){return []}, scrollTo(){}, getPointAtLength(){return {x:1,y:1}}, getTotalLength(){return 4},
    getBBox(){return {x:0,y:0,width:1000,height:500}}}
}
for (const m of html.matchAll(/\bid="([\w-]+)"/g)) blocks[m[1]]=slot(m[1])
const document={createElement(tag){
  assert.equal(tag,'canvas')
  return {getContext(){return {measureText(t){return {width:t.length*10}}}}}
},getElementById(id){assert(blocks[id],'Missing element '+id);return blocks[id]},
  querySelectorAll(){return []},addEventListener(){},createElementNS(){return slot('virtual')}}
const env=vm.createContext({document,assert,console,window:{addEventListener(){}},ResizeObserver:class {observe(){}},setTimeout(){},clearTimeout(){}})
const checks=String.raw`
for(const [width,height] of [[1194,574],[834,910],[1024,520],[768,752]]){
 view.clientWidth=width;view.clientHeight=height
 act('reset')
 assert.equal(tall,height>width*.97)
 assert.equal(visibleNodes.length,20);assert.equal(matches().length,38)
 assert.equal(state.labels,'types')
 assert.equal(scene.innerHTML.split('edge-label reaction-type ').length-1,38)
 act('ext')
 assert.equal(scene.innerHTML.split('edge-label reaction-type ').length-1,47)
 for(const r of rx){
  const html=scene.innerHTML.split('edge-label reaction-type ').slice(1).find(g=>g.split('>')[0].includes('data-edge="'+r.id+'"'))
  assert(html,r.id)
  const label=html.split('</g>')[0].split('<text ').slice(1).map(s=>s.split('>')[1].split('<')[0]).join(' ').toLowerCase()
  assert(label.includes(r.type.toLowerCase()),r.id)
  if(r.type==='Esterification')assert(label.includes('condensation'))
  if(r.type==='Hydrolysis')assert(label.includes(r.title.toLowerCase()))
 }
 assert.equal(visibleNodes.length,26);assert.equal(matches().length,47)
 act('labels:none');assert(!scene.innerHTML.includes('edge-label'))
 act('labels:tips');assert(scene.innerHTML.includes('growth')&&!scene.innerHTML.includes('reaction-type'))
 act('labels:types');act('displayed')
 const pattern=new RegExp('data-edge="([^"]+)"','g')
 assert.equal(new Set([...scene.innerHTML.matchAll(pattern)].map(x=>x[1])).size,47)
 assert(!/NaN|Infinity/.test(scene.innerHTML))
 const rects=visibleNodes.map(k=>coords[k])
 for(let i=0;i<rects.length;i++){
  const [x,y]=rects[i],h=cardH()/2
  assert(x-HW>=bounds.x-.1&&x+HW<=bounds.x+bounds.width+.1&&y-h>=bounds.y-.1&&y+h<=bounds.y+bounds.height+.1)
  for (const [p,q] of rects.slice(i+1))assert(Math.abs(p-x)>=W||Math.abs(q-y)>=h*2)
 }
 for(const k of Object.keys(N)){
  act('node:'+k)
  assert.equal(focusOn(),'compound')
  const panel=$('detail').innerHTML
  assert(panel.includes('How to prepare this compound')&&panel.includes('Reactions of this compound'))
  const wires=[...scene.innerHTML.matchAll(pattern)].map(x=>x[1])
  assert(matches().filter(r=>related(r,k)).every(r=>wires.includes(r.id)))
  act('locate');assert.equal(state.locate,true);act('close')
 }
 for(const r of rx){
  act('edge:'+r.id);assert.equal(focusOn(),'reaction')
  const info=$('detail').innerHTML
  assert(info.includes('Source'))
  for(const m of r.methods)for(const x of [m.reagent,m.conditions,m.solvent,m.cat,m.after])if(x)assert(info.includes(rich(x)),r.id+': '+x)
  act('close')
 }
 act('mode:tests')
 for(const t of D.tests){act('test:'+t.id);assert($('detail').innerHTML.includes('Positive observation'));act('back')}
 act('reset')
 for(const [q,id] of [['KCN','cyan'],['NaBH4','rap'],['hydroxyl','sok'],['C≡N','cyan']]){
  state.query=q;filterChange();assert(matches().some(r=>r.id===id))
 }
 act('reset');act('mode:paths')
 assert(routes.length>2);act('routeNext');assert.equal(state.route,1)
 state.from='al';state.to='es';state.route=0;paint(true)
 assert(currentRoute().split);assert(scene.innerHTML.includes("A + B"))
 act('reset');act('mode:quiz');assert(!scene.innerHTML.includes('edge-label'));assert(!$('detail').innerHTML.includes('class="method"'))
 act('show');assert($('detail').innerHTML.includes('class="method"'));act('knew');assert.equal(state.known,1)
 act('reset');act('book')
 for(const [k,v] of Object.entries(D.images)){
  act((k.includes('.')?'page:':'figure:')+k)
  assert($('modalbody').innerHTML.includes(v))
 }
 act('dismiss')
 console.log('OK',width,height,tall?'portrait':'landscape',rx.length,'reactions',rx.reduce((c,r)=>c+r.methods.length,0),'methods',D.tests.length,'tests',Object.keys(D.images).length,'references')
}
`
vm.runInContext(program+'\n'+checks,env,{timeout:20000,filename:'atlas.unit.js'})
