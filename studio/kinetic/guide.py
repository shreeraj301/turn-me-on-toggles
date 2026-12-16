from pathlib import Path as P
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor
from reportlab.lib.utils import ImageReader,simpleSplit
from reportlab.lib import colors
from reportlab.pdfgen import textobject
from fontTools.svgLib.path import parse_path
from fontTools.pens.basePen import BasePen
from xml.etree import ElementTree as ET
import math,re
root=P('Turn-Me-On-Kinetic-Serif')
for family,src in [('DM','dm-sans/DMSans_400Regular.ttf'),('B','dm-sans/DMSans_700Bold.ttf'),('Mono','dm-mono/DMMono_400Regular.ttf')]:
 pdfmetrics.registerFont(TTFont(family,str(root/'04-Type'/src)))
paper,ink,red,coral,pearl='#F8F4EB','#100F0E','#EF190E','#FF6955','#FFFAF1'
grey='#605C55'; linecol='#C8C2B9'
W,H=1200,750
c=canvas.Canvas(str(root/'Kinetic-Serif-Guide.pdf'),pagesize=(W,H),pageCompression=1)
c.setAuthor('Turn Me On')
c.setTitle('Turn Me On  /  Kinetic Serif  /  Identity guide')
class Pen(BasePen):
 def __init__(self,p):super().__init__(None);self.p=p
 def _moveTo(self,t):self.p.moveTo(*t)
 def _lineTo(self,t):self.p.lineTo(*t)
 def _curveToOne(self,a,b,d):self.p.curveTo(*a,*b,*d)
 def _closePath(self):self.p.close()
def col(a):return HexColor(a)
def rect(x,y,w,h,a):
 c.setFillColor(col(a));c.rect(x,H-y-h,w,h,stroke=0,fill=1)
def rule(x,y,w,k=linecol,weight=1):
 c.setStrokeColor(col(k));c.setLineWidth(weight);c.line(x,H-y,x+w,H-y)
def text(x,y,t,sz=18,f='DM',a=ink,right=False):
 c.setFillColor(col(a));c.setFont(f,sz)
 (c.drawRightString if right else c.drawString)(x,H-y,t)
def label(x,y,t,a=grey,right=False):
 text(x,y,t.upper(),13,'Mono',a,right)
def para(x,y,t,w=430,sz=19,leading=26,a=ink):
 lines=simpleSplit(t,'DM',sz,w)
 for i,l in enumerate(lines):text(x,y+leading*i,l,sz,'DM',a)
 return y+len(lines)*leading
def obj(file,x,y,w):
 im=ImageReader(str(file));wi,hi=im.getSize();h=w*hi/wi;c.drawImage(im,x,H-y-h,w,h,mask='auto')
def vec(name,x,y,w,slide=0):
 r=ET.parse(root/'01-Vector'/(name+'.svg')).getroot()
 X,Y,vw,vh=map(float,r.attrib['viewBox'].split())
 c.saveState();c.translate(x,H-y);c.scale(w/vw,-w/vw);c.translate(-X,-Y)
 def node(e):
  c.saveState()
  if e.get('fill'): c.setFillColor(col(e.get('fill')))
  if e.get('transform','').startswith('scale'):c.scale(*map(float,re.findall(r'-?[0-9.]+',e.get('transform'))))
  elif e.get('transform'):c.translate(*map(float,re.findall(r'-?[0-9.]+',e.get('transform'))))
  if e.tag.endswith('path'):
   p=c.beginPath();parse_path(e.attrib['d'],Pen(p));c.drawPath(p,fill=1,stroke=0,fillMode=0)
  if e.tag.endswith('circle'):c.circle(float(e.get('cx'))+slide,float(e.get('cy')),float(e.get('r')),stroke=0,fill=1)
  for child in e: node(child)
  c.restoreState()
 node(r);c.restoreState()
def start(n,t,bg=paper,a=ink):
 rect(0,0,W,H,bg);c.bookmarkPage('s'+str(n));c.addOutlineEntry(t,'s'+str(n))
 label(50,45,'Turn Me On    /    Kinetic Serif',a)
 label(1150,45,f'{t}    /    0{n}',a,True)
 rule(50,64,1100,('#423F39' if a!=ink else linecol))
def end():c.showPage()
def icon(which,x,y,w,color=ink):
 r=ET.parse(root/'03-Icons/controls'/(which+'.svg')).getroot()
 c.saveState();c.translate(x,H-y);c.scale(w/24,-w/24);c.setStrokeColor(col(color));c.setLineCap(1);c.setLineJoin(1);c.setLineWidth(1.65)
 for e in r.iter():
  if e.tag.endswith('path'):
   p=c.beginPath();parse_path(e.attrib['d'],Pen(p));c.drawPath(p,fill=0,stroke=1)
 c.restoreState()
start(1,'Identity guide')
obj('signage.png',0,82,1200)
end()
start(2,'The signature')
vec('wordmark-primary',112,161,976)
label(52,403,'01   /   Full name')
text(1150,404,'Introduce the collection with its full name. The italic O holds the switch.',20,'DM',ink,True)
rect(0,449,600,301,ink);rect(600,449,350,301,pearl);rect(950,449,250,301,red)
vec('header-reverse',74,551,452);vec('compact-primary',680,530,190);vec('symbol-white',996,502,158)
label(50,711,'Dark surfaces',pearl);label(631,711,'Compact form');label(978,711,'On icon','#FFFFFF')
end()
start(3,'Size and spacing')
text(50,143,'Leave room for the switch.',49)
para(51,192,'Use the slider’s diameter as the minimum clear space on every edge. Keep the O tilted and its track level.',508,20,28)
# diagram follows the display paths
x,y,w=86,343,586
h=w*351/2228;d=w*84/2228
rect(50,286,660,206,pearl)
c.saveState();c.setDash(3,3);c.setLineWidth(.65);c.setStrokeColor(col('#AF9785'))
for x0 in [x-d,x,x+w,x+w+d]:c.line(x0,H-302,x0,H-475)
for y0 in [y-d,y,y+h,y+h+d]:c.line(58,H-y0,701,H-y0)
c.restoreState();vec('wordmark-primary',x,y,w)
c.setFillColor(col(red));c.circle(x-d/2,H-y+d/2,d/2,fill=1,stroke=0)
label(50,529,'Clear space    /    One slider diameter')
para(50,596,'Use the header drawing from 125 to 239 px. For an icon, keep the complete “On” together. The smallest version gives the n extra space.',615,20,28)
for i,(f,t,v,ww) in enumerate([('wordmark-primary','Display','240 px and up',248),('header-primary','Header','125–239 px',160),('compact-primary','Compact','56 px and up',77),('symbol-primary','On icon','48 px and up',48),('micro-primary','Small icon','16–47 px',26)]):
 yy=136+115*i;rule(760,yy-35,390);label(760,yy-9,t);text(1150,yy-9,v,14,'Mono',ink,True);vec(f,760,yy+10,ww)
end()
start(4,'Colour and type')
text(50,140,'Ink, paper and one red accent.',46)
for i,(name,color,fg) in enumerate([('Ink',ink,pearl),('Paper',paper,ink),('Signal red',red,'#FFFFFF'),('Ivory',pearl,ink),('Coral',coral,ink)]):
 x=50+i*220
 rect(x,184,220,166,color)
 if color==paper:
  rule(x,184,220);rule(x,350,220)
 text(x+17,221,name,20,'B',fg);text(x+17,328,color,15,'Mono',fg)
para(50,396,'Use ink and signal red on light surfaces. Use ivory and coral on dark surfaces. Choose a single black or white mark over busy artwork.',1060,20,26)
rule(50,469,1100)
label(50,508,'Custom lettering');label(455,508,'DM Sans   /   Interface');label(870,508,'DM Mono   /   Values')
vec('header-primary',50,556,301);text(455,592,'All toggles',45,'DM');text(870,589,'1×  0.5×  0.25×',27,'Mono')
para(50,651,'Place the supplied outlines. Keep the lettering intact.',319,17,23)
para(455,651,'Use regular for labels and bold for emphasis. Give each toggle its own title face.',353,17,23)
para(870,651,'Reserve fixed-width numerals for measurements and scales.',278,17,23)
end()
start(5,'Motion and controls',ink,pearl)
text(50,145,'Only the dot moves.',50,'DM',pearl)
for i,(offset,lab) in enumerate([(-138,'Start'),(-69,'In motion'),(0,'Rest')]):
 x=54+i*365
 vec('wordmark-reverse',x,236,334,offset)
 label(x,331,lab,coral)
rule(50,383,1100,'#423F39')
para(50,435,'For a standalone motion example, slide the bead across its track in 220 ms. Keep the letters still. Reverse from the current position if the user presses again.',535,20,28,pearl)
para(50,569,'Respect reduced motion by switching instantly. Keep the homepage mark still so the featured toggle has the visitor’s full attention.',535,20,28,pearl)
for i,n in enumerate(['previous','next','fullscreen','restore']):
 x=666+i*127
 if i<2:
  c.setStrokeColor(col('#8C8984'));c.setLineWidth(1.2);c.circle(x+19,H-460,35,stroke=1,fill=0)
 icon(n,x,441,38,pearl)
 label(x-15,532,n,pearl)
para(654,594,'Use thin circles for the two side arrows. Give the four-corner fullscreen icon room to stand alone. Use a target of at least 44 × 44 px.',483,18,25,pearl)
end()
start(6,'On screen')
text(50,145,'One toggle. One signature.',48)
para(50,197,'Set the full name in the upper left. Keep the centre clear for the object and the bottom left for its title.',1000,21,29)
for i,path in enumerate(['d00.png','d01.png']):
 x=50+560*i;obj(path,x,251,540);label(x,622,'Paper Valley   /   '+('Day' if i==0 else 'Night'))
para(50,687,'The desktop layout is locked. Use a 160 px mark at 1440 px wide. The phone layout is still open.',1090,19,25)
end()
start(7,'Applications')
text(50,145,'The slider book.',48)
obj('../art/A-photo.png',50,194,660)
label(50,675,'Concept    /    Paper slider book')
label(775,207,'Sharing artwork')
para(775,257,'The enamel sign and slider book are concept images. Use the flat 1200 × 630 artwork for a crisp social preview.',360,20,28)
obj(root/'05-Sharing/social-reverse.png',775,391,374)
label(775,624,'Social card    /    Reversed')
end()
c.save()
