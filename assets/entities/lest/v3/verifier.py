import bpy as b, sys
from pathlib import Path
from mathutils.bvhtree import BVHTree
s=b.context.scene
objects=s.objects
hook=objects['Crochet droit']
rail=objects['Lisse basse']
hand=objects['Poignet gauche']
fingers=[o for o in hand.children_recursive if o.type=='MESH']
def tree(obj):
    return BVHTree.FromPolygons([obj.matrix_world@v.co for v in obj.data.vertices],[tuple(p.vertices) for p in obj.data.polygons])
bar=tree(rail)
anchor=hook.matrix_world.copy()
floor=[]
hits=[]
for f in range(1,181):
    s.frame_set(f)
    assert hook.matrix_world==anchor
    for name in ['Bras gauche','Avant-bras','Coude']:
        if tree(objects[name]).overlap(bar):hits.append((f,name))
    for n,m in [('Tendon droit','Embase droite'),('Embase droite','Noyau'),('Épaule','Embase gauche'),('Embase gauche','Noyau'),('Tendon droit','Coude droit')]:
        if not tree(objects[n]).overlap(tree(objects[m])):hits.append((f,'écart',n,m))
    dg=b.context.evaluated_depsgraph_get()
    arms={n:tree(objects[n]) for n in ('Bras gauche','Avant-bras','Coude','Bras droit','Tendon droit')}
    core=tree(objects['Noyau'])
    for o in objects:
        if o.name.startswith(('Gaine','Nœud','Brin libre','Torsade')):
            t=tree(o.evaluated_get(dg))
            if o.name.startswith(('Gaine','Nœud')) and not core.overlap(t):hits.append((f,'racine',o.name))
            if o.name.startswith('Brin libre'):
                adjacent=objects['Gaine'+o.name[len('Brin libre'):]]
                if not t.overlap(tree(adjacent.evaluated_get(dg))):hits.append((f,'brin',o.name))
            for n,arm in arms.items():
                if n=='Bras droit' and o.name.startswith('Torsade'):continue
                if arm.overlap(t):hits.append((f,n,o.name))
    for o in fingers:
        if tree(o).overlap(bar):hits.append((f,'barre',o.name))
    for n in ['Veste','Manche','Manche.001','Tête']:
        t=tree(objects[n])
        for o in fingers+[objects['Avant-bras'],objects['Coude']]:
            if tree(o).overlap(t):hits.append((f,n,o.name))
    floor.append((min((o.matrix_world@v.co).z for o in fingers for v in o.data.vertices),f))
    if f in (1,65,88,150):print(f,hand.location[:])
print('Sol',min(floor),'Contacts',hits[:10])
from collections import Counter
print(Counter(h[1:] for h in hits).most_common(15))
assert not hits and min(floor)[0]>0
if '--movie' in sys.argv:
    clip=b.data.movieclips.load(str(Path(b.data.filepath).with_name('lest-v3.mp4')))
    print(clip.frame_duration,clip.fps,tuple(clip.size))
    assert clip.frame_duration==180 and clip.fps==30

