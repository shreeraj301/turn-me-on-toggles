"""Build the offline review from local, versioned source. No package install or server."""
import argparse
import base64
import hashlib
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
REF = Path('handoff/Turn-Me-On-Handoff')
KIT = ROOT/'studio/kinetic/Turn-Me-On-Kinetic-Serif'

def read(path):
    return path.read_text(encoding='utf8')

def engine(catalog):
    # Recompile the original fragments in isolation, including the material plates.
    with tempfile.TemporaryDirectory(prefix='tmo-engine-') as tmp:
        work=Path(tmp)/REF/'source'
        shutil.copytree(ROOT/REF/'source',work,ignore=shutil.ignore_patterns('dist','*.html','__pycache__'))
        shutil.copyfile(ROOT/'Turn-Me-On-Mobile.html',Path(tmp)/'Turn-Me-On-Mobile.html')
        subprocess.run([sys.executable,'-X','utf8','tmo/build.py'],cwd=work,check=True,stdout=subprocess.DEVNULL)
        ref=read(work/'tmo/Turn-Me-On.html')
        if ref!=read(ROOT/REF/'baseline/Turn-Me-On.html'):
            raise ValueError('Reference changed. Check the six underlying controllers before integration.')
    code=ref.split('<script>')[-1].split('// Slugs are permanent.')[0]
    code=code[:code.index('const catalog =')]+'const catalog = '+json.dumps(catalog,ensure_ascii=False)+';\n'+code[code.index('const $=q=>'):]
    def change(before,after):
        nonlocal code
        if code.count(before)!=1:
            raise ValueError('Controller signature changed: '+before)
        code=code.replace(before,after)
    # Let each controller arbitrate its own grip. A tile tap opens the item.
    change('if(!d.moved){toggle();return}', 'if(!d.moved){if(selected)toggle();else openTile(item);return}')
    change('if(!ready){early=e.pointerId;return}', '''if(!ready){
       early={id:e.pointerId,x:e.clientX,y:e.clientY};
       try{sw.setPointerCapture(e.pointerId)}catch{} return
    }''')
    change('if(early===e.pointerId){early=null;if(ready)toggle();else clickPending=!clickPending;return}', '''if(early?.id===e.pointerId){
       const press=early;early=null;
       if(Math.hypot(e.clientX-press.x,e.clientY-press.y)<7){
         if(!selected)openTile(item);else if(ready)toggle();else clickPending=!clickPending
       }
       return
    }''')
    change('sw.onlostpointercapture=e=>up(e,true);','sw.onlostpointercapture=e=>{if(early?.id===e.pointerId)early=null;up(e,true)};')
    change('if(down||e.button!==0)return;', 'if(down||early||e.button!==0||item.blocked)return;')
    change('dragging:()=>!!down','dragging:()=>!!down||!!early')
    change('item.describe();dirty=true;wake()', 'item.describe();rememberPose(item);dirty=true;wake()')
    change('if(selected===item)solo.toggleAttribute(\'data-dark\',v>.47)', 'if(selected===item)setInk(v>.47)')
    change('if(clickPending){clickPending=false;toggle()}', 'item.ready=true;if(clickPending){clickPending=false;toggle()}')
    change('item.painted=false;wall=[];', 'item.painted=item.ready=false;wall=[];')
    return code

def svg(path):
    return 'data:image/svg+xml;base64,'+base64.b64encode((KIT/path).read_bytes()).decode()

def build(out, count=None):
    entries=json.loads(read(HERE/'catalogue.json'))
    if count:
        entries=[dict(entries[i%len(entries)],slug='fixture-'+str(i)) for i in range(count)]
    if not entries or len({s['slug'] for s in entries})!=len(entries):
        raise ValueError('Empty catalogue or duplicate slug')
    phone=read(ROOT/'Turn-Me-On-Mobile-C.html')
    faces='\n'.join(l for l in phone.splitlines() if l.startswith('@font-face'))
    if len(faces.splitlines())!=11:
        raise ValueError('Missing type inputs')
    notices=phone.rsplit('</script>',1)[1]
    board=read(ROOT/'studio/lookbook.html')
    scripts=engine(entries)+'\n'+read(HERE/'app.js')
    subprocess.run(['node','--check'],input=scripts.encode(),check=True)
    html=read(HERE/'shell.html')
    for key,value in {
        'STYLES':faces+'\n'+read(HERE/'style.css'),
        'LIGHT':svg('01-Vector/header-primary.svg'),'DARK':svg('01-Vector/header-reverse.svg'),
        'ICON':svg('03-Icons/favicon.svg'),'APPICON':svg('03-Icons/app.svg'),
        'ARROW':re.search("const side='([^']+)'",board)[1],
        'FULL':re.search("const corner='([^']+)'",board)[1],
        'SCRIPT':scripts,'NOTICES':notices
    }.items():
        html=html.replace('%%'+key+'%%',value)
    if re.search(r'%%[A-Z]+%%|(?:src|href)="https?://',html):
        raise ValueError('Unresolved template or external dependency')
    out.parent.mkdir(exist_ok=True,parents=True)
    data=html.encode('utf-8')
    out.write_bytes(data)
    print(hashlib.sha256(data).hexdigest(),out.name)
    return data

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out',type=Path,default=ROOT/'dist/Turn-Me-On.html')
    parser.add_argument('--fixture',type=int,choices=[7,10,50,100,500])
    args=parser.parse_args()
    if args.fixture and args.out==ROOT/'dist/Turn-Me-On.html':
        parser.error('Use --out for a separate fixture')
    build(args.out,args.fixture)
