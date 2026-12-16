"""Orienter les gouttes selon la verticale de la pose choisie, avant déformation."""
import bpy
from mathutils import Vector as V

def orient():
    rig=bpy.data.objects['monster-02-rig']
    bpy.context.view_layer.update()
    for o in bpy.data.collections['monster-02'].objects:
        if not o.name.startswith('Suintement'): continue
        bone=rig.pose.bones[o.vertex_groups[0].name]
        mat=rig.matrix_world@bone.matrix@bone.bone.matrix_local.inverted()
        down=mat.to_3x3().inverted()@V((0,0,-1))
        down.normalize()
        center=sum((v.co for v in o.data.vertices[:7]),V())/7
        old=V(o['bas']) if 'bas' in o else V((0,0,-1))
        offset=.68 if bone.name.startswith('upper') else .42
        base=center-old*offset
        rot=old.rotation_difference(down)
        for v in o.data.vertices:
            v.co=base+rot@(v.co-base)
        o['bas']=tuple(down)
        o.data.update()
