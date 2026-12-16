from pathlib import Path as P
from PIL import Image
from zipfile import ZipFile,ZIP_DEFLATED
import hashlib, xml.etree.ElementTree as ET,subprocess,fitz
p=P('Turn-Me-On-Kinetic-Serif')
for f in p.rglob('*.svg'):
 e=ET.parse(f).getroot(); assert e.attrib['viewBox'];assert all(not any(x.startswith('http') for x in o.attrib.values()) for o in e.iter())
for f in p.rglob('*.png'):
 with Image.open(f) as i:
  if f.parent.name=='02-Transparent':
   assert i.mode=='RGBA';box=i.getbbox();assert box is not None;assert box[0]>=1 and box[1]>=1 and box[2]<i.width and box[3]<i.height,(f,i.size,box)
  if f.name.startswith('social'):assert i.size==(1200,630)
  if f.name.startswith('favicon'):assert i.size==(int(f.stem.split('-')[1]),)*2
  if f.name.startswith('app'):assert i.size==(int(f.stem.split('-')[-1]),)*2
with Image.open(p/'03-Icons/favicon.ico') as i:
 assert i.ico.sizes()=={(x,x) for x in [16,32,48,64]}
with fitz.open(p/'Kinetic-Serif-Guide.pdf') as doc:assert len(doc)==7 and all(len(pg.get_text())>20 for pg in doc)
proof=(p/'Kinetic-Serif-Review.html').read_text()
assert all(k not in proof for k in ['The Lever','The Stamp','The Wink','monogram', 'B-photo','C-photo'])
def digest(f):return hashlib.sha256(f.read_bytes()).hexdigest()
files=sorted(f for f in p.rglob('*') if f.is_file() and f.name!='SHA256SUMS.txt')
(p/'SHA256SUMS.txt').write_text(''.join(digest(f)+'  '+str(f.relative_to(p))+'\n' for f in files))
subprocess.run(['sha256sum','-c','--quiet','SHA256SUMS.txt'],cwd=p,check=True)
out=P('../../Turn-Me-On-Kinetic-Serif.zip')
with ZipFile(out,'w',compression=ZIP_DEFLATED,compresslevel=6) as z:
 for f in files+[p/'SHA256SUMS.txt']:z.write(f)
with ZipFile(out) as z:
 assert z.testzip()==None
 print('Validated',len(z.namelist()),'files,',out.stat().st_size,'bytes')
