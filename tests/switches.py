from pathlib import Path
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parents[1]
import os
kit=root/'studio/kinetic/Turn-Me-On-Kinetic-Serif'
names=['Paper Valley','Pull Cord','Split Flap','Living Tide','Aperture','Moonfold']
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path=os.environ.get('CHROMIUM'),args=['--no-sandbox'])
    errors=[]; web=[]
    def open_file(file,mobile=False):
        p=b.new_page(viewport={'width':390,'height':844} if mobile else {'width':1366,'height':900},is_mobile=mobile,has_touch=mobile,offline=True)
        p.set_default_timeout(7500)
        p.on('pageerror', lambda e:errors.append(str(e)[:150]))
        p.on('request',lambda r:web.append(r.url.split(':')[0]) if r.url.startswith(('http:','https:')) else None)
        p.goto(file.as_uri())
        p.evaluate('document.fonts.ready')
        return p
    p=open_file(kit/'Kinetic-Serif-Review.html')
    assert p.locator('#piece option').all_text_contents()==names
    assert p.locator('.artboard .side').count()==2 and p.locator('.artboard .wall').count()==1 and p.locator('.artboard canvas').count()==0
    print('Desktop',p.locator('.artboard').get_attribute('aria-label'),p.locator('.artboard').inner_text())
    # The brand board is an image reference. Check the meaningful anchors at each endpoint.
    for i,name in enumerate(names):
        p.select_option('#piece',str(i))
        for mode in [0,1]:
            p.click('[data-mode="'+str(mode)+'"]')
            p.evaluate('Promise.all([...document.images].map(im=>im.decode()))')
            assert p.locator('.artboard .bl').text_content()==name
            assert p.evaluate('''() => {
              const a=document.querySelector('.artboard'), r=a.getBoundingClientRect();
              const pos=s=>{const b=a.querySelector(s).getBoundingClientRect();
                return [(b.left+b.width/2-r.left)/r.width,(b.top+b.height/2-r.top)/r.height]};
              const [l,y]=pos('.side'),[right,z]=pos('.side.right');
              return l<.15 && right>.85 && Math.abs(y-.5)<.02 && Math.abs(z-.5)<.02 &&
                pos('.al')[0]<.25 && pos('.ar')[0]>.75 && pos('.bl')[1]>.8 && pos('.br')[1]>.8;
            }''')
    p.close()
    p=open_file(root/'handoff/Turn-Me-On-Handoff/baseline/Turn-Me-On.html')
    p.wait_for_function('items.length===6 && items.every(it=>it.painted&&it.art.width>1)')
    assert p.locator('#grid').is_visible() and p.locator('.switch:visible').count()==6
    assert p.evaluate('items.map(it=>it.s.name)')==names
    def poses():
        return p.evaluate('items.map(it=>it.value)')
    init=poses()
    print('Baseline grid',init)
    for i,n in enumerate(names):
        before=poses()
        p.locator('.switch').nth(i).click()
        expected=before[:];expected[i]=1-before[i]
        p.wait_for_function('s=>JSON.stringify(items.map(it=>it.value))===JSON.stringify(s)',arg=expected)
        print('Baseline click',n,poses())
    p.wait_for_timeout(400)
    assert poses()==[1-v for v in init]
    p.close()
    p=open_file(root/'Turn-Me-On-Mobile-C.html',True)
    p.wait_for_function('!inGrid && idx===0 && items[0].views[0].sent')
    assert p.evaluate('items.map(it=>it.s.name)')==names
    print('Mobile C',poses())
    for speed in [.5,.25,1]:
        p.tap('.speed')
        assert p.evaluate('speed')==speed
    for i,n in enumerate(names):
        p.tap('.all')
        p.wait_for_function('inGrid && items.every(it=>it.views[0].sent)')
        p.tap('.tile[data-item="%s"] .switch'%i)
        p.wait_for_function('i=>!inGrid && idx===i && items[i].views[0].sent',arg=i)
        p.wait_for_timeout(350)
        before=poses()
        p.tap('.switch:visible')
        expected=before[:];expected[i]=1-before[i]
        p.wait_for_function('s=>JSON.stringify(items.map(it=>it.value))===JSON.stringify(s)',arg=expected)
        assert p.evaluate('idx')==i
        print('Mobile tap',n,poses())
    p.tap('.all');p.wait_for_function('inGrid')
    for w,h in [(844,390),(390,844)]:
        p.set_viewport_size({'width':w,'height':h})
        p.wait_for_function('n=>options[0].columns===n',arg=4 if w>h else 2)
        assert poses()==expected
    print('Final states',poses(),'page errors',errors,'external requests',web)
    assert not errors and not web
    p.close(); b.close()
