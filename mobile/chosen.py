from pathlib import Path as P
import re,subprocess,hashlib
src=P('../Turn-Me-On-Mobile.html').read_text(encoding='utf-8')
assert hashlib.sha256(src.encode()).hexdigest()=='5d05d3f1148e0dd936b11d4d4d938a11f058131ab158ddfe1833feb89be6ee31'
def sub(x,y):
 global src
 assert src.count(x)==1,(x,src.count(x))
 src=src.replace(x,y)
def sect(begin,end,repl):
 global src
 i=src.index(begin);j=src.index(end,i)
 src=src[:i]+repl+src[j:]
sub('Turn Me On · Mobile layouts','Turn Me On · Swipe preview')
sub('<h1>Mobile layouts</h1>','<h1>Mobile preview</h1>')
sect('<nav id="layouts"', '<div class="tools">','<span class="selection">C &nbsp; / &nbsp; Swipe</span>\n')
sub('aria-label="How to compare" title="How to compare"','aria-label="Preview instructions" title="Preview instructions"')
sub('aria-label="Live phone layouts"','aria-label="Swipe layout preview"')
sect('<div class="end">','</footer>', '<div class="end" id="gridLabel"></div>\n')
sect('<h2>Try the layouts','<div id="toast"', '''<h2>Try the swipe layout</h2>
<p>Swipe the space above or below the object to browse. With a mouse, drag sideways on the background.</p>
<p>Tap the object to flip it, or drag its mechanism. Use the speed control to slow down the movement.</p>
<p><b>All toggles</b> shows two columns in portrait and four in landscape. Try the rotate button with the grid open.</p>
<p>Tap a tile to open it or drag its switch to operate it in place.</p>
<p>Tap the four corners to hide the interface. Tap the background to bring it back.</p>
<p class="muted">Arrow keys browse. Space flips the toggle. G opens the grid. Escape goes back.</p>
</dialog>
''')
sub('</style>', '''.caption{display:none!important}
.selection{font-size:16px;letter-spacing:-.015em}
.end{color:var(--quiet);font-size:15px}
#stage{padding-block:15px 0}
#strip{min-height:54px;padding-top:8px}
.world .insignia{pointer-events:none!important}
.world .all{font-size:clamp(14px,4.1cqw,16px)}
.world .top{column-gap:2px}
@media(max-width:900px){.end{font-size:14px}}
</style>''')
sect('let small=innerWidth','function toast(','''let view=2,idx=0,inGrid=false,edge=false,bare=false,flipped=false,sz=3,drag=null,overlay=false,pendingFrame=0,started=false,toastID;
const clampv=(v,a,b)=>Math.max(a,Math.min(v,b));
''')
sect("function allowedWidth()", "for(let k=0;k<3;k++)", """function direct(){return innerWidth<=600||(innerWidth<=960&&innerHeight<=540)||matchMedia('(pointer:coarse) and (max-width: 1024px)').matches}
""")
sect(' p.logo.onclick=', ' p.full.onclick=', ' ')
sect(' p.cap.onclick=', ' options.push(p);','')
sub("list.innerHTML='<option value=\"-1\">This screen</option>'+presets.map", 'list.innerHTML=presets.map')
sect('function controls(){','function layoutBox(','''function controls(){
 document.body.classList.toggle('edge',edge);
 $('#chooser').hidden=inGrid;$('#resume').hidden=!inGrid;
 $('#object').value=idx;$('#chosenName').textContent=catalog[idx].name;
 $('#gallery').setAttribute('aria-label',inGrid?'Return to toggle':'All toggles');
 $('#gallery').title=inGrid?'Return to toggle':'All toggles';
 $('#gallery use').setAttribute('href',inGrid?'#arrow':'#gridicon');
 $('#gallery').classList.toggle('prev',inGrid);
 $('#size').value=$('#smallSize').value=sz;
 $('#which').textContent='';
 $('#suggest').textContent=inGrid?'Tap a tile to open it. Drag its switch to operate it in place.':'Swipe or drag the background to browse. Tap or drag the object to switch.';
 $('#dim').textContent=$('#dim2').textContent=presets[sz][flipped?1:0]+' × '+presets[sz][flipped?0:1];
 pressed($('#turn'),flipped);
 lighting()
}
''')
sect(' let terse=unit===2', ' const style=p.world.style;', """ const terse=false;
""")
sub('size:clampv(W*.34,124,150)','size:Math.min(clampv(W*.34,124,150),Math.max(74,W-2*pad-148))')
sub('p.logo.tabIndex=edge?0:-1;', "p.logo.tabIndex=-1;p.logo.setAttribute('role','img');")
sect(' const was=small;', ' for(const t of items){', """ edge=direct();controls();
 const box=brd.getBoundingClientRect(),css=getComputedStyle(brd);
 const limW=box.width-parseFloat(css.paddingLeft)-parseFloat(css.paddingRight),limH=box.height-parseFloat(css.paddingTop)-parseFloat(css.paddingBottom);
 let [W,H]=edge?[box.width,box.height]:(flipped?presets[sz].slice().reverse():presets[sz]);
 const rim=edge?0:5,scale=edge?1:Math.min((limW-11)/W,(limH-11)/H,1.32);
 const ss=getComputedStyle(safe),insets=edge?[ss.paddingTop,ss.paddingRight,ss.paddingBottom,ss.paddingLeft].map(x=>parseFloat(x)||0):[0,0,0,0];
 for(const p of options){
  p.visible=p.k===2;p.parent.hidden=!p.visible;
  if(!p.visible){for(const it of items)it.views[0].live=false;continue}
  const cols=W>H?4:2;
  $('#gridLabel').textContent=cols===4?'Landscape · 4 columns':'Portrait · 2 columns';
  p.columns=inGrid?cols:0;p.scale=scale;p.W=W;p.H=H;
  p.frame.style.cssText='width:'+(W*scale+2*rim)+'px;height:'+(H*scale+2*rim)+'px;--rim:'+rim+'px;--radius:'+(edge?0:Math.min(47,Math.max(14,Math.min(W,H)*.099*scale))+rim)+'px';
  Object.assign(p.world.style,{width:W+'px',height:H+'px',transform:'scale('+scale+')'});
  p.parent.setAttribute('aria-label',inGrid?'All toggles':'Swipe layout');
  layoutBox(p,W,H,insets);
 }
""")
sub('let tall=n===2?Math.max(H/rows,cell*.89):Math.max(Math.min(H/rows,cell*1.7),cell*.88);', 'const tall=n===2?Math.max(H/rows,cell*.89):H/2;')
sect('function setLayout(n)', 'function slide(delta)', '')
sub('if(!inGrid&&!bare&&!edge&&overlay)','if(!inGrid&&!bare&&overlay)')
sub('unlock();inGrid=true;gridMode=small||edge?activeGrid:0;', 'unlock();inGrid=true;')
sect('function toggleEdge(enable)', 'function immersive(k)', '')
sub(' if(!edge){view=small?k:view;lastView=k}', '')
sub("bare=true;markHistory();arrange();toast('Tap empty space or press Esc to show controls.',2050)","bare=true;markHistory();arrange()")
sect(' if(edge){toggleEdge(false);return}', "window.addEventListener('popstate'", "}\n")
sub('if(edge||bare||inGrid)markHistory()', 'if(bare||inGrid)markHistory()')
sect("$$('[data-layout]')", "$$('[data-light]')",'')
sect("$('#actual').onclick", "$('#help').onclick",'')
sect('const decision=', "for(const d of $$('dialog'))",'')
sect(" if(['a','b','c'].includes(k)", " if(k==='g'",'')
sub('immersive(view<3?view:lastView)','immersive(2)')
sub("const variants=['Side arrows','Arrows below','Swipe']", "const variants=['','','Swipe']")
sub("for(let k=0;k<3;k++){", "for(let k=2;k<3;k++){")
sub("const v=it.views[unit],s=it.s;", "const v=it.views[0],s=it.s;")
src=src.replace('items[idx].views[p.k]', 'items[idx].views[0]').replace('items[n].views[p.k]', 'items[n].views[0]')
# Clear the comparison-only masks and directions. Preserve the original hero art and physics.
sub(" p.world.dataset.design=letters[k];", " p.world.dataset.design=letters[k];")
sub('const w=stage', 'const w=stage') if False else None
assert 'views[p.k]' not in src
sub('body.edge .world .insignia{pointer-events:auto}','body.edge .world .insignia{pointer-events:none}')
sub('  let box=loc[p.k]||loc.find(x=>x),stage=', '  let box=loc[0],stage=')
sub("zoomFrom".upper(),"") if False else None
s=src.split('<script>')[-1].split('</script>')[0]
subprocess.run(['node','--check'],input=s,text=True,check=True)
p=P('../Turn-Me-On-Mobile-C.html');p.write_text(src, encoding='utf-8', newline='\n')
print(p,p.stat().st_size)
