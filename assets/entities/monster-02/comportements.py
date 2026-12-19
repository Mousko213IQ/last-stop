"""Deux études de comportement sans cible. Lancer en mode arrière-plan."""
from pathlib import Path
import math, sys
import bpy
from mathutils import Matrix as M, Quaternion as Q, Vector as V

src=Path(bpy.data.filepath)
bridge=src.stem=='monster-02-captures-black'
assert bridge or src.stem=='monster-02-weight'
name='balayage-interrompu' if bridge else 'inspection-oblique'
s=bpy.context.scene
s.frame_set(185 if bridge else 51)
cam=s.camera
s.timeline_markers.clear()
s.camera=cam
for obj in s.objects:
    if obj.animation_data and obj.animation_data.action:
        obj.animation_data.action=None
if bridge:
    demo=bpy.data.collections['Étude · joueur et fil']
    demo.hide_render=demo.hide_viewport=True
    lamp=bpy.data.materials['headlight'].node_tree
    lamp.animation_data_clear()
    for channel in ('Emission Color','Base Color'):
        lamp.nodes['Principled BSDF'].inputs[channel].default_value=(.94,.99,1.,1.)
    cam.location=(101,-48,14)
    cam.rotation_euler=(V((54,0,11))-cam.location).to_track_quat('-Z','Y').to_euler()
    cam.data.lens=32
rig=bpy.data.objects['monster-02-rig']
rig['ouverture']=0.
rig['menace']=.05
neck,head=[rig.pose.bones[k] for k in ('neck-04','head')]
world=rig.matrix_world.copy()
inv=world.inverted()
base=world@neck.matrix
pivot=M.Translation(base.translation)
orig=(world@head.matrix).to_quaternion()
X,Y,Z=V((1,0,0)),V((0,1,0)),V((0,0,1))
def ease(a,b,f):
    v=max(0,min(1,(f-a)/(b-a)))
    return v*v*(3-2*v)
def lamp_object():
    data=bpy.data.lights.new('Regard','SPOT')
    data.spot_size=math.radians(20 if bridge else 28)
    data.spot_blend=.28
    data.energy=250000 if bridge else 3900
    data.color=(.73,.9,1.)
    obj=bpy.data.objects.new('Regard',data)
    s.collection.objects.link(obj)
    return obj
light=lamp_object()
if bridge:
    # Cône de lecture. La tache lumineuse au sol correspond à son ouverture.
    bpy.ops.mesh.primitive_cone_add(vertices=64,radius1=math.tan(math.radians(10)),radius2=.018,depth=1,location=(0,0,0))
    cone=bpy.context.object
    cone.name='Volume indicatif du regard'
    for v in cone.data.vertices:v.co.z-=.5
    cone.visible_shadow=False
    mat=bpy.data.materials.new('Brume de la lampe')
    mat.use_nodes=True
    nt=mat.node_tree
    mix=nt.nodes.new('ShaderNodeMixShader')
    mix.inputs[0].default_value=.056
    transparent=nt.nodes.new('ShaderNodeBsdfTransparent')
    glow=nt.nodes.new('ShaderNodeEmission')
    glow.inputs[0].default_value=(.58,.85,1.,1.)
    for j,node in enumerate((transparent,glow),1):nt.links.new(node.outputs[0],mix.inputs[j])
    nt.links.new(mix.outputs[0],nt.nodes['Material Output'].inputs[0])
    cone.data.materials.append(mat)
def key(o,*paths):
    for p in paths:o.keyframe_insert(p,frame=f)
marks=[(1,'Approche'),(58,'Freinage'),(74,'Arrêt'),(102,'Redressement'),(117,'Reprise'),(168,'Sortie')] if bridge else [(1,'Balayage'),(50,'Inclinaison'),(74,'Décalage'),(115,'Observation'),(149,'Retrait')]
for f,label in marks:s.timeline_markers.new(label,frame=f)
for f in range(1,181):
    def e(a,b):return ease(a,b,f)
    if bridge:
        # Arrêt indépendant du joueur. La tête se redresse avant la reprise.
        tilt=e(57,78)-e(102,116)
        progress=e(1,74)+e(117,177)
        target=V((67,-24+24*progress,-3.45))
        rot=Q(Z,-.29+.32*progress)@Q(Y,.09*tilt+.015*math.sin(f/13))
        roll=-.24*tilt+.05*(progress-1)
    else:
        tilt=e(47,76)-e(133,159)
        side=e(73,114)-e(145,180)
        rot=Q(Y,.065-.1*e(1,48)-.162*side)@Q(X,.047*side-.055*e(146,180))
        target=V((2+7*e(1,55)-4*e(81,126)+12*e(147,180),-4,4.7-2*tilt+1.6*e(146,180)))
        roll=.43*tilt-.07*e(148,179)
    neck.matrix=inv@pivot@rot.to_matrix().to_4x4()@pivot.inverted()@base
    key(neck,'rotation_quaternion')
    bpy.context.view_layer.update()
    pos=(world@head.matrix).translation
    gaze=(target-pos).normalized()
    orient=Q(gaze,roll)@(orig@Y).rotation_difference(gaze)@orig
    head.matrix=inv@M.LocRotScale(pos,orient,world.to_scale())
    key(head,'rotation_quaternion')
    light.location=pos+gaze*3.1
    light.rotation_euler=gaze.to_track_quat('-Z','Y').to_euler()
    key(light,'location','rotation_euler')
    if bridge:
        cone.location=light.location
        cone.rotation_euler=light.rotation_euler
        cone.scale=(target-light.location).length*V((1.28,1.28,1.28))
        key(cone,'location','rotation_euler','scale')
s.frame_start,s.frame_end=1,180
s.render.fps=30
s.render.resolution_percentage=60
s.cycles.samples=6
if '--optix' in sys.argv:
    p=bpy.context.preferences.addons['cycles'].preferences
    p.compute_device_type='OPTIX'
    p.refresh_devices()
    for d in p.devices:d.use=d.type=='OPTIX'
    s.cycles.device='GPU'
    s.cycles.denoiser='OPTIX'
s.render.filepath='//'+name+'.mp4'
if '--preview' in sys.argv:
    s.render.image_settings.media_type='IMAGE'
    s.render.image_settings.file_format='PNG'
    s.render.resolution_percentage=33
    for f in (12,90,120,165):
        s.frame_set(f)
        s.render.filepath=str(src.parents[4]/'build'/(name+str(f)+'.png'))
        bpy.ops.render.render(write_still=True)
else:
    s.frame_set(1)
    bpy.ops.wm.save_as_mainfile(filepath=str(src.with_name(name+'.blend')),compress=True)
    bpy.ops.render.render(animation=True)
