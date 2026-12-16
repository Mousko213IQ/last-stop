"""Reprise latérale à demi-vitesse, sans coupe. Ne réenregistre pas la scène."""
import bpy
import sys
from pathlib import Path
from mathutils import Vector
from math import sin, pi

sc=bpy.context.scene
assert bpy.app.background and Path(bpy.data.filepath).name=='monster-02-grip.blend'
sc.timeline_markers.clear()
# Doubler les intervalles en conservant l'interpolation du squelette et des suspensions.
for action in bpy.data.actions:
    for layer in action.layers:
        for strip in layer.strips:
            for bag in strip.channelbags:
                for curve in bag.fcurves:
                    for key in curve.keyframe_points:
                        key.co.x*=2
                        key.handle_left.x*=2
                        key.handle_right.x*=2
                    curve.update()
sc.frame_start=408
sc.frame_end=647
cam=bpy.data.objects.new('replay',bpy.data.cameras.new('replay'))
sc.collection.objects.link(cam)
sc.camera=cam
cam.data.lens=44
def ease(t):
    t=max(0,min(1,t))
    return t*t*(3-2*t)

for f in range(sc.frame_start,sc.frame_end+1):
    t=f/2
    track=ease((t-222)/62)
    u=max(0,min(1,(t-232)/42))
    arch=sin(pi*u)
    x=164.32*track
    cam.location=(x+10,-111-49*arch,20+15*arch)
    cam.rotation_euler=(Vector((x+3,0,16+25*arch))-cam.location).to_track_quat('-Z','Y').to_euler()
    cam.keyframe_insert(data_path='location',frame=f)
    cam.keyframe_insert(data_path='rotation_euler',frame=f)

sc.render.resolution_percentage=50
sc.cycles.samples=10
sc.render.filepath='//monster-02-grip-slow.mp4'
if '--optix' in sys.argv:
    prefs=bpy.context.preferences.addons['cycles'].preferences
    prefs.compute_device_type='OPTIX'
    prefs.refresh_devices()
    for dev in prefs.devices:
        dev.use=dev.type=='OPTIX'
    sc.cycles.device='GPU'
    sc.cycles.denoiser='OPTIX'
sc.frame_set(548)
pivot=bpy.data.objects['monster-02-rig']
assert abs((pivot.matrix_world@pivot.pose.bones['body'].head).x-166.32)<.001
if '--render' in sys.argv:
    bpy.ops.render.render(animation=True)
