"""Essai indépendant à la vitre. L'attaque ne modifie pas le cycle du pont."""
from pathlib import Path
import bpy,sys
from math import radians
from mathutils import Vector as V, Matrix
src=Path(bpy.data.filepath)
assert src.name=='monster-02-smile.blend' and bpy.app.background
s=bpy.context.scene
curved='--curve' in sys.argv
simple='--jaw' in sys.argv or curved
stem='jaw-curve' if curved else ('jaw' if simple else 'scare')
s.frame_set(92)
cam=s.camera
s.timeline_markers.clear()
s.camera=cam
cam.animation_data_clear()
s.frame_start,s.frame_end=67,115
rig=bpy.data.objects['monster-02-rig']
carrier=bpy.data.objects['creature-placement']
pb=rig.pose.bones
head=bpy.data.objects['head']
mouth=bpy.data.objects['Rictus']
D=V((0,18,-7)).normalized()
U=(Matrix.Rotation(radians(14),3,D)@V((1,0,0))).cross(D)
def ease(x):
    x=max(0,min(1,x))
    return x*x*(3-2*x)
if not simple:
    head.shape_key_add(name='Base')
keys=[]
for ob in (() if simple else (head,mouth)):
    key=ob.shape_key_add(name='Mâchoire',from_mix=False)
    for pt in key.data:
        p=ob.matrix_local@pt.co-head.matrix_local.translation
        h=p.dot(U)
        weight=ease((-h-.97)/1.21)
        pt.co+=weight*(-2.45*U+.62*D)
    keys.append(key)
if simple:
    # La rangée basse glisse sur la sphère comme une mâchoire sur pivot.
    # Les 49 × 9 points du fond de bouche relient les deux arcs.
    from math import atan2
    axis=D.cross(U).normalized()
    center=head.matrix_local.translation
    basis=mouth.data.shape_keys.key_blocks[0]
    assert len(basis.data)==49*9+25*25
    weights=[i//49/8 for i in range(49*9)]
    for i in range(25):
        p=basis.data[441+i*25+12].co-center
        t=atan2(p.dot(axis),p.dot(D))/1.14
        mid=-1.05+.77*t*t-.53*(1-t*t)**.74
        weights.extend([int(p.normalized().dot(U)*2.5<mid)]*25)
    assert sum(weights[441:])==12*25
    for step in range(1,13):
        key=mouth.shape_key_add(name='Pivot %02d'%step,from_mix=False)
        for j,weight in enumerate(weights):
            rot=Matrix.Rotation(radians(-10*step/12*weight),3,axis)
            key.data[j].co=center+rot@(basis.data[j].co-center)
        keys.append(key)
if curved:
    # Une seule courbe en degrés, avec des tangentes en degrés par image.
    knots=[(93,0.,0.),(100,.65,.24),(104,7.9,1.42),(108,10.,0.)]
    path='["ouverture"]'
    rig['ouverture']=0.
    rig.id_properties_ui('ouverture').update(min=0.,max=10.,description='Angle de la mâchoire en degrés')
    for frame,angle,slope in knots:
        rig['ouverture']=angle
        rig.keyframe_insert(data_path=path,frame=frame,group='Expression')
    anim=rig.animation_data
    channel=anim.action.layers[0].strips[0].channelbag(anim.action_slot)
    curve=channel.fcurves.find(path)
    for i,(frame,angle,slope) in enumerate(knots):
        point=curve.keyframe_points[i]
        point.interpolation='BEZIER'
        point.handle_left_type=point.handle_right_type='FREE'
        left=(frame-knots[i-1][0])/3 if i else 1
        right=(knots[i+1][0]-frame)/3 if i+1<len(knots) else 1
        point.handle_left=(frame-left,angle-left*slope)
        point.handle_right=(frame+right,angle+right*slope)
    curve.update()
    for j,key in enumerate(keys,1):
        driver=key.driver_add('value').driver
        var=driver.variables.new()
        var.name='angle'
        var.type='SINGLE_PROP'
        var.targets[0].id=rig
        var.targets[0].data_path=path
        driver.expression=f'max(0,1-abs(angle*1.2-{j}))'
# Garder la pose d'inspection, pivoter la chaîne à la base de la partie descendante.
pose={b.name:b.matrix_basis.copy() for b in pb}
neck=pb['neck-04']
start=neck.matrix.copy()
carrier_pos=carrier.location.copy()
cam_pos=cam.location.copy()
cam_rot=cam.rotation_euler.to_quaternion()
for f in range(92,116):
    s.frame_set(f)
    carrier.location=carrier_pos
    carrier.keyframe_insert(data_path='location',frame=f)
    for b in pb:
        b.matrix_basis=pose[b.name]
    rig['menace']=1.
    rig.keyframe_insert(data_path='["menace"]',frame=f)
    bpy.context.view_layer.update()
    wind=ease((f-92)/9)
    strike=ease((f-101)/7)
    recover=ease((f-108)/7)
    angle=0 if simple else -.032*wind+.224*strike-.018*recover
    axis=rig.matrix_world.to_quaternion().inverted()@V((1,0,0))
    neck.matrix=Matrix.Translation(start.translation)@Matrix.Rotation(angle,4,axis)@Matrix.Translation(-start.translation)@start
    for b in pb:
        b.keyframe_insert(data_path='rotation_quaternion',frame=f)
        b.keyframe_insert(data_path='location',frame=f)
    if curved:
        continue
    for j,key in enumerate(keys):
        if simple:
            extent=12*ease((f-93)/14)
            key.value=max(0,1-abs(extent-(j+1)))
        else:
            key.value=.48*wind+.52*strike-.06*recover
        key.keyframe_insert(data_path='value',frame=f)
    if simple:
        continue
    bpy.context.view_layer.update()
    target=rig.matrix_world@pb['head'].head
    cam.location=cam_pos+V((.15,-3.15,.49))*(strike-.09*recover)
    cam.rotation_euler=cam_rot.slerp((target+V((0,0,-1.41))-cam.location).to_track_quat('-Z','Y'),strike).to_euler()
    cam.data.lens=26+1.5*strike-1.2*recover
    cam.data.keyframe_insert(data_path='lens',frame=f)
    cam.keyframe_insert(data_path='location',frame=f)
    cam.keyframe_insert(data_path='rotation_euler',frame=f)
for f,label in [(67,'Observation'),(92,'Détection'),(101,'Ouverture'),(108,'Bouche ouverte' if simple else 'Sursaut')]:
    s.timeline_markers.new(label,frame=f)
s.frame_set(67)
s.render.filepath='//monster-02-'+stem+'.mp4'
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=str(src.with_name('monster-02-'+stem+'.blend')),compress=True)
if '--preview' in sys.argv:
    s.cycles.samples=6
    s.render.resolution_percentage=35
    s.render.image_settings.media_type='IMAGE'
    s.render.image_settings.file_format='PNG'
    for f in (101,108):
        s.frame_set(f)
        s.render.filepath='//%s-%d.png'%(stem,f)
        bpy.ops.render.render(write_still=True)
