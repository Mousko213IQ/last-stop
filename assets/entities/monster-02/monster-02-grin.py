"""LAST STOP — variante 01. Générer depuis le pont V2, sans écraser la source."""
import bpy, math, sys
from pathlib import Path
from math import sin, cos, pi, sqrt
from mathutils import Vector as V, Matrix, Quaternion
out=Path(__file__).resolve().parent/'v4'
assert bpy.app.background and Path(bpy.data.filepath).name=='monster-02-bridge.blend'
out.mkdir(exist_ok=True)
s=bpy.context.scene
objects=bpy.data.objects
rig=objects['monster-02-rig']
coll=bpy.data.collections['monster-02']
carrier=objects['creature-placement']
def mat(name,rgb,rough,emit=0):
    m=bpy.data.materials.new(name)
    m.diffuse_color=(*rgb,1)
    if not m.node_tree: m.use_nodes=True
    p=m.node_tree.nodes['Principled BSDF']
    p.inputs['Base Color'].default_value=m.diffuse_color
    p.inputs['Roughness'].default_value=rough
    p.inputs['Emission Color'].default_value=m.diffuse_color
    p.inputs['Emission Strength'].default_value=emit
    return m
ink=mat('Vide',(.0006,.0007,.001),.98)
teeth=mat('Ivoire',(.99,.93,.8),.4,2.4)
tar=mat('Goudron',(.004,.006,.009),.19)
ridge=mat('Ardoise',(.037,.055,.083),.42)
skin=bpy.data.materials['basalt']
def make(name,verts,faces,m,weights):
    data=bpy.data.meshes.new(name)
    data.from_pydata(verts,[],faces)
    data.materials.append(m)
    ob=bpy.data.objects.new(name,data)
    coll.objects.link(ob)
    ob.parent=carrier
    if isinstance(weights,str): weights={weights:1}
    for b,w in weights.items():
        ob.vertex_groups.new(name=b).add(list(range(len(verts))),w,'REPLACE')
    ob.modifiers.new('Rig','ARMATURE').object=rig
    return ob
def tube(name,points,radii,m,b,n=8):
    verts=[]; faces=[]; u=None
    for i,p in enumerate(points):
        a=(points[min(i+1,len(points)-1)]-points[max(0,i-1)]).normalized()
        if u is None: u=a.orthogonal()
        u=(u-a*u.dot(a)).normalized()
        v=a.cross(u)
        for j in range(n):
            angle=2*pi*j/n
            verts.append(p+radii[i]*(u*cos(angle)+v*sin(angle)))
            if i:
                k=(i-1)*n+j; l=(i-1)*n+(j+1)%n
                faces.append((k,l,l+n,k+n))
    faces.extend([tuple(reversed(range(n))),tuple(range(len(verts)-n,len(verts)))])
    return make(name,verts,faces,m,b)
C=objects['head'].matrix_local.translation.copy()
D=V((0,18,-7)).normalized()
X=Matrix.Rotation(math.radians(14),3,D)@V((1,0,0))
U=X.cross(D)
# Deux arcs sur la sphère, puis deux rangées de dents en relief.
def lip(t,v,offset):
    h=-1.05+.77*t*t-v*(1.06*(1-t*t)**.74)
    a=t*1.14
    r=sqrt(2.5**2-h*h)
    return C+(U*h+r*(X*sin(a)+D*cos(a)))*(1+offset/2.5)
def patch(name,fn,n,k,m):
    points=[fn(i/n,j/k) for j in range(k+1) for i in range(n+1)]
    faces=[]
    for j in range(k):
        for i in range(n):
            a=j*(n+1)+i
            faces.append((a,a+1,a+n+2,a+n+1))
    return make(name,points,faces,m,'head')
patch('Rictus',lambda x,y:lip((2*x-1)*.999,y,.038),48,8,ink)
for row,count in enumerate((13,12)):
    for i in range(count):
        c=(2*i+1-count)*.955/count
        def tooth(x,y):
            t=c+(2*x-1)*(.89/count)*(1-.94*y**1.65)
            v=.038+y*(.39+.056*cos(i*2.7+row))
            return lip(t,1-v if row else v,.079+.029*sin(pi*x)+.011*y)
        patch('Dent',lambda x,y:tooth(1-x if row else x,y),4,4,teeth)
# Les épines reprennent exactement la pondération du cou au centre de chaque anneau.
neck=objects['neck']
def ring(i):
    return sum((neck.matrix_local@v.co for v in neck.data.vertices[i*14:i*14+14]),V())/14
for i in range(2,27,2):
    p=ring(i)
    tangent=(ring(i+1)-ring(i-1)).normalized()
    normal=tangent.cross(V((1,0,0))).normalized()
    w={neck.vertex_groups[g.group].name:g.weight for g in neck.data.vertices[14*i].groups}
    r=1.2-.4*i/32
    h=.5+.85*sin(pi*i/28)
    tube('Crête',[p+normal*(r-.29),p+normal*r,p+normal*(r+h*.57)-tangent*.21,p+normal*(r+h)-tangent*.48],[.46,.39,.2,.018],ridge,w,6)
base=V((0,-7,18.5))
for i in range(5):
    p=base+V((0,i*1.53,0))
    r=1-i*.083
    for sign in (-1,1):
        tube('Côte',[p+V((sign*x,y,z))*r for x,y,z in [(0,0,.7),(2.03,-.2,.7),(3.1,-.55,.14),(2.82,-.7,-1.23),(1.72,-.99,-2.14),(.14,-1.07,-2.65)]],[v*r for v in (.58,.68,.59,.56,.47,.33)],ridge if i%2==0 else skin,'body')
tube('Sternum',[base+V((0,-1,-2.48)),base+V((0,1,-2.37)),base+V((0,5.6,-1.69))],[.43,.5,.31],skin,'body')
for side in ('l','r'):
    for part,t,h in [('upper-arm',.43,1.3),('upper-arm',.52,.62),('upper-arm',.83,1.76),('forearm',.24,.95)]:
        key=part+'-'+side
        b=rig.data.bones[key]
        a=b.head_local.lerp(b.tail_local,t)
        down=V((0,0,-1))
        a+=down*(.68 if part=='upper-arm' else .42)
        tube('Suintement',[a+down*h*v for v in (0,.23,.64,.84,.93,1)],[.25,.13,.06,.12,.099,.015],tar,key,7)
    for i in range(4):
        for prefix in ('talon','finger'):
            ob=objects[prefix+'-'+side+str(i)]
            ob.data.materials[0]=tar if prefix=='finger' else ridge
# Lisibilité dans la nuit, sans changer l'axe des phares.
s.world.node_tree.nodes['Background'].inputs[1].default_value=.24
for ob in s.objects:
    if ob.type=='LIGHT': ob.data.energy*=.36
def light(name,location,target,rgb,power,size):
    data=bpy.data.lights.new(name,'AREA')
    data.energy=power; data.size=size; data.color=rgb
    o=bpy.data.objects.new(name,data)
    bpy.data.collections['studio-reference-only'].objects.link(o)
    o.location=location
    o.rotation_euler=(V(target)-o.location).to_track_quat('-Z','Y').to_euler()
for x in (0,164.32):
    light('Liseré',(x-16,9,38),(x,0,17),(.35,.62,1),28000,16)
    light('Reflet',(x+44,-19,29),(x+12,0,17),(1,.83,.68),8300,14)
    light('Intérieur',(x+20,0,9),(x+29,0,0),(1,.64,.33),580,6)
s.frame_set(222)
import runpy
runpy.run_path(str(out.parent/'grin-tar.py'))['orient']()
s.frame_set(1)
s.render.filepath='//monster-02-grin.mp4'
bpy.context.preferences.filepaths.save_version=0
print('Triangles',sum(len(p.vertices)-2 for o in coll.objects if o.type=='MESH' for p in o.data.polygons))
bpy.ops.wm.save_as_mainfile(filepath=str(out/'monster-02-grin.blend'),compress=True)
