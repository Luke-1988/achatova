exec(open(__file__.replace('kitchen.py','draw.py')).read().split('for key,rows')[0])
for key,title in zip('linka dub stol lavica priehlady koncepty podorysy dub-test kamera-test proces'.split(),['Kuchynská linka','Dub','Šesť stoličiek','Lavica L','Priehľady','Koncepty','Pôdorysy','Dub · archív','Kamery · archív','Proces']):
 svg=['<svg xmlns="http://www.w3.org/2000/svg" width="3200" height="2000" viewBox="-1400 -760 9600 6000">']
 rect(-1400,-760,8200,5240,paper)
 text(-1070,-499,'ACHÁTOVÁ  4     /     KUCHYŇA A JEDÁLEŇ',144,teal,bold=True)
 text(7800,-499,'PÔDORYS    /    mm',148,teal,'end',True)
 rect(0,0,3450,4930,'#efede6')
 for r in [(0,-70,3450,0),(-75,0,0,2105),(-750,1855,0,2105),(3450,-70,3530,5010),(-750,4930,3450,5010)]:rect(*r,ink)
 rect(-300,4930,1600,5010,'#88bdc2');rect(500,-70,1900,0,'#88bdc2')
 for r in [(0,0,3450,600),(2850,600,3450,2000),(1950,2000,3450,2600)]:rect(*r,'#d4ddd9',ink)
 for y in range(600,2400,600):rect(115,y,715,y+600,oak,ink)
 rect(-740,2130,115,2400,oak,ink)
 rect(1020,98,1530,518,paper,ink,47);rect(2895,1310,3405,1900,ink)
 text(1275,344,'Drez',117,teal,'middle');text(3150,1640,'Varenie',107,paper,'middle')
 dim(0,-242,3450,-242,ink);dim(3870,0,3870,4930,ink)
 dim(715,1110,2850,1110);dim(715,2240,1950,2240)
 text(2700,2350,'1500 × 600',133,ink,'middle',True)
 text(650,5180,'POSUVNÉ DVERE  /  1900',123,teal,'middle',True)
 if key=='lavica':
  rect(1700,2600,3450,3120,'#8dad9f',ink);rect(2930,3120,3450,3980,'#8dad9f',ink)
  x,y,w=570,3080,2400;seats=[(a,4220) for a in [940,1680,2420]]
 elif key=='stol':
  x,y,w=500,3315,2100;seats=[(a,b) for a in (1070,2030) for b in (3075,4455)]+[(260,3765),(2840,3765)]
 else:
  x,y,w=1050,3320,2400;seats=[(a,b) for a in range(1350,3200,600) for b in (3195,4345)]
 for a,b in seats:rect(a-230,b-220,a+230,b+220,'#87a89b',ink,78)
 rect(x,y,x+w,y+900,oak,ink,40)
 text(x+w/2,y+500,str(w)+' × 900',147,ink,'middle',True)
 dim(100,2600,100,y);dim(100,y+900,100,4930)
 text(4500,160,title,265,ink,bold=True)
 text(4500,455,'Referenčný návrh témy v mm',154,teal,bold=True)
 for j,(label,val) in enumerate([('Šírka pri okne',3450),('Hĺbka miestnosti',4930),('Odstup liniek',2135),('Priechod pri polostrove',1235),('Stôl',str(w)+' × 900'),('Polostrov – doska stola',y-2600),('Doska stola – terasa',4930-y-900)]):
  py=990+j*380
  line(4500,py-247,7800,py-247,'#cad6cc')
  text(4500,py,label,145);text(7800,py,val,150,ink,'end',True)
 for j,s in enumerate(['Kóty sa vzťahujú na zobrazený návrh.','Staršie štúdie v téme sa môžu líšiť.','Odstupy stola sú merané po jeho hranu,','bez odpočítania stoličiek a lavice.','Pred výrobou priestor zamerať.']):text(4500,3890+j*222,s,132,muted)
 (src/'svg'/(key+'.svg')).write_text(''.join(svg)+'</svg>')
