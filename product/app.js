// The renderer, gesture solvers, lighting, scheduler and image cache precede this file.
const lookup=new Map(), poses=new Map();
const coarse=matchMedia('(pointer:coarse)');
const safe=document.documentElement;
const live=$('#announce');
const poseKey='tmo-review-v1:'+location.pathname;
try{
  for(const [key,value] of JSON.parse(sessionStorage.getItem(poseKey)||'[]')){
    if(value===0||value===1)poses.set(key,value);
  }
}catch{}
function rememberPose(item){
  poses.set(item.s.slug,item.value);
  try{sessionStorage.setItem(poseKey,JSON.stringify([...poses]))}catch{}
}
function setInk(dark){
  solo.toggleAttribute('data-dark',dark);
  if(selected)$('meta[name="theme-color"]').content='#'+(dark?selected.s.night:selected.s.day);
}
const pathFor=it=>it?'#/toggle/'+it.s.slug:'#/all';
const clampTo=(v,a,b)=>Math.max(a,Math.min(b,v));
const held=()=>[...active].some(it=>it.engine?.dragging());
let phone=false,W=0,H=0,columns=4,row=0,edge=0,reserve=0,cy=0,scrollY0=0;
let lastHero=null,anchor=null,swipe=null,frameHandle=0,transition=null;
const taps=new Map();

function register(entry,index){
  const s={...models[entry.model],...entry};
  if(!s.bounds||!s.assets.every(k=>Object.hasOwn(files,k))||!s.face||!s.span||
     !/^[a-z0-9-]+$/.test(s.slug)||lookup.has(s.slug))throw Error('Invalid toggle '+s.slug);
  const slot=document.createElement('div');
  slot.className='slot';slot.setAttribute('role','listitem');
  gallery.append(slot);
  const it={s,index,slot,value:poses.get(s.slug)??s.start??0,engine:null,ready:false,painted:false,
    mount(){
      if(this.tile)return;
      const tile=$('#item').content.firstElementChild.cloneNode(true);
      const stage=tile.querySelector('.stage'),art=tile.querySelector('.art');
      const sw=tile.querySelector('.switch'),link=tile.querySelector('.open');
      tile.dataset.slug=s.slug;
      const [x,y,w,h,r]=s.bounds;
      Object.assign(sw.style,{left:(x-w/2)/10+'%',top:(y-h/2)/6+'%',width:w/10+'%',height:h/6+'%',
        borderRadius:r/w*100+'% / '+r/h*100+'%'});
      sw.style.setProperty('--cursor',s.cursor);
      sw.setAttribute('aria-label',s.name+', '+s.label);
      link.href=pathFor(this);link.setAttribute('aria-label','Open '+s.name);
      link.draggable=false;
      link.onclick=e=>{e.preventDefault();if(e.detail===0)openTile(it)};
      if(s.model==='lamp')stage.classList.add('cord');
      if(s.grip){
        const [a,b,g,j]=s.grip;
        this.grip=document.createElement('span');this.grip.className='grip';
        this.grip.setAttribute('aria-hidden','true');
        Object.assign(this.grip.style,{left:((a-x)/w+.5)*100+'%',top:((b-y)/h+.5)*100+'%',
          width:g/w*100+'%',height:j/h*100+'%',borderRadius:s.model==='lens'?'50%':'20%'});
        sw.append(this.grip);
      }
      Object.assign(this,{tile,stage,sw,link,art});
      controllers.set(tile,this);
      this.fallback();this.describe();slot.append(tile);residents.add(this);
    },
    describe(){
      const on=!!this.value;
      this.sw.setAttribute('aria-checked',String(s.invert?!on:on));
      const verb=on&&s.reverse?s.reverse:s.gesture;
      this.sw.setAttribute('aria-description',this===selected?'Tap or '+verb:
        'Tap to open. To change in place, '+verb+' or press Space.');
      if(s.model==='jelly')this.grip.style.top=((315-169*this.value-s.bounds[1])/s.bounds[3]+.5)*100+'%';
    },
    fallback(){
      this.tile.style.setProperty('--paint','#'+(this.value?s.night:s.day));
      this.tile.toggleAttribute('data-dark',!!this.value);
    },
    layout(){
      const big=this===selected;
      const [,y,w,h]=s.bounds;
      let span,center;
      if(big){
        if(clean){
          span=Math.min((W-24)*1000/w,H*.93*1000/(h+27),phone?Infinity:W*1.12);
        }else if(phone){
          span=Math.min((W-Math.max(20,W*.066))*s.phone*1000/w,
            Math.max(60,2*Math.min(cy-reserve,H-cy-reserve))*1000/(h+(s.model==='lamp'?42:24)));
          if(W>H&&s.model==='lamp')span=Math.min(span,H*1.18);
        }else{
          // The locked board was captured on a 1440 x 900 stage.
          span=Math.min(s.span*W/1440,(W-2*edge)*1000/w,
            Math.max(60,H-2*reserve)*1000/(h+(s.model==='lamp'?42:24)));
        }
        center=cy-(phone?y-300:0)*span/1000;
      }else{
        span=Math.min(W/columns*s.cell*1000/w,row*.81*1000/(h+24));
        center=row*.5-(y-300)*span/1000;
      }
      this.stage.style.width=span+'px';this.stage.style.top=center+'px';
      this.span=span;
      this.engine?.size();
    },
    update(visible=true){
      this.mount();
      const parent=this===selected?soloStage:slot;
      if(this.tile.parentElement!==parent)parent.append(this.tile);
      this.describe();this.layout();
      if(!this.engine)this.engine=boot(this);
      this.engine.show(visible);
    },
    release(){
      if(!this.tile)return;
      this.engine?.dispose();this.engine=null;
      controllers.delete(this.tile);this.tile.remove();residents.delete(this);
      this.tile=this.stage=this.art=this.link=this.sw=this.grip=null;
      this.ready=this.painted=false;
    }
  };
  lookup.set(s.slug,it);
  return it;
}
const items=catalog.map(register);
const adjacent=(it,d)=>items[(it.index+d+items.length)%items.length];
function metrics(){
  W=safe.clientWidth;H=safe.clientHeight;
  phone=(coarse.matches||navigator.maxTouchPoints>0)&&Math.min(W,H)<=600;
  const land=W>H,css=getComputedStyle(safe);
  const inset=n=>parseFloat(css.getPropertyValue('--s'+n))||0;
  const [t,b,l,r]=['t','b','l','r'].map(inset);
  cy=(H+t-b)*.5;
  const pad=land?Math.max(26,Math.max(l,r)+10):clampTo(W*.055,16,27);
  const top=Math.max(t+24,land?Math.min(35,H*.106):clampTo(H*.061,36,52));
  const bottom=Math.max(b+23,land?Math.min(34,H*.105):clampTo(H*.063,38,56));
  const title=land?clampTo(H*.073,20,28):clampTo(W*.074,24,32);
  solo.classList.toggle('phone',phone);
  for(const [k,v] of Object.entries({pad,top,bottom,title,brand:Math.min(clampTo(W*.34,124,150),Math.max(70,W-2*pad-148))})){
    if(phone)solo.style.setProperty('--'+k,v+'px');else solo.style.removeProperty('--'+k);
  }
  reserve=phone?Math.max(top+28,bottom+29):Math.max(54,H*.07+31,t+50,b+50);
  edge=Math.max(18,W*.033,l,r)+clampTo(W*.0425,44,94)+12;
  columns=phone&&!land?2:4;
  const rows=Math.ceil(items.length/columns);
  row=Math.max(H/Math.min(rows,columns===2?3:2),Math.min(H/2,W/columns*.89));
  gallery.style.setProperty('--cols',columns);
  gallery.style.setProperty('--row',row+'px');
}
function gridWindow(relayout=false){
  if(selected)return;
  const y=collection.scrollTop;
  const start=Math.floor(y/row)*columns, stop=Math.ceil((y+H)/row)*columns;
  const first=Math.max(0,start-columns), end=Math.min(items.length,stop+columns);
  // Acquire the incoming window before dropping shared image references.
  for(let n=first;n<end;n++){
    const it=items[n],visible=n>=start&&n<stop||!!it.engine?.dragging();
    if(relayout||!it.engine)it.update(visible);
    else it.engine.show(visible);
  }
  for(const it of [...residents]){
    if(it.index>=first&&it.index<end||it.engine?.dragging())continue;
    if(!it.tile.contains(document.activeElement))it.release();
    else it.engine.show(false);
  }
}
collection.onscroll=()=>{
  if(selected)return;
  scrollY0=collection.scrollTop;
  if(!frameHandle)frameHandle=requestAnimationFrame(()=>{frameHandle=0;gridWindow()});
};
function ensureRow(it){
  if(!it)return;
  const y=Math.floor(it.index/columns)*row;
  if(y<collection.scrollTop)collection.scrollTop=y;
  else if(y+row>collection.scrollTop+H)collection.scrollTop=Math.max(0,y+row-H);
}
function focus(el){el?.focus({preventScroll:true})}
function setSpeed(v){
  speed=v;$('#pace').textContent=v+'×';
  $('#pace').setAttribute('aria-label','Change motion speed, currently '+v+'×');
}
function resetInput(){
  swipe=null;taps.clear();
  for(const it of active)it.engine?.blur();
}
function stopTransition(){
  if(!transition)return;
  const pending=transition;transition=null;
  pending.forEach(a=>a.cancel());
  collection.inert=false;
  collection.hidden=!!selected;
  if(selected)for(const it of [...residents])if(it!==selected)it.release();
}
function animateTile(it,rect,from,to,entering){
  // Move the real stage. The room expands independently from the artwork.
  if(motion.matches||!rect.width||!from.width||!to.width)return;
  const dx=from.left+from.width/2-to.left-to.width/2;
  const dy=from.top+from.height/2-to.top-to.height/2;
  const start='translate(-50%,-50%) translate('+dx+'px,'+dy+'px) scale('+from.width/to.width+')';
  const end='translate(-50%,-50%)';
  const config={duration:360,easing:'cubic-bezier(.2,.78,.2,1)'};
  const faces=[it.stage.animate([{transform:start},{transform:end}],config)];
  if(entering){
    const mask='inset('+[rect.top,W-rect.right,H-rect.bottom,rect.left].map(v=>v+'px').join(' ')+')';
    faces.push(it.tile.animate([{clipPath:mask},{clipPath:'inset(0px 0px 0px 0px)'}],config));
    collection.inert=true;
  }else{
    // Reverse the crop with the real tile in its slot above its neighbours.
    const full='inset('+[-rect.top,rect.right-W,rect.bottom-H,-rect.left].map(v=>v+'px').join(' ')+')';
    faces.push(it.tile.animate([{clipPath:full},{clipPath:'inset(0px 0px 0px 0px)'}],config));
    faces.push(it.slot.animate([{zIndex:1},{zIndex:1}],config));
    faces.push(it.tile.animate([{overflow:'visible',contain:'layout'},{overflow:'visible',contain:'layout'}],config));
    faces.push(it.tile.querySelector('.field').animate([{transform:'scale('+W/rect.width+','+H/rect.height+') translate('+
       (W/2-rect.x-rect.width/2)/W*100+'%,'+(H/2-rect.y-rect.height/2)/H*100+'%)'},{transform:'none'}],config));
  }
  transition=faces;
  faces[0].onfinish=()=>{if(transition===faces)stopTransition()};
}
function show(next,direction=0,initial=false){
  if(!initial&&next===selected)return;
  stopTransition();resetInput();
  const old=selected,keep=document.activeElement;
  const target=next||old;
  const source=target?.stage?.getBoundingClientRect();
  const rect=next?.slot.getBoundingClientRect();
  if(old&&!next&&clean)leaveFullscreen();
  if(!old&&!initial){scrollY0=collection.scrollTop;anchor=next}
  selected=next;
  if(next){
    solo.hidden=false;
    if(initial||old||motion.matches)collection.hidden=true;
    lastHero=next;
    if(old)old.release();
    setInk(next.tile?next.tile.hasAttribute('data-dark'):!!next.value);
    $('#name').textContent=next.s.name;$('#name').dataset.face=next.s.face;
    document.title=next.s.name+' · Turn Me On';
    for(const [el,d] of [[$('#prev'),-1],[$('#next'),1]]){
      const other=adjacent(next,d);
      el.href=pathFor(other);el.hidden=items.length<2;
      el.setAttribute('aria-label',(d===1?'Next':'Previous')+' toggle, '+other.s.name);
    }
    next.update();
    if(!old&&!initial&&!motion.matches&&source?.width){
      animateTile(next,rect,source,next.stage.getBoundingClientRect(),true);
    }else if(old&&!motion.matches){
      const shift=(direction||1)*Math.min(W*.065,76);
      next.stage.animate([{translate:shift+'px',opacity:.2},{translate:'0px',opacity:1}],
        {duration:300,easing:'cubic-bezier(.2,.78,.2,1)'});
    }
    if(!transition){
      collection.hidden=true;
      for(const it of [...residents])if(it!==next)it.release();
    }
    if(!initial&&keep!==$('#prev')&&keep!==$('#next'))focus(next.sw);
  }else{
    document.title='All toggles · Turn Me On';
    collection.hidden=false;solo.hidden=true;
    collection.scrollTop=scrollY0;
    const back=anchor||old||items[0];
    ensureRow(back);
    gridWindow(true);
    if(old?.tile&&source?.width&&!motion.matches){
      const dest=old.slot.getBoundingClientRect();
      if(dest.bottom>0&&dest.y<H)animateTile(old,dest,source,old.stage.getBoundingClientRect(),false);
    }
    if(!initial)focus(back.link);
    if(initial)lastHero=items[0];
    anchor=null;
    $('meta[name="theme-color"]').content='#f4f1e9';
  }
}
function resolve(){
  if(location.hash==='#/all')return null;
  const found=lookup.get(location.hash.match(/^#\/toggle\/([a-z0-9-]+)$/)?.[1]);
  if(!found&&location.hash){
    try{history.replaceState(null,'',pathFor(items[0]))}catch{}
  }
  return found||items[0];
}
function navigate(it,direction=0){
  if(it===selected||held())return;
  try{history.pushState({from:selected?.s.slug||'all'},'',pathFor(it))}
  catch{location.hash=pathFor(it)}
  show(it,direction);
}
function openTile(it){if(!selected&&!held())navigate(it)}
function browse(d){if(selected&&!held())navigate(adjacent(selected,d),d)}
function showCollection(){if(selected)navigate(null)}
function closeCollection(){
  if(lookup.has(history.state?.from)&&history.length>1)history.back();
  else navigate(lastHero||items[0]);
}
for(const evt of ['popstate','hashchange'])window.addEventListener(evt,()=>show(resolve()));
for(const [id,d] of [['#all',0],['#prev',-1],['#next',1]]){
  $(id).onclick=e=>{
    if(e.metaKey||e.ctrlKey||e.altKey||e.shiftKey)return;
    e.preventDefault();if(d)browse(d);else showCollection();
  };
}
$('#pace').onclick=()=>{setSpeed(speed===1?.5:speed===.5?.25:1);live.textContent='Speed '+speed+'×'};

function immersive(value){
  clean=!!value&&!!selected;
  solo.classList.toggle('clean',clean);
  if(selected){
    selected.layout();
    if(clean)focus(selected.sw);
  }
}
const nativeElement=()=>document.fullscreenElement||document.webkitFullscreenElement;
let requesting=false;
async function enterFullscreen(){
  if(!selected||requesting||clean||held())return;
  stopTransition();requesting=true;
  const enter=safe.requestFullscreen||safe.webkitRequestFullscreen;
  immersive(true);
  try{
    if(enter)await enter.call(safe);
    if(!clean&&nativeElement())leaveFullscreen();
  }catch{/* Embedded viewers and some phones only support the immersive view. */}
  finally{requesting=false}
}
function leaveFullscreen(){
  immersive(false);
  const exit=document.exitFullscreen||document.webkitExitFullscreen;
  if(nativeElement()&&exit)try{Promise.resolve(exit.call(document)).catch(()=>{})}catch{}
}
$('#full').onclick=enterFullscreen;
for(const evt of ['fullscreenchange','webkitfullscreenchange']){
  document.addEventListener(evt,()=>{
    if(!nativeElement())immersive(false);
    else if(!clean||!selected)leaveFullscreen();
  });
}

// Each grid press belongs either to an individual controller or to the room behind it.
gallery.addEventListener('pointerdown',e=>{
  if(selected||e.button!==0||e.target.closest('.switch'))return;
  const it=controllers.get(e.target.closest('.tile'));
  if(!it)return;
  taps.set(e.pointerId,{it,x:e.clientX,y:e.clientY,scroll:collection.scrollTop});
  try{it.tile.setPointerCapture(e.pointerId)}catch{}
});
gallery.addEventListener('pointermove',e=>{
  const press=taps.get(e.pointerId);
  if(press&&Math.hypot(e.clientX-press.x,e.clientY-press.y)>7)taps.delete(e.pointerId);
});
gallery.addEventListener('pointerup',e=>{
  const t=taps.get(e.pointerId);taps.delete(e.pointerId);
  if(t&&Math.hypot(e.clientX-t.x,e.clientY-t.y)<8&&Math.abs(collection.scrollTop-t.scroll)<4)openTile(t.it);
});
for(const type of ['pointercancel','lostpointercapture']){
  gallery.addEventListener(type,e=>taps.delete(e.pointerId));
  soloStage.addEventListener(type,e=>{if(swipe?.id===e.pointerId)swipe=null});
}
soloStage.addEventListener('pointerdown',e=>{
  if(!e.isPrimary||e.button!==0||held()||e.target.closest('.switch')){swipe=null;return}
  swipe={x:e.clientX,y:e.clientY,id:e.pointerId,t:e.timeStamp};
  try{soloStage.setPointerCapture(e.pointerId)}catch{}
});
soloStage.addEventListener('pointerup',e=>{
  if(!swipe||swipe.id!==e.pointerId)return;
  const s=swipe;swipe=null;
  const dx=e.clientX-s.x,dy=e.clientY-s.y;
  if(Math.abs(dx)>clampTo(W*.115,36,70)&&Math.abs(dx)>Math.abs(dy)*1.4&&e.timeStamp-s.t<850)browse(dx<0?1:-1);
  else if(clean&&Math.hypot(dx,dy)<8)leaveFullscreen();
});
document.addEventListener('pointerdown',()=>{if(transition)stopTransition()},true);

document.addEventListener('keydown',e=>{
  if(e.altKey||e.ctrlKey||e.metaKey||e.defaultPrevented)return;
  const key=e.key.toLowerCase();
  const item=controllers.get(e.target.closest?.('.tile'));
  if(key==='escape'){
    e.preventDefault();
    if(held())resetInput();
    else if(clean)leaveFullscreen();
    else if(!selected)closeCollection();
    return;
  }
  if(e.repeat&&[' ','enter','f','g','t'].includes(key)){e.preventDefault();return}
  if(held())return;
  if(key==='g'){
    e.preventDefault();if(selected)showCollection();else closeCollection();return;
  }
  if(!selected){
    if(!item)return;
    if(key==='enter'){e.preventDefault();openTile(item)}
    if(key===' '||key==='t'){e.preventDefault();item.engine?.pressButton()}
    if(['arrowright','arrowleft','arrowdown','arrowup'].includes(key)){
      e.preventDefault();
      const d={arrowright:1,arrowleft:-1,arrowdown:columns,arrowup:-columns}[key];
      const dest=items[clampTo(item.index+d,0,items.length-1)];
      ensureRow(dest);gridWindow();focus(dest.link);
    }
    return;
  }
  if(key==='arrowright'||key==='arrowleft'){e.preventDefault();browse(key==='arrowright'?1:-1)}
  else if(key==='f'){e.preventDefault();if(clean)leaveFullscreen();else enterFullscreen()}
  else if(key===' '||(key==='enter'&&e.target===document.body)){
    if(e.target.closest('#full,#pace'))return;
    e.preventDefault();selected.engine?.pressButton();
  }
});
function resize(){
  stopTransition();resetInput();
  const was=!selected&&Math.floor(collection.scrollTop/row)*columns;
  metrics();
  if(selected)selected.layout();
  else{
    collection.scrollTop=Math.floor(was/columns)*row;
    gridWindow(true);
  }
}
window.addEventListener('blur',resetInput);
document.addEventListener('visibilitychange',()=>{resetInput();if(!document.hidden)schedule()});
motion.addEventListener('change',()=>{resize();for(const it of active)it.engine?.wake()});
coarse.addEventListener('change',resize);
window.addEventListener('resize',resize);
if('scrollRestoration' in history)history.scrollRestoration='manual';
metrics();setSpeed(1);show(resolve(),0,true);
