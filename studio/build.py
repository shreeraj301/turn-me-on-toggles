from pathlib import Path as P
import base64, mimetypes, json, html
def data(f):
    return 'data:'+({'.ttf':'font/ttf','.svg':'image/svg+xml','.png':'image/png','.jpg':'image/jpeg'}[P(f).suffix])+';base64,'+base64.b64encode(P(f).read_bytes()).decode()
def embed():
    s=P('lookbook.html').read_text(encoding='utf-8')
    fonts=[]
    legal={}
    for family,pack,w,alt in [('DM','dm-sans',400,''),('DM','dm-sans',700,''),('Code','dm-mono',400,''),('Valley','fraunces',400,''),('Cord','space-grotesk',700,''),('Flap','oswald',400,''),('Tide','cormorant-garamond',700,'_Italic'),('Moon','lora',400,'')]:
        path=(P('kinetic/Turn-Me-On-Kinetic-Serif/04-Type') if pack.startswith('dm-') else P('fonts'))/pack
        file=next(path.glob(f'*_{w}{"Bold" if w==700 else "Regular"}{alt}.ttf'))
        fonts.append('@font-face{font-family:'+family+';font-weight:'+str(w if family=='DM' else 400)+';font-style:normal;src:url('+data(file)+') format("truetype");font-display:swap}')
        legal[pack]=(path/'OFL.txt').read_text(encoding='utf-8')
    s=s.replace('/*FONTS*/','\n'.join(fonts))
    s=s.replace('<!--LICENSES-->','\n'.join('<details><summary>'+k.replace('-',' ').title()+'</summary><pre>'+html.escape(v)+'</pre></details>' for k,v in legal.items()))
    s=s.replace('<!--PROMPTS-->','\n'.join('<details><summary>'+k+' · '+topic.title()+'</summary><pre>'+html.escape(content)+'</pre></details>' for topic,prompts in json.loads(P('prompts.json').read_text(encoding='utf-8')).items() for k,content in prompts.items()))
    for key in 'ABC':
        s=s.replace('art/'+key+'.png',data('art/'+key+'.png'))
    imgs={i.stem:data(i) for i in sorted(P('art').glob('*')) if len(i.stem)>1}
    return s.replace('/*PHOTOS*/{}',json.dumps(imgs))
out=P('../Turn-Me-On-Directions.html')
out.write_text(embed(),encoding='utf-8',newline='\n')
print(out.stat().st_size)
