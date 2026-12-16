import os
from pathlib import Path as P
exec(P('testc.py').read_text().split("with sync_playwright()")[0])
def grid(p,n):
 p.wait_for_function('n=>inGrid&&options[0].columns===n&&items.every(item=>item.views[0].sent)',arg=n)
 data=p.evaluate("""()=>{
   const r=document.querySelector('.surface').getBoundingClientRect();
   return [...document.querySelectorAll('.tile')].map(el=>{
    const t=el.getBoundingClientRect();return [(t.x-r.x)/r.width,(t.y-r.y)/r.height,t.width/r.width,t.height/r.height]
   });
 }""")
 assert len(data)==6
 for i,pos in enumerate(data):
  rows=3 if n==2 else 2
  expect=[(i%n)/n,(i//n)/rows,1/n,1/rows]
  assert all(abs(x-y)<0.001 for x,y in zip(pos,expect)),(i,pos,expect)
 assert p.locator('.top:visible,.base:visible,.sider:visible').count()==0
 assert p.evaluate("document.querySelector('.surface').scrollHeight===document.querySelector('.surface').clientHeight")
with sync_playwright() as play:
 b=play.chromium.launch(executable_path=os.environ.get('CHROMIUM'),args=['--no-sandbox'])
 p=start(b,390,844,True);check(p)
 p.tap('.all')
 states=p.evaluate('items.map(i=>i.value)')
 for w,h in p.evaluate('presets'):
  for a,d,n in [(w,h,2),(h,w,4),(w,h,2)]:
   p.set_viewport_size({'width':a,'height':d})
   p.wait_for_timeout(150)
   grid(p,n)
   assert states==p.evaluate('items.map(i=>i.value)')
   if w==390 and n==4:snap(p,'C-land')
  print(f'{w} × {h} grid 2 → 4 → 2, no gaps or overflow, state retained')
 p.set_viewport_size({'width':844,'height':390});p.wait_for_timeout(200)
 grid(p,4)
 c=p.context.new_cdp_session(p)
 target=bb(p.locator('.tile[data-item="0"] .switch'))
 touch(c,p,pos(target,.14),pos(target,.85))
 p.wait_for_timeout(570)
 assert p.evaluate('items[0].value===1&&inGrid')
 p.set_viewport_size({'width':390,'height':844});grid(p,2)
 assert p.evaluate('items[0].value===1&&inGrid')
 p.set_viewport_size({'width':844,'height':390});grid(p,4)
 p.tap('.tile[data-item="5"] .switch');p.wait_for_timeout(500)
 assert p.evaluate('idx===5&&!inGrid')
 p.set_viewport_size({'width':390,'height':844});p.wait_for_timeout(280)
 assert p.evaluate('idx===5&&!inGrid')
 p.close()
 print('In-grid drag, fan tap and selected toggle retained across rotation')
 p=start(b,1366,768);check(p)
 p.click('#gallery');grid(p,2)
 p.click('#turn');grid(p,4)
 snap(p,'C-wide')
 p.click('#turn');grid(p,2)
 p.click('#resume')
 assert p.evaluate('!inGrid&&idx===0')
 print('Preview rotation button and resume OK, page errors',errs)
 assert not errs
 b.close()
