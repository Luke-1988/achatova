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
s.render.resolution_percentage=100;s.cycles.samples=24
camera('Living-room-wide',-1.45,4.76,1.56,33,18,-.037)
first=s.camera
camera('Terrace-angle',1.56,4.88,1.52,71,14.5,-.025)
second=s.camera
s.camera=first
s.render.filepath='//Living-room-wide.png'
b.ops.wm.save_as_mainfile(filepath=os.path.abspath('Oak-wide.blend'))
s.camera=second
s.render.filepath=os.path.abspath('Terrace-angle.png')
render()
