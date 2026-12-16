"""Capture both endpoints and input geometry from the frozen live reference."""
from pathlib import Path
import os, json, sys
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parents[2]
source=root/'handoff/Turn-Me-On-Handoff/baseline/Turn-Me-On.html'
out=Path(sys.argv[1])
out.mkdir(parents=True,exist_ok=True)
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path=os.getenv('CHROMIUM'))
    p=browser.new_page(viewport=dict(width=1440,height=900),reduced_motion='reduce',offline=True)
    p.goto(source.as_uri())
    p.wait_for_function('items.every(x=>x.painted)')
    meta=p.evaluate("items.map(({s})=>({slug:s.slug,name:s.name,model:s.model,gesture:s.gesture,reverse:s.reverse,grip:s.grip||s.bounds,bounds:s.bounds}))")
    for i,item in enumerate(meta):
        p.goto(source.as_uri()+'#/toggle/'+item['slug'])
        p.wait_for_function('i=>selected===items[i]&&selected.painted',arg=i)
        for n in range(2):
            if n: p.locator('#scene .switch').click()
            p.mouse.move(0,0)
            p.wait_for_timeout(270)
            value=p.evaluate('selected.value')
            p.screenshot(path=out/(item['slug']+'-'+str(value)+'.jpg'),quality=94,style='.top,.bottom,#restore{visibility:hidden!important}.switch{outline:none!important}#scene .stage{width:'+str([1190,1100,1140,1180,1150,1120][i])+'px!important;top:50%!important}')
        assert all((out/(item['slug']+'-'+str(k)+'.jpg')).stat().st_size>9000 for k in (0,1))
        print(item['slug'],item['gesture'],item['bounds'])
    (out/'geometry.json').write_text(json.dumps(meta,indent=2)+'\n')
    browser.close()
