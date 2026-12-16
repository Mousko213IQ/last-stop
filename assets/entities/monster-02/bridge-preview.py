import bpy
from mathutils import Vector
s=bpy.context.scene
s.frame_set(222)
s.timeline_markers.clear()
cam=bpy.data.cameras.new('Depuis la voie')
o=bpy.data.objects.new(cam.name,cam)
s.collection.objects.link(o)
s.camera=o
o.location=(76,-13,2.4)
o.rotation_euler=(Vector((25,0,10.5))-o.location).to_track_quat('-Z','Y').to_euler()
cam.lens=30
s.render.resolution_percentage=60
s.cycles.samples=16
s.render.image_settings.media_type='IMAGE'
s.render.image_settings.file_format='PNG'
s.render.filepath='//monster-02-bridge.png'
bpy.ops.render.render(write_still=True)
