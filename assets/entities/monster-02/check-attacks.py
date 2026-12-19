import bpy,sys
from mathutils.bvhtree import BVHTree
from pathlib import Path
src=Path(bpy.data.filepath)
s=bpy.context.scene
O=bpy.data.objects
rig=O['monster-02-rig']
pb=rig.pose.bones
parts=[o for o in bpy.data.collections['monster-02'].objects if o.type=='MESH' and any(g.name.endswith('-l') and g.name.startswith(('forearm','upper-arm','hand')) or g.name.startswith(('digit-l','tip-l')) for g in o.vertex_groups)]
def tree(items):
    verts=[];faces=[]
    for o in items:
        n=len(verts)
        verts.extend(o.matrix_world@v.co for v in o.data.vertices)
        faces.extend(tuple(n+i for i in p.vertices) for p in o.data.polygons)
    return BVHTree.FromPolygons(verts,faces)
stage=bpy.data.collections['studio-reference-only']
bridge=tree([o for o in stage.all_objects if o.type=='MESH'])
hits={}
worst=0
assert src.stem=='monster-02-attacks' and s.frame_end==270 and s.render.fps==30
extension=0
rotations={}
for f in range(1,271):
    s.frame_set(f)
    dg=bpy.context.evaluated_depsgraph_get()
    body=tree([O[n].evaluated_get(dg) for n in ('neck','head','lens-l','lens-r','socket-l','socket-r')])
    for ob in parts+[O['head'],O['neck']]:
        o=ob.evaluated_get(dg)
        mesh=tree([o])
        if bridge.overlap(mesh):hits.setdefault(ob.name,[]).append(f)
        if ob in parts and body.overlap(mesh):hits.setdefault('self '+ob.name,[]).append(f)
    err=(pb['hand-l'].head-pb['wrist-ik-l'].head).length
    worst=max(err,worst)
    extension=max(extension,pb['forearm-l'].scale.y)
    if f<=180:assert abs(pb['forearm-l'].scale.y-1)<.001
    for n in ('head','upper-arm-l','forearm-l','hand-l'):
        q=pb[n].matrix.to_quaternion()
        if f not in (1,91,181):assert abs(q.dot(rotations[n]))>.98,(f,n)
        rotations[n]=q
    if f in (55,145,235):
        ob=O['talon-l1'].evaluated_get(dg)
        p=ob.matrix_world@ob.data.vertices[-1].co
        if f==55:
            assert abs(p.x-8.5)<1 and abs(p.y+2.5)<.2 and abs(p.z-4)<.2
        else:
            assert abs(p.z+3.5)<.01 and abs(p.x-(46 if f==145 else 129))<.1
        print(f,'pointe',ob.matrix_world@ob.data.vertices[-1].co,'extension',pb['forearm-l'].scale.y)
print('Ecarts',worst)
for k,v in hits.items():print(k,min(v),max(v),len(v))
assert not hits and worst<.001
print('Extension maximale',extension)
if '--movie' in sys.argv:
    clip=bpy.data.movieclips.load(str(src.with_suffix('.mp4')))
    print('Film',clip.frame_duration,clip.fps,tuple(clip.size))
    assert clip.frame_duration==270 and abs(clip.fps-30)<.01 and tuple(clip.size)==(1920,1080)
