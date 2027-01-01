import bpy as b
for q in b.context.scene.objects:
 if q.name.startswith('Table') or (q.name.startswith('fabric') and q.location.x>0 and q.location.z>.6):
  print(q.name,[round(j*100) for j in q.location],[round(j*100) for j in q.dimensions])
