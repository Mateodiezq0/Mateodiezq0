"""Blender kit for the illustrated model: flat colours, ink lines and an axonometric camera.

World axes on the sheet: x goes right and slightly up, y goes left and up, z goes up.
Every render is transparent, so the same drawing works on a light and on a dark page.
"""
import json
import math
import os
import random
import sys

import bpy
from mathutils import Matrix, Vector

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ARGS = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
SAMPLES = int(ARGS[0]) if ARGS else 64
SCALE = float(ARGS[1]) if len(ARGS) > 1 else 1.0
OUT = os.environ.get("MODEL_OUT", os.path.join(ROOT, "render", "raw"))
TURN, TILT = math.radians(30), math.radians(33)

# Structure is orange, electricity is teal, machines are yellow, furniture is blue.
INK, BLACK = "#2a3135", "#111518"
WHITE, PAPER, PALE = "#f4f3ec", "#e9e4d0", "#cfd5d4"
GREY, SLATE, COAL = "#9aa5a8", "#66747b", "#465158"
ORANGE, YELLOW, BLUE, TEAL, SCREEN = "#dd6530", "#e6bd3c", "#5d8cad", "#3fae9f", "#163c42"
WOOD, KRAFT, GREEN, BOARD = "#c99f63", "#cda66f", "#6f9a5c", "#86aea2"
_mats, _state = {}, {}


def linear(c):
    v = [int(c[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    return tuple(q / 12.92 if q <= .04045 else ((q + .055) / 1.055) ** 2.4 for q in v)


def paint(color, flat=False, alpha=1):
    """A matt colour. flat ignores the light, for silhouettes and lit screens."""
    key = (color, flat, alpha)
    if key in _mats:
        return _mats[key]
    m = bpy.data.materials.new(color)
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    s = nt.nodes.new("ShaderNodeEmission" if flat else "ShaderNodeBsdfDiffuse")
    s.inputs["Color"].default_value = (*linear(color), 1)
    if alpha < 1:
        t, mix = nt.nodes.new("ShaderNodeBsdfTransparent"), nt.nodes.new("ShaderNodeMixShader")
        mix.inputs[0].default_value = alpha
        nt.links.new(t.outputs[0], mix.inputs[1])
        nt.links.new(s.outputs[0], mix.inputs[2])
        s = mix
    nt.links.new(s.outputs[0], out.inputs[0])
    _mats[key] = m
    return m


def scene(name):
    """An empty sheet, 840 wide. fit() frames it once the set is built."""
    bpy.ops.wm.read_factory_settings(use_empty=True)
    _mats.clear()
    _state.clear()
    _state.update(name=name, w=840, h=420, wide=20, info={})
    sc = bpy.context.scene
    sc.world = bpy.data.worlds.new("w")
    sc.world.use_nodes = True
    bg = sc.world.node_tree.nodes["Background"]
    bg.inputs[0].default_value, bg.inputs[1].default_value = (*linear("#eef2f4"), 1), .74
    plain = bpy.data.collections.new("no lines")
    sc.collection.children.link(plain)
    _state["plain"] = plain
    sun = bpy.data.lights.new("sun", "SUN")
    sun.energy, sun.angle, sun.color = 1.75, math.radians(9), linear("#fff6e4")
    ob = bpy.data.objects.new("sun", sun)
    ob.rotation_euler = (-Vector((-.55, -.42, 1.25))).to_track_quat("-Z", "Y").to_euler()
    sc.collection.objects.link(ob)
    cam = bpy.data.cameras.new("c")
    cam.type, cam.clip_end = "ORTHO", 400
    ob = bpy.data.objects.new("c", cam)
    away = Vector((-math.sin(TURN) * math.cos(TILT), -math.cos(TURN) * math.cos(TILT), math.sin(TILT)))
    ob.rotation_euler = (-away).to_track_quat("-Z", "Y").to_euler()
    sc.collection.objects.link(ob)
    sc.camera = ob
    r = sc.render
    r.engine, r.film_transparent = "CYCLES", True
    prefs = bpy.context.preferences.addons["cycles"].preferences
    for kind in ("OPTIX", "CUDA"):
        try:
            prefs.compute_device_type = kind
            prefs.get_devices()
            for d in prefs.devices:
                d.use = d.type == kind
            sc.cycles.device = "GPU"
            break
        except TypeError:
            continue
    sc.cycles.samples, sc.cycles.use_denoising, sc.cycles.max_bounces = SAMPLES, True, 4
    sc.cycles.denoising_use_gpu = True
    sc.view_settings.view_transform = "Standard"
    r.image_settings.file_format, r.image_settings.color_mode = "PNG", "RGBA"
    r.use_freestyle = True
    r.line_thickness_mode, r.line_thickness = "ABSOLUTE", 1.0
    fs = bpy.context.view_layer.freestyle_settings
    fs.crease_angle = math.radians(140)
    ls = fs.linesets[0] if fs.linesets else fs.linesets.new("ink")
    ls.select_silhouette = ls.select_border = ls.select_crease = True
    ls.select_by_collection, ls.collection, ls.collection_negation = True, plain, "EXCLUSIVE"
    st = ls.linestyle or bpy.data.linestyles.new("ink")
    ls.linestyle = st
    st.color, st.thickness, st.alpha = linear(INK), 2.1 * SCALE, .92
    bpy.context.view_layer.update()
    return sc


# ── shapes ────────────────────────────────────────────────────────────────

def link(ob, lines=True):
    (bpy.context.scene.collection if lines else _state["plain"]).objects.link(ob)
    return ob


def mesh(verts, faces, m, smooth=False, lines=True):
    me = bpy.data.meshes.new("m")
    me.from_pydata(verts, [], faces)
    me.update()
    me.materials.append(m)
    if smooth:
        me.polygons.foreach_set("use_smooth", [True] * len(me.polygons))
    return link(bpy.data.objects.new("m", me), lines)


def box(x, y, z, w, d, h, color, lines=True, flat=False, bevel=0):
    m = color if not isinstance(color, str) else paint(color, flat)
    v = [(x + i * w, y + j * d, z + k * h) for k in (0, 1) for j in (0, 1) for i in (0, 1)]
    ob = mesh(v, [(0, 2, 3, 1), (4, 5, 7, 6), (0, 1, 5, 4), (2, 6, 7, 3), (0, 4, 6, 2), (1, 3, 7, 5)], m, lines=lines)
    if bevel:
        b = ob.modifiers.new("b", "BEVEL")
        b.width, b.segments = bevel, 4
    return ob


def prism(points, z, h, color, lines=True, flat=False):
    """A flat outline (x, y) raised by h."""
    k = len(points)
    v = [(*p, z) for p in points] + [(*p, z + h) for p in points]
    f = [tuple(reversed(range(k))), tuple(range(k, 2 * k))] + [(i, (i + 1) % k, k + (i + 1) % k, k + i) for i in range(k)]
    return mesh(v, f, paint(color, flat), lines=lines)


def tube(a, b, r, color, sides=16, r2=None, lines=True, flat=False):
    a, b = Vector(a), Vector(b)
    q = (b - a).to_track_quat("Z", "Y").to_matrix()
    r2 = r if r2 is None else r2
    ring = [Vector((math.cos(t), math.sin(t), 0)) for t in (2 * math.pi * i / sides for i in range(sides))]
    v = [a + q @ (p * r) for p in ring] + [b + q @ (p * r2) for p in ring]
    f = [(i, (i + 1) % sides, sides + (i + 1) % sides, sides + i) for i in range(sides)]
    f += [tuple(reversed(range(sides))), tuple(range(sides, 2 * sides))]
    ob = mesh(v, f, paint(color, flat), lines=lines)
    ob.data.polygons.foreach_set("use_smooth", [i < sides for i in range(len(f))])
    return ob


def ball(c, r, color, sx=1, sy=1, sz=1, rot=None, lines=True, flat=False, top=False):
    """An ellipsoid; top keeps only the upper half."""
    n, k = 24, 14
    v = [(0, 0, 1)] + [(math.sin(math.pi * i / k) * math.cos(2 * math.pi * j / n),
                        math.sin(math.pi * i / k) * math.sin(2 * math.pi * j / n),
                        math.cos(math.pi * i / k)) for i in range(1, k // 2 + 1 if top else k) for j in range(n)]
    f = [(0, 1 + j, 1 + (j + 1) % n) for j in range(n)]
    f += [(1 + i * n + j, 1 + (i + 1) * n + j, 1 + (i + 1) * n + (j + 1) % n, 1 + i * n + (j + 1) % n)
          for i in range((k // 2 if top else k - 1) - 1) for j in range(n)]
    if top:
        f.append(tuple(reversed(range(1 + (k // 2 - 1) * n, 1 + k // 2 * n))))
    else:
        v.append((0, 0, -1))
        e = len(v) - 1
        f += [(e, 1 + (k - 2) * n + (j + 1) % n, 1 + (k - 2) * n + j) for j in range(n)]
    ob = mesh(v, f, paint(color, flat), True, lines)
    ob.scale, ob.location = (r * sx, r * sy, r * sz), c
    if rot:
        ob.rotation_euler = rot
    return ob


def bar(points, r, color, lines=True, flat=False):
    """A round bar through a list of points."""
    cu = bpy.data.curves.new("bar", "CURVE")
    cu.dimensions, cu.bevel_depth, cu.bevel_resolution, cu.use_fill_caps = "3D", r, 3, True
    s = cu.splines.new("POLY")
    s.points.add(len(points) - 1)
    for p, q in zip(s.points, points):
        p.co = (*q, 1)
    ob = link(bpy.data.objects.new("bar", cu), lines)
    cu.materials.append(paint(color, flat))
    return ob


def text(s, loc, size, color, rot=(0, 0, 0), align="CENTER", bold=.0):
    cu = bpy.data.curves.new("t", "FONT")
    cu.font = bpy.data.fonts.load(os.path.join(ROOT, "fonts", "routed-gothic.ttf"), check_existing=True)
    cu.body, cu.size, cu.extrude, cu.align_x, cu.align_y, cu.offset = s, size, .004, align, "CENTER", bold
    ob = link(bpy.data.objects.new("t", cu), False)
    ob.location, ob.rotation_euler = loc, rot
    cu.materials.append(paint(color, True))
    return ob


def moved(draw, loc, turn=0, scale=1):
    """Draw something around the origin and put it in place."""
    before = set(bpy.data.objects)
    draw()
    new = [o for o in bpy.data.objects if o not in before]
    bpy.context.view_layer.update()
    M = Matrix.Translation(loc) @ Matrix.Rotation(turn, 4, "Z") @ Matrix.Scale(scale, 4)
    for o in new:
        o.matrix_world = M @ o.matrix_world
    return new


# ── the crew: black figures in hard hats ──────────────────────────────────

def person(x, y, z=0, h=1.75, face="x", pose="stand", hat=YELLOW, step=0.0):
    """face is where they look: x, -x, y, -y or an angle. step runs from -1 to 1 for walking."""
    turn = {"x": 0, "y": math.pi / 2, "-x": math.pi, "-y": -math.pi / 2}.get(face, face)

    def draw():
        K = dict(color=BLACK, lines=False, flat=True)
        sit = pose == "sit"
        hip = .46 if sit else .47
        for side in (-1, 1):
            s = side * step * .17
            if sit:
                tube((0, side * .055, hip), (.21, side * .06, hip), .056, **K)
                tube((.21, side * .06, hip), (.23, side * .06, .02), .048, **K)
            else:
                tube((0, side * .055, hip), (s, side * .06, .02), .060, r2=.046, **K)
                ball((s + .02, side * .06, .02), .05, sx=1.4, sz=.6, **K)
            hand = {"stand": (.03 - s * .8, side * .155, .42), "carry": (.24, side * .10, .60), "sit": (.27, side * .10, .60),
                    "up": (.05, side * .15, 1.08), "point": (.34, side * .10, .84) if side < 0 else (.02, side * .155, .42),
                    "lever": (.26, side * .07, .74)}[pose]
            sh = (0, side * .125, .76)
            el = tuple((a + b) / 2 + c for a, b, c in zip(sh, hand, (-.03, side * .035, -.02)))
            tube(sh, el, .040, **K)
            tube(el, hand, .037, **K)
            for p, r in ((sh, .05), (el, .039), (hand, .042)):
                ball(p, r, **K)
        tube((0, 0, hip - .01), (0, 0, .76), .118, r2=.140, **K)
        ball((0, 0, .765), .140, sz=.42, **K)
        ball((0, 0, hip), .118, sz=.5, **K)
        ball((.005, 0, .945), .122, **K)
        if hat:
            ball((-.012, 0, .995), .118, hat, sz=.88, top=True, lines=False)
            tube((.012, 0, .985), (.012, 0, 1.004), .142, hat, 24, lines=False)
    return moved(draw, (x, y, z), turn, h)


def desk(x, y, z=0, face="-y", w=1.5):
    """A drawing-office desk with a terminal. Whoever sits at it looks towards `face`."""
    def draw():
        box(0, -w / 2, .70, .72, w, .06, PAPER)
        box(.04, -w / 2 + .04, 0, .64, .42, .70, BLUE)
        for q in range(3):
            box(.0, -w / 2 + .08, .10 + q * .20, .045, .34, .16, "#7ba6c4")
        box(.62, w / 2 - .10, 0, .06, .06, .70, COAL)
        box(.06, w / 2 - .10, 0, .06, .06, .70, COAL)
        box(.30, .02, .76, .34, .50, .40, "#d9d3bd")
        box(.285, .07, .82, .02, .40, .29, SCREEN, flat=True)
        box(.08, .06, .76, .16, .40, .03, "#d9d3bd")
        for q in range(4):
            box(.16, -w / 2 + .12, .76 + q * .035, .28, .22, .033, (WHITE, YELLOW, WHITE, ORANGE)[q])
    return moved(draw, (x, y, z), {"x": 0, "y": math.pi / 2, "-x": math.pi, "-y": -math.pi / 2}[face])


def crate(x, y, z, w, d, h):
    box(x, y, z, w, d, h, KRAFT)
    box(x + w * .40, y - .004, z, w * .2, d + .008, h + .004, "#e6cda0", lines=False)


def conveyor(x, y, z, length, width, legs=True, color=SLATE):
    """A belt that runs along x."""
    box(x, y, z - .22, length, width, .20, PALE)
    box(x + .02, y + .10, z - .02, length - .04, width - .20, .02, color)
    for q in (y, y + width - .09):
        box(x, q, z - .22, length, .09, .27, "#dfe3e0")
        box(x, q - .003, z - .04, length, .096, .05, YELLOW, lines=False)
    if legs:
        k = max(2, round(length / 1.6))
        for i in range(k):
            for q in (y + .06, y + width - .16):
                box(x + .15 + i * (length - .42) / (k - 1), q, 0, .12, .10, z - .22, COAL)


# ── output ────────────────────────────────────────────────────────────────

def project(p):
    """World point to sheet coordinates."""
    from bpy_extras.object_utils import world_to_camera_view
    sc = bpy.context.scene
    q = world_to_camera_view(sc, sc.camera, Vector(p))
    return [round(q.x * _state["w"], 2), round((1 - q.y) * _state["h"], 2)]


def ground(low=-.3, level=0.0, size=200):
    """Two floors that only show shadows: one under the whole set, one for the layers that move on it."""
    for key, z in (("low", low), ("level", level)):
        ob = box(-size, -size, z - .01, 2 * size, 2 * size, .01, PALE, lines=False)
        ob.is_shadow_catcher = True
        _state[key] = ob


def slab(x, y, w, d, color="#dfe3df", joint="#c3cbca", edge=GREY, z=0, thick=.28, tile=1.0):
    """A tiled floor with a thick edge."""
    box(x, y, z - thick, w, d, thick - .02, edge)
    box(x + .06, y + .06, z - .02, w - .12, d - .12, .02, color)
    for i in range(1, math.ceil(w / tile)):
        box(x + i * tile, y + .06, z, .018, d - .12, .002, joint, lines=False)
    for i in range(1, math.ceil(d / tile)):
        box(x + .06, y + i * tile, z, w - .12, .018, .002, joint, lines=False)


def fit(left=22, right=22, top=22, bottom=22):
    """Frame everything built so far, with margins in sheet units."""
    sc = bpy.context.scene
    bpy.context.view_layer.update()
    R, U, back = (Vector(c) for c in sc.camera.matrix_world.to_3x3().transposed())
    us, vs = [], []
    for o in bpy.data.objects:
        if o.type in ("MESH", "CURVE", "FONT") and not o.is_shadow_catcher:
            for c in o.bound_box:
                q = o.matrix_world @ Vector(c)
                us.append(q.dot(R))
                vs.append(q.dot(U))
    k = (840 - left - right) / (max(us) - min(us))
    h = round((max(vs) - min(vs)) * k + top + bottom)
    sc.camera.location = R * (min(us) + (420 - left) / k) + U * (max(vs) + (top - h / 2) / k) + back * 120
    sc.camera.data.ortho_scale = 840 / k
    sc.render.resolution_x, sc.render.resolution_y = round(1680 * SCALE), round(h * 2 * SCALE)
    bpy.context.view_layer.update()
    _state.update(h=h, wide=840 / k)


def note(**values):
    _state["info"].update(values)


def frame(objects):
    """Render just the rectangle that some objects and their shadows cover."""
    sc = bpy.context.scene
    bpy.context.view_layer.update()
    points = []
    for o in objects:
        for c in o.bound_box:
            x, y, z = o.matrix_world @ Vector(c)
            points += [(x, y, z), (x + .44 * z + .35, y + .34 * z + .35, 0), (x - .35, y - .35, 0)]
    us, vs = zip(*(project(p) for p in points))
    r, w, h = sc.render, _state["w"], _state["h"]
    r.border_min_x, r.border_max_x = max(0, min(us) / w - .02), min(1, max(us) / w + .02)
    r.border_min_y, r.border_max_y = max(0, 1 - max(vs) / h - .02), min(1, 1 - min(vs) / h + .02)


def shoot(name, only=None, hide=(), shadow=True):
    """Render the whole scene, or only some objects with their shadow on the floor."""
    path = os.path.join(OUT, name + ".png")
    if os.environ.get("RESUME") and os.path.exists(path):
        return
    sc = bpy.context.scene
    sc.render.use_border, sc.render.use_crop_to_border = only is not None, False
    if only is not None:
        frame([o for o in only if o.type in ("MESH", "CURVE", "FONT")])
    was = {o: o.hide_render for o in bpy.data.objects}
    low, level = _state["low"], _state["level"]
    for o in bpy.data.objects:
        if o.type in ("MESH", "CURVE", "FONT") and o not in (low, level):
            o.hide_render = was[o] or o in hide or (only is not None and o not in only)
    low.hide_render, level.hide_render = only is not None, only is None or not shadow
    plain = _state["plain"].objects
    sc.render.use_freestyle = only is None or any(o.name not in plain for o in only)
    sc.render.filepath = path
    bpy.ops.render.render(write_still=True)
    for o, v in was.items():
        o.hide_render = v
    print("RENDERED", name)


def everything():
    return set(bpy.data.objects)


def drop(objects):
    for o in objects:
        bpy.data.objects.remove(o)


def save():
    os.makedirs(OUT, exist_ok=True)
    k = _state["w"] / _state["wide"]
    ex = [round(k * math.cos(TURN), 4), round(-k * math.sin(TURN) * math.sin(TILT), 4)]
    ey = [round(-k * math.sin(TURN), 4), round(-k * math.cos(TURN) * math.sin(TILT), 4)]
    axes = dict(w=_state["w"], h=_state["h"], o=project((0, 0, 0)), x=ex, y=ey, z=[0, round(-k * math.cos(TILT), 4)])
    with open(os.path.join(OUT, _state["name"] + ".json"), "w") as f:
        json.dump(axes | _state["info"], f)
