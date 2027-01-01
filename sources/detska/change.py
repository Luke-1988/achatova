a=open('first.py').read().replace('range(1):','[4,3,5,6,1,2,0]:').replace('samples=10','samples=6').replace('[85,233,262]','[1,238,262]').replace('279,85,4,3,151','279,1,4,3,237').replace("('v%d.png'","('new%d.png'").replace('(4.5,-10,10)','(3.2,-10,14)').replace('6.25','6.35')
a=a.replace(' if n==0:', ''' if n==4:
  for i in range(4):cab(0,30+i*60,55,60,0,235 if i<2 else 135,G,True)
  for x,y,w,h,c in [(143,0,170,80,A),(313,0,80,165,B)]:
   box(x,y,0,w,h,33);bed(x,y,33,w,h,c,x==313,True)
   for q in [0,1]:
    if x==313:box(x,y+q*(h-4),31,w,4,34)
    else:box(x+q*(w-4),y,31,4,h,34)
 elif n==0:''').replace('elif n<3:', 'elif n in [1,2,5,6]:').replace('if n==1:', 'if n in [1,5]:').replace('range(n):','range(n if n<3 else n-4):')
a=a.replace('x,201,0,104,4,182','x,201,0,104,4,142').replace('x,0,0,104,4,182','x,0,0,104,4,142').replace('box(x,0,142','box(x,201,147,104,4,35);box(x,0,147,104,4,35);box(x,0,142')
a=a.replace('   desk(0 if not x else 245,138,148,c)','''   if n<3:desk(0 if not x else 245,138,148,c)
   else:
    old=set(s.objects);desk(0,0,148,c)
    for o in set(s.objects)-old:
     o.location.x=(148 if not x else 393)/100-o.location.x
     o.location.y=3.97+(3.97-1.96)-o.location.y
     o.rotation_euler.z=math.pi''')
a=a.replace('  desk(81,0,81,A);desk(1,229,83,B)','''  for i,c in enumerate([A,B]):
   old=set(s.objects);desk(0,0,90,c)
   for o in set(s.objects)-old:
    x,y,z=o.location
    o.location=(y-.05,2.08-.90*i-x,z);o.rotation_euler.z=-math.pi/2''')
open('new.py','w').write(a)
