"""V4 — trois études de frappe, sans code de jeu. Source V4.6 intacte."""
from pathlib import Path
from math import sin,cos,pi,sqrt,radians
import bpy
from mathutils import Vector as V, Quaternion as Q, Matrix as M
src=Path(bpy.data.filepath)
assert src.stem=='monster-02-weight' and bpy.app.background
s=bpy.context.scene
O=bpy.data.objects
rig=O['monster-02-rig']
carrier=O['creature-placement']
pb=rig.pose.bones
X,Y,Z=[V(v) for v in [(1,0,0),(0,1,0),(0,0,1)]]
def ease(t,a,b):
    u=max(0,min(1,(t-a)/(b-a)))
    return u*u*(3-2*u)
def pulse(t,a,b,c):return ease(t,a,b)-ease(t,b,c)
def align(old,target):
    return (old@Y).rotation_difference(target.normalized())@old
def sample(frame,offset):
    s.frame_set(frame)
    world=M.Translation(offset)@rig.matrix_world
    return (carrier.location.copy()+offset,{b.name:b.matrix_basis.copy() for b in pb},
            {b.name:world@b.matrix for b in pb})
inside=sample(62,V())
outside=sample(222,17*X)
rig.animation_data_clear()
carrier.animation_data_clear()
s.timeline_markers.clear()
stage=bpy.data.collections['studio-reference-only']
s.frame_start,s.frame_end=1,270
for n in ('forearm-l','hand-l'):
    for c in list(pb[n].constraints):pb[n].constraints.remove(c)

pb['hand-l'].bone.inherit_scale='NONE'
pb['forearm-l'].lock_scale=(False,)*3
def camera(name,f,eye,look,lens):
    data=bpy.data.cameras.new(name)
    data.lens=lens
    ob=O.new(name,data)
    stage.objects.link(ob)
    ob.location=eye
    ob.rotation_euler=(V(look)-V(eye)).to_track_quat('-Z','Y').to_euler()
    s.timeline_markers.new(name,frame=f).camera=ob
    return ob
c1=camera('A · Vitre',1,(11.1,3.8,3.8),(8.3,-12,5.97),25)
camera('B · Sortie',91,(70,-69,20),(29,-6,13),34)
camera('C · Portée',181,(81,-132,38),(72,0,10),33)
camera('C · Impact',236,(139,-30,8),(126,-9,.5),29)
camera('C · Retour',249,(81,-132,38),(72,0,10),33)
def light(name,at,target,power,size,color):
    d=bpy.data.lights.new(name,'AREA')
    d.energy=power;d.size=size;d.color=color
    o=O.new(name,d);stage.objects.link(o);o.location=at
    o.rotation_euler=(V(target)-V(at)).to_track_quat('-Z','Y').to_euler()
light('Rive froide',(38,-31,31),(35,-10,8),13500,16,(.53,.76,1))
light('Reflet lointain',(103,-30,37),(100,-8,3),19500,26,(.58,.76,1))
light('Habitacle',(8,-6,10),(8,-12,5),115,4,(1,.72,.44))
# Repères d'étude temporaires et lumière d'alerte.
m=bpy.data.materials.new('Signal')
if not m.node_tree:m.use_nodes=True
p=m.node_tree.nodes['Principled BSDF']
p.inputs['Base Color'].default_value=(.42,.006,.003,1)
p.inputs['Emission Color'].default_value=(1,.018,.006,1)
p.inputs['Emission Strength'].default_value=3
targets=[V((8.5,-2.5,4)),V((46,-10.5,-3.47)),V((129,-10.5,-3.47))]
rings=[]
for i,tgt in enumerate(targets):
    lamp=bpy.data.lights.new('Alerte','POINT')
    lamp.color=(1,.018,.008);lamp.shadow_soft_size=1.5
    lightob=O.new('Alerte',lamp);stage.objects.link(lightob)
    lightob.location=tgt+V((0,-6,2) if i==0 else (0,0,3))
    if i:
        bpy.ops.mesh.primitive_torus_add(major_radius=2.3,minor_radius=.065,major_segments=48,minor_segments=6,location=tgt)
        circle=bpy.context.object
        circle.name='Repère '+str(i);circle.data.materials.append(m)
        for t,k in [(0,0),(1,1.5),(45,.93),(55,.9),(58,1.35),(63,0)]:
            circle.scale=(k,)*3;circle.keyframe_insert(data_path='scale',frame=i*90+t)
    for t,power in [(0,0),(1,70),(40,300),(52,600),(55,1650),(61,75),(73,0)]:
        lamp.energy=power*(.23 if not i else 1);lamp.keyframe_insert(data_path='energy',frame=i*90+t)
# Les anneaux restent attachés au même os que la partie extensible.
def sheath():
    verts=[];faces=[]
    b=pb['forearm-l'].bone
    axis=(b.tail_local-b.head_local).normalized()
    x=axis.orthogonal().normalized()
    z=axis.cross(x)
    for i in range(10):
        r=.87-.021*i
        for k,(fraction,scale) in enumerate(((0,.75),(.013,1.22),(.026,1.26),(.072,.78))):
            a=len(verts)
            center=b.head_local.lerp(b.tail_local,.037+i*.092+fraction)
            for j in range(10):
                u=2*pi*j/10
                verts.append(center+r*scale*(x*cos(u)+z*sin(u)))
                if k:
                    p=a+j; q=a+(j+1)%10
                    faces.append((p-10,q-10,q,p))
    data=bpy.data.meshes.new('Segments')
    data.from_pydata(verts,[],faces)
    data.materials.append(bpy.data.materials['Ardoise'])
    ob=O.new('Segments',data)
    bpy.data.collections['monster-02'].objects.link(ob)
    ob.parent=carrier
    ob.vertex_groups.new(name='forearm-l').add(list(range(len(verts))),1,'REPLACE')
    ob.modifiers.new('Rig','ARMATURE').object=rig
sheath()
# Les phares signalent la détection pendant l'anticipation.
eyes=bpy.data.materials['headlight'].node_tree.nodes['Principled BSDF']
for index in range(3):
    for t,color in [(0,(.94,.99,1,1)),(4,(1,.018,.006,1)),(55,(1,.018,.006,1)),(68,(.94,.99,1,1))]:
        for prop in ('Emission Color','Base Color'):
            eyes.inputs[prop].default_value=color
            eyes.inputs[prop].keyframe_insert(data_path='default_value',frame=90*index+t)
prev={}
for f in range(1,271):
    index,t=divmod(f-1,90)
    t+=1
    pos,basis,world=inside if not index else outside
    carrier.location=pos
    carrier.keyframe_insert(data_path='location',frame=f)
    for b in pb:b.matrix_basis=basis[b.name]
    bpy.context.view_layer.update()
    inv=rig.matrix_world.inverted()
    S=world['upper-arm-l'].translation
    E=world['forearm-l'].translation
    W=world['hand-l'].translation
    l1=(S-E).length;l2=(E-W).length
    alert=ease(t,1,29)-ease(t,62,90)
    lift=ease(t,8,31)-ease(t,78,90)
    aim=ease(t,28,44)-ease(t,73,84)
    strike=ease(t,44 if index!=2 else 40,55)-ease(t,59,76)
    force=pulse(t,52,57,71)
    rig['menace']=.54+.46*alert
    rig['ouverture']=4*aim+6*strike
    for k in ('menace','ouverture'):rig.keyframe_insert(data_path='["'+k+'"]',frame=f)
    if not index:
        wrist=W.lerp(V((3,-20,6.85)),lift).lerp(V((8.5,-17,5.55)),aim).lerp(V((8.5,-6.5,5.1)),strike)
        pole=E.lerp(S-Y*24+X*5,lift)
        palm=Q(X,radians(75))@Q(Z,-pi/2)
    else:
        ready=V((36,-16,16))
        wrist=W.lerp(V((30,-19,12)),lift).lerp(ready,aim)
        wrist=wrist.lerp(targets[index]+Z*3.956,strike)
        wrist.z+=(4 if index==1 else 8)*4*strike*(1-strike)
        pole=E.lerp(S+V((6,-20,9)),lift)
        palm=Q()
    # Triangle épaule-coude-poignet. Seul l'avant-bras se déploie à grande distance.
    delta=wrist-S
    d=delta.length;u=delta.normalized()
    if index==2 and d>l1+l2-6:
        extra=d-(l1+l2-6)
        l2+=extra*extra/(extra+3)
    assert abs(l1-l2)<d<l1+l2,(f,d,l1,l2)
    a=(l1*l1-l2*l2+d*d)/(2*d)
    v=pole-S
    elbow=S+a*u+(v-u*v.dot(u)).normalized()*sqrt(l1*l1-a*a)
    q1=align(world['upper-arm-l'].to_quaternion(),elbow-S)
    q2=align(world['forearm-l'].to_quaternion(),wrist-elbow)
    palm=palm@rig.matrix_world.to_quaternion()@pb['hand-l'].bone.matrix_local.to_quaternion()
    q3=world['hand-l'].to_quaternion().slerp(palm,lift)
    if index:
        chest=pb['body']
        m=chest.bone.matrix_local.to_quaternion()
        chest.rotation_quaternion=chest.rotation_quaternion@m.inverted()@Q(X,radians(-2.2*aim+3.6*strike+1.6*force))@m
        bpy.context.view_layer.update()
    for n,start,q,scale in [('upper-arm-l',S,q1,1),('forearm-l',elbow,q2,l2/(14*1.18)),('hand-l',wrist,q3,1)]:
        b=pb[n]
        b.matrix=inv@M.LocRotScale(start,q,V((1,scale,1))*1.18)
        bpy.context.view_layer.update()
    ctrl=pb['wrist-ik-l']
    ctrl.location=ctrl.bone.matrix_local.to_quaternion().inverted()@(inv@wrist-ctrl.bone.head_local)
    # Suivi de la zone visée par les deux phares.
    n=pb['neck-00']
    pivot=n.matrix.translation
    root=rig.matrix_world.to_quaternion().inverted()
    tilt=Q(root@Z,(.34*(ease(t,18,35)-ease(t,77,90)) if not index else .10*aim-.17*strike))@Q(root@X,(-.065*(ease(t,18,35)-ease(t,77,90)) if not index else -.04*aim+.06*force))
    n.matrix=M.Translation(pivot)@tilt.to_matrix().to_4x4()@M.Translation(-pivot)@n.matrix
    bpy.context.view_layer.update()
    hm=rig.matrix_world@pb['head'].matrix
    focus=targets[index]
    origin=hm.translation
    gaze=hm.to_quaternion().slerp(align(hm.to_quaternion(),focus-origin),alert)
    pb['head'].matrix=inv@M.LocRotScale(origin,gaze,V((1.18,)*3))
    for j in range(4):
        b=pb['tip-l'+str(j)]
        axis=b.bone.matrix_local.to_quaternion()
        b.rotation_quaternion=b.rotation_quaternion@axis.inverted()@Q(X,.33*aim-.32*strike+.07*force)@axis
    for b in pb:
        if b.name in prev and b.rotation_quaternion.dot(prev[b.name])<0:
            b.rotation_quaternion.negate()
        prev[b.name]=b.rotation_quaternion.copy()
        for path in ('location','rotation_quaternion','scale'):
            b.keyframe_insert(data_path=path,frame=f)
    if t==55:
        s.timeline_markers.new('Contact '+str(index+1),frame=f)
        print(f,'main',rig.matrix_world@pb['hand-l'].head,'cible poignet',wrist)
# Les deux poses de base changent hors champ à la coupe.
for o in (rig,carrier):
    act=o.animation_data.action
    for curve in act.layers[0].strips[0].channelbags[0].fcurves:
        for point in curve.keyframe_points:
            if point.co.x==90:point.interpolation='CONSTANT'
s.frame_set(1)
s.camera=c1
s.render.filepath='//monster-02-attacks.mp4'
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=str(src.with_name('monster-02-attacks.blend')),compress=True)
