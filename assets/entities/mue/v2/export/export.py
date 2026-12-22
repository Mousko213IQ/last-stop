"""Export Roblox de la Mue V2. Lit mue-v2.blend sans l'enregistrer.
blender -b --factory-startup --python-exit-code 1 -P export.py

Les clés de forme deviennent des os. Chaque aile est tenue par quatre os (racine, bas, pointe,
haut) : l'arête et les fentes sont des mélanges linéaires de ces points, donc la forme est exacte.
"""
import sys; sys.dont_write_bytecode = True
from math import sin, exp, pi, acos
from pathlib import Path
ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / 'export-commun'))
from commun import *

ARDOISE, NOIR = (31, 34, 45), .53            # le corps noir est une teinte de l'ardoise
bpy.ops.wm.open_mainfile(filepath=str(ICI.parent / 'mue-v2.blend'))
O = bpy.data.objects
ECH, PIVOT = O['Suspension'].scale.x, V((0, 0, 1.62))
def place(p): return (V(p) - PIVOT) * ECH    # repère d'export : origine au point d'accroche
def cles(nom): return [[v.co.copy() for v in k.data] for k in O[nom].data.shape_keys.key_blocks[:3]]
COTES = {'G': -1, 'D': 1}
POINTS = ('racine', 'bas', 'pointe', 'haut')
ailes, charnieres = {}, {}
for c, d in COTES.items():
    for j in range(3):
        k = cles('Aile %s%d' % (c, j + 1))
        for e in k:                           # arête = 53 % racine + 47 % pointe, avancée de 0,165
            assert (e[4] - (e[0].lerp(e[2], .47) + V((0, -.165, 0)))).length < 1e-5
            assert (e[5] - e[4] - V((0, .318, 0))).length < 1e-5
        ailes[c, j] = [[e[i] for i in range(4)] for e in k]
        charnieres[c, j] = V((d * .105, 0, -.17))
antennes = {}
for c in COTES:
    a = [cles('Antenne %s%d' % (c, i)) for i in range(3)]
    centre = lambda pts: sum(pts, V((0, 0, 0))) / 6
    antennes[c] = [[centre(a[0][k][:6])] + [centre(a[i][k][6:]) for i in range(3)] for k in range(3)]
RAYONS = [(.026, .061, .092, .002), (.025, .022, .017, .002)]

# --- Mouvement : formules de mue-v2.py -----------------------------------------------------
def pulse(f, debut, vitesse, amorti):
    t = max(0, f - debut)
    return sin(vitesse * t) * exp(-t / amorti)
def retard(c, j, k): return 2 * j + (k if c == 'D' else 0)
def morph(a):
    u = .085 * lisse(10, 15, a) - .061 * lisse(15, 20, a) + .976 * lisse(20, 39, a)
    u -= .115 * (lisse(55, 63, a) - lisse(63, 71, a))
    return u, .80 * lisse(64, 77, a) + .20 * lisse(69, 84, a)
def flexion_source(c, k, f):
    d = COTES[c]; t = f + (5 if d < 0 else 2) - k * 1.65
    return .16 * sin(.242 * t + d) + .55 * pulse(t, 13, .44, 11) - .89 * pulse(t, 31, .34, 15) + .85 * pulse(t, 74, .44, 16)
def etat_source(f):
    e = dict(balance=.016 * sin(.133 * f) + .087 * pulse(f, 24, .165, 21) - .113 * pulse(f, 70, .177, 23), ailes={}, antennes={}, faille=morph(f))
    for (c, j), _ in charnieres.items():
        d = COTES[c]; a = f - retard(c, j, 2)
        un, deux = pulse(a, 27, .295, 13), pulse(a, 72, .378, 16)
        frisson = pulse(a, 50, .62, 5) if d < 0 else 0
        repli = lisse(56, 64, a) - lisse(64, 71, a)
        lacet = .12 * un + .235 * deux - .12 * repli + .019 * sin(.22 * a) * lisse(20, 40, a)
        tangage = -.048 * un + .035 * frisson + .044 * deux - .021 * repli
        e['ailes'][c, j] = ((.065 * deux, d * tangage, d * lacet), morph(f - retard(c, j, 2.5)))
    for c in COTES:
        e['antennes'][c] = ([flexion_source(c, k, f) for k in range(4)], morph(f + (5 if c == 'G' else 2)))
    return e

def etat(balance, aile, flexion, uv):
    """État composé. aile(c, j) -> (angles, (u, v)) ; flexion(c, k) -> valeur ; uv -> antennes et faille."""
    return dict(balance=balance, faille=uv, ailes={k: aile(*k) for k in charnieres},
                antennes={c: ([flexion(c, k) for k in range(4)], uv) for c in COTES})
def cocon(i, n=104):
    w = 2 * pi / n
    return etat(.016 * sin(2 * w * i), lambda c, j: ((0, 0, 0), (0, 0)),
                lambda c, k: .16 * sin(4 * w * i - .4 * k + COTES[c]), (0, 0))
def signal(i):
    # Deux secousses d'antennes de la source, sans l'éveil des ailes. Deux petits sursauts du cocon.
    def sursaut(t): return .085 * lisse(10, 15, t) - .061 * lisse(15, 20, t) + .06 * (lisse(38, 43, t) - lisse(43, 48, t))
    return etat(.016 * sin(.133 * i), lambda c, j: ((0, 0, 0), (sursaut(9 + i - retard(c, j, 2.5)), 0)),
                lambda c, k: flexion_source(c, k, 8 + i), (sursaut(9 + i), 0))
def battement(i, n=60):
    w = 4 * pi / n                            # une ouverture-fermeture par seconde
    def aile(c, j):
        x, d = .6 * sin(w * i - .378 * retard(c, j, 2)), COTES[c]
        return (.065 * x, d * .044 * x, d * .235 * x), (0, 1)
    return etat(.02 * sin(w * i - 1), aile, lambda c, k: .16 * sin(w * i - .4 * k + COTES[c]), (0, 1))
def fermeture(i):
    def uv(a): return 1 - lisse(14, 34, a), 1 - lisse(2, 18, a)
    def aile(c, j):
        a, d = i - retard(c, j, 2.5), COTES[c]
        x = .25 * pulse(a, 28, .378, 7)
        return (.065 * x, d * .044 * x, d * (.235 * x - .12 * (lisse(0, 8, a) - lisse(8, 24, a)))), uv(a)
    return etat(-.05 * pulse(i, 12, .177, 14), aile,
                lambda c, k: .16 * sin(.242 * i - .4 * k + COTES[c]) + .4 * pulse(i - 1.65 * k, 16, .34, 9), uv(i))

# --- Squelette -----------------------------------------------------------------------------
def dirs(p): return [(p[1] - p[0]).normalized() if i == 0 else ((p[i] - p[i - 1]).normalized() + (p[i + 1] - p[i]).normalized()).normalized() for i in range(3)]
os = [('racine', None, V((0, 0, 0))), ('corps', 'racine', V((0, 0, 0)))]
for (c, j), e in ailes.items():
    os += [('aile%s%d_%s' % (c, j + 1, n), 'corps', place(e[0][i])) for i, n in enumerate(POINTS)]
for c in COTES:
    p = antennes[c][0]
    os += [('antenne%s_%s' % (c, n), 'corps', place(p[i])) for n, i in (('1a', 1), ('1b', 1), ('2a', 2), ('2b', 2), ('3', 3))]
REPOS_DIR = {c: dirs(antennes[c][0]) for c in COTES}

def poser(e):
    S = Q((1, 0, 0), e['balance'])
    def pos(p): return S @ place(p)
    m = {'racine': (Q(), V((0, 0, 0))), 'corps': (S, V((0, 0, 0)))}
    for (c, j), (angles, (u, v)) in e['ailes'].items():
        k, h = ailes[c, j], charnieres[c, j]
        E = M.Rotation(angles[2], 3, 'Z') @ M.Rotation(angles[1], 3, 'Y') @ M.Rotation(angles[0], 3, 'X')
        for i, n in enumerate(POINTS):
            p = k[0][i] + (k[1][i] - k[0][i]) * u * (1 - v) + (k[2][i] - k[0][i]) * v
            m['aile%s%d_%s' % (c, j + 1, n)] = (S @ E.to_quaternion(), pos(h + E @ (p - h)))
    for c, (flex, (u, v)) in e['antennes'].items():
        d, k, w = COTES[c], antennes[c], u * (1 - v)
        p = [k[0][i] + (k[1][i] - k[0][i]) * w + (k[2][i] - k[0][i]) * v +
             V((d * .106, -.073, -.089)) * ((i / 3) ** 1.4 * flex[i] if i else 0) for i in range(4)]
        dd = dirs(p)
        for i in (1, 2):
            r = RAYONS[0][i] + (RAYONS[1][i] - RAYONS[0][i]) * min(1, w + v)
            # Deux os qui tournent en sens inverse autour de l'antenne resserrent l'anneau de moitié-moitié.
            angle = acos(max(0, min(1, r / RAYONS[0][i])))
            swing = REPOS_DIR[c][i].rotation_difference(dd[i])
            for n, s in (('a', 1), ('b', -1)):
                m['antenne%s_%d%s' % (c, i, n)] = (S @ swing @ Q(REPOS_DIR[c][i], s * angle), pos(p[i]))
        m['antenne%s_3' % c] = (S.copy(), pos(p[3]))
    return vers_local(os, m)

# --- Maillages, au repos dans la forme du cocon ----------------------------------------------
class Piece:
    def __init__(self, nom, couleur): self.d = dict(nom=nom, couleur=couleur, verts=[], faces=[], poids=[], teinte=[])
    def add(self, verts, faces, poids, teinte=1):
        n = len(self.d['verts'])
        self.d['verts'] += [V(v) for v in verts]; self.d['poids'] += poids
        self.d['faces'] += [[i + n for i in f] for f in faces]
        self.d['teinte'] += teinte if isinstance(teinte, list) else [teinte] * len(faces)
corps = Piece('Mue_Corps', ARDOISE)
for n in ('Tarse', 'Tarse.001', 'Crochet', 'Crochet.001', 'Corps'):
    me = O[n].data
    corps.add([place(v.co) for v in me.vertices], [f.vertices[:] for f in me.polygons], [{'corps': 1}] * len(me.vertices), NOIR)
def w4(c, j, a, b, p, h):
    return {'aile%s%d_%s' % (c, j + 1, n): x for n, x in zip(POINTS, (a, b, p, h)) if x > 1e-6}
for (c, j), e in ailes.items():
    o = O['Aile %s%d' % (c, j + 1)].data
    base = [v.co for v in o.shape_keys.key_blocks[0].data]
    corps.add([place(v) for v in base], [f.vertices[:] for f in o.polygons],
              [w4(c, j, 1, 0, 0, 0), w4(c, j, 0, 1, 0, 0), w4(c, j, 0, 0, 1, 0), w4(c, j, 0, 0, 0, 1)] + [w4(c, j, .53, 0, .47, 0)] * 2,
              [1 if f.material_index else NOIR for f in o.polygons])
for c in COTES:
    p, verts, poids, faces, x = antennes[c][0], [], [], [], None
    for i in range(3):
        d = REPOS_DIR[c][i]
        x = d.orthogonal() if x is None else x - d * x.dot(d)
        x.normalize(); y = d.cross(x)
        verts += [place(p[i] + RAYONS[0][i] * (x * math.cos(t * pi / 3) + y * math.sin(t * pi / 3))) for t in range(6)]
        poids += [{'corps': 1} if i == 0 else {'antenne%s_%da' % (c, i): .5, 'antenne%s_%db' % (c, i): .5}] * 6
        if i: faces += [((i - 1) * 6 + t, (i - 1) * 6 + (t + 1) % 6, i * 6 + (t + 1) % 6, i * 6 + t) for t in range(6)]
    verts.append(place(p[3])); poids.append({'antenne%s_3' % c: 1})
    faces += [(12 + t, 12 + (t + 1) % 6, 18) for t in range(6)] + [tuple(range(5, -1, -1))]
    corps.add(verts, faces, poids)

# Marques ivoire : même formule at(t, q) que mue.py, écrite en poids d'os.
def marque(piece, c, j, points, avance, triangles):
    face, dos, poids = [], [], []
    for t, q in points:
        s = t / .47 if t <= .47 else (t - .47) / .53
        a, p, y = (1 - .47 * s, .47 * s, -.165 * s) if t <= .47 else (.53 * (1 - s), .47 + .53 * s, -.165 * (1 - s))
        r = 1 - abs(q)
        w = w4(c, j, a * r, max(0, -q), p * r, max(0, q))
        base = sum((ailes[c, j][0][POINTS.index(n.split('_')[1])] * k for n, k in w.items()), V((0, 0, 0)))
        face.append(place(base + V((0, y * r - avance, 0)))); dos.append(place(base + V((0, y * r + .02, 0)))); poids.append(w)
    n = len(points)
    bord = [(i, (i + 1) % 4) for i in range(4)]
    faces = triangles + [tuple(n + i for i in f[::-1]) for f in triangles] + [(b, a, a + n, b + n) for a, b in bord]
    piece.add(face + dos, faces, poids * 2)
EVENTAIL = [(i, (i + 1) % 4, 4) for i in range(4)]
fentes, regard, faille = Piece('Mue_Fentes', IVOIRE), Piece('Mue_Regard', IVOIRE), Piece('Mue_Faille', IVOIRE)
for c in COTES:
    for j in range(3): marque(fentes, c, j, [(.125, 0), (.47, -.112), (.76, 0), (.47, .115), (.47, 0)], .009, EVENTAIL)
    marque(regard, c, 0, [(.11, 0), (.39, -.07), (.475, 0), (.41, .058), (.32, 0)], .009, EVENTAIL)
    marque(regard, c, 0, [(.20, .005), (.26, .018), (.325, .28), (.279, .255)], .015, [(0, 1, 2, 3)])
    marque(regard, c, 0, [(.443, .16), (.487, .116), (.527, .175), (.48, .225)], .015, [(0, 1, 2, 3)])
me = O['Faille'].data
pts = [v.co.copy() for v in me.shape_keys.key_blocks[0].data]
fs = [f.vertices[:] for f in me.polygons]
aretes = [(f[i], f[(i + 1) % len(f)]) for f in fs for i in range(len(f))]
bord = [(a, b) for a, b in aretes if (b, a) not in aretes]
faille.add([place(p) for p in pts] + [place(p + V((0, .03, 0))) for p in pts],
           fs + [tuple(i + 6 for i in f[::-1]) for f in fs] + [(b, a, a + 6, b + 6) for a, b in bord], [{'corps': 1}] * 12)
pieces = [p.d for p in (corps, fentes, regard, faille)]
for p in pieces[1:]: del p['teinte']

# --- Séquences ---------------------------------------------------------------------------------
def visibles(etats):
    v = {'Mue_Faille': [], 'Mue_Regard': [], 'Mue_Fentes': [], 'Cocon': [], 'Ouvert': []}
    for e in etats:
        u, w = e['faille']; v['Mue_Faille'].append(1 - min(1, max(0, u * (1 - w) + w)))
        v['Mue_Regard'].append(sum(lisse(.1, .95, u * (1 - w)) for u, w in (e['ailes'][c, 0][1] for c in COTES)) / 2)
        v['Mue_Fentes'].append(sum(x[1][1] for x in e['ailes'].values()) / 6)
        v['Ouvert'].append(float(v['Mue_Fentes'][-1] >= .5)); v['Cocon'].append(1 - v['Ouvert'][-1])
    return v
sequences = dict(Cocoon=[cocon(i) for i in range(105)], Tremble=[signal(i) for i in range(46)],
                 Open=[etat_source(20 + i) for i in range(89)], Flap=[battement(i) for i in range(61)],
                 Close=[fermeture(i) for i in range(46)])
clips = {n: dict(images=[poser(e) for e in s], boucle=n in ('Cocoon', 'Flap'), visibles=visibles(s)) for n, s in sequences.items()}
im = {n: c['images'] for n, c in clips.items()}
im['Tremble'] = raccorder(im['Tremble'], debut=im['Cocoon'][0])
im['Open'] = raccorder(im['Open'], debut=im['Tremble'][-1], fin=im['Flap'][0])
im['Close'] = raccorder(im['Close'], debut=im['Flap'][0], fin=im['Cocoon'][0])
for n in clips: clips[n]['images'] = im[n]
clips['Open']['reperes'] = dict(awake=29, spread=44, open=70)

# --- Repli en pièces natives : corps commun, puis un groupe pour le cocon et un pour l'ouverture ---
B, G = Blocs(), {}
T = tuple(round(x * NOIR) for x in ARDOISE)
def bloc(groupe, nom, a, b, l, p, couleur=T, matiere='SmoothPlastic', face=V((0, -1, 0))):
    B.boite(nom, 'corps', place(a), place(b), l * ECH, p * ECH, couleur, matiere, face)
    if groupe: G[nom] = groupe
bloc('', 'Corps', (0, -.17, -.75), (0, .02, 1.05), .36, .36)
for c, d in COTES.items():
    bloc('', 'Crochet' + c, (d * .1, .05, .8), (d * .34, 0, 1.62), .09, .09)
    bloc('Cocon', 'Elytre' + c, V((d * .2, -.16, -.62)), V((d * .11, -.1, 1.35)), .32, .34, ARDOISE)
    for k, g in ((0, 'Cocon'), (2, 'Ouvert')):
        q = antennes[c][k]
        for i in range(3): bloc(g, 'Antenne%s%s%d' % (g, c, i), q[i], q[i + 1], *([(.09, .13, .1), (.04, .04, .03)][k // 2][i],) * 2, ARDOISE)
    for j in range(3):
        a, b, p, h = ailes[c, j][2]
        mid = a.lerp(p, .47)
        haut = (h - b).length * .62
        normale = (p - a).cross(h - b); normale = normale if normale.y < 0 else -normale
        bloc('Ouvert', 'Aile%s%d' % (c, j + 1), a.lerp(p, .08), a.lerp(p, .88), haut, .14, T, face=normale)
        bloc('Ouvert', 'Fente%s%d' % (c, j + 1), a.lerp(p, .14) + V((0, -.08, 0)), a.lerp(p, .74) + V((0, -.08, 0)), .07, .05, IVOIRE, 'Neon', normale)
bloc('Cocon', 'Faille', (0, -.36, -.6), (0, -.3, .78), .06, .06, IVOIRE, 'Neon')
B.ecrire(ICI / 'MueBlocs.luau', 'Mue', G)
exporter('Mue', os, pieces, clips, ICI, tol_rot=math.radians(.6), tol_pos=.006)
