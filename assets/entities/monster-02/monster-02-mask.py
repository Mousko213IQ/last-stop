"""Masque V3, dérivé de la scène fixe du pont. Géométrie liée à head."""
import bpy, sys
from pathlib import Path
from math import sin, cos, pi, radians
from mathutils import Vector as V, Matrix
s=bpy.context.scene
out=Path(__file__).parent/'v3'
assert bpy.app.background and Path(bpy.data.filepath).name=='monster-02-bridge.blend'
out.mkdir(exist_ok=True)
objs=bpy.data.objects
rig=objs['monster-02-rig']
coll=bpy.data.collections['monster-02']
head=objs['head']
C=head.matrix_local.translation.copy()
D=V((0,18,-7)).normalized()
X=Matrix.Rotation(radians(14),3,D)@V((1,0,0))
U=X.cross(D)
def pos(x,h,d):
    return C+x*X+h*U+d*D
def material(name,color,metal,rough):
    m=bpy.data.materials.new(name)
    m.diffuse_color=(*color,1)
    m.use_nodes=True
    p=m.node_tree.nodes['Principled BSDF']
    p.inputs['Base Color'].default_value=m.diffuse_color
    p.inputs['Metallic'].default_value=metal
    p.inputs['Roughness'].default_value=rough
    return m
bone=material('Acier patiné',(.235,.212,.168),.63,.43)
edge=material('Arêtes',(.41,.39,.33),.72,.34)
iron=material('Fonte',(.044,.045,.047),.57,.46)
void=material('Cavité',(.002,.0025,.004),.08,.84)
brass=material('Cuivre terni',(.27,.105,.038),.7,.4)
# Conserver le raccord du cou et creuser le bas du crâne.
for v in head.data.vertices:
    x,h,d=v.co.dot(X),v.co.dot(U),v.co.dot(D)
    v.co=X*x*(.91+.14*min(h,0))+U*(h*1.04)+D*(d*(.66 if d>0 else 1))
head.data.update()
def shell(name,rows,mat,flip=False,smooth=False):
    n=len(rows[0])
    faces=[]
    for i in range(len(rows)-1):
        for j in range(n):
            a=i*n+j
            b=i*n+(j+1)%n
            faces.append((a,b,b+n,a+n))
    faces.extend([tuple(reversed(range(n))),tuple(range(len(rows)*n-n,len(rows)*n))])
    data=bpy.data.meshes.new(name)
    data.from_pydata([pos(*v) for row in rows for v in row],[],[f[::-1] if flip else f for f in faces])
    data.materials.append(mat)
    if smooth:
        for poly in data.polygons: poly.use_smooth=True
    ob=bpy.data.objects.new(name,data)
    coll.objects.link(ob)
    ob.parent=head.parent
    ob.vertex_groups.new(name='head').add(list(range(len(data.vertices))),1,'REPLACE')
    ob.modifiers.new('Rig','ARMATURE').object=rig
    return ob
# Section d'une lame verticale, de haut en bas.
def blade(name,profile,mat,side=1):
    rows=[]
    for x,h,d,w,t in profile:
        h=max(h,h*.79) if h < 0 else h
        rows.append([(side*(x+a*w),h,d+b*t) for a,b in [(-1,-1),(1,-1),(1,.42),(.18,1),(-1,.52)]])
    shell(name,rows,mat,side>0)
blade('Gorge',[(0,.3,1,.96,.53),(0,-.8,1.56,1.37,.64),(0,-2.16,1.45,.99,.66),(0,-3.18,1.25,.48,.42),(0,-3.5,1.22,.13,.16)],void)
for side,tag in [(-1,'l'),(1,'r')]:
    objs.remove(objs['socket-'+tag],do_unlink=True)
    lens=objs['lens-'+tag]
    p=pos(side*1.2,0,0)
    for v in lens.data.vertices:
        q=v.co-p
        v.co=p+D*q.dot(D)+(q-D*q.dot(D))*.395
    lens.data.update()
    def ring(label,profile,mat,n=32):
        rows=[]
        for d,r,lip in profile:
            row=[]
            for j in range(n):
                a=j*2*pi/n
                row.append((1.2*side+r*cos(a),r*sin(a),d+lip*sin(a)))
            rows.append(row)
        shell(label+'-'+tag,rows,mat,True,True)
    ring('socket',[(.62,1.18,0),(1.83,1.16,.22),(2.52,1.04,.23),(2.86,.94,.18),(2.88,.82,.16),(2.21,.68,0),(2.20,.12,0)],void)
    ring('Cerclage',[(2.24,1.1,.22),(2.66,1.035,.18),(2.8,.99,.18),(2.81,.936,.18),(2.53,.92,.16),(2.37,1,.18)],iron)
    ring('Diaphragme',[(2.23,.47,0),(2.39,.46,0),(2.43,.396,0),(2.4,.375,0),(2.31,.375,0)],brass)
    blade('Tempe',[(.61,2.52,.46,.54,.42),(1.25,1.97,1.28,.97,.78),(1.55,1.34,1.86,.94,.82),(2.22,.68,1.68,.37,.69),(2.25,-.36,1.38,.22,.59),(2.04,-1.47,1.1,.025,.05)],iron,side)
    blade('Visière',[(.62,2.54,.67,.5,.32),(1.05,1.87,1.94,.97,.52),(1.18,1.32,2.58,1.08,.43),(.69,1.02,2.83,.56,.25),(.27,.72,2.93,.13,.08)],bone,side)
    blade('Pommette',[(2.27,.41,1.65,.23,.49),(2.18,-.46,2,.34,.62),(1.72,-1.03,2.15,.42,.49),(1.29,-1.93,1.91,.33,.41),(.84,-3.08,1.44,.15,.25),(.46,-3.81 if side<0 else -3.48,1.33,.012,.02)],bone,side)
    blade('Crochet',[(2.23,-.52,1.54,.21,.34),(1.94,-1.44,1.41,.2,.39),(1.48,-2.46,1.15,.018,.02)],iron,side)
    for i in range(4):
        x=.15+.29*i
        end=[-3.68,-3.27,-2.53,-2.72][i]+(.39 if side>0 and i in (0,3) else 0)
        blade('Grille',[(x,-.55-.13*i,1.95,.139,.24),(x,-1.18,2.34-.045*i,.118,.185),(x*.87,-1.85,2.29-.04*i,.091,.143),(x*.68,end,1.75+.1*i,.016,.034)],edge if i==1 else bone,side)
    blade('Fente',[(.11,2.33,1.28,.075,.18),(.17,1.37,2.67,.11,.34),(.13,.25,2.79,.084,.26),(.26,-.77,2.55,.14,.26),(.13,-1.51,2.56,.014,.026)],iron,side)
tris=sum(len(p.vertices)-2 for o in coll.objects if o.type=='MESH' for p in o.data.polygons)
print('Triangles',tris)
assert tris<20000
s.render.filepath='//monster-02-mask.mp4'
s.frame_set(1)
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=str(out/'monster-02-mask.blend'),compress=True)
