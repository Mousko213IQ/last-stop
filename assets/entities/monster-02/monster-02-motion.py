"""LAST STOP — étape 5. Générer depuis le squelette V2 en arrière-plan.
Options après -- : --heavy pour la variante aux grandes enjambées, --render pour la vidéo.
"""
import bpy, math, sys
from pathlib import Path
from mathutils import Vector as V, Matrix, Quaternion
from math import sin, cos, pi

out=Path(__file__).resolve().parent/'v2'
heavy='--heavy' in sys.argv
stem='monster-02-heavy' if heavy else 'monster-02-motion'
assert bpy.app.background and Path(bpy.data.filepath).resolve()==out/'monster-02-rig.blend'
sc=bpy.context.scene
rig=bpy.data.objects['monster-02-rig']
pb=rig.pose.bones
stage=bpy.data.collections['studio-reference-only']
bpy.ops.object.mode_set(mode='OBJECT')
bpy.ops.object.select_all(action='DESELECT')
r=sc.render
r.fps=30
r.fps_base=1
sc.frame_start=1
sc.frame_end=360
sc.sync_mode='FRAME_DROP'
gap=164.32
# Deux wagons, avec une seule voie continue.
for o in list(stage.objects):
    if o.type=='CAMERA' or o.name=='ground':
        continue
    if o.name.startswith('rail'):
        o.scale.x*=2.6
        o.location.x=82
        continue
    if o.type=='LIGHT':
        o.data.energy*=.53
    copy=o.copy()
    copy.location.x+=gap
    stage.objects.link(copy)
sc.world.node_tree.nodes.get('Background').inputs[0].default_value=(.105,.18,.32,1)
def light(name,location,power,size,rgb):
    d=bpy.data.lights.new(name,'AREA')
    d.energy=power
    d.size=size
    d.color=rgb
    o=bpy.data.objects.new(name,d)
    stage.objects.link(o)
    o.location=location
    return o
light('bridge-fill',(80,-9,80),155000,64,(.65,.78,1))
light('red-cabin',(-5,-7,8),135,4,(1,.03,.008))
light('window-rim',(0,-22,27),3600,12,(.57,.82,1))
# Caméras liées aux marqueurs pour garder les coupes en lecture dans la vue 3D.
def camera(name,f,lens):
    data=bpy.data.cameras.new(name)
    data.lens=lens
    data.clip_end=1600
    ob=bpy.data.objects.new(name,data)
    stage.objects.link(ob)
    sc.timeline_markers.new(name,frame=f).camera=ob
    return ob
c1=camera('01  Observation',1,48)
c2=camera('01b  Depuis le wagon',61,28)
c3=camera('02  Marche',131,47)
c4=camera('03  Impulsion',251,40)
c5=camera('03b  Réception',316,46)
def shot(ob,f,pos,look):
    ob.location=pos
    ob.rotation_euler=(V(look)-V(pos)).to_track_quat('-Z','Y').to_euler()
    for path in ('location','rotation_euler'):
        ob.keyframe_insert(data_path=path,frame=f)

def ease(t):
    t=max(0,min(1,t))
    return t*t*(3-2*t)
def e(f,a,b):
    return ease((f-a)/(b-a))
def rot(axis,value):
    return Quaternion(axis,value)
X=(1,0,0)
Y=(0,1,0)
Z=(0,0,1)
basis={b.name:b.bone.matrix_local.to_quaternion() for b in pb}
prev={}
def turn(n,q):
    b=pb[n]
    u=basis[n].inverted() @ q @ basis[n]
    if n in prev and prev[n].dot(u)<0:
        u.negate()
    prev[n]=u.copy()
    b.rotation_quaternion=u
    b.keyframe_insert(data_path='rotation_quaternion', frame=f)
def move(n,delta):
    b=pb[n]
    b.location=basis[n].inverted() @ V(delta)
    b.keyframe_insert(data_path='location',frame=f)
def place(n,p):
    move(n,V(p)-pb[n].bone.head_local)

def gaze(raise_angle,twist,face):
    # La courbure se répartit sur huit articulations. Les phares visent indépendamment du cou.
    total=Quaternion()
    for i in range(8):
        q=rot(Z,twist/8) @ rot(X,-raise_angle*[.42,.24,.14,.08,.05,.04,.02,.01][i])
        turn('neck-%02d'%i,q)
        total=total@q
    turn('head',total.inverted() @ face)
def curl(tag,amount):
    for j in range(4):
        turn('digit-'+tag+str(j),rot(X,amount*(.17+.045*j)))
        turn('tip-'+tag+str(j),rot(X,amount*(.48+.06*j)))

def weight(f):
    # Deux cycles de deux appuis diagonaux. Le corps charge le côté porteur,
    # puis s'abaisse après le contact. La tête amortit avec trois images de retard.
    sway=dip=nod=rise=advance=0
    for i in range(4):
        a=131+29*i
        sign=1 if i%2==0 else -1
        sway+=sign*(e(f,a,a+9)-e(f,a+13,a+26))
        rise+=e(f,a+3,a+14)-e(f,a+14,a+21)
        dip+=e(f,a+18,a+23)-e(f,a+23,a+32)
        nod+=e(f,a+21,a+26)-e(f,a+26,a+32)
        advance+=3*(.25*e(f,a,a+10)+.75*e(f,a+6,a+25))
    return advance,sway,.58*rise-1.72*dip,.038*rise-.072*nod

def long_step(f,side,front):
    progress=lift=0
    for i in range(4):
        if (1 if i%2==0 else -1) != (side if front else -side):
            continue
        a=131+29*i+(3 if front else 0)
        progress+=6*e(f,a+4,a+17)
        lift+=(3.6 if front else 2.85)*(e(f,a+2,a+11)-e(f,a+12,a+18))
    return progress,lift

for f in range(1,361):
    if f<=130:
        # Descente par paliers, arrêt net, inclinaison puis retrait.
        lift=.86-.32*e(f,7,43)-.54*e(f,58,79)+.76*e(f,117,129)
        watch=e(f,12,54)
        roll=.04+.46*e(f,86,94)-.21*e(f,104,111)
        turn('root',Quaternion())
        move('root',(0,0,0))
        move('body',(0,-.55*watch,-.7*watch+.17*sin(f*.085)))
        gaze(lift,.08*sin(f*.072),rot(Z,2.52*(1-watch)+.15*sin(f*.14))@rot(Y,roll)@rot(X,.13*(1-watch)))
        for s,tag in [(-1,'l'),(1,'r')]:
            t='-'+tag
            reach=e(f,10,46) if s<0 else e(f,41,70)*.37
            move('wrist-ik'+t,(-s*5*reach,1.35*reach,9.7*reach))
            turn('wrist-ik'+t,rot(X,.15*reach))
            move('foot-ik'+t,(0,0,0))
            move('elbow-guide'+t,(0,0,0))
            move('knee-guide'+t,(0,0,0))
            curl(tag,.63*reach+.18*sin(f*.13))
        if f<=60:
            shot(c1,f,(-60+f*.23,-93+f*.35,28-f*.15),(0,-6,11))
        else:
            shot(c2,f,(-2.1+.012*(f-61),-2,4.8),(0,-18,9.25))
        continue
    # Après la coupe le repère du corps fait face à +X. Les longueurs restent fixes.
    walk=max(0,min(1,(f-131)/119))
    phase=walk*2*pi
    travel=10*walk
    if heavy:
        travel,sway,compression,lag=weight(f)
    u=max(0,min(1,(f-273)/42))
    arc=120*u*(1-u)
    preload=e(f,251,269)-e(f,269,273)
    land=e(f,315,320)-e(f,320,341)
    fly=sin(pi*u)
    crouch=preload+land
    base_x=travel-(12 if heavy else 10)+gap*u
    turn('root',rot(Z,pi/2))
    move('root',(base_x-7,0,arc))
    bounce=.62*sin(phase*4)*sin(pi*walk)
    if heavy:
        move('body',(-1.26*sway,0,compression-3.1*crouch))
    else:
        move('body',(.73*sin(phase*2),0,bounce-3.1*crouch))
    look=.12*sin(phase*2)+.18*e(f,328,355)
    gait_lift=(lag+.07*sin(pi*walk)) if heavy else .12*sin(phase*2)
    gaze(.74+gait_lift+.04*crouch+.35*fly-.14*e(f,329,360),
         .13*sin(phase)-.66*e(f,326,350),
         rot(Z,pi+look-.47-.61*e(f,326,353))@rot(X,.22+.17*fly)@rot(Y,.12*sin(phase*2)))
    for s,tag in [(-1,'l'),(1,'r')]:
        t='-'+tag
        # Quatre pas par membre, appuis immobilisés en coordonnées du wagon.
        def step(offset,height):
            progress=0
            lift=0
            for k in range(4):
                a=(k+.04+offset)/4
                v=ease((walk-a)*4/.37)
                progress+=2.5*v
                lift+=height*sin(pi*v)
            return progress-travel,lift
        if heavy:
            hand,hz=long_step(f,s,True)
            foot,fz=long_step(f,s,False)
            hand-=travel
            foot-=travel
        else:
            hand,hz=step(.49 if s<0 else .03,2.1)
            foot,fz=step(.03 if s<0 else .49,1.65)
        # Poignets et chevilles passent au-dessus du toit avant de se déployer.
        place('wrist-ik'+t,(s*(7+3*fly),-18.5-hand-10*fly,15.015+hz+4*fly))
        place('foot-ik'+t,(s*(6.5+2*fly),11-foot+8*fly,11.6+fz+4.4*fly))
        move('elbow-guide'+t,(s*4,2,12))
        move('knee-guide'+t,(0,1,0))
        turn('wrist-ik'+t,rot(X,-.18*hz-1.24*fly))
        curl(tag,.18*hz+.54*fly+.38*crouch)
    if f<=250:
        if heavy:
            shot(c3,f,(12,-84,29),(-9+6*walk,0,14.5))
        else:
            shot(c3,f,(base_x+34-39*walk,-76,32-9*walk),(base_x-1,0,15))
    elif f<=315:
        # Travelling latéral. La caméra accompagne le saut sans effacer le vide entre les wagons.
        follow=e(f,266,322)
        shot(c4,f,(2+152*follow,-98-48*fly,32+17*fly),
             (5+152*follow,0,13+arc*.82))
    else:
        shot(c5,f,(gap+58-(f-316)*.28,-54,23-(f-316)*.13),(gap+3,0,14))

sc.camera=c1
sc.frame_set(131 if heavy else 1)
for screen in bpy.data.screens:
    for area in screen.areas:
        if area.type=='VIEW_3D':
            sp=area.spaces.active
            sp.overlay.show_overlays=False
            sp.region_3d.view_perspective='CAMERA'
            sp.region_3d.view_camera_zoom=0
            sp.shading.color_type='MATERIAL'
            sp.shading.type='SOLID'
            sp.lock_camera=False
            sp.camera=sc.camera
rig.show_in_front=False
rig.animation_data.action.name='monster-02-observe-walk-leap'
r.engine='CYCLES'
sc.cycles.samples=2
sc.cycles.max_bounces=2
sc.cycles.use_denoising=True
r.use_persistent_data=True
r.resolution_x=960
r.resolution_y=540
r.resolution_percentage=100
r.image_settings.media_type='VIDEO'
r.image_settings.file_format='FFMPEG'
r.ffmpeg.format='MPEG4'
r.ffmpeg.codec='H264'
r.ffmpeg.constant_rate_factor='HIGH'
r.ffmpeg.audio_codec='NONE'
r.filepath='//'+stem+'.mp4'
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=str(out/(stem+'.blend')),compress=True)
if '--render' in sys.argv:
    bpy.ops.render.render(animation=True)
