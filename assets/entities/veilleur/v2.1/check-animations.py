"""Contrôles de la rencontre V01 après réouverture de la scène animée."""
from pathlib import Path
import sys
import bpy
from mathutils.bvhtree import BVHTree

scene = bpy.context.scene
rig = scene.objects['V01 · squelette']
body = scene.objects['Veilleur']
assert all(v.groups for v in body.data.vertices)
assert (scene.frame_start, scene.frame_end, scene.render.fps) == (1, 360, 30)
assert len([m for m in scene.timeline_markers if m.camera]) == 4
poses = rig.pose.bones
plants = {}
freeze = {}
errors = []
highest = 0
hands = []
clearance = []
def faces_for(name):
    group = body.vertex_groups[name].index
    vertices = {v.index for v in body.data.vertices if any(g.group == group for g in v.groups)}
    return [tuple(face.vertices) for face in body.data.polygons if face.vertices[0] in vertices]

head_faces = faces_for('head')
neck_faces = faces_for('neck')
for f in range(1, 361):
    scene.frame_set(f)
    world = rig.matrix_world
    t = f if f < 185 else max(185, f - 40)
    for side, starts in [('L', (121, 171, 221)), ('R', (146, 196))]:
        point = world @ poses['foot' + side].head
        if any(start < t < start + 25 for start in starts):
            plants.pop(side, None)
        else:
            errors.append(((point - plants.setdefault(side, point)).length, f, side))
        if f == 1:
            floor = point.z
        assert point.z >= floor - .001, (f, side, point)
    highest = max(highest, (world @ poses['head'].tail).z)
    mesh = body.evaluated_get(bpy.context.evaluated_depsgraph_get())
    points = [mesh.matrix_world @ v.co for v in mesh.data.vertices]
    assert min(p.z for p in points) > -.001, ('Sol', f)
    head = BVHTree.FromPolygons(points, head_faces)
    neck = BVHTree.FromPolygons(points, neck_faces)
    assert head.overlap(neck), ('Rupture tête-cou', f)
    if 316 <= f <= 338:
        for i in range(4):
            right, left = [world @ poses['tip'+k+str(i)].tail for k in 'RL']
            assert right.x < scene.camera.location.x < left.x, ('Doigts croisés', f)
    if 143 <= f <= 272:
        clearance.append((5.055 - max(abs(p.x) for p in points), f))
        assert max(p.z for p in points) < 10.77
    if 185 <= f <= 225:
        for bone in poses:
            values = [v for row in world @ bone.matrix for v in row]
            ref = freeze.setdefault(bone.name, values)
            assert max(abs(x-y) for x,y in zip(values,ref)) < .0001, (f, bone.name)
    if 310 <= f <= 338:
        hands.append(max((world @ poses['hand'+k].head - scene.camera.location).length for k in 'RL'))

print('Appui (erreur max, image, pied)', max(errors), 'Hauteur os', highest, 'Saisie', min(hands))
print('Marge latérale du corps pendant la marche (stud, image)', min(clearance))
assert min(clearance)[0] > 0
assert max(errors)[0] < .001
assert highest < 11
assert min(hands) < 1.6
if '--movie' in sys.argv:
    clip = bpy.data.movieclips.load(str(Path(bpy.data.filepath).with_suffix('.mp4')))
    print('Film', tuple(clip.size), clip.frame_duration, clip.fps)
    assert tuple(clip.size) == (1440, 900) and clip.frame_duration == 360 and abs(clip.fps-30) < .01
    side = bpy.data.movieclips.load(str(Path(bpy.data.filepath).with_name('marche-profil.mp4')))
    print('Profil', tuple(side.size), side.frame_duration, side.fps)
    assert side.frame_duration == 162 and abs(side.fps-30) < .01
print('V01 V2 OK')
