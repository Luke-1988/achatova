"""Model the 65-inch, 16:9 panel in both A layouts, at the same eye level."""
import bpy as b, sys, math
from pathlib import Path
src=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(src/'scripts'))
from rebuild import box
width=65*.0254*16/math.hypot(16,9)
for name,source in [('A65','A70'),('A265','rebuilt/A270')]:
    b.ops.wm.open_mainfile(filepath=str(src/'models'/(source+'.blend')),use_scripts=False,load_ui=False)
    tv=b.data.objects['TV70']
    screen=b.data.objects['Screen']
    for obj,frame in [(tv,.014),(screen,0)]:
        obj.dimensions=(obj.dimensions.x,width+frame,width*9/16+frame)
    tv.name='TV65'
    if name=='A65':
        box(-2.218,-3.545,.55,.175,.52,.011,'black').name='TV foot'
        box(-2.215,-3.75,.561,.05,.11,.27,'black').name='TV stand'
    b.context.view_layer.update()
    eye=b.data.objects['Cam-Seated']
    print('Sightline:',name,eye.location[:],screen.location[:],screen.dimensions[:],flush=True)
    assert abs((eye.location-screen.location).length-2.50)<.01
    b.ops.wm.save_as_mainfile(filepath=str(src/'models/rebuilt'/(name+'.blend')),compress=True)
