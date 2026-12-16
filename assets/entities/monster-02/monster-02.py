"""LAST STOP — Étude 02. Blender 5.3, une unité par stud, avant vers -Y.
Lancer dans une session dédiée avec blender -b --factory-startup --python-exit-code 1 -P monster-02.py
La variante est écrite dans v2/. Ajouter -- --original pour régénérer la première version.
Le fichier de travail contient le modèle et une collection séparée de présentation.
"""
import bpy, math, sys
from pathlib import Path
from mathutils import Vector as V
from math import sin, cos, pi, sqrt

if not bpy.app.background or bpy.data.filepath:
    raise RuntimeError("Utiliser une nouvelle session Blender en arrière-plan.")
out = Path(__file__).resolve().parent
variant = '--original' not in sys.argv
if variant:
    out = out / 'v2'
    out.mkdir(exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.unit_settings.system = 'NONE'
def group(name):
    c = bpy.data.collections.new(name)
    sc.collection.children.link(c)
    return c
model = group('monster-02')
stage = group('studio-reference-only')

def paint(name, rgb, rough=.54, metal=.05, glow=0):
    m = bpy.data.materials.new(name)
    m.diffuse_color = (*rgb,1)
    if not m.node_tree:
        m.use_nodes = True
    b = m.node_tree.nodes.get('Principled BSDF')
    b.inputs['Base Color'].default_value = (*rgb,1)
    b.inputs['Roughness'].default_value = rough
    b.inputs['Metallic'].default_value = metal
    if glow:
        b.inputs['Emission Color'].default_value = (*rgb,1)
        b.inputs['Emission Strength'].default_value = glow
    return m

skin = paint('basalt',(.012,.019,.032),.49)
edge = paint('ridge',(.026,.043,.067),.4,.21)
wire = paint('tendon',(.007,.009,.014),.61)
rim = paint('burnished-ring',(.065,.086,.11),.28,.6)
glass = paint('headlight',(.94,.99,1),.23,0,6)
def mesh(name,verts,faces,mat,coll=model):
    data=bpy.data.meshes.new(name)
    data.from_pydata(verts,[],faces)
    data.update()
    obj=bpy.data.objects.new(name,data)
    coll.objects.link(obj)
    data.materials.append(mat)
    return obj

# Anneaux successifs, avec transport de la normale pour éviter les torsions.
def tube(name,pts,radii,mat=skin,n=10):
    pts=list(map(V,pts))
    verts=[]; faces=[]; u=None
    for i,(p,r) in enumerate(zip(pts,radii)):
        axis=(pts[min(i+1,len(pts)-1)]-pts[max(i-1,0)]).normalized()
        u=axis.orthogonal().normalized() if u is None else (u-axis*u.dot(axis)).normalized()
        v=axis.cross(u)
        for j in range(n):
            t=2*pi*j/n
            verts.append(p+r*(u*cos(t)+v*sin(t)))
            if i:
                a=(i-1)*n+j; b=(i-1)*n+(j+1)%n
                faces.append((a,b,b+n,a+n))
    faces.extend([tuple(reversed(range(n))),tuple(range(len(verts)-n,len(verts)))])
    return mesh(name,verts,faces,mat)

def link(name,a,b,r,mat=skin):
    ts=[0,.09,.24,.53,.83,.94,1]
    return tube(name,[a.lerp(b,t) for t in ts],[r*f for f in (.76,1.05,.94,.71,.65,.82,.71)],mat)

def orb(name,pos,r,mat=skin,sub=2):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=sub,radius=r,location=pos)
    o=bpy.context.object
    for c in list(o.users_collection): c.objects.unlink(o)
    model.objects.link(o)
    o.name=o.data.name=name
    o.data.materials.append(mat)
    return o

def joint(a,b,l1,l2,pole):
    d=b-a; t=d.normalized()
    assert abs(l1-l2)<d.length<l1+l2
    x=(d.length_squared+l1*l1-l2*l2)/(2*d.length)
    guide=V(pole)
    return a+x*t+sqrt(l1*l1-x*x)*(guide-t*guide.dot(t)).normalized()

def cable(name,a,b,sag):
    tube(name,[a.lerp(b,k/14)+V(sag)*(4*k*(14-k)/196) for k in range(15)],[.081]*15,wire,6)

base=V((0,-7,18.5))
hip=base+V((0,12,0))
eye=V((0,-19.5,10))
axis=V((0,18,-7)).normalized()
tube('spine',[base.lerp(hip,i/10) for i in range(11)],
     [1.32,1.55,1.37,1.13,.97,.88,.79,.78,.85,1.12,1.06],skin,12)
for i in range(6):
    p=base.lerp(hip,.25+i*.115)
    tube('vertebra-'+str(i),[p+V((0,t,.56)) for t in (-.43,-.14,.36)],[.52,.68,.43],edge,8)

# Longueur de référence de la base au centre de la tête, portion terminale cachée dans la sphère.
def arch(h):
    return [base.lerp(eye,i/32)+V((0,-2.8*sin(pi*i/32),h*4*i*(32-i)/1024)) for i in range(33)]
def length(ps):
    return sum((a-b).length for a,b in zip(ps,ps[1:]))
lo,hi=0,30
for _ in range(30):
    h=(lo+hi)/2
    if length(arch(h))<24: lo=h
    else: hi=h
neck=arch(h)
assert abs(length(neck)-24)<.001
tube('neck',neck,[1.2-.4*i/32+.055*sin(pi*i/2) for i in range(33)],skin,14)
for side,tag in [(-1,'l'),(1,'r')]:
    offset=V((side*.62,0,-.28))
    for j,(i,k,sag) in enumerate([(3,20,4.2),(9,26,3.8),(20,30,1.95)]):
        cable('neck-cable-'+tag+str(j),neck[i]+offset,neck[k]+offset,(side*.29,-.65,sag*-1))
mask=paint('graphite',(.005,.008,.013),.72) if variant else skin
orb('head',eye,2.5,mask,4)
from mathutils import Matrix
roll=Matrix.Rotation(math.radians(14),3,axis) if variant else Matrix.Identity(3)
for s,tag in [(-1,'l'),(1,'r')]:
    right=roll @ V((1,0,0))
    p=eye+right*(s*1.2)
    def lamp(name,depths,radii,m):
        tube(name+'-'+tag,[p+axis*d for d in depths],radii,m,32)
    if variant:
        # Visière ferroviaire creuse. Le haut protège le phare, le bas dégage la lumière.
        up=right.cross(axis)
        rings=[(1.34,1.08,0),(2.14,.91,.05),(2.57,.79,.14),
               (2.84,.725,.23),(2.82,.665,.23),(2.46,.60,0),(2.35,.49,0)]
        vs=[]; fs=[]
        for i,(depth,r,lip) in enumerate(rings):
            for j in range(32):
                angle=j*pi/16
                vs.append(p+axis*(depth+lip*sin(angle))+r*(right*cos(angle)+up*sin(angle)))
                if i:
                    a=(i-1)*32+j; b=(i-1)*32+(j+1)%32
                    fs.append((a,b,b+32,a+32))
        fs.extend([tuple(reversed(range(32))),tuple(range(len(vs)-32,len(vs)))])
        mesh('socket-'+tag,vs,fs,mask)
        lamp('lens',[2.33,2.47,2.53,2.56],[.55,.55,.42,.18],glass)
        continue
    lamp('socket',[1.48,2.17,2.69,2.82],[1.09,1,.92,.89],skin)
    lamp('bezel',[2.79,2.85,2.91],[.89,.9,.82],rim)
    lamp('shade',[2.908,2.94],[.79,.72],wire)
    lamp('iris',[2.935,2.96,2.98],[.667,.64,.59],edge)
    lamp('lens',[2.975,3.02,3.09,3.12],[.55,.55,.41,.19],glass)

for s,tag in [(-1,'l'),(1,'r')]:
    sh=base+V((s*3.5,0,0))
    link('clavicle-'+tag,base,sh,1.16)
    wrist=V((s*15,-16,-2.2))
    elbow=joint(sh,wrist,16,14,(s*1.6,-.85,.85))
    print(tag,'arm',sh,elbow,wrist)
    assert elbow.y < -13.6
    assert abs((elbow-sh).length-16)<.001 and abs((elbow-wrist).length-14)<.001
    link('upper-arm-'+tag,sh,elbow,.95 if variant else 1.05)
    link('forearm-'+tag,elbow,wrist,.68 if variant else .79)
    orb('shoulder-'+tag,sh,1.27)
    orb('elbow-'+tag,elbow,.76,edge)
    orb('wrist-'+tag,wrist,.54)
    # Quatre doigts de longueur développée maximale 4, indépendants du point de portée.
    for j in range(4):
        k=j-1.5
        a=wrist+V((s*.19*k,0,0))
        b=wrist+V((s*.43*k,-.33,-.80))
        c=wrist+V((s*.74*k,-.55,-1.84))
        d=wrist+V((s*.92*k,-.29,-2.93))
        end=wrist+V((s*.95*k,-.05,-3.5))
        if variant:
            # Phalanges en éventail et crochet terminal, sans allonger les doigts.
            b=wrist+V((s*.44*k,-.36,-.72))
            c=wrist+V((s*.82*k,-.70,-1.62))
            d=wrist+V((s*1.06*k,-.53,-2.91+.21*abs(k)))
            end=wrist+V((s*1.12*k,-.02,-3.53+.25*abs(k)))
        path=[a,b,c,d,end]
        assert length(path)<=4
        tube('finger-'+tag+str(j),path[:4],[.26,.24,.174,.125],skin,8)
        orb('knuckle-'+tag+str(j),c,.184,edge,1)
        tube('talon-'+tag+str(j),[d.lerp(c,.07),d,end],[.125,.135,.014],edge,8)
    root=hip+V((s*1.65,0,0))
    link('pelvis-'+tag,hip,root,1)
    foot=V((s*11,6.5,11.6))
    heel=foot+V((s*1,4,sqrt(19)))
    knee=joint(root,heel,12,10,(s*.4,.65,1))
    assert all(abs((b-a).length-n)<.001 for a,b,n in [(root,knee,12),(knee,heel,10),(heel,foot,6)])
    print(tag,'leg',root,knee,heel,foot)
    orb('hip-'+tag,root,1.02)
    link('thigh-'+tag,root,knee,1.05)
    orb('knee-'+tag,knee,.83,edge)
    link('shin-'+tag,knee,heel,.81)
    orb('heel-'+tag,heel,.63)
    link('ankle-'+tag,heel,foot+V((0,0,.4)),.63)
    orb('pad-'+tag,foot+V((0,0,.41)),.41)
    for j in range(4):
        x=(j-1.5)*.57
        tube('toe-'+tag+str(j),[foot+V((x*f,y,z)) for f,y,z in
             [(.19,.05,.41),(.56,-.31,.48),(.86,-.71,.31),(1,-.97,.035)]],[.18,.16,.115,.018],skin,7)

for obj in model.objects:
    assert not obj.data.validate(),obj.name
    obj.data.calc_loop_triangles()
tris=sum(len(o.data.loop_triangles) for o in model.objects)
print('TRIANGLES',tris)
assert tris<=20000
# Gabarit indépendant, exclu du budget de l'entité.
blue=paint('coach',(.029,.069,.13))
stripe=paint('brass',(.78,.385,.06),.4,.28)
ground=paint('concrete',(.18,.26,.34))
steel=paint('steel',(.084,.13,.19),.45,.32)
warm=paint('cabin',(.99,.48,.14),.45,0,1.4)
def block(name,p,sz,mat,bevel=.06):
    bpy.ops.mesh.primitive_cube_add(size=1,location=p)
    o=bpy.context.object
    for c in list(o.users_collection): c.objects.unlink(o)
    stage.objects.link(o)
    o.name=name
    o.dimensions=sz
    bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    o.data.materials.append(mat)
    if bevel:
        b=o.modifiers.new('round','BEVEL')
        b.width=bevel; b.segments=2
    return o
block('ground',(0,0,-6.21),(900,900,1),ground,0)
block('floor',(0,0,-.55),(64,24,1.1),blue)
block('chassis',(0,0,-2),(59,17,2),wire,.2)
block('roof',(0,0,11.35),(64,24,.5),steel,.18)
for x in (-31.8,31.8):
    block('end',(x,0,5.55),(.4,23.5,11.1),blue)
for x in (-25.5,-8.5,0,8.5,25.5):
    block('light',(x,0,10.94),(4,.6,.18),warm)
for x in (-22,22):
    block('bogie',(x,0,-3.6),(10,15,2.1),skin)
    for dx in (-3,3):
        for s in (-1,1):
            block('wheel',(x+dx,s*7,-4.04),(2.65,.85,2.65),steel,.4)
for s in [-1,1]:
    block('rail',(0,7*s,-5.5),(200,.5,.4),steel)
    block('belt',(0,11.5*s,1.75),(64,1,3.5),blue)
    block('lintel',(0,11.5*s,9.8),(64,1,2.6),blue)
    block('trim',(0,12.02*s,2.7),(64,.06,.24),stripe,.015)
    for x,w in [(-30.5,3),(-16.75,10.5),(-4.25,2.5),(4.25,2.5),(16.75,10.5),(30.5,3)]:
        block('pillar',(x,11.5*s,6),(w,1,5),blue)
    for x in (-16.75,16.75):
        block('door',(x,12.08*s,4.6),(6,.18,9.2),steel)
        for dx in (-1.35,1.35):
            block('pane',(x+dx,12.21*s,6),(1.6,.12,3.8),wire,.05)
        block('split',(x,12.2*s,4.5),(.1,.1,9),skin)
    for x in (-25.5,-8.5,0,8.5,25.5):
        block('sill',(x,11.5*s,3.4),(7.2 if abs(x)>20 else 6.2,1.35,.2),steel)
    for x in (s*15,):
        block('vent',(x,0,12.15),(7,5,1.1),steel,.15)
        for j in range(7):
            block('slat',(x-2.4+j*.8,0,12.72),(.32,4,.06),skin,.02)
def aim(o,p):
    o.rotation_euler=(V(p)-o.location).to_track_quat('-Z','Y').to_euler()
def light(name,position,target,power,size,rgb):
    d=bpy.data.lights.new(name,'AREA')
    d.energy=power; d.shape='DISK'; d.size=size; d.color=rgb
    ob=bpy.data.objects.new(name,d); stage.objects.link(ob)
    ob.location=position; aim(ob,target)
light('key',(-26,-34,54),(0,0,10),44000,32,(.72,.87,1))
light('back',(6,28,40),(0,0,14),95000,26,(.55,.76,1))
light('side',(38,-4,20),(0,0,12),23500,16,(1,.75,.49))
light('bounce',(0,-13,9),(0,-19.5,10),650,5,(.63,.8,1))
sc.world=bpy.data.worlds.new('dusk')
if not sc.world.node_tree:
    sc.world.use_nodes=True
bg=sc.world.node_tree.nodes.get('Background')
bg.inputs[0].default_value=(.24,.39,.59,1)
bg.inputs[1].default_value=.48
def camera(name,location,target,lens):
    d=bpy.data.cameras.new(name)
    ob=bpy.data.objects.new(name,d); stage.objects.link(ob)
    ob.location=location; aim(ob,target); d.lens=lens
    return ob
hero=camera('exterior',(-57,-95,37),(0,-2,9),51)
view=camera('window',(0,-6,4.75),(0,-19.5,9.6),28)
profile=camera('profile',(-94,-24,24),(0,-4,10),46)
portrait=camera('portrait',(-85,-68,22),(0,-3,9),49)
sc.camera=hero
sc.render.engine='CYCLES'
sc.cycles.samples=6
sc.cycles.max_bounces=3
sc.cycles.use_denoising=True
sc.render.resolution_x=1440
sc.render.resolution_y=900
sc.render.resolution_percentage=100
sc.render.image_settings.file_format='PNG'
sc.view_settings.view_transform='AgX'
sc.view_settings.look='AgX - Medium High Contrast'
sc.render.filepath='//monster-02-exterior.png'
sc['triangles']=tris
sc['unit']='1 stud'
bpy.ops.object.select_all(action='DESELECT')
bpy.context.view_layer.objects.active=model.objects['spine']
for screen in bpy.data.screens:
    for area in screen.areas:
        if area.type=='VIEW_3D':
            area.spaces.active.region_3d.view_distance=71
            area.spaces.active.region_3d.view_location=(0,0,10)
            area.spaces.active.region_3d.view_perspective='CAMERA'
            area.spaces.active.overlay.show_overlays=False
            area.spaces.active.shading.color_type='MATERIAL'
bpy.context.preferences.filepaths.save_version=0
if hasattr(bpy.context.preferences.filepaths,'file_preview_type'):
    bpy.context.preferences.filepaths.file_preview_type='NONE'
bpy.ops.wm.save_as_mainfile(filepath=str(out/'monster-02.blend'),compress=True)
for label,cam in [('exterior',hero),('window',view),('profile',profile)]:
    sc.camera=cam
    sc.render.filepath=str(out/('monster-02-'+label+'.png'))
    bpy.ops.render.render(write_still=True)

# Pose de présentation après sauvegarde. Tourner les phares vers le spectateur.
turn=Matrix.Translation(eye) @ Matrix.Rotation(2.57,4,'Z') @ Matrix.Rotation(.25,4,'X') @ Matrix.Rotation(-.28,4,'Y') @ Matrix.Translation(-eye)
for ob in model.objects:
    if ob.name.split('-')[0] in ('socket','bezel','shade','iris','lens'):
        ob.matrix_world=turn @ ob.matrix_world
light('halo',(8,8,55),(24,30,-5.7),185000,42,(.5,.75,1))
sc.camera=portrait
sc.render.filepath=str(out/'monster-02-portrait.png')
bpy.ops.render.render(write_still=True)

# Étude nocturne indépendante du fichier de travail et du jeu.
if variant:
    for ob in model.objects:
        if ob.name.split('-')[0] in ('socket','lens'):
            ob.matrix_world=Matrix.Identity(4)
    for ob in stage.objects:
        if ob.type=='LIGHT':
            ob.data.energy*=.016
    bg.inputs[0].default_value=(.022,.052,.095,1)
    bg.inputs[1].default_value=.55
    light('moon',(5,-29,19),eye,1250,6,(.36,.63,1))
    light('alarm',(-6,-4,8),(2,-11,5),135,4,(1,.035,.012))
    light('spill',(0,-16,8),(0,-10,5),92,4,(.66,.84,1))
    sc.camera=camera('night',(-3.3,-1,4.7),(-1.3,-13,7.3),31)
    sc.cycles.samples=16
    sc.render.filepath=str(out/'monster-02-night.png')
    bpy.ops.render.render(write_still=True)
