"""V01 — pose articulée, appuis résolus dans le repère du wagon."""
import bpy as b, bmesh, sys
from pathlib import Path
from math import sin, cos, pi, sqrt
from mathutils import Vector as V, Quaternion as Q
src=Path(b.data.filepath)
assert b.app.background and src.name=='veilleur.blend'
s=b.context.scene
O=b.data.objects
rig=O['V01 · squelette']
body=O['Veilleur']
bones=rig.data.bones
pb=rig.pose.bones
X,Y,Z=[V(v) for v in [(1,0,0),(0,1,0),(0,0,1)]]
I=Q()
origin=rig.location.copy()
s.frame_start,s.frame_end,s.render.fps=1,360,30
s.render.resolution_x,s.render.resolution_y=1440,900
s.render.resolution_percentage=100
s.render.image_settings.media_type='VIDEO'
s.render.image_settings.file_format='FFMPEG'
s.render.ffmpeg.format='MPEG4'
s.render.ffmpeg.codec='H264'
s.render.ffmpeg.constant_rate_factor='HIGH'
s.render.filepath='//veilleur-animations.mp4'
s.cycles.samples=5
s.cycles.use_denoising=True
for f,label in [(1,'01 · Attente'),(61,'02 · Observation'),(111,'03 · Approche'),(185,'04 · Figé'),(225,'Reprise'),(273,'05 · Saisie'),(310,'Contact'),(345,'Relâche')]:
    s.timeline_markers.new(label,frame=f)
def ease(a,z,t):
    u=min(1,max(0,(t-a)/(z-a)))
    return u*u*(3-2*u)
def key(o,path):
    o.keyframe_insert(data_path=path,frame=f)
def rest(n):return bones[n].head_local.copy()
def vector(n):return bones[n].tail_local-rest(n)
def solve(a,goal,pole,n1,n2):
    # Deux segments de longueur constante. Le pôle choisit le côté du coude ou du genou.
    l,k=vector(n1).length,vector(n2).length
    d=goal-a
    u=d.normalized()
    t=min(l+k-.0001,max(abs(l-k)+.001,d.length))
    along=(t*t+l*l-k*k)/(2*t)
    elbow=a+u*along+(pole-u*pole.dot(u)).normalized()*sqrt(max(0,l*l-along*along))
    end=a+t*u
    turn(n1,vector(n1).rotation_difference(elbow-a))
    turn(n2,vector(n2).rotation_difference(end-elbow))
    return end

# Séparer les quatre coulures du maillage rigide pour les garder verticales.
fx=b.data.collections.new('Encre · effets de scène')
s.collection.children.link(fx)
ink=b.data.materials['Encre']
bm=bmesh.new()
bm.from_mesh(body.data)
oil=[p for p in bm.faces if body.data.materials[p.material_index]==ink]
assert len(oil)==4*32
bmesh.ops.delete(bm,geom=list({v for p in oil for v in p.verts}),context='VERTS')
bm.to_mesh(body.data);bm.free()
def droplet(name,shape):
    vertices=[];faces=[]
    for j,(z,r) in enumerate(shape):
        for i in range(8):
            vertices.append((r*cos(i*pi/4),r*sin(i*pi/4),z))
            if j:
                p=(j-1)*8+i;q=(j-1)*8+(i+1)%8
                faces.append((p,q,q+8,p+8))
    me=b.data.meshes.new(name)
    me.from_pydata(vertices,[],faces);me.materials.append(ink)
    ob=b.data.objects.new(name,me);fx.objects.link(ob)
    return ob
trails=[]
for name,anchor,length,phase in [
    ('head',(-.651,-.429,8.898),.58,13),
    ('tipR1',bones['tipR1'].tail_local,.62,27),
    ('forearmR',(-3.14,-.80,4.52),.57,7),
    ('tipL1',bones['tipL1'].tail_local,.42,33)]:
    strand=droplet('Filet · '+name,[(-1,.001),(-.95,.065),(-.88,.058),(-.75,.023),(-.22,.014),(0,.045)])
    bead=droplet('Perle · '+name,[(-.095,.001),(-.045,.062),(.018,.056),(.109,.001)])
    trails.append([name,V(anchor),length,phase,strand,bead,None])
previous={}
def turn(n,delta):
    parent=bones[n].parent
    q=bones[n].matrix_local.to_quaternion()
    rot=q.inverted()@(deltas[parent.name].inverted() if parent else I)@delta@q
    if n in previous and rot.dot(previous[n])<0:rot.negate()
    previous[n]=rot.copy()
    pb[n].rotation_quaternion=rot
    key(pb[n],'rotation_quaternion')
    deltas[n]=delta
def foot(side,t):
    p=rest('foot'+side)
    for start,who,travel in steps:
        if who!=side:continue
        u=max(0,min(1,(t-start)/25))
        p.y-=travel*ease(0,1,u)
        p.z+=(.40+.085*cos(pi*u))*sin(pi*u)**2
    return p
steps=[(121,'L',2.85),(146,'R',5.7),(171,'L',5.7),(196,'R',5.7),(221,'L',2.85)]
# Éclairages du fond de l'allée, fixes dans le wagon.
for source,x,y,z,power in [('Rive',-8,-7,8,740),('Liseré',5,-9,9,610),('Face',-3,-17,9,125)]:
    ob=next(o for o in s.objects if o.type=="LIGHT" and o.name.startswith(source)).copy();ob.data=ob.data.copy()
    b.data.collections['Wagon témoin · hors export'].objects.link(ob)
    ob.location=(x,y,z);ob.data.energy=power
    ob.rotation_euler=(V((-1.85,-11,6))-ob.location).to_track_quat('-Z','Y').to_euler()
def camera(name,frame,lens):
    ob=O['Allée'].copy();ob.data=ob.data.copy();ob.name=name
    b.data.collections['Wagon témoin · hors export'].objects.link(ob)
    ob.data.lens=lens
    marker=next((m for m in s.timeline_markers if m.frame==frame),None)
    if not marker:marker=s.timeline_markers.new(name,frame=frame)
    marker.camera=ob
    return ob
wide=camera('A · Allée',1,27)
detail=camera('B · Anneau',61,51)
walk=camera('C · Appuis',111,28)
victim=camera('D · Joueur',273,16)
def frame(cam,pt,aim):
    cam.location=pt
    cam.rotation_euler=(V(aim)-V(pt)).to_track_quat('-Z','Y').to_euler()
    key(cam,'location');key(cam,'rotation_euler')
def pose(t, clip=None):
    global deltas
    def e(a,z):return ease(a,z,t)
    deltas={}
    attention=e(62,90)-e(105,137)
    release=e(110,140)
    gait=e(119,139)-e(228,248)
    if clip=='Observe':
        t=61
        release=gait=0
    elif clip=='Grab':
        gait=0
    elif clip=='ReleaseSeat':
        attention=gait=0
    cycle=pi*(t-121)/25
    attack=e(241,266)-.12*e(266,275)-.88*e(299,324)
    close=e(267,276)-e(298,310)
    wind=e(233,244)-e(244,256)
    drift=-.19*gait*sin(cycle+.26)
    travel=2.85*(e(121,146)*.5+e(146,171)+e(171,196)+e(196,221)+e(221,246)*.5)
    # Le bassin suit la moyenne des appuis, avec une trajectoire lissée.
    linear=2.85*max(0,min(4,(t-133.5)/25))
    travel+=(linear-travel)*.84*gait
    x=.67*e(122,224)+drift
    feet={k:foot(k,t) for k in 'RL'}
    for k in feet:feet[k].x+=.67*e(146 if k=='R' else 171,171 if k=='R' else 196)
    if clip:
        x=drift
        for k in feet:feet[k].x=rest('foot'+k).x
        if clip in ('Grab','ReleaseSeat'):
            travel=0
            for k in feet:feet[k]=rest('foot'+k)
    root=V((x,-travel-.29*attack,0))
    limits=[]
    for k in feet:
        h=rest('thigh'+k)+root
        span=vector('thigh'+k).length+vector('shin'+k).length
        limits.append(feet[k].z+sqrt(span**2-(h.x-feet[k].x)**2-(h.y-feet[k].y)**2)-h.z)
    root.z=min(-gait*(.181+.076*cos(2*cycle-.36)),min(limits)-.03*gait)-.17*attack-.1*wind
    if clip:
        offset=root.copy()
        offset.y+=travel
        pb['root'].location=bones['root'].matrix_local.to_quaternion().inverted()@offset
        key(pb['root'],'location')
    else:
        rig.location=origin+root
        key(rig,'location')
    turn('root',I)
    breath=sin(t*.054) if not clip else sin((t-1)*pi/30) if clip=='Idle' else 0
    lean=.013*breath+.07*gait+.05*attention+.475*attack-.105*wind
    spine=Q(X,lean)@Q(Y,-.046*gait*sin(cycle))@Q(Z,.13*gait*cos(cycle-.21)-.1*attack)
    turn('spine',spine)
    neck=Q(X,lean+.085*attention+.115*attack-.026*gait*cos(2*cycle))@Q(Y,.30*release-.052*attention)@Q(Z,.135*attention)
    turn('neck',neck)
    tilt=sin(.063*t) if not clip else breath
    head=Q(Z,-.19*attention+.06*gait*sin(cycle)+.085*attack)@Q(X,.09+.17*attention+.16*release+.43*attack)@Q(Y,.031*tilt-.148*attention+.315*release-.18*attack)
    turn('head',head)
    for k,side in [('R',-1),('L',1)]:
        hip=rest('thigh'+k)
        solve(hip,feet[k]-root,V((side*.14,-1,0)),'thigh'+k,'shin'+k)
        roll=0
        if clip not in ('ReleaseSeat','Grab'):
            for start,who,_ in steps:
                if who==k:
                    u=min(1,max(0,(t-start)/25))
                    roll+=sin(pi*u)**2*(.17+.38*cos(pi*u))
        turn('foot'+k,Q(X,roll))
        shoulder=rest('spine')+spine@(rest('arm'+k)-rest('spine'))
        wrist=rest('hand'+k)
        reach=e(246 if k=='R' else 249,267 if k=='R' else 270)-e(300,326)
        swing=-side*gait*cos(cycle-.31)
        resting=V((side*1.18,-.42+1.12*swing,2.94+.28*swing*swing))
        if k=='R':
            lift=e(108,122)-e(123,143)
            wrist=wrist.lerp(resting,release)+Z*.95*lift
            pole=V((1,.32,-1)).lerp(V((-.28,1,.02)),e(116,142))
        else:
            wrist=wrist.lerp(resting,release)
            pole=V((.28,1,.02))
        wrist+=V((side*.68,.55,1.17))*wind
        # Les coudes restent en dessous des poignets à la fermeture.
        wrist=wrist.lerp(V((side*(1.24-.49*close),-3.23-.54*close,
                            6.27+.055*side-.14*close+.13*(e(276,285)-e(292,301)))),reach)
        solve(shoulder,wrist,pole.lerp(V((side*.55,.08,-1)),reach),'arm'+k,'forearm'+k)
        seat=(1-release) if k=='R' else 0
        hand=Q(Y,side*(.42*release+.14*gait*sin(cycle)))@Q(X,-1.56*seat+.18*swing)
        grab=Q(Y,side*(1.30+.24*close))@Q(X,-1.31-.16*close)
        hand=hand.slerp(grab,reach)
        turn('hand'+k,hand)
        turn('thumb'+k,hand@Q(Z,-side*.44*close)@Q(X,.33*close))
        for i in range(4):
            curl=e(268+i,278+i)-e(298+i,310+i)
            spread=(i-1.5)*(.12*reach-.09*curl)
            finger=hand@Q(Y,spread)@Q(X,.24*seat+.105*release+.16*reach+.43*curl)
            turn('digit'+k+str(i),finger)
            turn('tip'+k+str(i),finger@Q(X,1.12*seat+.21*release+.85*curl))
    return travel,attack,close

if '--actions' in sys.argv:
    # Bibliothèque indépendante du montage, avec mouvement local sur l'os racine.
    for obj in list(fx.objects):b.data.objects.remove(obj,do_unlink=True)
    b.context.preferences.filepaths.save_version=0
    s.timeline_markers.clear()
    s.camera=wide
    wide.location=(-.4,-15,4.4)
    wide.rotation_euler=(V((-1.85,0,5.08))-wide.location).to_track_quat('-Z','Y').to_euler()
    for name,start,end in [('Idle',1,61),('Observe',61,137),('ReleaseSeat',108,143),
                           ('Walk',171,221),('Freeze',185,185),('Grab',232,326)]:
        rig.animation_data_clear()
        previous.clear()
        for f,t in enumerate(range(start,end+1),1):
            pose(t,name)
        act=rig.animation_data.action
        act.name='V01_'+name
        act.use_fake_user=True
    rig.animation_data.action=b.data.actions['V01_Walk']
    s.frame_end=50
    s.frame_set(1)
    b.ops.wm.save_as_mainfile(filepath=str(src.with_name('veilleur-actions.blend')),compress=True)
    sys.exit(0)

for f in range(1,361):
    # Arrêt franc, au milieu du troisième pas. Le joueur continue de regarder.
    t=f if f<185 else 185 if f<=225 else f-40
    def e(a,z):return ease(a,z,t)
    travel,attack,close=pose(t)
    b.context.view_layer.update()
    for entry in trails:
        n,anchor,length,phase,line,bead,source=entry
        loc=rig.matrix_world@pb[n].matrix@bones[n].matrix_local.inverted()@anchor
        age=(f+phase)%54
        if age==0:source=entry[6]=line.location.copy()-Z*line.scale.z
        line.location=loc
        line.scale.x=line.scale.y=1
        line.scale.z=length*(.23+.77*ease(0,54,age))
        if n!='head':
            visible=1-e(235,251)+e(307,320)
            line.scale*=0.001+visible*.999
        if source is not None:
            bead.location=source-Z*44*(age/30)**2
        bead.scale=(1,1,1) if source is not None and bead.location.z>.06 and age<18 and (n=='head' or visible>.9) else (.0001,)*3
        for item in (line,bead):
            key(item,'location');key(item,'scale')
    if f<=60:
        frame(wide,(-.4,-15+.83*e(1,61),4.4),(-1.85,0,5.08))
    elif f<=110:
        frame(detail,(-3.91+.58*e(61,110),-7,6.9),(-2.51,0,8.97))
    elif f<=272:
        frame(walk,(1.82-.95*e(111,232)-.58*ease(184,229,f),-17.2-travel*.73,4.15),(-1.64,-travel,5.0))
    else:
        frame(victim,(-1.14,-16.78+.17*close,5.64-.14*close+.17*(e(277,286)-e(292,301))),(-1.48,-11.4,7.44+1.14*attack))
rig.animation_data.action.name='Veilleur · rencontre'
s.frame_set(1)
s.camera=wide
if '--preview' in sys.argv:
    s.render.resolution_percentage=38
    s.render.image_settings.media_type='IMAGE'
    s.render.image_settings.file_format='PNG'
else:
    b.ops.wm.save_as_mainfile(filepath=str(src.with_name('veilleur-animations.blend')),compress=True)
prefs=b.context.preferences.addons['cycles'].preferences
prefs.compute_device_type='OPTIX'
prefs.refresh_devices()
if any(d.type=='OPTIX' for d in prefs.devices):
    for d in prefs.devices:d.use=d.type=='OPTIX'
    s.cycles.device='GPU';s.cycles.denoiser='OPTIX'
if '--preview' in sys.argv:
    for f in (12,89,116,132,158,186,248,272,283,310,316,325,359):
        s.frame_set(f)
        s.render.filepath=str(src.parents[4]/'build'/('v-%d.png'%f))
        b.ops.render.render(write_still=True)
elif '--render' in sys.argv:
    b.ops.render.render(animation=True)
