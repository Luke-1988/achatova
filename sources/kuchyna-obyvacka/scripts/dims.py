from PIL import Image,ImageDraw,ImageFont
im=Image.new('RGB',(1530,1800),'#faf9f5');d=ImageDraw.Draw(im)
c='#203237';t='#006d69';o='#e0bc90';s='#deded7';b='#9f4126'
def p(x,y):return round(276+.294*x),round(210+.294*y)
def line(a,e,k=c,w=3):d.line((p(*a),p(*e)),k,w)
def rect(x,y,X,Y,f=s,k=c):d.rectangle([p(x,y),p(x+X,y+Y)],fill=f,outline=k,width=2)
def label(x,y,msg,size=24,k=c,bold=False):
 d.text(p(x,y),msg,font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans'+('-Bold' if bold else '')+'.ttf',size),anchor='mm',fill=k)
def dim(x,y,X,Y,msg,dx=0,dy=-65,k=t):
 line((x,y),(X,Y),k,4)
 for u,v in [(x,y),(X,Y)]:
  line((u-24,v+24),(u+24,v-24),k,4)
 label((x+X)/2+dx,(y+Y)/2+dy,msg,26,k,True)
label(1620,-515,'Kitchen & dining   /   Dimension check',47,c,True)
label(1620,-330,'All dimensions in mm   •   Window at top, terrace at bottom',25,t)
rect(0,-95,3450,95,c);rect(500,-95,1400,95,'#b9dbe4');rect(-115,0,115,2105,c);rect(-750,1855,750,250,c);rect(3450,-95,105,5125,c)
rect(-750,4930,450,100,c);rect(1600,4930,1850,100,c);rect(-300,4930,1900,100,'#b9dbe4')
rect(0,0,3450,600);rect(2850,600,600,1400)
rect(1020,98,510,420,'white');label(1275,300,'Sink')
rect(1575,0,600,600);label(1875,300,'Dishwasher',22)
rect(2895,1310,510,590,c);label(3150,1610,'Hob',22,'white')
rect(0,600,115,1800,'#b49069')
for i,name in enumerate(['Fridge','Ovens','Tall unit']):
 rect(115,600+i*600,600,600,o);label(415,900+i*600,name,22)
rect(-740,2130,855,270,o);label(-312,2265,'Shelving',21)
for x,W in [(1950,800),(2750,100),(2850,600)]:
 rect(x,2000,W,600,'#bc9270' if W==100 else s)
 if W>100:label(x+W/2,2300,str(W))
label(2700,1840,'100',20,b);line((2760,1880),(2800,2080),b)
dim(715,1110,2850,1110,'2,135')
dim(715,2250,1950,2250,'1,235')
dim(1950,2730,3450,2730,'1,500',0,70)
for i in range(4):
 for j in [-1,1]:
  x=1350+600*i;y=3770+575*j
  rect(x-230,y-220,460,440,'#a4b8b2');rect(x-225,y+j*198-38,450,76,'#55736e')
rect(1050,3320,2400,900,o)
label(2250,3770,'2,400 × 900',36,c,True)
for y,Y,msg in [(2600,3320,'720'),(3320,4220,'900'),(4220,4930,'710')]:
 dim(3720,y,3720,Y,msg,220,0,b)
 for j in (y,Y):line((3450,j),(3770,j),b,2)
line((-300,4930),(-300,4080),t,6);d.arc([p(-1150,4080),p(550,5780)],270,360,t,3)
label(150,3970,'Door swing',21,t)
label(640,5150,'Terrace opening   1,900',22,t)
label(-340,3220,'Living room',23,t,True)
label(1630,5310,'Model dimensions only. Verify the 115 mm offset and door swing on site.',23,c)
im.save('Clearances.png')
