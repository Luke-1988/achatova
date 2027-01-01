import bpy as b
from mathutils import Vector
def read(n):
 q=b.data.objects[n]
 return tuple(round(u,5) for row in q.matrix_world for u in row),tuple(round(v,5) for v in q.dimensions),q.data.lens if q.type=='CAMERA' else None
names=['Full-L','From-kitchen','Table 2100 x 900','Peninsula 800','Return 600']
a=[read(n) for n in names]
for n in ['Wall seat','Terrace seat']:
 q=b.data.objects[n];print(n,read(n)[1],max((q.matrix_world@Vector(v)).z for v in q.bound_box))
print('Bench upholstery', [o.name for o in b.context.scene.objects if o.name.startswith('Sage weave')])
b.ops.wm.open_mainfile(filepath=b.path.abspath('//Full-L.blend'))
for n,v in zip(names,a):
 print(n,v==read(n),v[1:])
