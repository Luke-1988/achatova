import bpy as b,math,sys,os
from mathutils import Vector
s=b.context.scene
s.render.engine='CYCLES';s.cycles.samples=6;s.cycles.use_denoising=False;s.cycles.max_bounces=3
s.render.resolution_x=1100;s.render.resolution_y=1000;s.render.resolution_percentage=100
s.world.use_nodes=True;s.world.node_tree.nodes['Background'].inputs[0].default_value=(.85,.9,1,1)
s.world.node_tree.nodes['Background'].inputs[1].default_value=.85
s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast'
s.render.film_transparent=True
W='fff9ed';A='649e9a';B='df8059';O='deb580';D='25455a';G='adc4ce';M='f1c56f'
mats={}
def box(x,y,z,w,h,d,c=W,r=0.65,round=False):
 if c not in mats:
  m=b.data.materials.new(c);m.diffuse_color=[(int(c[i:i+2],16)/255)**2.2 for i in (0,2,4)]+[1];mats[c]=m
 loc=((x+w/2)/100,(397-y-h/2)/100,(z+d/2)/100)
 if round:b.ops.mesh.primitive_cylinder_add(vertices=40,location=loc)
 else:b.ops.mesh.primitive_cube_add(location=loc)
 o=b.context.object;o.scale=(w/200,h/200,d/200);o.data.materials.append(mats[c])
 if r:
  for v in o.data.vertices:
   for i in range(3):v.co[i]*=o.scale[i]
  o.scale=(1,1,1);a=o.modifiers.new('edge','BEVEL');a.width=r/100;a.segments=3;a.harden_normals=True
 return o
def cab(x,y,w,h,z=0,H=232,c=W,side=False):
 box(x,y,z,w,h,H)
 for i in range(2):
  if side:box(x+w,y+i*h/2+.5,z+2,2,h/2-1,H-3,c);box(x+w+2,y+h/2-6+i*9,z+H*.47,3,3,3,O)
  else:box(x+i*w/2+.5,y+h,z+2,w/2-1,2,H-3,c);box(x+w/2-6+i*9,y+h+2,z+H*.47,3,3,3,O)
def desk(x,y,w,c):
 box(x,y,70,w,60,3,O)
 for i in [3,w-6]:box(x+i,y,0,3,57,70)
 for i,k in enumerate([D,M,W]):box(x+10,y+12,73+i*3,20,16,3,k)
 box(x+w-24,y+9,73,10,10,12,c,1,True)
 for i in range(5):box(x+w-22+i*1.4,y+14,84,1,1,6+i%3*2,D)
 x+=w/2-18;y+=61
 box(x,y,41,38,36,5,c,2);box(x,y+32,43,38,5,34,c,2)
 for i in [3,31]:
  for j in [3,29]:box(x+i,y+j,0,3,3,41,O)
def bed(x,y,z,w,h,c,side=False,rev=False):
 box(x,y,z,w,h,10,W,4)
 if side:
  box(x+3,y+42,z+9,w-6,h-45,9,c,4);box(x+12,y+6,z+10,w-24,31,11,W,5);box(x+3,y+54,z+18,w-6,13,1,M)
 else:
  box(x+(43 if rev else 3),y+3,z+9,w-46,h-6,9,c,4);box(x+(6 if rev else w-36),y+h*.25,z+10,30,h*.5,11,W,5);box(x+(55 if rev else w-68),y+3,z+18,13,h-6,1,M)
def ladder(x,y):
 for i in [0,38]:box(x+i,y,0,5,7,160)
 for i in range(6):box(x+5,y,19+i*24,33,7,5,O)
for n in [3,5,6]:
 b.ops.object.select_all(action='SELECT');b.ops.object.delete(use_global=False)
 box(-5,-5,-10,403,407,9,D)
 for i in range(22):box(0,i*18.05,-1,393,18,1,['dfbb90','e6c399','eacaa4','e2be94'][i%4],.15)
 box(-5,-5,0,403,5,266,'96b5bc');box(-5,0,0,5,397,266,'ece6d9')
 box(393,0,0,5,185,266,'ece6d9')
 for y in [185,374]:box(393,y,0,5,4,266)
 for z in [1,238,262]:box(393,185,z,5,190,4)
 box(393,279,1,4,3,237)
 box(0,397,0,24,5,15);box(104,397,0,289,5,15);box(24,391,0,80,6,1,D)
 box(116,172,0,164,164,1,'f6dfb4',.2,True);box(122,178,1,152,152,.4,'cc9371',0,True);box(125,181,1.4,146,146,.4,'f5ddaf',0,True)
 if n==4:
  for i in range(4):cab(0,30+i*60,55,60,0,235 if i<2 else 135,G,True)
  for x,y,w,h,c in [(143,0,170,80,A),(313,0,80,165,B)]:
   box(x,y,0,w,h,33);bed(x,y,33,w,h,c,x==313,True)
   for q in [0,1]:
    if x==313:box(x,y+q*(h-4),31,w,4,34)
    else:box(x+q*(w-4),y,31,4,h,34)
 elif n==0:
  for i in range(2):
   x=i*196.45
   for a in [0,189]:
    for q in [0,145]:box(x+a,q,0,7,7,184)
    for z in [140,161,176]:box(x+a,0,z,6,152,7)
   box(x,0,129,196,152,12);bed(x+7,6,141,182,140,[A,B][i],False,i)
   for z in [158,176]:box(x+(0 if not i else 47),148,z,149,4,8)
   ladder(x+(146 if not i else 6),153)
  for i in range(3):cab(0,159+i*60,55,60,0,235 if i<2 else 135,G,True)
  cab(130,342,60,55,0,135,G)
 elif n in [1,2,5,6]:
  for x,c in [(0,A),(289,B)]:
   box(x,0,0,104,4,142);box(x+97,201,0,7,4,142) if x else box(x,201,0,7,4,142);box(x,201,147,104,4,35);box(x,0,147,104,4,35);box(x,0,142,104,205,5)
   bed(x+5,4,147,94,197,c,True)
   for a in [0,100]:box(x+a,0,145,4,74,37);box(x+a,118,145,4,87,37)
   ladder(x+ (102 if x==0 else -5),76) if False else None
   a=x+(101 if x==0 else -4)
   for y in [74,113]:box(a,y,0,7,5,181)
   for z in range(20,142,24):box(a,79,z,7,34,5,O)
   if n<3:desk(0 if not x else 245,138,148,c)
   else:
    old=set(s.objects);desk(0,0,148,c)
    for o in set(s.objects)-old:
     u,v,z=o.location
     o.location=(v-.05,2.77-u,z) if x else (3.97-v,1.29+u,z)
     o.rotation_euler.z=-math.pi/2 if x else math.pi/2
  if n in [1,5]:cab(166,0,60,55,0,190,G)
  else:
   box(121,1,0,150,71,35,A,7);box(121,1,30,150,16,50,A,7)
   for x in [121,257]:box(x,2,23,14,70,37,A,6)
   for x,c in [(141,M),(215,W)]:box(x,17,35,34,14,33,c,6)
  for i in range(n if n<3 else n-4):cab(130+60*i,342,60,55,0,180,G)
 else:
  for x,y,w,h,c in [(223,0,170,80,B),(0,0,80,165,A)]:
   box(x,y,0,w,h,33);bed(x,y,33,w,h,c,x==0)
   for a in [0,1]:box(x+(w-4)*a,y,31,4,h,34) if x else box(x,y+(h-4)*a,31,w,4,34)
  cab(163,0,60,55,0,234,G);cab(0,165,55,60,0,234,A,True)
  for i in range(2):cab(223+i*60,0,60,34,130,62);cab(0,45+i*60,34,60,130,62,W,True);cab(130+i*60,342,60,55,0,133,G)
  for i,c in enumerate([A,B]):
   old=set(s.objects);desk(0,0,90,c)
   for o in set(s.objects)-old:
    x,y,z=o.location
    o.location=(y-.05,2.08-.90*i-x,z);o.rotation_euler.z=-math.pi/2
 b.ops.object.camera_add(location=(3.2,-10,14));cam=b.context.object;s.camera=cam;cam.data.type='ORTHO';cam.data.ortho_scale=6.35
 cam.rotation_euler=(Vector((1.96,2,1.07))-cam.location).to_track_quat('-Z','Y').to_euler()
 for loc,pow in [((4,1,5),380),((1,-2,4),160)]:
  b.ops.object.light_add(type='AREA',location=loc);o=b.context.object;o.data.energy=pow;o.data.size=4;o.rotation_euler=(Vector((2,2,0))-o.location).to_track_quat('-Z','Y').to_euler()
 s.render.filepath=os.path.abspath('alt%d.png'%n);b.ops.render.render(write_still=True)
