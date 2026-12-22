"""Outils communs aux exports Roblox du Veilleur, du Lest et de la Mue (Blender 5.3).

Repères
  Source Blender : Z vers le haut, la créature regarde vers -Y, 1 unité = 1 stud.
  Roblox         : Y vers le haut, la créature regarde vers -Z.  (x, y, z) -> (-x, z, y)
Tous les os exportés ont une orientation de repos nulle dans le repère Roblox : les valeurs
locales de Blender, du FBX et de Bone.Transform sont donc les mêmes nombres.
"""
import bpy, bmesh, math, re
from pathlib import Path
from mathutils import Vector as V, Quaternion as Q, Matrix as M

IPS = 30
IVOIRE = (226, 196, 146)          # ivoire commun proposé, loin du blanc pur de la Faucheuse
REPERE = M(((-1, 0, 0), (0, 0, 1), (0, 1, 0)))

def rbx(v): return V((-v.x, v.z, v.y))
def rbxq(q): return Q((q.w, -q.x, q.z, q.y))
def lisse(a, z, t):
    u = max(0, min(1, (t - a) / (z - a)))
    return u * u * (3 - 2 * u)

# --- Squelette et poses -----------------------------------------------------------------
# os     : liste ordonnée (nom, parent ou None, position de repos dans le repère source)
# monde  : {os: (rotation depuis le repos, position)} dans le repère source
# locaux : {os: (translation, rotation)} dans le repère Roblox, égal à Bone.Transform

def vers_local(os, monde):
    sortie = {}
    repos = {n: p for n, _, p in os}
    for n, parent, r in os:
        d, p = monde[n]
        if parent:
            dp, pp = monde[parent]
            inv = dp.inverted()
            sortie[n] = (rbx(inv @ (p - pp) - (r - repos[parent])), rbxq(inv @ d))
        else:
            sortie[n] = (rbx(p - r), rbxq(d))
    return sortie

def vers_monde(os, locaux):
    """Même calcul que Roblox : parent * position de repos * Transform. Repère Roblox."""
    sortie = {}
    repos = {n: rbx(p) for n, _, p in os}
    for n, parent, _ in os:
        t, q = locaux[n]
        if parent:
            dp, pp = sortie[parent]
            sortie[n] = (dp @ q, pp + dp @ (repos[n] - repos[parent] + t))
        else:
            sortie[n] = (q.copy(), repos[n] + t)
    return sortie

def melanger(a, b, k):
    r = {}
    for n in a:
        qa, qb = a[n][1], b[n][1].copy()
        if qa.dot(qb) < 0: qb.negate()
        r[n] = (a[n][0].lerp(b[n][0], k), qa.slerp(qb, k))
    return r

def raccorder(images, debut=None, fin=None, n=8):
    """Rejoint en douceur la première et la dernière pose voulues."""
    images = list(images)
    if debut:
        for i in range(n): images[i] = melanger(debut, images[i], lisse(0, n, i))
    if fin:
        for i in range(n): images[-1 - i] = melanger(fin, images[-1 - i], lisse(0, n, i))
    return images

# --- Construction de la scène d'export --------------------------------------------------
def construire(nom, os, pieces):
    """pieces : dict(nom, verts, faces, poids=[{os: w}], couleur RVB 0-255, lisse=[bool], teinte=[0-1])."""
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s = bpy.context.scene
    s.render.fps = IPS
    data = bpy.data.armatures.new(nom + '_Squelette')
    rig = bpy.data.objects.new(nom + '_Squelette', data)
    s.collection.objects.link(rig)
    bpy.context.view_layer.objects.active = rig
    bpy.ops.object.mode_set(mode='EDIT')
    for n, parent, p in os:
        e = data.edit_bones.new(n)
        e.head = (0, 0, 0); e.tail = (0, 0, .25)
        e.matrix = M.Translation(p) @ REPERE.to_4x4()
        if parent: e.parent = data.edit_bones[parent]
    bpy.ops.object.mode_set(mode='OBJECT')
    for b in data.bones:
        ecart = b.matrix_local.to_3x3() - REPERE
        assert max(abs(x) for r in ecart for x in r) < 1e-5, b.name
    for piece in pieces:
        me = bpy.data.meshes.new(piece['nom'])
        me.from_pydata(piece['verts'], [], piece['faces'])
        mat = bpy.data.materials.new(piece['nom'] + '_Mat')
        mat.diffuse_color = (*[lineaire(c) for c in piece['couleur']], 1)
        bs = mat.node_tree.nodes.get('Principled BSDF')
        bs.inputs['Base Color'].default_value = mat.diffuse_color
        me.materials.append(mat)
        for i, f in enumerate(me.polygons):
            f.use_smooth = bool(piece.get('lisse') and piece['lisse'][i])
        if piece.get('teinte'):
            couche = me.color_attributes.new('Teinte', 'BYTE_COLOR', 'CORNER')
            for f in me.polygons:
                k = piece['teinte'][f.index]
                for l in f.loop_indices: couche.data[l].color_srgb = (k, k, k, 1)
        ob = bpy.data.objects.new(piece['nom'], me)
        s.collection.objects.link(ob)
        noms = sorted({n for w in piece['poids'] for n in w}, key=[o[0] for o in os].index)
        groupes = {n: ob.vertex_groups.new(name=n) for n in noms}
        for i, w in enumerate(piece['poids']):
            assert 0 < len(w) <= 4 and abs(sum(w.values()) - 1) < 1e-4, (piece['nom'], i, w)
            for n, k in w.items(): groupes[n].add([i], k, 'REPLACE')
        bm = bmesh.new(); bm.from_mesh(me)
        assert all(len(e.link_faces) == 2 for e in bm.edges), piece['nom'] + ' : surface ouverte'
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
        bmesh.ops.triangulate(bm, faces=bm.faces)
        bm.to_mesh(me); bm.free()
        ob.parent = rig
        ob.modifiers.new('Squelette', 'ARMATURE').object = rig
    influents = {n for p in pieces for w in p['poids'] for n in w}
    assert {n for n, *_ in os} - influents == {os[0][0]}, 'Seule la racine peut rester sans influence'
    return rig

def lineaire(c):
    c /= 255
    return c / 12.92 if c <= .04045 else ((c + .055) / 1.055) ** 2.4

def fbx(chemin, animation):
    # Réglages de la documentation Roblox : FBX Unit Scale, Z Forward, Y Up, sans Leaf Bones.
    bpy.ops.export_scene.fbx(filepath=str(chemin), object_types={'ARMATURE', 'MESH'},
        apply_unit_scale=True, apply_scale_options='FBX_SCALE_UNITS', axis_forward='Z', axis_up='Y',
        use_mesh_modifiers=False, mesh_smooth_type='OFF', colors_type='SRGB', add_leaf_bones=False,
        use_armature_deform_only=False, bake_anim=animation, bake_anim_use_all_actions=False,
        bake_anim_use_nla_strips=False, bake_anim_use_all_bones=True,
        bake_anim_force_startend_keying=True, bake_anim_step=1, bake_anim_simplify_factor=0,
        path_mode='STRIP')

def exporter(nom, os, pieces, clips, dossier, **tolerances):
    """clips : {nom: dict(images=[locaux], boucle, reperes={nom: image}, visibles={piece: [0-1]})}"""
    dossier = Path(dossier)
    (dossier / 'animations').mkdir(parents=True, exist_ok=True)
    rig = construire(nom, os, pieces)
    s = bpy.context.scene
    fbx(dossier / (nom + '.fbx'), False)
    for p in rig.pose.bones: p.rotation_mode = 'QUATERNION'
    for titre, clip in clips.items():
        rig.animation_data_clear()
        precedent = {}
        for f, image in enumerate(clip['images']):
            for p in rig.pose.bones:
                t, q = image[p.name]
                q = q.copy()
                if p.name in precedent and q.dot(precedent[p.name]) < 0: q.negate()
                precedent[p.name] = q
                p.location, p.rotation_quaternion = t, q
                p.keyframe_insert('location', frame=f); p.keyframe_insert('rotation_quaternion', frame=f)
        rig.animation_data.action.name = nom + '_' + titre
        s.name = nom + '_' + titre
        s.frame_start, s.frame_end = 0, len(clip['images']) - 1
        fbx(dossier / 'animations' / (nom + '_' + titre + '.fbx'), True)
    ecrire_poses(dossier / (nom + 'Poses.luau'), nom, os, clips, **tolerances)
    for p in pieces: print('PIECE', p['nom'], sum(len(f) - 2 for f in p['faces']))
    print('TOTAL', sum(len(f) - 2 for p in pieces for f in p['faces']), 'triangles', len(os), 'os')

# --- Modules Luau -----------------------------------------------------------------------
def reduire(valeurs, ecart, tol):
    """Garde le moins d'images possible pour que l'interpolation reste sous la tolérance."""
    garde = {0, len(valeurs) - 1}
    pile = [(0, len(valeurs) - 1)]
    while pile:
        a, z = pile.pop()
        pire, ou = 0, None
        for i in range(a + 1, z):
            e = ecart(valeurs[a], valeurs[z], (i - a) / (z - a), valeurs[i])
            if e > pire: pire, ou = e, i
        if pire > tol:
            garde.add(ou); pile += [(a, ou), (ou, z)]
    return sorted(garde)

def ecart_rot(a, z, k, v):
    z = z.copy()
    if a.dot(z) < 0: z.negate()
    m = a.slerp(z, k)
    if m.dot(v) < 0: m.negate()
    return 4 * math.asin(min(1, (m - v).magnitude / 2))

def nombre(x, d=3):
    t = ('%.*f' % (d, x)).rstrip('0').rstrip('.')
    return '0' if t in ('-0', '') else t

def ecrire_poses(chemin, nom, os, clips, tol_rot=math.radians(.25), tol_pos=.003):
    l = ['--!strict', '-- Fichier généré par export.py. Ne pas modifier à la main.',
         '-- Repère Roblox, en studs, face vers -Z. Orientation de repos nulle pour tous les os.',
         '-- rot = {image, x, y, z, w, ...} en dix-millièmes ; pos = {image, x, y, z, ...} en millièmes de stud.',
         '-- Une piste absente vaut l’identité. Valeurs égales à Bone.Transform. Lecture : LecteurPoses.luau.',
         'return {', '\tname = "%s",' % nom, '\tfps = %d,' % IPS, '\tbones = {']
    for n, parent, p in os:
        p = rbx(p)
        l.append('\t\t{ name = "%s", parent = "%s", x = %s, y = %s, z = %s },' % (n, parent or '', *[nombre(x, 4) for x in p]))
    l += ['\t},', '\tclips = {']
    for titre, c in clips.items():
        im = c['images']
        l += ['\t\t%s = {' % titre, '\t\t\tlength = %s,' % nombre((len(im) - 1) / IPS, 4),
              '\t\t\tloop = %s,' % str(c['boucle']).lower(),
              '\t\t\tmarkers = { %s },' % ', '.join('%s = %s' % (k, nombre(f / IPS, 4)) for k, f in c.get('reperes', {}).items())]
        if c.get('visibles'):
            l.append('\t\t\tvisible = {')
            for p, vs in c['visibles'].items():
                g = reduire(vs, lambda a, z, k, v: abs(a + (z - a) * k - v), .02)
                l.append('\t\t\t\t%s = { %s },' % (p, ', '.join('%d, %d' % (i, round(vs[i] * 100)) for i in g)))
            l.append('\t\t\t},')
        for cle in ('rot', 'pos'):
            l.append('\t\t\t%s = {' % cle)
            for n, *_ in os:
                vals = [x[n][1 if cle == 'rot' else 0] for x in im]
                if cle == 'rot':
                    if max(ecart_rot(Q(), Q(), 0, v) for v in vals) < 1e-4: continue
                    g = reduire(vals, ecart_rot, tol_rot)
                    d = ['%d,%d,%d,%d,%d' % (i, *[round(x * 1e4) for x in (vals[i].x, vals[i].y, vals[i].z, vals[i].w)]) for i in g]
                else:
                    if max(v.length for v in vals) < 5e-4: continue
                    g = reduire(vals, lambda a, z, k, v: (a.lerp(z, k) - v).length, tol_pos)
                    d = ['%d,%d,%d,%d' % (i, *[round(x * 1e3) for x in vals[i]]) for i in g]
                l.append('\t\t\t\t%s = {%s},' % (n, ','.join(d)))
            l.append('\t\t\t},')
        l.append('\t\t},')
    l += ['\t},', '}', '']
    texte = '\n'.join(l)
    assert len(texte) < 200000, 'Trop long pour un ModuleScript'
    chemin.write_text(texte, encoding='utf-8', newline='\n')
    print('LUAU', chemin.name, len(texte), 'caractères')

class Blocs(list):
    """Repli en pièces natives. Positions au repos, repère source ; l'os sert à suivre les poses."""
    def boite(self, nom, os, a, b, largeur, profondeur, couleur, matiere='SmoothPlastic', face=V((0, -1, 0))):
        a, b = V(a), V(b)
        y = (b - a).normalized()
        z = (-V(face) + y * V(face).dot(y))          # axe Z du bloc, à l'opposé de la face avant
        z = z.normalized() if z.length > .05 else y.orthogonal().normalized()
        x = y.cross(z)
        r = M((rbx(x), rbx(y), rbx(z))).transposed().to_quaternion()
        self.append(dict(name=nom, bone=os, size=(largeur, (b - a).length, profondeur), pos=rbx((a + b) / 2), rot=r,
                         color=couleur, material=matiere))
    def ecrire(self, chemin, nom, cache=None):
        l = ['--!strict', '-- Fichier généré par export.py. Repli de %s en pièces natives (%d blocs).' % (nom, len(self)),
             '-- Repère Roblox, en studs, au repos. rot = quaternion x, y, z, w. bone = os suivi par le bloc.', 'return {']
        for b in self:
            q = b['rot']
            l.append('\t{ name = "%s", bone = "%s", size = { %s }, pos = { %s }, rot = { %s }, color = { %s }, material = "%s"%s },' % (
                b['name'], b['bone'], ', '.join(nombre(x) for x in b['size']), ', '.join(nombre(x) for x in b['pos']),
                ', '.join(nombre(x, 4) for x in (q.x, q.y, q.z, q.w)), ', '.join(map(str, b['color'])), b['material'],
                ', group = "%s"' % cache[b['name']] if cache and b['name'] in cache else ''))
        chemin.write_text('\n'.join(l + ['}', '']), encoding='utf-8', newline='\n')
        print('BLOCS', len(self))

def lire_luau(chemin):
    """Relit les tables écrites ci-dessus, sans passer par les valeurs de l'export."""
    t = re.sub(r'--[^\n]*', '', Path(chemin).read_text(encoding='utf-8'))
    jetons = re.findall(r'"[^"]*"|[{}=,]|-?\d+\.?\d*|\w+', t[t.index('return') + 6:])
    pos = 0
    def valeur():
        nonlocal pos
        j = jetons[pos]; pos += 1
        if j != '{':
            if j[0] == '"': return j[1:-1]
            if j in ('true', 'false'): return j == 'true'
            return float(j)
        liste, table = [], {}
        while jetons[pos] != '}':
            if jetons[pos + 1] == '=':
                cle = jetons[pos]; pos += 2
                table[cle] = valeur()
            else: liste.append(valeur())
            if jetons[pos] == ',': pos += 1
        pos += 1
        return table or liste
    return valeur()

def pose_luau(donnees, titre, image):
    """Pose locale interpolée comme dans LecteurPoses.luau."""
    c = donnees['clips'][titre]
    def piste(d, largeur):
        n = len(d) // largeur
        i = 0
        while i < n - 2 and d[(i + 1) * largeur] <= image: i += 1
        a, z = d[i * largeur:(i + 1) * largeur], d[min(i + 1, n - 1) * largeur:(min(i + 1, n - 1) + 1) * largeur]
        k = 0 if z[0] == a[0] else max(0, min(1, (image - a[0]) / (z[0] - a[0])))
        return a[1:], z[1:], k
    r = {}
    for b in donnees['bones']:
        t, q = V((0, 0, 0)), Q()
        if b['name'] in c['pos']:
            a, z, k = piste(c['pos'][b['name']], 4); t = V(a).lerp(V(z), k) / 1000
        if b['name'] in c['rot']:
            a, z, k = piste(c['rot'][b['name']], 5)
            a, z = [Q((v[3], v[0], v[1], v[2])).normalized() for v in (a, z)]
            if a.dot(z) < 0: z.negate()
            q = a.slerp(z, k)
        r[b['name']] = (t, q)
    return r
