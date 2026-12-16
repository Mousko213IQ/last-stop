"""Étude du scan depuis la vitre, à lancer sur monster-02-weight.blend."""
import bpy, sys, wave
import numpy as np
from pathlib import Path
from mathutils import Matrix, Vector

src = Path(bpy.data.filepath)
assert src.stem == 'monster-02-weight'
back = '--contre-regard' in sys.argv
stem = 'contre-regard' if back else 'scan'
duration = 9 if back else 6
rate = 48000
t = np.arange(rate*duration)/rate
pulse = np.zeros_like(t)
beats = [(1.02,.27),(1.84,.56),(2.57,.9),(3.2,1),(3.84,.73),(4.58,.32)]
if back:
    beats += [(5.95,.49),(6.51,.85),(6.96,1),(7.39,1),(7.8,.96),(8.2,1),(8.60,.91)]
for onset, strength in beats:
    for delay, hz, gain in [(0,67,1),(.172,89,.54)]:
        u = np.maximum(0,t-onset-delay)
        phase = 2*np.pi*(hz*u+.85*(1-np.exp(-34*u)))
        pulse += strength*gain*(1-np.exp(-210*u))*np.exp(-22*u)*(np.sin(phase)+.29*np.sin(2*phase))
pulse *= .095/np.max(np.abs(pulse))
# Souffle sourd du wagon, absent de la piste isolée.
noise = np.random.default_rng(42).normal(size=len(t))
air = np.convolve(noise,np.hanning(240)/240,'same')
bed = (.22*air+.009*np.sin(2*np.pi*52*t)) * np.minimum(1,np.minimum(t,duration-t)*4)
for name, data in [('coeur-'+stem,pulse),(stem+'-mix',pulse+bed)]:
    with wave.open(str(src.with_name(name+'.wav')),'wb') as out:
        out.setparams((1,2,rate,0,'NONE',''))
        out.writeframes((data*32767).astype('<i2').tobytes())

s = bpy.context.scene
s.frame_set(51)
cam = s.camera
s.timeline_markers.clear()
s.camera = cam
rig = bpy.data.objects['monster-02-rig']
for o in (rig,cam,bpy.data.objects['creature-placement']):
    if o.animation_data:
        o.animation_data.action = None
rig['ouverture'] = 0.
rig['menace'] = .05
neck, head = [rig.pose.bones[n] for n in ('neck-04','head')]
base = neck.matrix.copy()
world = rig.matrix_world.copy()
axis = world.to_quaternion().inverted() @ Vector((0,1,0))
orig = (world@head.matrix).to_quaternion()
def ease(a,b,f):
    u = min(1,max(0,(f-a)/(b-a)))
    return u*u*(3-2*u)

if back:
    # Les deux optiques partagent le même matériau. Couper aussi le reflet blanc.
    lens = bpy.data.materials['headlight']
    shader = next(n for n in lens.node_tree.nodes if n.type == 'BSDF_PRINCIPLED')
    power = shader.inputs['Emission Strength']
    tint = shader.inputs['Base Color']
    lit = power.default_value, tuple(tint.default_value)
    blinks = (80,88)
    for f in blinks:
        for frame, on in [(f-1,True),(f,False),(f+2,False),(f+3,True)]:
            power.default_value, tint.default_value = lit if on else (0.,(.004,.006,.009,1.))
            for socket in (power,tint):
                socket.keyframe_insert('default_value',frame=frame)
    for f, label in [(blinks[0],'Clignotement 1'),(blinks[1],'Clignotement 2'),(140,'Faux départ'),(176,'Retour'),(210,'Détection'),(225,'Ouverture')]:
        s.timeline_markers.new(label,frame=f)
    for f,v in [(1,0.),(210,0.),(215,.65),(223,9.3),(226,10.),(238,7.6),(260,8.2),(270,7.9)]:
        rig['ouverture'] = v
        rig.keyframe_insert(data_path='["ouverture"]',frame=f)
    for name in ('coach-a-suspension','coach-b-suspension'):
        bpy.data.objects[name].animation_data.action = None
    cam_start = cam.location.copy()
    pitch_axis = world.to_quaternion().inverted() @ Vector((1,0,0))

for f in range(1,duration*30+1):
    swing = .16-.17*ease(6,84,f)-.15*ease(108,175,f)
    pitch = Matrix.Identity(4)
    if back:
        swing = .16-.17*ease(6,84,f)-.43*ease(108,152,f)+.47*ease(170,190,f)-.04*ease(190,198,f)-.09*ease(210,222,f)
        lean = -.09*ease(116,155,f)+.13*ease(175,193,f)+.147*ease(211,227,f)-.035*ease(227,242,f)
        pitch = Matrix.Rotation(lean,4,pitch_axis)
        # Le joueur fait un pas de côté pendant la fixation.
        cam.location = cam_start + Vector((1.85*ease(195,211,f),0,-.11*np.sin(np.pi*ease(195,211,f))))
        cam.keyframe_insert('location',frame=f)
    pivot = Matrix.Translation(base.translation)
    neck.matrix = pivot @ pitch @ Matrix.Rotation(swing,4,axis) @ pivot.inverted() @ base
    neck.keyframe_insert('rotation_quaternion', frame=f)
    bpy.context.view_layer.update()
    pos = (world@head.matrix).translation
    x = -4+13*ease(1,77,f)-1.3*ease(78,100,f)+14*ease(103,164,f)
    z = 5-2.6*ease(36,95,f)+2.5*ease(109,172,f)
    if back:
        x += -14.1*ease(166,183,f)+.7*ease(183,191,f)+1.85*ease(210,218,f)
        z += -1.6*ease(166,181,f)+1.3*ease(184,197,f)+1.4*ease(210,216,f)-1.6*ease(216,228,f)
    direction = (Vector((x,-4,z))-pos).normalized()
    q = (orig@Vector((0,1,0))).rotation_difference(direction)@orig
    head.matrix = world.inverted()@Matrix.LocRotScale(pos,q,Vector((1,1,1)))
    head.keyframe_insert('rotation_quaternion', frame=f)
    if back:
        head.keyframe_insert('location',frame=f)

s.frame_start,s.frame_end = 1,duration*30
s.render.resolution_percentage = 50
s.cycles.samples = 5
s.render.fps = 30
silent = src.parents[4]/'build'/(stem+'-silent.mp4')
silent.parent.mkdir(exist_ok=True)
s.render.filepath = str(silent)
s.render.ffmpeg.audio_codec = 'AAC'
s.render.ffmpeg.audio_bitrate = 192
s.render.use_sequencer = False
if '--optix' in sys.argv:
    p = bpy.context.preferences.addons['cycles'].preferences
    p.compute_device_type = 'OPTIX'
    p.refresh_devices()
    for dev in p.devices:
        dev.use = dev.type=='OPTIX'
    s.cycles.device = 'GPU'
    s.cycles.denoiser = 'OPTIX'
if '--preview' in sys.argv:
    s.render.image_settings.media_type = 'IMAGE'
    s.render.image_settings.file_format = 'PNG'
    for f in ((81,85,89,92) if back else (1,92,180)):
        s.frame_set(f)
        s.render.filepath = str(silent.parent/(stem+'%d.png'%f))
        bpy.ops.render.render(write_still=True)
else:
    if back and '--mix-only' not in sys.argv:
        s.frame_set(1)
        s.render.filepath = '//contre-regard-preview.mp4'
        s.render.use_sequencer = True
        audio = s.sequence_editor_create().strips.new_sound('Retour','//contre-regard-mix.wav',channel=1,frame_start=1)
        audio.sound.pack()
        bpy.ops.wm.save_as_mainfile(filepath=str(src.with_name(stem+'.blend')),compress=True,copy=True)
        s.sequence_editor_clear()
        s.render.use_sequencer = False
        s.render.filepath = str(silent)
    if '--mix-only' not in sys.argv:
        s.render.ffmpeg.audio_codec = 'NONE'
        bpy.ops.render.render(animation=True)
    s.render.resolution_x, s.render.resolution_y = 960, 540
    s.render.resolution_percentage = 100
    seq = s.sequence_editor_create()
    seq.strips.new_movie('Vitre',str(silent),channel=1,frame_start=1)
    seq.strips.new_sound('Scan',str(src.with_name(stem+'-mix.wav')),channel=2,frame_start=1)
    s.render.use_sequencer = True
    s.render.ffmpeg.audio_codec = 'AAC'
    s.render.filepath = '//'+stem+'.mp4'
    s.view_settings.view_transform = 'Standard'
    s.view_settings.look = 'None'
    s.view_settings.exposure = 0
    s.view_settings.gamma = 1
    bpy.ops.render.render(animation=True)
