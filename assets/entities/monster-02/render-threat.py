"""Film de la V4 et ralenti du regard, sans modifier la scène source."""
import bpy,sys
from pathlib import Path
s=bpy.context.scene
stem=Path(bpy.data.filepath).stem
assert stem in ('monster-02-threat','monster-02-smile','monster-02-scare','monster-02-jaw','monster-02-jaw-curve','monster-02-jaw-motion','monster-02-weight','monster-02-leap','monster-02-attacks','monster-02-captures','monster-02-captures-black')
if '--optix' in sys.argv:
    p=bpy.context.preferences.addons['cycles'].preferences
    p.compute_device_type='OPTIX'
    p.refresh_devices()
    for dev in p.devices:
        dev.use=dev.type=='OPTIX'
    s.cycles.device='GPU'
    s.cycles.denoiser='OPTIX'
s.cycles.samples=6
if stem=='monster-02-leap':
    s.frame_start,s.frame_end=204,314
    s.render.fps=12
    s.render.resolution_percentage=75
    s.render.filepath='//'+stem+'-slow.mp4'
    bpy.ops.render.render(animation=True)
    s.render.resolution_percentage=100
    s.frame_start,s.frame_end=1,336
elif stem=='monster-02-weight':
    s.frame_start,s.frame_end=107,203
    s.render.fps=15
    s.render.resolution_percentage=50
    s.render.filepath='//'+stem+'-slow.mp4'
    bpy.ops.render.render(animation=True)
    s.render.resolution_percentage=100
    s.frame_start,s.frame_end=1,336
elif stem in ('monster-02-jaw-curve','monster-02-jaw-motion'):
    s.frame_start,s.frame_end=89,115
    s.render.fps=10
    s.render.filepath='//'+stem+'-slow.mp4'
    bpy.ops.render.render(animation=True)
    s.frame_start=67
elif stem not in ('monster-02-scare','monster-02-jaw','monster-02-attacks','monster-02-captures','monster-02-captures-black'):
    s.frame_start,s.frame_end=67,106
    s.render.fps=10
    s.render.filepath='//'+stem+'-slow.mp4'
    bpy.ops.render.render(animation=True)
    s.frame_start,s.frame_end=1,336
s.render.fps=30
s.render.filepath='//'+stem+'.mp4'
bpy.ops.render.render(animation=True)
