"""Contrôle des exports et de la continuité du faisceau dans les deux scènes."""
from pathlib import Path
import bpy
from mathutils import Vector

path = Path(bpy.data.filepath)
s = bpy.context.scene
film = bpy.data.movieclips.load(str(path.with_suffix('.mp4')))
assert film.frame_duration == 180 and abs(film.fps-30)<.01 and tuple(film.size)==(1152,648)
r = bpy.data.objects['monster-02-rig']
spot = bpy.data.objects['Regard']
points = []
align = []
for f in range(1,181):
    s.frame_set(f)
    h = r.matrix_world @ r.pose.bones['head'].matrix
    points.append(h.translation)
    ray = spot.matrix_world.to_quaternion() @ Vector((0,0,-1))
    align.append(ray.dot(h.to_quaternion() @ Vector((0,1,0))))
    if path.stem == 'balayage-interrompu' and 74 <= f <= 117:
        pos = spot.matrix_world.translation
        hit = pos + ray*((-3.45-pos.z)/ray.z)
        assert (hit-Vector((67,0,-3.45))).length < .01, (f,hit)
step = max((a-b).length for a,b in zip(points,points[1:]))
print(path.name, film.frame_duration, film.fps, tuple(film.size), min(align), step)
assert min(align) > .999 and step < .5
