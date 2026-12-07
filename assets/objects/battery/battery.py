"""LAST STOP - asset `battery` (phase 9). Regenerer :
  "C:\\Program Files\\Blender Foundation\\Blender 5.3\\blender.exe" --background --factory-startup --python assets/objects/battery/battery.py
Unite Blender = 1 stud. Pivot = centre de la base (Z = 0 en bas), face avant = -Y Blender (Roblox : -Z apres import, a verifier).
Construit de zero (aucun modele telecharge). Une seule matiere : palette de couleurs 256x128 (texture integree au FBX)."""
import bpy, bmesh, os, math, sys
from mathutils import Vector

# scene vide (la scene d'usine contient un cube, une camera et une lumiere)
for _o in list(bpy.data.objects):
    bpy.data.objects.remove(_o, do_unlink=True)

NAME = "battery"
OUT = os.path.dirname(os.path.abspath(__file__))
FBX_FORWARD, FBX_UP = "Z", "Y"   # reglages Roblox (docs : Z forward, Y up)

# --- Palette (sRGB 0-255) : bleu nuit / gris acier / jaune sodium / rouge danger ; jamais de blanc pur ---
PALETTE = [
    (54, 64, 88),     # 0 bleu nuit acier (corps)
    (112, 120, 130),  # 1 gris acier
    (235, 180, 50),   # 2 jaune sodium
    (28, 30, 36),     # 3 noir (borne -, patins)
    (200, 195, 182),  # 4 gris pale chaud (signes)
    (190, 40, 40),    # 5 rouge danger (borne +)
    (60, 66, 80),     # 6 acier sombre (couvercle)
    (40, 48, 70),
]
COLS, ROWS, CELL = 4, 2, 64

def srgb_to_lin(c):
    c /= 255.0
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4

def make_palette():
    w, h = COLS * CELL, ROWS * CELL
    img = bpy.data.images.new(NAME + "-palette", w, h, alpha=False)
    px = [0.0] * (w * h * 4)
    for y in range(h):
        for x in range(w):
            r, g, b = PALETTE[(y // CELL) * COLS + (x // CELL)]
            i = (y * w + x) * 4
            px[i:i + 4] = (srgb_to_lin(r), srgb_to_lin(g), srgb_to_lin(b), 1.0)
    img.pixels = px
    img.filepath_raw = os.path.join(OUT, NAME + "-palette.png")
    img.file_format = "PNG"
    img.save()
    return img

def cell_uv(i):
    return ((i % COLS + 0.5) / COLS, (i // COLS + 0.5) / ROWS)

bm = bmesh.new()
uv_layer = bm.loops.layers.uv.new("UVMap")

done = bm.faces.layers.int.new("done")

def paint_new(color):
    """Peint toutes les faces pas encore peintes (celles que l'operation vient de creer)."""
    u, v = cell_uv(color)
    for f in bm.faces:
        if f[done] == 0:
            f[done] = 1
            for l in f.loops:
                l[uv_layer].uv = (u, v)

def box(cx, cy, z0, sx, sy, sz, color, bevel=0.0):
    """Boite centree en (cx, cy), de z0 a z0+sz, tailles sx/sy/sz."""
    res = bmesh.ops.create_cube(bm, size=1.0)
    verts = res["verts"]
    for v in verts:
        v.co = Vector((cx + v.co.x * sx, cy + v.co.y * sy, z0 + (v.co.z + 0.5) * sz))
    if bevel > 0:
        edges = list({e for v in verts for e in v.link_edges})
        bmesh.ops.bevel(bm, geom=edges, offset=bevel, segments=2, affect="EDGES")
    paint_new(color)

def cyl(cx, cy, z0, r, h, color, segs=8):
    res = bmesh.ops.create_cone(bm, cap_ends=True, cap_tris=False, segments=segs, radius1=r, radius2=r, depth=h)
    for v in res["verts"]:
        v.co = Vector((cx + v.co.x, cy + v.co.y, z0 + h / 2 + v.co.z))
    paint_new(color)

def cyl_y(cx, y0, cz, r, length, color, segs=8):
    """Cylindre horizontal le long de Y, de y0 a y0 + length."""
    res = bmesh.ops.create_cone(bm, cap_ends=True, cap_tris=False, segments=segs, radius1=r, radius2=r, depth=length)
    for v in res["verts"]:
        v.co = Vector((cx + v.co.x, y0 + length / 2 + v.co.z, cz + v.co.y))
    paint_new(color)

def front_poly(points, y0, thick, color):
    """Polygone (x, z) pose sur la face avant a y = y0, extrude de `thick` vers -Y."""
    vs = [bm.verts.new((x, y0, z)) for x, z in points]
    f = bm.faces.new(vs)
    ext = bmesh.ops.extrude_face_region(bm, geom=[f])
    top = [e for e in ext["geom"] if isinstance(e, bmesh.types.BMVert)]
    bmesh.ops.translate(bm, vec=(0, -thick, 0), verts=top)
    paint_new(color)

def extruded_poly(points, z0, height, color):
    vs = [bm.verts.new((x, y, z0)) for x, y in points]
    f = bm.faces.new(vs)
    ext = bmesh.ops.extrude_face_region(bm, geom=[f])
    top = [e for e in ext["geom"] if isinstance(e, bmesh.types.BMVert)]
    bmesh.ops.translate(bm, vec=(0, 0, height), verts=top)
    paint_new(color)

BODY, STEEL, SODIUM, BLACK, PALE, RED, DSTEEL = 0, 1, 2, 3, 4, 5, 6
# batterie de traction ferroviaire : bac acier, caisse nervuree, couvercle boulonne, bornes a cosses et cables
box(0, 0, 0.0, 2.0, 1.30, 0.14, DSTEEL, 0.03)
box(0, 0, 0.14, 1.90, 1.22, 1.28, BODY, 0.05)
box(0, 0, 1.42, 1.96, 1.28, 0.06, STEEL, 0.015)
box(0, 0, 1.48, 1.80, 1.12, 0.10, DSTEEL, 0.03)
# nervures verticales (avant et arriere) en acier
for sy in (-1, 1):
    for x in (-0.8, -0.55, 0.55, 0.8):
        box(x, sy * 0.625, 0.22, 0.1, 0.03, 1.14, STEEL)
# plaque jaune sodium au centre de la face avant, eclair noir en relief
box(0, -0.625, 0.48, 0.84, 0.03, 0.62, SODIUM)
bolt = [(0.10, 0.28), (-0.12, -0.02), (0.02, -0.02), (-0.10, -0.28), (0.14, 0.04), (0.0, 0.04)]
front_poly([(x * 0.95, 0.79 + z * 0.95) for x, z in bolt], -0.64, 0.01, BLACK)
# poignees de levage sur les petits cotes (x = +-1.0 au maximum)
for sx in (-1, 1):
    for y in (-0.25, 0.25):
        box(sx * 0.975, y, 0.5, 0.05, 0.10, 0.44, STEEL, 0.01)
    box(sx * 0.99, 0, 0.5, 0.02, 0.6, 0.12, STEEL)
    box(sx * 0.99, 0, 0.82, 0.02, 0.6, 0.12, STEEL)
# deux grosses bornes sur embases : + rouge (-X), - acier clair (+X), avec cables epais et cosses
for x, col in ((-0.65, RED), (0.65, STEEL)):
    cyl(x, 0.1, 1.58, 0.26, 0.05, DSTEEL, 12)
    cyl(x, 0.1, 1.63, 0.19, 0.12, col)
cyl_y(-0.65, 0.1, 1.67, 0.07, 0.4, RED)
cyl_y(0.65, 0.1, 1.67, 0.07, 0.4, BLACK)
for x in (-0.65, 0.65):
    box(x, 0.5, 1.6, 0.2, 0.08, 0.15, STEEL, 0.01)
# signes en relief devant les bornes : + et -
box(-0.65, -0.36, 1.58, 0.34, 0.08, 0.03, PALE)
box(-0.65, -0.36, 1.58, 0.08, 0.34, 0.03, PALE)
box(0.65, -0.36, 1.58, 0.34, 0.08, 0.03, PALE)
# 3 bouchons d'elements entre les bornes
for x in (-0.2, 0.0, 0.2):
    cyl(x, 0.1, 1.58, 0.09, 0.05, STEEL)

bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
big = [f for f in bm.faces if len(f.verts) > 4]
if big:
    bmesh.ops.triangulate(bm, faces=big)
tris = sum(len(f.verts) - 2 for f in bm.faces)

mesh = bpy.data.meshes.new(NAME)
bm.to_mesh(mesh)
bm.free()
obj = bpy.data.objects.new(NAME, mesh)
bpy.context.scene.collection.objects.link(obj)
for p in mesh.polygons:
    p.use_smooth = False

# matiere : palette
img = make_palette()
mat = bpy.data.materials.new(NAME + "-mat")
mat.use_nodes = True
nt = mat.node_tree
bsdf = nt.nodes["Principled BSDF"]
tex = nt.nodes.new("ShaderNodeTexImage")
tex.image = img
tex.interpolation = "Closest"
nt.links.new(tex.outputs["Color"], bsdf.inputs["Base Color"])
bsdf.inputs["Roughness"].default_value = 0.6
mesh.materials.append(mat)

# dimensions
xs = [v.co.x for v in mesh.vertices]; ys = [v.co.y for v in mesh.vertices]; zs = [v.co.z for v in mesh.vertices]
dim = (max(xs) - min(xs), max(ys) - min(ys), max(zs) - min(zs))
print("=== %s : %d triangles, %d sommets ===" % (NAME, tris, len(mesh.vertices)))
print("Dimensions studs (X largeur, Y profondeur, Z hauteur) : %.2f x %.2f x %.2f" % dim)
print("Dimensions Roblox (X, Y hauteur, Z) : %.2f x %.2f x %.2f ; z min = %.3f" % (dim[0], dim[2], dim[1], min(zs)))
print("Centre base X/Y : %.3f / %.3f" % ((max(xs) + min(xs)) / 2, (max(ys) + min(ys)) / 2))

# export FBX
bpy.ops.object.select_all(action="DESELECT")
obj.select_set(True)
bpy.context.view_layer.objects.active = obj
fbx = os.path.join(OUT, NAME + ".fbx")
bpy.ops.export_scene.fbx(
    filepath=fbx, use_selection=True, apply_scale_options="FBX_SCALE_UNITS",
    axis_forward=FBX_FORWARD, axis_up=FBX_UP, add_leaf_bones=False, bake_anim=False,
    path_mode="COPY", embed_textures=True, mesh_smooth_type="FACE", object_types={"MESH"})
print("FBX :", fbx, os.path.getsize(fbx), "octets")

# rendus d'apercu
scene = bpy.context.scene
for eng in ("BLENDER_EEVEE", "BLENDER_EEVEE_NEXT", "BLENDER_WORKBENCH"):
    try:
        scene.render.engine = eng
        break
    except TypeError:
        continue
print("Moteur de rendu :", scene.render.engine)
scene.render.resolution_x, scene.render.resolution_y = 900, 700
scene.render.film_transparent = False
world = bpy.data.worlds.new("w"); world.use_nodes = True
world.node_tree.nodes["Background"].inputs[0].default_value = (0.035, 0.038, 0.048, 1)
world.node_tree.nodes["Background"].inputs[1].default_value = 1.0
scene.world = world
def add_light(name, kind, loc, energy, color=(1, 1, 1)):
    d = bpy.data.lights.new(name, kind); d.energy = energy; d.color = color
    o = bpy.data.objects.new(name, d); o.location = loc
    scene.collection.objects.link(o)
    o.rotation_euler = (Vector((0, 0, 0.85)) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
add_light("key", "AREA", (3.5, -4.2, 5.0), 700, (1.0, 0.86, 0.65)); bpy.data.lights["key"].size = 3
add_light("fill", "AREA", (-4.5, -2.0, 2.2), 240, (0.55, 0.65, 1.0)); bpy.data.lights["fill"].size = 3
add_light("rim", "AREA", (-1.5, 5.0, 3.5), 400, (0.8, 0.85, 1.0)); bpy.data.lights["rim"].size = 3
cam_d = bpy.data.cameras.new("cam"); cam_d.lens = 50
cam = bpy.data.objects.new("cam", cam_d); scene.collection.objects.link(cam); scene.camera = cam
for tag, loc in (("avant", (3.6, -4.6, 3.0)), ("arriere", (-3.6, 4.6, 3.0))):
    cam.location = loc
    cam.rotation_euler = (Vector((0, 0, 0.85)) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
    scene.render.filepath = os.path.join(OUT, "%s_apercu_%s.png" % (NAME, tag))
    bpy.ops.render.render(write_still=True)
    print("Apercu :", scene.render.filepath)
