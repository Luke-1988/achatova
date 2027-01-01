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
 for i in [0,38]:box(x+i,y,0,5,7,186)
 for i in range(7):box(x+5,y,21+i*24,33,7,5,O)

s.render.engine='BLENDER_WORKBENCH'
s.display.render_aa='5'
sh=s.display.shading
sh.light='STUDIO';sh.studio_light='paint.sl';sh.color_type='MATERIAL';sh.show_shadows=True;sh.shadow_intensity=.32;sh.show_cavity=True;sh.cavity_type='BOTH';sh.curvature_ridge_factor=.4;sh.curvature_valley_factor=.85;sh.cavity_valley_factor=1.5;sh.cavity_ridge_factor=.25
s.display.matcap_ssao_distance=.28
s.render.resolution_x=s.render.resolution_y=1900
s.view_settings.view_transform='Standard';s.view_settings.look='None'
def table(x,y,w,c,rot):
 old=set(s.objects);desk(0,0,w,c)
 for o in set(s.objects)-old:
  u,v,z=o.location;v=3.97-v
  dx,dy=[(u,v),(-v,u),(-u,-v),(v,-u)][rot]
  o.location=(x/100+dx,3.97-y/100-dy,z);o.rotation_euler.z=-rot*math.pi/2
for n in [5]:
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

 upper=set()
 if n==5:
  for i in range(2):
   x=i*196.45
   for a in [0,189]:
    for q in [0,145]:box(x+a,q,0,7,7,210)
    for z in [166,187,202]:box(x+a,0,z,6,152,7)
   box(x,0,155,196,152,12);bed(x+7,6,167,182,140,[A,B][i],False,i)
   for z in [184,202]:box(x+(0 if not i else 47),148,z,149,4,8)
   ladder(x+(146 if not i else 6),153)
  for i in range(3):cab(0,159+i*60,55,60,0,235 if i<2 else 135,G,True)

  old=set(s.objects);cab(130,0,60,55,0,135,G)
  for o in set(s.objects)-old:
   x,y,z=o.location;o.location=(3.20-x,3.97-y,z);o.rotation_euler.z=math.pi
  table(8,136,120,A,3);table(385,16,120,B,1)
  for xx in [114,205]:
   for x in [xx,xx+36,xx+72]:box(x,2,0,2,44,55,W)
   box(xx,2,55,74,44,3,O)
   for x in [xx+3,xx+39]:
    for j in range(3):
     box(x,4,2+17*j,32,41,15,[G,W,"cfbb99"][j],1)
     box(x-1,3,16+17*j,34,43,1,W)
 elif n<4:
  for x,c in [(0,A),(289,B)]:
   for y in [0,201]:box(x,y,0,104,4,142)
   old=set(s.objects)
   box(x,0,142,104,205,5)
   for y in [0,201]:box(x,y,147,104,4,35)
   bed(x+5,4,147,94,197,c,True)
   box(x if not x else x+100,4,147,4,197,35)
   box(x+100 if not x else x,48,147,4,153,35)
   upper.update(set(s.objects)-old)
   k=104 if not x else 282
   for y in [4,43]:box(k,y,0,7,5,182)
   for z in range(20,142,24):box(k,9,z,7,34,5,O)
   if n==1:table(149 if not x else 392,197,148,c,2)
   if n==2:table(1 if not x else 392,200 if not x else 52,148,c,3 if not x else 1)
   if n==3:table(138 if not x else 255,52 if not x else 200,148,c,1 if not x else 3)
  cab(166,0,60,55,0,204,G)
  old=set(s.objects);cab(130,0,60,55,0,180,G)
  for o in set(s.objects)-old:
   x,y,z=o.location;o.location=(3.20-x,3.97-y,z);o.rotation_euler.z=math.pi
 else:
  for x,y,w,h,c in [(223,0,170,80,B),(0,0,80,165,A)]:
   box(x,y,0,w,h,33);bed(x,y,33,w,h,c,x==0)
   for a in [0,1]:box(x+(w-4)*a,y,31,4,h,34) if x else box(x,y+(h-4)*a,31,w,4,34)
  cab(163,0,60,55,0,234,G);cab(0,165,55,60,0,234,A,True)
  for i in range(2):cab(223+i*60,0,60,34,130,62);cab(0,45+i*60,34,60,130,62,W,True);pass

  cab(92,0,60,55,0,133,G);cab(0,229,55,60,0,133,G,True)
  table(252,396,120,A,2);table(374,396,120,B,2)
 box(0,397,15,393,5,251,W);box(24,393,0,80,4,207,W);box(94,388,97,5,5,4,D)
 for detail in ([False,True] if n==5 else [True]):
  for o in upper:o.hide_render=False
  b.ops.object.camera_add(location=(1.965,1.98,15) if detail else ((8,-8,15) if n==4 else (3.5,-10,14)))
  cam=b.context.object;s.camera=cam;cam.data.type='ORTHO';cam.data.ortho_scale=4.36 if detail else (7.2 if n==4 else 6.02)
  cam.rotation_euler=(Vector((1.965,1.98,0 if detail else 1.15))-cam.location).to_track_quat('-Z','Y').to_euler()
  cam.location=(1.18,.79,1.58)
  cam.rotation_euler=(Vector((1.88,2.95,1.10))-cam.location).to_track_quat('-Z','Y').to_euler()
  cam.data.type='PERSP';cam.data.lens=13;cam.data.clip_start=.02

  if detail:
   cam.location=(3.27,1.09,1.58)
   cam.rotation_euler=(Vector((1.3,1.68,1.04))-cam.location).to_track_quat('-Z','Y').to_euler()
  s.render.resolution_x=960;s.render.resolution_y=720;s.render.filepath=os.path.abspath('short4%d%d.png'%(n,detail));b.ops.render.render(write_still=True)
