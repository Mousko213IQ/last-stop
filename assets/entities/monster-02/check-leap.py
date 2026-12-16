"""Contrôle du saut avec géométrie mobile évaluée à chaque image."""
from pathlib import Path
import bpy,sys,runpy
from mathutils import Vector as V
from mathutils.bvhtree import BVHTree
src=Path(bpy.data.filepath)
assert src.stem=='monster-02-leap'
runpy.run_path(str(Path(__file__).with_name('check-grip.py')))
s=bpy.context.scene
O=bpy.data.objects
stage=bpy.data.collections['studio-reference-only']
creature=bpy.data.collections['monster-02']
wheels=[o for o in stage.objects if o.name.startswith('Roue')]
assert len(wheels)==16
def tree(items,dg):
    verts=[];faces=[]
    for o in items:
        e=o.evaluated_get(dg)
        n=len(verts)
        verts.extend(e.matrix_world@v.co for v in e.data.vertices)
        faces.extend(tuple(n+i for i in p.vertices) for p in e.data.polygons)
    return BVHTree.FromPolygons(verts,faces)
def low(o):
    return min((o.matrix_world@V(v)).z for v in o.bound_box)<12.5
permanent=[o for o in stage.objects if o.type=='MESH' and not o.parent]
mobile=[o for o in stage.all_objects if o.type=='MESH' and (o.parent or o not in permanent) and o.name.split('.')[0] not in ('sill','belt','lintel','pillar','door','trim','pane','split','roof','floor','slat','vent','light')]
s.frame_set(1)
fixed=tree(permanent,bpy.context.evaluated_depsgraph_get())
errors=set()
maximum=0
for f in range(201,337):
    s.frame_set(f)
    dg=bpy.context.evaluated_depsgraph_get()
    for i,tag in enumerate('BA'):
        car=O['coach-'+tag.lower()+'-suspension']
        ramp=O['Rampe'+tag].evaluated_get(dg)
        sign=1-i*2
        for y in (-3,3):
            for point in (car.matrix_world@V((32*sign,y,0)),V((164.32*i+41.5*sign,y,-3))):
                maximum=max(maximum,min((ramp.matrix_world@v.co-point).length for v in ramp.data.vertices))
    assert all(abs(w.location.z-.9+2.2)<.0001 and not w.parent for w in wheels)
    parts=[o for o in creature.objects if o.type=='MESH' and low(o.evaluated_get(dg))]
    if parts:
        moving=tree(mobile,dg)
        for o in parts:
            b=tree([o],dg)
            if b.overlap(moving) or b.overlap(fixed):errors.add((o.name,f))
print('Raccords maximaux',maximum,'Contacts avec accès et pont',sorted(errors)[:8])
assert maximum<.001 and not errors
if '--movie' in sys.argv:
    slow=bpy.data.movieclips.load(str(src.with_name(src.stem+'-slow.mp4')))
    print('Ralenti',slow.frame_duration,slow.fps,tuple(slow.size))
    assert slow.frame_duration==111 and abs(slow.fps-12)<.01 and tuple(slow.size)==(1440,810)
