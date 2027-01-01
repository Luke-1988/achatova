import bpy as b, os
from mathutils import Vector
s=b.context.scene
q=b.data.objects['Living'];s.camera=q
q.location=(1.34,-2.62,1.58);q.rotation_euler=Vector((-4.55,-1.69,-.39)).to_track_quat('-Z','Y').to_euler();q.data.lens=22
s.cycles.samples=16;s.render.resolution_percentage=85
s.render.filepath=os.path.abspath('Threshold.png');b.ops.render.render(write_still=True)
