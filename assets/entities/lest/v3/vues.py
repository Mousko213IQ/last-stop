"""Contrôle du côté extérieur pour vérifier la liaison du crochet et la nuque."""
import bpy as b
from pathlib import Path
from mathutils import Vector
s=b.context.scene
cam=s.camera
cam.animation_data_clear()
cam.data.animation_data_clear()
prefs=b.context.preferences.addons['cycles'].preferences
prefs.compute_device_type='OPTIX'
prefs.refresh_devices()
if any(d.type=='OPTIX' for d in prefs.devices):
    for d in prefs.devices:d.use=d.type=='OPTIX'
    s.cycles.device='GPU';s.cycles.denoiser='OPTIX'
for name,f,p,target,lens in [('meches',88,(-.84,-7.2,1.21),(.02,1.12,1.02),76),('ensemble',1,(-4.3,-10,4.35),(.8,0,2.25),39),('epaule',80,(-4.3,4.35,2.85),(-1.21,1.15,1.14),47)]:
    s.frame_set(f)
    cam.location=p
    cam.rotation_euler=(Vector(target)-Vector(p)).to_track_quat('-Z','Y').to_euler()
    cam.data.lens=lens
    s.render.resolution_percentage=65
    s.render.filepath=str(Path(b.data.filepath).with_name(name+'.png'))
    b.ops.render.render(write_still=True)


