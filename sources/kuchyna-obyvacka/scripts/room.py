import bpy as b, math, random, os
from mathutils import Vector
b.ops.wm.read_factory_settings(use_empty=True)
s=b.context.scene
s.render.engine='CYCLES';s.cycles.samples=18;s.cycles.use_denoising=False;s.cycles.max_bounces=5
s.render.resolution_x=1000;s.render.resolution_y=680;s.render.resolution_percentage=100
s.world=b.data.worlds.new('Sky');s.world.use_nodes=True;s.world.node_tree.nodes['Background'].inputs[0].default_value=(.82,.91,1,1);s.world.node_tree.nodes['Background'].inputs[1].default_value=2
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
w=mat('white',(.84,.81,.76));o=mat('oak',(.36,.17,.065));g=mat('graphite',(.065,.067,.07));k=mat('black',(.009,)*3);t=mat('tile',(.39,.36,.33));a=mat('stone',(.27,.22,.18));h=mat('light',(1,.68,.38),10);f=mat('fabric',(.096,.097,.102))
def box(x,y,z,X,Y,Z,m=w,r=.003):
 b.ops.mesh.primitive_cube_add(size=1,location=(x+X/2,-y-Y/2,z+Z/2));q=b.context.object
 for v in q.data.vertices:v.co.x*=X;v.co.y*=Y;v.co.z*=Z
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
wall(-.75,-.24,1.28,.24);wall(1.93,-.24,1.52,.24);wall(.53,-.24,1.4,.24,0,.94);wall(.53,-.24,1.4,.24,2.2)
wall(-.75,4.93,.45,.24);wall(1.6,4.93,1.85,.24);wall(-.3,4.93,1.9,.24,2.2)
wall(-5.43,2.105,.1,4.59);wall(-5.33,1.99,2.94,.115);wall(-5.33,6.43,1.84,.24);wall(-1.19,6.43,.68,.24);wall(-.74,4.93,.24,1.5);wall(-3,0,2.3,.1)
for x,y,z,L,m in [(.53,-.1,.94,1.4,w),(-.3,5,0,1.9,k),(-3.49,6.5,0,2.3,k)]:
 for xx in [x,x+L-.07]+([x+L/2] if z==0 else []):box(xx,y,z,.07,.08,2.2-z,m)
 for zz in [z,2.13]:box(x,y,zz,L,.08,.07,m)
light(1.3,-.03,1.6,1.4,3,1,190,1.25);light(.65,4.9,1.4,1,1,1,320,1.8);light(-2.3,6.4,1.6,-3,2,1,400,2)
box(0,0,0,.69,2.4,2.62,o)
for i in range(3):
 y=.6+i*.6
 for z,H in [(.1,1.92),(2.025,.59)]:box(.69,y,z,.025,.596,H,w)
for z,H in [(.78,.59),(1.38,.42)]:
 box(.716,1.2,z,.028,.595,H,k);box(.745,1.25,z+H-.11,.037,.49,.022,g)
box(-.74,2.11,0,.855,.025,2.62,o)
for z in [.02,.4,.82,1.16,1.62,2.08,2.59]:box(-.74,2.13,z,.855,.27,.025,o)
for x in [-.74,-.32,.09]:box(x,2.13,0,.025,.27,2.62,o)
box(-.74,2.13,0,.855,.27,.4,o)
for i in range(4):box(.715+i*.53375,0,.08,.53,.59,.79)
for i in range(3):box(2.86,.6,.08+i*.26,.59,1.395,.256)
box(1.95,2,.08,1.5,.6,.79)
box(.715,0,.87,2.735,.6,.035,a);box(2.85,.6,.87,.6,1.4,.035,a);box(1.95,2,.87,1.5,.6,.035,a)
box(.995,.1,.906,.5,.4,.009,g);box(1.22,.06,.91,.029,.03,.35,k);box(1.22,.06,1.24,.029,.19,.025,k)
box(2.895,1.31,.906,.51,.59,.01,k)
for i in range(4):box(3.09,i*.5,1.48,.36,.496,.93,g)
box(2.39,0,1.48,.7,.36,.93,g);box(3.12,.1,1.47,.014,1.85,.01,h)
light(3.17,1,1.46,3.2,1,.85,24,1,(1,.72,.44))
box(1.05,3.32,.735,2.4,.9,.05,o)
for x in [1.09,3.34]:
 for y in [3.36,4.11]:box(x,y,0,.07,.07,.735,o)
for i in range(4):
 x=1.35+.6*i
 for sign in [-1,1]:
  y=3.77+sign*.575
  box(x-.23,y-.22,.41,.46,.44,.08,f,.035);box(x-.23,y+sign*.2-.04,.46,.46,.08,.43,f,.039)
  for dx in [-.17,.17]:
   for dy in [-.15,.15]:box(x+dx,y+dy,0,.032,.032,.43,o)
for x in [1.76,2.74]:
 box(x,3.77,1.7,.009,.009,.95,k)
 b.ops.mesh.primitive_uv_sphere_add(radius=.055,location=(x,-3.77,1.68));b.context.object.data.materials.append(h)
 for i in range(8):
  b.ops.mesh.primitive_torus_add(major_radius=.155,minor_radius=.003,location=(x,-3.77,1.68),rotation=(1.571,0,i*.393));b.context.object.data.materials.append(k)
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
box(-3.5,4,.02,.65,.55,.33,o,.055)
light(1.6,2.4,2.59,1.6,2,0,75,2);light(-2.9,4,2.59,-3,4,0,90,2)
for name,pos,target,lens in [('Kuchyna',(1.02,4.85,1.6),(1.56,0,1.24),25),('Obyvacka',(2.48,.75,1.6),(-.55,4.75,1.25),19)]:
 x,y,z=pos;u,v,j=target
 b.ops.object.camera_add(location=(x,-y,z));q=b.context.object;q.name=name;q.rotation_euler=Vector((u-x,y-v,j-z)).to_track_quat('-Z','Y').to_euler();q.data.lens=lens;s.camera=q
 s.render.filepath=os.path.abspath(name+'.png');b.ops.render.render(write_still=True)
b.ops.wm.save_as_mainfile(filepath=os.path.abspath('Achatova.blend'))
