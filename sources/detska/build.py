a=open('new.py').read().split('for n in [')[0]
a+="""
s.render.engine='BLENDER_WORKBENCH'
s.display.render_aa='16'
sh=s.display.shading
sh.light='STUDIO';sh.studio_light='paint.sl';sh.color_type='MATERIAL';sh.show_shadows=True;sh.shadow_intensity=.32;sh.show_cavity=True;sh.cavity_type='BOTH';sh.curvature_ridge_factor=.4;sh.curvature_valley_factor=.85;sh.cavity_valley_factor=1.5;sh.cavity_ridge_factor=.25
s.display.matcap_ssao_distance=.28
s.render.resolution_x=s.render.resolution_y=1900
s.view_settings.view_transform='Standard';s.view_settings.look='None'
def table(x,y,w,c,rot):
 old=set(s.objects);desk(0,0,w,c)
 for o in set(s.objects)-old:
  u,v,z=o.location;v=3.97-v
  dx,dy=[(u,v),(-v,u),(-u,-v),(v,-u)][rot]
  o.location=(x/100+dx,3.97-y/100-dy,z);o.rotation_euler.z=-rot*math.pi/2
for n in [1,2,3,4]:
 b.ops.object.select_all(action='SELECT');b.ops.object.delete(use_global=False)
"""
src=open('new.py').read()
a+=src[src.index(' box(-5,-5,-10'):src.index(' if n==4:')]
a+="""
 upper=set()
 if n<4:
  for x,c in [(0,A),(289,B)]:
   for y in [0,201]:box(x,y,0,104,4,142)
   old=set(s.objects)
   box(x,0,142,104,205,5)
   for y in [0,201]:box(x,y,147,104,4,35)
   bed(x+5,4,147,94,197,c,True)
   box(x if not x else x+100,4,147,4,197,35)
   box(x+100 if not x else x,48,147,4,153,35)
   upper.update(set(s.objects)-old)
   k=104 if not x else 282
   for y in [4,43]:box(k,y,0,7,5,182)
   for z in range(20,142,24):box(k,9,z,7,34,5,O)
   if n==1:table(149 if not x else 392,197,148,c,2)
   if n==2:table(1 if not x else 392,200 if not x else 52,148,c,3 if not x else 1)
   if n==3:table(138 if not x else 255,52 if not x else 200,148,c,1 if not x else 3)
  cab(166,0,60,55,0,204,G)
  old=set(s.objects);cab(130,0,60,55,0,180,G)
  for o in set(s.objects)-old:
   x,y,z=o.location;o.location=(3.20-x,3.97-y,z);o.rotation_euler.z=math.pi
 else:
"""
a+=src[src.index('  for x,y,w,h,c in [(223'):src.index('  for i,c in enumerate([A,B]):')].replace('cab(245+i*60,342,60,55,0,133,G)','pass')
a+="""
  cab(92,0,60,55,0,133,G);cab(0,229,55,60,0,133,G,True)
  table(252,396,120,A,2);table(374,396,120,B,2)
 for detail in [False,True]:
  for o in upper:o.hide_render=detail
  b.ops.object.camera_add(location=(1.965,1.98,15) if detail else ((8,-8,15) if n==4 else (3.5,-10,14)))
  cam=b.context.object;s.camera=cam;cam.data.type='ORTHO';cam.data.ortho_scale=4.36 if detail else (7.2 if n==4 else 6.02)
  cam.rotation_euler=(Vector((1.965,1.98,0 if detail else 1.15))-cam.location).to_track_quat('-Z','Y').to_euler()
  s.render.filepath=os.path.abspath('R%d%s.png'%(n,'b' if detail else 'a'));b.ops.render.render(write_still=True)
"""
open('studio.py','w').write(a)
