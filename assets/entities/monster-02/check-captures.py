import bpy,sys
from mathutils.bvhtree import BVHTree
from pathlib import Path
src=Path(bpy.data.filepath)
assert src.stem in ('monster-02-captures','monster-02-captures-black')
if src.stem.endswith('-black'):
    wires=[o for o in bpy.data.collections['Étude · joueur et fil'].objects if o.type=='CURVE']
    assert len(wires)==3 and all(o.active_material.name=='Fil noir' for o in wires)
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

parts2=[o for o in bpy.data.collections['Étude · joueur et fil'].objects if o.type=='MESH' and o.parent!=O['Réanimation · repère de maquette']]
assert s.frame_end==510 and s.frame_start==1
reach=0
player=O['Joueur']
crossing=[]
for f in range(1,511):
    s.frame_set(f)
    dg=bpy.context.evaluated_depsgraph_get()
    body=tree([O[n].evaluated_get(dg) for n in ('neck','head','lens-l','lens-r','socket-l','socket-r')])
    man=tree([o.evaluated_get(dg) for o in parts2])
    assert not body.overlap(man),f
    i,t=divmod(f-1,170)
    t+=1
    wrist=rig.matrix_world@pb['hand-l'].head
    shoulder=rig.matrix_world@pb['upper-arm-l'].head
    reach=max(reach,(wrist-shoulder).length)
    assert (pb['hand-l'].head-pb['wrist-ik-l'].head).length<.001,f
    assert abs(pb['forearm-l'].scale.y-1)<.001
    if not i and 65<=t<=80:crossing.append(player.location.y)
    if t==105:assert abs((wrist-player.location).length-3.23)<.001
    if t>=138:
        assert abs(player.location.x-82.16)<.001 and abs(player.location.y+11)<.001
    if i==2 and 40<=t<=104:
        thread=O['Fil tendu'].evaluated_get(dg)
        if 55<=t<=98:
            pts=thread.data.splines[0].points
            assert (pts[0].co.xyz-wrist).length<1
            assert (pts[-1].co.xyz-player.location).length<2
        mesh=thread.to_mesh()
        try:
            verts=[v.co.copy() for v in mesh.vertices]
            faces=[tuple(p.vertices) for p in mesh.polygons]
            if bridge.overlap(BVHTree.FromPolygons(verts,faces)):hits.setdefault('fil',[]).append(f)
        finally:
            thread.to_mesh_clear()
    if bridge.overlap(man):
        for o in parts2:
            if bridge.overlap(tree([o.evaluated_get(dg)])): hits.setdefault('joueur '+o.name,[]).append(f)
    for ob in parts+[O['head'],O['neck']]:
        o=ob.evaluated_get(dg)
        mesh=tree([o])
        if bridge.overlap(mesh):hits.setdefault(ob.name,[]).append(f)
        if ob in parts and body.overlap(mesh):hits.setdefault('self '+ob.name,[]).append(f)
        if man.overlap(mesh):hits.setdefault('prise '+ob.name,[]).append(f)
for k,v in hits.items(): print(k,[(i,j)for i,j in zip([i for i in v if i-1 not in v],[j for j in v if j+1 not in v])][:10])
print('Portée maximale épaule-poignet',reach,'Passage de la vitre',crossing[0],crossing[-1])
assert crossing[0]>-11 and crossing[-1]<-12 and reach<35.41 and not hits
if '--movie' in sys.argv:
    clip=bpy.data.movieclips.load(str(src.with_suffix('.mp4')))
    print('Film',clip.frame_duration,clip.fps,tuple(clip.size))
    assert clip.frame_duration==510 and abs(clip.fps-30)<.01 and tuple(clip.size)==(1920,1080)
