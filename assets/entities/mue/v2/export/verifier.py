"""Contrôle de l'export de la Mue contre mue-v2.blend, dans un Blender vide.
blender -b --factory-startup --python-exit-code 1 -P verifier.py
"""
import sys; sys.dont_write_bytecode = True
from pathlib import Path
ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / 'export-commun'))
from verif import *

# (clip exporté, image exportée) : image du film source. Les images raccordées ne sont pas comparées.
POSES = {('Cocoon', 0): 1, ('Open', 18): 38, ('Open', 29): 49, ('Open', 48): 68, ('Open', 53): 73, ('Open', 76): 96}
TITRES = ['Cocon', 'Éveil en cours', 'Éveil (M01)', 'Repli', 'Ouverture', 'Ouverte (M04)']
bpy.ops.wm.open_mainfile(filepath=str(ICI.parent / 'mue-v2.blend'))
objets = [o for o in bpy.data.collections['La Mue'].objects if o.type == 'MESH']
source = {}
for cle, f in POSES.items():
    bpy.context.scene.frame_set(f)
    source[cle] = evaluer(objets, bpy.data.objects['Suspension'].matrix_world.translation)
vus, blocs = controler('Mue', ICI, source, POSES, 36)
planche(ICI / 'comparaison.jpg', [('Source', source), ('FBX relu', vus), ('Blocs', blocs)],
        list(zip(POSES, TITRES)), (5.4, 4.2), direction=(-.25, -1, -.2), centre=(0, 0, -1.35), pixels=330)
