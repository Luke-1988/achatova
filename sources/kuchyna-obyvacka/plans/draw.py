"""Generate millimetre plans from Blender bounds. All coordinates in mm."""
import json,re,math
from pathlib import Path
src=Path(__file__).resolve().parent
data=json.loads((src/'bounds.json').read_text())
ink='#183932';oak='#d6ac7d';paper='#fbfaf6';rust='#ad4929';teal='#146a64';muted='#526e67'
def rect(x,y,X,Y,color,stroke='none',r=0):
 svg.append(f'<rect x="{x}" y="{y}" width="{X-x}" height="{Y-y}" rx="{r}" fill="{color}" stroke="{stroke}" stroke-width="8"/>')
def text(x,y,val,size=115,color=ink,align='start',bold=False,rot=0):
 svg.append(f'<text x="{x}" y="{y}" transform="rotate({rot} {x} {y})" font-family="DejaVu Sans" font-size="{size}" fill="{color}" text-anchor="{align}" font-weight="{700 if bold else 400}">{val}</text>')
def line(x,y,X,Y,col=ink,w=8,dash=''):
 svg.append(f'<path d="M{x} {y}L{X} {Y}" stroke="{col}" stroke-width="{w}" stroke-dasharray="{dash or "none"}"/>')
def dim(x,y,X,Y,col=rust):
 vert=x==X
 line(x,y,X,Y,col,10)
 for a,b in [(x,y),(X,Y)]:line(a-32,b+32,a+32,b-32,col,11)
 dx,dy=(x+X)/2,(y+Y)/2
 w,h=(86,201) if vert else (202,86)
 rect(dx-w,dy-h,dx+w,dy+h,paper,r=14)
 text(dx,dy+37 if not vert else dy,round(math.hypot(X-x,Y-y)),116,col,'middle',True,-90 if vert else 0)
def bbox(rows):
 return (min(r[2] for r in rows),min(r[3] for r in rows),max(r[5] for r in rows),max(r[6] for r in rows))
def size(box):return f'{box[2]-box[0]} × {box[3]-box[1]}'
def mark(x,y,s,c):
 svg.append(f'<circle cx="{x}" cy="{y}" r="88" fill="{c}" stroke="{paper}" stroke-width="9"/>')
 text(x,y+36,s,105,'white','middle',True)
# D retains the sofa, table, screen and fireplace of A.
for base in ('L3','L6'):
 data[base+'-D-den']=data[base+'-A-den']
for key,rows in data.items():
 ld=key in ('L3-D-den','L6-D-den')
 isL=key.startswith('L');isD=key.startswith('D')
 code=key.split('-den')[0] if isL or isD else key[:-2]+'-'+key[-2:]
 title=code.replace('A-','A1-') if code.startswith('A-') else code
 svg=['<svg xmlns="http://www.w3.org/2000/svg" width="3200" height="2000" viewBox="-650 -860 9600 6000">']
 rect(-650,-860,8950,5140,paper)
 text(-315,-526,'ACHÁTOVÁ  4     /     OBÝVAČKA',133,teal,bold=True)
 text(8560,-516,'PÔDORYS     /     mm',136,teal,'end',True)
 line(-315,-398,8560,-398,'#c7d4cb')
 rect(0,0,4680,4325,'#f1efe6')
 for x,y,X,Y in [(0,-78,2940,0),(-78,-78,0,4403),(0,4325,1840,4403),(4140,4325,4760,4403),(4680,2739,4760,4325),(4280,3925,4680,4325),(4580,-250,4800,0),(4680,2739,5140,2825)]:rect(x,y,X,Y,ink)
 rect(1840,4330,4140,4397,'#81b5be')
 line(2990,4325,2990,4403)
 rect(4590,0,5120,295,oak)
 rect(2940,-70,3437,0,oak)
 text(4010,-255,'CHODBA',91,teal,'middle',True)
 text(4900,1650,'KUCHYŇA',100,teal,'middle',True,-90)
 text(2990,4575,'TERASA   /   2300',106,teal,'middle',True)
 dim(3437,-118,4580,-118)
 dim(-305,0,-305,4325,ink);dim(0,4830,4680,4830,ink)
 for y in (0,4325):line(-358,y,-110,y,muted,5)
 for x in (0,4680):line(x,4450,x,4870,muted,5)
 if key[0]=='A':rect(0,4075,1840,4325,oak)
 if key[0] in 'BDK':rect(0,0,2940,200,oak)
 if key[0] in 'DK':
  rect(0,200,30,4325,oak);rect(*bbox([r for r in rows if r[0]=='Return.003']),oak)
 if key[0]=='I':
  rect(0,0,250,625,oak);rect(0,2825,250,4325,oak)
 if ld:
  rect(250,4297,1840,4325,oak)
  rect(0,1230,250,4298,'#fff',ink)
  for yy in (1870,2465,3200,3795):rect(0,yy,250,yy+18,ink)
  dim(0,2350,250,2350)
  text(165,3460,'KNIŽNICA',98,ink,'middle',True,-90)
 elif isL:rect(70,3970,750,4310,oak)
 sofa=[r for r in rows if r[0].startswith('Moss upholstery')]
 sx,sy,sX,sY=bbox(sofa)
 for r in sofa:
  if r[4]<300:rect(*bbox([r]),'#a8c9b9' if r[4]<200 else '#699387',ink,37)
 if ld:
  for xx in (5,250):line(xx,90,xx,1230,rust,10,'30 20')
  for yy in (90,1230):line(5,yy,250,yy,rust,10,'30 20')
  dim(250,3550,800 if key.startswith('L3') else 830,3550)
 table=bbox([r for r in rows if r[0]=='Oak coffee table'])
 a,b,c,d=table
 svg.append(f'<ellipse cx="{(a+c)/2}" cy="{(b+d)/2}" rx="{(c-a)/2}" ry="{(d-b)/2}" fill="{oak}" stroke="#926b47" stroke-width="10"/>')
 if isD or isL:
  tv=bbox([r for r in rows if r[0].startswith('Block') and r[1] in ('black','black.002') and max(r[5]-r[2],r[6]-r[3])>1400])
  cabinet=bbox([r for r in rows if r[0].startswith('Block') and r[4] in (150,152) and r[1] in ('Return.001','white.001')]) if isD else (tv[0]-119,3690,tv[0]+1681,4120)
  if ld:cabinet=(tv[0]-119,3694,tv[0]+1681,4010)
  fireplace=bbox([r for r in rows if r[0].startswith('Block') and r[4]==0 and r[1]=='white.001' and 3900<r[2]<4400 and r[3]>1300])
  rect(*fireplace,'#bd7154',ink)
  mark((fireplace[0]+fireplace[2])/2,(fireplace[1]+fireplace[3])/2,4,rust)
  if isD:rect(4470,1425,4530,3920,'#dbbf9d')
  if '-C-' in key:rect(tv[0]-40,3990,tv[2]+40,4026,ink)
 else:
  tv=bbox([r for r in rows if re.fullmatch('TV[0-9]+',r[0])])
  cabinet=bbox([r for r in rows if r[0]==('Return.010' if key.startswith('K') else 'Return.003')])
 rect(*cabinet,oak,ink)
 if key.startswith('A2'):
  for i in range(45):rect(3160,723+i*44,3220,751+i*44,ink)
 rect(*tv,ink)
 x,y,X,Y=tv
 if isL:eye=(1720,825);tx,ty=(x+X)/2,y
 else:
  eye=next((r[2],r[3]) for r in rows if r[0]=='Cam-Seated')
  tx,ty=(X if key.startswith('I') else x),(y+Y)/2
 distance=round(math.dist(eye,(tx,ty)))
 line(*eye,tx,ty,teal,14,'42 20')
 mark(*eye,1,teal);mark(tx,ty,2,ink);mark((a+c)/2,(b+d)/2,3,'#765431')
 svg.append(f'<path d="M3290 4325 A850 850 0 0 1 4140 3475" stroke="{rust}" stroke-dasharray="30 22" fill="none" stroke-width="10"/>')
 line(4140,4325,4140,3475,rust,14)
 text(3770,4150,'90°',105,rust,'middle',True)
 if isD:gap=(1425-295);dim(4050,295,4050,1425)
 elif key.startswith('K'):
  start=1475 if key[1]=='3' else 1450
  gap=start-295;dim(4350,295,4350,start)
 elif key.startswith('A'):gap=cabinet[0]-sX;dim(sX,715,cabinet[0],715)
 elif key.startswith('B'):gap=cabinet[1]-200;dim(2750,200,2750,cabinet[1]);dim(sX,2860,cabinet[0],2860)
 elif key.startswith('I'):gap=4325-sY;dim(2240,sY,2240,4325)
 else:gap=4580-sX;dim(sX,795,4580,795)
 line(5260,-175,5260,4880,'#c7d4cb')
 text(5540,160,title,278,ink,bold=True)
 text(5540,410,'Rozmery modelu v milimetroch',122,muted)
 entries=[('01   Sedačka',size((sx,sy,sX,sY))),('02   TV · šírka s rámom',str(max(X-x,Y-y))),('03   Konferenčný stolík',size(table))]
 if isD or isL:entries.append(('04   Obostavba krbu',size(fireplace)))
 entries+=[('Skrinka pod TV',size(cabinet)),('Oči – stred TV',str(distance)),('Chodba · otvor','1143'),('Priestor pri terase' if key.startswith('I') else 'Priechod v kóte',str(gap))]
 if key.startswith('A2'):entries.append(('Lamely · šírka','1964'))
 if key.startswith('B'):entries.append(('Sedačka – skrinka',str(cabinet[0]-sX)))
 if ld:
  entries += [('Knižnica · d × h','4208 × 250'),('Dub · š × h','1590 × 28')]
 for j,(label,val) in enumerate(entries):
  py=790+(285 if ld else 340)*j
  line(5540,py-218,8550,py-218,'#ced8ce',5)
  text(5540,py,label,129);text(8550,py,val,137,ink,'end',True)
 text(5540,3670,'DRÁHA DVERÍ   /   850 mm',112,rust,bold=True)
 text(5540,3890,'Kolízia s krbom pri 90°.' if key.startswith('D4-R') else 'Krídlo a pánty overiť na mieste.',124,rust)
 text(5540,4290,'Nad opierkou · 1140 × 250 mm' if ld else 'Rekonštrukcia podľa modelu.' if isL or isD else 'Návrhová geometria.',126,ink,bold=True)
 text(5540,4500,'Spodná hrana 740 · vôľa 112 mm' if ld else 'Kóty sú zaokrúhlené na 1 mm.',119,muted)
 if ld:
  chaise=min(r[2] for r in sofa if r[6]>1500)
  text(5540,4700,f'Leňoška – police min. {chaise-250} mm',119,rust)
 else:text(5540,4700,'Pred výrobou priestor zamerať.',119,muted)
 text(5540,4900,'Zamerať. Odstupy krbu neoverené.' if ld else 'Bez overenia požiarnych odstupov.',119,muted)
 svg.append('</svg>')
 (src/'svg'/(code+'.svg')).write_text(''.join(svg))
