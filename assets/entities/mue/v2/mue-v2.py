"""Mue V2. Exécuter sur la scène mue.blend de la première version."""
from pathlib import Path
import bpy as b, sys
from math import sin, cos, exp
from mathutils import Vector as V
out=Path(__file__).parent
assert Path(b.data.filepath).resolve()==(out.parent/'mue.blend').resolve()
s=b.context.scene
group=b.data.collections['La Mue']
objects=list(group.objects)
def empty(name,parent,pos):
    obj=b.data.objects.new(name,None)
    group.objects.link(obj)
    obj.empty_display_size=.085
    obj.parent=parent
    obj.location=pos
    return obj

# Axe passant exactement par les deux griffes.
pivot=V((0,0,1.62))
root=empty('Suspension',None,group.objects['Corps'].location+pivot)
root.scale=(.85,)*3
body=empty('Origine',root,-pivot)
wings={}
for d in (-1,1):
    for j in range(3):
        wings[d,j]=empty('Charnière '+('G' if d<0 else 'D')+str(j+1),body,(d*.105,0,-.17))
def smooth(a,z,t):
    u=max(0,min(1,(t-a)/(z-a)))
    return u*u*(3-2*u)
def pulse(f,start,speed,decay):
    t=max(0,f-start)
    return sin(speed*t)*exp(-t/decay)
def angle(obj,f,angles):
    obj.rotation_euler=angles
    obj.keyframe_insert(data_path='rotation_euler',frame=f)

frames=range(1,121)
for f in frames:
    sway=.016*sin(.133*f)+.087*pulse(f,24,.165,21)-.113*pulse(f,70,.177,23)
    angle(root,f,(sway,0,0))
    for (d,j),hinge in wings.items():
        a=f-2*j-(2 if d>0 else 0)
        first=pulse(a,27,.295,13)
        second=pulse(a,72,.378,16)
        twitch=pulse(a,50,.62,5) if d<0 else 0
        # Les ailes se soulèvent avant de partir, puis reviennent en souplesse.
        tuck=smooth(56,64,a)-smooth(64,71,a)
        yaw=.12*first+.235*second-.12*tuck+.019*sin(.22*a)*smooth(20,40,a)
        pitch=-.048*first+.035*twitch+.044*second-.021*tuck
        angle(hinge,f,(.065*second,d*pitch,d*yaw))

def key(block,v,f):
    block.value=v
    block.keyframe_insert(data_path='value',frame=f)
for o in objects:
    o.parent=body
    o.location=(0,0,0)
    if not o.data.shape_keys:continue
    data=o.data.shape_keys
    data.animation_data_clear()
    base,wake,open_wide=data.key_blocks
    antenna=o.name.startswith('Antenne')
    d=-1 if 'G' in o.name else 1
    j=int(o.name[-1])-1 if o.name[-1].isdigit() else 0
    if antenna:
        # Deux extrémités par segment. Chaque joint reçoit le même décalage sur les deux pièces.
        ends=[]
        for i in [0,1]:
            k=int(o.name[-1])+i
            if not k:continue
            bend=o.shape_key_add(name='Flexion '+str(k),from_mix=False)
            bend.slider_min=-1
            for n in range(6*i,6*i+6):
                bend.data[n].co=base.data[n].co+V((d*.106,-.073,-.089))*(k/3)**1.4
            ends.append((k,bend))
    elif o.name!='Faille':
        hinge=wings[d,j]
        o.parent=hinge
        o.location=-hinge.location
    for f in frames:
        if antenna:
            a=f+(5 if d<0 else 2)
            for k,bend in ends:
                t=a-k*1.65
                wave=.16*sin(.242*t+d)+.55*pulse(t,13,.44,11)-.89*pulse(t,31,.34,15)+.85*pulse(t,74,.44,16)
                key(bend,wave,f)
        elif o.name=='Faille':
            a=f
        else:
            a=f-2*j-(2.5 if d>0 else 0)
        # Léger sursaut, pause d'observation, repli puis ouverture plus vive.
        u=.085*smooth(10,15,a)-.061*smooth(15,20,a)+.976*smooth(20,39,a)
        u-=.115*(smooth(55,63,a)-smooth(63,71,a))
        v=.80*smooth(64,77,a)+.20*smooth(69,84,a)
        key(wake,u*(1-v),f)
        key(open_wide,v,f)
s.frame_end=120
s.timeline_markers.clear()
shots=[(1,'M03-cocon'),(49,'M01-eveil'),(108,'M04-deploiement')]
for f,label in shots:s.timeline_markers.new(label,frame=f)
s.frame_set(1)
s.render.filepath='//Mue-V2-'
if '--preview' not in sys.argv:
    b.ops.wm.save_as_mainfile(filepath=str(out/'mue-v2.blend'),compress=True)
prefs=b.context.preferences.addons['cycles'].preferences
prefs.compute_device_type='OPTIX';prefs.refresh_devices()
if any(d.type=='OPTIX' for d in prefs.devices):
    for device in prefs.devices:device.use=device.type=='OPTIX'
    s.cycles.device='GPU';s.cycles.denoiser='OPTIX'
cam=s.camera
if '--preview' in sys.argv:
    shots=[(f,'test'+str(f)) for f in (1,31,49,74,108)]
    s.render.resolution_percentage=36
    s.cycles.samples=3
for f,label in shots:
    s.frame_set(f)
    s.render.filepath=str((out.parents[3]/'build' if '--preview' in sys.argv else out)/(label+'.png'))
    b.ops.render.render(write_still=True)
if '--render' in sys.argv:
    s.frame_set(49)
    view=cam.matrix_world.copy()

    origin=V((-8.46,1,7.86))
    cam.location=origin+V((4.1,-8.7,-2.8))
    cam.rotation_euler=(origin+V((1,0,-1.47))-cam.location).to_track_quat('-Z','Y').to_euler()
    cam.data.lens=27
    s.render.filepath=str(out/'wagon.png')
    b.ops.render.render(write_still=True)
    cam.matrix_world=view
    cam.data.lens=36
    s.render.image_settings.media_type='VIDEO'
    s.render.image_settings.file_format='FFMPEG'
    s.render.ffmpeg.format='MPEG4'
    s.render.ffmpeg.codec='H264'
    s.render.ffmpeg.constant_rate_factor='HIGH'
    s.render.resolution_percentage=75
    s.cycles.samples=4
    s.render.filepath=str(out/'deploiement.mp4')
    b.ops.render.render(animation=True)

