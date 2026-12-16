// One simulation per object. The three layouts share rendered frames and input coordinates.
const variants=['Side arrows','Arrows below','Swipe'],letters=['A','B','C'],brd=$('#stage');
const presets=[[320,568],[360,800],[375,667],[390,844],[393,852],[412,915],[430,932]];
const modes=[0,1,2],options=[],items=[],safe=document.createElement('div');
safe.id='safe';document.body.append(safe);
let small=innerWidth<840||innerHeight<=540,view=small?0:3,lastView=0,idx=0,inGrid=false,gridMode=small?4:0,edge=false,bare=false,flipped=false,sz=small?-1:3,chosen=null,zoomFrom=null,drag=null,overlay=false,pendingFrame=0,started=false;
let activeGrid=4,choiceA=null,choiceG=null,toastID;
const clampv=(v,a,b)=>Math.max(a,Math.min(v,b));
const tag='turn-me-on:phone-choice:v1';
function toast(message,delay=2900){
 clearTimeout(toastID);
 const t=$('#toast');t.textContent=message;t.hidden=false;
 toastID=setTimeout(()=>t.hidden=true,delay)
}
function announce(message){$('#sr').textContent=message}
function reportFailure(name){toast('Could not open '+name+'. Please reopen the local file.')}
function number(v){return Math.round(v*10)/10}
function el(name,cls){const e=document.createElement(name);e.className=cls;return e}
function pressed(btn,on){btn.setAttribute('aria-pressed',String(on))}
function allowedWidth(){
 return innerWidth<840||innerHeight<=540
}
try{
 const r=JSON.parse(localStorage.getItem(tag));
 if(r&&modes.includes(r.layout)&&[2,4].includes(r.columns)){chosen=r;activeGrid=r.columns}
}catch{}
for(let k=0;k<3;k++){
 const parent=$('#panel').content.firstElementChild.cloneNode(true),find=q=>parent.querySelector(q);
 const p={k,parent,cap:find('.caption'),frame:find('.frame'),world:find('.world'),surf:find('.surface'),title:find('.title'),pace:find('.speed'),logo:find('.insignia'),prev:find('.left'),next:find('.right'),all:find('.all'),full:find('.full'),letter:find('.letter'),label:find('.optionName'),columns:0,visible:false};
 p.world.dataset.design=letters[k];p.surf.dataset.phone=k;p.surf.tabIndex=-1;
 p.parent.setAttribute('aria-label',letters[k]+' · '+variants[k]);
 p.prev.onclick=()=>nav(-1);p.next.onclick=()=>nav(1);
 p.all.onclick=()=>toGrid();
 p.logo.onclick=()=>{if(edge)toggleEdge(false)};
 p.full.onclick=()=>immersive(k);
 p.pace.onclick=()=>setSpeed(speed===1?.5:speed===.5?.25:1);
 p.cap.onclick=()=>{
  if(inGrid){setColumns(gridMode?0:p.columns)}
  else setLayout(view===3?k:3)
 };
 options.push(p);brd.append(parent)
}
function prepare(entry,i){
 const s={...models[entry.model],...entry};
 const bucket=document.createElement('div'),field=el('canvas','field'),art=document.createElement('canvas');
 field.width=art.width=field.height=art.height=1;bucket.append(field,art);
 const it={s,index:i,value:s.start||0,tile:bucket,art,views:[],width:0,painted:false,night:!!s.start,
  fallback(){},
  tint(dark){
   it.night=dark;
   if(!inGrid&&idx===i)for(const p of options)p.world.toggleAttribute('data-dark',dark)
  },
  describe(){
   for(const v of it.views){
    const checked=s.invert?!it.value:!!it.value;
    v.sw.setAttribute('role',inGrid?'button':'switch');
    if(inGrid)v.sw.removeAttribute('aria-checked');else v.sw.setAttribute('aria-checked',String(checked));
    v.sw.setAttribute('aria-label',inGrid?'Open '+s.name:s.name+' · '+s.label);
    v.sw.setAttribute('aria-description',inGrid?'Tap to open, drag to operate or press T to toggle.':'Tap or '+(it.value&&s.reverse?s.reverse:s.gesture)+'.');
    v.sw.tabIndex=v.live?0:-1;
   }
   if(i===idx||inGrid)lighting()
  },
  present(bg,src,fresh){
   for(const v of it.views){
    if(!v.live)continue;
    if(fresh||!v.sent){
     if(v.field.width!==bg.width){v.field.width=bg.width;v.field.height=bg.height}
     v.ctx.drawImage(bg,0,0);v.field.style.visibility='visible';v.sent=true;
    }
    if(v.art.width!==src.width){v.art.width=src.width;v.art.height=src.height}
    else v.ac.clearRect(0,0,v.art.width,v.art.height);
    v.ac.drawImage(src,0,0);v.art.style.transform=src.style.transform;
   }
  }
 };
 for(const p of options){
  let tile=el('div','tile'),stage=el('div','stage'),wall=el('canvas','field'),canvas=el('canvas','art'),sw=el('button','switch');
  wall.width=wall.height=canvas.width=canvas.height=1;
  wall.setAttribute('aria-hidden','true');canvas.setAttribute('aria-hidden','true');
  tile.dataset.item=i;tile.style.background='#'+(it.value?s.night:s.day);
  wall.style.visibility='hidden';if(s.model==='lamp')stage.classList.add('cord');
  const [x,y,w,h,r]=s.bounds;
  Object.assign(sw.style,{left:(x-w/2)/10+'%',top:(y-h/2)/6+'%',width:w/10+'%',height:h/6+'%',borderRadius:r/w*100+'% / '+r/h*100+'%'});
  sw.style.setProperty('--hand',s.cursor);
  sw.dataset.item=i;tile.append(wall,stage);stage.append(canvas,sw);tile.hidden=true;p.surf.append(tile);
  const vv={p,tile,stage,field:wall,art:canvas,sw,live:false,sent:false,ctx:wall.getContext('2d',{alpha:false}),ac:canvas.getContext('2d')};
  it.views.push(vv);
  let press=null;
  tile.addEventListener('pointerdown',e=>{
   if(!inGrid||e.target.closest('button')||e.button!==0)return;
   press={id:e.pointerId,x:e.clientX,y:e.clientY};
   try{tile.setPointerCapture(e.pointerId)}catch{}
  });
  tile.addEventListener('pointermove',e=>{
   if(press?.id===e.pointerId&&Math.hypot(press.x-e.clientX,press.y-e.clientY)>7)press=null
  });
  tile.addEventListener('pointerup',e=>{
   if(press?.id===e.pointerId&&inGrid&&Math.hypot(press.x-e.clientX,press.y-e.clientY)<8)openTile(i);
   press=null
  });
  tile.onpointercancel=tile.onlostpointercapture=()=>{press=null};
  sw.addEventListener('keydown',e=>{
   if(inGrid&&e.key.toLowerCase()==='t'){e.preventDefault();it.engine?.pressButton()}
  });
 }
 return it
}
catalog.forEach((s,i)=>items.push(prepare(s,i)));
const unlock=()=>{drag=null;for(const it of items)it.engine?.blur();options.forEach(p=>p.surf.classList.remove('paging'))};
function attach(it,needed){
 if(needed){
  if(!it.engine)it.engine=boot(it);
  it.engine.show(true);it.engine.size()
 }else if(it.engine)it.engine.show(false)
}
function lighting(){
 if(!items[idx])return;
 const v=inGrid?(items.every(x=>x.value===1)?1:items.every(x=>!x.value)?0:-1):items[idx].value;
 for(const b of $$('[data-light]'))pressed(b,v===Number(b.dataset.light));
}
function setSpeed(v){
 speed=v;
 for(const p of options){
  p.pace.textContent=v+'×';p.pace.classList.toggle('wide',v===.25);
  p.pace.setAttribute('aria-label','Motion speed '+v+'×. Change speed')
 }
 announce('Motion speed '+v+'×')
}
function fillControls(){
 $('#object').innerHTML=catalog.map((s,i)=>'<option value="'+i+'">'+s.name+'</option>').join('');
 for(const list of [$('#size'),$('#smallSize')]){
  list.innerHTML='<option value="-1">This screen</option>'+presets.map(([w,h],n)=>'<option value="'+n+'">'+w+' × '+h+'</option>').join('');
  list.onchange=()=>{sz=Number(list.value);flipped=false;arrange()}
 }
}
function controls(){
 document.body.classList.toggle('compact',small);
 document.body.classList.toggle('edge',edge);
 $('#chooser').hidden=inGrid;$('#resume').hidden=!inGrid;
 $('#layouts').hidden=inGrid;$('#grids').hidden=!inGrid;
 $('#object').value=idx;$('#chosenName').textContent=catalog[idx].name;
 $('#gallery').setAttribute('aria-label',inGrid?'Return to toggle':'Compare grids');
 $('#gallery').title=inGrid?'Return to toggle':'Compare grids';
 $('#gallery use').setAttribute('href',inGrid?'#arrow':'#gridicon');
 $('#gallery').classList.toggle('prev',inGrid);
 $('#savedShort').textContent=chosen?letters[chosen.layout]+' · '+chosen.columns+' columns':'';
 $('#choose').innerHTML=(chosen?(small?letters[chosen.layout]+' · '+chosen.columns+' col':'Your choice'):'Choose<span>&nbsp;layout</span>')+'<svg><use href="'+(chosen?'#check':'#arrow')+'"/></svg>';
 $('#choose').setAttribute('aria-label',chosen?'Review saved choice':'Choose a mobile layout');
 for(const b of $$('[data-layout]'))pressed(b,Number(b.dataset.layout)===view);
 for(const b of $$('[data-grid]'))pressed(b,Number(b.dataset.grid)===gridMode);
 $('#size').value=$('#smallSize').value=sz;
 const s=items[idx],text=s.value&&s.s.reverse?s.s.reverse:s.s.gesture;
 $('#which').textContent=inGrid?'Grid comparison.':view===3?'Try any phone.':letters[view]+' · '+variants[view]+'.';
 $('#suggest').textContent=inGrid?(small?'Tap to open. Drag to flip.':'Tap a tile to open it. Drag a mechanism to operate it in place.'):
  small?['A · Side arrows','B · Arrows below','C · Swipe empty space'][view]:
  view===3?'Tap or drag a toggle. Swipe empty space to browse.':
  ['Side arrows share the width with the object.','The arrows sit below the object, closer to your thumb.','Swipe the background to browse. Drag the object to operate it.'][view];
 $('#dim').textContent=$('#dim2').textContent=sz===-1?'This screen':presets[sz][flipped?1:0]+' × '+presets[sz][flipped?0:1];
 for(const b of [$('#turn'),$('#turn2')])pressed(b,flipped);
 lighting()
}
function layoutBox(p,W,H,insets){
 const horiz=W>H,mini=W<358,unit=p.k,wide=unit===1;
 let [safeTop,safeRight,safeBottom,safeLeft]=insets;
 const pad=horiz?Math.max(26,Math.max(safeLeft,safeRight)+10):clampv(.055*W,16,27);
 const top=Math.max(safeTop+24,horiz?Math.min(35,H*.106):Math.min(52,Math.max(36,H*.061)));
 const bottom=Math.max(safeBottom+23,horiz?Math.min(34,H*.105):Math.min(56,Math.max(38,H*.063)));
 let cy=Math.round((H+safeTop-safeBottom)*.5);
 let button=unit===0?(mini?44:46):horiz?44:W<350?46:50;
 const edgeGap=horiz?pad:mini?6:10;
 const defTitle=horiz?clampv(H*.073,20,28):clampv(W*.074,24,32);
 let nameSize=defTitle;
 if(horiz&&W<585&&wide)nameSize=20;
 let terse=unit===2||W-2*pad<270;
 if(terse&&unit!==2&&W>=311&&!horiz)terse=false;
 const style=p.world.style;
 for(const [key,val] of Object.entries({gutter:pad,tt:top,bb:bottom,side:edgeGap,title:nameSize,disc:button,size:clampv(W*.34,124,150)}))style.setProperty('--'+key,val+'px');
 p.world.classList.toggle('terse',terse);p.world.classList.toggle('small',mini||horiz);
 p.world.classList.toggle('horiz',horiz);
 p.world.classList.toggle('grid',inGrid);p.world.classList.toggle('bare',bare);
 p.logo.tabIndex=edge?0:-1;
 p.prev.setAttribute('aria-label','Previous toggle, '+catalog[(idx+5)%6].name);
 p.next.setAttribute('aria-label','Next toggle, '+catalog[(idx+1)%6].name);
 p.title.dataset.idx=idx;p.title.textContent=catalog[idx].name;
 p.surf.classList.toggle('showGrid',inGrid);
 p.surf.setAttribute('aria-label',inGrid?p.columns+' columns of toggles':catalog[idx].name);
 p.world.setAttribute('aria-label',inGrid?p.columns+' columns':letters[unit]+' · '+variants[unit]);
 if(inGrid){
  const n=p.columns,cell=W/n;
  const rows=Math.ceil(items.length/n);
  let tall=n===2?Math.max(H/rows,cell*.89):Math.max(Math.min(H/rows,cell*1.7),cell*.88);
  style.setProperty('--cols',n);style.setProperty('--row',tall+'px');
  p.cell=cell;p.row=tall;
 }else{
  p.surf.scrollTop=0;
  p.world.toggleAttribute('data-dark',items[idx].night);
 }
 for(const it of items){
  const v=it.views[unit],s=it.s;
  v.live=inGrid||it.index===idx;v.tile.hidden=!v.live;
  if(!v.live)continue;
  const [x,y,w,h]=s.bounds;
  let span,cent=cy;
  if(inGrid){
   const fit={valley:.87,lamp:.74,flap:.88,jelly:.69,lens:.73,fan:.84}[s.model];
   span=Math.min(p.cell*fit*1000/w,p.row*.81*1000/(h+24));
   cent=p.row/2-(y-300)*span/1000;
  }else{
   let avail=W;
   if(bare)avail=W*.96;
   else if(unit===0)avail=W-2*(edgeGap+button+7);
   else avail=W-(unit===1?2*pad:Math.max(20,W*.066));
   const shape={valley:1,lamp:.85,flap:1,jelly:.86,lens:.87,fan:.98}[s.model];
   let desired=avail*(unit===0?1:shape);
   if(horiz&&unit===0)desired=Math.min(desired,W*.67);
   let reserve=bare?10:Math.max(top+28,bottom+29);
   const limitY=(bare?H*.95:2*Math.min(cy-reserve,H-cy-reserve));
   const vgap=wide&&!bare&&!horiz?button+Math.max(22,H*.052):0;
   const vertical=Math.max(60,limitY-2*vgap);
   span=Math.min(desired*1000/w,vertical*1000/(h+(s.model==='lamp'?42:24)));
   if(horiz&&s.model==='lamp')span=Math.min(span,H*1.18);
   if(bare)span=Math.min((W-24)*1000/w,H*.93*1000/(h+27));
   cent=cy-(y-300)*span/1000;
   const below=cy+span*(h/2)/1000;
   const arrowY=!wide?cy:horiz?H-bottom:Math.min(H-bottom-28-button/2,Math.max(cy+.214*H,below+button/2+Math.max(22,H*.046)));
   style.setProperty('--yy',number(arrowY)+'px');
  }
  v.stage.style.width=number(span)+'px';v.stage.style.top=number(cent)+'px';
  v.span=span;
 }
}
function arrange(){
 if(!started)return;
 if(drag)drag=null;
 const was=small;
 small=allowedWidth();
 if(was!==small&&!edge){sz=small?-1:3;flipped=false;view=small?lastView:3;gridMode=small?activeGrid:0}
 if((small||edge)&&view===3)view=lastView;
 if((small||edge)&&!gridMode)gridMode=activeGrid;
 controls();
 const wideCompare=(!inGrid&&view===3)||(inGrid&&!gridMode);
 let vis=inGrid?(gridMode?[0]:[0,1]):view===3?modes:[view];
 const box=brd.getBoundingClientRect(),css=getComputedStyle(brd);
 const limW=box.width-parseFloat(css.paddingLeft)-parseFloat(css.paddingRight),limH=box.height-parseFloat(css.paddingTop)-parseFloat(css.paddingBottom);
 let measure=sz===-1?([Math.min(460,Math.round(innerWidth)),Math.min(960,Math.round(innerHeight))]):presets[sz].slice();
 if(sz===-1&&innerWidth>innerHeight&&small)measure=[innerWidth,innerHeight];
 if(flipped)measure.reverse();
 if(edge)measure=[box.width,box.height];
 let [W,H]=measure;
 let horizontal=W>H;
 document.body.classList.toggle('roll',horizontal);
 brd.classList.toggle('multi',wideCompare);
 const gap=parseFloat(getComputedStyle(brd).gap)||0,rim=edge?0:small?3:5;
 const stack=wideCompare&&horizontal,qty=vis.length;
 let reserveCaption=small||edge?0:35+parseFloat(getComputedStyle(options[0].parent).gap);
 let maxWidth=stack?limW-230:(limW-(qty-1)*gap)/qty;
 let maxHeight=stack?(limH-(qty-1)*gap)/qty:limH-reserveCaption;
 let scale=edge?1:Math.min((maxWidth-rim*2-1)/W,(maxHeight-rim*2-1)/H,small?1.34:1.32);
 let safeStyle=getComputedStyle(safe),insets=edge?[safeStyle.paddingTop,safeStyle.paddingRight,safeStyle.paddingBottom,safeStyle.paddingLeft].map(x=>parseFloat(x)||0):[0,0,0,0];
 for(const p of options){
  p.visible=vis.includes(p.k);p.parent.hidden=!p.visible;
  if(!p.visible){for(const it of items)it.views[p.k].live=false;continue}
  p.columns=inGrid?gridMode||[2,4][p.k]:0;
  p.scale=scale;p.W=W;p.H=H;
  p.frame.style.cssText='width:'+(W*scale+2*rim)+'px;height:'+(H*scale+2*rim)+'px;--rim:'+rim+'px;--radius:'+(edge?0:Math.min(47,Math.max(14,Math.min(W,H)*.099*scale))+rim)+'px';
  Object.assign(p.world.style,{width:W+'px',height:H+'px',transform:'scale('+scale+')'});
  p.letter.textContent=inGrid?String(p.columns):letters[p.k];
  p.label.textContent=inGrid?'columns':variants[p.k];
  p.cap.title=wideCompare?'Focus this layout':'Return to comparison';
  p.cap.setAttribute('aria-label',p.cap.title+' · '+(inGrid?p.columns+' columns':variants[p.k]));
  p.cap.classList.toggle('chosen',!!chosen&&(inGrid?chosen.columns===p.columns:chosen.layout===p.k));
  layoutBox(p,W,H,insets)
 }
 for(const t of items){
  const vv=t.views.filter(v=>v.live);
  t.width=vv.length?Math.ceil(Math.max(...vv.map(v=>v.span*Math.max(1,v.p.scale)))):0;
  t.describe();attach(t,!!vv.length);
 }
}
function chooseFocus(){
 if(inGrid)return;
 const v=items[idx].views.find(v=>v.live);
 v?.sw.focus({preventScroll:true})
}
function setLayout(n){
 if(bare||edge)return;
 unlock();
 if(n<3)lastView=n;
 view=small&&n===3?lastView:n;arrange()
}
function setColumns(n){
 if(edge)return;
 unlock();
 if(n)activeGrid=n;
 gridMode=n;arrange()
}
function slide(delta){
 if(motion.matches)return;
 for(const p of options)if(p.visible){
  const el=items[idx].views[p.k].stage;
  el.getAnimations().forEach(a=>a.cancel());
  el.animate([{translate:delta*90+'px 0',opacity:.22},{translate:'0 0',opacity:1}],{duration:270,easing:'cubic-bezier(.18,.78,.2,1)'});
  p.title.animate([{opacity:0},{opacity:1}],{duration:195});
 }
}
function go(n,direction){
 if(inGrid){openTile(n);return}
 const wasSwitch=document.activeElement?.classList.contains('switch');
 if(n===idx)return;
 unlock();idx=n;arrange();
 slide(direction||1);
 if(wasSwitch)chooseFocus();
 announce(items[idx].s.name)
}
function nav(delta){if(!inGrid)go((idx+delta+items.length)%items.length,delta)}
function markHistory(){
 if(overlay)return;
 try{history.pushState({review:true},'',location.href);overlay=true}catch{}
}
function releaseHistory(){
 if(!inGrid&&!bare&&!edge&&overlay){overlay=false;try{history.back()}catch{}}
}
function toGrid(){
 if(bare||inGrid)return;
 unlock();inGrid=true;gridMode=small||edge?activeGrid:0;
 markHistory();arrange();
 for(const p of options)if(p.visible){
  const target=items[idx].views[p.k].tile;
  p.surf.scrollTop=Math.max(0,target.offsetTop+(target.offsetHeight-p.surf.clientHeight)*.5);
 }
 announce('All toggles. Tap a tile to open or drag to operate.')
}
function openTile(n){
 if(!inGrid)return;
 const loc=options.map(p=>p.visible?items[n].views[p.k].tile.getBoundingClientRect():null);
 const keyboard=document.activeElement?.classList.contains('switch');
 unlock();inGrid=false;idx=n;arrange();
 if(!motion.matches)for(const p of options)if(p.visible){
  let box=loc[p.k]||loc.find(x=>x),stage=items[n].views[p.k].stage;
  const r=p.frame.getBoundingClientRect();
  let x=clampv(box.x+box.width/2-r.x-r.width/2,-r.width/2,r.width/2);
  let y=clampv(box.y+box.height/2-r.y-r.height/2,-r.height/2,r.height/2);
  let f=Math.min(.7,box.width/r.width);
  stage.animate([{translate:x/p.scale+'px '+y/p.scale+'px',scale:String(f),opacity:.5},{translate:'0px 0px',scale:'1',opacity:1}],{duration:300,easing:'cubic-bezier(.21,.77,.21,1)'})
 }
 if(keyboard)chooseFocus();
 releaseHistory();announce(items[n].s.name)
}
function toggleEdge(enable){
 if(enable===edge)return;
 unlock();
 if(enable){
  zoomFrom={view,gridMode};edge=true;
  if(view===3)view=lastView;
  if(!gridMode)gridMode=activeGrid;
  markHistory();
  toast(inGrid?'Tap a tile, then the logo to return.':'Tap the logo to return to the comparison.',2400)
 }else{
  edge=false;bare=false;$('#toast').hidden=true;
  if(zoomFrom){view=zoomFrom.view;gridMode=zoomFrom.gridMode}
  releaseHistory()
 }
 arrange()
}
function immersive(k){
 if(bare){leaveBare();return}
 unlock();
 if(!edge){view=small?k:view;lastView=k}
 bare=true;markHistory();arrange();toast('Tap empty space or press Esc to show controls.',2050)
}
function leaveBare(){
 if(!bare)return;
 bare=false;$('#toast').hidden=true;arrange();releaseHistory()
}
function returnOne(){
 if(bare){leaveBare();return}
 if(inGrid){openTile(idx);return}
 if(edge){toggleEdge(false);return}
 if(!small&&view!==3)setLayout(3)
}
window.addEventListener('popstate',()=>{
 if(!overlay)return;
 overlay=false;returnOne();if(edge||bare||inGrid)markHistory()
});
for(const p of options){
 const surf=p.surf;
 surf.addEventListener('pointerdown',e=>{
  if(inGrid||e.target.closest('button')||e.button!==0||drag||!e.isPrimary||items[idx].engine?.dragging())return;
  drag={id:e.pointerId,start:e.clientX,y:e.clientY,t:e.timeStamp,p};
  try{surf.setPointerCapture(e.pointerId)}catch{}
 });
 surf.addEventListener('pointermove',e=>{
  if(drag?.id===e.pointerId&&Math.abs(e.clientX-drag.start)>8)surf.classList.add('paging')
 });
 surf.addEventListener('pointerup',e=>{
  const m=drag;
  if(!m||m.id!==e.pointerId)return;
  drag=null;surf.classList.remove('paging');
  const dx=e.clientX-m.start,dy=e.clientY-m.y;
  if(Math.abs(dx)>Math.max(26,44*m.p.scale)&&Math.abs(dx)>Math.abs(dy)*1.45&&e.timeStamp-m.t<1100)nav(dx<0?1:-1);
  else if(bare&&Math.hypot(dx,dy)<10)leaveBare()
 });
 surf.onlostpointercapture=surf.onpointercancel=e=>{if(drag?.id===e.pointerId){drag=null;surf.classList.remove('paging')}};
}
$$('[data-layout]').forEach(b=>b.onclick=()=>setLayout(+b.dataset.layout));
$$('[data-grid]').forEach(b=>b.onclick=()=>setColumns(+b.dataset.grid));
$$('[data-light]').forEach(b=>b.onclick=()=>{
 for(const it of inGrid?items:[items[idx]])it.engine?.request(+b.dataset.light)
});
$('#object').onchange=e=>go(+e.target.value,+e.target.value<idx?-1:1);
$('#gallery').onclick=()=>inGrid?openTile(idx):toGrid();$('#resume').onclick=()=>openTile(idx);
$('#back').onclick=()=>nav(-1);$('#forth').onclick=()=>nav(1);
$('#turn').onclick=$('#turn2').onclick=()=>{unlock();flipped=!flipped;arrange()};
$('#actual').onclick=()=>toggleEdge(true);
$('#help').onclick=()=>{unlock();$('#info').showModal()};
const decision=$('#decision');
function miniDiagram(k){
 const x=k===0?10:k===1?6:4,w=38-x*2;
 let arrow=k===0?'<path d="M3 26h5m-3-2-2 2 2 2m30-2h-5m3-2 2 2-2 2"/>':k===1?'<circle cx="14" cy="37" r="3.6"/><circle cx="24" cy="37" r="3.6"/>':'<path d="M10 38H28m-3-3 3 3-3 3" stroke-dasharray="2 2"/>';
 return '<svg viewBox="0 0 38 53" aria-hidden="true"><rect x="1" y="1" width="36" height="51" rx="6"/><path d="M6 7h6m16 0h4M6 46h6m17 0h3"/><rect x="'+x+'" y="21" height="10" width="'+w+'" rx="5" fill="currentColor" fill-opacity=".09"/><circle cx="'+(x+5.5)+'" cy="26" r="2.8" fill="currentColor"/>'+arrow+'</svg>'
}
function choice(k,v,text,active,icon){
 return '<label class="choice"><input type="radio" name="'+k+'" value="'+v+'" '+(active?'checked':'')+'>'+icon+text+'</label>'
}
function draft(){
 $('#result').hidden=true;$('#copy').hidden=true;$('#pickIt').hidden=false;
 $('#pickIt').disabled=choiceA==null||choiceG==null;
}
function buildChoices(){
 $('#choices').innerHTML=modes.map(k=>choice('pick',k,letters[k]+' · '+['Sides','Below','Swipe'][k],k===choiceA,miniDiagram(k))).join('');
 $('#cols').innerHTML=[2,4].map(n=>choice('width',n,n+' columns',choiceG===n,'')).join('');
 draft()
}
$('#choose').onclick=()=>{
 unlock();choiceA=chosen?.layout??(view<3?view:null);
 choiceG=chosen?.columns??(inGrid&&gridMode?gridMode:null);
 buildChoices();decision.showModal()
};
decision.onchange=e=>{
 if(e.target.name==='pick')choiceA=+e.target.value;
 if(e.target.name==='width')choiceG=+e.target.value;
 draft()
};
$('#clear').onclick=()=>{
 chosen=null;choiceA=choiceG=null;
 try{localStorage.removeItem(tag)}catch{}
 buildChoices();arrange()
};
$('#pickIt').onclick=()=>{
 if(choiceA===null||choiceG===null)return;
 chosen={layout:choiceA,columns:choiceG};activeGrid=choiceG;lastView=choiceA;
 let local=false;
 try{localStorage.setItem(tag,JSON.stringify(chosen));local=true}catch{}
 if(view!==3)view=choiceA;
 if(gridMode)gridMode=choiceG;
 arrange();
 $('#result').hidden=false;$('#copy').hidden=false;$('#pickIt').hidden=true;
 $('#result textarea').value='Mobile layout '+letters[choiceA]+' ('+variants[choiceA].toLowerCase()+'), with '+choiceG+' columns for All toggles. Keep desktop unchanged.';
 $('#resultMsg').textContent=(local?'Saved in this browser.':'Saved for this session.')+' Copy your choice to share it in chat.'
};
$('#copy').onclick=async()=>{
 const area=$('#result textarea');
 try{await navigator.clipboard.writeText(area.value);$('#resultMsg').textContent='Copied. Paste the choice into chat when ready.'}
 catch{area.focus();area.select();area.setSelectionRange(0,area.value.length);let copied=false;try{copied=document.execCommand('copy')}catch{}$('#resultMsg').textContent=copied?'Copied. Paste the choice into chat when ready.':'Select and copy the text above.'}
};
for(const d of $$('dialog'))d.addEventListener('click',e=>{
 if(e.target!==d)return;const r=d.getBoundingClientRect();
 if(e.clientX<r.left||e.clientX>r.right||e.clientY<r.top||e.clientY>r.bottom)d.close()
});
document.addEventListener('keydown',e=>{
 if(e.ctrlKey||e.altKey||e.metaKey||$('dialog[open]')||e.target.matches('select,textarea,input'))return;
 const k=e.key.toLowerCase();
 if(k==='escape'){if(items.some(it=>it.engine?.dragging())){unlock();return}returnOne();return}
 if(items.some(it=>it.engine?.dragging()))return;
 if(['a','b','c'].includes(k)&&!inGrid&&!edge&&!bare){setLayout(letters.indexOf(k.toUpperCase()));return}
 if(k==='g'&&!bare){inGrid?openTile(idx):toGrid();return}
 if(k==='f'&&!inGrid){immersive(view<3?view:lastView);return}
 if(inGrid)return;
 if(k==='arrowright'||k==='arrowleft'){e.preventDefault();nav(k==='arrowleft'?-1:1)}
 if(e.repeat&&(k===' '||k==='enter')){e.preventDefault();return}
 if(k===' '&&!e.target.closest('button')){e.preventDefault();items[idx].engine.pressButton()}
});
function onResize(){
 if(pendingFrame)return;
 pendingFrame=requestAnimationFrame(()=>{pendingFrame=0;unlock();arrange()})
}
window.addEventListener('resize',onResize);
window.visualViewport?.addEventListener('resize',onResize);
window.addEventListener('blur',unlock);
document.addEventListener('visibilitychange',()=>{unlock();if(!document.hidden){schedule();onResize()}});
motion.addEventListener('change',onResize);
fillControls();setSpeed(1);
started=true;arrange();
document.fonts.ready.then(onResize);
// A browser may suppress the first compatibility click immediately after a fast fling.
// Commit a short touch on a preview control on release and ignore the extra click.
const touches=new Map();
let guard=null;
document.addEventListener('pointerdown',e=>{
 if(e.pointerType!=='touch'||!e.isPrimary)return;
 const b=e.target.closest('#work button:not(.switch)');
 if(b)touches.set(e.pointerId,{b,x:e.clientX,y:e.clientY});
},true);
document.addEventListener('pointercancel',e=>touches.delete(e.pointerId),true);
document.addEventListener('pointerup',e=>{
 const contact=touches.get(e.pointerId);touches.delete(e.pointerId);
 if(!contact||Math.hypot(contact.x-e.clientX,contact.y-e.clientY)>9)return;
 const b=contact.b;
 if(b!==document.elementFromPoint(e.clientX,e.clientY)?.closest('button')||b.disabled)return;
 guard={time:performance.now(),x:e.clientX,y:e.clientY};
 b.click();
},true);
document.addEventListener('click',e=>{
 if(!guard||!e.isTrusted||!e.detail||performance.now()-guard.time>460)return;
 if(Math.hypot(guard.x-e.clientX,guard.y-e.clientY)<4){
  guard=null;e.stopImmediatePropagation();e.preventDefault()
 }
},true);
