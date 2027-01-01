from pathlib import Path
import bpy as b, sys, os, math
from mathutils import Vector
s=b.context.scene
out=Path(sys.argv[sys.argv.index('--')+1]).resolve()
v=Path(b.data.filepath).stem
if v.startswith('L'):
 exec((Path(__file__).parent/'lounge.py').read_text().split('views={')[0])
else:
 if v[0]!='D':v=v[:-2]+'-'+v[-2:]
 if os.getenv('NIGHT'):
  v+='-vecer'
  s.world.node_tree.nodes['Background'].inputs[1].default_value=.045
  for o in s.objects:
   if o.type!='LIGHT':continue
   if o.name in ('Sunlight','day','day.002','day.008'):o.data.energy*=.025
   else:
    o.data.color=(1,.55,.27)
    o.data.energy*=1.6
  s.view_settings.exposure+=.4
cameras=dict(sofa='Seated',vstup='Entry',kuchyna='Kitchen',celok='Wide',jedalen='Dining',terasa='Terrace',salon='Lounge',chodba='DeepHall',hala='Hall',stol='DeepDining',roh='Side',navrat='Return',pevna='Sofa')
def camera(name,x,y,z,u,ty,l,shift=-.06):
 cam=b.data.cameras.new(name)
 q=b.data.objects.new('Unified-'+name,cam)
 s.collection.objects.link(q)
 q.location=x,y,z;q.rotation_euler=Vector((u-x,ty-y,0)).to_track_quat('-Z','Y').to_euler();cam.lens=l;cam.shift_y=shift;cam.sensor_width=36
 return q
cams={k:s.objects.get('Cam-'+val) for k,val in cameras.items()}
if v.startswith('D'):cams['celok'].location.x=-1.29 # clear deepest fireplace enclosure
for name,x,y,a in [('drez',1.275,-.97,135),('sporak',2.47,-1.61,141)]:
 r=math.radians(a)
 cams[name]=camera(name,x,y,1.57,x+math.cos(r),y-math.sin(r),18,-.075)
if v.startswith('L'):cams['sofa']=camera('sofa',-3.61,-2.93,1.14,-3.61,-6.04,21)
cams['krb']=camera('krb',-1.22,-5.24,1.48,-4.12,-4.78,19)
cams['okno']=camera('okno',-1.44,-6.23,1.52,-3.65,-3.4,17)
cams['hlbka']=camera('hlbka',2.45,-2.86,1.54,-3.66,-3.55,20)
s.render.resolution_x=int(os.getenv('WIDTH','1536'));s.render.resolution_y=s.render.resolution_x*5//8
s.render.resolution_percentage=100
s.cycles.samples=int(os.getenv('SPP','8'));s.cycles.max_bounces=5;s.cycles.use_denoising=False;s.cycles.use_adaptive_sampling=False
s.cycles.sample_clamp_indirect=3
s.render.use_persistent_data=True
s.render.image_settings.file_format='PNG'
for name in sys.argv[sys.argv.index('--')+2:]:
 dst=out/(v+'-'+name+'.png')
 if dst.with_suffix('.ready').exists():continue
 assert cams[name],(v,name)
 s.camera=cams[name]
 s.render.filepath=str(dst);b.ops.render.render(write_still=True);dst.with_suffix('.ready').touch()
