"""Génération depuis Blender vide en arrière-plan, 1 unité = 1 stud."""
from pathlib import Path
from math import sin,cos,pi,radians
import bpy as b
from mathutils import Vector as V, Matrix as M
assert b.app.background
b.ops.wm.read_factory_settings(use_empty=True)
out=Path(__file__).parent
s=b.context.scene
def group(name):
    g=b.data.collections.new(name)
    s.collection.children.link(g)
    return g
char=group('Veilleur V01')
env=group('Wagon témoin · hors export')
def mat(name,rgb,rough=.5,power=0):
    m=b.data.materials.new(name)
    m.use_nodes=True
    m.diffuse_color=(*rgb,1)
    p=m.node_tree.nodes.get('Principled BSDF')
    p.inputs['Base Color'].default_value=m.diffuse_color
    p.inputs['Roughness'].default_value=rough
    p.inputs['Emission Color'].default_value=m.diffuse_color
    p.inputs['Emission Strength'].default_value=power
    return m
skin=mat('Graphite',(.002,.003,.006),.53)
oil=mat('Encre',(.002,.003,.006),.115)
ivory=mat('Anneau', (1,.87,.63),.3,9)
blue=mat('Velours',(.028,.052,.128))
grey=mat('Acier bleui',(.061,.08,.117))
dark=mat('Caoutchouc',(.027,.038,.06))
gold=mat('Ocre',(.72,.36,.065))
glass=mat('Brume',(.11,.18,.31),.4,.43)
strip=mat('Néon',(.55,.75,1),.3,3)
red=mat('Secours',(1,.012,.008),.3,6)
pieces=[]
def mesh(name,verts,faces,m,bone=None):
    data=b.data.meshes.new(name)
    data.from_pydata(verts,[],faces)
    data.materials.append(m)
    obj=b.data.objects.new(name,data)
    (char if bone else env).objects.link(obj)
    if bone:
        obj.vertex_groups.new(name=bone).add(list(range(len(verts))),1,'REPLACE')
        pieces.append(obj)
    return obj
def stack(name,rows,material,bone,pose=M.Identity(4),n=8):
    verts=[];faces=[]
    for j,(z,x,y,w,d) in enumerate(rows):
        for i in range(n):
            a=2*pi*(i+.5)/n
            verts.append(pose@V((x+w*cos(a),y+d*sin(a),z)))
            if j:
                k=(j-1)*n+i;l=(j-1)*n+(i+1)%n
                faces.append((k,l,l+n,k+n))
    faces.extend([tuple(reversed(range(n))),tuple(range(len(verts)-n,len(verts)))])
    return mesh(name,verts,faces,material,bone)
def rod(name,a,z,w,v,bone=None,m=skin):
    a=V(a);axis=V(z)-a
    return stack(name,[(-.035,0,0,w,w),(axis.length+.035,0,0,v,v)],m,bone or name,M.Translation(a)@axis.to_track_quat('Z','Y').to_matrix().to_4x4(),6)
def drip(pt,length,bone):
    stack('Goutte',[(length*t,0,0,w,w) for t,w in [(-1,.008),(-.96,.053),(-.9,.05),(-.78,.021),(-.21,.016),(0,.03)]],oil,bone,M.Translation(V(pt)),6)
bones=[]
def bone(name,a,z,parent=None):
    bones.append((name,a,z,parent))
    return name
bone('root',(0,0,0),(0,0,1))
bone('spine',(0,0,4.92),(-.15,0,7.99),'root')
stack('Buste',[(4.72,0,0,.49,.28),(5.16,0,0,.64,.34),(5.7,.02,0,.45,.26),(7.13,-.09,0,.74,.36),(7.82,-.15,0,.98,.39),(8.05,-.18,0,.33,.23)],skin,'spine')
a=(-.17,0,7.94);z=(-.69,-.12,9.08)
rod(bone('neck',a,z,'spine'),a,z,.226,.183)
bone('head',z,(-1,-.12,10.22),'neck')
pose=M.Translation(V((-.85,-.22,9.56)))@M.Rotation(radians(-19),4,'Y')@M.Rotation(radians(9),4,'X')
stack('Masque', [(-.87,0,-.055,.10,.13),(-.44,0,-.07,.407,.371),(.08,0,0,.592,.51),(.51,0,.022,.51,.437),(.77,0,.02,.275,.26),(.81,0,.02,.15,.14)],skin,'head',pose,10)
b.ops.mesh.primitive_torus_add(major_radius=.8,minor_radius=.025,major_segments=64,minor_segments=6)
o=b.context.object
for g in list(o.users_collection):g.objects.unlink(o)
char.objects.link(o)
o.name='Anneau unique'
o.data.transform(pose)
o.data.materials.append(ivory)
o.vertex_groups.new(name='head').add(list(range(len(o.data.vertices))),1,'REPLACE')
pieces.append(o)
drip(pose@V((-.04,-.17,-.78)),.79,'head')
for sign,side in [(-1,'R'),(1,'L')]:
    a=(sign*.35,0,4.98);k=(sign*.46,-.08,2.52);f=(sign*.53,.04,.16)
    rod(bone('thigh'+side,a,k,'root'),a,k,.298,.188)
    rod(bone('shin'+side,k,f,'thigh'+side),k,f,.201,.107)
    toe=(f[0],-.57,.085)
    bone('foot'+side,f,toe,'shin'+side)
    stack('Pied',[(0,f[0],-.24,.16,.49),(.13,f[0],-.24,.17,.48),(.27,f[0],0,.123,.19)],skin,'foot'+side)
a=(-.946,0,7.81);el=(-1.5,-.35,5.02);w=(-3.72,-.93,4.43)
left=(.657,0,7.81);le=(.89,.02,5.04);lw=(1.03,-.33,2.81)
for side,shoulder,elbow,wrist in [('R',a,el,w),('L',left,le,lw)]:
    rod(bone('arm'+side,shoulder,elbow,'spine'),shoulder,elbow,.187,.122)
    rod(bone('forearm'+side,elbow,wrist,'arm'+side),elbow,wrist,.153,.084)
    h='hand'+side
    palm=(-3.97,-1.23,4.335) if side=='R' else (1.025,-.36,2.47)
    bone(h,wrist,palm,'forearm'+side)
    if side=='R':
        stack('Paume',[(4.205,-3.96,-1.11,.42,.297),(4.34,-3.96,-1.11,.45,.31),(4.49,-3.8,-1.04,.27,.18)],skin,h)
    else:
        stack('Paume',[(2.38,1.04,-.36,.213,.107),(2.65,1.04,-.32,.217,.138),(2.85,1.03,-.33,.092,.099)],skin,h)
    for i in range(4):
        t=i-1.5
        if side=='R':
            base=(-3.96+t*.185,-1.21,4.35)
            mid=(-4.09+t*.208,-1.52,4.23)
            end=(mid[0]-.03,-1.53,3.68+.086*t*t)
        else:
            base=(1.04+t*.096,-.36,2.46)
            mid=(1.06+t*.14,-.46,2.12+.05*t*t)
            end=(1.02+t*.132,-.575,1.75+.084*t*t)
        finger=bone('digit'+side+str(i),base,mid,h)
        rod(finger,base,mid,.074,.061)
        rod('Pointe',mid,end,.061,.014,finger)
        if i==1:drip(end,.68 if side=='R' else .43,finger)
    thumb=(-3.65,-1.37,4.24) if side=='R' else (.755,-.51,2.31)
    rod('Pouce',wrist,thumb,.085,.033,h)
drip((-3.14,-.78,4.48),.72,'forearmR')
# Squelette rigide avec pivots articulés
b.ops.object.select_all(action='DESELECT')
for ob in pieces:ob.select_set(True)
b.context.view_layer.objects.active=pieces[0]
b.ops.object.join()
body=b.context.object;body.name='Veilleur'
arm=b.data.armatures.new('V01')
rig=b.data.objects.new('V01 · squelette',arm);char.objects.link(rig)
b.context.view_layer.objects.active=rig
b.ops.object.mode_set(mode='EDIT')
for name,a,z,parent in bones:
    bone=arm.edit_bones.new(name);bone.head=a;bone.tail=z
    if parent:bone.parent=arm.edit_bones[parent]
b.ops.object.mode_set(mode='OBJECT')
body.parent=rig
body.modifiers.new('Armature','ARMATURE').object=rig
rig.show_in_front=False
arm.display_type='STICK'
print('GABARIT',body.dimensions,len(arm.bones),sum(len(p.vertices)-2 for p in body.data.polygons))
rig.location.x=-1.85
def box(name,p,sz,material,r=0):
    b.ops.mesh.primitive_cube_add(size=1,location=p)
    o=b.context.object
    for g in list(o.users_collection):g.objects.unlink(o)
    env.objects.link(o);o.name=name;o.data.materials.append(material)
    o.dimensions=sz
    b.ops.object.transform_apply(location=False,rotation=False,scale=True)
    if r:
        m=o.modifiers.new('Bords','BEVEL');m.width=r;m.segments=2
box('Sol',(0,0,-.12),(24,64,.24),dark)
box('Plafond',(0,0,11.1),(24,64,.2),grey)
box('Fond',(0,31,5.5),(24,.32,11),dark)
box('Porte',(0,30.77,4.65),(5,.21,9.3),grey)
box('Vitre',(0,30.6,6),(3.8,.14,4),dark)
box('Sortie',(0,30.5,9.6),(3,.22,.35),red)
for d in (-1,1):
    for x in (6.6,9.7):
        box('Rail',(x*d,0,10.93),(.9,64,.12),dark)
        for y in range(-21,32,12):box('Tube',(x*d,y,10.85),(.5,6,.06),strip)
    box('Flanc',(11.86*d,0,5.5),(.25,64,11),grey)
    box('Rack',(10.1*d,0,9.5),(3.6,64,.2),dark)
    for y in range(-24,27,9):
        box('Cadre',(11.68*d,y,6),(.2,7.8,5.5),dark)
        box('Baie',(11.54*d,y,6),(.1,7.4,5),glass)
    for j in range(-2,6):
        y=-1.05+5.25*j
        for x in [6.68,10]:
            box('Coque',(x*d,y+.17,2.4),(3.26,.52,3.54),grey,.16)
            box('Dossier',(x*d,y,2.75),(3.12,.74,2.9),blue,.23)
            box('Liseré',(x*d,y-.012,3.55),(3.13,.747,.155),gold,.04)
            box('Assise',(x*d,y-1.42,1.35),(3.12,2.6,.59),blue,.14)
            box('Socle',(x*d,y-1,.55),(2.3,1.2,1.1),dark)
            box('Accoudoir',((x-1.51)*d,y-1.33,2.13),(.23,2.2,.3),grey,.07)
def light(name,pt,target,rgb,power,size):
    data=b.data.lights.new(name,'AREA');data.color=rgb;data.energy=power;data.shape='DISK';data.size=size
    o=b.data.objects.new(name,data);env.objects.link(o);o.location=pt
    o.rotation_euler=(V(target)-V(pt)).to_track_quat('-Z','Y').to_euler()
light('Rive',(-9,3,8),(-2,0,6),(.46,.64,1),940,3)
light('Liseré',(4,1,9),(-2,0,7),(.64,.74,1),615,2)
light('Face',(-4,-7,8),(-2,0,5),(.7,.82,1),85,4)
light('Signal',(0,24,9),(0,30,7),(1,.025,.012),1750,4)
light('Alerte',(6,16,8),(-6,13,6),(1,.03,.02),800,4)
for y in [-12,8,18]:
    light('Ambiance',(0,y,10.6),(0,y,0),(.46,.6,1),195,8)
s.world=b.data.worlds.new('Nuit');s.world.color=(.055,.065,.09)
s.render.engine='CYCLES'
s.cycles.samples=16
s.cycles.use_denoising=True
s.render.resolution_x=1440;s.render.resolution_y=1000;s.render.resolution_percentage=100
s.render.image_settings.file_format='PNG'
def view(name,pt,target,lens):
    data=b.data.cameras.new(name);data.lens=lens
    o=b.data.objects.new(name,data);env.objects.link(o);o.location=pt
    o.rotation_euler=(V(target)-V(pt)).to_track_quat('-Z','Y').to_euler()
    return o
wide=view('Allée',(-.4,-14,4.42),(-1.85,0,5.1),30)
close=view('Regard',(-3.85,-7,6.1),(-2.51,0,8.35),58)
s.camera=wide
s.render.filepath='//veilleur.png'
b.ops.object.select_all(action='DESELECT')
for screen in b.data.screens:
    for area in screen.areas:
        if area.type=='VIEW_3D':
            space=area.spaces.active
            space.region_3d.view_perspective='CAMERA'
            space.overlay.show_overlays=False
            space.shading.color_type='MATERIAL'
b.ops.wm.save_as_mainfile(filepath=str(out/'veilleur.blend'),compress=True)
prefs=b.context.preferences.addons['cycles'].preferences
prefs.compute_device_type='OPTIX'
prefs.refresh_devices()
if any(d.type=='OPTIX' for d in prefs.devices):
    for d in prefs.devices:d.use=d.type=='OPTIX'
    s.cycles.device='GPU'
    s.cycles.denoiser='OPTIX'
for name,camera in [('veilleur',wide),('regard',close)]:
    s.camera=camera;s.render.filepath=str(out/(name+'.png'))
    b.ops.render.render(write_still=True)
