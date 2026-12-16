"""Contrôle du sourire sur la scène rouverte puis vérification du pont."""
import bpy,runpy,sys
from pathlib import Path
from mathutils import Vector
src=Path(bpy.data.filepath)
permanent=src.name=='monster-02-smile.blend'
assert permanent or src.name=='monster-02-threat.blend'
s=bpy.context.scene
rig=bpy.data.objects['monster-02-rig']
mouth=bpy.data.objects['Rictus']
head=bpy.data.objects['head']
assert len(mouth.data.shape_keys.key_blocks)==13
ink=bpy.data.materials['Vide'].node_tree.nodes['Principled BSDF']
for f in range(1,337):
    s.frame_set(f)
    dg=bpy.context.evaluated_depsgraph_get()
    m=rig['menace']
    assert 0<=m<=1
    assert abs(sum(k.value for k in list(mouth.data.shape_keys.key_blocks)[1:])-min(1,12*(1-m)))<.0001
    if permanent or f in (1,68,78,92,225,274,336):
        ob=mouth.evaluated_get(dg)
        center=head.evaluated_get(dg).matrix_world
        org=rig.matrix_world@rig.pose.bones['head'].head
        radii=[(ob.matrix_world@v.co-org).length/1.18 for v in ob.data.vertices]
        glow=ink.inputs['Emission Strength'].default_value
        if permanent:
            emission=bpy.data.materials['Ivoire'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value
            assert min(radii)>2.53 and abs(emission-(.24+2.16*m*m))<.001 and glow==0
            if f in (1,68,336): assert m==0
            if f in (92,225,274): assert m==1
            continue
        print(f,round(m,3),round(min(radii),3),round(max(radii),3),round(glow,3))
        if f in (1,68,336):
            assert m==0 and max(radii)<2.46 and glow==0
        elif f==78:
            assert .2<m<.3 and glow>.6
        else:
            assert m==1 and min(radii)>2.53 and glow==0
if '--movie' in sys.argv:
    clip=bpy.data.movieclips.load(str(src.with_name(src.stem+'-slow.mp4')))
    print('Ralenti',clip.frame_duration,clip.fps,tuple(clip.size))
    assert clip.frame_duration==40 and abs(clip.fps-10)<.01 and tuple(clip.size)==(1920,1080)
runpy.run_path(str(Path(__file__).with_name('check-bridge.py')))
