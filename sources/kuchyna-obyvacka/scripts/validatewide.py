import bpy as b, os, hashlib, array
def geom():
 result={}
 for ob in b.context.scene.objects:
  if ob.type!='MESH':continue
  ar=array.array('f',[0])*(3*len(ob.data.vertices))
  ob.data.vertices.foreach_get('co',ar)
  result[ob.name]=(hashlib.sha256(ar.tobytes()).hexdigest(),tuple(u for row in ob.matrix_world for u in row))
 return result
a=geom()
b.ops.wm.open_mainfile(filepath=os.path.abspath('Oak-bench.blend'))
aa=geom()
print(len(a),len(aa),a==aa)
