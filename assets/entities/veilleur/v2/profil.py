"""Vue de contrôle latérale de l'approche à vitesse réelle."""
import bpy as b
from mathutils import Vector
import sys
s=b.context.scene
s.timeline_markers.clear()
cam=s.camera
for ob in s.objects:
    if ob.location.x < -3 and ob.name.split('.')[0] in ('Coque','Assise','Dossier','Socle','Liseré','Accoudoir'):
        ob.hide_render=True
cam.data.lens=18
cam.animation_data_clear()
for f in range(111,273):
    s.frame_set(f)
    y=s.objects['V01 · squelette'].location.y
    cam.location=(-11.28,y-1.6,4.37)
    cam.rotation_euler=(Vector((-1.55,y,5.05))-cam.location).to_track_quat('-Z','Y').to_euler()
    cam.keyframe_insert(data_path='location',frame=f)
s.render.resolution_x=864
s.render.resolution_y=576
s.frame_start,s.frame_end=111,272
s.cycles.samples=4
prefs=b.context.preferences.addons['cycles'].preferences
prefs.compute_device_type='OPTIX'
prefs.refresh_devices()
if any(d.type=='OPTIX' for d in prefs.devices):
    for d in prefs.devices:d.use=d.type=='OPTIX'
    s.cycles.device='GPU';s.cycles.denoiser='OPTIX'
if '--render' in sys.argv:
    s.render.filepath='//marche-profil.mp4'
    b.ops.render.render(animation=True)
else:
    s.render.image_settings.media_type='IMAGE'
    s.render.image_settings.file_format='PNG'
    s.frame_set(170)
    s.render.filepath='//profil.png'
    b.ops.render.render(write_still=True)
