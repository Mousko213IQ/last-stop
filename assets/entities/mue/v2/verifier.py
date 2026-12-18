from pathlib import Path
import bpy as b, sys
from mathutils import Vector
s=b.context.scene
group=b.data.collections['La Mue']
objects=[o for o in group.objects if o.type=='MESH']
fixed={}
def centre(obj,region):
    return sum((obj.matrix_world@v.co for v in obj.data.vertices[region]),Vector())/6
for f in range(1,121):
    s.frame_set(f)
    dg=b.context.evaluated_depsgraph_get()
    current={o.name:o.evaluated_get(dg) for o in objects}
    pts=[o.matrix_world@v.co for o in current.values() for v in o.data.vertices]
    assert min(p.x for p in pts)>-11.49 and min(p.z for p in pts)>4.2
    for name,obj in current.items():
        if name.startswith('Crochet'):
            pos=centre(obj,slice(6,12))
            assert (pos-fixed.setdefault(name,pos)).length < .0001
            assert 9.38<pos.z<9.5
        if name.startswith('Aile'):
            assert max((obj.matrix_world@v.co).z for v in obj.data.vertices)<9.38
    for side in 'GD':
        chain=[current['Antenne '+side+str(i)] for i in range(3)]
        for a,z in zip(chain,chain[1:]):
            assert (centre(a,slice(6,12))-centre(z,slice(0,6))).length<.001
    if f in (1,49,108):
        width=max(p.x for p in pts)-min(p.x for p in pts)
        print(f,width)
        assert abs(width-.85*{1:.98,49:3.78,108:5.76}[f])<.05
assert len(fixed)==2
if '--movie' in sys.argv:
    clip=b.data.movieclips.load(str(Path(b.data.filepath).with_name('deploiement.mp4')))
    print(clip.frame_duration,clip.fps,tuple(clip.size))
    assert clip.frame_duration==120 and clip.fps==30
