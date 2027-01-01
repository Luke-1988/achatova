import bpy as b, os, struct
from mathutils import Vector
for v in 'ACD':
 b.ops.wm.open_mainfile(filepath=os.path.abspath('../Achatova-'+v+'.blend'))
 s=b.context.scene;dg=b.context.evaluated_depsgraph_get()
 with open(v+'.cam','w') as f:
  for n in ['Dvere','Stred','Bojler']:
   cam=b.data.objects[n];c=cam.matrix_world
   tr,br,bl,tl=[c.to_3x3()@x for x in cam.data.view_frame(scene=s)]
   print(*c.translation,*tl,*(tr-tl),*(bl-tl),file=f)
 with open(v+'.geo','wb') as f:
  open(v+'.items','w').close()
  for ob in s.objects:
   if ob.type not in ['MESH','FONT'] or ob.hide_render or all(x.hide_render for x in ob.users_collection):continue
   e=ob.evaluated_get(dg);mesh=e.to_mesh();mesh.calc_loop_triangles()
   mat=ob.active_material.name;mx=e.matrix_world
   verts=[mx@p.co for p in mesh.vertices];norms=[mx.to_3x3()@n.vector for n in mesh.corner_normals]
   bbox=[mx@Vector(p) for p in e.bound_box];ctr=(bbox[0]+bbox[6])/2;dim=bbox[6]-bbox[0]
   print(ob.name,mat,*(round(x,4) for x in [*ctr,*dim]),file=open(v+'.items','a'))
   f.write(struct.pack('32s6fI',mat.encode(),*ctr,*dim,len(mesh.loop_triangles)))
   for t in mesh.loop_triangles:f.write(struct.pack('18f',*(a for i in t.vertices for a in verts[i]),*(a for i in t.loops for a in norms[i])))
   e.to_mesh_clear()
