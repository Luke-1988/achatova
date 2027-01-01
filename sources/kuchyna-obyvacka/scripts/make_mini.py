s=open('sofa.py').read().splitlines()
o=[]
for n,l in enumerate(s,1):
 if n==3:o.append("""from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
for f in ['DV','DVB']:pdfmetrics.registerFont(TTFont(f,'/usr/share/fonts/truetype/dejavu/DejaVuSans'+('-Bold' if f=='DVB' else '')+'.ttf'))""")
 if n in [20,21,23,24,25,26,60,61,62,63,64,65,66,71,72,73,74,75,87,88,89,92,93,94,95,96,98,99,100,101]:continue
 if n==22:o.append("""t(26,39,'Achátová    /    Malý vstavaný krb na drevo',25,D,1)
t(26,63,'Pohľad zo sedačky a pôdorys v cm    /    Červená čiara ukazuje konflikt s pôvodným krídlom otvoreným na 90°.',14,R,1)""")
 if n==27:o.append(""" Y=90+515*i;eye=[257.5,245][i];a=[140,127][i];screen=[144,156.2][i];m=(a+286)/2;f=328+6*i
 t(26,Y+18,['C    K3   /   TV 65" a svetlá obostavba','D    K6   /   TV 70" a kamenná obostavba'][i],19,D,1)
 t(803,Y+18,'PÔDORYS    /    chodba 114,3',14,G,1)""")
 if n==67:o.append(""" top(310,295,.1,158,97,'#c7c1b6')
 face(420,f-10,0,68,263,['#fffbf3','#b7ab99'][i]);side(420,f-10,0,48,263,'#b1a697')
 for z in [14,194]:
  for j in range(5):face(419,f+2,z+j*3,44,1.8,D)
 face(419,f,39,48,55,'#252526');face(418,f+5,48,38,39,'#171514')
 for j,h in enumerate([20,28,21,32,20]):
  u=f+10+j*7;path([v(417,u-4,51),v(417,u+2,51+h),v(417,u+5,51)],'#eb9039','#d76c30')""")
 if n==76:o.append(""" dim(dx(286),dx(f),Y+117,str(f-286))
 t(dx(29.5)+5,Y+96,'Kuchyňa',11,G,1)
 t(dx(a)+10,Y+96,'TV stena',11,G,1)
 t(29,Y+445,'Čelo vložky 48 × 55    /    Obostavba 68 × 48 v pôdoryse    /    Stred TV vo výške 110',13,D,1)
 t(29,Y+469,['Od rámu vložky po rovinu terasy 56,5 cm. Od hrany TV po rám vložky 43 cm.','Od rámu vložky po rovinu terasy 50,5 cm. Od hrany TV po rám vložky 49,4 cm.'][i],12)""")
 if n==90:o.append(""" box(300,f,120,48,'#f9d6b8');box(420,f-10,48,68,'#b9ad9e');box(420,f,5,48,D);box(428,392.5,40,40,'#887b6e')
 txt(350,f+29,'120',D);txt(96,eye,'Sedačka');txt(133,(20+u)/2+5,['82,5','55'][i],G)
 txt(430,(a+29.5)/2+4,['110,5','97,5'][i],G)
 box(411,347.5,3,85,R)
 c.setDash(2,2);c.setStrokeColor(HexColor(R));c.arc(X+329*s,1230-Z-517.5*s,X+499*s,1230-Z-347.5*s,90,90);c.setDash()""")
 if n==97:o.append(""" txt(300,460,'Terasa',G)
 t(803,Y+400,'Pôvodné krídlo je len 6 cm od obostavby.',12,R,1)
 t(803,Y+424,'Oranžová plocha je čelný pás s dĺžkou 120 cm.',11)
 t(803,Y+447,'Oba návrhy počítajú so zmenou otvárania.',11)
 t(803,Y+469,'Komín je vpravo dole. Dymovod nie je zakreslený.',11)""")
 if l.startswith('c.save();'):o.append("""t(26,1141,'Contura i1    /    Návrh na preverenie kachliarom',15,D,1)
t(26,1165,'Rozmery obostavby sú návrhové. Predpokladom je nehorľavá podlaha, čelné vetranie a priestor pri krbe bez závesov.',12)
t(26,1187,'Kóty nad TV sú pôdorysné. Posledná kóta vedie od okraja TV steny po rám vložky. Výška očí 110 cm, strop odhadom 265 cm.',12)
t(26,1209,'Overiť treba sálanie na sklo, rám a TV, napojenie komína, prívod vzduchu a skladbu obostavby. Toto nie je realizačný výkres.',12,R,1)""")
 o.append(l.replace('Helvetica-Bold','DVB').replace('Helvetica','DV').replace('Sofa-fireplace','Mini-krb').replace('Kitchen','Kuchyňa'))
open('mini.py','w').write('\n'.join(o))
