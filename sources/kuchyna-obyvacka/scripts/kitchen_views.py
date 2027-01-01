"""Blender 4.3: blender -b --python kitchen_views.py -- OUT K3-70 K6-80 ..."""
import bpy as b, os, sys, math
from mathutils import Vector
from pathlib import Path
src=Path(__file__).resolve().parents[1]
args=sys.argv[sys.argv.index('--')+1:]
out=Path(args[0]).resolve()
out.mkdir(exist_ok=True,parents=True)
for variant in args[1:]:
    custom=variant[0] in 'DL'
    key=('K'+(variant[-1] if variant[0]=='D' else variant[1])+'70') if custom else variant.replace('-','')
    b.ops.wm.open_mainfile(filepath=str(src/'models'/(key+'.blend')),use_scripts=False,load_ui=False)
    s=b.context.scene
    if custom:
        sys.path.insert(0,str(src/'scripts'))
        from rebuild import arrange
        arrange(variant)
    s.render.resolution_x=1536
    s.render.resolution_y=960
    s.render.resolution_percentage=100
    s.render.image_settings.file_format='PNG'
    s.cycles.samples=8
    s.cycles.use_adaptive_sampling=False
    s.cycles.use_denoising=False
    s.cycles.sample_clamp_indirect=3
    s.render.use_persistent_data=True
    for name,x,y,angle in [('drez',1.275,-.97,135),('sporak',2.47,-1.61,141)]:
        cam=b.data.cameras.new(name)
        q=b.data.objects.new('Cam-'+name,cam)
        s.collection.objects.link(q)
        q.location=(x,y,1.57)
        a=math.radians(angle)
        q.rotation_euler=Vector((math.cos(a),-math.sin(a),0)).to_track_quat('-Z','Y').to_euler()
        cam.lens=18
        cam.sensor_width=36
        cam.sensor_fit='HORIZONTAL'
        cam.shift_y=-.075
    if os.getenv('SAVE_SCENES'):
        b.ops.wm.save_as_mainfile(filepath=str(out/(variant+'.blend')),compress=True)
    for name in ['sporak','drez']:
        dst=out/(variant+'-'+name+'.png')
        if dst.exists() or os.getenv('SCENES_ONLY'):continue
        s.camera=s.objects['Cam-'+name]
        s.render.filepath=str(dst)
        b.ops.render.render(write_still=True)
        dst.with_suffix('.ready').touch()
