"""Offline gallery stress test. Reuses six original artworks at every scale."""
import json
import os
import sys
import tempfile
from pathlib import Path
from playwright.sync_api import sync_playwright

root=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(root/'product'))
from build import build

def ready(p):
    p.wait_for_function('!selected && residents.size && [...residents].every(it=>it.ready)')

def snapshot(p,c):
    c.send('HeapProfiler.collectGarbage')
    stats=p.evaluate('''() => ({
        live:residents.size, cache:images.size, decodeCalls:window.decodes,
        canvases:document.querySelectorAll('canvas').length, active:active.size, unique:new Set([...residents].flatMap(it=>it.s.assets)).size,
        refs:[...images.values()].reduce((a,b)=>a+b.refs,0),
        wanted:[...residents].reduce((a,b)=>a+b.s.assets.length,0)
    })''')
    stats['heapMiB']=round(c.send('Runtime.getHeapUsage')['usedSize']/2**20,2)
    assert stats['canvases']==2*stats['live'] and stats['active']<=12 and stats['active']<=stats['live']<=21, stats
    assert stats['refs']==stats['wanted'] and stats['cache']==stats['unique'], stats
    return stats

def exercise(browser,file,count):
    data=build(file,count).decode()
    errors=[]
    p=browser.new_page(viewport=dict(width=1024,height=700),offline=True,reduced_motion='reduce')
    p.set_default_timeout(10000)
    p.on('pageerror',lambda e:errors.append(str(e)))
    p.on('request',lambda r:errors.append('Remote asset') if r.url.startswith(('http:','https:')) else None)
    p.add_init_script('''window.decodes=0;
        const orig=HTMLImageElement.prototype.decode;
        HTMLImageElement.prototype.decode=function(){window.decodes++;return orig.call(this)};
        window.firstFrame=[];
        addEventListener('keydown',e=>{
          if(e.code==='Space')requestAnimationFrame(()=>firstFrame.push(performance.now()-e.timeStamp))
        },true);''')
    p.goto(file.as_uri()+'#/all')
    c=p.context.new_cdp_session(p)
    ready(p)
    assert p.evaluate('items.length')==count
    assert p.evaluate('collection.scrollWidth===W && columns===4')
    p.locator('[data-slug=fixture-0] .open').focus()
    p.keyboard.press('Space')
    p.wait_for_function('firstFrame.length && items[0].value===1')
    p.evaluate('document.activeElement.blur()')
    before=snapshot(p,c)
    deltas=p.evaluate('''async () => {
        const frames=[];
        for(const f of [0,.25,.5,.75,1,.75,.5,.25,0,.33,.66,1]){
            const start=performance.now();
            collection.scrollTop=(collection.scrollHeight-H)*f;
            await new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)));
            frames.push(performance.now()-start);
        }
        return frames
    }''')
    p.wait_for_function('items.at(-1).ready')
    ready(p)
    after=snapshot(p,c)
    assert after['decodeCalls']==before['decodeCalls']
    last='fixture-'+str(count-1)
    p.locator('[data-slug="'+last+'"] .switch').click()
    p.wait_for_function('selected===items.at(-1) && residents.size===1')
    assert p.evaluate('document.querySelectorAll("canvas").length===2')
    p.click('#all')
    ready(p)
    assert p.evaluate('''() => {
        const it=items.at(-1),r=it.slot.getBoundingClientRect();
        return it.link===document.activeElement && r.bottom<=H+1 && r.top>=-1
    }''')
    p.evaluate('collection.scrollTop=0')
    p.wait_for_function('items[0].ready && items[0].value===1')
    # An inserted first item and reversed order must not inherit the original first pose.
    src=data.split('const catalog = ',1)[1].split(';\n',1)[0]
    catalog=json.loads(src)
    changed=[dict(catalog[0],slug='inserted'),*reversed(catalog)]
    file.write_text(data.replace(src,json.dumps(changed)),encoding='utf8')
    latency=p.evaluate('firstFrame[0]')
    p.reload()
    ready(p)
    assert p.evaluate('items[0].value===0 && items.at(-1).s.slug==="fixture-0" && items.at(-1).value===1')
    assert not errors, errors
    p.close()
    print(json.dumps(dict(entries=count,start=before,end=after,firstKeyToFrameMs=round(latency,1),
          medianTwoFramesMs=round(sorted(deltas)[len(deltas)//2],1),maxTwoFramesMs=round(max(deltas),1))),flush=True)

def phone_scroll(browser,file):
    p=browser.new_page(viewport=dict(width=390,height=844),is_mobile=True,has_touch=True,offline=True)
    p.goto(file.as_uri()+'#/all')
    ready(p)
    c=p.context.new_cdp_session(p)
    for y in range(750,90,-45):
        c.send('Input.dispatchTouchEvent',{'type':'touchStart' if y==750 else 'touchMove',
              'touchPoints':[dict(x=6,y=y,id=0)]})
    c.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]})
    p.wait_for_function('collection.scrollTop>250 && !selected')
    assert p.evaluate('!held() && !taps.size && columns===2')
    print('Touch scroll between objects PASS')
    p.close()

with sync_playwright() as pw, tempfile.TemporaryDirectory(prefix='tmo-qa-') as tmp:
    b=pw.chromium.launch(executable_path=os.getenv('CHROMIUM'))
    for n in [7,10,50,100,500]:
        file=Path(tmp)/f'{n}.html'
        exercise(b,file,n)
        if n==500:phone_scroll(b,file)
    b.close()
print('PASS')
