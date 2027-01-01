import bpy as b, os
from mathutils import Vector
s=b.context.scene
for q in s.objects:
 x,y,z=q.location;y=-y
 if q.type!='MESH':continue
 if abs(x-2.55)<.001 and abs(y-4.67)<.001 and z<.46 or abs(x-2.515)<.001 and abs(y-4.895)<.001:
  for v in q.data.vertices:
   if v.co.x<0:v.co.x-=.78
  print('terrace',q.name)
 if abs(x-3.19)<.001 and abs(y-3.98)<.001 and z<.46 or abs(x-3.415)<.001 and abs(y-4.24)<.001:
  for v in q.data.vertices:
   if v.co.y>0:v.co.y+=.95
  print('wall',q.name)
 if abs(y-4.26)<.001 and z>.75 and z<.8:
  if abs(x-1.97)<.001:q.location.x=1.49
  if abs(x-2.58)<.001:q.location.x=2.35
b.context.view_layer.update()
for q in s.objects:
 if q.name.startswith('Sage') or q.name.startswith('Table'):print(q.name,tuple(round(100*i,1) for i in q.dimensions))
s.cycles.samples=16
cams=[]
for name,pos,target,lens in [('Full-L',(-1.33,2.83,1.76),(2.12,3.86,1.02),25),('From-kitchen',(1.13,1.90,1.64),(1.99,4.52,.98),20)]:
 cam=s.camera.copy();cam.data=cam.data.copy();s.collection.objects.link(cam);cam.name=name;cam.location=(pos[0],-pos[1],pos[2]);cam.rotation_euler=(Vector((target[0],-target[1],target[2]))-cam.location).to_track_quat('-Z','Y').to_euler();cam.data.lens=lens;cams.append(cam)
s.camera=cams[0];b.ops.wm.save_as_mainfile(filepath=os.path.abspath('Full-L.blend'))
for cam in cams:
 s.camera=cam;s.render.filepath=os.path.abspath(cam.name+'.png');b.ops.render.render(write_still=True)
