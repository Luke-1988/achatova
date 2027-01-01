import bpy as b,math,sys,os
from mathutils import Vector
s=b.context.scene
from pathlib import Path
src=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(src/'scripts'))
from rebuild import box
import random
out=Path(sys.argv[sys.argv.index('--')+1]).resolve()
v=Path(b.data.filepath).stem
night='vecer' in v
random.seed(54)
center=-3.63 if 'L3' in v else -3.60
from mathutils import Matrix
for i,o in enumerate(list(s.objects)):
 if o.name=='white.012':o.hide_render=False
 if 1050<=i<=1103:o.matrix_world=Matrix.Translation((0,-5.385,0))@Matrix.Diagonal((1,-1,1,1))@o.matrix_world
 if 2106<=i<=2258:o.hide_render=True
 if o.name.startswith('Block') and o.location.y>-2.2 and o.location.x<-4.25:o.hide_render=True
 if o.name.startswith('Linen curtain') and o.location.x < -3:o.hide_render=True
 if o.name=='day.002':o.data.energy*=.58
 if o.name=='day.008':o.data.energy*=.5
 if o.name=='day.007':o.data.energy*=.67
 if o.name=='Sunlight':o.data.energy*=.65
box(-5.33,-2.085,0,2.88,.085,2.65)
box(-5.33,-2.17,0,.81,.024,2.65,'Honey oak')
box(-4.52,-2.17,1.04,1.91,.039,1.18,'Smoked oak')
pic=box(-4.5,-2.21,1.06,1.87,.003,1.14)
mat=b.data.materials.new('Landscape');mat.use_nodes=True
nt=mat.node_tree
tex=nt.nodes.new('ShaderNodeTexImage');tex.image=b.data.images.load(str(src/'concepts/print.jpg'))
coord=nt.nodes.new('ShaderNodeTexCoord');sep=nt.nodes.new('ShaderNodeSeparateXYZ');comb=nt.nodes.new('ShaderNodeCombineXYZ')
for a,d in [(coord.outputs[0],sep.inputs[0]),(sep.outputs[0],comb.inputs[0]),(sep.outputs[2],comb.inputs[1]),(comb.outputs[0],tex.inputs[0]),(tex.outputs[0],nt.nodes['Principled BSDF'].inputs[0])]:nt.links.new(a,d)
pic.data.materials[0]=mat
for j in range(3):box(center-.898+j*.6,-5.795,.104,.596,.02,.326)
for j in range(4):
 x=-5.225
 for k in range(random.randint(6,11)):
  w=random.uniform(.024,.06);h=random.uniform(.19,.34)
  book=box(x,-6.11-random.uniform(0,.026),.126+j*.475,w,.22,h)
  book.data.materials[0]=random.choice([m for m in b.data.materials if m.name.startswith('Binding')])
  box(x+.002,-6.105,.171+j*.475,w-.004,.03,.004,'Brass')
  x+=w+.003
box(-4.94,-3.19,.004,2.71,2.34,.012,'Oat')
for j in range(2):box(-1.061,-5.4,1.65+j*.018,.006,.42,.009,'black')
for j in range(3):
 lamp=b.data.lights.new('Dining glow','POINT');lamp.energy=7 if night else 1;lamp.shadow_soft_size=.19;lamp.color=(1,.52,.24)
 ob=b.data.objects.new('Pendant glow',lamp);s.collection.objects.link(ob);ob.location=(-4.48+.85*j,-3.35,1.7)
box(-5.4,.4,0,5.4,.1,2.65)
box(-5.4,.4,0,.1,2.52,2.65)
box(-5.33,-2.16,.0,.013,4.23,.07)
if night:s.view_settings.exposure+=.4
views={'sofa':(-3.61,-2.93,1.14,-3.61,-6.04,21),'vstup':(-1.51,-2.36,1.54,-3.6,-4.43,18),'kuchyna':(.1,-3.08,1.52,-3.66,-3.55,20),'okno':(-1.44,-6.23,1.52,-3.65,-3.4,17),'krb':(-1.22,-5.24,1.48,-4.12,-4.78,19),'terasa':(-2.68,-7.02,1.55,-3.36,-2.8,21)}
s.render.resolution_x=int(os.getenv('WIDTH','1600'));s.render.resolution_y=s.render.resolution_x*5//8
s.cycles.samples=int(os.getenv('SPP','16'));s.cycles.max_bounces=6
s.render.use_persistent_data=True
for name,(x,y,z,u,ty,l) in views.items():
 q=s.camera;q.location=x,y,z;q.rotation_euler=Vector((u-x,ty-y,0)).to_track_quat('-Z','Y').to_euler();q.data.lens=l;q.data.shift_y=-.06;q.data.sensor_width=36
 dst=out/(v+'-'+name+'.png')
 if dst.exists():continue
 s.render.filepath=str(dst);b.ops.render.render(write_still=True);dst.with_suffix('.ready').touch()
