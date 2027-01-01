import bpy as b, math as m, os,sys
from mathutils import Vector
b.ops.wm.read_factory_settings(use_empty=True)
print("started",flush=True)
old=b.ops._BPyOpsSubModOp._view_layer_update
b.ops._BPyOpsSubModOp._view_layer_update=lambda context:None
sc=b.context.scene;sc.render.engine='CYCLES';sc.cycles.samples=6;sc.cycles.max_bounces=1;sc.cycles.diffuse_bounces=0;sc.cycles.glossy_bounces=1;sc.cycles.sample_clamp_indirect=1.5;sc.cycles.use_denoising=False
sc.render.resolution_percentage=100
sc.world=b.data.worlds.new('Sky');sc.world.use_nodes=True;sc.world.node_tree.nodes.get('Background').inputs[0].default_value=(.85,.94,1,1)
sc.view_settings.view_transform='AgX';sc.view_settings.exposure=-.25
def mat(n,c,rough=.44,met=0,emit=0):
 a=b.data.materials.new(n);a.use_nodes=True;a.cycles.emission_sampling='NONE';u=a.node_tree.nodes.get('Principled BSDF');u.inputs['Base Color'].default_value=(*c,1);u.inputs['Roughness'].default_value=rough;u.inputs['Metallic'].default_value=met
 if not emit:emit=.235*(1-met)
 if emit:u.inputs['Emission Color'].default_value=(*c,1);u.inputs['Emission Strength'].default_value=emit
 return a
def grain(n,c1,c2,s):
 a=mat(n,c1);nt=a.node_tree;new=nt.nodes.new;link=nt.links.new
 co=new('ShaderNodeTexCoord');v=new('ShaderNodeVectorMath');v.operation='MULTIPLY';v.inputs[1].default_value=s;link(co.outputs['Generated'],v.inputs[0]);f=new('ShaderNodeTexNoise');f.inputs['Detail'].default_value=5;link(v.outputs[0],f.inputs[0]);r=new('ShaderNodeValToRGB');r.color_ramp.elements[0].color=(*c1,1);r.color_ramp.elements[1].color=(*c2,1);link(f.outputs[0],r.inputs[0]);link(r.outputs[0],nt.nodes['Principled BSDF'].inputs[0]);return a
wall=mat('Omietka',(.79,.76,.71));cab=mat('Biela',(.86,.84,.79),.32);white=mat('Lak',(.88,.9,.91),.22);black=mat('Rubber',(.016,.018,.02));steel=mat('Inox',(.54,.56,.58),.24,.86);glass=mat('Glass',(.022,.032,.042),.1,.38);oak=grain('Dub',(.24,.1,.036),(.86,.59,.32),(1,29,2));tile=grain('Stone',(.055,.052,.045),(.26,.25,.24),(2,2,2));light=mat('LED',(1,.89,.73),emit=6);sky=mat('Daylight',(.7,.87,1),emit=3);red=mat('ventil',(.48,.025,.01));grey=mat('Grout',(.28,.27,.25))
def P(x,y,z):return Vector((x/100,-y/100,z/100))
def finish(o,a,r=0):
 o.data.materials.append(a);o.name=a.name
 if r:
  f=o.modifiers.new('Radius','BEVEL');f.width=r/100;f.segments=3;f.harden_normals=True
 return o
def box(x,y,z,w,d,h,a=wall,r=.08):
 b.ops.mesh.primitive_cube_add(size=1,location=P(x+w/2,y+d/2,z+h/2));o=b.context.object
 for v in o.data.vertices:v.co.x*=w/100;v.co.y*=d/100;v.co.z*=h/100
 return finish(o,a,r)
def rod(p,q,r,a,bev=.04):
 p=P(*p);q=P(*q);b.ops.mesh.primitive_cylinder_add(vertices=64,radius=r/100,depth=(q-p).length,location=(p+q)/2);o=b.context.object;o.rotation_euler=(q-p).to_track_quat('Z','Y').to_euler()
 for f in o.data.polygons:f.use_smooth=len(f.vertices)==4
 return finish(o,a,bev)
def txt(x,y,z,t,h,a):
 b.ops.object.text_add(location=P(x,y,z),rotation=(m.pi/2,0,0));o=b.context.object;o.data.body=t;o.data.size=h/100;o.data.align_x='CENTER';o.data.align_y='CENTER';finish(o,a)
def lamp(x,y,z,w,power,col,aim):
 b.ops.object.light_add(type='AREA',location=P(x,y,z));o=b.context.object;o.data.shape='DISK';o.data.size=w/100;o.data.energy=power;o.data.color=col;o.rotation_euler=(P(*aim)-o.location).to_track_quat('-Z','Y').to_euler()
H=270;W=185;L=282.5;O=96.9;wy=49;ww=70;sill=155;wh=60
box(-140,-12,0,340,12,H);box(-140,0,H,340,300,10);box(-140,0,-4,340,300,3.8,grey)
for i in range(-3,4):
 for j in range(5):box(2+i*60,j*60,-.2,59.72,59.72,.2,tile,.05)
box(-12,O,0,12,L-O,H);box(-140,0,0,12,O,H);box(-128,O,0,116,12,H)
box(0,L,0,W,10,H)
for y,z,d,h in [(0,0,wy,H),(wy+ww,0,L-wy-ww,H),(wy,0,ww,sill),(wy,sill+wh,ww,H-wh-sill)]:box(W,y,z,24,d,h)
box(W-3,wy-1,sill-2,20,ww+2,2,cab);box(W+15,wy,sill,1,ww,wh,sky)
for y in [wy,wy+ww-7]:box(W+9,y,sill,6,7,wh,white)
for z in [sill,sill+wh-7]:box(W+9,wy,z,6,ww,7,white)
box(W+5,wy+ww-5,sill+24,5,2,13,white,.6)
# continuous curved soffit under stairs
pts=[(-128+128*i/48,126+103*m.sin(i/48*m.pi/2)) for i in range(49)]
vs=[P(x,y,z) for y in [0,O] for x,z in pts];faces=[(i,i+1,i+50,i+49) for i in range(48)]
me=b.data.meshes.new('Obluk');me.from_pydata(vs,[],faces);ob=b.data.objects.new('Obluk',me);sc.collection.objects.link(ob);finish(ob,wall);f=ob.modifiers.new('shell','SOLIDIFY');f.thickness=.035;f.offset=-1
for t in me.polygons:t.use_smooth=True
rod((-126,28,96),(-9.5,28,96),23.1,white,4)
rod((-12,28,96),(-9.2,28,96),21,cab,1);rod((-11,28,96),(-9,28,96),12,white,.9)
for i in [0,1]:
 x=-25-i*10;rod((x,30,74),(x,30,57),1.3,steel);box(x-1,29,60,2,6,6,red)
 for j in range(18):
  def path(k):return (x-49*m.sin(k*m.pi/18),30-29*k/18,57-(30+i*9)*k/18)
  rod(path(j),path(j+1),.73,steel)
lamp(-37,83,151,35,6,(1,.91,.8),(-70,24,80))
for y in [83,213]:
 rod((92,y,H),(92,y,H-.6),5,steel);rod((92,y,H-.6),(92,y,H-.8),4,light)
 lamp(92,y,H-2,22,22,(1,.85,.68),(92,y,0))
lamp(188,94,184,48,30,(.81,.91,1),(24,75,108));lamp(76,272,169,85,24,(1,.95,.89),(70,0,100))
# storage
for y in [120,200,279]:box(183,y,8,2,2,225,white)
for z in [12,47,80,113,146,180,215]:
 box(145,120,z,39,80 if z<100 else 160,1.7,cab)
 for y in [121,197]:box(147,y,z-4,37,1.4,4,white)
 for j in range(3 if z<100 else 5):
  y=121+j*27;box(148,y,z+2,32,24,21,grey,1);box(147.5,y-.4,z+22,33,25,2,cab,.6);box(147.8,y+7,z+12,.3,10,3,cab)
box(125,222,1,59,59,84,white,1)
box(124,222,2,2,59,79,white,.5)
# distribution board
box(0,142,99,3,54,78,cab);box(3,144,101,1,50,74,white)
def machine(x,z,dry,back):
 w,h,d,ext=(59.6,85,63.6,2.7) if dry else (59.7,84.7,57.6,2.4)
 y=back+d;c=x+w/2
 for xx in [x+4,x+w-4]:rod((xx,y-4,z),(xx,y-4,z+2),1.9,black)
 box(x,back,z+1,w,d-1,h-1,white,.6);box(x,back,z+h-2,w,d,2,white,.35)
 box(x+.1,y-1.6,z+1,w-.2,1.35,h-14,white,.45);box(x,y-2,z+h-13,w,2,10.8,white,.35)
 box(x+.5,y,z+h-12,20,.25,9.3,steel if not dry else white,.21);txt(x+7,y+.29,z+h-6,'A E G',1.65,black)
 box(x+33,y,z+h-12,26,.2,9.4,glass,.25);txt(x+50,y+.25,z+h-6,'1:24' if dry else '0:49',2.4,light)
 for j in range(6):box(x+35+j*3.9,y+.22,z+h-11,2,.05,.16,steel)
 for rad,t,a in [(4.6,.4,black),(4.2,1.6,steel),(3.8,1.7,white)]:rod((x+26,y+t-.25,z+h-7),(x+26,y+t,z+h-7),rad,a,.11)
 for rad,t,a in [(24,.24,white),(23.4,.59,steel),(22.5,.9,black),(21,ext-.2,steel),(19.8,ext,glass),(17.2,ext-.18,black)]:
  rod((c,y+t-.48,z+43),(c,y+t,z+43),rad,a,.22)
 b.ops.mesh.primitive_torus_add(major_radius=.182,minor_radius=.004,location=P(c,y+ext-.1,z+43),rotation=(m.pi/2,0,0));finish(b.context.object,black)
 if dry:
  box(x+.5,y-.23,z+1.6,w-1,.25,14,white,.24)
  for j in range(10):box(x+31,y+.04,z+3+j,25,.07,.38,black)
 else:rod((x+48,y-.33,z+10),(x+48,y,z+10),6,white,.2)
def unit(x,z,h,base=False):
 d=60 if base else 37.6
 box(x,.6,z,60,d-.6,h,cab,.12)
 box(x+.15,d+.02,z+.15,59.7,1.6,h-.3,cab,.14)
 if base or z==9.5:
  box(x+22,d+1.62,z+h-1,16,1.7,.32,steel)
 else:box(x+22,d+1.62,z+.55,16,1.7,.32,steel)
def base(x):
 box(x,2,0,60,52,9.5,cab)
 for z,h in [(9.5,30),(39.5,30),(69.5,20)]:unit(x,z,h,True)
def tower(x):
 machine(x,0,False,7);box(x,7,84.7,59.7,57.6,3.3,white,.2);machine(x,88,True,3);unit(x-.15,189.5,40)
for v in 'ACD':
 col=b.data.collections.new(v);sc.collection.children.link(col);before=set(sc.objects)
 if v=='A':
  tower(1);base(63);base(123);box(62.7,0,89.5,122,63.5,2,oak,.15);unit(63,149.5,80);unit(123,149.5,80)
 else:
  box(1,1,0,60,32,9.5,cab)
  for z,h in [(9.5,80),(89.5,80),(169.5,60)]:unit(1,z,h)
  if v=='C':
   tower(62.5);base(124);unit(124,149.5,80);box(123.5,0,89.5,61.3,63.5,2,oak,.16)
  else:
   machine(62.5,0,False,7);machine(124,0,True,3);box(61.5,0,87,123.4,80,2,oak,.15)
   for x in [63,123]:unit(x,89.5,80);unit(x,169.5,60)
 for ob in set(sc.objects)-before:sc.collection.objects.unlink(ob);col.objects.link(ob)
print("built",flush=True)
b.ops._BPyOpsSubModOp._view_layer_update=old
b.context.view_layer.update()
cams=[]
for i,(x,y,z,angle,lens) in enumerate([(65,L,128,-6.5,24),(92.5,L/2,117,0,9.1),(92.5,L/2,117,43,16)]):
 b.ops.object.camera_add(location=P(x,y,z),rotation=(m.pi/2,0,m.radians(angle)));cam=b.context.object;cam.data.lens=lens;cam.data.shift_y=-.034 if i==0 else 0;cam.name=['Dvere','Stred','Bojler'][i];cams.append(cam)
sc.camera=cams[0];sc.cycles.use_light_tree=True;sc.render.use_persistent_data=True
a=sys.argv[sys.argv.index('--')+1:];res=int(a[0]);sc.render.resolution_x=int(.84*res);sc.render.resolution_y=res;sc.cycles.samples=int(a[1])
for v in a[2]:
 for j in 'ACD':b.data.collections[j].hide_render=j!=v;b.data.collections[j].hide_viewport=j!=v
 if res>600:b.ops.wm.save_as_mainfile(filepath=os.path.abspath('Achatova-'+v+'.blend'))
 for i,cam in enumerate(cams):
  if i not in [0,1,2]:continue
  sc.camera=cam;sc.render.filepath=os.path.abspath(v+str(i+1)+'.png');b.ops.render.render(write_still=True)
