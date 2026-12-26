// Run inside the actual standalone atlas. Never included in the student file.
// Use screen geometry for clipping and logical SVG units for clearances.
()=>{
 const err=[],root=scene.getScreenCTM(),inv=root.inverse(),viewport=svg.getBoundingClientRect()
 const close=(p,v)=>Math.hypot(Math.max(0,v.x-p.x,p.x-v.r),Math.max(0,v.y-p.y,p.y-v.b))
 const contains=(v,w,pad)=>w.left>=v.left-pad&&w.right<=v.right+pad&&w.top>=v.top-pad&&w.bottom<=v.bottom+pad
 const area=(a,b,c)=>(b.x-a.x)*(c.y-a.y)-(b.y-a.y)*(c.x-a.x)
 const intersects=(a,b,c,d)=>{
  const overlap=(a,b,c,d)=>Math.max(Math.min(a,b),Math.min(c,d))<=Math.min(Math.max(a,b),Math.max(c,d))
  return overlap(a.x,b.x,c.x,d.x)&&overlap(a.y,b.y,c.y,d.y)&&area(a,b,c)*area(a,b,d)<=0&&area(c,d,a)*area(c,d,b)<=0
 }
 function box(e){
  const v=e.getBoundingClientRect()
  const {x,y}=new DOMPoint(v.left,v.top).matrixTransform(inv)
  const {x:r,y:b}=new DOMPoint(v.right,v.bottom).matrixTransform(inv)
  return {x,y,r,b}
 }
 function separated(v,w,gap){return v.r+gap<w.x||w.r+gap<v.x||v.b+gap<w.y||w.b+gap<v.y}
 // Check the actual text on every visible arrow before any selection.
 if(state.mode==='map'&&!focusOn()){
  const labels=[...scene.querySelectorAll('.edge-label')]
  const wires=[...scene.querySelectorAll('.wire[data-edge]:not(.aux)')]
  if(state.labels==='none'&&labels.length)err.push('unexpected arrow label')
  if(state.labels==='types'){
   if(labels.length!==wires.length)err.push('missing or duplicate type labels')
   for(const w of wires){
    const id=w.dataset.edge,r=R[id]
    const lbl=labels.find(el=>el.dataset.edge===id)
    if(!lbl){err.push('missing type '+id);continue}
    const words=[...lbl.querySelectorAll('text')].map(el=>el.textContent).join(' ').toLowerCase()
    if(!words.includes(r.type.toLowerCase())||
       (r.type==='Hydrolysis'&&!words.includes(r.title.toLowerCase()))||
       (r.type==='Esterification'&&!words.includes('condensation'))||
       (r.title?.startsWith('Hydrolysis')&&!words.includes('hydrolysis')))
     err.push('wrong reaction type '+id+' '+words)
    // Require a visible section at both ends, especially the marker tip.
    const path=w.querySelector('.line'),labelBox=box(lbl.querySelector('rect'))
    if(close(path.getPointAtLength(0),labelBox)<6||
       close(path.getPointAtLength(path.getTotalLength()),labelBox)<12)
      err.push('arrow end hidden '+id)
   }
  }
 }
 const objects=[...scene.querySelectorAll('.box,.edge-label rect')].map(e=>{
  const group=e.parentElement,isLabel=group.classList.contains('edge-label')
  const id=group.dataset.edge||group.dataset.node||group.getAttribute('class')
  const screen=e.getBoundingClientRect()
  if(!contains(viewport,screen,.6))err.push('clipped box '+id)
  for(const text of group.querySelectorAll('text:not(.atom)')){
   if(!contains(screen,text.getBoundingClientRect(),.85))err.push('overflow in '+id+' '+text.textContent)
  }
  return {...box(e),id,isLabel}
 })
 for(const [i,v]of objects.entries())for(const u of objects.slice(i+1)){
  if(!separated(v,u,-.1))err.push('box collision '+v.id+' & '+u.id)
 }
 for(const e of scene.querySelectorAll('.flow-label,.qualifier,.bank-title,.step-number text,.sum')){
  const v=box(e)
  for(const u of objects)if(!separated(v,u,-.5))err.push('text collision '+e.textContent+' & '+u.id)
 }
 const links=[...scene.querySelectorAll('.wire .line')].map((el,i)=>{
  const n=el.getTotalLength(),m=Math.max(1,Math.ceil(n/5)),points=[]
  for(let j=0;j<=m;j++)points.push(el.getPointAtLength(n*j/m))
  return {...box(el),points,id:el.parentElement.dataset.edge||('family '+i)}
 })
 if(!contains(viewport,scene.getBoundingClientRect(),1.5))err.push('clipped diagram')
 for(let [i,l]of links.entries()){
  for(let m of links.slice(i+1)){
   if(separated(l,m,26))continue
   let best=Infinity,hit=false
   for(let u=0;u<l.points.length;u++){
    const p=l.points[u]
    if(close(p,m)>30)continue
    for(let v=0;v<m.points.length;v++){
     const q=m.points[v]
     const z=(p.x-q.x)**2+(p.y-q.y)**2
     if(z<best)best=z
     if(u&&v&&z<110&&intersects(p,l.points[u-1],q,m.points[v-1]))hit=true
    }
   }
   if(hit)err.push('crossing or overlapping lines '+l.id+' & '+m.id)
   else if(best<25**2)err.push('tight lines '+l.id+' & '+m.id+' '+Math.sqrt(best).toFixed(1))
  }
  for(let v of objects){
   if((v.isLabel&&v.id===l.id)||separated(l,v,6))continue
   if(l.points.some(p=>close(p,v)<5.8))err.push('wire near box '+l.id+' & '+v.id)
  }
 }
 for(let el of [document.querySelector('header'),$('filters'),document.body,$('context'),document.querySelector('.stage-top'),document.querySelector('.stage-bottom')]){
  if(el.scrollWidth>el.clientWidth+2)err.push('overflow '+(el.id||el.className)+' '+el.scrollWidth+' / '+el.clientWidth)
 }
 return err
}
