import bpy as b, sys
from pathlib import Path
s=b.context.scene
objs=b.data.collections['La Mue'].objects
assert len([o for o in objs if o.name.startswith('Aile ')])==6
for f in range(1,109):
    s.frame_set(f)
    dg=b.context.evaluated_depsgraph_get()
    pts=[o.matrix_world @ v.co for o in objs for v in o.evaluated_get(dg).data.vertices]
    assert min(p.x for p in pts)>-11.49
    assert min(p.z for p in pts)>4.2
    assert max(p.z for p in pts)<9.55
    width=max(p.x for p in pts)-min(p.x for p in pts)
    if f in (1,52,94):
        print(f,round(width,3),round(min(p.z for p in pts),3))
        assert abs(width-{1:.98,52:3.78,94:5.76}[f])<.01
if '--movie' in sys.argv:
    clip=b.data.movieclips.load(str(Path(b.data.filepath).with_name('deploiement.mp4')))
    print(clip.frame_duration,clip.fps,tuple(clip.size))
    assert clip.frame_duration==108 and clip.fps==30

