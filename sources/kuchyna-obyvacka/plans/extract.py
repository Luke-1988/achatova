from pathlib import Path
import bpy as b, json,sys,mathutils
src=Path(sys.argv[sys.argv.index('--')+1]).resolve()
bounds=json.loads(Path('bounds.json').read_text()) if Path('bounds.json').exists() else {}
for model in ['A70','A80','B70','B80','I170','I180','I1N70','I1N80','K370','K380','K670','K680','rebuilt/A65','rebuilt/A265','rebuilt/A270','rebuilt/A280']+['rebuilt/'+x.stem for x in sorted((src/'models/rebuilt').glob('D*.blend'))]+['rebuilt/'+x.stem for x in sorted((src/'models/rebuilt').glob('L*-den.blend'))]:
 if model.split('/')[-1] in bounds:continue
 b.ops.wm.open_mainfile(filepath=str(src/'models'/(model+'.blend')),use_scripts=False,load_ui=False)
 name=model.split('/')[-1]
 if name.startswith('L'):
  __file__=str(src/'scripts/lounge.py')
  exec((src/'scripts/lounge.py').read_text().split('views={')[0])
  b.context.view_layer.update()
 rows=[]
 for ob in b.context.scene.objects:
  if ob.hide_render or ob.type not in ('MESH','CURVE','CAMERA'):continue
  if ob.name.startswith(('Leaf','Foliage','Twig','Binding','Detail','tile','Brass')):continue
  points=[ob.matrix_world@mathutils.Vector(x) for x in ob.bound_box] if ob.type!='CAMERA' else [ob.location]
  coords=[[(p.x+5.33)*1000,(-p.y-2.105)*1000,p.z*1000] for p in points]
  xyz=[round(f(col)) for f in (min,max) for col in zip(*coords)]
  if xyz[0]>5100 or xyz[1]>4400 or xyz[3]<0 or xyz[4]<-250:continue
  if max(xyz[3]-xyz[0],xyz[4]-xyz[1])<155 and ob.type!='CAMERA' and not ob.name.startswith('A2'):continue
  rows.append([ob.name,ob.active_material.name if ob.active_material else '',*xyz])
 bounds[model.split('/')[-1]]=rows
 Path('bounds.json').write_text(json.dumps(bounds))
