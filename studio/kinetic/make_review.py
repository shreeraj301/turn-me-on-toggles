from pathlib import Path as P
from base64 import b64encode
import mimetypes,json,html
def data(f):return 'data:'+({'.ttf':'font/ttf','.svg':'image/svg+xml','.png':'image/png','.jpg':'image/jpeg'}[P(f).suffix])+';base64,'+b64encode(P(f).read_bytes()).decode()
old=P('../lookbook.html').read_text(encoding='utf-8')
p=P('Turn-Me-On-Kinetic-Serif')
a=p/'01-Vector'
art=P('../art')
fonts=[];legal={}
for family,pack,w,alt in [('DM','dm-sans',400,''),('DM','dm-sans',700,''),('Code','dm-mono',400,''),('Valley','fraunces',400,''),('Cord','space-grotesk',700,''),('Flap','oswald',400,''),('Tide','cormorant-garamond',700,'_Italic'),('Moon','lora',400,'')]:
 path=(P('../kinetic/Turn-Me-On-Kinetic-Serif/04-Type') if pack.startswith('dm-') else P('../fonts'))/pack
 file=next(path.glob(f'*_{w}{"Bold" if w==700 else "Regular"}{alt}.ttf'))
 fonts.append('@font-face{font-family:'+family+';font-weight:'+str(w if family=='DM' else 400)+';font-style:normal;src:url('+data(file)+') format("truetype");font-display:swap}')
 legal[pack]=(path/'OFL.txt').read_text(encoding='utf-8')
s=P('review.html').read_text(encoding='utf-8')
s=s.replace('/*CSS*/','\n'.join(fonts)+old[old.index('.studio{'):old.index('#stagebar{')])
s=s.replace('/*VARS*/',old[old.index('const side='):old.index('function proof()')])
s=s.replace('<!--MASTER-->',(a/'wordmark-primary.svg').read_text(encoding='utf-8').replace('id="On"','id="On" class="red"'))
s=s.replace('<!--NOTICES-->','\n'.join('<details><summary>'+k.replace('-',' ').title()+'</summary><pre>'+html.escape(v)+'</pre></details>' for k,v in legal.items()))
for name in ['header-primary','header-reverse','header-black','header-white','compact-primary','symbol-primary','symbol-reverse','micro-primary']:
 s=s.replace('%'+name+'%',data(a/(name+'.svg')))
s=s.replace('%appDay%',data(p/'03-Icons/app.svg')).replace('%appNight%',data(p/'03-Icons/app-night.svg'))
s=s.replace('%favicon%',data(p/'03-Icons/favicon.svg'))
s=s.replace('/*ART*/{}',json.dumps({key:data(art/(key+'.jpg')) for key in ['d00', 'd30', 'p10', 'p31', 'd50', 'd11', 'p11', 'p30', 'd31', 'p51', 'd20', 'p01', 'p40', 'p50', 'd51', 'p20', 'd40', 'd41', 'd01', 'p21', 'd10', 'p00', 'p41', 'd21']}))
P('Turn-Me-On-Kinetic-Serif/Kinetic-Serif-Review.html').write_text(s,encoding='utf-8',newline='\n')
