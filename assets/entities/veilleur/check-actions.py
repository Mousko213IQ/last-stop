from pathlib import Path
import bpy

scene = bpy.context.scene
rig = scene.objects['V01 · squelette']
def sample(name, frame):
    rig.animation_data.action = bpy.data.actions['V01_' + name]
    scene.frame_set(frame)
    return [v for bone in rig.pose.bones for row in bone.matrix for v in row]

for a, i, b, j in [
    ('Idle', 1, 'Idle', 61), ('Walk', 1, 'Walk', 51),
    ('Idle', 1, 'Observe', 1), ('Observe', 77, 'ReleaseSeat', 1),
    ('ReleaseSeat', 36, 'Grab', 1), ('Grab', 1, 'Grab', 95),
    ('Walk', 15, 'Freeze', 1)
]:
    error = max(abs(x-y) for x,y in zip(sample(a,i),sample(b,j)))
    print(a,i,b,j,error)
    assert error < .0001
print('Actions OK')
