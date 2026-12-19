"""Images de contrôle des deux corrections en caméra joueur."""
import bpy as b
s=b.context.scene
s.render.image_settings.media_type='IMAGE'
s.render.image_settings.file_format='PNG'
s.render.resolution_percentage=80
s.cycles.samples=12
prefs=b.context.preferences.addons['cycles'].preferences
prefs.compute_device_type='OPTIX'
prefs.refresh_devices()
if any(d.type=='OPTIX' for d in prefs.devices):
    for d in prefs.devices:d.use=d.type=='OPTIX'
    s.cycles.device='GPU';s.cycles.denoiser='OPTIX'
for f,name in [(89,'observation'),(323,'saisie')]:
    s.frame_set(f)
    s.render.filepath='//'+name+'.png'
    b.ops.render.render(write_still=True)
