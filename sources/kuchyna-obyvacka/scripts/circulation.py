from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor
import fitz,math
c=Canvas('cir.pdf',pagesize=(1150,651))
dark='#213635';green='#006d65';red='#b34221';oak='#d6ae81';paper='#faf8f3'
def col(k):c.setFillColor(HexColor(k))
def box(x,y,w,h,k):
 col(k);c.rect(x,651-y-h,w,h,fill=1,stroke=0)
def line(x,y,u,v,k=dark,w=1):
 c.setStrokeColor(HexColor(k));c.setLineWidth(w);c.line(x,651-y,u,651-v)
def label(x,y,s,n=11,k=dark,m=False):
 col(k);c.setFont('Helvetica-Bold' if m else 'Helvetica',n);c.drawString(x,651-y,s)
box(0,0,1150,651,paper)
label(23,34,'Achátová    /    Wood fire and circulation',24,dark,1)
label(23,57,'Dimensions in cm   /   468 × 432.5 room   /   70" TV   /   Same scale throughout   /   Green shows furniture gaps. Orange marks the fireplace and door constraints.',12)
for i in range(3):
 X=23+i*377
 label(X,91,['A    K3   /   Corner insert','B    K6   /   Corner insert','C    K6   /   Freestanding stove'][i],16,dark,1)
 label(X,111,['TV 27.5 left of sofa centre','TV 15 left of sofa centre','TV centred, shorter offset cabinet'][i],12)
 c.saveState();c.translate(X,651-157-.68*651);c.scale(.68,.68)
 def dim(x,y,u,v,s):
  line(x,y,u,v,green,1.8)
  for a,b in [(x,y),(u,v)]:line(a-4,b+4,a+4,b-4,green,1.8)
  a=(x+u)/2;b=(y+v)/2
  box(a-len(s)*5-2,b-10,len(s)*10+4,20,'#ffffff');label(a-len(s)*5,b+6,s,17,green,1)
 box(0,0,468,432.5,'#ffffff')
 for a in [(0,-6,294,6),(-6,0,6,438),(0,432.5,184,6),(414,432.5,60,6),(468,274,6,160),(458,-24,25,24)]:box(*a,dark)
 box(184,432.5,230,6,'#7eb9bf');box(294,-6,49.7,6,oak);box(459,0,57,29.5,oak)
 box(0,0,294,20,oak);label(96,15,'Library',15)
 box(0,20,3,412.5,oak)
 y=75 if i else 102.5
 box(3,y,37,340 if i else 310,oak)
 for a in [(45,y,105,340 if i else 310),(45,y,186,114)]+([(45,301,186,114)] if i else []):box(*a,'#b4c9bf')
 label(69,255,'Sofa',17,dark,1)
 b=245 if i else 294.5;w=31 if i else 34;h=31 if i else 54
 col('#e5c7a6');c.ellipse(227-w,651-b-h,227+w,651-b+h,fill=1,stroke=0)
 box(466,145,6,170 if i<2 else 135,oak);box(431,150,33,160 if i<2 else 130,oak)
 tv=245 if i==2 else 230
 box(460,tv-78.1,5,156.2,dark)
 label(399,216,'TV',16)
 dim(343.7,-19,458,-19,'114.3');label(261,-14,'Hall',16)
 dim(469,29.5,469,145,'115.5');label(365,65,'Kitchen',16)
 dim(123,20,123,y,'55' if i else '82.5')
 dim(231,170,431,170,'200')
 dim(150,b,227-w,b,'46' if i else '43')
 dim(227+w,b,431,b,'173' if i else '170')
 if i<2:
  box(418,327.5,50,105,'#f1b799');line(418,327.5,418,410,red,4);line(418,327.5,464,327.5,red,4)
 else:
  box(420,346,32.5,41,dark);line(420,346,420,387,red,4)
 box(428,392.5,40,40,'#8e8276');label(432,416,'Flue',15,'#ffffff')
 c.setDash(4,3);c.setStrokeColor(HexColor('#528e99'));c.setLineWidth(2);c.arc(329,651-517.5,499,651-347.5,90,90);c.setDash()
 line(414,347.5,414,432.5,'#528e99',3)
 c.setDash(3,3);line(329,395,329,432.5,green);c.setDash();dim(231 if i else 150,395,329,395,'98' if i else '179')
 label(324,370,'6 gap' if i==2 else '4 gap',16,red,1);line(377,365,416,350,red,1.6)
 label(225,461,'Terrace',17)
 c.restoreState()
 for j,s in enumerate([['105 × 50 surround including chimney','12.5 to oak   /   17.5 to cabinet','Widest route past the sofa and to the terrace.'],['105 × 50 surround including chimney','12.5 to oak   /   17.5 to cabinet','Second chaise narrows the terrace approach.'],['41 × 32.5 stove body only','66 to oak   /   22.9 to TV along wall axis','Flue route and rear clearance unresolved.']][i]):
  label(X,495+j*19,s,12,red if j==1 else dark,j==0)
line(22,556,1128,556,'#cabca9')
label(23,580,'Reading the plan',14,dark,1)
label(23,601,'The dashed arc is the 85 cm door swing. The 179 / 98 dimension runs to its leftmost limit. The 200 dimension runs from chaise to cabinet at the marked section.',12)
label(23,623,'Concept only. Door gaps exclude handles and trim. No fire safety zones, hearth extensions or flue fittings are included. Check the installed appliance before construction.',12,red)
c.save();d=fitz.open('cir.pdf');d[0].get_pixmap(matrix=fitz.Matrix(2,2)).save('Fireplace-plans.png')
