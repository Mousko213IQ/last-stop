"""Gabarit du pont, repère Blender centré sur le plancher B. Chantier 6."""
import bpy
from math import atan2, hypot, pi, radians
from mathutils import Matrix, Vector

def T(x,y,z):
    return Matrix.Translation((x,y,z))

def R(axis, deg):
    return Matrix.Rotation(radians(deg),4,axis)

def build(stage,cars):
    def paint(name,rgb,metal=.35):
        m=bpy.data.materials.new(name)
        m.use_nodes=True
        m.diffuse_color=(*rgb,1)
        p=m.node_tree.nodes.get('Principled BSDF')
        p.inputs['Base Color'].default_value=m.diffuse_color
        p.inputs['Metallic'].default_value=metal
        p.inputs['Roughness'].default_value=.48
        return m
    metal=paint('Galvanisé',(.37,.43,.48))
    dark=paint('Soufflet',(.022,.028,.04),0)
    rib=paint('Renfort',(.115,.155,.21))
    gold=paint('Ocre',(.91,.46,.055))
    stone=paint('Ballast',(.09,.105,.132),0)
    blue=bpy.data.objects['floor'].data.materials[0]
    def mesh(name,verts,faces,mat,coll=stage):
        data=bpy.data.meshes.new(name)
        data.from_pydata(verts,[],faces)
        data.materials.append(mat)
        obj=bpy.data.objects.new(name,data)
        coll.objects.link(obj)
        return obj
    cube=[(x,y,z) for z in (-.5,.5) for x,y in ((-.5,-.5),(.5,-.5),(.5,.5),(-.5,.5))]
    faces=[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]
    def box(name,sz,pose,mat,coll=stage):
        return mesh(name,[pose@Vector(tuple(a*b for a,b in zip(v,sz))) for v in cube],faces,mat,coll)

    for o in list(stage.objects):
        key=o.name.split('.')[0]
        if key in ('ground','rail','bogie','chassis','wheel'):
            bpy.data.objects.remove(o,do_unlink=True)
        elif key=='floor':
            o.dimensions.z=.5
            o.location.z=-.25
        elif key=='end' and ((o.parent==cars[0])==(o.location.x>0)):
            bpy.data.objects.remove(o,do_unlink=True)
    mid=82.16
    box('Tablier',(320,40,1.4),T(mid,0,-4.2),rib)
    box('Ballast',(320,14,.5),T(mid,0,-3.25),stone)
    for i in range(-39,40):
        box('Traverse',(1.2,11,.3),T(mid+4*i,0,-2.88),dark)
    for sign in (-1,1):
        box('Rail',(320,.5,.6),T(mid,3.6*sign,-2.5),metal)
        for h in (-2.2,.3):
            box('Lisse',(320,.32,.28),T(mid,19.5*sign,h),rib)
        for i in range(-15,16):
            box('Poteau',(.4,.4,4),T(mid+10*i,19.5*sign,-1.5),rib)

    for name,c,d in [('B',0,1),('A',164.32,-1)]:
        box('Châssis',(59,14,.42),T(c,0,-.71),dark)
        for sign in (-1,1):
            box('Bogie',(9,6.6,.85),T(c+sign*20,0,-1.37),rib)
            for dx in (-2.6,2.6):
                for side in (-1,1):
                    bpy.ops.mesh.primitive_cylinder_add(vertices=32,radius=.9,depth=.5,
                        location=(c+sign*20+dx,3.6*side,-1.3),rotation=(pi/2,0,0))
                    wheel=bpy.context.object
                    wheel.name='Roue'
                    for coll in list(wheel.users_collection):
                        coll.objects.unlink(wheel)
                    stage.objects.link(wheel)
                    wheel.data.materials.append(dark)
            box('Paroi',(1,8,11.1),T(c+d*31.5,sign*7,5.55),blue)
        box('Linteau',(1,6,2.6),T(c+d*31.5,0,9.8),blue)

        # Repère du passage de BridgeService (+X vers l'autre wagon, Y vertical).
        origin=T(c+d*32,0,0)@R('Z',0 if d==1 else 180)@R('X',90)
        group=bpy.data.collections.new('Passage'+name)
        stage.children.link(group)
        def part(label,size,pose,mat):
            box(label,size,origin@pose,mat,group)
        ramp=[(x,y,z) for z in (-3,3) for x,y in ((0,0),(0,-3),(9.5,-3))]
        mesh('Rampe'+name,[origin@Vector(v) for v in ramp],
             [(2,1,0),(3,4,5),(0,1,4,3),(1,2,5,4),(2,0,3,5)],rib,group)
        length=hypot(9.5,3)
        surf=T(4.75,-1.5,0)@Matrix.Rotation(-atan2(3,9.5),4,'Z')
        for s in (-1,1):
            long=s==-d
            part('Rive',(length,.1,.2),surf@T(0,-.02,s*2.89),metal)
            for i in range(4):
                part('Marquage',(length/4-.12,.025,.15),surf@T((i-1.5)*length/4,.01,s*2.66),gold)
            seam=T(.055,4.25,s*4.65)
            part('Renfort',(.13,8.5,1.65),seam,rib)
            part('Montant',(.16,8.5,.12),seam@T(.03,0,s*.76),metal)
            part('Bandeau',(.085,.5,5.52),T(.035,3.2,s*8.24),gold)
            flap=T(.12,3.2,s*5.48)@R('X',s*(-9 if long else 14))@R('Y',-s*(48 if long else 30))@T(0,0,-s*.71)
            part('Panneau plié',(.12,2.7,1.45),flap,metal)
            part('Peinture',(.04,.49,1.45),flap@T(.07,0,0),gold)
            part('Cassure',(.14,2.68,.1),flap@T(.02,0,-s*.72),metal)
            shard=T(.1,.2,s*4.25)@R('Y',-s*18)@R('Z',-35 if long else -46)
            part('Traverse arrachée',(2.2,.26,.52),shard@T(1.05,0,0),rib)
            part('Liseret',(2.2,.055,.12),shard@T(1.05,.13,-s*.16),metal)
            part('Charnière',(.38,.37,.62),T(.18,-.07,s*3.32),metal)
            for i in range(3):
                h=8.5-i*(1.35 if long else 2.45)
                fold=T(.18+i*.35,8.5-h/2,s*(3.46+i*.1))
                part('Soufflet',(.39,h,.35),fold,dark)
                part('Nervure',(.1,h,.48),fold@T(.14,0,0),rib)
                span=3.5 if i==0 else (2.35 if long else 1.28)/i
                part('Retour',(.4,.38,span),T(.18+i*.35,8.69,s*(3.5-span/2)),dark)
            torn=T(1.05,2.35 if long else 4.65,s*3.83)@R('X',-s*12)@R('Z',25 if long else 38)
            part('Tôle',(.15,2.8,.54),torn,metal)
            part('Arête',(.17,.09,.55),torn@T(0,-1.4,0),metal)
            cable=T(.93,8.62,s*4.25)
            part('Ancrage',(1.12,.4,.46),cable@T(-.49,.12,0),rib)
            for bend in (48,-36,-28):
                segment=1.1 if long else 1.65
                cable=cable@R('Z',bend)
                part('Câble',(.11,segment+.04,.11),cable@T(0,-segment/2,0),dark)
                cable=cable@T(0,-segment,0)
            part('Connecteur',(.19,.38,.19),cable,gold)
            cap=T(.04,9.16,s*2.3)@R('Y',s*6)@R('Z',13 if long else -8)
            part('Capot',(1.96,.17,4.5),cap@T(.94,0,0),rib)
            part('Bord capot',(.12,.22,4.5),cap@T(1.9,0,0),metal)
            end=surf@T(s*(length/2-.29),.024,0)
            part('Plaque',(.54,.04,5.6),end,dark)
            for j in range(-3,4):
                part('Strie',(.56,.025,.32),end@T(0,.025,j*.74)@R('Y',32),gold)
        for i in (-1,0,1):
            part('Joint',(.065,.03,5.1),surf@T(i*length/4,.009,0),rib)
        assert len(group.objects)==84
    bpy.ops.object.select_all(action='DESELECT')
