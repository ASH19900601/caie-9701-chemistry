"""Exercise the generated, self-contained atlas with Chromium or WebKit."""
from pathlib import Path
import argparse, os
from playwright.sync_api import sync_playwright

ROOT=Path(__file__).resolve().parents[2]
FILE=ROOT/'9701_Reaction_Map.html'

# Find an actual hit-tested, unobstructed point, including on curved paths.
point_js="""id=>{
 const node=document.querySelector('[data-node="'+id+'"]')
 if(node){let r=node.getBoundingClientRect();return [r.x+r.width/2,r.y+r.height/2]}
 const path=document.querySelector('.wire[data-edge="'+id+'"] .line')
 let label=document.querySelector('.edge-label[data-edge="'+id+'"]')
 if(!path)return null
 let ctm=path.getScreenCTM(),n=path.getTotalLength()
 let ps=Array.from({length:51},(_,i)=>path.getPointAtLength(n*(.1+.8*((25+i)%51)/50)).matrixTransform(ctm))
 if(label){let r=label.getBoundingClientRect();ps.unshift({x:r.x+r.width/2,y:r.y+r.height/2})}
 let max=0,best
 for(let p of ps){
   let score=0
   for(let[x,y]of [[0,0],[3,0],[-3,0],[0,3],[0,-3],[6,0],[-6,0],[0,6],[0,-6]]){
    if(document.elementFromPoint(p.x+x,p.y+y)?.closest('[data-edge]')?.dataset.edge===id)score++
    else if(!x&&!y)break
   }
   if(score>max){max=score;best=[p.x,p.y]}
   if(max===9)break
 }
 return best
}"""
layout_js="""()=>{
 const errors=[],vs=[...document.querySelectorAll('.node .box,.edge-label rect')],bounds=svg.getBoundingClientRect()
 for(let [i,el]of vs.entries()){
  let v=el.getBoundingClientRect(),name=el.parentElement.dataset.edge||el.parentElement.dataset.node
  if(v.left<bounds.left-.1||v.right>bounds.right+.1||v.top<bounds.top-.1||v.bottom>bounds.bottom+.1)errors.push('border '+name)
  for(let other of vs.slice(i+1)){
    let w=other.getBoundingClientRect()
    if(Math.min(w.right,v.right)-Math.max(w.x,v.x)>.5&&Math.min(w.bottom,v.bottom)-Math.max(w.y,v.y)>.5)errors.push('collision '+name+' '+(other.parentElement.dataset.edge||other.parentElement.dataset.node))
  }
 }
 let cards=[...document.querySelectorAll('.node .box')].map(el=>[el.getBoundingClientRect(),el.parentElement.dataset.node])
 for(let el of document.querySelectorAll('.wire .line')){
  let n=el.getTotalLength(),m=el.getScreenCTM()
  for(let i=0;i<=60;i++){
   const pt=el.getPointAtLength(n*i/60).matrixTransform(m)
   let hit=cards.find(([r])=>pt.x>r.left+1&&pt.x<r.right-1&&pt.y>r.top+1&&pt.y<r.bottom-1)
   if(hit){errors.push('through '+el.parentElement.dataset.edge+' '+hit[1]);break}
  }
 }
 for(let el of [document.querySelector('header'),$('filters'),document.body]){
  if(el.scrollWidth>el.clientWidth+2)errors.push('overflow '+el.id+' '+el.scrollWidth+' / '+el.clientWidth)
 }
 return errors
}"""
def launch(p,engine,size):
    opts={}
    if engine=='chromium' and os.environ.get('CHROMIUM'):
        opts['executable_path']=os.environ['CHROMIUM']
    b=getattr(p,engine).launch(**opts)
    tab=b.new_page(viewport={'width':size[0],'height':size[1]},has_touch=True,is_mobile=True,offline=engine!='webkit',device_scale_factor=1)
    tab.set_default_timeout(4500)
    errors=[]
    tab.on('pageerror',lambda ex:errors.append(str(ex)))
    tab.on('request',lambda req: errors.append(req.url[:160]) if req.url.startswith('http') else None)
    if engine=='webkit':
        tab.goto(FILE.as_uri())
        tab.context.set_offline(True)
    else:tab.set_content(FILE.read_text())
    return b,tab,errors

def check_layout(t):
    findings=[]
    for w,h in ((1440,900),(1366,1024),(1194,834),(1024,768),(834,1194),(768,1024),(390,844)):
        t.set_viewport_size(dict(width=w,height=h))
        t.wait_for_timeout(170)
        for expanded in (False,True):
            for extra in (False,True):
                t.evaluate('([d,e])=>{state=defaults();state.display=d;state.ext=e;paint(true)}',[expanded,extra])
                err=t.evaluate(layout_js)
                if err:findings.append([w,h,expanded,extra,err])
    print('28 viewport/formula/scope layouts:',findings or 'OK',flush=True)
    return findings

def interact(t,errors):
    e=t.evaluate
    def touch(sel):t.locator(sel).first.tap()
    def act(s):touch('[data-do="'+s+'"]')
    def pick(id):
        pt=e(point_js,id)
        assert pt,('No hit area',id)
        t.touchscreen.tap(*pt)
    def idle():
        t.wait_for_function('''()=>{const r=scene.getBoundingClientRect(), v=svg.getBoundingClientRect()
        return r.left>=v.left-2 && r.right<=v.right+2 && r.top>=v.top-2 && r.bottom<=v.bottom+2}''')
    act('ext')
    ids=e('visibleNodes.slice()')
    assert len(ids)==26
    for k in ids:
        pick(k)
        assert e("id=>state.node===id&&$('detail').innerText.includes('Reactions of this compound')&&$('detail').innerText.includes('How to prepare this compound')",k),k
        assert e("()=>[...document.querySelectorAll('.wire:not(.family):not(.faded)')].every(el=>related(R[el.dataset.edge],state.node))")
        idle()
    print('Tap and verify each of 26 nodes: OK',flush=True)
    e('cancel();paint(true)')
    ids=e('rx.map(r=>r.id)')
    assert len(ids)==47
    for k in ids:
        pick(k)
        assert e("state.edge")==k,(k,e('state.edge'))
        assert e("""k=>{let root=$('detail'),r=R[k]
         if(!r.methods.every(m=>[m.reagent,m.conditions,m.solvent,m.cat,m.after].every(v=>!v||root.textContent.includes(v))))return false
         return root.textContent.includes('Source')&&root.textContent.includes((r.mech||['vdi','bdi','diCN'].includes(r.id))?'Mechanism':'AS 考纲不要求掌握此 reaction mechanism')
        }""",k),k
        if e("!!R[state.edge].mech||['vdi','bdi','diCN'].includes(state.edge)"):
            touch('summary:has-text("Mechanism")')
            t.wait_for_function("()=>[...$('detail').querySelectorAll('details[open] img')].every(x=>x.naturalWidth)")
        assert not errors,errors
        idle()
    print('47 reactions, all methods, all mechanism sections: OK',flush=True)
    act('favorite');act('saveList')
    assert e("saved.includes('hacid')") and t.locator('#detail .entry').count()==1
    act('reset');act('mode:tests')
    assert e("document.querySelectorAll('.wire').length")==0
    for tid in e('D.tests.map(t=>t.id)'):
        act('test:'+tid)
        assert e("state.test")==tid and e("$('detail').innerText.includes('Positive observation')"),tid
        act('back')
    print('11 tests, separate from synthesis: OK',flush=True)
    for mode in ['tests','map']:
        act('mode:'+mode)
        if mode=='map':act('ext')
        for key in (['reagent'] if mode=='tests' else ['topic','type','reagent']):
            options=t.locator('#'+key+' option').evaluate_all('els=>els.slice(1).map(x=>x.value)')
            for value in options:
                t.select_option('#'+key,value)
                actual=e("state.mode==='tests'?testMatch().length:matches().length")
                assert actual,(mode,key,value)
            t.select_option('#'+key,'')
            print(mode,key,len(options),'options OK',flush=True)
    for text,expected in [('aldehyde','opal'),('hydroxyl','sok'),('KCN','cyan'),('Cl2','rad'),('AgNO3','silver'),('NaBH4','rap'),('2,4-DNPH','dnph'),('H2','hydrogen'),('C=O','aac'),('primary alcohol','sub'),('Tertiary alcohol','hal'),('nucleophilic addition','khcn'),('ethanol','elim'),('C≡N','cyan'),('LiAlH4','rac'),('potassium dichromate','sok')]:
        t.fill('#query',text)
        assert e("id=>[...matches(),...testMatch()].some(r=>r.id===id)",expected),text
    t.fill('#query','unmatched')
    assert e("matches().length===0")
    act('clear');act('reset');act('mode:paths')
    assert e("routes.length>2")
    act('routeNext');assert e("state.route===1")
    act('routePrev');assert e("state.route===0")
    t.select_option('#from','al');t.select_option('#to','es')
    assert e("!!currentRoute().split")
    t.select_option('#from','ene');t.select_option('#to','ac')
    t.locator('summary').first.tap()
    t.select_option('#start','ethene');t.select_option('#goal','pracid')
    assert e("routes.some(r=>r.map(s=>s[2]).join()==='hx,cyan,nac')")
    act('ext');t.select_option('#from','hn');t.select_option('#to','cy')
    assert e('routes.length===0')
    act('reset');act('mode:quiz')
    assert e("!$('detail').querySelector('.method')&&!document.querySelector('.edge-label')")
    act('show');assert e("!!$('detail').querySelector('.method')")
    act('knew');assert e('state.known===1&&state.qi===1&&!state.reveal')
    act('reset');act('displayed')
    assert e("document.querySelectorAll('.node .structure').length===20")
    act('book');act('page:17.3')
    t.wait_for_function('()=>document.getElementById("scan")?.naturalWidth>1000')
    act('paperLg');act('paperNext');act('dismiss')
    assert e("""async()=>{for(let v of Object.values(D.images)){let im=new Image();im.src=v;await im.decode();if(!im.naturalWidth)return false}return true}""")
    print('Search, routes, bookmarks, self-test, all 92 offline images: OK',flush=True)
    act('reset')
    k=e('cam.k')
    act('plus');assert e('cam.k')>k;act('fit')
    # Pointer drag and multi-touch pinch. Pinch is delivered as two pointer streams.
    t.mouse.move(110,250);t.mouse.down();t.mouse.move(240,330,steps=5);t.mouse.up()
    assert e('cam.x')>65
    e("""()=>{let dispatch=(name,id,x,y)=>svg.dispatchEvent(new PointerEvent('pointer'+name,{pointerId:id,clientX:x,clientY:y,pointerType:'touch',bubbles:true}))
      dispatch('down',501,100,330);dispatch('down',502,200,330);dispatch('move',502,290,330)
      dispatch('up',501,100,330);dispatch('up',502,290,330)}""")
    assert e('cam.k')>k*1.6
    act('reset');assert abs(e('cam.k')-k)<.02
    print('Zoom, drag, pinch simulation, reset: OK',flush=True)

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--engine',choices=['webkit','chromium'],default='webkit')
    parser.add_argument('--layout',action='store_true')
    parser.add_argument('--portrait',action='store_true')
    args=parser.parse_args()
    with sync_playwright() as p:
        b,t,errors=launch(p,args.engine,(834,1194) if args.portrait else (1194,834))
        print(args.engine,b.version,flush=True)
        if args.layout:assert not check_layout(t)
        else:interact(t,errors)
        b.close()
        assert not errors,errors
