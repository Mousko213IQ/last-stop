"""Contrôle de l'export du Lest contre lest.blend, dans un Blender vide.
blender -b --factory-startup --python-exit-code 1 -P verifier.py
"""
import sys; sys.dont_write_bytecode = True
from pathlib import Path
ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / 'export-commun'))
from verif import *

# (clip exporté, image exportée) : image du film source. Les images raccordées ne sont pas comparées.
POSES = {('Idle', 0): 1, ('Grab', 32): 46, ('Grab', 48): 62, ('Hold', 0): 77, ('Release', 19): 140, ('Release', 39): 160}
TITRES = ['Attente', 'Bras tendu', 'Contact', 'Tenue', 'Lâcher', 'Retrait']
bpy.ops.wm.open_mainfile(filepath=str(ICI.parent / 'lest.blend'))
objets = [o for o in bpy.data.collections['L01 · Le Lest'].objects if o.type == 'MESH']
source = {}
for cle, f in POSES.items():
    bpy.context.scene.frame_set(f)
    source[cle] = evaluer(objets)
vus, blocs = controler('Lest', ICI, source, POSES, 36)
planche(ICI / 'comparaison.jpg', [('Source', source), ('FBX relu', vus), ('Blocs', blocs)],
        list(zip(POSES, TITRES)), (6, 6.6), direction=(-.35, -1, .3), centre=(.1, 0, -.4), pixels=330)
