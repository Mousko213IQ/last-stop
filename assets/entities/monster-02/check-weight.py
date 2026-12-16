"""Contrôles supplémentaires de la marche V4.6 et du raccord de la vitre."""
import bpy,sys,runpy
from pathlib import Path
src=Path(bpy.data.filepath)
assert src.stem=='monster-02-weight'
s=bpy.context.scene
rig=bpy.data.objects['monster-02-rig']
pb=rig.pose.bones
parts=[('talon-l1',178,198),('talon-r1',133,153),('toe-l0',111,131),('toe-r0',156,176)]
def tip(name):
    ob=bpy.data.objects[name].evaluated_get(bpy.context.evaluated_depsgraph_get())
    return ob.matrix_world@ob.data.vertices[-1].co
drift=0
for name,release,catch in parts:
    for start,end in ((93,release-1),(catch,221)):
        s.frame_set(start)
        pos=tip(name)
        for f in range(start+1,end+1):
            s.frame_set(f)
            drift=max(drift,(tip(name)-pos).length)
print('Dérive maximale des quatre points de contact',drift)
assert drift<.005
# Contrôler aussi les demi-images près des raccords de pose.
prev=None
max_step=0
for i in range(2*43,2*222):
    s.frame_set(i//2,subframe=(i%2)/2)
    point=rig.matrix_world@pb['head'].head
    if prev is not None:
        max_step=max(max_step,(point-prev).length)
    prev=point
print('Déplacement maximal de la tête par demi-image',max_step)
assert max_step<2
for f,a in [(69,0),(85,10),(92,10),(111,0),(336,0)]:
    s.frame_set(f)
    assert abs(rig['ouverture']-a)<.001
if '--movie' in sys.argv:
    slow=bpy.data.movieclips.load(str(src.with_name(src.stem+'-slow.mp4')))
    print('Ralenti',slow.frame_duration,slow.fps,tuple(slow.size))
    assert slow.frame_duration==97 and abs(slow.fps-15)<.01 and tuple(slow.size)==(960,540)
runpy.run_path(str(Path(__file__).with_name('check-bridge.py')))
