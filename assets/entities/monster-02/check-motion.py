"""Contrôle du fichier de démonstration après réouverture dans Blender."""
from pathlib import Path
import bpy
from mathutils import Vector
from math import degrees

sc=bpy.context.scene
rig=bpy.data.objects['monster-02-rig']
pb=rig.pose.bones
parts=[o for o in bpy.data.collections['monster-02'].objects if o.type=='MESH']
assert (sc.frame_start,sc.frame_end,sc.render.fps)==(1,360,30)
assert rig.animation_data.action
assert len(parts)>0
max_error=0
max_turn=(0,0,'')
cuts={m.frame:m.camera.name for m in sc.timeline_markers if m.camera}
assert sorted(cuts)==[1,61,131,251,316]
prev={}
hits={}
stride=Path(bpy.data.filepath).stem=='monster-02-heavy'
plants={}
for f in range(1,361):
    sc.frame_set(f)
    dg=bpy.context.evaluated_depsgraph_get()
    assert sc.camera.name==cuts[max(k for k in cuts if k<=f)]
    if 273<=f<=315:
        u=(f-273)/42
        expected=Vector((164.32*u,0,18.5+120*u*(1-u)))
        assert (pb['body'].head-expected).length<.001
    for suffix in ('-l','-r'):
        wrist=(pb['hand'+suffix].head-pb['wrist-ik'+suffix].head).length
        ankle=(pb['ankle'+suffix].tail-pb['foot-ik'+suffix].head).length
        max_error=max(max_error,wrist,ankle)
        if stride and 131<=f<=250:
            for name in ('hand','ankle'):
                joint=pb[name+suffix]
                point=joint.head if name=='hand' else joint.tail
                y0=15.015 if name=='hand' else 11.6
                if abs(point.z-y0)<.001:
                    track=plants.setdefault(name+suffix,[])
                    if not track or track[-1][-1][0]!=f-1:
                        track.append([])
                    track[-1].append((f,point.copy()))
    for bone in pb:
        if not bone.bone.use_deform:
            continue
        q=bone.matrix.to_quaternion()
        if f not in (1,131):
            a=degrees(q.rotation_difference(prev[bone.name]).angle)
            max_turn=max(max_turn,(min(a,360-a),f,bone.name))
        prev[bone.name]=q
    # Test de sommets contre des enveloppes simplifiées avec tolérance de 0,02 stud.
    # Les arêtes, les collisions internes et les positions entre images restent hors test.
    for ob in parts:
        obj=ob.evaluated_get(dg)
        m=obj.matrix_world
        if min((m@Vector(v)).z for v in obj.bound_box)>12.8:
            continue
        for v in obj.data.vertices:
            x,y,z=m@v.co
            x=min(abs(x),abs(x-164.32))
            if z< -5.73 or (x<32 and abs(y)<12 and z<11.58) or (abs(x-15)<3.5 and abs(y)<2.5 and z<12.78):
                hits.setdefault(ob.name,[]).append(f)
                break
print('IK',max_error,'rotation maximale entre images hors coupe',max_turn,'contacts indésirables',hits)
assert max_error<.001 and not hits
if stride:
    assert len(plants)==4
    for limb,track in plants.items():
        assert len(track)==3
        assert all((pt-group[0][1]).length<.001 for group in track for _,pt in group)
        assert all(abs(track[i+1][0][1].x-track[i][0][1].x-6)<.001 for i in range(2))
        print(limb,[(group[0][0],group[-1][0]) for group in track])
print('360 images, 5 plans, trajectoire vérifiée')
if '--movie' in __import__('sys').argv:
    path=Path(bpy.data.filepath).with_suffix('.mp4')
    clip=bpy.data.movieclips.load(str(path))
    print('Vidéo',clip.frame_duration,clip.fps,tuple(clip.size))
    assert clip.frame_duration==360 and abs(clip.fps-30)<.01 and tuple(clip.size)==(960,540)
