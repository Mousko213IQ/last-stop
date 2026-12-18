import bpy as b, sys
from pathlib import Path
from mathutils.bvhtree import BVHTree
s=b.context.scene
objects=s.objects
hook=objects['Crochet droit']
rail=objects['Main courante']
hand=objects['Poignet gauche']
fingers=[o for o in hand.children_recursive if o.type=='MESH']
def tree(obj):
    return BVHTree.FromPolygons([obj.matrix_world@v.co for v in obj.data.vertices],[tuple(p.vertices) for p in obj.data.polygons])
bar=tree(rail)
anchor=hook.matrix_world.copy()
floor=[]
hits=[]
for f in range(1,151):
    s.frame_set(f)
    assert hook.matrix_world==anchor
    for name in ['Bras gauche','Avant-bras','Coude']:
        if tree(objects[name]).overlap(bar):hits.append((f,name))
    floor.append((min((o.matrix_world@v.co).z for o in fingers for v in o.data.vertices),f))
    if f in (1,65,88,150):print(f,hand.location[:])
print('Sol',min(floor),'Contacts',hits[:10])
assert not hits and min(floor)[0]>0
if '--movie' in sys.argv:
    clip=b.data.movieclips.load(str(Path(b.data.filepath).with_name('lest.mp4')))
    print(clip.frame_duration,clip.fps,tuple(clip.size))
    assert clip.frame_duration==150 and clip.fps==30
