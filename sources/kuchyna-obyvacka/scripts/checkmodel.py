import bpy as b
from mathutils import Vector
for n in ['Table 2400 x 900','Peninsula 800','Return 600','Corner allowance 100']:
 q=b.data.objects[n];print(n,tuple(round(x*1000) for x in q.dimensions),tuple(round(x*1000) for x in q.location))
for n in ['Kitchen','Living','Dining']:
 q=b.data.objects[n];print(n,q.data.lens)
