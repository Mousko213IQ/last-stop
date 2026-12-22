"""Contrôles communs : relecture des FBX dans un Blender vide, comparaison à la source, planche."""
from commun import *
from mathutils.bvhtree import BVHTree

def evaluer(objets, origine=V((0, 0, 0))):
    """Maillages évalués, en repère Roblox : [(nom, sommets, faces, clair)]."""
    dg = bpy.context.evaluated_depsgraph_get()
    r = []
    for o in objets:
        e = o.evaluated_get(dg); me = e.to_mesh(); mw = e.matrix_world.copy()
        if len({tuple(round(x, 2) for x in mw @ v.co) for v in me.vertices}) < 3: continue   # marque repliée sur un point
        for clair in (False, True):
            faces = [tuple(f.vertices) for f in me.polygons if est_clair(o, f) == clair]
            if faces: r.append((o.name, [rbx(mw @ v.co - origine) for v in me.vertices], faces, clair))
        e.to_mesh_clear()
    return r

def est_clair(o, f):
    m = o.material_slots[f.material_index].material if o.material_slots else None
    return bool(m) and any(k in m.name for k in ('Anneau', 'Fente', 'Ivoire', 'Regard', 'Faille'))

def importer(chemin):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.context.scene.render.fps = IPS
    bpy.ops.import_scene.fbx(filepath=str(chemin))
    rig = [o for o in bpy.data.objects if o.type == 'ARMATURE']
    assert len(rig) == 1
    return rig[0], sorted([o for o in bpy.data.objects if o.type == 'MESH'], key=lambda o: o.name)

def triangles(me):
    me.calc_loop_triangles(); return len(me.loop_triangles)

def echelle_brute(chemin):
    """Nombres écrits dans le FBX, sans l'aide de l'importeur Blender."""
    from io_scene_fbx import parse_fbx
    racine, _ = parse_fbx.parse(str(chemin))
    def tous(e, nom):
        for x in e.elems:
            if x is None: continue
            if x.id == nom: yield x
            yield from tous(x, nom)
    reglages = {p.props[0].decode(): p.props[-1] for g in tous(racine, b'GlobalSettings') for p in tous(g, b'P')}
    echelles = [tuple(p.props[-3:]) for m in tous(racine, b'Model') for p in tous(m, b'P') if p.props[0] == b'Lcl Scaling']
    assert all(abs(x - 1) < 1e-5 for e in echelles for x in e), 'Échelle non unitaire dans le FBX'
    for vs in tous(racine, b'Vertices'): assert max(abs(x) for x in vs.props[0]) < 2000
    return reglages

def controler(nom, dossier, source, poses, os_attendus, limite=10000):
    """source : {(clip, image): maillages} mesuré dans le .blend. poses : {(clip, image): (titre, os)}."""
    dossier = Path(dossier)
    luau = lire_luau(dossier / (nom + 'Poses.luau'))
    os = [(b['name'], b['parent'] or None, rbx(V((b['x'], b['y'], b['z'])))) for b in luau['bones']]
    assert len(os) == os_attendus
    # Modèle au repos
    r = echelle_brute(dossier / (nom + '.fbx'))
    print('FBX brut : UnitScaleFactor', r['UnitScaleFactor'], 'UpAxis', r['UpAxis'], 'FrontAxis', r['FrontAxis'], r['FrontAxisSign'])
    rig, objets = importer(dossier / (nom + '.fbx'))
    assert not bpy.data.actions, 'Le modèle seul ne doit pas être animé'
    total = 0
    for o in objets:
        n = triangles(o.data); total += n
        assert n < 20000 and all(len(f.vertices) == 3 for f in o.data.polygons)
        inf = [len([g for g in v.groups if g.weight > 1e-6]) for v in o.data.vertices]
        assert 1 <= min(inf) and max(inf) <= 4
        bm = bmesh.new(); bm.from_mesh(o.data)
        bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=0)
        ouvert = sum(not e.is_manifold for e in bm.edges)
        vol = bm.calc_volume(signed=True); bm.free()
        assert ouvert == 0 and vol > 0, (o.name, ouvert, vol)
        print('MAILLAGE', o.name, n, 'tri', len(o.data.vertices), 'sommets', 'influences max', max(inf),
              'dimensions', [round(o.dimensions[i], 3) for i in (0, 2, 1)])
    print('TOTAL', total, 'triangles,', len(rig.data.bones), 'os')
    assert total < limite and {b.name for b in rig.data.bones} == {n for n, *_ in os}
    repos = {n: rbx(p) for n, _, p in os}
    for b in rig.data.bones:
        m = rig.matrix_world @ b.matrix_local
        assert (rbx(m.translation) - repos[b.name]).length < .001
        axes = [rbx(m.to_3x3().col[i]) for i in range(3)]
        assert all(abs(axes[i][j] - (i == j)) < 1e-3 for i in range(3) for j in range(3)), 'Os tourné au repos : ' + b.name
    # Chaque animation : FBX relu contre poses Luau, sur toutes les images
    vus, blocs = {}, {}
    donnees_blocs = lire_luau(dossier / (nom + 'Blocs.luau'))
    noms = {o[0] for o in os}
    assert all(b['bone'] in noms for b in donnees_blocs) and len({b['name'] for b in donnees_blocs}) == len(donnees_blocs)
    for titre, c in luau['clips'].items():
        chemin = dossier / 'animations' / ('%s_%s.fbx' % (nom, titre))
        echelle_brute(chemin)
        rig, objets = importer(chemin)
        assert len(bpy.data.actions) == 1 and sum(triangles(o.data) for o in objets) == total
        deb, fin = [int(round(x)) for x in bpy.data.actions[0].frame_range]
        assert fin - deb == round(c['length'] * IPS), (titre, deb, fin)
        pire_p = pire_r = 0
        premiere = None
        for i in range(fin - deb + 1):
            bpy.context.scene.frame_set(deb + i)
            m = vers_monde(os, pose_luau(luau, titre, i))
            actuel = {}
            for p in rig.pose.bones:
                w = rig.matrix_world @ p.matrix
                q, pos = m[p.name]
                actuel[p.name] = (rbx(w.translation), rbxq((w.to_3x3() @ REPERE).to_quaternion()))
                pire_p = max(pire_p, (actuel[p.name][0] - pos).length)
                pire_r = max(pire_r, ecart_rot(actuel[p.name][1], actuel[p.name][1], 0, q))
            premiere = premiere or actuel
            if (titre, i) in poses:
                affiche = lambda n: visible(luau, titre, i, n) > .5
                vus[titre, i] = evaluer([o for o in objets if affiche(o.name)])
                blocs[titre, i] = maillage_blocs([b for b in donnees_blocs if affiche(b.get('group', ''))], repos, m)
        boucle = max((premiere[n][0] - actuel[n][0]).length for n in actuel)
        if c['loop']: assert boucle < .005, (titre, 'boucle ouverte', boucle)
        print('ANIMATION %-12s %3d images %.3f s boucle=%s | Luau contre FBX : %.4f stud, %.2f° | début-fin %.4f stud' % (
            titre, fin - deb + 1, (fin - deb) / IPS, c['loop'], pire_p, math.degrees(pire_r), boucle))
        assert pire_p < .06 and pire_r < math.radians(1.5)
    # Surfaces : source contre FBX relu
    for cle in poses:
        for sens, a, b in (('source→export', source[cle], vus[cle]), ('export→source', vus[cle], source[cle])):
            arbre = BVHTree.FromPolygons(*fusion(b))
            mesures = sorted((arbre.find_nearest(v)[3], m[0]) for m in a for v in fusion([m], True)[0])
            d = [x for x, _ in mesures]
            print('ÉCART %-16s %-14s moyenne %.4f, 95 %% %.4f, maximum %.4f stud (%s)' % ('%s %d' % cle, sens, sum(d) / len(d), d[int(.95 * len(d))], *mesures[-1]))
        for titre, m in (('source', source[cle]), ('export', vus[cle])):
            vs = fusion(m, True)[0]
            print('   dimensions', titre, [round(max(v[i] for v in vs) - min(v[i] for v in vs), 3) for i in range(3)])
    return vus, blocs

def visible(luau, titre, image, nom):
    d = luau['clips'][titre].get('visible', {}).get(nom)
    if not d: return 1
    for (a, x), (z, y) in zip(zip(d[::2], d[1::2]), zip(d[2::2], d[3::2])):
        if a <= image <= z: return (x + (y - x) * (image - a) / (z - a)) / 100
    return d[1] / 100

def fusion(maillages, utiles=False):
    vs, fs = [], []
    for _, v, f, _ in maillages:
        if utiles:
            garde = sorted({i for x in f for i in x}); vs += [v[i] for i in garde]
        else:
            fs += [tuple(i + len(vs) for i in x) for x in f]; vs += v
    return vs, fs

def maillage_blocs(liste, repos, monde):
    r = []
    for b in liste:
        q, p = monde[b['bone']]
        rot = b['rot']; rot = Q((rot[3], *rot[:3]))
        d = V(b['size']) / 2
        vs = [p + q @ (V(b['pos']) - repos[b['bone']] + rot @ V((x * d.x, y * d.y, z * d.z)))
              for x in (-1, 1) for y in (-1, 1) for z in (-1, 1)]
        r.append((b['name'], vs, [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)], b['material'] == 'Neon'))
    return r

def planche(chemin, lignes, colonnes, cellule, direction=(-.5, -1, .22), pixels=420, centre=(0, 0, 0)):
    """lignes : [(titre, {cle: maillages})], colonnes : [(cle, titre)], cellule = (largeur, hauteur) en studs."""
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s = bpy.context.scene
    avant = -V(direction).normalized()
    droite = avant.cross(V((0, 0, 1))).normalized(); haut = droite.cross(avant)
    mats = []
    for n, c in (('sombre', (.3, .32, .37)), ('clair', [lineaire(x) for x in IVOIRE]), ('texte', (1, 1, 1))):
        m = bpy.data.materials.new(n); m.diffuse_color = (*c, 1); mats.append(m)
    L, H = cellule
    def texte(t, p):
        d = bpy.data.curves.new(t, 'FONT'); d.body = t; d.size = L * .05
        o = bpy.data.objects.new(t, d); s.collection.objects.link(o); d.materials.append(mats[2])
        o.matrix_world = M.Translation(p) @ M((droite, haut, -avant)).transposed().to_4x4()
    for j, (titre, donnees) in enumerate(lignes):
        for i, (cle, sous) in enumerate(colonnes):
            decal = droite * L * i - haut * H * j
            for nom, vs, fs, clair in donnees.get(cle, []):
                me = bpy.data.meshes.new(nom); me.from_pydata([rbx(v) - V(centre) + decal for v in vs], [], fs)
                me.materials.append(mats[clair]); s.collection.objects.link(bpy.data.objects.new(nom, me))
            texte('%s · %s' % (titre, sous), decal - droite * L * .47 + haut * H * .43 - avant * 20)
    cam = bpy.data.objects.new('Camera', bpy.data.cameras.new('Camera')); s.collection.objects.link(cam); s.camera = cam
    nl, nc = len(lignes), len(colonnes)
    cam.data.type = 'ORTHO'; cam.data.clip_end = 500
    s.render.resolution_x, s.render.resolution_y = int(pixels * nc), int(pixels * nl * H / L)
    cam.data.ortho_scale = max(L * nc, H * nl)
    cam.matrix_world = M.Translation(droite * L * (nc - 1) / 2 - haut * H * (nl - 1) / 2 - avant * 100) @ M((droite, haut, -avant)).transposed().to_4x4()
    s.render.engine = 'BLENDER_WORKBENCH'
    s.display.shading.light = 'STUDIO'; s.display.shading.color_type = 'MATERIAL'; s.display.shading.show_cavity = True
    s.world = bpy.data.worlds.new('Fond'); s.world.color = (.012, .015, .024); s.display.shading.background_type = 'WORLD'
    s.view_settings.view_transform = 'Standard'
    s.render.image_settings.file_format = 'JPEG'; s.render.image_settings.quality = 85; s.render.filepath = str(chemin)
    bpy.ops.render.render(write_still=True)
    print('PLANCHE', chemin)
