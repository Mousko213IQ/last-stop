"""La Mue — étude des trois silhouettes sur un maillage commun."""
import bpy as b, sys
from pathlib import Path
from mathutils import Vector as V
from math import pi,cos,sin
out=Path(__file__).parent
b.ops.wm.read_factory_settings(use_empty=True)
s=b.context.scene
with b.data.libraries.load(str(out.parent/'veilleur/v2.1/veilleur.blend')) as (src,dst):
    dst.collections=['Wagon témoin · hors export']
env=dst.collections[0]
s.collection.children.link(env)
for obj in env.objects:
    if obj.name.startswith(('Rack','Tube')):obj.hide_render=obj.hide_viewport=True
char=b.data.collections.new('La Mue')
s.collection.children.link(char)
b.data.materials['Brume'].node_tree.nodes.get('Principled BSDF').inputs['Emission Strength'].default_value=.115
origin=V((-8.46,1,7.86))
def mat(name,c,p=0):
    m=b.data.materials.new(name)
    m.use_nodes=True
    m.diffuse_color=(*c,1)
    bs=m.node_tree.nodes.get('Principled BSDF')
    bs.inputs['Base Color'].default_value=m.diffuse_color
    bs.inputs['Roughness'].default_value=.44
    bs.inputs['Emission Color'].default_value=m.diffuse_color
    bs.inputs['Emission Strength'].default_value=p
    return m
black=mat('Obsidienne',(.005,.006,.011))
slate=mat('Ardoise',(.014,.016,.026))
white=mat('Ivoire',(1,.76,.5),3.3)
def mesh(name,verts,faces,material=black,group=char):
    data=b.data.meshes.new(name)
    data.from_pydata(verts,[],faces)
    data.materials.append(material)
    obj=b.data.objects.new(name,data)
    group.objects.link(obj)
    obj.location=origin
    return obj
def morph(obj,states):
    obj.shape_key_add(name='M03 · Cocon')
    for idx,title in enumerate(['M01 · Éveil','M04 · Déploiement'],1):
        block=obj.shape_key_add(name=title)
        for vert,pt in zip(block.data,states[idx]):vert.co=pt
        for f,value in zip([1,18,44,63,82,108],([0,0,1,1,0,0] if idx==1 else [0,0,0,0,1,1])):
            block.value=value
            block.keyframe_insert(data_path='value',frame=f)
    return obj
def tube(a,z,r,t):
    a,z=V(a),V(z)
    rot=(z-a).to_track_quat('Z','Y')
    return [p+rot@V((w*cos(i*pi/3),w*sin(i*pi/3),0)) for p,w in [(a,r),(z,t)] for i in range(6)]
sides=[(i,(i+1)%6,(i+1)%6+6,i+6) for i in range(6)]+[tuple(range(5,-1,-1)),tuple(range(6,12))]
def rod(name,a,z,r,t):
    return mesh(name,tube(a,z,r,t),sides)
# Points d'ancrage et corps suspendu
for d in (-1,1):
    rod('Tarse',(0,0,.62),(.29*d,.12,1.16),.065,.047)
    rod('Crochet',(.29*d,.12,1.16),(.34*d,0,1.62),.052,.028)
rows=[(-.91,.013,-.27),(-.49,.211,-.15),(-.31,.256,-.14),(.16,.23,-.09),(.70,.151,.02),(1.34,.024,.10)]
verts=[(r*sin(i*pi/4),y-r*cos(i*pi/4),z) for z,r,y in rows for i in range(8)]
faces=[(k*8+i,k*8+(i+1)%8,k*8+(i+1)%8+8,k*8+i+8) for k in range(len(rows)-1) for i in range(8)]
mesh('Corps',verts,faces+[tuple(range(7,-1,-1)),tuple(range(40,48))])
# Élytres plissés. Bord inférieur, pointe et bord supérieur de chaque aile.
profiles=[
 [((.14,-.69),(.46,-.13),(.12,1.48),(.09,.74)),
  ((.17,-.55),(.49,.04),(.13,1.32),(.11,.72)),
  ((.14,-.63),(.41,-.41),(.31,.98),(.12,.48))],
 [((.18,-.54),(1.34,.27),(1.89,1.43),(.36,1.06)),
  ((.15,-.43),(.91,.18),(1.32,1.36),(.25,.68)),
  ((.17,-.57),(.57,-.09),(.65,1.13),(.16,.45))],
 [((.16,-.05),(1.67,.31),(2.66,1.38),(.76,.88)),
  ((.17,-.18),(1.62,-.36),(2.88,-.58),(1.69,.27)),
  ((.16,-.29),(.83,-.99),(1.97,-1.56),(1.45,-.5))]]
def wing(d,j,k):
    outline=profiles[k][j]
    y=[-.23,-.06,.08][j]+[0,.01,.05][k]
    a,b0,c,h=[V((d*x,y+dy,z)) for (x,z),dy in zip(outline,[-.04,.04,.16,.08])]
    a.x*=.63
    ridge=a.lerp(c,.47)+V((0,-.165,0))
    return [a,b0,c,h,ridge,ridge+V((0,.318,0))]
def mark(d,j,k):
    a,lo,tip,hi,mid,_=wing(d,j,k)
    def at(t,q):
        p=a.lerp(mid,t/.47) if t<=.47 else mid.lerp(tip,(t-.47)/.53)
        return p.lerp(hi if q>=0 else lo,abs(q))+V((0,-.009,0))
    size=1 if k==2 or (k==1 and j==0) else .0001
    v=[at(.125,0),at(.47,-.112),at(.76,0),at(.47,.115),at(.47,0)]
    if k==1:
        v=[at(.11,0),at(.39,-.07),at(.475,0),at(.41,.058),at(.32,0)]
    return [v[-1].lerp(p,size) for p in v]
for d,side in [(-1,'G'),(1,'D')]:
    for j in range(3):
        states=[wing(d,j,k) for k in range(3)]
        fs=[(i,(i+1)%4,4) for i in range(4)]+[((i+1)%4,i,5) for i in range(4)]
        if d<0:fs=[f[::-1] for f in fs]
        obj=morph(mesh('Aile '+side+str(j+1),states[0],fs),states)
        obj.data.materials.append(slate)
        obj.data.polygons[2].material_index=1
        marks=[mark(d,j,k) for k in range(3)]
        morph(mesh('Fente '+side+str(j+1),marks[0],fs[:4],white),marks)
    for name,coords in [('Éperon',[(.20,.005),(.26,.018),(.325,.28),(.279,.255)]),
                        ('Ocelle',[(.443,.16),(.487,.116),(.527,.175),(.48,.225)])]:
        a,lo,tip,hi,mid,_=wing(d,0,1)
        pts=[(a.lerp(mid,t/.47) if t<=.47 else mid.lerp(tip,(t-.47)/.53)).lerp(hi,q)+V((0,-.015,0)) for t,q in coords]
        folded=[wing(d,0,0)[4]]*4
        opened=[wing(d,0,2)[4]]*4
        morph(mesh(name+side,folded,[(0,1,2,3)],white),[folded,pts,opened])
    # Antennes effilées
    paths=[[(.04,-.23,-.74),(.10,-.32,-1.24),(.29,-.35,-1.64),(.45,-.45,-2.27)],
           [(.04,-.23,-.74),(.14,-.47,-1.02),(.45,-.75,-1.17),(.61,-.94,-1.51)],
           [(.04,-.23,-.74),(.16,-.37,-1.03),(.50,-.49,-1.32),(.57,-.64,-1.78)]]
    for i in range(3):
        states=[]
        for k,path in enumerate(paths):
            a,c=[(d*x,y,z) for x,y,z in path[i:i+2]]
            radii=[.026,.061,.092,.002] if k==0 else [.025,.022,.017,.002]
            states.append(tube(a,c,radii[i],radii[i+1]))
        morph(mesh('Antenne '+side+str(i),states[0],sides,slate),states)
seam=[(0,-.48,-.61),(.052,-.48,.06),(-.021,-.48,.23),(0,-.48,.79),(-.072,-.48,.18),(-.006,-.48,.015)]
hidden=[(x*.001,y+.36,z*.001) for x,y,z in seam]
morph(mesh('Faille',seam,[(0,1,5),(5,1,2,4),(2,3,4)],white),[seam,hidden,hidden])
# Porte-bagages ajouré
def bar(name,pt,size):
    b.ops.mesh.primitive_cube_add(size=1,location=origin+V(pt))
    obj=b.context.object
    for g in list(obj.users_collection):g.objects.unlink(obj)
    env.objects.link(obj)
    obj.name=name
    obj.dimensions=size
    obj.data.materials.append(b.data.materials['Acier bleui'])
for i in range(-16,35):bar('Latte',(-1.22,i*.54,1.58),(4.13,.14,.12))
for x in [-3.23,.81]:bar('Lisse',(x,5,1.63),(.13,29,.19))
def area(name,pt,col,power,size):
    lamp=b.data.lights.new(name,'AREA')
    lamp.energy=power;lamp.color=col;lamp.size=size
    o=b.data.objects.new(name,lamp);env.objects.link(o)
    o.location=origin+V(pt)
    o.rotation_euler=(-V(pt)).to_track_quat('-Z','Y').to_euler()
area('Fenêtre',(-2.87,.95,.6),(.38,.60,1),310,2.4)
area('Flash',(-1,-3.3,-2.5),(1,.79,.60),123,1.5)
area('Secours',(3,3,1.5),(1,.032,.014),365,2)
cam=b.data.objects.new('Sous le filet',b.data.cameras.new('Sous le filet'))
env.objects.link(cam);s.camera=cam
cam.location=origin+V((.69,-6.65,-2.68))
cam.rotation_euler=(origin+V((0,0,-.17))-cam.location).to_track_quat('-Z','Y').to_euler()
cam.data.lens=36
s.world=b.data.worlds.new('Nuit');s.world.color=(.055,.065,.09)
s.render.engine='CYCLES';s.cycles.samples=10;s.cycles.use_denoising=True
s.render.resolution_x=1440;s.render.resolution_y=1000
s.render.fps=30;s.frame_start=1;s.frame_end=108
shots=[(1,'M03-cocon'),(52,'M01-eveil'),(94,'M04-deploiement')]
for f,label in shots:s.timeline_markers.new(label,frame=f)
for screen in b.data.screens:
    for area in screen.areas:
        if area.type=='VIEW_3D':
            area.spaces.active.region_3d.view_perspective='CAMERA'
            area.spaces.active.overlay.show_overlays=False
            area.spaces.active.shading.color_type='MATERIAL'
b.ops.object.select_all(action='DESELECT')
s.frame_set(1)
s.render.filepath='//Mue-'
s.render.resolution_percentage=100
if '--preview' in sys.argv:
    s.render.resolution_percentage=42;s.cycles.samples=3
else:
    b.ops.wm.save_as_mainfile(filepath=str(out/'mue.blend'),compress=True)
prefs=b.context.preferences.addons['cycles'].preferences
prefs.compute_device_type='OPTIX';prefs.refresh_devices()
if any(d.type=='OPTIX' for d in prefs.devices):
    for device in prefs.devices:device.use=device.type=='OPTIX'
    s.cycles.device='GPU';s.cycles.denoiser='OPTIX'
for f,label in shots:
    s.frame_set(f)
    s.render.filepath=str(out/(label+'.png'))
    b.ops.render.render(write_still=True)
if '--render' in sys.argv:
    s.frame_set(52)
    cam.location=origin+V((4.1,-8.7,-2.8))
    cam.rotation_euler=(origin+V((1,0,-1.47))-cam.location).to_track_quat('-Z','Y').to_euler()
    cam.data.lens=27
    s.render.filepath=str(out/'wagon.png')
    b.ops.render.render(write_still=True)
    cam.location=origin+V((.69,-6.65,-2.68))
    cam.rotation_euler=(origin+V((0,0,-.17))-cam.location).to_track_quat('-Z','Y').to_euler()
    cam.data.lens=36
    s.render.image_settings.media_type='VIDEO'
    s.render.image_settings.file_format='FFMPEG'
    s.render.ffmpeg.format='MPEG4'
    s.render.ffmpeg.codec='H264'
    s.render.ffmpeg.constant_rate_factor='HIGH'
    s.render.resolution_percentage=75
    s.cycles.samples=4
    s.render.filepath=str(out/'deploiement.mp4')
    b.ops.render.render(animation=True)
