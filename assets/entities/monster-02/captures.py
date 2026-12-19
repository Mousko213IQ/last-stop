"""V4.8 — captures et lancers, sans code de jeu. Source V4.6 intacte."""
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
s.frame_start,s.frame_end=1,510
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

# Mannequin articulé aux proportions d'un avatar bloc.
def paint(name,rgb,glow=0):
    m=bpy.data.materials.new(name)
    if not m.node_tree:m.use_nodes=True
    p=m.node_tree.nodes['Principled BSDF']
    m.diffuse_color=(*rgb,1)
    p.inputs['Base Color'].default_value=m.diffuse_color
    p.inputs['Emission Color'].default_value=m.diffuse_color
    p.inputs['Emission Strength'].default_value=glow
    return m
yellow=paint('Parka safran',(.96,.305,.018),.21)
navy=paint('Toile',(.032,.068,.126),.13)
boots=paint('Caoutchouc',(.014,.019,.027))
stripe=paint('Bandes réfléchissantes',(.98,.85,.39),.48)
skin=paint('Mannequin',(.87,.64,.4),.15)
cord=paint('Fil de la créature',(.18,.024,.016),.48)
fil=paint('Fil noir',(.004,.006,.009))
fil.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value=.24
demo=bpy.data.collections.new('Étude · joueur et fil')
s.collection.children.link(demo)
def node(name,parent=None,loc=(0,0,0)):
    o=O.new(name,None);demo.objects.link(o);o.parent=parent;o.location=loc
    o.rotation_mode='QUATERNION'
    return o
def block(name,parent,loc,size,m,bevel=.06):
    bpy.ops.mesh.primitive_cube_add(size=1)
    o=bpy.context.object
    for c in list(o.users_collection):c.objects.unlink(o)
    demo.objects.link(o)
    o.name=name;o.parent=parent;o.location=loc
    for v in o.data.vertices:
        v.co=V([v.co[i]*size[i] for i in range(3)])
    o.data.materials.append(m)
    mod=o.modifiers.new('Bords','BEVEL');mod.width=bevel;mod.segments=2
    return o
player=node('Joueur')
block('Veste',player,(0,0,0),(1.72,.92,1.9),yellow)
block('Ceinture',player,(0,0,-.64),(1.76,.97,.18),stripe)
block('Fermeture',player,(0,-.466,.1),(.09,.035,1.62),navy,.01)
head=node('Tête joueur',player,(0,0,.98))
block('Visage',head,(0,0,.57),(1.27,1.10,1.13),skin,.19)
block('Bonnet',head,(0,0,1.04),(1.39,1.18,.4),navy,.14)
arms=[];legs=[]
for side in (-1,1):
    block('Oeil',head,(side*.24,-.553,.56),(.09,.046,.16),boots,.023)
    arm=node('Épaule',player,(side*1.22,0,.8))
    leg=node('Hanche',player,(side*.445,0,-.91))
    arms.append(arm);legs.append(leg)
    block('Manche',arm,(0,0,-.65),(.68,.84,1.57),yellow)
    block('Poignet',arm,(0,0,-1.23),(.71,.86,.14),stripe)
    block('Gant',arm,(0,0,-1.65),(.67,.79,.51),boots)
    block('Pantalon',leg,(0,0,-.83),(.83,.88,1.77),navy)
    block('Botte',leg,(0,-.06,-1.72),(.85,1,.49),boots)
def cable(name,radius,m,count):
    d=bpy.data.curves.new(name,'CURVE')
    d.dimensions='3D';d.bevel_depth=radius;d.bevel_resolution=2
    d.materials.append(m)
    o=O.new(name,d);demo.objects.link(o)
    sp=d.splines.new('POLY');sp.points.add(count-1)
    return sp.points
line=cable('Fil tendu',.15,fil,38)
tracer=cable('Nervure',.048,fil,38)
loops=cable('Boucles',.11,fil,61)
def write(points,coords):
    for p,v in zip(points,coords):
        p.co=(*v,1)
        p.keyframe_insert(data_path='co',frame=f)
def light(name,at,target,power,size,color):
    d=bpy.data.lights.new(name,'AREA');d.energy=power;d.size=size;d.color=color
    o=O.new(name,d);stage.objects.link(o);o.location=at
    o.rotation_euler=(V(target)-V(at)).to_track_quat('-Z','Y').to_euler()
light('Rive froide',(35,-38,30),(25,-10,8),18000,20,(.58,.78,1))
light('Reflet lointain',(103,-30,37),(100,-8,3),19500,26,(.58,.76,1))
light('Habitacle',(8,-3,9),(8,-12,5),255,5,(1,.69,.43))
light('Contrejour',(62,5,21),(74,-10,4),10500,14,(1,.81,.6))
cams=[
 camera('01 · Vitre',1,(13,3,4.2),(8.5,-8,4.9),23),
 camera('02 · Extraction',65,(23,-37,8),(9,-12,7),32),
 camera('03 · Lancer',91,(30,-75,18),(27,-10,13),34),
 camera('04 · Retombée',128,(96,-30,7),(82,-10,2),32),
 camera('05 · Prise',171,(60,-48,14),(38,-11,6),34),
 camera('06 · Projection',248,(58,-73,17),(46,-10,12),35),
 camera('07 · Chute',298,(96,-30,7),(82,-10,2),32),
 camera('08 · Départ du fil',341,(80,-125,40),(74,-8,11),32),
 camera('09 · Entrave',390,(117,-24,5),(126,-10,1),30),
 camera('10 · Traction',407,(81,-120,32),(78,-9,10),36),
 camera('11 · Revers',428,(62,-52,11),(45,-10,11),31),
 camera('12 · Réception',468,(96,-30,7),(82,-10,2),32)]
eyes=bpy.data.materials['headlight'].node_tree.nodes['Principled BSDF']
for index in range(3):
    for t,color in [(0,(.94,.99,1,1)),(4,(1,.018,.006,1)),(98,(1,.018,.006,1)),(117,(.94,.99,1,1))]:
        for prop in ('Emission Color','Base Color'):
            eyes.inputs[prop].default_value=color
            eyes.inputs[prop].keyframe_insert(data_path='default_value',frame=170*index+t)
def keyrot(o,q):
    o.rotation_quaternion=q
    o.keyframe_insert(data_path='rotation_quaternion',frame=f)
def shoot(cam,eye,target):
    cam.location=eye
    cam.rotation_euler=(target-V(eye)).to_track_quat('-Z','Y').to_euler()
    for path in ('location','rotation_euler'):cam.keyframe_insert(data_path=path,frame=f)
landing=V((82.16,-11,-2.89))
revive=node('Réanimation · repère de maquette',None,landing+Z*2.7)
revive.rotation_quaternion=V((10,-13,7.85)).to_track_quat('Z','Y')
white=paint('Secours',(1,.95,.8),2.5)
block('Fond du repère',revive,(0,0,0),(1.24,1.24,.14),cord,.07)
for size in ((.84,.24,.05),(.24,.84,.05)):
    block('Soin',revive,(0,0,.09),size,white,.02)
for sp in (line,tracer,loops):
    for pt in sp:
        pt.co=(0,0,-30,1)
        pt.keyframe_insert(data_path='co',frame=340)
prev={}
for f in range(1,511):
    index,t=divmod(f-1,170);t+=1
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
    alert=ease(t,1,29)-ease(t,106,144)
    lift=ease(t,8,31)-ease(t,139,166)
    aim=ease(t,28,44)-ease(t,129,150)
    strike=ease(t,44,55)-ease(t,63,86)
    force=pulse(t,91,105,124)
    rig['menace']=.54+.46*alert
    rig['ouverture']=4*aim+6*strike
    for k in ('menace','ouverture'):rig.keyframe_insert(data_path='["'+k+'"]',frame=f)
    pull=ease(t,62,85)
    throw=min(1,max(0,(t-91)/14))**2.05
    back=ease(t,105,133)
    grip=ease(t,53,61)-ease(t,101,107)
    start=V(((8.5,-4,2.89),(46,-10.5,-.61),(126,-10.5,-.61))[index])
    if not index:
        pole=E.lerp(S-Y*24+X*5,lift)
        ready=V((8.5,-17,5.55))
        wrist=W.lerp(V((3,-20,6.85)),lift).lerp(ready,aim)
        if 44<=t<=105:
            wrist=ready.lerp(V((8.5,-6.9,5.72)),ease(t,44,55))
            wrist.z+=0.31*ease(t,58,66)
            wrist.y-=17.1*ease(t,63,84)
            wrist.z+=4.36*ease(t,76,88)
            wrist.x-=2.2*ease(t,80,91)
        prep=V((6.3,-24,10.39))
        release=V((28,-19,17))
        orient=lift-ease(t,79,91)+ease(t,111,132)-ease(t,139,166)
        palm=Q(X,radians(90)*orient)@Q(Z,-pi/2)
        phase=ease(t,79,91)
        offset=V((0,2.9*cos(phase*pi/2),-2.83*(1-ease(t,55,65))-3.23*sin(phase*pi/2)))
    else:
        ready=V((36,-16,16))
        pole=E.lerp(S+V((6,-20,9)),lift)
        wrist=W.lerp(V((30,-19,12)),lift).lerp(ready,aim)
        prep=V((37,-14,10))
        release=V((48,-11,15))
        if index==1:
            wrist=wrist.lerp(start+Z*3.23,ease(t,44,55)).lerp(prep,pull)
        else:
            wrist=wrist.lerp(V((46,-11,7)),ease(t,38,53)).lerp(prep,ease(t,61,89))
        offset=-Z*3.23
        palm=Q()
    if 91<=t<=105:
        wrist=prep.lerp(release,throw)
        wrist.z-=1.1*sin(pi*throw)
    if 105<t<133:
        wrist=release.lerp(ready,back)+V((0,-10 if not index else -2,5))*sin(pi*back)+V((2.6,0,2.3))*pulse(t,105,108,119)
    if not index and 105<t<118:
        wrist+=V((0,0,3.8))*pulse(t,105,107,118)
    if t>=133 and index:
        wrist=W.lerp(V((30,-19,12)),lift).lerp(ready,aim)
    delta=wrist-S
    d=delta.length;u=delta.normalized()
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
        chest.rotation_quaternion=chest.rotation_quaternion@m.inverted()@Q(X,radians(-2.2*aim+3.6*strike+2.6*force))@m
        bpy.context.view_layer.update()
    for n,origin,q in [('upper-arm-l',S,q1),('forearm-l',elbow,q2),('hand-l',wrist,q3)]:
        b=pb[n]
        b.matrix=inv@M.LocRotScale(origin,q,V((1,1,1))*1.18)
        bpy.context.view_layer.update()
    ctrl=pb['wrist-ik-l']
    ctrl.location=ctrl.bone.matrix_local.to_quaternion().inverted()@(inv@wrist-ctrl.bone.head_local)
    # La trajectoire du joueur suit la main ou le fil puis devient balistique.
    playerpos=start.copy()
    if t>=55:
        playerpos=wrist+offset
        if index==2:
            reel=ease(t,63,89)
            playerpos=start.lerp(playerpos,reel)+Z*(7*sin(pi*reel))
    airborne=max(0,min(1,(t-105)/33))
    if t>=105:
        playerpos=(release-3.23*Z).lerp(landing,airborne)+Z*(43*airborne*(1-airborne))
        playerpos.z+=.23*pulse(t,138,140,144)+.044*pulse(t,145,157,170)
    revive.scale=(ease(t,142,148)-ease(t,166,170),)*3
    revive.keyframe_insert(data_path='scale',frame=f)
    player.location=playerpos
    player.keyframe_insert(data_path='location',frame=f)
    lean=ease(t,105,138)
    spin=.24*pulse(t,106,126,137)
    keyrot(player,Q(Z,.27*sin(pi*airborne))@Q(X,-lean*pi/2-spin))
    keyrot(head,Q(X,.1*grip+.08*pulse(t,138,143,155)+.035*pulse(t,145,157,170)))
    for i,side in enumerate((-1,1)):
        wave=pulse(t,104,121,139)
        keyrot(arms[i],Q(Y,-side*(.04+.04*alert+.91*wave+.38*ease(t,135,148)))@Q(X,.12*alert+.62*wave*side))
        keyrot(legs[i],Q(Y,-side*(.09*lean+.32*wave))@Q(X,.38*wave*side+(-1.12*(ease(t,56,65)-ease(t,78,92)) if not index else .16*grip*side*ease(t,65,75))))
    # Fil issu du poignet, deux tours autour de l'avatar, puis rétraction.
    if index==2:
        deploy=ease(t,38,55)-ease(t,98,105)
        wrap=ease(t,54,62)-ease(t,91,99)
        root=wrist-Z*.9
        ring=[]
        for j in range(61):
            angle=4.5*pi*j/60*wrap
            ring.append(playerpos+player.rotation_quaternion@V((-1.71*cos(angle),.86*sin(angle),-.68+1.36*j/60*wrap)))
        end=root.lerp(ring[0],deploy)
        pts=[]
        for j in range(38):
            u=j/37
            pts.append(root.lerp(end,u)+Z*(sin(pi*u)*(3.2-4*wrap)*deploy)+Y*(sin(4*pi*u+.25*t)*sin(pi*u)*deploy*(1-wrap)))
        write(line,pts)
        write(tracer,[p+V((0,-.127,.075)) for p in pts])
        write(loops,[root.lerp(p,deploy) for p in ring])
    n=pb['neck-00']
    pivot=n.matrix.translation
    root=rig.matrix_world.to_quaternion().inverted()
    clear=ease(t,18,35)-ease(t,144,164)
    tilt=Q(root@Z,(.31*clear if not index else .10*aim-.17*strike))@Q(root@X,(-.065*clear-.39*pulse(t,71,91,155) if not index else -.04*aim+.06*force))
    n.matrix=M.Translation(pivot)@tilt.to_matrix().to_4x4()@M.Translation(-pivot)@n.matrix
    bpy.context.view_layer.update()
    hm=rig.matrix_world@pb['head'].matrix
    direction=(playerpos-hm.translation).normalized()
    gaze=hm.to_quaternion().slerp(align(hm.to_quaternion(),direction),alert)
    if not index:
        gaze=hm.to_quaternion().slerp(align(hm.to_quaternion(),direction),alert*(1-.76*pulse(t,73,93,116)))
    pb['head'].matrix=inv@M.LocRotScale(hm.translation,gaze,V((1.18,)*3))
    bpy.context.view_layer.update()
    # Ouvrir les doigts avant le contact, refermer deux paires autour du mannequin.
    clamp=(ease(t,39,50) if index!=2 else ease(t,68,81))-ease(t,110,128)
    across=ease(t,79,91) if not index else 1
    for j in range(4):
        b=pb['tip-l'+str(j)]
        axis=b.bone.matrix_local.to_quaternion()
        curl=(1 if j<2 else -1)*.43*grip*(ease(t,82,92) if index==2 else 1)
        b.rotation_quaternion=b.rotation_quaternion@axis.inverted()@Q(X,.2*aim+curl)@axis
    bpy.context.view_layer.update()
    for seg in ('digit','tip'):
        bpy.context.view_layer.update()
        for j in range(4):
            sign=1 if j<2 else -1
            zsign=1 if j%2==0 else -1
            squeeze=grip*(ease(t,57,65) if not index else 1)
            bone=pb[seg+'-l'+str(j)]
            origin=(rig.matrix_world@bone.head)
            old=(rig.matrix_world@bone.matrix).to_quaternion()
            if seg=='digit':
                front=V((sign*1.94,1.24,zsign*.57))
                down=V((zsign*1.23,sign*1.45,-1.52))
            else:
                front=V((sign*(.09-.16*squeeze),2.1,0))
                down=V((0,sign*(.34-.77*squeeze),-2.05))
            direction=down
            if not index:
                end=V((sign*1.24,zsign*1.45,-1.52)) if seg=='digit' else V((0,zsign*(.34-.77*squeeze),-2.05))
                direction=Q(X,-across*pi/2)@front.lerp(Q(X,pi/2)@end,across)
                adjust=pulse(t,80,85,91)
                direction.x+=sign*adjust*(.98 if seg=="digit" else .45)
                direction.y+=zsign*(.7*adjust+1.6*pulse(t,101,106,111))
            q=old.slerp(align(old,direction),clamp)
            bone.matrix=inv@M.LocRotScale(origin,q,V((1,1,1))*1.18)
    for b in pb:
        if b.name in prev and b.rotation_quaternion.dot(prev[b.name])<0:b.rotation_quaternion.negate()
        prev[b.name]=b.rotation_quaternion.copy()
        for path in ('location','rotation_quaternion'):b.keyframe_insert(data_path=path,frame=f)
    if t in (55,105,138):
        s.timeline_markers.new({55:'Capture',105:'Lâcher',138:'À terre'}[t],frame=f)
    if index==0 and 65<=t<=90:
        shoot(cams[1],V((21,-41,10)),V((9,-13,6)).lerp(playerpos,.65))
    if 91<=t<105 and index==0:
        shoot(cams[2],V((17,-60,18)).lerp(release-3.23*Z+V((9,-36,6)),throw),playerpos)
    if 105<=t<128:
        cam=cams[(2,5,10)[index]]
        shoot(cam,playerpos+V((9,-36,6)),playerpos)
    if t>=128:
        cam=cams[(3,6,11)[index]]
        shoot(cam,playerpos+V((10,-13,10)),playerpos+Z*.55)
    if index==1 and 78<=t<105:
        shoot(cams[5],playerpos+V((9,-36,6)),playerpos)
    if index==2 and 88<=t<105:
        shoot(cams[10],playerpos+V((9,-36,6)),playerpos)
    if index==2 and 50<=t<=66:
        shoot(cams[8],playerpos+V((-8,-14,5)),playerpos)
    if index==2 and 67<=t<=87:
        shoot(cams[9],playerpos+V((5,-42,10)),playerpos)
for o in (rig,carrier,player):
    act=o.animation_data.action
    for curve in act.layers[0].strips[0].channelbags[0].fcurves:
        for point in curve.keyframe_points:
            if point.co.x in (170,340):point.interpolation='CONSTANT'
s.frame_set(1)
s.camera=cams[0]
s.render.filepath='//monster-02-captures-black.mp4'
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=str(src.with_name('monster-02-captures-black.blend')),compress=True)
