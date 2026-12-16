"""Contrôle du pont et des deux passages en plus de la vérification des appuis."""
from pathlib import Path
import runpy
import bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree

runpy.run_path(str(Path(__file__).with_name('check-grip.py')))
scene=bpy.context.scene
objects=bpy.data.objects
stage=bpy.data.collections['studio-reference-only']
creature=bpy.data.collections['monster-02']
wheels=[o for o in stage.objects if o.name.startswith('Roue')]
assert len(wheels)==16
for o in wheels:
    assert abs(abs(o.location.y)-3.6)<.001 and abs(o.location.z-.9+2.2)<.001
for key,c,d in [('B',0,1),('A',164.32,-1)]:
    group=bpy.data.collections['Passage'+key]
    assert len(group.objects)==84
    ramp=objects['Rampe'+key]
    for x,z in [(32,0),(41.5,-3)]:
        for y in [-3,3]:
            assert min((v.co-Vector((c+d*x,y,z))).length for v in ramp.data.vertices)<.001
for key,z in [('Tablier',-3.5),('Ballast',-3),('Rail',-2.2),('Rail.001',-2.2)]:
    assert abs(max(v.co.z for v in objects[key].data.vertices)-z)<.001

verts,faces=[],[]
def append_mesh(o):
    offset=len(verts)
    verts.extend(o.matrix_world@v.co for v in o.data.vertices)
    faces.extend(tuple(offset+i for i in p.vertices) for p in o.data.polygons)
for o in stage.all_objects:
    if o.type=='MESH' and (not o.parent or o.name.startswith('end')):
        append_mesh(o)
bridge=BVHTree.FromPolygons(verts,faces)
top=max(v.z for v in verts)
lowest=float('inf')
for f in range(1,337):
    scene.frame_set(f)
    dg=bpy.context.evaluated_depsgraph_get()
    for key in ('a','b'):
        car=objects['coach-'+key+'-suspension']
        assert car.location.z==0 and car.rotation_euler.to_matrix().is_identity
    for part in creature.objects:
        if part.type!='MESH': continue
        o=part.evaluated_get(dg)
        if min((o.matrix_world@Vector(v)).z for v in o.bound_box)>top: continue
        verts,faces=[],[]
        append_mesh(o)
        lowest=min(lowest,min(v.z for v in verts))
        assert not bridge.overlap(BVHTree.FromPolygons(verts,faces)), (f,o.name)
print('336 images sans contact avec le pont ou les accès. Point bas relatif au plancher',lowest)
