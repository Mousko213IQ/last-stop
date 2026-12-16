"""V4.6 — assembler l'inspection V4.5 et le pont, puis travailler les appuis."""
from pathlib import Path
import bpy
from mathutils import Vector as V, Quaternion as Q
from math import radians
src=Path(bpy.data.filepath)
assert src.name=='monster-02-jaw-motion.blend' and bpy.app.background
s=bpy.context.scene
objects=bpy.data.objects
rig=objects['monster-02-rig']
carrier=objects['creature-placement']
pb=rig.pose.bones
s.frame_start,s.frame_end=1,336
def ease(x):
    x=max(0,min(1,x))
    return x*x*(3-2*x)
def pulse(f,a,b,c):
    return ease((f-a)/(b-a))-ease((f-b)/(c-b))
def curves(action):
    return action.layers[0].strips[0].channelbags[0].fcurves
def shift(action):
    for curve in curves(action):
        for p in curve.keyframe_points:
            p.co_ui.x-=23
        curve.update()
for o in (rig,carrier,objects['01  Envergure']):
    shift(o.animation_data.action)
names=['monster-02-grip','creature-placementAction']
with bpy.data.libraries.load(str(src.with_name('monster-02-smile.blend'))) as (data,target):
    target.actions=names.copy()
# Créer le raccord au début de la remontée. Les propriétés propres à la mâchoire
# et les canaux ajoutés dans le plan court restent sur l'action de destination.
s.frame_set(92)
rest={b.name:b.rotation_quaternion.copy() for b in pb}
for o,action in zip((rig,carrier),target.actions):
    dest=curves(o.animation_data.action)
    for curve in curves(action):
        dst=dest.find(curve.data_path,index=curve.array_index)
        assert dst
        for p in curve.keyframe_points:
            if p.co.x>=93:
                dst.keyframe_points.insert(p.co.x,p.co.y,options={'FAST'})
        dst.update()
for f,value in [(93,10.),(98,8.4),(106,1.4),(111,0.)]:
    rig['ouverture']=value
    rig.keyframe_insert(data_path='["ouverture"]',frame=f,group='Expression')
s.timeline_markers.clear()
for i,f in enumerate((1,44,107,204,242,266),1):
    cam=next(o for o in s.objects if o.type=='CAMERA' and o.name.startswith('%02d  '%i))
    s.timeline_markers.new(cam.name,frame=f).camera=cam
for f,label in [(69,'Détection'),(85,'Ouverture'),(131,'Pied G'),(153,'Main D'),(176,'Pied D'),(198,'Main G'),(232,'Vol'),(274,'Réception')]:
    s.timeline_markers.new(label,frame=f)
# Prendre les valeurs avant toute réécriture pour éviter une rétroaction des splines.
controls=[b for b in pb if '-ik-' in b.name or '-guide-' in b.name]
chain=['body']+['neck-%02d'%i for i in range(8)]+['head']
samples={}
for f in range(93,220):
    s.frame_set(f)
    samples[f]=(carrier.location.copy(),{b.name:b.location.copy() for b in controls},
                {n:pb[n].rotation_quaternion.copy() for n in chain})
def turn(name,axis,degrees):
    basis=pb[name].bone.matrix_local.to_quaternion()
    return basis.inverted()@Q(V(axis),radians(degrees))@basis
# Les pieds précèdent les mains. Accélération à la poussée, compression et retour amorti.
steps=[(131,-1,.78),(153,1,1.),(176,1,.85),(198,-1,1.12)]
def load_at(t):
    return sum(k*(pulse(t,a-2,a+3,a+12)-.21*pulse(t,a+7,a+12,a+19)) for a,side,k in steps)
prior=rest.copy()
for f,(pos,loc,q) in samples.items():
    s.frame_set(f)
    if f<105:
        for n in chain:
            q[n]=rest[n].slerp(q[n],ease((f-92)/13))
    dx=dy=dz=roll=0
    for a,side,k in steps:
        dx+=k*(.74*pulse(f,a-12,a+1,a+12)-.23*pulse(f,a-16,a-11,a-5))
        dy+=side*k*(.53*pulse(f,a-3,a+4,a+17)-.29*pulse(f,a-17,a-10,a-3))
        dz+=.37*k*pulse(f,a-13,a-6,a)
        roll+=side*k*pulse(f,a-1,a+4,a+15)
    dz-=.73*load_at(f)
    delta=V((dx,dy,dz))
    carrier.location=pos+delta
    carrier.keyframe_insert(data_path='location',frame=f)
    # Compenser la translation du corps dans les cibles IK pour fixer les griffes.
    local=carrier.matrix_world.to_3x3().inverted()@delta
    for b in controls:
        b.location=loc[b.name]-b.bone.matrix_local.to_quaternion().inverted()@local
        b.keyframe_insert(data_path='location',frame=f)
    q['body']=q['body']@turn('body',(0,1,0),2.65*roll)@turn('body',(1,0,0),1.25*load_at(f))
    for i,n in enumerate(chain[1:9]):
        lag=load_at(f-.52*i)-load_at(f)
        q[n]=q[n]@turn(n,(1,0,0),.48*lag)
    q['head']=q['head']@turn('head',(1,0,0),3.7*(load_at(f-4)-load_at(f)))@turn('head',(0,1,0),-2*roll)
    for n in chain:
        if prior[n].dot(q[n])<0: q[n].negate()
        pb[n].rotation_quaternion=q[n]
        pb[n].keyframe_insert(data_path='rotation_quaternion',frame=f)
        prior[n]=q[n]
s.frame_set(1)
objects['01  Envergure'].data.lens=42
# Détacher les phalanges du flanc sombre pendant la marche.
fill=bpy.data.lights.new('Reflet sur les appuis','AREA')
fill.energy=5200
fill.size=23
fill.color=(.52,.68,1)
lamp=bpy.data.objects.new(fill.name,fill)
bpy.data.collections['studio-reference-only'].objects.link(lamp)
lamp.location=(-17,-36,22)
lamp.rotation_euler=(V((0,-12,8))-lamp.location).to_track_quat('-Z','Y').to_euler()
for f,val in [(1,0),(106,0),(107,5200),(204,5200),(229,0)]:
    fill.energy=val
    fill.keyframe_insert(data_path='energy',frame=f)
s.render.filepath='//monster-02-weight.mp4'
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=str(src.with_name('monster-02-weight.blend')),compress=True)
