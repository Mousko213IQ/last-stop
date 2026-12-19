"""Pose de présentation sur le rebord, indépendante de la marche."""
from pathlib import Path
import bpy
from mathutils import Vector as V, Quaternion as Q
from math import pi
s=bpy.context.scene
out=Path(bpy.data.filepath).parent
s.frame_set(222)
s.timeline_markers.clear()
rig=bpy.data.objects['monster-02-rig']
carrier=bpy.data.objects['creature-placement']
pb=rig.pose.bones
for ob in (rig,carrier):
    ob.animation_data_clear()
carrier.location.x+=15.5
bpy.context.view_layer.update()
def rot(a,v):return Q({'X':(1,0,0),'Y':(0,1,0),'Z':(0,0,1)}[a],v)
def turn(n,q):
    b=pb[n]
    m=b.bone.matrix_local.to_quaternion()
    b.rotation_quaternion=m.inverted()@q@m
def place(n,p):
    b=pb[n]
    b.location=b.bone.matrix_local.to_quaternion().inverted()@(rig.matrix_world.inverted()@V(p)-b.bone.head_local)
for side,tag in [(-1,'l'),(1,'r')]:
    place('wrist-ik-'+tag,(32.865,side*8.15,12.17))
    place('elbow-guide-'+tag,(30,side*23,28))
    turn('wrist-ik-'+tag,rot('X',.22))
    place('knee-guide-'+tag,(6,side*22,26))
turn('body',Q())
total=Q()
for i,w in enumerate([.42,.24,.14,.08,.05,.04,.02,.01]):
    q=rot('Z',-.275 if not i else 0)@rot('X',-.42*w)
    turn('neck-%02d'%i,q)
    total=total@q
turn('head',total.inverted()@rot('Z',pi-.04)@rot('X',.08)@rot('Y',.16))
bpy.context.view_layer.update()
cam=bpy.data.cameras.new('Portrait')
o=bpy.data.objects.new(cam.name,cam)
s.collection.objects.link(o)
s.camera=o
o.location=(80,-3,4.4)
o.rotation_euler=(V((26,0,15.4))-o.location).to_track_quat('-Z','Y').to_euler()
cam.lens=34
s.render.resolution_percentage=80
s.cycles.samples=24
import runpy
runpy.run_path(str(out.parent/'grin-tar.py'))['orient']()
s.render.image_settings.media_type='IMAGE'
s.render.image_settings.file_format='PNG'
s.render.filepath='//monster-02-portrait.png'
for screen in bpy.data.screens:
    for area in screen.areas:
        if area.type=='VIEW_3D': area.spaces.active.camera=o
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=str(out/'monster-02-portrait.blend'),compress=True)
bpy.ops.render.render(write_still=True)
