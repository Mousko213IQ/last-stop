"""Export Roblox du Lest V3. Lit lest.blend sans l'enregistrer.
blender -b --factory-startup --python-exit-code 1 -P export.py

Les 169 objets animés deviennent quatre maillages sur un squelette. Les câbles gardent leur tracé
et leur section, avec moins de côtés et d'anneaux. Les formules de mouvement sont celles de lest.py.
"""
import sys; sys.dont_write_bytecode = True
from math import sin, cos, exp, pi, sqrt, atan2
from pathlib import Path
ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / 'export-commun'))
from commun import *

CABLE, FONTE, ACIER = (22, 24, 34), (74, 68, 67), (111, 105, 97)
TEINTES = {'Gaine 0': .66, 'Gaine 1': .84, 'Gaine 2': 1}
X, Y, Z = V((1, 0, 0)), V((0, 1, 0)), V((0, 0, 1))
ECH, CENTRE = .78, V((0, 1.40, .68))
CHARNIERE, PRISE = V((-1.87, 1.04, 1.66)), V((-1.20, 0, .20))
ECART = V((-.09, -.13, -.31))
bpy.ops.wm.open_mainfile(filepath=str(ICI.parent / 'lest.blend'))
s = bpy.context.scene
objets = [o for o in bpy.data.collections['L01 · Le Lest'].objects if o.type == 'MESH']
def famille(o): return o.name.split('.')[0]
assert abs(bpy.data.objects['Masse suspendue'].scale.x - ECH) < 1e-6

# --- Brins libres : dix groupes de voisins, chacun suivi par un os -------------------------------
brins = sorted([o for o in objets if famille(o) == 'Brin libre'], key=lambda o: o.location.x)
phase_brin = {o.name: [0, 0] for o in brins}
for f in range(1, 31):                         # la phase aléatoire se relit dans l'attente
    s.frame_set(f)
    for o in brins:
        phase_brin[o.name][0] += o.rotation_euler.x * sin(.115 * f); phase_brin[o.name][1] += o.rotation_euler.x * cos(.115 * f)
def solution(o):
    a = sum(sin(.115 * f) ** 2 for f in range(1, 31)); b = sum(sin(.115 * f) * cos(.115 * f) for f in range(1, 31))
    c = sum(cos(.115 * f) ** 2 for f in range(1, 31)); p, q = phase_brin[o.name]; d = a * c - b * b
    return atan2((q * a - p * b) / d, (p * c - q * b) / d) % (2 * pi)
phase_brin = {o.name: solution(o) for o in brins}
s.frame_set(1)
GROUPES = [brins[round(i * 2.9):round((i + 1) * 2.9)] for i in range(10)]
RACINES = [sum((o.location for o in g), V((0, 0, 0))) / len(g) for g in GROUPES]

# --- Mouvement ------------------------------------------------------------------------------------
def pulse(t):
    t = max(0, t); return exp(-t / 11) * sin(.34 * t)
def film(f):
    """Paramètres du film source à l'image f."""
    e = lambda a, z: lisse(a, z, f)
    return dict(ph=lambda w: w * f, load=e(14, 32) - e(32, 49), reach=e(32, 53) - e(135, 169),
                pull=e(63, 77) - .37 * e(80, 92) + .32 * e(96, 106) - .95 * e(121, 136),
                fight=sin(f * .53) * (e(76, 84) - e(119, 127)), recul=pulse(f - 54), pas=e(133, 155),
                retrait=e(123, 135) - e(136, 150), pouce=e(33, 50) - e(139, 156),
                curl=lambda d: e(51 + d, 61 + d) - e(120 + d, 130 + d),
                brin=lambda p: (.083 * pulse(f - 49 - p) + .109 * pulse(f - 70 - p), .06 * pulse(f - 78 - p)))
def boucle(i, n, **k):
    """Mêmes mouvements, avec des fréquences arrondies pour refermer la boucle."""
    base = dict(ph=lambda w: max(1, round(w * n / (2 * pi))) * 2 * pi * i / n, load=0, reach=0, pull=0, fight=0, recul=0,
                pas=0, retrait=0, pouce=0, curl=lambda d: 0, brin=lambda p: (0, 0))
    return {**base, **k}
def attente(i): return boucle(i, 120)
def tenue(i):
    return boucle(i, 90, reach=1, pouce=1, curl=lambda d: 1, pull=1 - .37 * (lisse(3, 15, i) - lisse(62, 78, i)),
                  fight=sin(16 * pi * i / 90))

def flexion(k): return .67 * k['reach'] - .31 * k['load'] + .14 * k['recul'] + .075 * sin(k['ph'](.134))
def monde(k):
    ph, load, reach = k['ph'], k['load'], k['reach']
    S = lambda w, d=0: sin(ph(w) + d)
    tilt = Q(X, .127 * reach - .061 * load + .024 * k['recul']) @ Q(Y, .058 * reach + .013 * S(.11))
    pos = CENTRE + V((.11 * reach, -.195 * reach + .09 * load, .03 * S(.118) - .064 * load + .086 * reach - .044 * k['recul']))
    m = {'racine': (Q(), V((0, 0, 0))), 'crochet': (Q(), H), 'corps': (tilt, pos)}
    socle = pos + tilt @ PRISE
    rot = X.rotation_difference(socle - CHARNIERE)
    m['tendon'] = (rot, CHARNIERE); m['tendonBout'] = (rot, socle)
    fl = flexion(k)
    m['ecart'] = (tilt, pos + tilt @ (ECART * ECH * fl))
    for c in 'GD': m['meche' + c] = (tilt, pos + tilt @ (MECHE[c] * ECH * fl))
    for i, g in enumerate(GROUPES):
        ang = V((0, 0))
        for o in g:
            p = phase_brin[o.name]; bx, by = k['brin'](p)
            ang += V((.036 * S(.115, p) + bx - .11 * reach, .042 * S(.098, p) + by)) / len(g)
        m['brin%d' % i] = (tilt @ (M.Rotation(ang.y, 3, 'Y') @ M.Rotation(ang.x, 3, 'X')).to_quaternion(), pos + tilt @ (RACINES[i] * ECH))
    a = pos + tilt @ V((1.233, -.21, .04))
    cible = V((.14 + .046 * S(.17) - .14 * load, -1.05 + .027 * cos(ph(.13)), .757 + .03 * S(.13) + .041 * load))
    pied = V((2.29 + .044 * k['fight'] + .54 * k['pas'], -1.74 + .46 * k['pull'], .88 + .21 * k['pull'] + .026 * k['fight'] + .18 * sin(pi * k['pas'])))
    w = cible.lerp(pied - V((.885, .385, 0)), reach)
    w.x -= .54 * k['pas'] * reach + .29 * sin(reach * pi)
    w.y -= .34 * sin(reach * pi) + .23 * k['retrait']
    d = w - a; u = d.normalized(); assert d.length < 3.58
    pole = V((1, 0, -.106 - .225 * reach))
    coude = a + d / 2 + (pole - u * pole.dot(u)).normalized() * sqrt(1.79 ** 2 - d.length_squared / 4)
    m['bras'] = (X.rotation_difference(coude - a), a); m['avantBras'] = (X.rotation_difference(w - coude), coude)
    q = Q(Z, -.51 + .51 * reach + .11 * load) @ Q(Y, -.059 * (1 - reach) - .072 * sin(pi * reach)) @ Q(X, .16 * (1 - reach))
    m['main'] = (q, w)
    for i in range(5):
        curl = k['curl'](abs(i - 2) * 1.13); tic = .057 * S(.168, i * .92) + .14 * load
        h = i - 1.5; r, p = q, w
        pt = V((.19, -.107, -.227)) if i == 4 else V((.64 - .041 * h * h, 0, h * .197))
        longueurs = [.367, .29, .26] if i == 4 else [.56 - .049 * h * h, .436 - .047 * h * h, .339 - .035 * h * h]
        for j in range(3):
            if i == 4:
                fan = [1.28, .32, -.35][j] * (1 - .85 * curl); pli = [-1.02, -.24, .42][j] + k['pouce'] * [2.26, .96, -.95][j]
            else:
                fan = h * [.291, .006, -.047][j] * (1 - .89 * curl); pli = [-.18, .26, .26][j] + curl * [.23, 1.04, .98][j] + tic * (1 - curl)
            p = p + r @ pt; r = r @ Q(Y, -fan) @ Q(Z, pli); pt = X * longueurs[j]
            m['doigt%d_%d' % (i, j)] = (r, p)
    return m
H = V((-2.01, 0, .952))
laterales = [o for o in objets if famille(o) == 'Gaine latérale']
def delta(o, i): kb = o.data.shape_keys.key_blocks; return kb[1].data[i].co - kb[0].data[i].co
MECHE = {}
for c, signe in (('G', -1), ('D', 1)):
    l = [delta(o, len(o.data.vertices) - 1) for o in laterales if o.data.vertices[0].co.x * signe > 0]
    MECHE[c] = sum(l, V((0, 0, 0))) / len(l)

# --- Squelette au repos : image 1 du film -----------------------------------------------------------
REPOS = monde(film(1)); FL1 = flexion(film(1))
PARENTS = {'racine': None, 'crochet': 'racine', 'tendon': 'racine', 'tendonBout': 'tendon', 'corps': 'racine', 'bras': 'corps',
           'avantBras': 'bras', 'main': 'avantBras'}
def parent(n):
    if n in PARENTS: return PARENTS[n]
    if n.startswith('doigt'): i, j = n[5:].split('_'); return 'main' if j == '0' else 'doigt%s_%d' % (i, int(j) - 1)
    return 'corps'
os = [(n, parent(n), p.copy()) for n, (_, p) in REPOS.items()]
def poser(k):
    m = monde(k)
    return vers_local(os, {n: (q @ REPOS[n][0].inverted(), p) for n, (q, p) in m.items()})

# --- Maillages ----------------------------------------------------------------------------------------
class Piece:
    def __init__(self, nom, couleur): self.d = dict(nom=nom, couleur=couleur, verts=[], faces=[], poids=[], teinte=[])
    def add(self, verts, faces, poids, teinte=1):
        n = len(self.d['verts'])
        self.d['verts'] += verts; self.d['poids'] += poids; self.d['teinte'] += [teinte] * len(faces)
        self.d['faces'] += [[i + n for i in f] for f in faces]
def reechantillonner(pts, n, m, tol, anneaux=None):
    """pts : anneaux successifs de n sommets. Garde le tracé et la section avec m côtés et moins d'anneaux."""
    A = [pts[i:i + n] for i in range(0, len(pts), n)]
    c = [sum((p for p, _ in a), V((0, 0, 0))) / n for a in A]
    r = [sum((p - c[i]).length for p, _ in a) / n for i, a in enumerate(A)]
    garde = anneaux or reduire(list(zip(c, r)), lambda a, z, k, v: (a[0].lerp(z[0], k) - v[0]).length + abs(a[1] + (z[1] - a[1]) * k - v[1]), tol)
    def aire(q, o): return sum((q[i] - o).cross(q[(i + 1) % len(q)] - o).length for i in range(len(q))) / 2
    verts, poids = [], []
    for g in garde:
        a, nv, nw = A[g], [], []
        for k in range(m):
            t = k * n / m; i = int(t); t -= i
            nv.append(a[i][0].lerp(a[(i + 1) % n][0], t)); nw.append(a[i][1] * (1 - t) + a[(i + 1) % n][1] * t)
        e = sqrt(aire([p for p, _ in a], c[g]) / max(1e-9, aire(nv, c[g])))
        verts += [c[g] + (p - c[g]) * e for p in nv]; poids += nw
    faces = [((j - 1) * m + i, (j - 1) * m + (i + 1) % m, j * m + (i + 1) % m, j * m + i) for j in range(1, len(garde)) for i in range(m)]
    return verts, faces + [tuple(range(m - 1, -1, -1)), tuple(range(len(verts) - m, len(verts)))], poids
# famille : (côtés source, côtés export, tolérance en studs locaux, anneaux imposés)
REGLAGES = {'Gaine': (7, 5, .055, None), 'Gaine dos': (7, 4, .11, None), 'Nœud': (7, 5, .085, None), 'Gaine latérale': (7, 5, .07, None),
            'Brin libre': (7, 4, .07, None), 'Noyau': (16, 10, 0, [0, 1, 3, 5, 6]), 'Articulation': (7, 5, 0, [0, 2, 4, 6]),
            'Doigt': (7, 5, 0, [0, 1, 2]), 'Griffe': (7, 5, 0, [0, 1, 2]), 'Creux': (10, 8, 0, [0, 1, 3, 5, 6]),
            'Embase droite': (10, 7, 0, [0, 1, 3, 5, 6]), 'Embase gauche': (10, 7, 0, [0, 1, 3, 5, 6]),
            'Coude': (10, 8, 0, [0, 1, 3, 5, 6]), 'Épaule': (10, 8, 0, [0, 1, 3, 5, 6])}
cables, fente = Piece('Lest_Corps', CABLE), Piece('Lest_Fente', IVOIRE)
crochet, frette = Piece('Lest_Crochet', FONTE), Piece('Lest_Frette', ACIER)
groupe_brin = {o.name: i for i, g in enumerate(GROUPES) for o in g}
OS_SIMPLE = {'Bras gauche': 'bras', 'Épaule': 'bras', 'Avant-bras': 'avantBras', 'Coude': 'avantBras', 'Carpe': 'main', 'Paume': 'main',
             'Bras droit': 'crochet', 'Coude droit': 'crochet'}
TRIS = {}
for o in objets:
    n, me = famille(o), o.data
    base = [v.co for v in me.shape_keys.key_blocks[0].data] if me.shape_keys else [v.co for v in me.vertices]
    faces = [f.vertices[:] for f in me.polygons]
    k = [0.0] * len(base)
    if me.shape_keys:
        axe = ECART if n != 'Gaine latérale' else None
        for i in range(len(base)):
            d = delta(o, i); k[i] = max(0, min(1, d.z / axe.z if axe else d.y / -.12))
    pts = list(zip([v.copy() for v in base], k))
    if n in REGLAGES:
        cs, ce, tol, an = REGLAGES[n]
        verts, faces, k = reechantillonner(pts, cs, ce, tol, an)
    else: verts = [p for p, _ in pts]
    q1, p1 = REPOS['corps']
    if n in ('Gaine', 'Gaine dos', 'Nœud', 'Gaine latérale'):
        os_ = 'ecart' if n != 'Gaine latérale' else 'mecheG' if base[0].x < 0 else 'mecheD'
        dep = ECART if os_ == 'ecart' else MECHE[os_[-1]]
        verts = [p1 + q1 @ (ECH * (v + dep * (FL1 * w))) for v, w in zip(verts, k)]
        poids = [{a: b for a, b in ((os_, w), ('corps', 1 - w)) if b > 1e-4} for w in k]
        poids = [{a: b / sum(w.values()) for a, b in w.items()} for w in poids]
    elif n == 'Tendon droit':
        poids = [{a: b for a, b in (('tendon', 1 - v.x), ('tendonBout', v.x)) if b > 1e-4} for v in (V((max(0, min(1, v.x)), 0, 0)) for v in verts)]
        verts = [o.matrix_world @ v for v in verts]
    else:
        # Rotation des brins : la pose de repos est celle du groupe
        if n == 'Brin libre':
            os_ = 'brin%d' % groupe_brin[o.name]; qb, pb = REPOS[os_]
            verts = [pb + qb @ (ECH * (v + o.location - RACINES[groupe_brin[o.name]])) for v in verts]
        else:
            os_ = OS_SIMPLE.get(n) or ('doigt' + o.parent.name.split()[1].replace('.', '_') if n in ('Articulation', 'Doigt', 'Griffe')
                 else 'crochet' if n in ('Crochet droit', 'Manchon', 'Frette', 'Rivet') else 'corps')
            verts = [o.matrix_world @ v for v in verts]
        poids = [{os_: 1}] * len(verts)
    if n == 'Fente ivoire':
        a = [(f[i], f[(i + 1) % len(f)]) for f in faces for i in range(len(f))]
        bord, m = [(x, y) for x, y in a if (y, x) not in a], len(verts)
        verts += [v + V((0, .03, 0)) for v in verts]; poids = poids * 2
        faces = faces + [tuple(i + m for i in f[::-1]) for f in faces] + [(y, x, x + m, y + m) for x, y in bord]
    p = fente if n == 'Fente ivoire' else frette if n == 'Frette' else crochet if n in ('Crochet droit', 'Manchon', 'Rivet') else cables
    p.add(verts, faces, poids, TEINTES.get(me.materials[0].name, 1) if p is cables else 1)
    TRIS[n] = TRIS.get(n, 0) + sum(len(f) - 2 for f in faces)
print('TRIANGLES', TRIS)
pieces = [p.d for p in (cables, crochet, frette, fente)]
for p in pieces[1:]: del p['teinte']

# --- Séquences ----------------------------------------------------------------------------------------
im = dict(Idle=[poser(attente(i)) for i in range(121)], Grab=[poser(film(f)) for f in range(14, 78)],
          Hold=[poser(tenue(i)) for i in range(91)], Release=[poser(film(f)) for f in range(121, 181)])
im['Grab'] = raccorder(im['Grab'], debut=im['Idle'][0], fin=im['Hold'][0])
im['Release'] = raccorder(im['Release'], debut=im['Hold'][0], fin=im['Idle'][0])
clips = {n: dict(images=l, boucle=n in ('Idle', 'Hold')) for n, l in im.items()}
clips['Grab']['reperes'] = dict(reach=32 - 14, contact=62 - 14)
clips['Release']['reperes'] = dict(open=130 - 121)

# --- Repli en pièces natives ----------------------------------------------------------------------------
B = Blocs()
def corps_(p): return REPOS['corps'][1] + REPOS['corps'][0] @ (V(p) * ECH)
B.boite('Corps', 'corps', corps_((0, 0, -1.25)), corps_((0, 0, 1.2)), 2.1, 1.65, CABLE)
B.boite('CorpsHaut', 'corps', corps_((0, 0, 1.0)), corps_((0, 0, 1.5)), 1.5, 1.2, CABLE)
B.boite('FlancG', 'corps', corps_((-1.4, 0, -.9)), corps_((-1.4, 0, .8)), .6, 1.0, CABLE)
B.boite('FlancD', 'corps', corps_((1.4, 0, -.9)), corps_((1.4, 0, .8)), .6, 1.0, CABLE)
B.boite('Fente', 'corps', corps_((-.045, -1.2, -.45)), corps_((-.045, -1.2, .5)), .1, .12, IVOIRE, 'Neon')
arc = [H + V((0, .51 * cos(a), .51 * sin(a))) for a in (1.01, 1.9, 2.9, 3.9, 4.9, 5.7)]
for i, l in enumerate((.42, .4, .36, .29, .16)): B.boite('Crochet%d' % i, 'crochet', arc[i], arc[i + 1], l, l, FONTE, 'Metal')
axe = V((0, .74, .67)).normalized()
B.boite('Manchon', 'crochet', arc[0] - axe * .1, arc[0] + axe * .55, .74, .74, FONTE, 'Metal')
B.boite('BrasDroit', 'crochet', arc[0] + axe * .4, CHARNIERE, .52, .52, CABLE)
B.boite('Tendon', 'tendon', CHARNIERE, REPOS['tendonBout'][1], .48, .48, CABLE)
B.boite('BrasGauche', 'bras', REPOS['bras'][1], REPOS['avantBras'][1], .34, .34, CABLE)
B.boite('AvantBras', 'avantBras', REPOS['avantBras'][1], REPOS['main'][1], .3, .3, CABLE)
qm, pm = REPOS['main']
B.boite('Main', 'main', pm - qm @ X * .1, pm + qm @ X * .72, .68, .28, CABLE, face=qm @ V((0, -1, 0)))
for i in range(5):
    for j in range(3):
        n = 'doigt%d_%d' % (i, j); q, p = REPOS[n]
        l = ([.367, .29, .26] if i == 4 else [.56 - .049 * (i - 1.5) ** 2, .436 - .047 * (i - 1.5) ** 2, .339 - .035 * (i - 1.5) ** 2])[j]
        B.boite('Doigt%d%d' % (i, j), n, p, p + q @ X * l, (.15, .13, .08)[j], (.15, .13, .08)[j], CABLE)
for i, g in enumerate(GROUPES):
    q, p = REPOS['brin%d' % i]
    bas = sum((sum((v.co for v in o.data.vertices[-7:]), V((0, 0, 0))) / 7 + o.location for o in g), V((0, 0, 0))) / len(g) - RACINES[i]
    B.boite('Brin%d' % i, 'brin%d' % i, p, p + q @ (bas * ECH), .22, .16, CABLE)
B.ecrire(ICI / 'LestBlocs.luau', 'Lest')
exporter('Lest', os, pieces, clips, ICI, tol_rot=math.radians(.4), tol_pos=.004)
