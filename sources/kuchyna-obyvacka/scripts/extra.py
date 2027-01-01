import bpy as b, os
from mathutils import Vector
s=b.context.scene
b.ops.object.camera_add(location=(1.34,-2.62,1.6));q=b.context.object;q.name='Priechod';q.rotation_euler=Vector((-4.55,-1.69,-.47)).to_track_quat('-Z','Y').to_euler();q.data.lens=22;s.camera=q
s.render.filepath=os.path.abspath('Priechod.png');b.ops.wm.save_as_mainfile(filepath=os.path.abspath('Achatova.blend'));b.ops.render.render(write_still=True)
