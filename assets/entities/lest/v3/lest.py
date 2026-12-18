"""Le Lest · prototype de silhouette et de prise sur passerelle."""
import bpy as b, sys, random
from math import sin,cos,pi,sqrt,exp
from mathutils import Vector as V, Quaternion as Q
from pathlib import Path
out=Path(__file__).parent
b.ops.wm.read_factory_settings(use_empty=True)
s=b.context.scene
rng=random.Random(44)
def collection(n):
    g=b.data.collections.new(n);s.collection.children.link(g);return g
creature=collection('L01 · Le Lest')
decor=collection('Passerelle témoin')
def mat(n,c,rough=.52,metal=0,power=0):
    m=b.data.materials.new(n);m.use_nodes=True;m.diffuse_color=(*c,1)
    bs=m.node_tree.nodes.get('Principled BSDF')
    for key,v in [('Base Color',m.diffuse_color),('Roughness',rough),('Metallic',metal),('Emission Color',m.diffuse_color),('Emission Strength',power)]:bs.inputs[key].default_value=v
    return m
cables=[mat('Gaine '+str(i),(.004+i*.002,.005+i*.002,.01+i*.003),.51+i*.05) for i in range(3)]
skin=cables[0]
iron=mat('Fonte',(.068,.058,.056),.43,.68)
edge=mat('Acier',(.16,.14,.12),.36,.74)
gold=mat('Ocre usé',(.44,.234,.046),.42,.51)
floor=mat('Tablier',(.044,.06,.09),.34,.42)
blue=mat('Voiture',(.025,.069,.138),.44,.32)
glass=mat('Vitres',(.085,.14,.21),.3,.15,.32)
eye=mat('Fente', (1,.83,.62),.26,0,9)
red=mat('Signal',(1,.014,.006),.3,0,6)
X,Y,Z=[V(v) for v in [(1,0,0),(0,1,0),(0,0,1)]]
zero=V((0,0,0))
def mesh(n,verts,faces,m,parent=None):
    data=b.data.meshes.new(n);data.from_pydata(verts,[],faces);data.materials.append(m)
    ob=b.data.objects.new(n,data);creature.objects.link(ob);ob.parent=parent
    return ob
def empty(n,parent=None):
    ob=b.data.objects.new(n,None);creature.objects.link(ob);ob.parent=parent;ob.empty_display_size=.1
    return ob
def tube(n,path,r,m=skin,parent=None,N=7):
    pts=list(map(V,path));verts=[];faces=[]
    if isinstance(r,(int,float)):r=[r]*len(pts)
    for j,p in enumerate(pts):
        tangent=(pts[min(j+1,len(pts)-1)]-pts[max(j-1,0)]).normalized()
        if not j:u=X if abs(tangent.x)<.9 else Y
        u=(u-tangent*u.dot(tangent)).normalized()
        v=tangent.cross(u)
        for i in range(N):
            a=2*pi*(i+.5)/N
            verts.append(p+r[j]*(u*cos(a)+v*sin(a)))
            if j:
                k=(j-1)*N+i;l=(j-1)*N+(i+1)%N
                faces.append((k,l,l+N,k+N))
    faces.extend([tuple(reversed(range(N))),tuple(range(len(verts)-N,len(verts)))])
    return mesh(n,verts,faces,m,parent)
def oval(n,p,rad,m=skin,parent=None,N=10):
    pts=[];faces=[]
    for j in range(7):
        a=-1.52+j*3.04/6
        for i in range(N):
            t=2*pi*i/N
            pts.append(V(p)+V((rad[0]*cos(a)*cos(t),rad[1]*cos(a)*sin(t),rad[2]*sin(a))))
            if j:
                k=(j-1)*N+i;l=(j-1)*N+(i+1)%N
                faces.append((k,l,l+N,k+N))
    faces.extend([tuple(reversed(range(N))),tuple(range(len(pts)-N,len(pts)))])
    return mesh(n,pts,faces,m,parent)
def box(n,p,sz,m,r=.018):
    b.ops.mesh.primitive_cube_add(size=1,location=p)
    o=b.context.object
    for g in list(o.users_collection):g.objects.unlink(o)
    decor.objects.link(o);o.name=n;o.dimensions=sz
    b.ops.object.transform_apply(location=False,rotation=False,scale=True)
    o.data.materials.append(m)
    if r:mod=o.modifiers.new('Biseau','BEVEL');mod.width=r;mod.segments=1
    return o
# La barre traverse l'ouverture du crochet suivant X.
box('Main courante',(0,0,3),(44,.23,.22),gold,.03)
box('Lisse basse',(0,0,1.15),(44,.136,.14),gold)
for i in range(-6,7):
    x=i*4.9-1.30
    box('Montant',(x,0,1.49),(.15,.16,2.95),gold)
    box('Platine',(x,0,.065),(.39,.42,.13),iron)
for i in range(-11,12):
    box('Passerelle',(2*i,-2.05,-.135),(1.997,4.7,.27),floor,.024)
    box('Bordure',(2*i,-.37,.006),(1.83,.07,.012),gold,0)
box('Voiture',(1,12,2.1),(43,5.5,6.6),blue,.23)
box('Toit',(1,12,5.48),(43.24,5.73,.27),floor,.09)
box('Ligne',(1,9.21,1.08),(43,.095,.16),gold)
for i in range(-7,8):
    box('Cadre',(i*2.88,9.19,3.05),(2.38,.13,2.03),iron,.08)
    box('Baie',(i*2.88,9.09,3.05),(2.15,.095,1.76),glass,.06)
    box('Traverse',(i*2.88,9,3.05),(.083,.12,1.75),floor)
for x in [-8,11,16]:
    box('Mât',(x,4.4,2),(.15,.15,9),iron)
    box('Capot',(x,4.4,6.46),(.63,.59,.22),iron)
    box('Feu',(x,4.4,6.24),(.48,.45,.24),red)
# Crochet ouvert et collier riveté.
H=V((-2.01,0,.952))
arc=[H+V((0,.51*cos(a),.51*sin(a))) for a in [1.01,1.41,1.81,2.21,2.61,3.01,3.41,3.81,4.21,4.61,5.01,5.41,5.75]]
tube('Crochet droit',arc,[.24,.24,.229,.218,.2,.2,.196,.185,.161,.14,.12,.068,.011],iron,N=10)
A=arc[0];axis=V((0,.74,.67)).normalized()
tube('Manchon',[A+axis*t for t in [-.12,.06,.47,.57]],[.27,.421,.426,.31],iron,N=12)
tube('Frette',[A+axis*t for t in [.10,.15,.4,.45]],[.425,.456,.456,.426],edge,N=12)
for i in range(10):
    t=i*pi/5
    normal=cos(t)*X+sin(t)*axis.cross(X)
    pt=A+.27*axis+.41*normal
    tube('Rivet',[pt,pt+.081*normal],.065,iron,N=6)
# Le coude reste solidaire du crochet. Le dernier segment rejoint le thorax.
hinge=V((-1.87,1.04,1.66))
tube('Bras droit',[A+.38*axis,hinge],[.31,.284])
oval('Coude droit',hinge,(.32,)*3)
bridge=tube('Tendon droit',[zero,.45*X,X],[.29,.257,.274])
body=empty('Masse suspendue')
centre=V((0,1.40,.68))
body.scale=(.78,)*3
oval('Embase droite',(-1.37,0,.22),(.47,.44,.47),skin,body)
oval('Embase gauche',(1.37,-.14,.04),(.43,.39,.45),skin,body)
oval('Noyau',zero,(1.59,1.045,1.36),skin,body,16)
# Câbles du sommet au vide, avec une ouverture autour de la fente.
tails=[]
for i in range(29):
    u=(i-14)/14
    phi=u*1.52
    w=rng.uniform(.076,.135);phase=rng.uniform(0,6.28)
    path=[]
    for j in range(12):
        a=-1.72+j*.268
        x=1.69*sin(phi)+.112*sin(3*a+phase)
        y=-1.17*cos(phi)*cos(a)+.045*sin(a*5+phase)
        z=1.47*sqrt(max(.12,cos(phi)))*sin(a)+.067*cos(4*a+phase)
        if z<.94 and a<1.1 and abs(x)<.41:
            x=(1 if u>=0 else -1)*(.355+.068*cos(phase+2*a))
        path.append(V((x,y,z)))
    path[0].x*=.68
    path[0].z=min(-.93,path[0].z)
    path[-1]*=.72
    radius=[w*rng.uniform(.89,1.11) for _ in path]
    tube('Gaine',path,radius,cables[i%3],body)
    start=path[0];length=rng.uniform(2.4,5.4)
    line=[V((.15*sin(phase+j*.95)-.15*sin(phase)+u*j*.086,.16*sin(j*.7+phase)-.16*sin(phase)+.075*j,-length*j/9)) for j in range(10)]
    tail=tube('Brin libre',line,[w*(1-(j/9)**2*.94) for j in range(10)],cables[i%3],body)
    tail.location=start;tails.append((tail,phase))
for i in range(6):
    pts=[]
    for j in range(15):
        u=(j-7)/7
        a=.76+i*.22+.28*sin(5*u+i*1.42)
        pts.append((u*1.63,-1.34*sqrt(1-.94*u*u)*cos(a),1.57*sqrt(1-.88*u*u)*sin(a)))
    pts[0]=V(pts[0])*.68;pts[-1]=V(pts[-1])*.68
    tube('Nœud',pts,.096+i*.006,cables[i%3],body)
# Les mèches arrière reviennent sous le noyau, loin des pivots.
for i in range(-9,10):
    phi=i*.115
    path=[]
    for j in range(17):
        angle=-1.85+j*.246
        lon=phi+.07*sin(3*angle+i*.84)
        p=V((1.55*sin(lon),1.146*cos(lon)*cos(angle),1.50*cos(lon)*sin(angle)))
        if j==0 or j==16:p*=.68
        path.append(p)
    tube('Gaine dos',path,.104+.018*cos(i*3),cables[i%3],body)
oval('Creux',(-.045,-1.03,.04),(.275,.16,.71),skin,body)
mesh('Fente ivoire',[(-.139,-1.21,-.37),(-.068,-1.216,-.49),(-.008,-1.215,-.36),(.055,-1.21,.39),(-.026,-1.22,.28),(-.065,-1.21,.52)],[(0,1,2,4),(2,3,4),(0,4,5)],eye,body)
# Bras gauche et doigts articulés dans le repère du poignet.
upper=tube('Bras gauche',[zero,.42*X,1.34*X,1.79*X],[.235,.209,.14,.156])
lower=tube('Avant-bras',[zero,.54*X,1.42*X,1.79*X],[.16,.19,.113,.14])
joint=oval('Coude',zero,(.194,)*3)
shoulder=oval('Épaule',zero,(.27,)*3)
hand=empty('Poignet gauche')
oval('Carpe',zero,(.175,)*3,skin,hand)
oval('Paume',(.35,0,0),(.462,.15,.392),skin,hand,8)
digits=[]
for i in range(5):
    thumb=i==4
    h=(i-1.5)
    pt=V((.19,-.107,-.227)) if thumb else V((.64-.041*h*h,0,h*.197))
    parent=hand
    chain=[]
    lengths=[.367,.29,.26] if thumb else [.56-.049*h*h,.436-.047*h*h,.339-.035*h*h]
    for j,L in enumerate(lengths):
        link=empty('Phalange %s.%s'%(i,j),parent)
        link.location=pt
        oval('Articulation',zero,(.091-j*.012,)*3,skin,link,7)
        tube('Griffe' if j==2 else 'Doigt',[zero,X*.49*L,X*L],[.086-.01*j,.077-.01*j,.006 if j==2 else .066],skin,link)
        pt=X*L;chain.append(link);parent=link
    digits.append(chain)
def smooth(a,z,t):
    v=max(0,min(1,(t-a)/(z-a)));return v*v*(3-2*v)
def pulse(t):
    t=max(0,t);return exp(-t/11)*sin(.34*t)
def key(o,path):
    o.keyframe_insert(data_path=path,frame=f)
def move(o,p):
    o.location=p;key(o,'location')
def rotate(o,q):
    o.rotation_mode='QUATERNION'
    if o.rotation_quaternion.dot(q)<0:q.negate()
    o.rotation_quaternion=q;key(o,'rotation_quaternion')
# Déformation progressive des mèches proches de chaque épaule.
locks=[]
for obj in list(creature.objects):
    if not obj.name.startswith(('Gaine','Nœud')):continue
    for v in obj.data.vertices:
        x,y,z=v.co
        cap=1.14+.68*smooth(.33,1.13,abs(z-.08))
        if x>cap:v.co.x=cap+.08*(x-cap)
        if x<0:v.co.x=max(x,-.99-.58*smooth(.54,1.24,abs(z-.14)))
    obj.shape_key_add(name='Repos')
    flex=obj.shape_key_add(name='Écartement')
    flex.slider_min=-1
    for index,v in enumerate(flex.data):
        if index<7 or index>=len(flex.data)-7:continue
        x,y,z=v.co
        k=smooth(.41,1.12,x)*(1-smooth(.22,1.28,abs(z)))
        v.co+=V((-.09,-.13,-.31))*k
    locks.append(flex)
# Mèches latérales, devant les épaules. Les racines restent dans le noyau.
for side in (-1,1):
    for i in range(6):
        u=i/5
        phase=i*1.78+side*.61
        path=[]
        for j,(x,y,z) in enumerate([
            (.47+.29*u,-.24,.84),(.68+.32*u,-.46,1.30-.12*u),
            (.94+.34*u,-.62,1.17-.08*u),(1.05+.49*u,-.76,.86),
            (1.10+.56*u,-.91,.54),(1.12+.62*u,-.93,.19),
            (1.10+.59*u,-.88,-.18),(1.06+.55*u,-.81,-.56),
            (1.04+.54*u,-.72,-.93),(1.16+.58*u,-.61,-1.34),
            (1.23+.61*u,-.47,-1.87-.32*sin(phase))]):
            if side>0: x-=.46*u*smooth(.0,.48,1-z)*smooth(.0,.48,z+1.12)
            path.append(V((side*(x+.052*sin(phase+j*1.34)),y+.052*cos(phase+j),z)))
        strand=tube('Gaine latérale',path,[.084,.109,.119,.122,.115,.11,.103,.097,.083,.061,.006],cables[i%3],body)
        strand.shape_key_add(name='Repos')
        flex=strand.shape_key_add(name='Balancement')
        flex.slider_min=-1
        for index,v in enumerate(flex.data):
            t=(index//7)/10
            v.co+=V((side*(.21+.066*sin(phase)),-.12,-.076))*t**1.7
        locks.append(flex)
# Mannequin témoin
denim=mat('Denim',(.048,.108,.178))
coat=mat('Veste',(.41,.174,.035))
sole=mat('Semelle',(.125,.138,.15))
def block(n,sz,m):
    return box(n,zero,sz,m,.045)
boot=block('Botte',(.79,.52,.36),floor)
ankle=block('Cheville',(.40,.39,1.18),denim)
thigh=block('Cuisse',(.58,.55,1.21),denim)
other=block('Appui',(.57,.56,2.29),denim)
shoe=block('Chaussure',(.89,.58,.35),floor)
torso=block('Veste', (1.01,1.45,1.68),coat)
head=block('Tête',(.89,.95,.94),sole)
arms=[block('Manche',(.53,.49,1.57),coat) for _ in range(2)]
def segment(o,p,q):
    move(o,(p+q)*.5)
    rotate(o,Z.rotation_difference((q-p).normalized()))
for f in range(1,181):
    def e(a,z):return smooth(a,z,f)
    load=e(14,32)-e(32,49)
    reach=e(32,53)-e(135,169)
    grab=e(50,62)-e(121,132)
    pull=e(63,77)-.37*e(80,92)+.32*e(96,106)-.95*e(121,136)
    fight=sin(f*.53)*(e(76,84)-e(119,127))
    recoil=pulse(f-54)
    tilt=Q(X,.127*reach-.061*load+.024*recoil)@Q(Y,.058*reach+.013*sin(.11*f))
    pos=centre+V((.11*reach,-.195*reach+.09*load,.03*sin(f*.118)-.064*load+.086*reach-.044*recoil))
    move(body,pos);rotate(body,tilt)
    flexion=.67*reach-.31*load+.14*pulse(f-54)+.075*sin(f*.134)
    for i,flex in enumerate(locks):
        flex.value=flexion+.064*sin(i+f*.23)
        flex.keyframe_insert(data_path='value',frame=f)
    for tail,phase in tails:
        tail.rotation_euler=(.036*sin(f*.115+phase)+.083*pulse(f-49-phase)-.11*reach+.109*pulse(f-70-phase),.042*sin(f*.098+phase)+.06*pulse(f-78-phase),0)
        key(tail,'rotation_euler')
    socket=pos+tilt@V((-1.20,0,.20))
    move(bridge,hinge);rotate(bridge,X.rotation_difference(socket-hinge))
    bridge.scale.x=(socket-hinge).length;key(bridge,'scale')
    a=pos+tilt@V((1.233,-.21,.04))
    target=V((.14+.046*sin(f*.17)-.14*load,-1.05+.027*cos(.13*f),.757+.03*sin(f*.13)+.041*load))
    foot=V((2.29+.044*fight+.54*e(133,155),-1.74+.46*pull,.88+.21*pull+.026*fight+.18*sin(pi*e(133,155))))
    hip=V((2.97+.46*e(133,155),-1.24+.19*pull,2.46-.18*pull+.045*fight))
    move(boot,foot+V((.136,0,-.69)))
    move(ankle,foot)
    segment(thigh,foot+Z*.52,hip-Y*.43)
    move(shoe,(3.49,-.91,.182))
    segment(other,V((3.36,-.91,.25)),hip+Y*.33)
    move(torso,hip+Z*.82);move(head,hip+Z*2.15)
    for i,o in enumerate(arms):
        move(o,hip+V((.09,(2*i-1)*.956,.83)))
        rotate(o,Q(Y,(2*i-1)*(.18+.45*pull+.08*fight)))
    w=target.lerp(foot-V((.885,.385,0)),reach)
    w.x-=.54*e(133,155)*reach
    w.y-=.34*sin(reach*pi)+.23*(e(123,135)-e(136,150))
    w.x-=.29*sin(reach*pi)
    delta=w-a;u=delta.normalized()
    assert delta.length<3.58
    along=(1.79**2-1.79**2+delta.length_squared)/(2*delta.length)
    pole=V((1,0,-.106-.225*reach))
    elbow=a+u*along+(pole-u*pole.dot(u)).normalized()*sqrt(1.79**2-along**2)
    for obj,pt in [(shoulder,a),(upper,a),(lower,elbow),(joint,elbow),(hand,w)]:move(obj,pt)
    rotate(upper,X.rotation_difference(elbow-a));rotate(lower,X.rotation_difference(w-elbow))
    rotate(hand,Q(Z,-.51+.51*reach+.11*load)@Q(Y,-.059*(1-reach)+-.072*sin(pi*reach))@Q(X,.16*(1-reach)))
    for i,chain in enumerate(digits):
        delay=abs(i-2)*1.13
        curl=e(51+delay,61+delay)-e(120+delay,130+delay)
        twitch=.057*sin(f*.168+i*.92)+.14*load
        for j,link in enumerate(chain):
            if i==4:
                fan=[1.28,.32,-.35][j]*(1-.85*curl)
                bend=[-1.02,-.24,.42][j]+(e(33,50)-e(139,156))*[2.26,.96,-.95][j]
            else:
                fan=(i-1.5)*[.291,.006,-.047][j]*(1-.89*curl)
                bend=[-.18,.26,.26][j]+curl*[.23,1.04,.98][j]+twitch*(1-curl)
            rotate(link,Q(Y,-fan)@Q(Z,bend))
def light(n,pos,target,c,p,size):
    lamp=b.data.lights.new(n,'AREA');lamp.color=c;lamp.energy=p;lamp.size=size
    obj=b.data.objects.new(n,lamp);decor.objects.link(obj)
    obj.location=pos;obj.rotation_euler=(V(target)-V(pos)).to_track_quat('-Z','Y').to_euler()
light('Rive',(-3,4,8),(0,0,3),(.32,.54,1),1700,4)
light('Lune',(4,1,7),(1,-1,3),(.46,.64,1),960,3)
light('Reflet',(-3,-4,6),(0,0,3),(.58,.68,1),510,5)
light('Lampe',(3,-5,2.6),(1,0,3),(1,.68,.44),245,3)
for x in [-8,11,16]:light('Alerte',(x,4,6),(x,0,1),(1,.021,.011),460,2)
s.world=b.data.worlds.new('Nuit');s.world.use_nodes=True;s.world.node_tree.nodes['Background'].inputs['Color'].default_value=(.014,.033,.068,1)
cam=b.data.objects.new('Passerelle',b.data.cameras.new('Objectif'));decor.objects.link(cam);s.camera=cam
def camera(pt,target,lens):
    cam.location=pt;cam.rotation_euler=(V(target)-V(pt)).to_track_quat('-Z','Y').to_euler()
    cam.data.lens=lens
for f,pt,aim,lens in [(1,(-4.7,-9,1.58),(.32,0,1.18),46),(32,(-4.3,-8.7,1.46),(.35,0,1.16),46),(61,(-1.6,-8.6,1.39),(.66,-.46,1.19),39),(119,(-1.26,-8.38,1.33),(.66,-.46,1.15),39),(180,(-4.7,-9,1.58),(.32,0,1.18),46)]:
    camera(pt,aim,lens);key(cam,'location');key(cam,'rotation_euler');key(cam.data,'lens')
s.render.engine='CYCLES';s.cycles.samples=10;s.cycles.use_denoising=True
s.render.resolution_x=1440;s.render.resolution_y=900;s.render.resolution_percentage=100
s.render.fps=30;s.frame_start=1;s.frame_end=180
shots=[(1,'affut'),(32,'armement'),(62,'saisie'),(88,'traction'),(133,'liberation')]
for f,n in shots:s.timeline_markers.new(n,frame=f)
s.frame_set(1)
b.ops.object.select_all(action='DESELECT')
for screen in b.data.screens:
    for area in screen.areas:
        if area.type=='VIEW_3D':
            space=area.spaces.active;space.region_3d.view_perspective='CAMERA'
            space.overlay.show_overlays=False;space.shading.color_type='MATERIAL'
if '--preview' in sys.argv:
    b.ops.wm.save_as_mainfile(filepath=str(out.parents[3]/'build'/'lest3-test.blend'),compress=True);s.render.resolution_percentage=45;s.cycles.samples=3
else:
    b.context.preferences.filepaths.save_version=0
    b.ops.wm.save_as_mainfile(filepath=str(out/'lest.blend'),compress=True)
prefs=b.context.preferences.addons['cycles'].preferences
prefs.compute_device_type='OPTIX';prefs.refresh_devices()
if any(d.type=='OPTIX' for d in prefs.devices):
    for device in prefs.devices:device.use=device.type=='OPTIX'
    s.cycles.device='GPU';s.cycles.denoiser='OPTIX'
for f,n in shots:
    s.frame_set(f);s.render.filepath=str(out/(n+'.png'));b.ops.render.render(write_still=True)
if '--render' in sys.argv:
    s.render.image_settings.media_type='VIDEO';s.render.image_settings.file_format='FFMPEG'
    s.render.ffmpeg.format='MPEG4';s.render.ffmpeg.codec='H264';s.render.ffmpeg.constant_rate_factor='HIGH'
    s.render.resolution_percentage=80;s.cycles.samples=4;s.render.filepath=str(out/'lest-v3.mp4')
    b.ops.render.render(animation=True)


