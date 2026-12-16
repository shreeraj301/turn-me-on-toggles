from pathlib import Path as P
from base64 import b64encode
import mimetypes,subprocess,hashlib,re
hand=P('../handoff/Turn-Me-On-Handoff')
ref=P('../studio/kinetic/Turn-Me-On-Kinetic-Serif')
baseline=(hand/'baseline/Turn-Me-On.html').read_text(encoding='utf-8')
e=baseline.split('<script>')[-1].split('</script>')[0].split('// Slugs are permanent.')[0]
def change(a,b):
 global e
 assert e.count(a)==1,(a,e.count(a))
 e=e.replace(a,b)
def between(f,l,s):
 global e
 x=e.index(f);y=e.index(l,x)
 e=e[:x]+s+e[y:]
between("const $=q=>", "const fonts=", """const $=q=>document.querySelector(q), $$=q=>Array.from(document.querySelectorAll(q)), motion=matchMedia('(prefers-reduced-motion: reduce)');
const images=new Map(),active=new Set(),queue=new Map();
let speed=1,scheduled=0,nextTimer=0;
""")
change('const {tile,stage,art,sw,s,grip}=item;', '''const {tile,art,s}=item;
 let sw=item.views[0].sw;
 let lastSent=-1;''')
change('if(disposed||!ready||!stage.offsetWidth)return;', 'if(disposed||!ready||!visible||!item.width)return;')
change("root.toggleAttribute('data-dark',v>.47);if(selected===item)solo.toggleAttribute('data-dark',v>.47)","item.tint(v>.47)")
change('paint();dirty=false;', '''paint();dirty=false;
 item.present(field,art,lastLevel!==lastSent);lastSent=lastLevel;''')
change("function point(e,r=stage.getBoundingClientRect())","function point(e,r=e.currentTarget.parentNode.getBoundingClientRect())")
change("sw.addEventListener('pointerdown',startGrip);","")
change("if(!ready){early=e.pointerId;return}", "sw=e.currentTarget;if(!ready){early=e.pointerId;return}")
change("early=null;const rect=stage.getBoundingClientRect(),q=point(e,rect);", "early=null;const rect=sw.parentNode.getBoundingClientRect(),q=point(e,rect);")
change("sw.addEventListener('pointermove',moveHand);","")
change('if(cancel){\n  velocity=0;cordV=0;state(d.was);return','if(cancel){\n  velocity=0;cordV=0;state(d.was);return')
change('if(!d.moved){toggle();return}', 'if(!d.moved){if(inGrid)openTile(item.index);else toggle();return}')
between('sw.onpointerup=e=>',' const draw=s.draw', '''for(const view of item.views){
 const button=view.sw;
 button.addEventListener('pointerdown',startGrip);
 button.addEventListener('pointermove',moveHand);
 button.onpointerup=e=>{
  if(early===e.pointerId){early=null;if(inGrid)openTile(item.index);else if(ready)toggle();else clickPending=!clickPending;return}
  up(e)
 };
 button.onpointercancel=e=>{if(early===e.pointerId)early=null;up(e,true)};
 button.onlostpointercapture=e=>up(e,true);
 button.onpointerleave=()=>{if(!down){fx=fy=hot=0;wake()}};
 button.onpointerenter=e=>{if(!motion.matches&&e.pointerType==='mouse'&&!down){hot=1;wake()}};
 button.onclick=e=>{if(e.detail===0){if(inGrid)openTile(item.index);else if(ready)toggle();else clickPending=!clickPending}};
}
''')
change('const w=stage.offsetWidth;if(!w)return;', 'const w=item.width;if(!w||!visible)return;lastSent=-1;')
change('w*max(1.15,window.devicePixelRatio||1)','w*max(1.55,window.devicePixelRatio||1)')
change('if(visible===yes)return;\n  visible=yes;last=0;', 'if(visible===yes)return;\n  visible=yes;last=0;lastSent=-1;')
between(' function dispose(){',' raw=pos;resetBodies(pos);','')
between('console.error(s.name,e);',' return {size,show,dispose,blur,', '''  if(disposed)return;console.error(s.name,e);reportFailure(s.name)
 });
''')
change('return {size,show,dispose,blur,cancelGrip,dragging:', 'return {size,show,blur,cancelGrip,request(v){if(!down&&v!==goal){if(ready)toggle();else state(v)}},dragging:')
change('if(clickPending){clickPending=false;toggle()}', 'if(clickPending){clickPending=false;toggle()}')
change('if(!ready||disposed)return;\n  const w=item.width', 'if(!ready||disposed)return;\n  const w=item.width')
change("function state(v){\n  goal=+v;item.value=goal;", "function state(v){\n  goal=+v;item.value=goal;if(!ready){pos=raw=goal;resetBodies(goal)}")
change("if(visible||!item.painted||dirty){frame(performance.now());item.painted=true}","if(visible){last=0;frame(performance.now())}")
P('engine-adapted.js').write_text(e)
def data(f):
 return 'data:'+({'.ttf':'font/ttf','.svg':'image/svg+xml','.png':'image/png','.jpg':'image/jpeg'}[P(f).suffix])+';base64,'+b64encode(P(f).read_bytes()).decode()
faces=[l for l in baseline.splitlines() if l.startswith('@font-face')]
licenses=[]
for family,pack,w,alt in [('Valley','fraunces',400,''),('Cord','space-grotesk',700,''),('Flap','oswald',400,''),('Tide','cormorant-garamond',700,'_Italic'),('Moon','lora',400,''),('Number','dm-mono',400,'')]:
 path=(P('../studio/kinetic/Turn-Me-On-Kinetic-Serif/04-Type') if pack.startswith('dm-') else P('../studio/fonts'))/pack
 file=next(path.glob(f'*_{w}{"Bold" if w==700 else "Regular"}{alt}.ttf'))
 faces.append('@font-face{font-family:'+family+';font-weight:400;font-style:normal;src:url('+data(file)+') format("truetype");font-display:swap}')
 licenses.append((path/'OFL.txt').read_text(encoding='utf-8'))
app=P('app.js').read_text(encoding='utf-8')
html=P('page.html').read_text(encoding='utf-8').replace('/*FONTS*/','\n'.join(faces)).replace('/*CSS*/',P('style.css').read_text(encoding='utf-8'))
html=html.replace('%icon%',data(ref/'03-Icons/favicon.svg'))
for k,v in [('header','header-primary'),('reverse','header-reverse'),('on','compact-primary'),('onDark','compact-reverse')]:
 html=html.replace('%'+k+'%', data(ref/'01-Vector'/(v+'.svg')))
js=e+'\n'+app
subprocess.run(['node','--check'],input=js,text=True,check=True)
html+='\n<script>\n'+js+'\n</script>\n<!-- '+'\n'.join(licenses).replace('--','–')+' -->\n'+(hand/'source/src/tail').read_text(encoding='utf-8').split('</script>')[-1]
assert not re.search(r'(?:src|href)="https?://',html)
p=P('../Turn-Me-On-Mobile.html')
p.write_text(html, encoding='utf-8', newline='\n')
print(p,p.stat().st_size,hashlib.sha256(p.read_bytes()).hexdigest())
