from PIL import Image,ImageDraw,ImageFont
im=Image.new('RGB',(2940,2240),'#faf9f5')
d=ImageDraw.Draw(im)
X=Y=0
ink='#203747'
def p(x,y):return (round(2*(X+x)),round(2*(Y+y)))
def t(x,y,s,n=16,b=False,c=ink):
 d.text(p(x,y),s,c,ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans'+('-Bold' if b else '')+'.ttf',2*n),anchor='mm')
def l(a,b,c=ink,w=3):d.line([p(*a),p(*b)],c,w*2)
def r(x,y,w,h,s='',k=0):
 d.rounded_rectangle([p(x,y),p(x+w,y+h)],9,['#b6d6ef','#ffdda3','#afe1ce','#e6cef4','white'][k],ink,3)
 if s:t(x+w/2,y+h/2,s,14,True)
def beds(x,y,w,h,right=True):
 r(x,y,w,h)
 if w>h:r(x+(w-34 if right else 6),y+h*.2,28,h*.6,'',4)
 else:r(x+w*.2,y+6,w*.6,28,'',4)
def pl(y):
 for i in range(3 if j==2 else 4):r(2,y+60*i,54,59,'V' if i<2 else 'N',1)
t(735,32,'Detská izba   /   392,9 × 397,3 cm',28,True)
for i,s in enumerate(['Posteľ','Skriňa','Stôl','Sedačka']):
 r(455+i*155,58,24,18,'',i);t(520+i*155,67,s)
for j,title in enumerate(['Rozmery v cm','Dnes  ·  4 × PLATSA','1   STORÅ  ·  čelami k sebe','2A   SMÅSTAD  ·  skrine','2B   SMÅSTAD  ·  sedačka','3   Nízke postele podľa IKEA']):
 X=49+j%3*490;Y=143+j//3*504
 t(196,-31,title,21,True)
 r(0,0,393,397,'',4)
 for a,b in [((0,0),(393,0)),((0,0),(0,397)),((393,0),(393,185)),((393,375),(393,397)),((0,397),(24,397)),((104,397),(393,397))]:l(a,b,ink,5)
 l((393,185),(393,375),'#0087ab',7)
 t(393,416,'okno',15,True,'#0087ab')
 l((24,397),(24,317))
 import math
 d.line([p(24+80*math.sin(i/100),397-80*math.cos(i/100)) for i in range(158)],'#84909b',3)
 t(64,416,'vstup',15,True)
 if j==0:
  for x,y,s in [(196,25,'392,9'),(46,195,'397,3'),(350,92,'184,9'),(336,280,'≈ 189,8'),(353,384,'22,6'),(67,380,'80,5'),(245,378,'288,6')]:t(x,y,s,17)
 if j==1:
  pl(30);beds(145,3,165,78);beds(311,3,78,165);t(113,81,'vysoké');t(113,205,'nižšie')
 if j==2:
  for i in range(2):
   beds(3+i*194,3,193,152,i==0);t(79+i*234,80,'STORÅ',18,True)
  pl(156);r(130,339,60,55,'N',1)
 if j in [3,4]:
  for x in [3,286]:beds(x,3,104,207);t(x+52,75,'SMÅSTAD',14,True)
  l((394,185),(394,210),'#d34a29',7)
  for x in [4,247]:r(x,138,142,67,'stôl',2)
  if j==3:r(166,3,60,55,'S',1)
  else:r(121,3,150,75,'sedačka',3)
  r(130,339,60,55,'S',1)
  if j==4:r(190,339,60,55,'S',1)
 if j==5:
  beds(224,3,165,78);beds(3,3,78,165)
  r(163,3,60,55,'V',1);r(3,169,55,60,'V',1)
  r(82,3,80,54,'stôl',2);r(3,230,55,80,'stôl',2)
  for x in [235,295]:r(x,339,60,55,'N',1)
  for i in range(2):
   r(224+60*i,3,59,32,'+',1);r(3,49+60*i,32,59,'+',1)
X=Y=0
t(735,1090,'V  vysoká PLATSA     •     N  nižšia PLATSA     •     S  skriňa     •     +  závesná skrinka nad posteľou     •     Nábytok je zakreslený orientačne.',17)
im.save('podorys-L.png')
im.resize((735,560)).save('test.png')
