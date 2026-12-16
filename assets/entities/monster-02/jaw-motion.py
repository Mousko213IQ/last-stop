"""V4.5 : suivi du regard et flexion du cou pendant le pivot de la mâchoire."""
from pathlib import Path
from math import radians
import bpy
from mathutils import Quaternion, Vector

src=Path(bpy.data.filepath)
assert bpy.app.background and src.stem=='monster-02-jaw-curve'
s=bpy.context.scene
rig=bpy.data.objects['monster-02-rig']
bones=[rig.pose.bones['neck-%02d'%i] for i in range(4,8)]+[rig.pose.bones['head']]
def ease(x):
    x=max(0,min(1,x))
    return x*x*(3-2*x)
def turn(axis,degrees):
    return Quaternion(Vector(axis),radians(degrees))

s.frame_set(91)
prev=[b.rotation_quaternion.copy() for b in bones]
old=(rig.matrix_world@bones[-1].matrix).to_quaternion()
s.frame_set(92)
world=[(rig.matrix_world@b.matrix).to_quaternion() for b in bones]
local=[b.rotation_quaternion.copy() for b in bones]
velocity=world[-1]@old.inverted()
if velocity.w<0: velocity.negate()
# Continuer l'inclinaison déjà amorcée à 91 et la laisser s'éteindre.
for f in range(92,116):
    t=f-92
    parent=Quaternion()
    for i,b in enumerate(bones):
        if i<4:
            # La flexion descend progressivement vers la tête.
            u=t-i*.78
            draw=ease(u/6.7)
            lean=ease((u-6.1)/7.6)
            relax=ease((u-14)/8.5)
            influence=(.22,.55,.84,1)[i]
            pitch=(-1.05*draw+4.55*lean-.82*relax)*influence
            bank=(.6*draw-2.1*lean+.38*relax)*influence
            delta=turn((1,0,0),pitch)@turn((0,1,0),bank)
        else:
            follow=Quaternion(velocity.axis,velocity.angle*3.1*(1-(1-min(t/9.3,1))**3))
            open_jaw=ease((t-6.3)/7.8)
            settle=ease((t-14.1)/10)
            roll=6.5*open_jaw-2.1*settle
            nod=3.0*ease((t-5)/7)-4.5*ease((t-12)/7.2)+.55*ease((t-19)/6)
            delta=turn((0,1,0),roll)@turn((1,0,0),nod)@follow
        q=local[i]@world[i].inverted()@parent.inverted()@delta@world[i]
        q.normalize()
        if q.dot(prev[i])<0: q.negate()
        b.rotation_quaternion=q
        b.keyframe_insert(data_path='rotation_quaternion',frame=f)
        prev[i]=q.copy()
        parent=delta
s.frame_set(67)
s.render.filepath='//monster-02-jaw-motion.mp4'
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=str(src.with_name('monster-02-jaw-motion.blend')),compress=True)
