"""LAST STOP — variante de proportions, d'appuis et de suspension. Source V2 intacte."""
import bpy, math, sys
from pathlib import Path
from math import sin, cos, pi, exp
from mathutils import Vector as V, Euler, Quaternion, Matrix

out=Path(__file__).resolve().parent/'v2'
bridge='--bridge' in sys.argv
assert bpy.app.background and Path(bpy.data.filepath).resolve()==out/'monster-02-rig.blend'
sc=bpy.context.scene
rig=bpy.data.objects['monster-02-rig']
pb=rig.pose.bones
stage=bpy.data.collections['studio-reference-only']
monster=bpy.data.collections['monster-02']
bpy.ops.object.mode_set(mode='OBJECT')
bpy.ops.object.select_all(action='DESELECT')
r=sc.render
r.fps=30
r.fps_base=1
sc.frame_start=1
sc.frame_end=336
sc.sync_mode='FRAME_DROP'
gap=164.32
scale=1.18
start=232
finish=start+42
def node(name):
    ob=bpy.data.objects.new(name,None)
    stage.objects.link(ob)
    return ob

# Les roues restent sur les rails. Chaque caisse pivote autour de la suspension.
cars=[node('coach-b-suspension'),node('coach-a-suspension')]
for o in list(stage.objects):
    if o.type!='MESH' or o.name=='ground':
        continue
    if o.name.startswith('rail'):
        o.scale.x*=3
        o.location.x=82
        continue
    copy=o.copy()
    stage.objects.link(copy)
    if o.name.startswith(('wheel','bogie')):
        copy.location.x+=gap
    else:
        o.parent=cars[0]
        copy.parent=cars[1]
# Relier aussi les maillages à l'échelle de la mise en scène.
carrier=node('creature-placement')
for o in monster.objects:
    assert not o.parent
    o.parent=carrier
carrier.scale=(scale,)*3
carrier.rotation_euler.z=pi/2
base=pb['body'].bone.head_local.copy()
def local(d):
    return V((d[1],-d[0],d[2]))/scale

for o in list(stage.objects):
    if o.type=='LIGHT':
        o.data.energy*=.45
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
# Caméras
def camera(name,f,lens):
    data=bpy.data.cameras.new(name)
    data.lens=lens
    data.clip_end=1600
    ob=bpy.data.objects.new(name,data)
    stage.objects.link(ob)
    sc.timeline_markers.new(name,frame=f).camera=ob
    return ob
c1=camera('01  Envergure',1,47)
c2=camera('02  Inspection',67,26)
c3=camera('03  Appuis',107,48)
c4=camera('04  Poussée',204,41)
c5=camera('05  Traversée',242,38)
c6=camera('06  Réception',266,42)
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


def pulse(t,a,b,c):
    return e(t,a,b)-e(t,b,c)
def shock(t):
    if t<0:
        return 0
    return exp(-t/10)*sin(t*pi/9)*(1-e(t,28,40))
def smoothmix(a,b,u):
    return a+(b-a)*u
def gripstep(t,a):
    return e(t,a+2,a+18),pulse(t,a,a+9,a+20)
def suspend(i,x,y,z,roll,pitch):
    if bridge:
        x=y=z=roll=pitch=0
    ob=cars[i]
    ob.location=(i*gap+x,y,z)
    ob.rotation_euler=(roll,pitch,0)
    ob.keyframe_insert(data_path='location',frame=f)
    ob.keyframe_insert(data_path='rotation_euler',frame=f)
    return Matrix.Translation(ob.location)@ob.rotation_euler.to_matrix().to_4x4()
def position(ctrl,pt):
    place(ctrl,base+local(pt-center))
def head_pose(lift,yaw,face,pitch,roll):
    # Le cou tourne au-dessus de la caisse avant de plonger contre la vitre.
    total=Quaternion()
    for i,w in enumerate([.42,.24,.14,.08,.05,.04,.02,.01]):
        target=rot(Z,yaw)@rot(X,-lift*sum([.42,.24,.14,.08,.05,.04,.02,.01][:i+1]))
        turn('neck-%02d'%i,total.inverted()@target)
        total=target
    turn('head',total.inverted()@rot(Z,face)@rot(X,pitch)@rot(Y,roll))

for f in range(1,337):
    # Décalage des prises avant et arrière. Griffes avant sur les rebords bas,
    # griffes arrière contre les montants supérieurs.
    poses={}
    weight=0
    sway=0
    for side,tag in [(-1,'l'),(1,'r')]:
        rear=111 if side<0 else 156
        front=133 if side>0 else 178
        for key,a in [('hand',front),('foot',rear)]:
            v,h=gripstep(f,a)
            poses[tag,key]=(v,h)
            weight+=pulse(f,a+17,a+23,a+33)
            sway-=side*pulse(f,a-3,a+8,a+24)
    travel=e(f,110,200)
    crouch=pulse(f,204,222,232)
    take=max(0,min(1,(f-222)/10))
    u=min(1,max(0,(f-start)/42))
    airborne=sin(pi*u)
    impact=pulse(f,274,280,300)
    depart=shock(f-227)
    arrive=shock(f-274)
    left=suspend(0,-.89*depart,0,-.19*weight-.35*crouch-1.42*depart,
                 -.016*sway,.026*depart)
    right=suspend(1,1.05*arrive,0,-1.7*arrive,.015*arrive,-.034*arrive)
    # Prise d'élan, vol balistique de 42 intervalles, décélération sur les quatre appuis.
    if f<start:
        x=-1.5+8.5*travel-3.1*e(f,204,222)+8.1*take**4.54
        z=22.8+.28*sin(.093*f)*(1-take)-1.5*weight-4.25*e(f,204,222)+5.85*take**4.88
    elif f<=finish:
        x=12+(gap-10)*u
        z=24.4+120*u*(1-u)
    else:
        v=f-finish
        x=gap+7-5*exp(-v/2.1)*cos(.49*v)+1.4*shock(f-274)
        z=22.8+1.6*exp(-v/2)-5.25*exp(-v/9)*sin(.42*v)*(1-e(f,281,300))
    inspect=e(f,16,65)-e(f,93,119)
    center=V((x+4.7*inspect,1.22*sway-5.3*inspect,z-2.95*inspect))
    carrier.location=center-V((7*scale,0,18.5*scale))
    carrier.keyframe_insert(data_path='location',frame=f)
    pitch=.12*crouch-.21*sin(2*pi*u)+.18*impact
    turn('body',rot(X,pitch)@rot(Y,-.072*sway))
    turnback=e(f,281,329)
    yaw=-.30-.91*inspect-.43*turnback+.29*airborne
    face=2.26+2.45*inspect+.53*airborne-.50*turnback
    lift=.55-.56*inspect+.42*airborne+.08*weight+.23*crouch+.26*impact-.17*turnback
    head_pose(lift,yaw,face,.12-.15*inspect+.23*airborne,.43*pulse(f,76,84,98)+.1*sin(.09*f))
    for side,tag in [(-1,'l'),(1,'r')]:
        t='-'+tag
        hv,hh=poses[tag,'hand']
        fv,fh=poses[tag,'foot']
        release=e(f,222,235)-e(f,264,274)
        trail=e(f,231,238)-e(f,269,282)
        # Points de contact fixes dans le repère local de la caisse concernée.
        hand=V((8.5*hv,side*(13.77+3.9*hh),7.28+4.5*hh))
        foot=V((-25.5+17*fv,side*(13.16+3.8*fh),8.94+4.1*fh))
        # Rapprocher tardivement la paire de membres qui pousse et avancer les mains en premier.
        hand=(left if f<252 else right)@hand
        foot=(left if f<252 else right)@foot
        reach=V((16+11*airborne,side*(15.6-5*airborne),-9+5*airborne+4*sin(2*pi*u)))
        stretch=V((-22-9*airborne,side*(16-6*airborne),-8+5*airborne))
        hand=hand.lerp(center+reach,release)
        foot=foot.lerp(center+stretch,trail)
        position('wrist-ik'+t,hand)
        position('foot-ik'+t,foot)
        position('elbow-guide'+t,center+V((6,side*27,12)))
        position('knee-guide'+t,center+V((-18,side*16,17)))
        deck=rot(Z,-pi/2)@cars[int(f>=252)].rotation_euler.to_quaternion()@rot(Z,pi/2)
        turn('wrist-ik'+t,deck@rot(Z,side*pi/2*(1-release))@rot(X,.43-.18*hh-release*1.72))
        turn('foot-ik'+t,deck@rot(Z,-side*pi/2*(1-trail)))
        curl(tag,.18*hh+.28*release)
    if f<=66:
        shot(c1,f,(58-f*.47,-76,24-f*.08),(-6+f*.08,0,14))
    elif f<=106:
        shot(c2,f,(8.3,-4.7,4.7),(8.5,-18,9.3))
    elif f<=203:
        shot(c3,f,(24-15*travel,-100,25),(-3+6*travel,0,16))
    elif f<=241:
        shot(c4,f,(-4+28*e(f,228,247),-105,19),(5+39*e(f,229,248),0,15+25*e(f,228,242)))
    elif f<=265:
        shot(c5,f,(82,-195,39),(82,0,24))
    else:
        follow=e(f,260,280)
        shot(c6,f,(gap+35+8*follow,-103+16*follow,23),(gap-38+41*follow,0,31-17*follow))

sc.camera=c1
sc.frame_set(1)
for screen in bpy.data.screens:
    for area in screen.areas:
        if area.type=='VIEW_3D':
            sp=area.spaces.active
            sp.overlay.show_overlays=False
            sp.region_3d.view_perspective='CAMERA'
            sp.region_3d.view_camera_zoom=0
            sp.shading.color_type='MATERIAL'
            sp.shading.type='SOLID'
            sp.camera=c1
rig.show_in_front=False
rig.animation_data.action.name='monster-02-grip'
r.engine='CYCLES'
sc.cycles.samples=16
sc.cycles.max_bounces=2
sc.cycles.use_denoising=True
r.use_persistent_data=True
r.resolution_x=1920
r.resolution_y=1080
r.resolution_percentage=100
r.image_settings.media_type='VIDEO'
r.image_settings.file_format='FFMPEG'
r.ffmpeg.format='MPEG4'
r.ffmpeg.codec='H264'
r.ffmpeg.constant_rate_factor='HIGH'
r.ffmpeg.audio_codec='NONE'
r.filepath='//monster-02-grip.mp4'
bpy.context.preferences.filepaths.save_version=0
if bridge:
    import runpy
    runpy.run_path(str(out.parent/'bridge-stage.py'))['build'](stage,cars)
    r.filepath='//monster-02-bridge.mp4'
    sc.frame_set(1)
bpy.ops.wm.save_as_mainfile(filepath=str(out/('monster-02-bridge.blend' if bridge else 'monster-02-grip.blend')),compress=True)
if '--render' in sys.argv:
    if '--optix' in sys.argv:
        prefs=bpy.context.preferences.addons['cycles'].preferences
        prefs.compute_device_type='OPTIX'
        prefs.refresh_devices()
        for dev in prefs.devices:
            dev.use=dev.type=='OPTIX'
        sc.cycles.device='GPU'
        sc.cycles.denoiser='OPTIX'
    bpy.ops.render.render(animation=True)
