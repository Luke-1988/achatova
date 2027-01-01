from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor
import fitz
c=Canvas('fire.pdf',pagesize=(760,520))
ink='#233934'; rust='#ad4823'; oak='#cf9e70'
def r(x,y,w,h,k):
 c.setFillColor(HexColor(k));c.rect(x,y,w,h,fill=1,stroke=0)
def t(x,y,s,n=10,k=ink,b=False):
 c.setFillColor(HexColor(k));c.setFont('Helvetica-Bold' if b else 'Helvetica',n);c.drawString(x,y,s)
r(0,0,760,520,'#faf8f3')
t(25,483,'Achátová    /    Wood fire beside the TV',22,ink,1)
t(25,462,'Same scale from the sofa    /    70" LG at 110 cm centre height    /    All dimensions in cm')
for i,(a,w) in enumerate([(147.5,220),(145,200)]):
 x=25+365*i
 t(x,429,['K3    /    Shift left 27.5 cm','K6    /    Shift left 15 cm'][i],14,ink,1)
 t(x,411,f'Oak panel   {w} to 170      /      Cabinet   200 to 160')
 c.saveState();c.translate(x-112,170);c.scale(1.02,.92)
 r(110,0,322.5,245,'#eae6de')
 r(110,0,35,212,'#d7cdbf')
 r(145,0,170,245,'#9b7959')
 for j in range(28):r(145+6.1*j,0,3.8,245,oak)
 r(151.9,64.65,156.2,90.7,'#151817');r(155,68,150,84,'#293030')
 r(150,10,160,29,'#fffdf9');r(150,39,160,3,oak)
 for j in (203,257):r(j,10,1,29,'#d1cbc2')
 r(327.5,0,105,245,'#fffefb')
 for h in (211,222):r(352,h,56,2,ink)
 r(327.5,37,85,58,'#24221f');r(330,41,78,50,'#483430')
 for j,h in enumerate([15,27,19,37,24,17]):
  p=c.beginPath();u=337+j*11;p.moveTo(u-7,44);p.lineTo(u+3,44+h);p.lineTo(u+9,44);p.close();c.setFillColor(HexColor('#ed9347'));c.drawPath(p,fill=1,stroke=0)
 r(324,30,108.5,7,'#b9a493');r(357,8,42,13,'#c7c3bd')
 r(110,-2,322.5,2,ink)
 old=a+w/2
 c.setDash(4,3);c.setStrokeColor(HexColor('#ec7844'));c.rect(old-78.1,64.65,156.2,90.7);c.setDash()
 t(218,105,'70"',15,'#ffffff',1)
 t(160,182,'170 oak',12,ink,1);t(339,182,'105 surround',11,ink,1)
 c.restoreState()
t(25,148,'Orange dashes show the original TV position. The fireplace wraps around the left corner, as in the sample house.',10,rust,1)
t(25,118,'Plan detail   /   K6',12,ink,1)
r(25,40,287.5,6,ink);r(25,46,170,6,oak);r(30,52,160,33,'#d4c3ac')
r(207.5,46,105,50,'#e2dad0');r(272.5,46,40,40,'#a8a296');r(207.5,46,3,50,ink);r(207.5,93,85,3,ink)
r(312,100,2,36,'#6c9395');r(227.5,100,85,1,'#6c9395')
t(65,65,'160 cabinet');t(219,66,'Fire');t(276,65,'Flue',9);t(223,108,'Open terrace door',9)
t(350,114,'The terrace door is the limiting detail',13,ink,1)
t(350,92,'A 50 cm deep surround leaves only 4 cm to the modelled door.')
t(350,76,'The 12.5 cm strip beside the oak is a design allowance.')
t(350,60,'Verify the swing, flue, insert depth and fire clearances on site.')
t(25,15,'CONCEPT ONLY    /    The 105 × 50 cm footprint includes the chimney. No insert has been selected.',9,rust,1)
c.save();d=fitz.open('fire.pdf');d[0].get_pixmap(matrix=fitz.Matrix(2.5,2.5)).save('Fireplace.png')
