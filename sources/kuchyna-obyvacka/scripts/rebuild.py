"""Reconstructed living-room elements for kitchen sightlines only. Units in metres."""
import bpy as b,math
from mathutils import Matrix, Vector

def box(x,y,z,w,d,h,m='white.001'):
    mesh=b.data.meshes.new('Block')
    mesh.from_pydata([(i*w/2,j*d/2,l*h/2) for i in [-1,1] for j in [-1,1] for l in [-1,1]],[],[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)])
    mesh.materials.append(b.data.materials[m])
    o=b.data.objects.new('Block',mesh)
    b.context.scene.collection.objects.link(o)
    o.location=(x+w/2,y-d/2,z)
    o.location.z+=h/2
    mod=o.modifiers.new('edge','BEVEL');mod.width=.002;mod.segments=2
    return o

def arrange(v):
    s=b.context.scene
    objs=list(s.objects)
    # The original models are fixed inputs. Check the first upholstered unit.
    assert objs[1050].name=='Moss upholstery'
    k3='3' in v
    def move(o,mat):
        o.matrix_world=mat@o.matrix_world
    for i,o in enumerate(objs):
        if o.type not in ('MESH','CURVE'):continue
        c=o.matrix_world @ (sum((Vector(x) for x in o.bound_box),Vector())/8)
        x,y,z=c
        media=(-1.19<x<-.60 and -5.98<y<-3.42 and z>.005 and
             (o.name.startswith(('Honey oak','Return','Charcoal','Shadow gap','Long grain','TV','Screen','Stoneware','Foliage','Twig')) or z<.65))
        if media:o.hide_render=True
        if not v.startswith('L'):continue
        if 1050<=i<=1103:
            delta=.15-1.025 if k3 else .03-.75
            move(o,Matrix.Translation((-5.33+delta,-2.105-1.55,0)) @ Matrix.Rotation(math.pi/2,4,'Z') @ Matrix.Translation((5.33,2.105,0)))
        elif -3.64<x<-2.53 and -5.6<y<-3.89 and .04<z<1.10:
            move(o,Matrix.Translation(((-3.63 if k3 else -3.60)+3.06,(-4.605 if k3 else -4.555)-(-5.05 if k3 else -4.555),0)))
        elif (1104<=i<=1210 or (1245<=i<1974 and x<-2.35) or x<-4.92 and -6.31<y<-2.21 and .1<z<2.61 or o.name.startswith(('Oat','Seam'))):
            o.hide_render=True
        elif i>=963 and i<1050:
            move(o,Matrix.Translation((-.58,1.02,0)))
    if v.startswith('D'):
        side,kind,seat=v.split('-')
        left=side=='D7'
        w,d,gap={'S':(.60,.45,.08),'R':(.70,.60,.12),'A':(.60,.68,.15)}[kind]
        a=1.425 if left else 3.925-w
        tv=a+w+gap+.781 if left else min(2.575 if k3 else 2.45,a-gap-.781)
        def panel(a,z,depth,w,h,th,m='white.001'):
            box(-.61-depth,-2.105-a,z,th,w,h,m)
        panel(a,0,d,w,2.65,d)
        if left:panel(a+w,1.8,.44,3.925-a-w,.85,.44)
        lo,hi=(a+w+.03,3.92) if left else (1.425,a-.03)
        for j in range(31):panel(lo+j*(hi-lo)/31,0,.25,.03,1.8 if left else 2.65,.06,'Honey oak.00'+str(5+j%4))
        panel(tv-.781,.6465,.32,1.562,.907,.06,'black.002')
        panel(tv-.771,.657,.321,1.542,.886,.0015,'Screen')
        panel(tv-.75,.15,.4,1.5,.22,.18,'Return.001')
        for j in range(3):panel(tv-.75+j*.5,.152,.42,.498,.216,.02)
        fw,fh,z={'A':(.42,.54,.35),'S':(.444,.5965,.35),'R':(.52,.827,.28)}[kind]
        panel(a+(w-fw)/2,z,d,fw,fh,.018,'black')
        panel(a+(w-fw)/2+.05,z+.08,d+.004,fw-.1,fh-.16,.003,'Screen')
        for h in [.14,1.52]:
            for j in range(4):panel(a+w/2-.195,h+j*.0135,d+.001,.39,.007,.0015,'black')
        return
    center=-3.63 if k3 else -3.60
    for j in range(5):box(-5.26,-6.075,.1+j*.475,.68,.34,.026,'Honey oak')
    for x in (-5.26,-4.60):box(x,-6.075,.1,.02,.34,1.96,'Honey oak')
    box(center-.90,-5.815,.08,1.8,.41,.38,'Honey oak')
    box(center-.055,-6.06,.42,.11,.06,1.05,'black')
    if '-C-' in v:box(center-.821,-6.095,.6065,1.642,.036,.987,'Honey oak')
    box(center-.781,-6.034,.6465,1.562,.05,.907,'black')
    box(center-.771,-6.032,.657,1.542,.002,.886,'Screen')
    box(-1.05,-5.205,0,.40,.82,2.65)
    box(-1.06,-5.375,.35,.02,.473,.55,'black')
    for j in range(29):box(-5.18+j*.03,-2.12,0,.018,.05,2.65,'Honey oak')
    for j in range(6):box(-2.51+j*.08,-2.12,0,.025,.05,2.65,'Honey oak')
    if v.endswith('vecer'):
        s.world.node_tree.nodes['Background'].inputs[1].default_value=.045
        for o in s.objects:
            if o.type!='LIGHT':continue
            if o.name in ('Sunlight','day','day.002','day.008'):o.data.energy*=.025
            else:
                o.data.color=(1,.55,.27)
                o.data.energy*=1.6
