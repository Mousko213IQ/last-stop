"""V4.7 — impulsion, regroupement en vol, puis amortissement sur les avant-bras."""
from pathlib import Path
import bpy
from math import sin,pi,exp,radians
from mathutils import Vector as V, Matrix as M, Quaternion as Q
src=Path(bpy.data.filepath)
assert bpy.app.background and src.stem=='monster-02-weight'
s=bpy.context.scene
O=bpy.data.objects
rig=O['monster-02-rig']
pb=rig.pose.bones
carrier=O['creature-placement']
cars=[O['coach-'+k+'-suspension'] for k in ('b','a')]
gap=164.32
def ease(t,a,b):
    u=max(0,min(1,(t-a)/(b-a)))
    return u*u*(3-2*u)
def pulse(t,a,b,c):return ease(t,a,b)-ease(t,b,c)
def damp(t):
    return 0 if t<=0 else exp(-t/10)*sin(t*pi/10)*(1-ease(t,30,44))
def turn(n,axis,degrees):
    b=pb[n]
    m=b.bone.matrix_local.to_quaternion()
    q=m.inverted()@Q(V(axis),radians(degrees))@m
    b.rotation_quaternion=b.rotation_quaternion@q
    b.keyframe_insert(data_path='rotation_quaternion',frame=f)
def move(n,delta):
    b=pb[n]
    b.location+=b.bone.matrix_local.to_quaternion().inverted()@(carrier.matrix_world.to_3x3().inverted()@V(delta))
    b.keyframe_insert(data_path='location',frame=f)
# Les parois sont en coordonnées pont. Le bas de la rampe reste posé sur le ballast.
s.frame_set(1)
stage=bpy.data.collections['studio-reference-only']
for o in stage.objects:
    if o.name.startswith(('Paroi','Linteau')):
        o.parent=cars[int(o.data.vertices[0].co.x>80)]
        o.matrix_parent_inverse=o.parent.matrix_world.inverted()
ramps=[]
for i,label in enumerate('BA'):
    car=cars[i]
    edge=(1-2*i)*32
    bottom=i*gap+edge+(1-2*i)*9.5
    for o in bpy.data.collections['Passage'+label].objects:
        if o.name.split('.')[0] not in ('Rampe'+label,'Rive','Marquage','Traverse','Strie','Joint'):
            o.parent=car
            o.matrix_parent_inverse=car.matrix_world.inverted()
            continue
        o.shape_key_add(name='Base')
        # Interpolation affine de la translation de chaque rive, avec roulis au seuil.
        for axis in range(3):
            for lateral in (False,True):
                key=o.shape_key_add(name='Raccord',from_mix=False)
                key.slider_min=-2; key.slider_max=2
                for p in key.data:
                    w=(bottom-p.co.x)/((1-2*i)*9.5)
                    p.co[axis]+=w*(p.co.y if lateral else 1)
                driver=key.driver_add('value').driver
                var=driver.variables.new()
                var.name='offset';var.type='SINGLE_PROP'
                var.targets[0].id=car
                var.targets[0].data_path='["seuil%d%d"]'%(axis,lateral)
                driver.expression='offset'
    ramps.append(V((edge,0,0)))
# L'enveloppe des caisses est amortie séparément des roues et des bogies.
def suspension(i,x,z,roll,pitch):
    car=cars[i]
    car.location=(i*gap+x,0,z)
    car.rotation_euler=(roll,pitch,0)
    for path in ('location','rotation_euler'): car.keyframe_insert(data_path=path,frame=f)
    mat=car.rotation_euler.to_matrix()
    for lateral,delta in enumerate((mat@ramps[i]-ramps[i]+V((x,0,z)),mat@V((0,1,0))-V((0,1,0)))):
        for j in range(3):
            k='seuil%d%d'%(j,lateral)
            car[k]=delta[j]
            car.keyframe_insert(data_path='["'+k+'"]',frame=f)
    return M.Translation(car.location)@mat.to_4x4()@M.Translation((-i*gap,0,0))
for f in range(201,337):
    s.frame_set(f)
    carrier.rotation_euler=(0,0,pi/2)
    bpy.context.view_layer.update()
    load=pulse(f,204,222,230)
    push=damp(f-227)
    hit=damp(f-274)
    tail=damp(f-282)
    b=suspension(0,-.65*push,-.18*load-.74*push,.009*push,.015*push+.003*load)
    a=suspension(1,.86*hit-.13*tail,-.86*hit-.24*tail,-.016*hit+.006*tail,-.014*hit+.006*tail)
    # Couplage uniquement sur appui. Le centre suit sa parabole libre durant le vol.
    if f<232 or f>=274:
        mat=b if f<232 else a
        carrier.location=mat@carrier.location
        carrier.rotation_euler=(mat.to_quaternion()@carrier.rotation_euler.to_quaternion()).to_euler("XYZ",carrier.rotation_euler)
    for path in ('rotation_euler','location'):
        carrier.keyframe_insert(data_path=path,frame=f)
    # Rétraction des pattes au sommet, déploiement décalé à la descente.
    for sign,tag in ((-1,'l'),(1,'r')):
        t=f-sign*1.3
        fold=pulse(t,235,251,268)
        reach=pulse(t,254,265,272)
        move('wrist-ik-'+tag,(-10*fold+2*reach,sign*(2*fold+1.6*reach),-4.1*fold-1.6*reach))
        move('foot-ik-'+tag,(10.6*fold,sign*2.7*fold,3.8*fold))
        move('elbow-guide-'+tag,(3*reach,sign*5*fold,9*fold))
        move('knee-guide-'+tag,(6*fold,sign*3*fold,6*fold))
        for j in range(4):
            turn('tip-'+tag+str(j),(1,0,0),24*fold-6*reach)
    lean=pulse(f,208,222,232)
    dip=pulse(f,273,278,289)-.24*pulse(f,285,292,303)
    turn('body',(1,0,0),3*lean+3.4*dip)
    turn('body',(0,1,0),-3.1*pulse(f,234,248,263)+2.2*dip)
    for i in range(8):
        t=f-i*.48
        turn('neck-%02d'%i,(1,0,0),.8*pulse(t,221,231,245)-1.0*pulse(t,243,256,269)+.78*pulse(t,272,278,288))
    turn('head',(1,0,0),-5*lean+6*pulse(f,232,244,258)-7*pulse(f,259,271,282)+4*dip)
    turn('head',(0,1,0),4*pulse(f,232,248,268)-3.5*dip)
# Ne pas interpoler la rotation d'arrivée depuis le début de la scène.
s.frame_set(1)
s.render.filepath='//monster-02-leap.mp4'
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=str(src.with_name('monster-02-leap.blend')),compress=True)
