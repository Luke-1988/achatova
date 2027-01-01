"""python finish_views.py scene-output gallery-directory [--watch]"""
import sys,time,oidn as o,numpy as np
from PIL import Image,ImageFilter
from pathlib import Path
folder=Path(sys.argv[1])
root=Path(sys.argv[2])
def finish(src):
    a=np.asarray(Image.open(src).convert('RGB'),np.float32)/255
    d=o.NewDevice();o.CommitDevice(d);f=o.NewFilter(d,'RT')
    out=np.empty_like(a)
    for n,img in [('color',a),('output',out)]:o.SetSharedFilterImage(f,n,img,o.FORMAT_FLOAT3,a.shape[1],a.shape[0])
    o.CommitFilter(f);o.ExecuteFilter(f)
    assert out.std()>.01
    o.ReleaseFilter(f);o.ReleaseDevice(d)
    pic=Image.fromarray(np.uint8(np.clip((out-.03)/.93,0,1)**.96*255)).filter(ImageFilter.UnsharpMask(radius=1.3,percent=38,threshold=3))
    for section in ['renders','preview']:
        (root/section).mkdir(exist_ok=True,parents=True)
        if section=='preview':pic.thumbnail((420,270))
        pic.save(root/section/(src.stem+'.jpg'),quality=94 if section=='renders' else 84,optimize=True)
    print(src.stem,flush=True)
while True:
    for marker in sorted(folder.glob('*.ready')):
        src=marker.with_suffix('.png')
        if not (root/'preview'/(src.stem+'.jpg')).exists():finish(src)
    if '--watch' not in sys.argv or len(list(root.glob('preview/*-drez.jpg'))+list(root.glob('preview/*-sporak.jpg')))>=60:break
    time.sleep(3)
