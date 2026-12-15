"""LAST STOP — squelette V2. Exécuter avec Blender en arrière-plan sur la V2 statique."""
import math
from pathlib import Path
import bpy
from mathutils import Vector as V, Matrix, Quaternion

out = Path(__file__).resolve().parent / 'v2'
assert bpy.app.background and Path(bpy.data.filepath).resolve() == out / 'monster-02.blend'
sc = bpy.context.scene
coll = bpy.data.collections['monster-02']
parts = {o.name:o for o in coll.objects}
layer = bpy.context.view_layer
zero = V((0,0,0))
def center(name):
    return parts[name].matrix_world.translation.copy()

def ring(name,k,n):
    o = parts[name]
    return sum((o.matrix_world @ o.data.vertices[i].co for i in range(k*n,(k+1)*n)),zero.copy())/n

arm = bpy.data.armatures.new('monster-02-skeleton')
rig = bpy.data.objects.new('monster-02-rig',arm)
coll.objects.link(rig)
bpy.ops.object.select_all(action='DESELECT')
rig.select_set(True)
layer.objects.active = rig
rig.show_in_front = True
arm.display_type='OCTAHEDRAL'
groups = {k:arm.collections.new(k) for k in ('controls','neck','fingers','deform','helpers')}
bpy.ops.object.mode_set(mode='EDIT')
def bone(name,a,b,parent=None,group='deform'):
    ob=arm.edit_bones.new(name)
    ob.head=a
    ob.tail=b
    if parent:
        ob.parent=arm.edit_bones[parent]
        ob.use_connect=(ob.parent.tail-a).length<.0001 and group not in ('controls','helpers')
    ob.use_deform=group not in ('controls','helpers')
    groups[group].assign(ob)
    return name

base=ring('spine',0,12)
pelvis=ring('spine',10,12)
eye=center('head')
root=bone('root',V((0,0,0)),V((0,0,4)),None,'controls')
body=bone('body',base,pelvis,root)
neck=[ring('neck',k,14) for k in range(0,33,4)]
parent=body
for i in range(8):
    parent=bone('neck-%02d'%i,neck[i],neck[i+1],parent,'neck')
bone('head',eye,eye+V((0,2.7,-1.05)),parent,'neck')
chains=[]
rotations=[]
weights={}
def bind(part,bn):
    assert part in parts and part not in weights,part
    weights[part]=bn

for n in parts:
    if n=='spine' or n.startswith(('vertebra','clavicle','pelvis','hip','shoulder')):
        bind(n,body)
    if n.startswith(('head','socket','lens')):
        bind(n,'head')

def pole(name,a,b,c):
    direction=(c-a).normalized()
    off=(b-a)-direction*(b-a).dot(direction)
    p=b+off.normalized()*5
    return bone(name,p,p+V((0,0,1.4)),root,'controls')

for s in ('l','r'):
    t='-'+s
    sh,el,w=[center(n+t) for n in ('shoulder','elbow','wrist')]
    hip,knee,heel=[center(n+t) for n in ('hip','knee','heel')]
    foot=center('pad'+t)-V((0,0,.41))
    upper=bone('upper-arm'+t,sh,el,body)
    fore=bone('forearm'+t,el,w,upper)
    hand=bone('hand'+t,w,w+V((0,0,-1.3)),fore)
    ctrl=bone('wrist-ik'+t,w,w+V((0,0,-1.3)),root,'controls')
    chains.append((fore,ctrl,pole('elbow-guide'+t,sh,el,w),sh,el,w))
    rotations.append((hand,ctrl))
    for name,bn in [('upper-arm',upper),('forearm',fore),('elbow',fore),('wrist',hand)]:
        bind(name+t,bn)

    thigh=bone('thigh'+t,hip,knee,body)
    shin=bone('shin'+t,knee,heel,thigh)
    ankle=bone('ankle'+t,heel,foot,shin)
    ctrl=bone('foot-ik'+t,foot,foot+(foot-heel).normalized()*2,root,'controls')
    target=bone('heel-target'+t,heel,heel+V((0,0,1)),ctrl,'helpers')
    chains.append((shin,target,pole('knee-guide'+t,hip,knee,heel),hip,knee,heel))
    rotations.append((ankle,ctrl))
    for name,bn in [('thigh',thigh),('shin',shin),('knee',shin),('heel',ankle),('pad',ankle),('ankle',ankle)]:
        bind(name+t,bn)
    for j in range(4):
        suffix=t+str(j)
        bind('toe'+suffix,ankle)
        p=ring('finger'+suffix,0,8)
        mid=center('knuckle'+suffix)
        end=ring('talon'+suffix,2,8)
        digit=bone('digit'+suffix,p,mid,hand,'fingers')
        tip=bone('tip'+suffix,mid,end,digit,'fingers')
        bind('knuckle'+suffix,tip)
        bind('talon'+suffix,tip)

bpy.ops.object.mode_set(mode='POSE')
pb=rig.pose.bones
for b in pb:
    b.rotation_mode='QUATERNION'
    b.lock_scale=(True,)*3
    if b.name!='body' and b.bone.use_deform:
        b.lock_location=(True,)*3
    if b.name.startswith(('wrist-','foot-','root','body','head')):
        b.color.palette='THEME04'
    elif b.name.endswith('-l'):
        b.color.palette='THEME03'
    elif b.name.endswith('-r'):
        b.color.palette='THEME02'
    elif b.name.startswith(('digit','tip')):
        b.color.palette='THEME09'

def error_angle(p,q,d):
    p=p-d*d.dot(p)
    q=q-d*d.dot(q)
    return math.atan2(d.dot(p.cross(q)),p.dot(q))

# Caler le coude ou le genou exactement sur la pose de la V2, sans étirement.
for end,target,guide,a,b,c in chains:
    ik=pb[end].constraints.new('IK')
    ik.target=rig
    ik.subtarget=target
    ik.pole_target=rig
    ik.pole_subtarget=guide
    ik.chain_count=2
    ik.use_stretch=False
    layer.update()
    diff=error_angle(pb[end].head-a,b-a,(c-a).normalized())
    for _ in range(24):
        ik.pole_angle=math.remainder(ik.pole_angle+diff,2*math.pi)
        layer.update()
        diff=error_angle(pb[end].head-a,b-a,(c-a).normalized())
        if (pb[end].head-b).length<.00002:
            break
    print(end,'rest error',(pb[end].head-b).length)
    assert (pb[end].head-b).length<.001
for driven,ctrl in rotations:
    con=pb[driven].constraints.new('COPY_ROTATION')
    con.target=rig
    con.subtarget=ctrl
    con.owner_space=con.target_space='POSE'
bpy.ops.object.mode_set(mode='OBJECT')
groups['helpers'].is_visible=False
layer.update()

def influence(o,index,bn,w=1):
    if w<1e-6:
        return
    g=o.vertex_groups.get(bn) or o.vertex_groups.new(name=bn)
    g.add(index,w,'REPLACE')
def neck_weight(o,ids,t):
    # Anneaux interpolés autour de chaque articulation, attaches des câbles incluses.
    u=max(0,min(7,t/4-.5))
    k=int(u)
    influence(o,ids,'neck-%02d'%k,1-(u-k))
    influence(o,ids,'neck-%02d'%(k+1),u-k)

for name,o in parts.items():
    if name in weights:
        influence(o,list(range(len(o.data.vertices))),weights[name])
    elif name.startswith('finger'):
        suffix=name[-3:]
        influence(o,list(range(16)),'digit'+suffix)
        influence(o,list(range(16,24)),'digit'+suffix,.5)
        influence(o,list(range(16,24)),'tip'+suffix,.5)
        influence(o,list(range(24,32)),'tip'+suffix)
    elif name=='neck':
        for i in range(33):
            neck_weight(o,list(range(14*i,14*i+14)),i)
    elif name.startswith('neck-cable'):
        a,b=[(3,20),(9,26),(20,30)][int(name[-1])]
        for i in range(15):
            neck_weight(o,list(range(6*i,6*i+6)),a+(b-a)*i/14)
    else:
        raise ValueError(name)
    mod=o.modifiers.new('monster-02','ARMATURE')
    mod.object=rig
    for v in o.data.vertices:
        assert abs(sum(g.weight for g in v.groups)-1)<1e-5
        assert all(arm.bones[o.vertex_groups[g.group].name].use_deform for g in v.groups)

layer.update()
def coords():
    dg=bpy.context.evaluated_depsgraph_get()
    return {n:[o.matrix_world@v.co for v in o.evaluated_get(dg).data.vertices] for n,o in parts.items()}

rest=coords()
err=max((rest[n][v.index]-o.matrix_world@v.co).length for n,o in parts.items() for v in o.data.vertices)
print('rest max',err,'bones',len(pb),'vertices',sum(map(len,rest.values())))
assert err<.001

# Repères de manipulation non rendus, enregistrés comme formes personnalisées.
def widget(name,style):
    if style=='box':
        pts=[(x,y,z) for x in (-1,1) for y in (-1,1) for z in (-1,1)]
        edges=[(i,i^j) for i in range(8) for j in (1,2,4) if (i^j)>i]
    else:
        pts=[]; edges=[]
        for axis in range(3 if style=='globe' else 1):
            start=len(pts)
            for i in range(32):
                t=i*math.pi/16
                p=[math.cos(t),math.sin(t),0]
                pts.append(p[axis:]+p[:axis])
                edges.append((start+i,start+(i+1)%32))
    data=bpy.data.meshes.new(name)
    data.from_pydata(pts,edges,[])
    return bpy.data.objects.new(name,data)

shapes={k:widget('shape-'+k,k) for k in ('box','circle','globe')}
for b in pb:
    kind=b.name.split('-')[0]
    spec={'wrist':('box',1.22),'foot':('box',1.1),'head':('globe',2.93),
          'elbow':('globe',.85),'knee':('globe',.85),'root':('circle',20),
          'body':('globe',2.15)}.get(kind)
    if not spec or (kind in ('elbow','knee') and 'guide' not in b.name):
        continue
    shape,size=spec
    b.custom_shape=shapes[shape]
    b.use_custom_shape_bone_size=False
    b.custom_shape_scale_xyz=(size,)*3
    if kind=='root':
        b.custom_shape_rotation_euler=(math.pi/2,0,0)

def reset():
    for b in pb:
        b.matrix_basis=Matrix.Identity(4)
    layer.update()

def shift(name,delta):
    b=pb[name]
    b.location=b.bone.matrix_local.to_3x3().inverted() @ V(delta)
    layer.update()

def check_ik():
    for end,target,guide,a,b,c in chains:
        distance=(pb[end].tail-pb[target].head).length
        assert distance<.001,(end,distance)
    for s in ('l','r'):
        assert (pb['ankle-'+s].tail-pb['foot-ik-'+s].head).length<.001

def moved(before,after,n):
    return max((a-b).length for a,b in zip(before[n],after[n]))

# Épreuves statiques, toutes annulées avant l'enregistrement.
check_ik()
shift('root',(3,5,7))
assert max((p-q-V((3,5,7))).length for n,vs in coords().items() for p,q in zip(vs,rest[n]))<.001
reset()
shift('body',(0,-.8,-1.7))
check_ik()
crouch=coords()
for s in ('l','r'):
    for part in ('pad','wrist'):
        assert moved(rest,crouch,part+'-'+s)<.001
assert moved(rest,crouch,'spine')>1.7
reset()
for s,x in [('l',-1),('r',1)]:
    shift('foot-ik-'+s,(x,0,1.3))
    check_ik()
    assert moved(rest,coords(),'pad-'+s)>1.5
    reset()
    shift('wrist-ik-'+s,(-x*2,-2,4))
    check_ik()
    assert moved(rest,coords(),'wrist-'+s)>4
    reset()
    for i in range(4):
        suffix=s+str(i)
        pb['tip-'+suffix].rotation_quaternion=Quaternion((1,0,0),.48)
        layer.update()
        test=coords()
        assert moved(rest,test,'talon-'+suffix)>.2
        assert moved(rest,test,'talon-'+s+str((i+1)%4))<.001
        reset()
pb['head'].rotation_quaternion=Quaternion((0,1,0),.4)
layer.update()
test=coords()
assert moved(rest,test,'lens-l')>.4 and moved(rest,test,'neck')<.001
reset()
for i in range(8):
    pb['neck-%02d'%i].rotation_quaternion=Quaternion((1,0,0),.075)
layer.update()
test=coords()
assert moved(rest,test,'head')>1
for n in parts:
    if n.startswith('neck-cable'):
        assert moved(rest,test,n)>.1
reset()
print('Static controls OK')
sc['rig-note']='V2 • root / body / wrist-ik / foot-ik / head / neck / digit / tip'
sc.render.filepath='//monster-02-rig.png'
bpy.ops.object.mode_set(mode='POSE')
bpy.ops.pose.select_all(action='DESELECT')
arm.bones.active=arm.bones['body']
for screen in bpy.data.screens:
    for area in screen.areas:
        if area.type=='VIEW_3D':
            space=area.spaces.active
            space.overlay.show_overlays=True
            space.overlay.show_floor=False
            space.overlay.show_axis_x=False
            space.overlay.show_axis_y=False
            space.overlay.show_cursor=False
            space.overlay.show_extras=False
            space.overlay.show_relationship_lines=False
            space.overlay.show_bones=True
            space.region_3d.view_perspective='PERSP'
            space.region_3d.view_location=(0,-3,10)
            space.region_3d.view_distance=62
            space.region_3d.view_rotation=sc.camera.rotation_euler.to_quaternion()
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=str(out/'monster-02-rig.blend'),compress=True)

# Essai de prise sur le flanc. La pose ne modifie pas le fichier enregistré.
shift('wrist-ik-l',(6,2.1,10))
shift('body',(0,-.7,-.9))
for i in range(4):
    pb['tip-l'+str(i)].rotation_quaternion=Quaternion((1,0,0),.38)
head_axes=pb['head'].bone.matrix_local.to_3x3()
pb['head'].rotation_quaternion=(head_axes.inverted() @ Matrix.Rotation(2.31,3,'Z') @
                                Matrix.Rotation(.25,3,'X') @ head_axes).to_quaternion()
layer.update()
check_ik()
from mathutils.bvhtree import BVHTree
def tree(ob):
    dg=bpy.context.evaluated_depsgraph_get()
    data=ob.evaluated_get(dg).data
    return BVHTree.FromPolygons([ob.matrix_world@v.co for v in data.vertices],
                                [p.vertices[:] for p in data.polygons])
stage={o.name:tree(o) for o in bpy.data.collections['studio-reference-only'].objects if o.type=='MESH'}
posed={n:tree(o) for n,o in parts.items()}
contacts={(n,k) for n,t in posed.items() for k,g in stage.items() if t.overlap(g)}
print('contacts',contacts)
assert not (contacts-{('pad-l','roof'),('pad-r','roof')})
print('isolated',[n for n,t in posed.items() if not any(t.overlap(g) for k,g in posed.items() if k!=n)])
sc.camera=bpy.data.objects['portrait']
sc.render.filepath=str(out/'monster-02-rig-pose.png')
bpy.ops.render.render(write_still=True)
