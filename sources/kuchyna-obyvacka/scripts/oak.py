import bpy as b, math,random,os
from mathutils import Vector
from math import sin,cos,pi
s=b.context.scene
random.seed(432)
base=open('L.py').read()
exec(base[base.index('def mat'):base.index('box(-5.6')])
def wood(name,scale,shade=1):
 m=mat(name,(.4,.2,.1));n=m.node_tree.nodes;wires=m.node_tree.links
 def connect(x,y):wires.new(x,y)
 v=n.new('ShaderNodeVectorMath');v.operation='MULTIPLY';v.inputs[1].default_value=scale
 connect(n.new('ShaderNodeTexCoord').outputs['Object'],v.inputs[0])
 a=n.new('ShaderNodeTexNoise');a.inputs['Scale'].default_value=3.0;a.inputs['Detail'].default_value=4;a.inputs['Roughness'].default_value=.62;a.inputs['Distortion'].default_value=.18
 connect(v.outputs[0],a.inputs[0])
 ramp=n.new('ShaderNodeValToRGB');connect(a.outputs[0],ramp.inputs[0])
 for i,(l,col) in enumerate([(.21,(.13,.052,.014)),(.42,(.32,.143,.044)),(.49,(.425,.209,.081)),(.58,(.50,.28,.122)),(.74,(.59,.36,.19))]):
  e=ramp.color_ramp.elements[i] if i<2 else ramp.color_ramp.elements.new(l)
  e.position=l;e.color=(*[x*shade for x in col],1)
 p=n.get('Principled BSDF');connect(ramp.outputs[0],p.inputs[0]);p.inputs['Roughness'].default_value=.39
 bump=n.new('ShaderNodeBump');bump.inputs['Strength'].default_value=.23;bump.inputs['Distance'].default_value=.00045
 connect(a.outputs[0],bump.inputs['Height']);connect(bump.outputs[0],p.inputs['Normal'])
 return m
vertical=[wood('Honey oak',(24,25,1.1),f) for f in [.8,.9,.98,1,1.09]]
hor=wood('Long grain',(1.0,26,22));side=wood('Return',(23,1.2,21));dark=mat('Shadow gap',(.023,.014,.009));tab=wood('Table oak',(1.2,22,18),.84)
chair=wood('Smoked oak',(18,19,1),.072)
def assign(q,m):q.data.materials[0]=m
for q in list(s.objects):
 if q.type!='MESH':continue
 x,y,z=q.location;y=-y
 if q.name.startswith('Sage weave') or q.name in ['oak.009','oak.010']:
  b.data.objects.remove(q,do_unlink=True);continue
 if q.name.startswith('Table'):assign(q,tab)
 if q.name.startswith('fabric') and x>0:
  assign(q,chair)
  for mod in q.modifiers:mod.width=.009
 if q.name.startswith('oak') and x<0 and 2<y<2.5:assign(q,vertical[1])
 if .9<x<3 and 3.58<y<4.4 and .760<z<.784 and q.dimensions.x>.2:b.data.objects.remove(q,do_unlink=True)
def panel(x,y,z,length,H,alongx,depth=.016):
 count=round(length/.044)
 step=length/count
 for j in range(count):
  u=j*step+.0045
  box(x+(u if alongx else 0),y+(0 if alongx else u),z,step-.009 if alongx else depth,depth if alongx else step-.009,H,random.choice(vertical),.0017)
box(.888,4.428,.09,2.562,.502,.337,dark)
box(2.948,2.60,.09,.502,1.83,.337,dark)
panel(.888,4.41,.092,2.042,.332,True);panel(.87,4.41,.092,.52,.332,False)
panel(2.93,2.60,.092,1.81,.332,False)
box(.87,4.41,.427,2.58,.52,.033,hor,.004).name='Terrace seat'
box(2.93,2.6,.427,.52,1.809,.033,side,.004).name='Wall seat'
box(.87,4.877,.46,2.58,.053,.445,dark)
box(3.397,2.60,.46,.053,2.277,.445,dark)
panel(.87,4.86,.46,2.51,.44,True);panel(3.38,2.6,.46,2.26,.44,False)
box(.87,4.86,.9,2.58,.07,.01,hor,.002)
box(3.38,2.60,.9,.07,2.26,.01,side,.002)
box(.87,4.877,.46,.012,.053,.44,vertical[3],.002)
def mesh(name,verts,faces,m):
 geo=b.data.meshes.new(name);geo.from_pydata(verts,[],faces);q=b.data.objects.new(name,geo);s.collection.objects.link(q);geo.materials.append(m)
 for poly in geo.polygons:poly.use_smooth=True
 return q
def lathe(x,y,z,profile,m):
 vs=[];fs=[];N=64
 for i,(r,h) in enumerate(profile):
  for j in range(N):
   u=2*pi*j/N;vs.append((x+r*cos(u),-y+r*sin(u),z+h))
   if i:
    l=i*N+j;g=i*N+(j+1)%N;fs.append((l-N,g-N,g,l))
 return mesh('Stoneware',vs,fs,m)
porcelain=mat('Ivory glaze',(.8,.765,.667));porcelain.node_tree.nodes.get('Principled BSDF').inputs['Roughness'].default_value=.24
linen=mat('Sage linen',(.14,.19,.146));steel=mat('Satin steel',(.57,.56,.52));steel.node_tree.nodes.get('Principled BSDF').inputs['Metallic'].default_value=.9
for x,y,axis in [(1.49,3.74,0),(2.35,3.74,0),(1.49,4.26,0),(2.35,4.26,0),(1.05,4,1),(2.79,4,1)]:
 lathe(x,y,.76,[(0,.002),(.062,0),(.09,.004),(.124,.016),(.127,.021),(.124,.022),(.096,.012),(.073,.008),(0,.008)],porcelain)
 box(x-.05,y-.083,.782,.1,.166,.006,linen,.002)
 for dx in [-.15,.15]:
  if axis:box(x-.088,y+dx,.761,.176,.013,.005,steel,.002)
  else:box(x+dx,y-.088,.761,.013,.176,.005,steel,.002)
vase=mat('Warm clay',(.53,.415,.29))
lathe(1.92,4,.76,[(0,.001),(.055,.001),(.078,.042),(.077,.095),(.04,.137),(.027,.155),(.027,.18),(.022,.18),(.02,.14)],vase)
leaves=[mat('Leaves',v) for v in [(.045,.109,.032),(.137,.203,.06),(.081,.138,.047),(.22,.28,.1)]]
def shoot(a,e,r,m):
 d=e-a;u=d.orthogonal().normalized()*r;v=d.normalized().cross(u)
 vs=[p+u*cos(j*pi/3)+v*sin(j*pi/3) for p in (a,e) for j in range(6)]
 mesh('Twig',vs,[(j,(j+1)%6,6+(j+1)%6,6+j) for j in range(6)],m)
def sprigs(center,n,R,size):
 vs=[];fs=[]
 for j in range(n):
  a=center+Vector([random.uniform(-1,1) for _ in range(3)])*R
  direction=Vector((random.uniform(-1,1),random.uniform(-1,1),random.uniform(-.5,1))).normalized()*size
  u=direction.orthogonal().normalized()*size*.23
  i=len(vs);vs.extend([a,a+.47*direction+u,a+.53*direction+Vector((0,0,.1*size)),a+.47*direction-u,a+direction])
  fs.extend([(i,i+1,i+2,i+3),(i+1,i+4,i+3,i+2)])
 q=mesh('Foliage',vs,fs,leaves[0])
 for m in leaves[1:]:q.data.materials.append(m)
 for face in q.data.polygons:face.material_index=random.randrange(4)
for i in range(7):
 start=Vector((1.92,-4,.918));end=start+Vector((random.uniform(-.16,.16),random.uniform(-.10,.10),random.uniform(.13,.33)))
 shoot(start,end,.0016,leaves[0])
 for j in range(4):sprigs(start.lerp(end,.48+.17*j),3,.008,.052)
for i in range(30):
 x=-5+i*.35
 for j in range(4):sprigs(Vector((x,-9.6+random.uniform(-.5,.5),.18+j*.39)),135,.39,.17)
for i in range(25):sprigs(Vector((random.uniform(-5,-1),-13,random.uniform(1.8,3.5))),140,.8,.28)
d=b.data.lights.new('Sunlight','SUN');d.energy=3.3;d.angle=.105;d.color=(1,.832,.635)
sun=b.data.objects.new('Sunlight',d);s.collection.objects.link(sun);sun.rotation_euler=Vector((.93,1,-.62)).to_track_quat('-Z','Y').to_euler()
s.world.node_tree.nodes['Background'].inputs[1].default_value=1.65
s.view_settings.exposure=-.87;s.view_settings.look='AgX - Medium High Contrast'
s.cycles.samples=30;s.cycles.max_bounces=4;s.cycles.sample_clamp_indirect=3;s.render.resolution_percentage=100
s.camera=b.data.objects['Full-L']
b.ops.wm.save_as_mainfile(filepath=os.path.abspath('Oak-bench.blend'))
for n,out in [('Full-L','Oak-dining'),('From-kitchen','Oak-kitchen')]:
 s.camera=b.data.objects[n];s.render.filepath=os.path.abspath(out+'.png');b.ops.render.render(write_still=True)
