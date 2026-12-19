"""V4 — un curseur de menace pour l'ouverture du sourire, poses du corps inchangées."""
import bpy, sys
from pathlib import Path
from math import atan2, cos, sin, sqrt, radians
from mathutils import Vector as V, Matrix
s=bpy.context.scene
src=Path(bpy.data.filepath)
permanent='--permanent' in sys.argv
stem='monster-02-smile' if permanent else 'monster-02-threat'
assert bpy.app.background and src.name=='monster-02-grin.blend'
rig=bpy.data.objects['monster-02-rig']
coll=bpy.data.collections['monster-02']
s.frame_set(1)
bpy.ops.object.select_all(action='DESELECT')
mouth=bpy.data.objects['Rictus']
parts=[o for o in coll.objects if o.name.split('.')[0] in ('Rictus','Dent')]
assert len(parts)==26
for o in parts:
    o.select_set(True)
bpy.context.view_layer.objects.active=mouth
bpy.ops.object.join()
assert len(mouth.data.materials)==2 and len(mouth.data.vertices)==1066
C=bpy.data.objects['head'].matrix_local.translation.copy()
D=V((0,18,-7)).normalized()
X=Matrix.Rotation(radians(14),3,D)@V((1,0,0))
U=X.cross(D)
def ease(x):
    x=max(0,min(1,x))
    return x*x*(3-2*x)
def shape(point,a):
    # Coordonnées sphériques de la V4. Les commissures devancent le centre.
    q=point-C
    offset=q.length-2.5
    t=atan2(q.dot(X),q.dot(D))/1.14
    u=q.normalized().dot(U)*2.5
    top=-1.05+.77*t*t
    height=1.06*(1-t*t)**.74
    v=(top-u)/height
    if permanent:
        # Conserver la courbure et la profondeur des dents sur la sphère.
        blend=a+.11*t*a*(1-a)
        angle=t*1.14*(.7+.3*blend)
        h=top-(.13+.34*t*t)*(1-blend)-v*height*(.70+.30*blend)
        r=sqrt(6.25-h*h)
        return C+(U*h+r*(X*sin(angle)+D*cos(angle)))*(1+offset/2.5)
    opening=ease((a-.27+.09*t)/.73)
    width=.67+.33*ease(a*1.55)
    angle=t*1.14*width
    h=-1.36+.44*t*t + (.31+.33*t*t)*ease(a)
    h-=v*height*(.046+.954*opening)
    r=sqrt(6.25-h*h)
    if offset<.06:
        depth=-.06+.098*ease(a/.17)
    else:
        depth=-.065+(offset+.065)*ease((a-.21+.075*t)/.31)
    return C+(U*h+r*(X*sin(angle)+D*cos(angle)))*(1+depth/2.5)
# Une seule propriété anime les formes intermédiaires, y compris dans la vue solide.
rig['menace']=0.0
rig.id_properties_ui('menace').update(min=0.,max=1.,description='0 repos · 0,25 soupçon · 1 sourire V4')
ink=bpy.data.materials['Vide'].node_tree.nodes['Principled BSDF']
ink.inputs['Emission Color'].default_value=(.62,.8,1,1)
glow=ink.inputs['Emission Strength'].driver_add('default_value').driver
var=glow.variables.new()
var.name='m'
var.type='SINGLE_PROP'
var.targets[0].id=rig
var.targets[0].data_path='["menace"]'
glow.expression='0.85*max(0,min(1,(m-0.15)/0.09,(0.44-m)/0.17))'
if permanent:
    glow.expression='0'
    ivory=bpy.data.materials['Ivoire'].node_tree.nodes['Principled BSDF']
    light=ivory.inputs['Emission Strength'].driver_add('default_value').driver
    var=light.variables.new()
    var.name='m'
    var.type='SINGLE_PROP'
    var.targets[0].id=rig
    var.targets[0].data_path='["menace"]'
    light.expression='0.24+2.16*m*m'
basis=mouth.shape_key_add(name='V4')
steps=12
for i in range(steps):
    key=mouth.shape_key_add(name='Ouverture %02d'%i,from_mix=False)
    for k,v in enumerate(basis.data):
        key.data[k].co=shape(v.co,i/steps)
    driver=key.driver_add('value').driver
    var=driver.variables.new()
    var.name='m'
    var.type='SINGLE_PROP'
    var.targets[0].id=rig
    var.targets[0].data_path='["menace"]'
    driver.expression='max(0,1-abs(m*%d-%d))'%(steps,i)
# Montée lente, révélation à la vitre, relâchement pendant la marche, nouvelle poussée.
beats=[(1,0),(68,0),(77,.24),(82,.32),(92,1),(107,1),(138,.27),
       (172,.19),(201,.32),(216,.52),(225,1),(242,1),(262,.68),
       (274,1),(298,1),(326,.21),(336,0)]
for (f,a),(end,b) in zip(beats,beats[1:]):
    for frame in range(f,end+1):
        rig['menace']=a+(b-a)*ease((frame-f)/(end-f))
        rig.keyframe_insert(data_path='["menace"]',frame=frame,group='Expression')
for f,name in [(68,'Repos'),(77,'Soupçon'),(92,'Détection'),(225,'Impulsion'),(274,'Impact')]:
    s.timeline_markers.new(name,frame=f)
s.frame_set(1)
s.render.filepath='//'+stem+'.mp4'
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=str(src.with_name(stem+'.blend')),compress=True)
