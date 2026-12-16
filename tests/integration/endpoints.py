"""Compare all 12 art and background canvas pairs to the original at matching sizes."""
from pathlib import Path
import os, json
from playwright.sync_api import sync_playwright

root=Path(__file__).resolve().parents[2]
baseline=root/'handoff/Turn-Me-On-Handoff/baseline/Turn-Me-On.html'
build=root/'dist/Turn-Me-On.html'
catalog=json.loads((root/'product/catalogue.json').read_text())
query='''async () => {
 const digest=async c=>{
   const data=c.getContext("2d").getImageData(0,0,c.width,c.height).data;
   const hash=await crypto.subtle.digest("SHA-256",data);
   return Array.from(new Uint8Array(hash)).map(b=>b.toString(16).padStart(2,"0")).join("")
 };
 return Promise.all([selected.value, selected.art.width,digest(selected.art),
                     digest(selected.tile.querySelector(".field"))]);
}'''

def collect(browser,src):
    p=browser.new_page(viewport={'width':1440,'height':900},reduced_motion='reduce',offline=True)
    p.set_default_timeout(10000)
    results={}
    for i,entry in enumerate(catalog):
        slug=entry['slug']
        p.goto(src.as_uri()+'#/toggle/'+slug)
        p.wait_for_function('i=>selected===items[i] && selected.painted',arg=i)
        if src==baseline:
            p.evaluate('w=>{selected.stage.style.setProperty("width",w+"px","important");selected.engine.size()}',entry['span'])
        else:
            assert p.evaluate('selected.stage.offsetWidth')==entry['span']
        for n in [0,1]:
            if n:p.locator('#scene .switch').click()
            p.mouse.move(0,0)
            p.wait_for_function('!queue.size')
            value,*data=p.evaluate(query)
            results[(slug,value)]=data
    p.close()
    return results

with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path=os.getenv('CHROMIUM'))
    expected=collect(b,baseline)
    actual=collect(b,build)
    b.close()
    different=[(k,expected[k],actual.get(k)) for k in expected if expected[k]!=actual.get(k)]
    assert len(expected)==len(actual)==12 and not different,different
    print('PASS · all 12 artwork and environment pairs matched the frozen renderers')
