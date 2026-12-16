"""Vérification après réouverture de la variante avec prises latérales."""
import sys
from pathlib import Path
import math
import bpy
from mathutils import Vector as V
s=bpy.context.scene
rig=bpy.data.objects['monster-02-rig']
pb=rig.pose.bones
parts=[o for o in bpy.data.collections['monster-02'].objects if o.type=='MESH']
def coords(n):
 ob=bpy.data.objects[n].evaluated_get(dg)
 return [inv@ob.matrix_world@v.co for v in ob.data.vertices]
assert s.frame_end==336 and s.render.fps==30
markers={m.frame:m.camera for m in s.timeline_markers if m.camera}
assert len(markers)==6
errs={}
hits={}
prev={}
angle=0
contacts={n:[] for n in ('hand-l','hand-r','foot-l','foot-r')}
susp=[[],[]]
for f in range(1,337):
 s.frame_set(f)
 assert s.camera==markers[max(k for k in markers if k<=f)]
 dg=bpy.context.evaluated_depsgraph_get()
 for i,car in enumerate(('b','a')):
  susp[i].append(bpy.data.objects['coach-'+car+'-suspension'].location.z)
 inv=bpy.data.objects['coach-'+('b' if f<252 else 'a')+'-suspension'].matrix_world.inverted()
 mat=inv@rig.matrix_world
 if 232<=f<=274:
  u=(f-232)/42
  assert ((rig.matrix_world@pb['body'].head)-V((12+154.32*u,0,24.4+120*u*(1-u)))).length<.001
 for bone in pb:
  q=bone.matrix.to_quaternion()
  if f>1:
   d=math.degrees(q.rotation_difference(prev[bone.name]).angle)
   angle=max(angle,min(d,360-d))
  prev[bone.name]=q
 for side in ('l','r'):
  tips=coords('talon-'+side+'1')
  toe=coords('toe-'+side+'0')
  if any(12<=abs(v.y)<=12.15 and abs(v.z-3.6)<.02 and min(abs(v.x-x) for x in (0,8.5))<3 for v in tips):
   contacts['hand-'+side].append(f)
  if any(abs(abs(v.y)-12)<.02 and 8.5<v.z<9.5 and min(abs(v.x-x) for x in (-25.5,-8.5))<3 for v in toe):
   contacts['foot-'+side].append(f)
 for t in ('-l','-r'):
  for a,b in [('hand','wrist-ik'),('ankle','foot-ik')]:
   err=((pb[a+t].head if a=='hand' else pb[a+t].tail)-pb[b+t].head).length
   if err>.001:errs.setdefault(a+t,[]).append((f,round(err,2)))
 for ob in parts:
  obj=ob.evaluated_get(dg)
  m=inv@obj.matrix_world
  if min((m@V(v)).z for v in obj.bound_box)>12.8:continue
  for v in obj.data.vertices:
   x,y,z=m@v.co
   if (abs(x)<32 and abs(y)<11.99 and z<11.59) or (abs(abs(x)-15)<3.5 and abs(y)<2.5 and z<12.78):
    hits.setdefault(ob.name,[]).append((f,round(abs(y),2),round(z,2)));break

print('Erreurs IK',errs,'intersections des enveloppes',hits,'rotation maximale',angle)
print('Excursions verticales',[(min(x),max(x)) for x in susp])
assert not hits and not errs and angle<30
for name,frames in contacts.items():
 print(name,len(frames),[(k,j) for k,j in zip([i for i in frames if i-1 not in frames],[i for i in frames if i+1 not in frames])])
 assert 1 in frames and 221 in frames and 336 in frames
if '--movie' in sys.argv:
 clip=bpy.data.movieclips.load(str(Path(bpy.data.filepath).with_suffix('.mp4')))
 print('Vidéo',clip.frame_duration,clip.fps,tuple(clip.size))
 assert clip.frame_duration==336 and abs(clip.fps-30)<.01 and tuple(clip.size)==(1920,1080)
