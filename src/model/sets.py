"""The sets. Each function builds one scene and renders its layers.

    blender -b --factory-startup -P src/model/sets.py -- 96 1 banner course ...
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *

UP = math.pi / 2


def walkers(name, z=0, ways=("go", "back"), frames=4, **look):
    """Drawings of somebody walking along x ("go") or coming back."""
    for way in ways:
        for q, step in enumerate((-1, 0, 1, 0)[:frames]):
            p = person(0, 0, z, face="x" if way == "go" else "-x", step=step, **look)
            shoot(f"{name}-{way}-{q}", only=p)
            drop(p)


def plant(x, y, z, s=1.0, cotton=False, seed=1):
    rnd = random.Random(seed)
    tube((x, y, z), (x, y, z + .34 * s), .17 * s, "#b5603d", r2=.22 * s)
    if cotton:
        tube((x, y, z + .3 * s), (x, y, z + 1.65 * s), .02 * s, "#7a5a3a", lines=False)
        for i in range(12):
            a, h = i * 2.4, (.62 + i * .092) * s
            q = (x + math.cos(a) * .32 * s, y + math.sin(a) * .32 * s, z + h + .1 * s)
            bar([(x, y, z + h), q], .012 * s, "#7a5a3a", lines=False)
            if i % 3 == 1:
                ball(q, .11 * s, GREEN, 1.3, 1, .4, (.3, .2, a))
            else:
                ball(q, .095 * s, WHITE)
    else:
        for i in range(13):
            a, t = i * 2.4 + rnd.random(), rnd.uniform(.3, 1)
            ball((x + math.cos(a) * .26 * t * s, y + math.sin(a) * .26 * t * s, z + (.95 - .4 * t) * s), .15 * s, GREEN, 1.4, .8, .5, (0, .5 * t, a))


def grain(x, y, z, a, s=1.0, color="#f3ead0"):
    return ball((x, y, z), .11 * s, color, 1, .38, .38, (0, 0, a), lines=s > .9)


def trophy(x, y, z, s, color):
    tube((x, y, z), (x, y, z + .10 * s), .20 * s, COAL, 28)
    tube((x, y, z + .10 * s), (x, y, z + .34 * s), .09 * s, color, 20, .04 * s)
    tube((x, y, z + .34 * s), (x, y, z + .84 * s), .09 * s, color, 28, .29 * s)
    tube((x, y, z + .842 * s), (x, y, z + .845 * s), .245 * s, "#8a6a1c" if color == YELLOW else GREY, 28, lines=False)
    for q in (-1, 1):
        bar([(x + q * .25 * s, y, z + .76 * s), (x + q * .40 * s, y, z + .72 * s), (x + q * .40 * s, y, z + .56 * s), (x + q * .17 * s, y, z + .46 * s)], .024 * s, color)


def screen(x, y, z, w, h):
    """A display on the back wall. Its picture is drawn later."""
    box(x - .07, y - .07, z - .07, w + .14, .07, h + .14, COAL)
    box(x, y - .075, z, w, .01, h, SCREEN, flat=True)
    return [project((x, y - .08, z + h)), w, h]


def lamp(x, y, z, on, s=1.0):
    tube((x, y, z), (x, y, z + .12 * s), .09 * s, COAL, 16)
    ball((x, y, z + .27 * s), .17 * s, "#ffe08a" if on else "#7d8a8f", flat=on)


# ── the banner: an 8086 with the lid off ──────────────────────────────────

def banner():
    L, W, F, H = 27.0, 8.0, 1.8, 2.4
    scene("banner")
    ground(-.36, F + .02)

    # the board: every pin lands on a pad and leaves as a trace
    box(-2.6, -4.3, -.35, L + 5.0, W + 7.0, .35, BOARD)
    pitch = L / 20
    pins = [pitch * (i + .5) for i in range(20)]
    for i, x in enumerate(pins):
        for side in (-1, 1):
            y0 = -.95 if side < 0 else W + .95
            box(x - .30, y0 - .30, 0, .60, .60, .025, "#d8c78c", lines=False)
            k = (i % 5) - 2
            pts = [(x, y0 + side * .3), (x, y0 + side * (.55 + .12 * abs(k))), (x + k * .28, y0 + side * (.95 + .12 * abs(k))), (x + k * .28, y0 + side * 2.4)]
            for (ax, ay), (bx, by) in zip(pts, pts[1:]):
                a = math.atan2(by - ay, bx - ax)
                nx, ny = -math.sin(a) * .06, math.cos(a) * .06
                prism([(ax + nx, ay + ny), (ax - nx, ay - ny), (bx - nx, by - ny), (bx + nx, by + ny)], .002, .008, "#b9d4ca", lines=False)

            # a pin is a column: out from the body, down to the pad
            m, zt = "#d7dbd8", F - .16
            ys, yo = (0, -.95) if side < 0 else (W, W + .95)
            lo, hi = min(ys, yo), max(ys, yo)
            box(x - .30, lo, zt, .60, hi - lo, .14, m)
            foot = (lo if side < 0 else hi - .14)
            box(x - .30, foot, zt - .55, .60, .14, .55, m)
            box(x - .14, foot, .02, .28, .14, zt - .57, m)

    # the body, cut open
    r, mid = 1.05, W / 2
    notch = [(r * math.cos(a), mid + r * math.sin(a)) for a in (UP - math.pi * i / 18 for i in range(19))]
    outline = [(0, 0), (L, 0), (L, W), (0, W), (0, mid + r)] + notch[1:-1] + [(0, mid - r)]
    prism(outline, F - .55, .55, COAL)
    inner = [(.35, .35), (L - .35, .35), (L - .35, W - .35), (.35, W - .35), (.35, mid + r + .3), (r + .35, mid + r * .62), (r + .35, mid - r * .62), (.35, mid - r - .3)]
    prism(inner, F, .02, "#dfe3df", lines=False)
    for i in range(1, 27):
        box(i, .35, F + .021, .02, W - .7, .002, "#c3cbca", lines=False)
    for q in range(1, 8):
        box(1.6 if 2.6 < q < 5.4 else .35, q, F + .021, L - (1.95 if 2.6 < q < 5.4 else .7), .02, .002, "#c3cbca", lines=False)
    box(0, W - .35, F, L, .35, H, COAL)
    box(.35, W - .40, F, L - .7, .05, H - .02, PAPER)
    box(L - .35, 0, F, .35, W, H, COAL)
    box(L - .40, .35, F, .05, W - .7, H - .02, PALE)
    box(.35, 0, F, L - .7, .35, .22, COAL)
    box(0, 0, F, .35, mid - r - .1, .55, COAL)
    box(0, mid + r + .1, F, .35, W - mid - r - .1, H, COAL)
    walls = (6.2, 11.4, 16.3, 21.7)
    for x in walls:
        box(x - .07, 2.35, F, .14, W - 2.75, .95, "#eceade")
    for i in range(27):
        box(.6 + i * .98, 2.1, F + .022, .56, .09, .003, YELLOW, lines=False)

    # the way in is the notch
    for i in range(6):
        box(-1.75 + i * .30, mid - .7, 0, .30, 1.4, .30 * (i + 1) - .02, PALE)
    person(-2.05, mid + .2, 0, face="x", step=.8, hat=WHITE)
    person(-.35, mid - .25, 1.48, face="x", step=-.9)

    z = F + .02
    back = W - .40
    # vision lab
    conveyor(1.75, 4.55, z + .95, 3.9, 1.0)
    rnd = random.Random(4)
    for i in range(15):
        grain(1.95 + i * .245, rnd.uniform(4.78, 5.32), z + 1.0, rnd.uniform(0, 3), 1.15)
    for x in (3.2, 4.35):
        for y in (4.42, 5.68):
            box(x, y, z, .10, .10, 2.2, ORANGE)
        box(x, 4.42, z + 2.2, .10, 1.36, .10, ORANGE)
    box(3.2, 5.0, z + 2.3, 1.25, .12, .12, ORANGE)
    box(3.62, 4.86, z + 1.78, .40, .40, .52, BLUE)
    tube((3.82, 5.06, z + 1.60), (3.82, 5.06, z + 1.78), .13, COAL)
    screen(.9, back, z + 1.0, 1.7, 1.05)
    plant(5.3, 7.0, z, 1.15, cotton=True)
    plant(4.5, 7.1, z, .95, cotton=True, seed=3)
    person(2.4, 3.85, z, face="y")
    person(5.35, 3.6, z, face="-x", pose="point", hat=WHITE)

    # Nodux
    fx, fy = 7.75, 4.0
    box(fx - .35, fy - .35, z, 3.0, 2.7, .14, GREY)
    sway = lambda q: (0, .10, .22, .32)[q]
    P = lambda a, b, q: (fx + a * 1.15 + sway(q), fy + b * 2.0, z + .14 + q * 1.12)
    for q in range(3):
        for b in (1, 0):
            for a in range(3):
                bar([P(a, b, q), P(a, b, q + 1)], .062, ORANGE)
            for a in range(2):
                bar([P(a, b, q + 1), P(a + 1, b, q + 1)], .055, ORANGE)
        for a in range(3):
            bar([P(a, 0, q + 1), P(a, 1, q + 1)], .045, ORANGE)
    box(6.45, 3.6, z, .32, 2.8, 3.6, PALE)
    for q in (1, 2, 3):
        c = P(0, 0, q)
        tube((6.77, c[1], c[2]), (7.25, c[1], c[2]), .11, YELLOW)
        tube((7.25, c[1], c[2]), (c[0], c[1], c[2]), .04, PALE)
    person(10.6, 3.05, z, face="-x", pose="point")

    # LockIT!
    lx, lw, lh = 11.85, .62, .50
    box(lx - .12, back - .85, z, 4.1, .85, 2.25, ORANGE)
    rnd = random.Random(8)
    for i in range(6):
        for j in range(4):
            x, zz = lx + .02 + i * .655, z + .12 + j * .515
            if rnd.random() < .3:
                box(x, back - .86, zz, .57, .02, .43, "#7c3414", lines=False)
                crate(x + .10, back - .95, zz, .36, .3, .28)
            else:
                box(x, back - .90, zz, .57, .06, .43, WHITE)
                box(x + .45, back - .92, zz + .17, .05, .03, .10, COAL, lines=False)
    person(13.1, 5.6, z, face="y", pose="carry", hat=WHITE)
    person(15.1, 4.3, z, face="-x")
    box(12.0, 3.1, z + .16, 1.5, .95, .08, BLUE)
    for a in (12.1, 13.2):
        for b in (3.2, 3.8):
            tube((a + .1, b, z), (a + .1, b + .06, z + .1), .08, COAL)
    crate(12.1, 3.2, z + .24, .6, .6, .5)
    crate(12.8, 3.25, z + .24, .55, .5, .4)
    crate(12.2, 3.3, z + .74, .5, .45, .36)

    # Computer architecture: a register the size of a wall
    box(16.75, back - .55, z, 4.5, .55, 1.95, SLATE)
    for i in range(8):
        for j in range(2):
            lamp(17.08 + i * .55, back - .62, z + 1.18 - j * .72, (0b0000110011101011 >> (15 - i - 8 * j)) & 1, .95)
    desk(17.6, 4.9, z, face="y")
    person(17.6, 4.35, z, face="y", pose="sit")
    box(17.35, 4.05, z, .5, .5, .46, COAL)
    desk(19.6, 4.9, z, face="y")
    person(19.6, 4.35, z, face="y", pose="sit", hat=ORANGE)
    box(19.35, 4.05, z, .5, .5, .46, COAL)
    person(20.8, 6.3, z, face="y", pose="up", hat=WHITE)

    # Pandu and the prizes
    box(22.2, 4.4, z, 1.7, 1.7, .22, YELLOW)
    c = (22.55, 4.75, z + .22)
    box(c[0], c[1], c[2] + .52, 1.0, 1.0, .10, WOOD)
    for a in (0, .9):
        for b in (0, .9):
            box(c[0] + a, c[1] + b, c[2], .10, .10, .52 if not b else 1.35, WOOD)
    box(c[0], c[1] + .92, c[2] + .95, 1.0, .07, .40, WOOD)
    person(24.7, 4.0, z, face=2.4, pose="point")
    box(22.1, back - .6, z, 3.9, .6, 1.0, BLUE)
    for i, (s, col) in enumerate(((1.0, YELLOW), (1.35, "#e3e7e8"), (1.0, YELLOW))):
        trophy(22.8 + i * 1.2, back - .30, z + 1.0, s, col)
    plant(26.1, 3.2, z, 1.1)

    # the lid, lifted
    Z, x0 = 9.0, 14.0
    zig = [(x0 + (.55 if i % 2 else 0), W * i / 8) for i in range(9)]
    lid = [prism([(L, 0), (L, W)] + zig[::-1], Z, .55, COAL),
           text("8086", (21.1, 4.65, Z + .56), 3.7, WHITE, bold=.05),
           text("BENEYTO  RESISTENCIA", (21.1, 1.75, Z + .56), .98, PALE)]
    fit(16, 14, 40, 58)
    if "lid" not in SKIP:
        shoot("banner-lid", only=lid, shadow=False)
    shoot("banner", hide=lid)
    if "walk" not in SKIP:
        walkers("banner-walk", z)
    note(floor=z, L=L, W=W, pins=pins, lid=[[x0, 0, Z], [L, 0, Z], [L, W, Z], [x0, W, Z]], wall=F + H, rooms=[.6, *walls])
    save()


# ── a computer as a building: one floor per unit of the course ───────────

def course():
    scene("course")
    ground(-.24)
    w, d, pitch = 7.6, 3.2, 2.75
    level = [pitch * q for q in range(5)]
    for q, z in enumerate(level):
        slab(0, 0, w, d, edge=ORANGE, z=z, thick=.2)
        if q:                                    # a white ceiling, so the floor below stays bright
            box(.05, .05, z - .215, w - .1, d - .1, .014, WHITE, lines=False, flat=True)
        if q < 4:
            for x in (.05, w - .19):
                for y in (.05, d - .19):
                    box(x, y, z, .14, .14, pitch - .2, ORANGE)
    # one signal goes all the way up
    rx, ry = w + .35, .5
    bar([(rx, ry, .1), (rx, ry, level[4] + .9)], .06, TEAL)
    for z in level:
        bar([(rx, ry, z + .12), (w - .7, ry, z + .12)], .045, TEAL)
        ball((rx, ry, z + .12), .10, TEAL)

    # I, the bit: a byte
    z = level[0]
    box(.62, 1.45, z, 6.2, .62, .42, SLATE)
    lamps = [1.02 + i * .77 for i in range(8)]
    for x in lamps:
        lamp(x, 1.76, z + .42, False, 1.55)
    person(7.0, .75, z, face="-x", pose="point", hat=WHITE)

    # II, the gate: AND, then NOT
    z = level[1]
    arc = [(3.0 + .8 * math.cos(a), 1.7 + .8 * math.sin(a)) for a in (UP - math.pi * i / 16 for i in range(17))]
    prism([(2.1, 2.5)] + arc + [(2.1, .9)], z, .42, YELLOW)
    prism([(4.5, 2.3), (5.5, 1.7), (4.5, 1.1)], z, .42, BLUE)
    ball((5.64, 1.7, z + .21), .15, WHITE)
    for y, on in ((1.25, True), (2.15, False)):
        bar([(.75, y, z + .2), (2.1, y, z + .2)], .05, TEAL)
        lamp(.72, y, z, on, 1.3)
    bar([(3.8, 1.7, z + .2), (4.5, 1.7, z + .2)], .05, TEAL)
    bar([(5.78, 1.7, z + .2), (6.6, 1.7, z + .2)], .05, TEAL)
    lamp(6.65, 1.7, z, True, 1.7)
    person(1.5, .45, z, face="x", hat=WHITE)
    person(4.2, .42, z, face="y", pose="point")

    # III, the processor: registers, chip and memory
    z = level[2]
    for y in (1.35, 1.7, 2.05):
        bar([(1.6, y, z + .16), (6.0, y, z + .16)], .045, TEAL)
    box(2.45, .95, z + .22, 2.6, 1.5, .36, COAL)
    for i in range(7):
        for y in (.77, 2.45):
            box(2.58 + i * .355, y, z, .17, .18, .40, "#d7dbd8")
    text("ABACUS", (3.75, 1.7, z + .585), .62, WHITE, bold=.012)
    for q in range(3):
        box(.55, 1.0 + q * .5, z, 1.05, .44, .62, SLATE)
        for i in range(3):
            ball((.78 + i * .29, 1.22 + q * .5, z + .66), .085, "#ffe08a" if (i + q) % 2 else "#7d8a8f", lines=False)
    box(5.85, .95, z, 1.1, 1.5, .85, PAPER)
    for i in range(3):
        for j in range(4):
            box(5.92 + i * .335, 1.02 + j * .35, z + .85, .28, .29, .05, TEAL if (i * 3 + j) % 4 == 0 else BLUE)
    person(1.9, .45, z, face="x", step=.8)
    person(5.35, .42, z, face="-x", pose="point", hat=ORANGE)

    # IV, the program: somebody types and it comes out as one long sheet
    z = level[3]
    for x, hat in ((1.15, YELLOW), (2.75, WHITE)):
        desk(x, 1.35, z, face="y")
        person(x - .05, .85, z, face="y", pose="sit", hat=hat)
        box(x - .25, .6, z, .4, .4, .44, COAL)
    box(3.85, .62, z + .004, 3.2, 2.1, .02, WHITE)
    for q, row in enumerate(("next: ADD AX, BX", "XCHG AX, BX", "LOOP next")):
        text(row, (4.05 + (.0 if not q else .82), 2.26 - q * .58, z + .03), .42, INK, align="LEFT", bold=.008)

    # V, the outside world: tape, printer and antenna
    z = level[4]
    for x in (.55, 1.65):
        box(x, 1.7, z, 1.0, .9, 1.75, BLUE)
        box(x + .08, 1.69, z + .72, .84, .02, .92, PALE)
        for q in (.29, .71):
            tube((x + q, 1.69, z + 1.28), (x + q, 1.62, z + 1.28), .19, COAL, 20)
            tube((x + q, 1.62, z + 1.28), (x + q, 1.61, z + 1.28), .07, WHITE, 12)
        for q in range(3):
            box(x + .15 + q * .26, 1.68, z + .30, .18, .02, .10, (YELLOW, ORANGE, TEAL)[q], lines=False)
    box(3.35, 1.3, z, 1.35, .95, .85, PAPER)
    box(3.45, 1.2, z + .85, 1.15, .55, .14, COAL)
    mesh([(3.6, 1.45, z + .99), (4.45, 1.45, z + .99), (4.45, 1.75, z + 1.55), (3.6, 1.75, z + 1.55)], [(0, 1, 2, 3)], paint(WHITE))
    tube((6.1, 2.1, z), (6.1, 2.1, z + 1.15), .07, COAL)
    tube((6.1, 2.1, z), (6.1, 2.1, z + .12), .38, SLATE, 24)
    tube((6.1, 2.1, z + 1.15), (6.42, 1.72, z + 1.62), .12, PALE, 28, .78)
    tube((6.42, 1.72, z + 1.60), (6.62, 1.48, z + 1.92), .025, COAL)
    ball((6.62, 1.48, z + 1.92), .09, ORANGE)
    person(2.6, .7, z, face="y", pose="point")
    person(4.9, .6, z, face="-x", pose="carry", hat=WHITE)
    moved(lambda: crate(.34, -.21, 1.02, .42, .42, .34), (4.9, .6, z), math.pi)
    fit(34, 424, 26, 24)
    shoot("course")
    old = everything()
    lamp(0, 0, 0, True, 1.55)
    new = everything() - old
    shoot("course-lamp", only=new, shadow=False)
    drop(new)
    note(level=level, lamps=[[x, 1.76, .42] for x in lamps], riser=[rx, ry, level[4] + .9])
    save()


# ── three grants, one production line ─────────────────────────────────────

def vision():
    scene("vision")
    ground()
    slab(-8.8, -1.25, 17.8, 6.65)
    for x in (-3.35, 4.75):
        box(x, -1.19, .003, .10, 6.53, .004, YELLOW, lines=False)

    # 2024: sensors on people and on plants
    box(-6.1, 2.55, 0, .85, .95, .46, BLUE)
    box(-6.1, 3.35, 0, .85, .18, 1.15, BLUE)
    person(-5.68, 3.0, .02, face="-y", pose="sit", hat=None)
    box(-4.75, 3.0, 0, .95, .55, .95, PALE)
    box(-4.85, 3.1, .95, 1.18, .4, .92, "#d9d3bd")
    box(-4.77, 3.09, 1.03, 1.02, .015, .76, SCREEN, flat=True)
    bar([(-5.42, 2.75, .92), (-5.1, 2.7, .60), (-4.85, 2.95, .75)], .02, TEAL, lines=False)
    for i, (x, y, s) in enumerate(((-8.0, 3.6, 1.5), (-7.1, 4.3, 1.3), (-7.9, 1.9, 1.15))):
        plant(x, y, 0, s, seed=i)
        tube((x + .18, y - .1, .3 * s), (x + .18, y - .1, .95 * s), .022, WHITE, lines=False)
        box(x + .10, y - .16, .95 * s, .16, .12, .2, TEAL)
    tube((-6.6, 4.9, 0), (-6.6, 4.9, 3.3), .05, PALE)
    for a in (0, 2.09, 4.19):
        tube((-6.6, 4.9, 3.32), (-6.6 + .42 * math.cos(a), 4.9 + .42 * math.sin(a), 3.32), .02, COAL, lines=False)
        ball((-6.6 + .45 * math.cos(a), 4.9 + .45 * math.sin(a), 3.32), .11, ORANGE)
    box(-6.82, 4.75, 2.3, .44, .3, .4, WHITE)
    person(-6.6, 1.2, face="-x", pose="point", hat=WHITE)

    # 2025: rice on a belt, one camera
    B = 1.0
    conveyor(-2.55, 1.9, B, 6.9, 1.15)
    old = everything()
    prism([(-2.75, 1.85), (-1.45, 1.85), (-1.45, 3.1), (-2.75, 3.1)], 1.95, .75, YELLOW)
    box(-2.62, 1.98, 2.66, 1.04, .99, .06, "#f3ead0", lines=False)
    tube((-2.1, 2.47, 1.28), (-2.1, 2.47, 1.96), .20, YELLOW, 4, .55)
    for x in (-2.7, -1.58):
        for y in (1.9, 2.95):
            box(x, y, 0, .09, .09, 1.95, COAL)
    hopper = everything() - old
    box(4.45, 1.85, 0, .95, 1.25, .62, WOOD)
    box(4.53, 1.93, .56, .79, 1.09, .03, "#f3ead0", lines=False)
    for i in range(3):
        ball((-2.3 + i * .62, .95 - i * .12, .24), .34, PAPER, 1.0, .75, .78)
    for x in (-1.6, 3.6):
        box(x, 4.62, 0, .12, .12, 1.8, COAL)
    box(-2.05, 4.55, 1.75, 6.1, .14, 2.45, COAL)
    box(-1.95, 4.54, 1.85, 5.9, .012, 2.25, SCREEN, flat=True)
    old = everything()
    for y in (1.66, 3.2):
        for x in (.55, 1.85):
            box(x, y, 0, .13, .13, 2.55, ORANGE)
        box(.55, y, 2.55, 1.43, .13, .13, ORANGE)
        for q in range(4):
            bar([(.62 + q * .325, y + .065, 2.62 if q % 2 else 2.18), (.945 + q * .325, y + .065, 2.18 if q % 2 else 2.62)], .03, ORANGE)
        box(.55, y, 2.12, 1.43, .13, .10, ORANGE)
    for x in (.55, 1.85):
        box(x, 1.66, 2.55, .13, 1.67, .13, ORANGE)
    box(.55, 2.42, 2.6, 1.43, .14, .14, ORANGE)
    box(1.0, 2.24, 1.92, .52, .5, .72, BLUE)
    tube((1.26, 2.49, 1.70), (1.26, 2.49, 1.93), .17, COAL, 24)
    tube((1.26, 2.49, 1.665), (1.26, 2.49, 1.70), .33, "#fff3c4", 32, flat=True)
    person(-1.3, .9, face="-x", pose="carry")
    person(2.9, .75, face="y", hat=WHITE)
    front = hopper | (everything() - old)

    # 2026: cotton seeds under a phone
    box(5.55, 1.7, .82, 2.5, 1.35, .08, PAPER)
    for x in (5.65, 7.85):
        for y in (1.8, 2.85):
            box(x, y, 0, .1, .1, .82, COAL)
    box(5.8, 1.9, .90, 1.35, .9, .04, WHITE)
    rnd = random.Random(2)
    seeds = []
    for i in range(18):
        c = (5.98 + (i % 6) * .2 + rnd.uniform(-.02, .02), 2.08 + (i // 6) * .27, .975)
        ball(c, .062, "#6b4a33", 1.35, .85, .8, (0, 0, rnd.uniform(0, 3)), lines=False)
        seeds.append(c)
    bar([(7.55, 2.7, .9), (7.55, 2.7, 1.95), (6.6, 2.4, 1.95)], .035, COAL)
    box(6.25, 2.05, 1.93, .75, .42, .05, COAL)
    for i, (x, y, s) in enumerate(((5.9, 4.4, 1.75), (7.0, 4.7, 1.5), (8.1, 4.3, 1.8))):
        plant(x, y, 0, s, cotton=True, seed=i)
    person(8.45, 2.35, face="-x", pose="point", hat=ORANGE)
    person(6.9, .7, face="y")
    fit(18, 18, 24, 18)
    shoot("vision")
    shoot("vision-front", only=front, shadow=False)
    for q, a in enumerate((.35, 1.2, 2.1, 2.8)):
        g = [grain(0, 0, .06, a, 1.25)]
        shoot(f"vision-grain{q}", only=g)
        drop(g)
    note(belt=[-2.1, 4.75, 1.98, 2.92, B], camera=1.26, display=[-1.95, 4.53, 1.85, 5.9, 2.25],
         pulse=[-4.77, 3.08, 1.03, 1.02, .76], seeds=seeds)
    save()


# ── prizes: one team, three finals, one staircase ────────────────────────

HATS = (YELLOW, WHITE, ORANGE)


def awards():
    scene("awards")
    ground()
    slab(-11.2, -1.4, 20.6, 6.3)
    heights, w, x0 = (.75, 1.6, 2.6), 3.3, -7.3
    cups = []
    for i, h in enumerate(heights):
        x = x0 + i * w
        box(x, 1.1, .02, w, 3.2, h - .02, (PAPER, PAPER, YELLOW)[i])   # just off the floor, so its outline is whole
        for q in range(3):                       # small steps up to the next level
            low = heights[i - 1] if i else 0
            box(x - .28 * (q + 1), 1.25, low, .28, .85, (h - low) * (3 - q) / 4, PALE)
        tube((x + w * .56, 3.3, h), (x + w * .56, 3.3, h + .5), .36, COAL, 32)
        cups.append([x + w * .56, 3.3, h + .5])
    # the servers they competed on
    racks = []
    for x in (-10.85, -9.75):
        box(x, 3.3, 0, 1.0, 1.1, 2.35, COAL)
        for q in range(7):
            box(x + .08, 3.28, .18 + q * .30, .84, .03, .23, SLATE)
        racks.append([x + .08, 3.26, .18])
    # a screen, and two towers of lights
    sx, sy, sz, sw, sh = -6.9, 4.45, 2.75, 3.7, 2.25
    for x in (sx + .2, sx + sw - .32):
        box(x, sy + .05, 0, .12, .12, sz, COAL)
    box(sx - .08, sy, sz - .08, sw + .16, .14, sh + .16, COAL)
    box(sx, sy - .012, sz, sw, .012, sh, SCREEN, flat=True)
    towers = []
    for x, y, h in ((-10.95, 4.65, 4.9), (9.15, 4.65, 4.1)):
        for a, b in ((-.13, -.13), (.13, -.13), (.13, .13), (-.13, .13)):
            tube((x + a, y + b, 0), (x + a, y + b, h), .028, SLATE, 8)
        for q in range(int(h / .5)):
            bar([(x - .13, y - .13, q * .5), (x + .13, y - .13, q * .5 + .5)], .018, SLATE)
        box(x - .3, y - .22, h, .6, .4, .42, COAL)
        ball((x, y - .24, h + .2), .15, "#fff3c4", flat=True)
        towers.append([x, y - .3, h + .2])
    old = everything()
    for x, turn in ((-8.55, .9), (5.35, 2.35), (6.75, 2.2)):         # the press
        person(x, -.95, face=turn, pose="point", hat=None)
        a, b = math.cos(turn), math.sin(turn)
        box(x + a * .42 - .12, -.95 + b * .42 - .10, 1.30, .24, .20, .20, SLATE)
    press = everything() - old
    fit(18, 18, 26, 18)
    shoot("awards", hide=press)
    shoot("awards-press", only=press)
    for name, size, color in (("gold", 1.45, YELLOW), ("silver", 2.0, "#dfe5e7")):
        for q in range(6):
            cup = moved(lambda: trophy(0, 0, 0, size, color), (0, 0, 0), math.pi * q / 6)
            shoot(f"awards-{name}{q}", only=set(cup), shadow=False)
            drop(cup)
    for i, hat in enumerate(HATS):
        for q, step in enumerate((-1, 0, 1, 0)):
            walk = person(0, 0, 0, face="x", step=step, hat=hat)
            shoot(f"awards-walk{i}{q}", only=walk)
            drop(walk)
        old = everything()
        person(0, 0, 0, face="-y", pose="up", hat=hat)
        shoot(f"awards-cheer{i}", only=everything() - old)
        if i == 1:                               # the last cup goes up in the air
            trophy(0, .05, 1.86, 1.5, "#dfe5e7")
            shoot("awards-lift", only=everything() - old)
        drop(everything() - old)
        for q, lean in enumerate((-.30, .34)):   # the flag goes from side to side
            old = everything()
            person(0, 0, 0, face="-x", pose="up", hat=hat)
            a, b = (-.08, -.26, 1.7), (-.08 + lean, -.26, 2.7)
            tube(a, b, .025, PALE)
            color, d = (TEAL, ORANGE, BLUE)[i], (-.16 if lean > 0 else .10)
            mesh([b, (b[0] - lean * .45, b[1], b[2] - .45), (b[0] + .68, b[1], b[2] - .22 + d)], [(0, 1, 2)], paint(color, True))
            fan = everything() - old
            shoot(f"awards-wave{i}{q}", only=fan)
            drop(fan)
    # the other teams, wherever the podium does not hide them
    fans = []
    for r in range(4):
        for c in range(5):
            x, y = 3.7 + c * 1.12 + (r % 2) * .3, -.05 + r * 1.2
            behind = (x - (x0 + 3 * w)) / .5
            if (x > 4.7 or y < 1.0 + .866 * behind) and not (y > 3.4 and x > 8.3):
                fans.append([round(x, 2), round(y, 2), (r * 2 + c) % 3])
    note(steps=[[x0 + i * w, 1.1, h, w] for i, h in enumerate(heights)], lane=1.68, fans=fans, cups=cups, racks=racks,
         stars=[[x0 + (i + .56) * w, 3.3, h + .5 + (1.2, 1.2, 1.7)[i]] for i, h in enumerate(heights)],
         screen=[sx, sy - .02, sz, sw, sh], towers=towers,
         press=[[x + math.cos(a) * .55, -.95 + math.sin(a) * .55, 1.42] for x, a in ((-8.55, .9), (5.35, 2.35), (6.75, 2.2))])
    save()


# ── the talk: a slide, a speaker and a room ──────────────────────────────

def talk():
    scene("talk")
    ground()
    slab(-6.0, -2.3, 12.0, 6.9)
    box(-2.75, 3.75, .95, 5.5, .12, 2.75, COAL)
    box(-2.63, 3.74, 1.07, 5.26, .012, 2.51, WHITE, flat=True)
    for x in (-2.3, 2.2):
        box(x, 3.80, 0, .10, .10, .95, COAL)
    box(-4.75, 2.35, 0, .75, .5, 1.0, BLUE)
    box(-4.85, 2.27, 1.0, .95, .66, .07, PAPER)
    plant(4.6, 3.6, 0, 1.6)
    fit(330, 18, 24, 18)
    shoot("talk")
    for name, pose in (("point", "point"), ("cheer", "up")):
        q = person(0, 0, 0, face=.35 if name == "point" else "-y", pose=pose, hat=WHITE)
        shoot(f"talk-{name}", only=q)
        drop(q)
    for i, hat in enumerate((YELLOW, None, ORANGE)):
        for up in (0, 1):
            old = everything()
            box(-.24, -.24, 0, .48, .48, .44, BLUE)
            box(-.24, -.28, 0, .48, .07, .95, BLUE)
            person(0, .40 if up else 0, 0, face="y", pose="up" if up else "sit", hat=hat)
            new = everything() - old
            shoot(f"talk-{'up' if up else 'sit'}{i}", only=new)
            drop(new)
    seats = [[round(-2.6 + c * 1.25 + (r % 2) * .3, 2), round(1.35 - r * 1.3, 2), (c + r * 2) % 3] for r in range(3) for c in range(5)]
    note(screen=[-2.63, 3.73, 1.07, 5.26, 2.51], speaker=[-3.35, 2.5, 0], seats=seats)
    save()


# ── Nodux: the frame it solved, pushed by jacks ───────────────────────────

def nodux():
    k, amp, frames = .44, 10, 6
    d = json.load(open(os.path.join(ROOT, "data", "nodux.json")))
    nodes = {int(i): Vector(p) for i, p in d["nodes"].items()}
    scene("nodux")
    ground()
    slab(-4.0, -1.1, 16.3, 5.4)
    base = .22
    at = lambda p: Vector((p[0] * k, .35 + p[1] * k, base + p[2] * k))
    box(-.45, -.10, 0, 12 * k + .9, 5 * k + .9, base - .02, GREY)

    def bent(i, j, f, disp, n=10):
        p, q, a, b = nodes[i], nodes[j], disp[i], disp[j]
        ln = (q - p).length
        ax = (q - p) / ln
        ra, rb = Vector(a[3:]).cross(ax), Vector(b[3:]).cross(ax)
        out = []
        for r in range(n + 1):
            e = r / n
            u = Vector(a[:3]) * (1 - 3 * e * e + 2 * e ** 3) + ra * ln * (e - 2 * e * e + e ** 3) \
                + Vector(b[:3]) * (3 * e * e - 2 * e ** 3) + rb * ln * (e ** 3 - e * e)
            out.append(at(p + (q - p) * e + u * f * amp))
        return out

    tall = max(p.z for p in nodes.values())
    wall = -2.6
    box(wall - .7, .1, 0, .7, 5 * k + .5, tall * k + .75, PALE)
    box(wall - .71, .09, tall * k + .55, .72, 5 * k + .52, .22, YELLOW)
    for i, p in nodes.items():
        if not p.z:
            c = at(p)
            box(c.x - .16, c.y - .16, base - .02, .32, .32, .05, WHITE)
    # the comparison, on a board
    bx, by, bw, bh = 7.75, 3.1, 4.15, 3.1
    for x in (bx + .4, bx + bw - .5):
        box(x, by + .06, 0, .13, .13, 1.0, COAL)
    box(bx - .1, by, .9, bw + .2, .14, bh + .2, COAL)
    box(bx, by - .012, 1.0, bw, .012, bh, SCREEN, flat=True)
    desk(9.6, .75, face="y")
    person(9.55, .2, face="y", pose="sit", hat=WHITE)
    box(9.35, -.05, 0, .4, .4, .44, COAL)
    person(11.3, 1.0, face="y", pose="point", hat=ORANGE)
    person(7.3, -.2, face="-x", pose="point")
    fit(18, 18, 24, 18)
    shoot("nodux")
    def use(u):
        """Teal has room to spare, yellow is near its limit and red does not pass."""
        if u > 1:
            return "#c0352b"
        e, lo, hi = max(0, min(1, (u - .45) / .5)), (63, 174, 159), (236, 192, 58)
        return "#" + "".join(f"{round(p + (q - p) * e):02x}" for p, q in zip(lo, hi))

    looks = [(str(fr), fr / (frames - 1), None, None) for fr in range(frames)] + [("check", 1, d["use"], None), ("sized", 1, d["sized"]["use"], d["sized"]["profile"])]
    for name, f, uses, profiles in looks:
        disp = {int(i): q for i, q in (d["sized"] if profiles else d)["disp"].items()}
        old = everything()
        for q, (i, j) in enumerate(d["bars"]):
            column = abs(nodes[i].z - nodes[j].z) > 1
            r = .066 if column else .055
            if profiles:                          # as deep as the profile Nodux chose
                r *= (int(profiles[q].split()[1]) / (160 if column else 300)) ** 1.25
            bar(bent(i, j, f, disp), r, use(uses[q]) if uses else ORANGE)
        for i, p in nodes.items():
            if p.z:
                ball(at(p + Vector(disp[i][:3]) * f * amp), .092, WHITE)
        for node, fx, *_ in d["loads"]:
            if fx:
                e = at(nodes[node] + Vector(disp[node][:3]) * f * amp)
                tube((wall, e.y, e.z), (wall + .10, e.y, e.z), .20, COAL, 24)
                tube((wall + .10, e.y, e.z), (wall + .95, e.y, e.z), .15, YELLOW, 24)
                tube((wall + .95, e.y, e.z), (e.x - .08, e.y, e.z), .055, WHITE, 16)
        new = everything() - old
        shoot(f"nodux-{name}", only=new)
        drop(new)
    pushed = {int(i): q for i, q in d["disp"].items()}
    fails = [[[round(c, 3) for c in p] for p in bent(i, j, 1, pushed, 5)] for u, (i, j) in zip(d["use"], d["bars"]) if u > 1]
    note(frames=frames, board=[bx, by - .02, 1.0, bw, bh], fails=fails)
    save()


# ── LockIT!: a courier, a wall of doors and a buyer ───────────────────────

def lockit():
    scene("lockit")
    ground()
    slab(-8.8, -.6, 17.6, 5.6)
    # van
    vx, vy = -8.35, 2.0
    box(vx, vy, .42, 2.5, 1.7, 1.75, WHITE, bevel=.05)
    prism([(vx + 2.5, vy + .02), (vx + 3.35, vy + .02), (vx + 3.35, vy + 1.68), (vx + 2.5, vy + 1.68)], .42, .75, WHITE)
    mesh([(vx + 2.5, vy + .04, 1.17), (vx + 3.35, vy + .04, 1.17), (vx + 2.85, vy + .04, 1.95), (vx + 2.5, vy + .04, 1.95),
          (vx + 2.5, vy + 1.66, 1.17), (vx + 3.35, vy + 1.66, 1.17), (vx + 2.85, vy + 1.66, 1.95), (vx + 2.5, vy + 1.66, 1.95)],
         [(0, 1, 2, 3), (7, 6, 5, 4), (1, 5, 6, 2), (3, 2, 6, 7)], paint("#7fa9b8"))
    box(vx - .004, vy - .006, .95, 3.36, .012, .20, ORANGE, lines=False)
    for x in (vx + .55, vx + 2.65):
        tube((x, vy - .04, .36), (x, vy + .16, .36), .36, COAL, 28)
        tube((x, vy - .05, .36), (x, vy - .03, .36), .17, PALE, 20)
        tube((x, vy + 1.54, .36), (x, vy + 1.72, .36), .36, COAL, 28)
    # lockers
    lx, ly, dp, cw, ch, cols, rows = -3.1, 3.2, 1.05, .74, .62, 8, 4
    lw, lh = cols * cw + 1.35, rows * ch + .55
    box(lx - .12, ly, 0, lw, dp, lh, ORANGE)
    box(lx - .13, ly - .01, 0, lw + .02, dp + .02, .16, COAL)
    pick = (5, 1)
    rnd = random.Random(8)
    cell = lambda i, j: (lx + i * cw, .24 + j * ch)
    for i in range(cols):
        for j in range(rows):
            x, z = cell(i, j)
            if (i, j) != pick and rnd.random() < .28:
                box(x + .03, ly - .012, z, cw - .10, .012, ch - .07, "#7c3414", lines=False)
                crate(x + .14, ly - .10, z, .40, .3, .34)
            else:
                box(x + .03, ly - .05, z, cw - .10, .05, ch - .07, WHITE)
                box(x + cw - .22, ly - .07, z + .20, .05, .03, .13, COAL, lines=False)
    tx = lx + cols * cw + .06
    box(tx, ly - .05, .24, 1.0, .05, rows * ch - .07, SLATE)
    box(tx + .14, ly - .062, 1.45, .72, .012, .72, SCREEN, flat=True)
    text("LockIT!", (lx + lw * .44, ly - .02, lh - .20), .36, WHITE, (UP, 0, 0), bold=.008)
    plant(5.4, 4.2, 0, 1.6)
    box(6.2, 3.6, .38, 2.0, .6, .10, WOOD)
    for x in (6.35, 7.9):
        box(x, 3.65, 0, .1, .5, .38, COAL)
    person(7.6, 3.85, .0, face="-y", pose="sit", hat=None)
    crate(-4.7, 3.7, 0, .7, .6, .5)
    crate(-4.6, 3.75, .5, .5, .5, .4)
    fit(18, 18, 26, 18)
    shoot("lockit")
    x, z = cell(*pick)
    for name, full in (("open", False), ("full", True)):
        old = everything()
        box(x + .03, ly - .055, z, cw - .10, .012, ch - .07, "#7c3414")
        if full:
            crate(x + .13, ly - .14, z, .42, .3, .34)
        box(x + .02, ly - .62, z, .04, .58, ch - .07, WHITE)
        new = everything() - old
        shoot(f"lockit-{name}", only=new, shadow=False)
        drop(new)

    def someone(name, z=0, **look):
        carry = look.get("pose") == "carry"
        def one(face, step):
            p = person(0, 0, 0, face=face, step=step, **look)
            if carry:
                turn = {"x": 0, "-x": math.pi, "y": UP}[face]
                p += moved(lambda: crate(.34, -.21, 1.02, .42, .42, .34), (0, 0, 0), turn)
            return p
        for way, face in (("go", "x"), ("back", "-x")):
            if (name, way) in (("courier", "go"), ("free", "back"), ("buyer", "back"), ("happy", "go")):
                for q, step in enumerate((-1, 0, 1, 0)):
                    p = one(face, step)
                    shoot(f"lockit-{name}{q}", only=p)
                    drop(p)
        if name in ("courier", "buyer"):
            p = one("y", 0)
            shoot(f"lockit-{name}-still", only=p)
            drop(p)
    someone("courier", pose="carry", hat=YELLOW)
    someone("free", hat=YELLOW)
    someone("buyer", hat=None)
    someone("happy", pose="carry", hat=None)
    note(door=x + cw / 2, lane=1.75, front=2.25, van=vx + 3.6, terminal=[tx + .14, ly - .07, 1.45, .72, .72])
    save()


# ── Pandu: a sentence goes in, furniture and plans come out ───────────────

def armchair(x, y, z, s=1.0, wood=WOOD, seat=ORANGE):
    def draw():
        for a in (-.42, .34):
            for b in (-.42, .34):
                box(a, b, 0, .08, .08, .44 if b < 0 else 1.1, wood)
        box(-.42, -.42, .40, .84, .84, .08, wood)
        box(-.36, -.38, .48, .72, .72, .12, seat)
        box(-.42, .36, .68, .84, .05, .38, wood)
    return moved(draw, (x, y, z), scale=s)


def pandu():
    scene("pandu")
    ground()
    slab(-13.2, -1.7, 26.6, 6.5)
    B, y = .95, 1.55
    # somebody asks, and an assistant passes it on
    desk(-11.95, 1.35, face="y", w=1.7)
    person(-12.0, .85, face="y", pose="sit", hat=WHITE)
    box(-12.2, .6, 0, .42, .42, .44, COAL)
    rx, ry = -10.35, .55
    for q in (-.13, .13):
        tube((rx + q, ry, 0), (rx + q, ry, .5), .06, COAL)
    box(rx - .30, ry - .20, .45, .60, .40, .62, WHITE)
    box(rx - .17, ry - .215, .72, .34, .015, .22, TEAL, flat=True, lines=False)
    box(rx - .27, ry - .20, 1.14, .54, .40, .42, WHITE)
    box(rx - .21, ry - .215, 1.20, .42, .015, .29, SCREEN, flat=True)
    tube((rx, ry, 1.56), (rx, ry, 1.78), .02, COAL)
    ball((rx, ry, 1.84), .07, TEAL)
    for q in (-1, 1):
        tube((rx + q * .33, ry, .98), (rx + q * .42, ry - .12, .60), .05, COAL)
    bar([(rx + .3, ry, .5), (rx + .7, ry, .04), (-7.6, ry, .04), (-7.6, 1.2, .04), (-7.0, 1.2, .04)], .035, TEAL)
    conveyor(-9.9, y, B, 2.95, 1.2)
    old = everything()
    mx, mw = -7.0, 3.3
    box(mx, .95, 0, mw, 2.4, 2.35, PALE)
    box(mx - .01, .94, 0, mw + .02, 2.42, .25, COAL)
    box(mx + .30, .92, 1.02, 1.55, .03, .95, SCREEN, flat=True)
    for q in range(3):
        box(mx + 2.1, .92, 1.10 + q * .30, .9, .03, .16, (TEAL, YELLOW, ORANGE)[q])
    box(mx - .02, 1.62, B + .02, .04, 1.06, 1.12, COAL, flat=True)
    box(mx + .45, 1.5, 2.35, 2.3, 1.3, .35, YELLOW)
    for q in range(5):
        box(mx + .63 + q * .42, 1.65, 2.70, .20, 1.0, .02, COAL, lines=False)
    machine = everything() - old
    # a booth that gives the model its materials
    conveyor(mx + mw, y, B, 5.5, 1.2)
    old = everything()
    bx, bw = -2.3, 1.75
    box(bx, 1.15, 0, bw, 2.0, 2.45, YELLOW)
    box(bx - .01, 1.14, 0, bw + .02, 2.02, .25, COAL)
    box(bx - .02, 1.62, B + .02, .04, 1.06, 1.18, COAL, flat=True)
    for q, c in enumerate((WOOD, "#b5603d", GREEN, BLUE)):
        box(bx + .20 + q * .36, 1.12, 1.15, .28, .03, .75, c)
    for q, c in enumerate((ORANGE, WHITE, TEAL)):
        tube((bx + .35 + q * .52, 2.15, 2.45), (bx + .35 + q * .52, 2.15, 2.95), .20, c, 20)
    booth = everything() - old
    # the photo set
    sx, sw = 2.75, 2.7
    n = 10
    curve = [(1.35, .02)] + [(3.05 + .9 * math.sin(UP * i / n), .03 + .9 * (1 - math.cos(UP * i / n))) for i in range(n + 1)] + [(3.95, 2.45)]
    v = [(x, q, z) for x in (sx, sx + sw) for q, z in curve]
    k = len(curve)
    mesh(v, [(i, k + i, k + i + 1, i + 1) for i in range(k - 1)], paint(PAPER), True)
    armchair(sx + 1.35, 2.75, .05, 1.05)
    tube((sx + 1.5, .55, 0), (sx + 1.5, .55, 1.2), .035, COAL)
    for a in (0, 2.1, 4.2):
        tube((sx + 1.5, .55, .6), (sx + 1.5 + .35 * math.cos(a), .55 + .35 * math.sin(a), 0), .025, COAL)
    box(sx + 1.30, .35, 1.2, .42, .40, .32, COAL)
    tube((sx + 1.51, .75, 1.36), (sx + 1.51, .95, 1.36), .12, SLATE, 20)
    tube((sx - .25, 1.45, 0), (sx - .25, 1.45, 2.3), .035, COAL)
    box(sx - .55, 1.30, 1.75, .62, .30, .72, COAL)
    # the picture it takes, on an easel
    ex = 6.05
    for q in (.25, 1.55):
        tube((ex + q, 3.55, 0), (ex + q, 3.55, 1.1), .04, WOOD)
    box(ex, 3.5, 1.05, 1.85, .08, 1.45, COAL)
    box(ex + .07, 3.49, 1.12, 1.71, .012, 1.31, WHITE, flat=True)
    # drawing table
    tx, ty, tw, td = 8.75, .75, 4.0, 3.25
    box(tx, ty, .80, tw, td, .10, PAPER)
    for a in (tx + .1, tx + tw - .22):
        for b in (ty + .1, ty + td - .22):
            box(a, b, 0, .12, .12, .80, COAL)
    box(tx + .12, ty + .12, .90, tw - .24, td - .24, .006, "#2f6796", flat=True, lines=False)
    person(10.9, 4.45, face="-y", hat=WHITE)
    old = everything()
    person(sx + 1.45, .02, face="y", pose="lever")
    person(7.75, .55, face="x", pose="point", hat=ORANGE)
    crew = everything() - old
    fit(18, 18, 66, 18)
    shoot("pandu", hide=crew)
    shoot("pandu-crew", only=crew)
    shoot("pandu-machine", only=machine, shadow=False)
    shoot("pandu-booth", only=booth, shadow=False)
    old = everything()
    box(-.5, 0, .03, 1.0, .05, .95, WHITE)
    for x, z, w, h in ((-.26, .16, .07, .30), (.19, .16, .07, .30), (-.26, .42, .52, .10), (-.26, .52, .08, .32), (.18, .52, .08, .32), (-.26, .66, .52, .16)):
        box(x, -.012, z, w, .012, h, ORANGE, lines=False)
    new = everything() - old
    shoot("pandu-card", only=new)
    drop(new)
    for name, wood, seat in (("plain", "#dfe5e7", WHITE), ("chair", WOOD, ORANGE)):
        c = armchair(0, 0, .03, .92, wood, seat)
        shoot(f"pandu-{name}", only=c)
        drop(c)
    old = everything()
    box(-.09, ty - .08, .98, .18, td + .16, .13, YELLOW)
    box(-.16, ty - .16, .80, .32, .14, .34, COAL)
    box(-.16, ty + td + .02, .80, .32, .14, .34, COAL)
    new = everything() - old
    shoot("pandu-plotter", only=new, shadow=False)
    drop(new)
    note(belt=[y, B], inlet=mx, outlet=mx + mw, booth=[bx, bw], end=mx + mw + 5.5, sheet=[tx + .12, ty + .12, .908, tw - .24, td - .24],
         window=[mx + .30, .91, 1.02, 1.55, .95], face=[rx, ry - .22, 1.34], cable=[[rx + .7, ry, .08], [-7.6, ry, .08], [-7.6, 1.2, .08], [-7.0, 1.2, .08]],
         light=[sx - .55, 1.30, 1.75, .62, .72], photo=[ex + .07, 3.48, 1.12, 1.71, 1.31], asks=[-11.95, .9, 2.0], labels=[-12.9, -7.0, -2.6, 2.6, 8.7])
    save()


# ── CrowdWisdom: 200 random runs and one signal ───────────────────────────

def crowd():
    scene("crowd")
    ground()
    slab(-9.7, -1.7, 19.4, 7.0)
    # what Reddit says goes in, a language model reads it and ranks the stocks
    B, by = .85, .80
    conveyor(-5.9, by, B, 2.4, .95)
    old = everything()
    mx, my, mw, mh = -3.7, .20, 3.1, 3.05
    box(mx, my, 0, mw, 2.2, mh, PALE)
    box(mx - .01, my - .01, 0, mw + .02, 2.22, .25, COAL)
    box(mx - .02, by + .06, B + .02, .04, .83, .75, COAL, flat=True)
    box(mx + .16, my - .03, .50, mw - .32, .03, 2.34, COAL)
    box(mx + .22, my - .045, .56, mw - .44, .02, 2.22, SCREEN, flat=True)
    box(mx + .5, my + .5, mh, 1.5, 1.2, .34, YELLOW)
    for q in range(4):
        box(mx + .64 + q * .34, my + .62, mh + .34, .16, .96, .02, COAL, lines=False)
    tube((mx + 2.55, my + 1.1, mh), (mx + 2.55, my + 1.1, mh + .8), .03, COAL)
    machine = everything() - old
    # chance: a wheel with the same ten stocks
    wx, wy, wz, wr = 2.0, .15, 1.62, 1.18
    for q in (-1, 1):
        bar([(wx + q * .62, wy + .3, 0), (wx, wy + .16, wz)], .06, COAL)
    box(wx - .85, wy + .02, 0, 1.7, .6, .10, COAL)
    tube((wx, wy + .12, wz), (wx, wy, wz), wr + .07, COAL, 48)
    tube((wx, wy, wz), (wx, wy - .01, wz), wr, WHITE, 48, flat=True)
    # both play on the same board
    px, py, pz, pw, ph = .1, 4.45, .95, 9.2, 5.2
    for x in (px + .7, px + pw - .85):
        box(x, py + .06, 0, .15, .15, pz, COAL)
    box(px - .1, py, pz - .1, pw + .2, .14, ph + .2, COAL)
    box(px, py - .012, pz, pw, .012, ph, SCREEN, flat=True)
    wires = [[(mx + mw, 1.4, .04), (.75, 1.4, .04), (.75, py - .05, .04), (.75, py - .05, pz)],
             [(wx + .5, wy + .55, .04), (wx + .5, 2.6, .04), (3.1, 2.6, .04), (3.1, py - .05, .04), (3.1, py - .05, pz)]]
    for w, c in zip(wires, (ORANGE, TEAL)):
        bar(w, .04, c)
    fit(18, 18, 26, 18)
    shoot("crowd", hide=machine)
    shoot("crowd-machine", only=machine)
    looks = [("x", WHITE), ("x", YELLOW), ("-x", BLUE), ("-x", None), ("-y", YELLOW), ("-y", WHITE)]
    for q, (face, hat) in enumerate(looks):
        for k, pose in enumerate(("stand", "point")):
            p = person(0, 0, 0, face=face, pose=pose, hat=hat)
            shoot(f"crowd-talk{q}{k}", only=p)
            drop(p)
    for q, hat in enumerate((ORANGE, WHITE, YELLOW, None)):
        for k, pose in enumerate(("stand", "up")):
            p = person(0, 0, 0, face="y", pose=pose, hat=hat)
            shoot(f"crowd-watch{q}{k}", only=p)
            drop(p)
    for k, pose in enumerate(("stand", "point")):
        p = person(0, 0, 0, face="-x", pose=pose, hat=BLUE)
        shoot(f"crowd-spin{k}", only=p)
        drop(p)
    for q, c in enumerate((TEAL, ORANGE)):
        old = everything()
        box(-.20, -.26, 0, .40, .52, .03, WHITE)
        box(-.13, -.18, .032, .07, .36, .004, COAL, lines=False)
        box(.02, -.18, .032, .11, .20, .004, c, lines=False)
        card = everything() - old
        shoot(f"crowd-note{q}", only=card, shadow=False)
        drop(card)
    talkers = [[-9.0, 2.1, 0], [-8.7, .3, 1], [-6.3, 3.1, 2], [-6.35, -.3, 3], [-7.9, 4.2, 4], [-6.9, 4.6, 5], [-7.5, 1.6, 0], [-9.1, 3.7, 1], [-7.35, -.75, 3]]
    note(belt=[-5.9, mx, by + .475, B], screen=[mx + .22, my - .05, .56, mw - .44, 2.22], wheel=[wx, wy - .02, wz, wr], board=[px, py - .02, pz, pw, ph],
         wires=wires, talkers=talkers, reddit=[.35, .35], spinner=[3.75, .1], lamp=[mx + 2.55, my + 1.1, mh + .85],
         watch=[[5.4, 1.5, 1], [6.5, .7, 2], [7.5, 1.7, 3], [8.6, .9, 1], [5.6, -.4, 3], [8.0, -.5, 2]])
    save()


SKIP = os.environ.get("SKIP", "").split(",")
if __name__ == "__main__":
    for name in ARGS[2:]:
        globals()[name]()
