from pathlib import Path
import re,subprocess
to=Path('tmo')
(to/'dist').mkdir(exist_ok=True)
def source(f):return Path('src',f).read_text()
def chunk(f):return (to/f).read_text()
# Reuse the five licensed faces already shipped in the frozen public comparison.
# The legacy page template has no role in this build.
font_source=Path(__file__).resolve().parents[4] / "Turn-Me-On-Mobile.html"
faces=[line for line in font_source.read_text(encoding="utf-8").splitlines()
       if line.startswith("@font-face")][:5]
assert len(faces)==5 and all("data:" in line for line in faces)
template=chunk('shell').replace('/* FONTS */','\n'.join(faces))
base=source('base')
files=base[base.index('const files='):]
base=base[base.index('const PI='):base.index('const files=')]
base=base[:base.index('const parts=')]+base[base.index('function part('):]
base=base.replace(',speed=1,',',').replace(',thumb=false,',',').replace('const paper=noise(117);','const paper=texture||(texture=noise(117));')
shared=chunk('shared').replace('// All positions',files+'\nlet texture;\n// All positions')
mechanisms='\n'.join(source(m) for m in ['bodies','valley','lamp','flap','tide','lens','fan']).replace("['HALFLIGHT',2.085,.077]","['TURN ME ON',2.056,.076]")
frame=source('frame').replace("$('#field')","tile.querySelector('.field')").replace("['#fff5dd40','#fff79cef','#ffddc742','#48d8e937','#efb46a39','#ffcd9c54'][idx]",'s.cast')
frame=frame[:frame.index('let restTimer')]+frame[frame.index('function advance'):]
frame=frame.replace('const w=studies[idx].stiffness,damp=[.78,.96,.99,.79,.86,.82][idx];','const w=s.stiffness,damp=s.damping;')
frame=frame.replace('raf=0;if(menu.open||document.hidden)return;','if(disposed||!ready||!stage.offsetWidth)return;').replace('const s=studies[idx],reduce','const reduce')
frame=frame.replace('[1.6,0,1.85,1.25,3.2,2.1][idx]','s.tilt')
frame=frame.replace("if((v>.47)!==(prevt>.47)||dirty)root.toggleAttribute('data-dark',v>.47);","if((v>.47)!==(prevt>.47)||dirty){root.toggleAttribute('data-dark',v>.47);if(selected===item)solo.toggleAttribute('data-dark',v>.47)}")
frame=frame.replace('renderStudy(s,time);dirty=false;','paint();dirty=false;')
frame=frame.replace('if(moving||art.width!==round(dpr*1000))wake();','if(moving)wake();')
frame=frame.replace('restTimer=setTimeout(wake,idx===3?16:32)','wake(idx===3?24:idx===1?46:36)')
frame=frame.replace("let room=-1","let room=null").replace('room!==idx','room!==kind').replace('room=idx','room=kind')
controls=source('input');controls=controls[controls.index('const arcTravel'):controls.index("window.addEventListener('blur'")]
controls=controls.replace('const s=studies[idx];','').replace('[.071,0,.064,.084,.062,.057][idx]','s.throwTime')
controls=controls.replace("sw.addEventListener('pointerdown',e=>{","sw.addEventListener('pointerdown',startGrip);\nfunction startGrip(e){").replace('||!e.isPrimary','').replace('});\nfunction moveHand','}\nfunction moveHand')
controls=controls.replace('if(e.detail===0)toggle()','if(e.detail===0){if(ready)toggle();else clickPending=!clickPending}')
controls=controls.replace('if(!ready||down)return;', 'if(!ready||down)return;')
controls=controls.replace('if(!ready||down||e.button!==0)return;', 'if(down||e.button!==0)return;\n if(!ready){early=e.pointerId;return}\n if(!visible)show(true);')
controls=controls.replace('sw.onpointerup=e=>up(e);sw.onpointercancel=e=>up(e,true);', '''sw.onpointerup=e=>{
 if(early===e.pointerId){early=null;if(ready)toggle();else clickPending=!clickPending;return}
 up(e)
};
sw.onpointercancel=e=>{early=null;up(e,true)};''')
controls=controls.replace('const rect=stage.getBoundingClientRect(),q=point(e,rect);','early=null;const rect=stage.getBoundingClientRect(),q=point(e,rect);')
def fix(s):
 for i,slug in enumerate(['valley','lamp','flap','jelly','lens','fan']):
  for op in ('===','!=='):s=s.replace('idx'+op+str(i),'kind'+op+repr(slug))
  s=s.replace('case '+str(i)+':','case '+repr(slug)+':')
 return s.replace('switch(idx)','switch(kind)')
js='\n'.join([shared,base,fix(mechanisms),fix(frame),fix(controls),chunk('life'),chunk('nav')])
for term in ['idx','studies','halflight','showModal','01 / 06']:
 assert term not in ''.join(line for line in js.splitlines() if len(line)<14000).lower(),term
subprocess.run(['node','--check'],input=js,text=True,check=True)
def write(p,j):
 html=template+j+'\n'+source('tail');Path(p).write_text(html,encoding='utf-8',newline='\n')
write(to/'dist/index.html',js)
write(to/'Turn-Me-On.html',js)
# Synthetic catalogue used to validate list growth in the local review environment.
for n in (7,100):
 test=js.replace('const lookup=new Map()',f"const prototypes=catalog.slice();for(let i=catalog.length;i<{n};i++)catalog.unshift({{...prototypes[i%prototypes.length],slug:'test-'+i,name:'Test '+i}});\nconst lookup=new Map()")
 write(to/('trial'+str(n)+'.html'),test)
print(len(js))
