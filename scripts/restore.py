"""Restore build inputs already embedded in the public Kinetic Serif proof."""
from pathlib import Path
import base64
import hashlib
import re

KIT=Path('studio/kinetic/Turn-Me-On-Kinetic-Serif')

def restore(root):
    kit=root/KIT
    proof=(kit/'Kinetic-Serif-Review.html').read_bytes()
    assets={}
    for encoded in re.findall(rb'data:(?:font/ttf|image/jpeg);base64,([A-Za-z0-9+/=]+)',proof):
        data=base64.b64decode(encoded,validate=True)
        assets[hashlib.sha256(data).hexdigest()]=data
    count=0
    for manifest,base in [(root/'tests/reference.sha256',root),(kit/'SHA256SUMS.txt',kit)]:
        for line in manifest.read_text(encoding='utf-8').splitlines():
            sha,name=line.split('  ',1)
            if sha not in assets or not name.endswith(('.ttf','.jpg')):
                continue
            path=(base/name).resolve()
            if not path.is_relative_to((root/'studio').resolve()):
                raise RuntimeError('Unexpected asset location')
            if path.exists():
                if path.read_bytes()!=assets[sha]:
                    raise RuntimeError('Preserve and review changed input '+name)
                continue
            path.parent.mkdir(exist_ok=True,parents=True)
            path.write_bytes(assets[sha])
            count+=1
    print('Restored',count,'inputs from the local identity proof')

if __name__=='__main__':
    restore(Path(__file__).resolve().parents[1])
