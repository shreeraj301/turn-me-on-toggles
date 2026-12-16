import os
from shots import *
with sync_playwright() as play:
 b=play.chromium.launch(executable_path=os.environ.get('CHROMIUM'),args=['--no-sandbox'])
 p=start(b)
 p.emulate_media(reduced_motion='reduce')
 for width,height in [(320,568),(360,640),(375,667),(412,915),(430,932),(568,320),(667,375),(844,390),(768,1024),(850,676),(915,678),(1080,700),(1366,768),(1920,1080),(2560,1440)]:
  p.set_viewport_size({'width':width,'height':height});p.wait_for_timeout(130)
  if width in [320,568,844,768,850,1366]:snap(p,'width'+str(width))
  print((width,height),p.evaluate("""() => {
    const W=innerWidth,H=innerHeight,out=[];
    const seen=n=>n.getBoundingClientRect().width>0;
    for(const sel of ['.bar','.dock','#strip','#stage']){
     const el=document.querySelector(sel),r=el.getBoundingClientRect();
     if(!r.width)continue;
     if(el.scrollWidth>W+1)out.push('width'+sel+' '+el.scrollWidth);
     let last=0;
     for(const a of Array.from(el.children).filter(seen)){
       const b=a.getBoundingClientRect();if(b.left<-1||b.right>W+1||b.bottom>H+1||b.top<-1)out.push(a.className+' out');
       if(b.left<last-1)out.push(a.className+' overlap');
       last=b.right;
     }
    }
    return out
  }"""),flush=True)
 p.set_viewport_size({'width':1380,'height':962});p.wait_for_timeout(320)
 print('checking all phone artwork sizing')
 p.evaluate('view=3;arrange()')
 checks=p.evaluate("""() => {
 const errors=[];let num=0;
 const outside=(b,r)=>b.top<r.top-1||b.left<r.left-1||b.bottom>r.bottom+1||b.right>r.right+1;
 const overlaps=(a,b)=>Math.min(a.right,b.right)-Math.max(a.left,b.left)>.5&&Math.min(a.bottom,b.bottom)-Math.max(a.top,b.top)>.5;
 const bbox=el=>el.getBoundingClientRect();
 for(const [index,preset] of presets.entries())for(const turn of [false,true]){
  sz=index;flipped=turn;
  for(let n=0;n<6;n++){
    idx=n;arrange();
    for(const p of options){
     let nodes=[p.logo,p.all,p.full,p.title,p.pace,items[idx].views[p.k].sw];
     if(p.k!==2)nodes.push(p.prev,p.next);
     const box=bbox(p.world);num++;
     for(let i=0;i<nodes.length;i++){
      const a=bbox(nodes[i]),name=nodes[i].className;
      if(outside(a,box))errors.push([preset,turn,n,p.k,'outside',name]);
      for(let j=0;j<i;j++){
       if(overlaps(a,bbox(nodes[j])))errors.push([preset,turn,n,p.k,'overlap',name,nodes[j].className])
      }
     }
    }
  }
 }
 return [num,errors.length,errors.slice(0,10)]
}""")
 print(checks)
 p.close();b.close()
