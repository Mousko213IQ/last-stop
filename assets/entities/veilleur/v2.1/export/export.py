"""Export Roblox du Veilleur V2.1. Lit veilleur-actions.blend sans l'enregistrer.
blender -b --factory-startup --python-exit-code 1 -P export.py
"""
import sys; sys.dont_write_bytecode = True
from pathlib import Path
ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / 'export-commun'))
from commun import *

GRAPHITE = (7, 10, 18)
bpy.ops.wm.open_mainfile(filepath=str(ICI.parent / 'veilleur-actions.blend'))
s = bpy.context.scene
rig, corps = bpy.data.objects['V01 · squelette'], bpy.data.objects['Veilleur']
os = [(b.name, b.parent.name if b.parent else None, b.head_local.copy()) for b in rig.data.bones]
repos = {b.name: b.matrix_local.to_quaternion().inverted() for b in rig.data.bones}

# Deux maillages : le corps et l'anneau, pour donner la matière Neon à l'anneau seul.
def piece(nom, couleur, anneau):
    me = corps.data
    faces = [f for f in me.polygons if (me.materials[f.material_index].name == 'Anneau') == anneau]
    ids = {i: k for k, i in enumerate(sorted({i for f in faces for i in f.vertices}))}
    noms = [g.name for g in corps.vertex_groups]
    return dict(nom=nom, couleur=couleur, verts=[me.vertices[i].co.copy() for i in ids],
                faces=[[ids[i] for i in f.vertices] for f in faces], lisse=[f.use_smooth for f in faces],
                poids=[{noms[g.group]: g.weight for g in me.vertices[i].groups} for i in ids])
pieces = [piece('Veilleur_Corps', GRAPHITE, False), piece('Veilleur_Anneau', IVOIRE, True)]

def capturer(action):
    rig.animation_data.action = action
    rig.animation_data.action_slot = action.slots[0]
    images = []
    for f in range(int(action.frame_range[0]), int(action.frame_range[1]) + 1):
        s.frame_set(f)
        monde = {p.name: (p.matrix.to_quaternion() @ repos[p.name], p.matrix.translation.copy()) for p in rig.pose.bones}
        # La racine reste fixe : Roblox peut supprimer un os sans influence. Le buste et les
        # cuisses reprennent exactement sa translation.
        assert monde['root'][0].angle < 1e-4
        monde['root'] = (Q(), os[0][2])
        images.append(vers_local(os, monde))
    return images
clips = {}
for nom, boucle in [('Idle', True), ('Observe', False), ('ReleaseSeat', False), ('Walk', True), ('Grab', False)]:
    clips[nom] = dict(images=capturer(bpy.data.actions['V01_' + nom]), boucle=boucle)
clips['Walk']['reperes'] = {}

# Saisie : les mains sont fermées à l'image 44 et commencent à s'ouvrir à l'image 66.
# Entre 53 et 60 la pose source est immobile. On y ajoute 68 images, soit 3 s de tenue.
AJOUT = 68
g = clips['Grab']['images']
ecart = max((g[53][n][0] - g[60][n][0]).length + ecart_rot(g[53][n][1], g[53][n][1], 0, g[60][n][1]) for n in g[0])
assert ecart < .002, ecart
clips['Grab']['images'] = g[:57] + [g[56]] * AJOUT + g[57:]
clips['Grab']['reperes'] = dict(contact=44, holdStart=53, holdEnd=60 + AJOUT, release=66 + AJOUT)

# Repli en pièces natives
B = Blocs()
P = {n: p for n, _, p in os}
fin = {b.name: b.tail_local.copy() for b in rig.data.bones}
B.boite('Bassin', 'spine', (0, 0, 4.72), (-.05, 0, 6.2), .95, .5, GRAPHITE)
B.boite('Buste', 'spine', (-.03, 0, 6.2), (-.16, 0, 8.0), 1.55, .62, GRAPHITE)
B.boite('Cou', 'neck', P['neck'], fin['neck'], .44, .42, GRAPHITE)
pose = M.Translation(V((-.85, -.22, 9.56))) @ M.Rotation(math.radians(-19), 4, 'Y') @ M.Rotation(math.radians(9), 4, 'X')
B.boite('Menton', 'head', pose @ V((0, -.05, -.85)), pose @ V((0, -.03, -.3)), .55, .5, GRAPHITE)
B.boite('Masque', 'head', pose @ V((0, 0, -.35)), pose @ V((0, .02, .78)), .98, .84, GRAPHITE)
for i in range(10):
    a, b = [pose @ V((.8 * math.cos(t), .8 * math.sin(t), 0)) for t in (i * math.pi / 5, (i + 1) * math.pi / 5)]
    B.boite('Anneau%d' % i, 'head', a, b, .055, .055, IVOIRE, 'Neon', pose.to_3x3() @ V((0, 0, 1)))
for c in 'RL':
    B.boite('Cuisse' + c, 'thigh' + c, P['thigh' + c], fin['thigh' + c], .42, .42, GRAPHITE)
    B.boite('Tibia' + c, 'shin' + c, P['shin' + c], fin['shin' + c], .27, .27, GRAPHITE)
    x = P['foot' + c].x
    B.boite('Pied' + c, 'foot' + c, (x, .22, .13), (x, -.72, .13), .32, .26, GRAPHITE, face=V((0, 0, 1)))
    B.boite('Bras' + c, 'arm' + c, P['arm' + c], fin['arm' + c], .28, .28, GRAPHITE)
    B.boite('AvantBras' + c, 'forearm' + c, P['forearm' + c], fin['forearm' + c], .22, .22, GRAPHITE)
    B.boite('Main' + c, 'hand' + c, P['hand' + c], fin['hand' + c], .42, .18, GRAPHITE)
    B.boite('Pouce' + c, 'thumb' + c, P['thumb' + c], fin['thumb' + c], .12, .12, GRAPHITE)
    for i in range(4):
        for os_, l in (('digit', .1), ('tip', .06)):
            n = os_ + c + str(i)
            B.boite(('Doigt' if os_ == 'digit' else 'Griffe') + c + str(i), n, P[n], fin[n], l, l, GRAPHITE)
B.ecrire(ICI / 'VeilleurBlocs.luau', 'Veilleur')
exporter('Veilleur', os, pieces, clips, ICI)
