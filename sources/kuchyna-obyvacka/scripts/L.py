import bpy as b, math, random, os
from mathutils import Vector
b.ops.wm.read_factory_settings(use_empty=True)
s=b.context.scene
s.render.engine='CYCLES';s.cycles.samples=16;s.cycles.use_denoising=False;s.cycles.max_bounces=5
s.render.resolution_x=1440;s.render.resolution_y=960;s.render.resolution_percentage=88
s.world=b.data.worlds.new('Sky');s.world.use_nodes=True;s.world.node_tree.nodes['Background'].inputs[0].default_value=(.82,.91,1,1);s.world.node_tree.nodes['Background'].inputs[1].default_value=.85
s.view_settings.exposure=-.55
def mat(name,c,emit=0):
 m=b.data.materials.new(name);m.use_nodes=True;n=m.node_tree.nodes;p=n.get('Principled BSDF');p.inputs[0].default_value=(*c,1)
 if emit:p.inputs['Emission Color'].default_value=(*c,1);p.inputs['Emission Strength'].default_value=emit
 if name in ['oak','stone','tile']:
  a=n.new('ShaderNodeTexNoise');a.inputs['Scale'].default_value=5;a.inputs['Detail'].default_value=6
  v=n.new('ShaderNodeVectorMath');v.operation='MULTIPLY';v.inputs[1].default_value=(1,16,2) if name=='oak' else (1,1,1)
  r=n.new('ShaderNodeValToRGB')
  for e,f,pos in zip(r.color_ramp.elements,[.45,1.45],[.22,.78]):e.position=pos;e.color=(*[x*f for x in c],1)
  for x,y in [(n.new('ShaderNodeTexCoord').outputs['Object'],v.inputs[0]),(v.outputs[0],a.inputs[0]),(a.outputs[0],r.inputs[0]),(r.outputs[0],p.inputs[0])]:m.node_tree.links.new(x,y)
 return m
w=mat('white',(.79,.775,.74));o=mat('oak',(.27,.148,.073));g=mat('graphite',(.065,.067,.07));k=mat('black',(.009,)*3);t=mat('tile',(.34,.32,.29));a=mat('stone',(.27,.22,.18));h=mat('light',(1,.68,.38),10);f=mat('fabric',(.096,.097,.102))
def box(x,y,z,X,Y,Z,m=w,r=.003):
 mesh=b.data.meshes.new("part")
 mesh.from_pydata([(i*X/2,j*Y/2,l*Z/2) for l in [-1,1] for j in [-1,1] for i in [-1,1]],[],[(0,2,3,1),(4,5,7,6),(0,1,5,4),(1,3,7,5),(3,2,6,7),(2,0,4,6)])
 q=b.data.objects.new(m.name,mesh);s.collection.objects.link(q);q.location=(x+X/2,-y-Y/2,z+Z/2)
 q.data.materials.append(m)
 if r:d=q.modifiers.new('edge','BEVEL');d.width=r;d.segments=3
 return q
def light(x,y,z,u,v,j,p,size,col=(1,.94,.85)):
 d=b.data.lights.new('day','AREA');d.energy=p;d.shape='DISK';d.size=size;d.color=col
 q=b.data.objects.new('day',d);s.collection.objects.link(q);q.location=(x,-y,z);q.rotation_euler=Vector((u-x,y-v,j-z)).to_track_quat('-Z','Y').to_euler()
box(-5.6,-.4,2.65,9.3,7.1,.2);box(-5.6,-.4,-.12,9.3,7.1,.1,g)
for i in range(-9,6):
 for j in range(11):box(.6*i,.6*j,-.02,.598,.598,.02,t,.001)
def wall(x,y,X,Y,z=0,H=2.65):box(x,y,z,X,Y,H-z)
wall(3.45,-.24,.24,5.4);wall(-.115,0,.115,2.105);wall(-.75,1.855,.75,.25);wall(-.75,2.105,.25,2.825,2.31)
wall(-.75,-.24,1.25,.24);wall(1.90,-.24,1.55,.24);wall(.50,-.24,1.4,.24,0,.94);wall(.50,-.24,1.4,.24,2.2)
wall(-.75,4.93,.45,.24);wall(1.6,4.93,1.85,.24);wall(-.3,4.93,1.9,.24,2.2)
wall(-5.43,2.105,.1,4.59);wall(-5.33,1.99,2.94,.115);wall(-5.33,6.43,1.84,.24);wall(-1.19,6.43,.68,.24);wall(-.74,4.93,.24,1.5);wall(-3,0,2.3,.1)
for x,y,z,L,m in [(.50,-.1,.94,1.4,w),(-.3,5,0,1.9,k),(-3.49,6.5,0,2.3,k)]:
 for xx in [x,x+L-.07]+([x+L/2] if z==0 else []):box(xx,y,z+.07,.07,.08,2.06-z,m)
 for zz in [z,2.13]:box(x,y,zz,L,.08,.07,m)
light(1.3,-.03,1.6,1.4,3,1,190,1.25);light(.65,4.9,1.4,1,1,1,320,1.8);light(-2.3,6.4,1.6,-3,2,1,400,2)
box(0,.60,0,.69,1.80,2.62,o)
box(.115,.599,.085,.57,.002,2.527,w)
box(0,0,.08,.715,.59,.79)
box(0,0,.87,.715,.6,.035,a)
box(0,0,1.5,.36,.596,1.11,w)
box(.002,-.04,.91,1.91,.068,.03,w)
box(.596,-.017,1.448,.028,.05,.15,g)
for x in [.715,2.85]:pass
metal=mat('brushed steel',(.35,.34,.32));metal.node_tree.nodes.get('Principled BSDF').inputs['Metallic'].default_value=.84
def rod(start,end,r,m):
 u=Vector(start);v=Vector(end);q=v-u
 b.ops.mesh.primitive_cylinder_add(vertices=24,radius=r,depth=q.length,location=(u+v)/2)
 ob=b.context.object;ob.rotation_euler=q.to_track_quat('Z','Y').to_euler();ob.data.materials.append(m)

for i in range(3):
 y=.6+i*.6
 for z,H in [(.1,.674),(.781,1.239),(2.025,.59)]:box(.69,y,z,.025,.596,H,w)
for z,H in [(.78,.59),(1.38,.42)]:
 box(.716,1.2,z,.028,.595,H,k);box(.745,1.25,z+H-.11,.037,.49,.022,metal)
 box(.745,1.24,z+.04,.003,.515,H-.185,mat('smoke'+str(z),(.023,.026,.029)))
 box(.745,1.47,z+H-.052,.004,.046,.014,mat('lcd'+str(z),(.15,.55,.72),1))
box(-.74,2.11,0,.855,.025,2.62,o)
for z in [.40,.88,1.44,2.08,2.59]:box(-.74,2.136,z,.829,.264,.023,o)
box(-.31,2.136,.425,.019,.26,2.16,o)
box(-.74,2.136,0,.829,.264,.398,o)
for j in range(4):box(-.68+j*.056,2.15,.905,.053,.17,.21+.027*j,[g,w,a,g][j])
for x,W in [(.715,.26),(.975,.60),(1.575,.6),(2.175,.675)]:box(x,0,.08,W-.004,.59,.79)
box(.74,.04,0,2.11,.48,.08,g);box(2.92,.59,0,.51,1.43,.08,g)
for i in range(3):box(2.86,.6,.08+i*.26,.59,1.395,.256)
box(1.95,2,.08,.8,.58,.79).name='Peninsula 800'
box(2.75,2,.08,.10,.58,.79).name='Corner allowance 100'
box(2.85,2,.08,.60,.58,.79).name='Return 600'
box(1.95,2.58,.08,1.5,.02,.79)
box(2.01,2.06,0,1.44,.48,.08,g)

box(.715,0,.87,2.735,.6,.035,a);box(2.85,.6,.87,.6,1.4,.035,a);box(1.95,2,.87,1.5,.6,.035,a)
box(1.022,.094,.906,.506,.426,.006,metal);box(1.042,.112,.912,.466,.39,.002,g,.001)
rod((1.275,-.07,.91),(1.275,-.07,1.262),.016,metal);rod((1.275,-.07,1.25),(1.275,-.289,1.25),.014,metal);rod((1.275,-.28,1.25),(1.275,-.28,1.19),.014,metal)
box(2.895,1.31,.906,.51,.59,.01,k)
for i in range(4):box(3.09,i*.5,1.48,.36,.496,.93,g)
box(2.39,0,1.48,.7,.36,.93,g);box(3.12,.1,1.47,.014,1.85,.01,h)
light(3.17,1,1.46,3.2,1,.85,24,1,(1,.72,.44))

sage=mat('Sage weave',(.185,.259,.203))
sand=mat('Linen',(.54,.44,.33))
for x,y,W,D in [(1.70,2.60,1.75,.52),(2.93,3.12,.52,.86)]:
 box(x+.025,y+.025,0,W-.05,D-.05,.09,g)
 box(x,y,.09,W,D,.287,o,.012)
 box(x,y,.378,W,D,.082,sage,.034)
box(1.70,2.6,.46,1.68,.07,.45,sage,.032)
box(3.38,2.60,.46,.07,1.38,.45,sage,.032)
table=box(.57,3.08,.71,2.4,.9,.05,o,.009);table.name='Table 2400 x 900'
for x in [1.13,2.41]:
 box(x-.17,3.25,.006,.34,.56,.024,k,.008)
 rod((x,-3.53,.03),(x,-3.53,.71),.079,k)
def chair(x,y):
 box(x-.23,y-.22,.41,.46,.44,.08,f,.038)
 ob=box(x-.226,y+.156,.46,.452,.082,.39,f,.04);ob.rotation_euler.x=.12
 for dx in [-.15,.15]:
  for dy in [-.15,.15]:rod((x+1.23*dx,-y+dy*1.22,.01),(x+dx,-y+dy,.42),.016,o)
for x in [.94,1.68,2.42]:chair(x,4.22)
for x,y in [(.94,3.79),(1.68,3.79),(2.42,3.79),(2.00,3.27),(2.61,3.27),(2.79,3.55)]:
 rod((x,-y,.761),(x,-y,.764),.144,sand)
 rod((x,-y,.764),(x,-y,.777),.115,w)
 rod((x,-y,.777),(x,-y,.779),.087,mat('cream'+str(x)+str(y),(.67,.64,.59)))
for x in [1.28,1.44]:
 rod((x,-3.48,.76),(x,-3.48,.782),.073,o)
 rod((x,-3.48,.782),(x,-3.48,.885),.039,sage)
for x in [1.28,2.26]:
 rod((x,-3.53,1.79),(x,-3.53,2.65),.004,k)
 rod((x,-3.53,2.62),(x,-3.53,2.65),.067,k)
 rod((x,-3.53,1.73),(x,-3.53,1.81),.026,k)
 b.ops.mesh.primitive_uv_sphere_add(radius=.048,location=(x,-3.53,1.7));b.context.object.data.materials.append(h)
 def pt(i,R,z):return (x+R*math.cos(i*math.pi/3),-3.53+R*math.sin(i*math.pi/3),z)
 for i in range(6):
  for j in [i,i+1]:
   rod(pt(i,.025,1.79),pt(j,.127,1.66),.0025,k);rod(pt(i,.127,1.66),pt(j+.5,.083,1.55),.0025,k)
  rod(pt(i+.5,.083,1.55),pt(i+1.5,.083,1.55),.0025,k)
 light(x,3.53,1.59,x,3.53,.76,9,.19,(1,.69,.43))
for i in range(59):box(-5.33+i*.05,2.106,0,.034,.035,2.65,o)
box(-4.67,2.15,.67,1.65,.06,.93,k);box(-5,2.16,.1,2.4,.39,.33);box(-5,2.16,.43,2.4,.39,.03,o)
for i in range(9):box(-5.32,2.18+i*.52,0,.31,.025,2.63)
for i in range(7):box(-5.32,2.18,.43*i,.31,4.2,.025)
random.seed(1)
colors=[mat(str(i),c) for i,c in enumerate([(.3,.08,.04),(.09,.13,.14),(.48,.33,.2)])]
for i in range(8):
 for j in range(2,6):
  for l in range(random.randint(1,6)):box(-5.23,2.22+i*.52+l*.054,.43*j+.026,.19,.05,random.uniform(.18,.34),random.choice(colors))
for i in range(3):
 box(-5,3.47+i*.86,.08,1,.855,.38,f,.075);box(-5,3.47+i*.86,.43,.27,.855,.52,f,.09)
 box(-4+i*.86,5.05,.08,.855,1,.38,f,.075);box(-4+i*.86,5.78,.43,.855,.27,.52,f,.09)
box(-4.3,3.2,.005,2.65,2.17,.014,a)
rod((-3.25,-4.17,.35),(-3.25,-4.17,.39),.37,o)
for j in range(3):
 x=math.cos(j*2.094);y=math.sin(j*2.094);rod((-3.25+.28*x,-4.17+.28*y,.02),(-3.25+.17*x,-4.17+.17*y,.37),.023,o)
for x in [-3.6,-2.82,-2.04]:
 rod((x,-4.1,2.64),(x,-4.1,1.96),.004,k)
 for j in range(12):
  b.ops.mesh.primitive_torus_add(major_radius=.164,minor_radius=.002,location=(x,-4.1,1.83),rotation=(1.571,0,j*.262));b.context.object.data.materials.append(k)
 b.ops.mesh.primitive_uv_sphere_add(radius=.05,location=(x,-4.10,1.83));b.context.object.data.materials.append(h)
for i in range(18):box(-.75,5.17+i*.27,-.11,4.2,.267,.09,t)
for i in range(11):box(-.76,5.2,.21*i,.25,1.5,.208,a)
grass=mat('grass',(.16,.27,.11),.45)
box(-12,-16,-.16,25,32,.035,grass)
for i in range(12):box(-8,-5,.135*i,18,.06,.122,g)
for i in range(6):box(-8,11,.29*i,18,.10,.283,t)
for x in [-.24,1.52,-3.4,-1.28]:rod((x,-4.956,.96),(x,-4.956,1.12),.013,metal) if x>-.3 else None
for i in range(8):box(-2.39-i*.26,1.03,0,.26,.95,.18*(i+1),t)

light(1.6,2.4,2.59,1.6,2,0,75,2);light(-2.9,4,2.59,-3,4,0,90,2)
s.unit_settings.system='METRIC'
views=[('Bench',(-.72,4.48,1.72),(1.99,3.32,1.03),24),('Side',(-1.26,3.31,1.39),(2.84,3.41,1.03),25)]
for name,pos,target,lens in views:
 x,y,z=pos;u,v,j=target
 b.ops.object.camera_add(location=(x,-y,z));q=b.context.object;q.name=name;q.rotation_euler=Vector((u-x,y-v,j-z)).to_track_quat('-Z','Y').to_euler();q.data.lens=lens;s.camera=q
 q.data.clip_start=.025
b.ops.wm.save_as_mainfile(filepath=os.path.abspath('L-bench.blend'))

for name,*_ in views:
 s.camera=b.data.objects[name];s.render.filepath=os.path.abspath(name+'.png');b.ops.render.render(write_still=True)
