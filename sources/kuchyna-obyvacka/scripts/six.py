import bpy as b, os, math
from mathutils import Vector
from mathutils import Matrix
s=b.context.scene
base=open('L.py').read()
exec(base[base.index('def mat'):base.index('box(-5.6')])
exec(base[base.index('def rod'):base.index('for i in range(3):\n y=.6')])
for q in list(s.objects):
 x,y,z=q.location;y=-y
 if .42<x<3.449 and 2.5999<y<4.96 and .002<z<2.646 and q.type in ['MESH','LIGHT'] and not (y>=4.94 and x==1.52):
  b.data.objects.remove(q,do_unlink=True)
b.context.view_layer.update()
for ob in s.objects:
 if ob.type=='CAMERA':ob.hide_render=True
s.cycles.samples=13;s.render.resolution_percentage=85
cam=s.camera;cam.location=(-1.33,-2.83,1.76);cam.rotation_euler=Vector((3.45,-1.03,-.74)).to_track_quat('-Z','Y').to_euler();cam.data.lens=25
exec(base[base.index('sage='):base.index('for x,y,W,D')])
exec(base[base.index('def chair'):base.index('for x in [.94')])
def makechair(x,y,angle):
 old=set(s.objects);chair(0,0);b.context.view_layer.update()
 for obj in set(s.objects)-old:obj.matrix_world=Matrix.Translation((x,-y,0))@Matrix.Rotation(math.radians(angle),4,'Z')@obj.matrix_world
old=set(s.objects)
for bench in [True,False]:
 name='Terrace-L' if bench else 'Six-chairs'
 X,Y=(.87,3.55) if bench else (.50,3.315)
 cx=X+1.05;cy=Y+.45
 if bench:
  for x,y,W,D in [(1.65,4.41,1.80,.52),(2.93,3.55,.52,.86)]:
   box(x+.025,y+.025,0,W-.05,D-.05,.09,g)
   box(x,y,.09,W,D,.287,o,.012)
   box(x,y,.378,W,D,.082,sage,.034)
  box(1.65,4.86,.46,1.73,.07,.45,sage,.032)
  box(3.38,3.55,.46,.07,1.38,.45,sage,.032)
 box(X,Y,.71,2.1,.9,.05,o,.009).name='Table 2100 x 900'
 for x in [cx-.48,cx+.48]:
  box(x-.17,cy-.28,.006,.34,.56,.024,k,.008)
  rod((x,-cy,.03),(x,-cy,.71),.079,k)
 makechair(X-.24,cy,-90)
 if not bench:makechair(X+2.34,cy,90)
 for x in [cx-.43,cx+.43]:
  makechair(x,Y-.24,180)
  if not bench:makechair(x,Y+1.14,0)
 for x,y in [(X+.18,cy),(X+1.92,cy),(cx-.43,Y+.19),(cx+.43,Y+.19),((1.97 if bench else cx-.43),Y+.71),((2.58 if bench else cx+.43),Y+.71)]:
  rod((x,-y,.761),(x,-y,.764),.144,sand)
  rod((x,-y,.764),(x,-y,.777),.115,w)
 for x in [cx-.45,cx+.45]:
  rod((x,-cy,1.79),(x,-cy,2.65),.004,k)
  rod((x,-cy,2.62),(x,-cy,2.65),.067,k)
  rod((x,-cy,1.73),(x,-cy,1.81),.026,k)
  b.ops.mesh.primitive_uv_sphere_add(radius=.048,location=(x,-cy,1.7));b.context.object.data.materials.append(h)
  def pt(i,R,z):return (x+R*math.cos(i*math.pi/3),-cy+R*math.sin(i*math.pi/3),z)
  for i in range(6):
   for j in [i,i+1]:
    rod(pt(i,.025,1.79),pt(j,.127,1.66),.0025,k);rod(pt(i,.127,1.66),pt(j+.5,.083,1.55),.0025,k)
   rod(pt(i+.5,.083,1.55),pt(i+1.5,.083,1.55),.0025,k)
  light(x,cy,1.59,x,cy,.76,9,.19,(1,.69,.43))
 s.render.filepath=os.path.abspath(name+'.png')
 b.ops.wm.save_as_mainfile(filepath=os.path.abspath(name+'.blend'))
 b.ops.render.render(write_still=True)
 for q in set(s.objects)-old:b.data.objects.remove(q,do_unlink=True)
