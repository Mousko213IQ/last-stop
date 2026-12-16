"""Plan à la vitre, éclairage de présentation. Aucun changement enregistré dans le rig."""
import bpy
s=bpy.context.scene
s.frame_set(82)
s.world.node_tree.nodes.get('Background').inputs[1].default_value=.085
for o in s.objects:
    if o.type=='LIGHT':
        o.data.energy*=.12
lamp=bpy.data.lights.new('Alarme','AREA')
lamp.energy=220
lamp.color=(1,.022,.005)
lamp.size=2.5
o=bpy.data.objects.new(lamp.name,lamp)
s.collection.objects.link(o)
o.location=(6.1,-10,5.6)
from mathutils import Vector
o.rotation_euler=(Vector((9,-18,8))-o.location).to_track_quat('-Z','Y').to_euler()
s.render.resolution_percentage=60
s.cycles.samples=24
s.render.image_settings.media_type='IMAGE'
s.render.image_settings.file_format='PNG'
s.render.filepath='//monster-02-window.png'
bpy.ops.render.render(write_still=True)
