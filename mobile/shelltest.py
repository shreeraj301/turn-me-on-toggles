import os
from shots import *
with sync_playwright() as play:
 b=play.chromium.launch(executable_path=os.environ.get('CHROMIUM'),args=['--no-sandbox'])
 p=start(b,390,844,True)
 p.emulate_media(reduced_motion='reduce')
 for w in [320,360,365,366,374,375,380,390,396,410,411,430,510,535,568,640,641,667,768,820,840,860,900,960,971,1030,1180,1280,1430]:
  p.set_viewport_size({'width':w,'height':int(min(1024,w*1.95))});p.wait_for_timeout(35)
  issues=p.evaluate("""()=>{const out=[];
    for(chosen of [null,{layout:2,columns:4}])for(idx of [0,3])for(inGrid of [true,false]){
     small=allowedWidth();controls();
     for(const el of document.querySelectorAll('.bar,.dock,#strip')){
      if(el.scrollWidth>innerWidth)out.push([el.className,idx,inGrid,el.scrollWidth-innerWidth]);
      let last=0;
      for(const n of [...el.children].filter(n=>n.offsetWidth)){
        const bb=n.getBoundingClientRect();
        if(bb.x<last-1||bb.right>innerWidth)out.push(['overlap',n.className,idx,inGrid,chosen?.layout]);
        last=bb.right
      }
     }
    }return out}""")
  if issues:print(w,issues[:10])
 print('toolbar widths done')
 b.close()
