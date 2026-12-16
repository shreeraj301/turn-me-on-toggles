"""Offline acceptance for the integrated HTML, independent of the frozen preview tests."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import argparse, os, math, json

root=Path(__file__).resolve().parents[2]
parser=argparse.ArgumentParser()
parser.add_argument('--file',type=Path,default=root/'dist/Turn-Me-On.html')
parser.add_argument('--captures',type=Path)
args=parser.parse_args()
url=args.file.resolve().as_uri()
if args.captures: args.captures.mkdir(exist_ok=True,parents=True)
catalog=json.loads((root/'product/catalogue.json').read_text())
slugs=[x['slug'] for x in catalog]
errors=[]
def start(b,w,h,touch=False,reduce=False,slug='',fallback=False):
    page=b.new_page(viewport={'width':w,'height':h},has_touch=touch,is_mobile=touch,
                    offline=True,reduced_motion='reduce' if reduce else 'no-preference')
    page.set_default_timeout(6500)
    page.on('pageerror',lambda err:errors.append(str(err)))
    page.on('console',lambda m:errors.append(m.text[:200]) if m.type=='error' else None)
    page.on('request',lambda r:errors.append('Remote request '+r.url[:45]) if r.url.startswith(('http:','https:')) else None)
    if fallback:page.add_init_script("Element.prototype.requestFullscreen=()=>Promise.reject(new Error('Unavailable'))")
    page.goto(url+slug)
    page.evaluate('document.fonts.ready')
    ready(page)
    return page
def ready(p):
    p.wait_for_function('!transition && (selected ? selected.ready : residents.size>0 && [...residents].every(it=>it.ready))')
def shot(p,name):
    if args.captures:
        p.mouse.move(0,0);p.wait_for_timeout(280)
        p.screenshot(path=args.captures/(name+'.jpg'),quality=92)
def check(p,expr):
    assert p.evaluate(expr),(expr,p.url,p.evaluate('({id:selected?.s.slug, speed, clean, poses:items.map(i=>i.value)})'))
def poses(p):return p.evaluate('items.map(i=>i.value)')
def loc(p):return p.evaluate('selected?.s.slug||"all"')
def swipe(c,p,points,cancel=False):
    def emit(t,s):
        c.send('Input.dispatchTouchEvent',dict(type=t,touchPoints=[dict(x=x,y=y,id=i) for i,(x,y) in enumerate(s)]))
    emit('touchStart',points[0])
    for pt in points[1:]:emit('touchMove',pt)
    emit('touchCancel' if cancel else 'touchEnd',[])
    p.wait_for_timeout(70)
def line(a,b,n=7):
    return [[(a[0]+(b[0]-a[0])*k/n,a[1]+(b[1]-a[1])*k/n)] for k in range(n+1)]
def path(p,i,grid=False):
    el=(p.locator('#grid .switch').nth(i) if grid else p.locator('#scene .switch'))
    r=el.bounding_box()
    def xy(x,y):return (r['x']+x*r['width'],r['y']+y*r['height'])
    if i==4:
        return [[xy(.5+.39*math.cos(t),.5+.39*math.sin(t))] for t in [2.55+k*.175 for k in range(11)]]
    a,d=[((.2,.52),(.85,.52)),((.76,.66),(.84,.94)),((.5,.38),(.5,.99)),
        ((.5,.17),(.5,.75)),None,((.22,.56),(.85,.56))][i]
    return line(xy(*a),xy(*d))
def grid_check(p,cols):
    ready(p)
    check(p,'!selected && solo.hidden && columns==='+str(cols))
    check(p,'collection.scrollHeight===collection.clientHeight && collection.scrollWidth===collection.clientWidth')
    cells=p.evaluate('items.map(it=>{const r=it.slot.getBoundingClientRect();return [r.x/W,r.y/H,r.width/W,r.height/H]})')
    rows=math.ceil(6/cols)
    for i,cell in enumerate(cells):
        expected=[(i%cols)/cols,(i//cols)/rows,1/cols,1/rows]
        assert max(abs(a-b) for a,b in zip(cell,expected))<.002,cell
def desktop(b):
    p=start(b,1440,900)
    check(p,'selected===items[0] && collection.hidden && residents.size===1 && !phone')
    check(p,'Math.abs(selected.span-1190)<1 && document.querySelector(".brand").offsetWidth===160')
    shot(p,'desktop-home')
    for d in ['#prev','#next']:
        p.click(d);ready(p)
        assert loc(p)==slugs[5 if d=='#prev' else 0]
    p.keyboard.press('ArrowRight');ready(p);assert loc(p)==slugs[1]
    p.go_back();ready(p);assert loc(p)==slugs[0]
    p.go_forward();ready(p);assert loc(p)==slugs[1]
    p.reload();ready(p);assert loc(p)==slugs[1]
    p.click('#all');grid_check(p,4);shot(p,'desktop-grid')
    p.keyboard.press('Escape');ready(p);assert loc(p)==slugs[1]
    p.keyboard.press('g');grid_check(p,4)
    # The open link and the switch expose separate actions in the grid.
    p.locator('#grid .open').nth(0).focus()
    p.keyboard.press('Space');check(p,'!selected && items[0].value===1')
    p.keyboard.press('Enter');ready(p);check(p,'selected===items[0] && selected.value===1')
    p.wait_for_timeout(1050);check(p,'solo.hasAttribute("data-dark")');shot(p,'desktop-night')
    p.click('#scene .switch');check(p,'selected.value===0')
    for speed in [.5,.25,1]:
        p.click('#pace');check(p,'speed==='+str(speed))
    p.click('#full');p.wait_for_function('clean && !requesting')
    print('Fullscreen API active',p.evaluate('!!nativeElement()'),flush=True)
    p.mouse.click(90,106);p.wait_for_function('!clean && !nativeElement()')
    p.keyboard.press('f');p.wait_for_function('clean && !requesting')
    if p.evaluate('!!nativeElement()'):p.evaluate('document.exitFullscreen()')
    else:p.keyboard.press('Escape')
    p.wait_for_function('!clean')
    p.goto(url+'#/toggle/not-found');p.wait_for_function('selected===items[0]')
    p.close()
    print('Desktop navigation, route history, keyboard, fullscreen and speed PASS',flush=True)
def mobile(b):
    p=start(b,390,844,True,fallback=True)
    c=p.context.new_cdp_session(p)
    check(p,'phone && !clean && selected===items[0]')
    shot(p,'mobile-home')
    swipe(c,p,line((338,190),(45,194)));ready(p);assert loc(p)==slugs[1]
    swipe(c,p,line((38,184),(338,180)));ready(p);assert loc(p)==slugs[0]
    p.wait_for_timeout(340)
    swipe(c,p,path(p,0),True);check(p,'!held() && selected.value===0')
    p.wait_for_timeout(850)
    swipe(c,p,path(p,0));check(p,'selected===items[0] && selected.value===1')
    # Let the lighting settle after the synthetic CDP swipe before testing native taps.
    p.wait_for_timeout(1250);shot(p,'mobile-night')
    p.tap('#full');p.wait_for_function('clean && !requesting')
    p.touchscreen.tap(43,140);check(p,'!clean')
    p.tap('#all');grid_check(p,2);shot(p,'mobile-grid')
    saved=poses(p)
    for w,h in [(320,568),(360,800),(375,667),(390,844),(393,852),(412,915),(430,932)]:
        for x,y,n in [(w,h,2),(h,w,4),(w,h,2)]:
            p.set_viewport_size(dict(width=x,height=y))
            p.wait_for_function('w=>W===w',arg=x)
            grid_check(p,n);assert saved==poses(p)
            if (x,y)==(844,390):shot(p,'mobile-landscape')
        print('Grid',w,h,'2 / 4 / 2, poses retained',flush=True)
    p.locator('#grid .open').nth(5).tap(position={'x':12,'y':12})
    ready(p);check(p,'selected===items[5]')
    for w,h in [(844,390),(390,844),(320,568)]:
        p.set_viewport_size(dict(width=w,height=h));p.wait_for_function('w=>W===w',arg=w)
        check(p,'selected===items[5] && phone')
        check(p,"document.querySelector('.brand').getBoundingClientRect().right < document.querySelector('#all').getBoundingClientRect().left")
        check(p,"getComputedStyle(document.querySelector('#next')).pointerEvents==='none'")
    shot(p,'mobile-320-fan');p.close()
    print('Background swipe, cancelled grip, fallback and rotating selection PASS',flush=True)
def all_grips(b):
    for grid in [True,False]:
        p=start(b,390,844,True,True,'#/all' if grid else '')
        c=p.context.new_cdp_session(p)
        for i,slug in enumerate(slugs):
            if not grid:
                p.goto(url+'#/toggle/'+slug)
                p.wait_for_function('i=>selected===items[i]&&selected.ready',arg=i)
            before=poses(p)
            swipe(c,p,path(p,i,grid))
            before[i]=1-before[i]
            assert loc(p)==('all' if grid else slug),(i,loc(p))
            assert before==poses(p),(i,grid,before,poses(p))
        print('Touch drags with reduced motion', 'in gallery' if grid else 'in detail','all six PASS',flush=True)
        p.close()
    p=start(b,390,844,True,False,'#/all')
    c=p.context.new_cdp_session(p)
    one,two=path(p,0,True),path(p,5,True)
    swipe(c,p,[a+b for a,b in zip(one,two)])
    check(p,'!selected && items[0].value===1 && items[5].value===1')
    p.close()
    print('Concurrent touches on separate switches PASS',flush=True)
def speeds(b):
    p=start(b,1152,720)
    for i,slug in enumerate(slugs):
        p.goto(url+'#/toggle/'+slug)
        p.wait_for_function('i=>selected===items[i]&&selected.ready',arg=i)
        p.wait_for_timeout(330)
        before=poses(p)
        for speed in [1,.5,.25]:
            check(p,'speed==='+str(speed))
            r=p.locator('#scene .switch').bounding_box()
            x,y=r['x']+r['width']/2,r['y']+r['height']/2
            p.mouse.click(x,y)
            result=before.copy();result[i]=1-result[i]
            assert poses(p)==result
            p.wait_for_timeout(120)
            if speed==.25 and args.captures:
                p.wait_for_timeout(420)
                p.screenshot(path=args.captures/('motion-'+slug+'.jpg'),quality=92)
            p.mouse.click(x,y)
            assert before==poses(p)
            check(p,"!held() && selected.sw.getAttribute('aria-checked')===String(!!selected.value!==!!selected.s.invert)")
            p.click('#pace')
        # Losing window focus while pressed restores the prior target.
        points=path(p,i)
        p.mouse.move(*points[0][0]);p.mouse.down()
        for point in points[1:]:p.mouse.move(*point[0])
        check(p,'held()')
        p.evaluate("window.dispatchEvent(new Event('blur'))");p.mouse.up()
        check(p,'!held()')
        assert before==poses(p)
    print('All six reverse with mouse at 1, 0.5, 0.25 and recover on blur PASS',flush=True)
    p.close()

with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path=os.getenv('CHROMIUM'))
    try:
        desktop(browser)
        mobile(browser)
        all_grips(browser)
        speeds(browser)
    finally:
        print('External requests and browser errors',errors[:8],flush=True)
        browser.close()
assert not errors
print('PASS')
