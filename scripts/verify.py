"""Rebuild the integrated review and frozen references without the private transfer or a server."""
import argparse
import hashlib
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET
import zipfile
from restore import restore

ROOT = Path(__file__).resolve().parents[1]
BASE = Path('handoff/Turn-Me-On-Handoff')
KIT = Path('studio/kinetic/Turn-Me-On-Kinetic-Serif')
DIRECTIONS = 'Turn-Me-On-Directions.html'
DIRECTION_SHA = '91452c8fd700fe8d15211cfe0ab23216d0eb3a3c2c5b3be41c93dbf24cebbd67'

def require(value, why):
    if not value:
        raise RuntimeError(why)

def digest(p):
    with p.open('rb') as f:
        h=hashlib.sha256()
        for chunk in iter(lambda: f.read(1024*1024), b''):
            h.update(chunk)
        return h.hexdigest()

def validate(manifest,base,skip_generated=False):
    checked=0
    lines = manifest.read_text(encoding='utf8').splitlines()
    for line in lines:
        sha, name = line.split('  ',1)
        if skip_generated and (name.startswith('02-Transparent/') or
                (name.startswith('03-Icons/') and name.endswith(('.png','.ico'))) or
                (name.startswith('05-Sharing/social-') and name.endswith('.png'))):
            continue
        p = (base/name).resolve()
        checked+=1
        require(p.is_relative_to(base.resolve()) and p.is_file() and digest(p)==sha, 'Missing or changed '+name)
    print('Verified',checked,'reference files from',manifest.name)

def run(p, folder, script):
    print('Testing',script,flush=True)
    subprocess.run([sys.executable,'-X','utf8',script],cwd=p/folder,check=True,
        env={**os.environ,'PYTHONDONTWRITEBYTECODE':'1','PYTHONUTF8':'1'})

def verify(p, browser, export):
    kit = p/KIT
    for sub in ['01-Vector','03-Icons']:
        for f in (kit/sub).glob('*.svg'):
            ids = {e.get('id') for e in ET.parse(f).iter()}
            require({'O','slider','n-italic'} <= ids,'Check paired On '+f.name)
    for name in ['Turn-Me-On-Mobile.html','Turn-Me-On-Mobile-C.html',str(BASE/'baseline/Turn-Me-On.html')]:
        source = (p/name).read_text(encoding='utf8')
        require(not re.search(r'<audio\b|AudioContext\b|navigator\.vibrate|(?:src|href)="https?://', source,re.I),'Check offline/silent contract in '+name)
    run(p,BASE/'source','tmo/build.py')
    result = p/BASE/'source/tmo/Turn-Me-On.html'
    expected = p/BASE/'baseline/Turn-Me-On.html'
    require(result.read_bytes()==expected.read_bytes(),'Original mechanics differ')
    print('Byte match',expected.name)
    for folder,script,product in [
        ('mobile','build.py','Turn-Me-On-Mobile.html'),
        ('mobile','chosen.py','Turn-Me-On-Mobile-C.html'),
        ('studio/kinetic','make_review.py',KIT/'Kinetic-Serif-Review.html')]:
        output = p/product
        output.unlink(missing_ok=True)
        run(p,folder,script)
        wanted = digest(ROOT/product)
        require(digest(output)==wanted,'Rebuild differs: '+str(product))
        print('Byte match',output.name)
    run(p,'.','product/build.py')
    html=(p/'dist/Turn-Me-On.html').read_text(encoding='utf8')
    require(not re.search(r'<audio\b|AudioContext\b|navigator\.vibrate|(?:src|href)="https?://',html,re.I),
            'Check silent offline review')
    if browser:
        for script in ['testc.py','rotations.py']:
            run(p,'mobile',script)
        run(p,'.','tests/switches.py')
        run(p,'.','tests/integration/endpoints.py')
        run(p,'.','tests/integration/review.py')
    if export:
        export.mkdir(exist_ok=True,parents=True)
        renderer=ROOT/'studio/kinetic/node_modules'
        env={**os.environ,'NODE_PATH':os.pathsep.join([str(renderer),os.getenv('NODE_PATH','')])}
        subprocess.run(['node','assets.cjs'],cwd=kit.parent,env=env,check=True)
        validate(kit/'SHA256SUMS.txt',kit)
        if all((p/'studio/art'/(key+'.png')).exists() for key in 'ABC'):
            run(p,'studio','build.py')
            require(digest(p/DIRECTIONS)==DIRECTION_SHA,'Historical comparison changed')
            shutil.copy2(p/DIRECTIONS,export/DIRECTIONS)
        archive=export/'Turn-Me-On-Kinetic-Serif.zip'
        with zipfile.ZipFile(archive,'w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
            manifest=kit/'SHA256SUMS.txt'
            public=[kit/line.split('  ',1)[1] for line in manifest.read_text(encoding='utf8').splitlines()]
            for f in sorted(public+[manifest]):
                z.write(f,f.relative_to(kit.parent))
        with zipfile.ZipFile(archive) as z:
            require(z.testzip() is None and all(z.read(n)==(kit.parent/n).read_bytes() for n in z.namelist()),'Kit export mismatch')
        print('Verified brand export in',export)

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--browser',action='store_true',help='Also exercise all six switches and the phone suite offline')
    ap.add_argument('--export',action='store_true',help='Regenerate the Kinetic Serif kit under dist/ after npm ci in studio/kinetic')
    args=ap.parse_args()
    require(sys.version_info >= (3,10) and sys.flags.optimize==0,'Run normal Python 3.10+ with assertions enabled')
    require(shutil.which('node') and int(subprocess.check_output(['node','-p','process.versions.node.split(".")[0]']))>=18,'Node 18+ needed')
    run(ROOT,'.','tests/continuity.py')
    for doc in [*ROOT.glob('*.md'),*(ROOT/'docs').glob('*.md')]:
        for ref in re.findall(r'\]\(([^)]+)\)',doc.read_text(encoding='utf8')):
            if ref.startswith(('https://','#')):
                continue
            require((doc.parent/ref.split('#')[0]).exists(),'Broken link in '+doc.name+' to '+ref)
    with tempfile.TemporaryDirectory(prefix='turn-me-on-') as t:
        work=Path(t)/'repo'
        shutil.copytree(ROOT,work,ignore=shutil.ignore_patterns('.git','node_modules','.venv','__pycache__','dist','private','.env*','*.zip'))
        restore(work)
        validate(work/'tests/reference.sha256',work)
        validate(work/KIT/'SHA256SUMS.txt',work/KIT,skip_generated=True)
        verify(work,args.browser,ROOT/'dist' if args.export else None)
    print('PASS')

if __name__=='__main__':
    main()
