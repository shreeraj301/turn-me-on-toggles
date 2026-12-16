import os
from playwright.sync_api import sync_playwright
from pathlib import Path as P
from sys import argv
def start(b,w=1440,h=900,t=False):
 p=b.new_page(viewport={'width':w,'height':h},has_touch=t,is_mobile=t)
 p.set_default_timeout(3000)
 p.on('pageerror',lambda err:print("ERROR",err,err.stack[:370]))
 p.on('console',lambda msg:print("CONSOLE",msg.text[:110]) if msg.type=='error' else None)
 p.context.set_offline(True)
 p.goto(P('../Turn-Me-On-Mobile-C.html').absolute().as_uri())
 p.evaluate("document.fonts.ready")
 p.wait_for_timeout(590)
 return p
def snap(p,n):
 p.mouse.move(1,1);p.wait_for_timeout(320);p.screenshot(path=n+'.png')
from verify import touch,bb,pos
from hashlib import sha256
errs=[]
def check(p):
 p.on('pageerror',lambda e:errs.append(str(e)))
 assert p.evaluate('view===2&&!inGrid&&idx===0&&options.length===1')
 assert p.locator('.brand-light:visible').count()==1
 assert p.locator('.mini-light:visible').count()==0
def box(p):
 return p.evaluate("""()=>{const q=s=>document.querySelector(s).getBoundingClientRect();
 const l=q('.brand-light'),t=q('.all'),f=q('.full'),r=q('.world'),c=q('.stage'),b=q('.title');
 return {width:r.width,logo:l.width,gap:t.left-l.right,full:r.right-f.right,center:Math.abs(c.y+c.height/2-r.y-r.height/2),bottom:r.bottom-b.bottom}}
 """)
with sync_playwright() as play:
 b=play.chromium.launch(executable_path=os.environ.get('CHROMIUM'),args=['--no-sandbox'])
 p=start(b,320,568,True);check(p)
 snap(p,'C-320')
 for w,h in [(320,568),(360,800),(375,667),(390,844),(393,852),(412,915),(430,932),(568,320),(844,390),(932,430)]:
  p.set_viewport_size({'width':w,'height':h});p.wait_for_timeout(155)
  x=box(p);print(w,h,x,flush=True)
  assert x['width']==w and x['logo']>109 and x['gap']>0 and x['full']>0 and x['center']<1 and x['bottom']>5
 p.set_viewport_size({'width':390,'height':844});p.wait_for_timeout(290)
 c=p.context.new_cdp_session(p)
 target=bb(p.locator('.switch:visible'))
 touch(c,p,pos(target,.2),pos(target,.86))
 p.wait_for_timeout(780)
 assert p.evaluate('items[0].value===1&&idx===0')
 assert p.locator('.brand-dark:visible').count()==1
 snap(p,'C-dark')
 touch(c,p,(340,198),(40,201))
 assert p.evaluate('idx===1')
 p.tap('.all');p.wait_for_timeout(450)
 assert p.evaluate('inGrid&&options[0].columns===2')
 snap(p,'C-grid')
 assert p.locator('.tile:visible').count()==6
 p.tap('.tile[data-item="3"] .switch')
 p.wait_for_timeout(350)
 assert p.evaluate('!inGrid&&idx===3')
 p.tap('.speed');p.wait_for_timeout(90);assert p.evaluate('speed===.5')
 p.tap('.full');p.wait_for_timeout(120);assert p.evaluate('bare')
 p.touchscreen.tap(183,107);p.wait_for_timeout(230);assert p.evaluate('!bare')
 p.close()
 p=start(b,1280,800);check(p)
 snap(p,'C-sim')
 p.click('#gallery');p.wait_for_timeout(350);assert p.evaluate('inGrid&&options[0].columns===2')
 p.click('#resume');p.wait_for_timeout(330);p.click('#turn');p.wait_for_timeout(300)
 assert p.evaluate('flipped&&options[0].W===844')
 for n in range(6):
  p.select_option('#object',str(n));p.wait_for_timeout(330)
  assert p.evaluate('items[idx].views[0].sent')
 print('errors',errs)
 assert not errs
 b.close()
