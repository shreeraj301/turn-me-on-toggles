import os
from playwright.sync_api import sync_playwright
from pathlib import Path
url=Path('../handoff/Turn-Me-On-Handoff/baseline/Turn-Me-On.html').absolute().as_uri()
slugs=['paper-valley','pull-cord','split-flap','living-tide','aperture','moonfold']
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('CHROMIUM'),args=['--no-sandbox'])
 for m in [0,1]:
  page=b.new_page(viewport={'width':1440,'height':900} if not m else {'width':390,'height':760},device_scale_factor=1.25 if m==0 else 2, reduced_motion='reduce')
  page.on('pageerror',lambda error: print('ERR',error))
  page.on('console',lambda msg:print('LOG',msg.text) if msg.type=='error' else None)
  for i,s in enumerate(slugs):
   if i not in (1,2,3,4,5): continue
   page.goto(url+'#/toggle/'+s)
   page.wait_for_selector('#scene canvas.field[width="640"]')
   page.wait_for_timeout(450)
   for turn in [0,1]:
    if turn:
     page.keyboard.press('Space')
     page.wait_for_timeout(820)
    fname=f"art/{'p' if m else 'd'}{i}{int(page.locator('#solo').get_attribute('data-dark') is not None)}.jpg"
    w=[1190,1100,1140,1180,1150,1120][i] if not m else [345,475,330,457,462,350][i]
    page.screenshot(path=fname,quality=94, type='jpeg',style=f".switch{{outline:none!important}}.top,.bottom,#restore{{visibility:hidden!important}}#scene .stage{{width:{w}px!important;top:50%!important}}")
    print(fname,Path(fname).stat().st_size,flush=True)
  page.close()
 b.close()
