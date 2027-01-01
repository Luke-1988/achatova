import bpy as b, os,math
from mathutils import Vector
s=b.context.scene
cams=[]
for name,x,y,angle,lens in [('Sink',1.33,.97,98,19),('Hob',2.48,1.63,126,19),('Entry',1.38,2.52,145,19),('Peninsula',1.89,2.79,162,25),('Counter',2.46,1.03,116,18)]:
 q=s.camera.copy();q.data=s.camera.data.copy();q.name=name;s.collection.objects.link(q)
 q.location=(x,-y,1.57);a=math.radians(angle);q.rotation_euler=Vector((math.cos(a),-math.sin(a),0)).to_track_quat('-Z','Y').to_euler()
 q.data.lens=lens;q.data.shift_y=-.075;cams.append(q)
s.render.resolution_x=1440;s.render.resolution_y=900
s.render.resolution_percentage=28;s.cycles.samples=2
for cam in cams:
 s.camera=cam;s.render.filepath=os.path.abspath('rev-'+cam.name+'.png');b.ops.render.render(write_still=True)
