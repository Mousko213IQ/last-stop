"""Blender background export of local V4.9 geometry for the Studio client.
Run against v4/contre-regard.blend with --python export-studio.py -- output.txt.
Coordinates in thousandths of a stud. Triangle indices start at one.
"""
import bpy, math, sys, struct
from mathutils import Vector as V, Matrix
from pathlib import Path
assert bpy.app.background and Path(bpy.data.filepath).name=='contre-regard.blend'
objects=bpy.data.objects
C=objects['head'].matrix_local.translation.copy()
D=V((0,18,-7)).normalized()
X=Matrix.Rotation(math.radians(14),3,D)@V((1,0,0))
U=X.cross(D)
def head(p):
    p=p-C
    return V((-X.dot(p),U.dot(p),-D.dot(p)))
def body(p):
    return V((-p.x,p.z-18.5,p.y+5))
out=[]
def emit(name,names,transform,material=None,keys=()):
    verts=[]; tris=[]
    for n in names:
        o=objects[n]; m=o.data; m.calc_loop_triangles()
        ids={}
        for f in m.loop_triangles:
            if material is not None and f.material_index!=material: continue
            for i in f.vertices:
                if i not in ids:
                    ids[i]=len(verts)+1
                    verts.append([transform(o.matrix_local@v.co) for v in ([m.shape_keys.key_blocks[k].data[i] for k in keys] if keys else [m.vertices[i]])])
                tris.append(ids[i])
    data=bytearray(struct.pack('<HHB',len(verts),len(tris)//3,len(verts[0])))
    for row in verts:
        for v in row: data.extend(struct.pack('<hhh',*(round(x*1000) for x in v)))
    data.extend(struct.pack('<%dH'%len(tris),*tris))
    print(name,len(verts),len(tris)//3)
    out.append(name+'='+data.hex())
emit('skull',['head','socket-l','socket-r'],head)
emit('eyes',['lens-l','lens-r'],head)
for i,n in enumerate(['void','ivory']):
    emit(n,['Rictus'],head,i,('V4','Pivot 08'))
emit('ribs',[o.name for o in objects if o.name.startswith(('Côte','Sternum','spine','vertebra-')) and o.vertex_groups],body)
for n,a,b in [('upper-arm','shoulder','elbow'),('forearm','elbow','wrist')]:
    def center(k):
        obj=objects[k+'-l']
        return sum((obj.matrix_local@v.co for v in obj.data.vertices),V())/len(obj.data.vertices)
    p=center(a); axis=center(b)-p
    rot=axis.rotation_difference(V((1,0,0)))
    emit(n.replace('-',''),[n+'-l'],lambda v:rot@(v-p-axis/2))
def digit(v):
    v-=center('wrist')
    return V((-v.z,v.x,-v.y))
emit('claws',[o.name for o in objects if o.name.startswith(('knuckle-l','talon-l','finger-l'))],digit)
Path(sys.argv[-1]).write_text('\n'.join(out),encoding='ascii')
