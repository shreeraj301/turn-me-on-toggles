import os
from playwright.sync_api import sync_playwright
from pathlib import Path as P
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('CHROMIUM'),args=['--no-sandbox'])
 page=b.new_page(viewport={'width':1340,'height':860})
 err=[]
 page.on('pageerror',lambda e:err.append(str(e)))
 page.on('console',lambda m:err.append(m.text[:100]) if m.type=='error' else None)
 page.context.set_offline(True)
 page.goto(P('Turn-Me-On-Kinetic-Serif/Kinetic-Serif-Review.html').absolute().as_uri())
 page.evaluate("document.fonts.ready")
 page.evaluate("Promise.all([...document.images].map(i=>i.decode()))")
 page.screenshot(path='d.png',full_page=True)
 page.click('.brand button')
 page.wait_for_timeout(360)
 assert '-138' in page.locator('#slider').evaluate('el=>getComputedStyle(el).transform')
 page.click('.brand button')
 page.wait_for_timeout(350)
 page.emulate_media(reduced_motion='reduce')
 assert page.locator('#slider').evaluate('el=>getComputedStyle(el).transitionDuration')=='0s'
 page.set_viewport_size({'width':390,'height':844})
 page.click('[data-size=p]')
 page.click('[data-mode="1"]')
 page.select_option('#piece','1')
 page.wait_for_timeout(200)
 page.screenshot(path='m.png',full_page=True)
 for d in (320,390,768,1340):
  page.set_viewport_size({'width':d,'height':840})
  assert page.evaluate("document.body.scrollWidth")<=d
 page.set_viewport_size({'width':1440,'height':1120})
 for size in ['d','p']:
  page.click('[data-size='+size+']')
  for t in ['0','1']:
   page.click('[data-mode="'+t+'"]')
   for i in range(6):
    page.select_option('#piece',str(i))
    page.evaluate("Promise.all([...document.images].map(i=>i.decode()))")
    assert page.locator('.wall').evaluate("el=>el.naturalWidth")>500
    assert page.locator('.bl').inner_text().lower()==['paper valley','pull cord','split flap','living tide','aperture','moonfold'][i]
    if size=='d' and i in (0,3,5):
     page.locator('.artboard').screenshot(path=f'{size}{i}{t}.png')
    page.locator('#mono').check()
    page.locator('.al img').evaluate("el=>el.decode()")
    page.locator('#mono').uncheck()
 page.click('#license')
 assert page.locator('dialog').is_visible()
 page.keyboard.press('Escape')
 print('Errors',err)
 assert not err
 b.close()
