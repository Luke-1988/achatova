p=open('room.py').read()
def sub(a,b):
 global p
 assert a in p,a
 p=p.replace(a,b)
def section(a,b,c):
 global p
 p=p[:p.index(a)]+c+p[p.index(b,p.index(a)):]
section(' b.ops.mesh.primitive_cube',' q.data.materials', ''' mesh=b.data.meshes.new("part")
 mesh.from_pydata([(i*X/2,j*Y/2,l*Z/2) for l in [-1,1] for j in [-1,1] for i in [-1,1]],[],[(0,2,3,1),(4,5,7,6),(0,1,5,4),(1,3,7,5),(3,2,6,7),(2,0,4,6)])
 q=b.data.objects.new(m.name,mesh);s.collection.objects.link(q);q.location=(x+X/2,-y-Y/2,z+Z/2)
''')
sub('samples=18','samples=26');sub('resolution_x=1000','resolution_x=1440');sub('resolution_y=680','resolution_y=960')
sub('value=2\ndef mat','value=.85\ns.view_settings.exposure=-.55\ndef mat')
sub('(.84,.81,.76)','(.79,.775,.74)');sub('(.36,.17,.065)','(.27,.148,.073)');sub('(.39,.36,.33)','(.34,.32,.29)')
sub('(.53,','(.50,');sub('1.28,.24','1.25,.24');sub('1.93,-.24,1.52','1.90,-.24,1.55')
sub('xx,y,z,.07,.08,2.2-z','xx,y,z+.07,.07,.08,2.06-z')
sub('box(0,0,0,.69,2.4,2.62,o)','''box(0,.60,0,.69,1.80,2.62,o)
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
''')
sub('for z,H in [(.1,1.92),(2.025,.59)]','for z,H in [(.1,.674),(.781,1.239),(2.025,.59)]')
sub('.037,.49,.022,g)',""".037,.49,.022,metal)
 box(.745,1.24,z+.04,.003,.515,H-.185,mat('smoke'+str(z),(.023,.026,.029)))
 box(.745,1.47,z+H-.052,.004,.046,.014,mat('lcd'+str(z),(.15,.55,.72),1))""")
section('for z in [.02','for i in range(3):box(2.86','''for z in [.40,.88,1.44,2.08,2.59]:box(-.74,2.136,z,.829,.264,.023,o)
box(-.31,2.136,.425,.019,.26,2.16,o)
box(-.74,2.136,0,.829,.264,.398,o)
for j in range(4):box(-.68+j*.056,2.15,.905,.053,.17,.21+.027*j,[g,w,a,g][j])
for x,W in [(.715,.26),(.975,.60),(1.575,.6),(2.175,.675)]:box(x,0,.08,W-.004,.59,.79)
box(.74,.04,0,2.11,.48,.08,g);box(2.92,.59,0,.51,1.43,.08,g)
''')
sub('box(1.95,2,.08,1.5,.6,.79)','''box(1.95,2,.08,.8,.58,.79).name='Peninsula 800'
box(2.75,2,.08,.10,.58,.79).name='Corner allowance 100'
box(2.85,2,.08,.60,.58,.79).name='Return 600'
box(1.95,2.58,.08,1.5,.02,.79)
box(2.01,2.06,0,1.44,.48,.08,g)
''')
section('box(.995','box(2.895','''box(1.022,.094,.906,.506,.426,.006,metal);box(1.042,.112,.912,.466,.39,.002,g,.001)
rod((1.275,-.07,.91),(1.275,-.07,1.262),.016,metal);rod((1.275,-.07,1.25),(1.275,-.289,1.25),.014,metal);rod((1.275,-.28,1.25),(1.275,-.28,1.19),.014,metal)
''')
section('box(1.05,3.32','for i in range(59)', '''table=box(1.05,3.32,.71,2.4,.9,.05,o,.006);table.name='Table 2400 x 900'
for x in [1.52,2.98]:
 box(x-.17,3.45,.012,.34,.64,.028,k)
 box(x-.05,3.54,.04,.10,.46,.67,g)
for i in range(4):
 x=1.35+.6*i
 for sign in [-1,1]:
  y=3.77+sign*.575
  box(x-.23,y-.22,.41,.46,.44,.08,f,.038)
  ob=box(x-.226,y+sign*.197-.041,.46,.452,.082,.39,f,.04);ob.rotation_euler.x=sign*.12
  for dx in [-.15,.15]:
   for dy in [-.15,.15]:rod((x+1.23*dx,-y+dy*1.22,.01),(x+dx,-y+dy,.42),.016,o)
for x in [1.76,2.74]:
 rod((x,-3.77,1.79),(x,-3.77,2.65),.004,k)
 rod((x,-3.77,2.62),(x,-3.77,2.65),.067,k)
 rod((x,-3.77,1.73),(x,-3.77,1.81),.026,k)
 b.ops.mesh.primitive_uv_sphere_add(radius=.048,location=(x,-3.77,1.7));b.context.object.data.materials.append(h)
 def pt(i,R,z):return (x+R*math.cos(i*math.pi/3),-3.77+R*math.sin(i*math.pi/3),z)
 for i in range(6):
  for j in [i,i+1]:
   rod(pt(i,.025,1.79),pt(j,.127,1.66),.0025,k);rod(pt(i,.127,1.66),pt(j+.5,.083,1.55),.0025,k)
  rod(pt(i+.5,.083,1.55),pt(i+1.5,.083,1.55),.0025,k)
 light(x,3.77,1.59,x,3.77,.76,9,.19,(1,.69,.43))
''')
sub('box(-3.5,4,.02,.65,.55,.33,o,.055)','''rod((-3.25,-4.17,.35),(-3.25,-4.17,.39),.37,o)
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
''')
section('for name,pos',' x,y,z=pos;', '''s.unit_settings.system='METRIC'
views=[('Kitchen',(1.48,4.86,1.55),(1.44,0,1.31),22),('Living',(1.52,1.52,1.58),(-.98,4.87,1.24),20),('Dining',(-1.22,3.24,1.59),(2.65,3.23,1.18),23)]
for name,pos,target,lens in views:
''')
sub(" s.render.filepath=os.path.abspath(name+'.png');b.ops.render.render(write_still=True)"," q.data.clip_start=.025")
sub("Achatova.blend","Achatova-v2.blend")
p+='''
for name,*_ in views:
 s.camera=b.data.objects[name];s.render.filepath=os.path.abspath(name+'.png');b.ops.render.render(write_still=True)
'''
open('v2.py','w').write(p)
