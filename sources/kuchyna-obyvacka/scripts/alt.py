import bpy as b, os, math
from mathutils import Vector
s=b.context.scene
def camera(name,x,y,z,angle,lens,shift):
 q=s.camera.copy();q.data=s.camera.data.copy();q.name=name;s.collection.objects.link(q)
 q.location=(x,-y,z);q.rotation_euler=Vector((1,math.tan(math.radians(angle)),0)).to_track_quat('-Z','Y').to_euler()
 q.data.lens=lens;q.data.shift_y=shift;s.camera=q
 s.render.filepath=os.path.abspath(name+'.png')
def render():
 b.ops.render.render(write_still=True)
s.render.resolution_x=1600;s.render.resolution_y=1000
s.render.resolution_percentage=28;s.cycles.samples=2
camera('testD',.62,5.23,1.58,63,16.5,-.05);render()
camera('testE',.05,4.87,1.56,53,16,-.058);render()
camera('testF',1.50,4.85,1.63,74,14,-.045);render()
