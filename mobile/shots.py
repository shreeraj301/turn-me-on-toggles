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
 p.goto(P('../Turn-Me-On-Mobile.html').absolute().as_uri())
 p.evaluate("document.fonts.ready")
 p.wait_for_timeout(590)
 return p
def snap(p,n):
 p.mouse.move(1,1);p.wait_for_timeout(320);p.screenshot(path=n+'.png')
if __name__=='__main__':
 with sync_playwright() as play:
  b=play.chromium.launch(executable_path=os.environ.get('CHROMIUM'),args=['--no-sandbox'])
  p=start(b,1366,850)
  snap(p,'main')
  p.click('[data-light="1"]');p.wait_for_timeout(840);snap(p,'night')
  p.click('#gallery');snap(p,'grid')
  p.click('#resume')
  p.click('#turn');snap(p,'wide')
  p.click('#turn');p.click('#choose');snap(p,'select')
  p.close()
  p=start(b,390,844,True)
  snap(p,'ph')
  p.tap('[data-layout="1"]')
  p.select_option('#object','1');snap(p,'lamp')
  p.tap('[data-layout="2"]');p.select_option('#object','3');snap(p,'swipe')
  b.close()
