from PIL import Image,ImageDraw,ImageFont
im=Image.new('RGB',(2020,1160),'#faf9f5');d=ImageDraw.Draw(im);k='#203748';g='#c0dfce';b='#c3deef';r='#a44225'
def t(x,y,s,n=23,c=k,a='mm'):
 d.text((x,y),s,font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',n),fill=c,anchor=a)
t(55,60,'Technická miestnosť   /   Pohľad od dverí',46,k,'lm')
t(55,127,'Spoločná horná hrana  +229,5 cm     •     vysoký korpus 220 cm na 9,5 cm sokli',30,r,'lm')
for i in range(3):
 x=68+i*665
 def p(u,v):return x+3*u,940.5-3*v
 def box(u,v,w,h,col,s=''):
  d.rectangle([p(u,v+h),p(u+w,v)],col,k,3)
  if s:t(*p(u+w/2,v+h/2),s)
 def machine(u,v,s):
  box(u,v,60,85,b);t(*p(u+30,v+74),s)
  d.ellipse([p(u+9,v+56),p(u+51,v+14)],'white',k,4)
 t(x+275,209,['A / B    Veža vľavo','C    Veža v strede','D    Vedľa seba'][i],32)
 if i:
  box(0,0,60,9.5,'#dddcd6');box(0,9.5,60,220,g,'220 cm')
 if i<2:
  u=62*i;machine(u,0,'práčka');machine(u,88,'sušička');box(u,189.5,60,40,g,'40 cm')
  for u in ([124] if i else [64,124]):
   box(u,149.5,60,80,g,'80 cm');box(u,0,60,9.5,'#dddcd6')
   for v,h in [(8,30),(38,30),(68,20)]:box(u,v+1.5,60,h,'#f4d29e')
   box(u,89.5,60,2,k)
 else:
  for u,s in [(62,'práčka'),(124,'sušička')]:
   machine(u,0,s)
   for v in (89.5,169.5):box(u,v,60,80 if v<160 else 60,g,"80 cm" if v<160 else "60 cm")
  box(61,87,124,2,k)
 d.line([p(-4,0),p(188,0)],k,4)
 t(x+275,990,['Nad vežou ostáva 16,5 cm voľných.','Nad vežou ostáva 16,5 cm voľných.','Doska 89 cm • medzera 5 mm'][i],22)
d.line((35,251,1985,251),r,4)
t(55,1080,'Spodná hrana hornej lišty 223,5 cm   •   A a C doska 91,5 cm   •   D samostatná doska 89 cm   •   veža odhadom 173 cm',25,k,'lm')
im.save('Technicka-v4.png');im.resize((808,464)).save('check.png')
