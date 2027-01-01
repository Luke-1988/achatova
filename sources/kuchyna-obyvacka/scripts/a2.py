"""Generate A2 from A1, preserving all cameras, screen positions and clearances."""
from pathlib import Path
import bpy as b, sys
src=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(src/'scripts'))
from rebuild import box
for diagonal in ('70','80'):
    b.ops.wm.open_mainfile(filepath=str(src/'models'/('A'+diagonal+'.blend')),use_scripts=False,load_ui=False)
    tv=b.data.objects['TV'+diagonal]
    center=tv.location.y
    assert abs(center+3.805)<.002
    # 45 solid oak strips, 28 x 60 mm, with 16 mm clear space.
    for j in range(45):
        slat=box(-2.17,center+.982-.044*j,.55,.06,.028,2.1,'Honey oak.%03d'%(1+j%9))
        slat.name='A2 oak %02d'%(j+1)
    box(-2.22,center+.29,1.015,.05,.58,.17,'black').name='A2 bracket'
    b.ops.wm.save_as_mainfile(filepath=str(src/'models/rebuilt'/('A2'+diagonal+'.blend')),compress=True)
