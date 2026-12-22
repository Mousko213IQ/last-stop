"""Contrôle de l'export du Veilleur contre veilleur-actions.blend, dans un Blender vide.
blender -b --factory-startup --python-exit-code 1 -P verifier.py
"""
import sys; sys.dont_write_bytecode = True
from pathlib import Path
ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / 'export-commun'))
from verif import *

# (clip exporté, image exportée) : image de l'action source
POSES = {('Idle', 0): 1, ('Observe', 35): 36, ('ReleaseSeat', 35): 36, ('Walk', 14): 15, ('Walk', 32): 33, ('Grab', 90): 57}
bpy.ops.wm.open_mainfile(filepath=str(ICI.parent / 'veilleur-actions.blend'))
rig, corps = bpy.data.objects['V01 · squelette'], bpy.data.objects['Veilleur']
source = {}
for (clip, i), f in POSES.items():
    a = bpy.data.actions['V01_' + clip]
    rig.animation_data.action = a; rig.animation_data.action_slot = a.slots[0]
    bpy.context.scene.frame_set(f)
    source[clip, i] = evaluer([corps], rig.matrix_world.translation.copy())
vus, blocs = controler('Veilleur', ICI, source, POSES, 34)
g = lire_luau(ICI / 'VeilleurPoses.luau')['clips']['Grab']['markers']
assert abs(g['release'] - g['contact'] - 3) < .01
planche(ICI / 'comparaison.jpg', [('Source', source), ('FBX relu', vus), ('Blocs', blocs)],
        [(c, '%s %d' % c) for c in POSES], (7.5, 12), centre=(0, 0, 5.3), pixels=300)
