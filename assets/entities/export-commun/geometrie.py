"""Géométrie compacte des trois entités, pour les fabriquer au lancement sans envoyer d'asset.

E:/Blender/blender.exe -b --factory-startup --python-exit-code 1 -P assets/entities/export-commun/geometrie.py

Lit les FBX déjà contrôlés (export/<Nom>.fbx) et n'écrit que <Nom>Geometry.luau, à côté de chacun.
Chaque module contient un texte base64 : données compressées en Zstandard, dans cet ordre (petit-boutiste).
  pour chaque pièce : positions x, y, z (u16, écart en zigzag avec le sommet précédent, en pas de PAS stud),
  puis coins des triangles (u16, écart en zigzag avec le coin précédent), poids de chaque sommet (u8, numéro dans
  weights) et couleur de chaque triangle (u8, numéro dans zones ; +128 = facette plate).
  Les u16 sont rangés en deux plans : tous les octets faibles, puis tous les octets forts.
"""
import base64, struct, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from verif import *
import zstandard

RACINE = Path(__file__).resolve().parent.parent
PAS = .005          # studs ; l’erreur d’arrondi reste sous trois millièmes de stud
MATIERES = {'Anneau': 'Neon', 'Fente': 'Neon', 'Fentes': 'Neon', 'Regard': 'Neon', 'Faille': 'Neon',
            'Crochet': 'Metal', 'Frette': 'Metal'}
BRAS = ('bras', 'avantBras', 'main', 'doigt')

def zone_mue(os_, teinte):
    """Couleurs réglées en jeu (MueDefinitions.View), par partie du corps."""
    if any(o.startswith('antenne') for o in os_): return 'Antenna'
    if any(o.startswith('aile') for o in os_): return 'Shell' if teinte > .9 else 'Wing'
    return 'Body'

def zone_lest(os_, teinte): return 'T%d' % round(teinte * 100)

ENTITES = (('Veilleur', 'veilleur/v2.1', None), ('Lest', 'lest/v3', zone_lest), ('Mue', 'mue/v2', zone_mue))

def srgb(x): return 12.92 * x if x <= .0031308 else 1.055 * x ** (1 / 2.4) - .055

def lire(nom, dossier, zone):
    """[(pièce, matière, sommets, poids, triangles, zones, plats)] en repère Roblox."""
    rig, objets = importer(dossier / (nom + '.fbx'))
    repos = {b.name: rbx((rig.matrix_world @ b.matrix_local).translation) for b in rig.data.bones}
    pieces = []
    for o in objets:
        me, mw = o.data, o.matrix_world
        pos = [rbx(mw @ v.co) for v in me.vertices]
        poids = []
        for v in me.vertices:
            w = {o.vertex_groups[g.group].name: g.weight for g in v.groups if g.weight > 1e-4}
            s = sum(w.values()); poids.append({n: x / s for n, x in w.items()})
        couche = me.color_attributes['Teinte'].data if 'Teinte' in me.color_attributes else None
        tris, zones, plats = [], [], []
        for f in me.polygons:
            t = tuple(f.vertices); assert len(t) == 3
            os_ = {n for i in t for n in poids[i]}
            teinte = srgb(couche[f.loop_start].color[0]) if couche else 1
            plat = all(me.corner_normals[l].vector.angle(f.normal, 0) < .02 for l in f.loop_indices)
            tris.append(t); plats.append(plat); zones.append(zone(os_, teinte) if zone and couche else 'Tout')
        fin = o.name.split('_')[1]
        base = dict(nom=o.name, matiere=MATIERES.get(fin, 'SmoothPlastic'), pos=pos, poids=poids)
        if o.name == 'Lest_Corps':
            # Le bras devient une pièce : sa couleur est réglée à part en jeu. Aucun triangle n'est partagé.
            bras = [all(n.startswith(BRAS) for i in t for n in poids[i]) for t in tris]
            assert all(b or not any(n.startswith(BRAS) for i in t for n in poids[i]) for b, t in zip(bras, tris))
            for n, garde in (('Lest_Corps', False), ('Lest_Main', True)):
                pieces.append(dict(base, nom=n, tris=[t for t, b in zip(tris, bras) if b == garde],
                                   zones=[z for z, b in zip(zones, bras) if b == garde], plats=[p for p, b in zip(plats, bras) if b == garde]))
        else: pieces.append(dict(base, tris=tris, zones=zones, plats=plats))
    # Câbles du bras : quand le bras s'allonge vers la cheville, chaque segment s'étire au lieu de s'ouvrir au coude.
    # Deux os ajoutés tiennent le bout de chaque segment ; au repos, rien ne change.
    suivre = {}
    for p in pieces:
        if p['nom'] != 'Lest_Main': continue
        for seg, bout in (('bras', 'avantBras'), ('avantBras', 'main')):
            a, d = repos[seg], repos[bout] - repos[seg]
            for i, w in enumerate(p['poids']):
                if list(w) != [seg]: continue
                k = max(0, min(1, (p['pos'][i] - a).dot(d) / d.length_squared))
                p['poids'][i] = {n: x for n, x in ((seg, 1 - k), (seg + 'Bout', k)) if x > .004}
            suivre[seg + 'Bout'] = (seg, bout)
    for p in pieces:            # sommets utiles seulement, dans l'ordre d'origine
        utiles = sorted({i for t in p['tris'] for i in t}); neuf = {i: k for k, i in enumerate(utiles)}
        p['pos'] = [p['pos'][i] for i in utiles]; p['poids'] = [p['poids'][i] for i in utiles]
        p['tris'] = [tuple(neuf[i] for i in t) for t in p['tris']]
    return pieces, repos, suivre

def zigzag(x): return x * 2 if x >= 0 else -x * 2 - 1

def u16(valeurs):
    r, avant = [], 0
    for v in valeurs: r.append(zigzag(v - avant)); avant = v
    assert not r or max(r) < 65536
    return bytes(x & 255 for x in r) + bytes(x >> 8 for x in r)

def ecrire(nom, dossier, pieces, suivre):
    flux, entete, tables = b'', [], []
    for p in pieces:
        # Poids arrondis au cinquantième : au plus 256 mélanges par pièce.
        cles, num = [], []
        for w in p['poids']:
            q = {n: round(x * 50) for n, x in w.items()}
            q[max(q, key=q.get)] += 50 - sum(q.values())
            c = tuple(sorted((n, x) for n, x in q.items() if x))
            if c not in cles: cles.append(c)
            num.append(cles.index(c))
        zones = sorted(set(p['zones']))
        assert len(cles) <= 256 and len(zones) < 128
        n = [[round(v[a] / PAS) for v in p['pos']] for a in range(3)]
        for a in range(3): flux += u16(n[a])
        flux += u16([i for t in p['tris'] for i in t])
        flux += bytes(num) + bytes(zones.index(z) + 128 * f for z, f in zip(p['zones'], p['plats']))
        entete.append('\t\t{ name = "%s", material = "%s", vertices = %d, triangles = %d, zones = { %s },\n\t\t\tweights = { %s } },' % (
            p['nom'], p['matiere'], len(p['pos']), len(p['tris']), ', '.join('"%s"' % z for z in zones),
            ', '.join('"%s"' % ' '.join('%s %d' % x for x in c) for c in cles)))
        p['num'] = num
        print('PIÈCE', p['nom'], len(p['pos']), 'sommets', len(p['tris']), 'triangles', len(cles), 'mélanges', zones, 'facettes plates', sum(p['plats']))
    z = zstandard.ZstdCompressor(level=22).compress(flux)
    b = base64.b64encode(z).decode()
    adler = zlib_adler(b.encode())
    t = ['--!strict', '-- Fichier généré par export-commun/geometrie.py. Ne pas modifier à la main.',
         '-- Repère Roblox, en studs, face vers -Z. Décodage : EntityMeshes.luau. adler contrôle le texte data.', 'return {', '\tname = "%s",' % nom,
         '\tstep = %s,' % PAS, '\tbytes = %d,' % len(flux), '\tadler = %d,' % adler,
         '\tfollow = {%s},' % ', '.join(' %s = { "%s", "%s" }' % (k, *v) for k, v in suivre.items()).ljust(1), '\tparts = {', *entete, '\t},',
         '\tdata = "%s",' % b, '}', '']
    texte = '\n'.join(t)
    assert len(texte) < 200000
    (dossier / (nom + 'Geometry.luau')).write_text(texte, encoding='utf-8', newline='\n')
    print('LUAU', nom, 'brut', len(flux), 'compressé', len(z), 'base64', len(b), 'module', len(texte))

def zlib_adler(b):
    import zlib; return zlib.adler32(b)

if __name__ == '__main__':
    for nom, dossier, zone in ENTITES:
        d = RACINE / dossier / 'export'
        pieces, repos, suivre = lire(nom, d, zone)
        ecrire(nom, d, pieces, suivre)
        tous = [v for p in pieces for v in p['pos']]
        print('DIMENSIONS', nom, [round(max(v[a] for v in tous) - min(v[a] for v in tous), 3) for a in range(3)],
              'triangles', sum(len(p['tris']) for p in pieces))
