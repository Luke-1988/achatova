import bpy as b
from mathutils import Vector
s=b.context.scene
for q in s.objects:
 if q.type=='MESH' and (q.name.startswith('Table') or q.name.startswith('Sage') or (q.name.startswith('fabric') and q.location.x>0)):
  pts=[q.matrix_world@Vector(v) for v in q.bound_box]
  print(q.name,tuple(round(1000*v) for v in q.dimensions), round(-1000*min(v.y for v in pts)),round(4930+1000*min(v.y for v in pts)))
