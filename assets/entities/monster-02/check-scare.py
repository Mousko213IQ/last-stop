"""Contrôle du plan à la vitre dans le repère du wagon B."""
import bpy,sys
from pathlib import Path
src=Path(bpy.data.filepath)
motion=src.stem=='monster-02-jaw-motion'
curved=motion or src.name=='monster-02-jaw-curve.blend'
jaw=curved or src.name=='monster-02-jaw.blend'
assert jaw or src.name=='monster-02-scare.blend'
s=bpy.context.scene
parts=[o for o in bpy.data.collections['monster-02'].objects if o.name.split('-')[0] in ('Rictus','head','lens','socket')]
assert len(parts)==6
limit=-100
angles=[]
positions=[]
for f in range(67,116):
    s.frame_set(f)
    dg=bpy.context.evaluated_depsgraph_get()
    for o in parts:
        e=o.evaluated_get(dg)
        limit=max(limit,max((e.matrix_world@v.co).y for v in e.data.vertices))
    assert s.camera.location.y>-11
    if jaw:
        if motion and f>=91:
            rig=bpy.data.objects['monster-02-rig']
            pose=rig.matrix_world@rig.pose.bones['head'].matrix
            if positions:
                assert (positions[-1]-pose.translation).length<.25
                assert abs(previous.dot(pose.to_quaternion()))>.9995
            positions.append(pose.translation.copy())
            previous=pose.to_quaternion()
        if curved:
            keys=bpy.data.objects['Rictus'].data.shape_keys.key_blocks
            angle=sum(i*keys['Pivot %02d'%i].value for i in range(1,13))/1.2
            assert abs(angle-bpy.data.objects['monster-02-rig']['ouverture'])<.0001
            angles.append(angle)
        if f>=92:
            mesh=bpy.data.objects['Rictus'].evaluated_get(dg).data
            lengths=[(mesh.vertices[i].co-mesh.vertices[i+24].co).length for i in range(441,1066,25)]
            if f==92:
                initial=lengths
                camera=s.camera.matrix_world.copy()
            assert s.camera.matrix_world==camera
            assert max(abs(a-b) for a,b in zip(initial,lengths))<.0001
    else:
        assert bpy.data.objects['Rictus'].data.shape_keys.key_blocks['Mâchoire'].value==bpy.data.objects['head'].data.shape_keys.key_blocks['Mâchoire'].value
print('Jeu minimal avec la paroi',-12-limit)
if motion:
    travel=max(p.y for p in positions)-min(p.y for p in positions)
    print('Amplitude du mouvement vers la vitre',travel)
    assert .5<travel<1.5
assert limit < -12
if curved:
    print('Angles 93–108', [round(a,2) for a in angles[26:42]])
    assert angles[26]==0 and angles[33]<1 and abs(angles[41]-10)<.001
    assert all(a<=b+.0001 for a,b in zip(angles,angles[1:]))
    if '--movie' in sys.argv:
        slow=bpy.data.movieclips.load(str(src.with_name(src.stem+'-slow.mp4')))
        assert slow.frame_duration==27 and abs(slow.fps-10)<.01
if '--movie' in sys.argv:
    clip=bpy.data.movieclips.load(str(src.with_suffix('.mp4')))
    print(clip.frame_duration,clip.fps,tuple(clip.size))
    assert clip.frame_duration==49 and abs(clip.fps-30)<.01 and tuple(clip.size)==(1920,1080)
