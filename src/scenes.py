"""The scenes: renders of the model with lettering and moving layers on top.

Each function returns one SVG. `theme` is "light" or "dark"; `t(english, spanish)` picks the language.
"""
import json
import math
import random

from pen import ROOT, Scene, anim, n, width


def load(name):
    return json.loads((ROOT / "data" / name).read_text(encoding="utf-8"))


def ease(values, times, steps=10):
    """Smooth the straight ramps between key values."""
    out, ts = [values[0]], [times[0]]
    for (a, ta), (b, tb) in zip(zip(values, times), list(zip(values, times))[1:]):
        for q in range(1, (steps if a != b else 1) + 1):
            f = q / (steps if a != b else 1)
            out.append(a + (b - a) * (3 * f * f - 2 * f ** 3))
            ts.append(ta + (tb - ta) * f)
    return out, ts


def frames(name, k=4):
    return [f"{name}{q}" for q in range(k)]


# ── the banner: an 8086 with the lid off ──────────────────────────────────

def banner(theme, t):
    s = Scene(theme, "banner", "Mateo Beneyto", "blue")
    i = s.info
    z, wall, L = i["floor"], i["wall"], i["L"]
    s.load("banner", "banner-lid", *frames("banner-walk-go-"), *frames("banner-walk-back-"))
    s.use("banner")
    rooms = ((t("Vision lab", "Visión artificial"), t("three research grants", "tres becas")),
             ("Nodux", t("0.03 % from SAP2000", "a 0,03 % de SAP2000")),
             ("LockIT!", t("smart lockers", "lockers inteligentes")),
             (t("Architecture", "Arquitectura"), t("77 simulators", "77 simuladores")),
             (t("Pandu and prizes", "Pandu y premios"), t("AI inside SketchUp", "IA dentro de SketchUp")))
    for x, (name, what) in zip(i["rooms"], rooms):          # one caption per room, hung from the board
        a, b = s.at(x + .3, -4.3, -.35)
        s.path(f"M{n(a)} {n(b)}V{n(b + 37)}", "muted", 1.2)
        s.text(a + 8, b + 26, name, 17, "ink", bold=.015)
        s.text(a + 8, b + 44, what, 13.5, "muted")

    def body(moving):
        if moving:
            s.walk(frames("banner-walk-go-"), [(0, (1.9, 1.35, 0)), (21, (25.6, 1.35, 0))], 26)
            s.walk(frames("banner-walk-go-"), [(9, (1.9, 1.05, 0)), (26, (21.0, 1.05, 0))], 26)
            s.walk(frames("banner-walk-back-"), [(3, (25.4, .75, 0)), (24, (1.9, .75, 0))], 26)
            for q, p in enumerate((1, 4, 6, 9, 12, 14, 17, 19)):       # current climbs the pins
                x = i["pins"][p]
                k = p % 5 - 2
                d = s.line((x + k * .28, -3.1, .02), (x + k * .28, -1.9 - .12 * abs(k), .02), (x, -1.5 - .12 * abs(k), .02),
                           (x, -.95, .02), (x, -.95, 1.6), (x, -.1, 1.72))
                go = f'<animateMotion path="{d}" dur="2.4s" begin="{n(-q * 1.7 % 5 - 5)}s" repeatCount="indefinite"/>'
                s.dot(0, 0, 4.4, "#ffffff", inner=go, extra='opacity=".75"')
                s.dot(0, 0, 2.8, "#12a08f", inner=go)
        else:
            for name, x in (("banner-walk-go-0", 8.5), ("banner-walk-back-0", 16.5)):
                s.use(name, extra=f'transform="translate({s.shift(x, 1.2, 0)})"')
        for x, y, _z in i["lid"]:
            s.path(s.line((x, y, z + .2 if y == 0 else wall), (x, y, _z + .3)), "muted", 1.1, extra='stroke-dasharray="5 5"')
        lift, ts = ease([0, -9, 0], [0, 3.5, 7])
        s.use("banner-lid", anim("transform", [f"0 {n(v)}" for v in lift], ts, 7, transform="translate") if moving else "")

    s.both(body)
    s.text(27, 78, "Mateo", 62, "ink", bold=.035)
    s.text(27, 136, "Beneyto", 62, "ink", bold=.035)
    for q, row in enumerate((t("Systems engineering, UTN Resistencia", "Ingeniería en Sistemas, UTN Resistencia"),
                             t("Computer vision research, CInApTIC", "Investigación en visión artificial, CInApTIC"),
                             t("Structural analysis software", "Software de análisis estructural"),
                             t("Second Prize, Huawei ICT Global Final", "Second Prize, final global Huawei ICT"))):
        s.text(29, 167 + q * 22, row, 16.5, "orange" if q == 3 else "ink")
    return s.svg()


# ── the course: a computer as a building ──────────────────────────────────

def course(theme, t):
    s = Scene(theme, "course", t("A computer as a five-storey building: the bit, the gate, the processor, the program and the outside world",
                                 "Una computadora como un edificio de cinco pisos: el bit, la compuerta, el procesador, el programa y el mundo de afuera"), "cream")
    i = s.info
    s.load("course", "course-lamp")
    s.use("course")
    units = [("I", t("The bit", "El bit"), t("numbers, letters and errors", "números, letras y errores"), 14),
             ("II", t("The gate", "La compuerta"), t("Boolean algebra, adders, registers", "álgebra de Boole, sumadores, registros"), 13),
             ("III", t("The processor", "El procesador"), t("arithmetic, memory and control", "aritmética, memoria y control"), 42),
             ("IV", t("The program", "El programa"), t("the 8086 and its assembly", "el 8086 y su assembler"), 7),
             ("V", t("The outside world", "El mundo de afuera"), t("interrupts, DMA and peripherals", "interrupciones, DMA y periféricos"), 13)]
    rx, ry, top = i["riser"]
    left = 478
    for z, (roman, name, what, topics) in zip(i["level"], units):
        x, y = s.at(rx, ry, z + .9)
        s.path(f"M{n(x + 5)} {n(y)}H{left - 12}", "teal", 1.4)
        s.dot(x, y, 4.5, "teal")
        s.text(left, y + 7, roman, 22, "orange", bold=.02)
        s.text(left + 38, y + 7, name, 22, "ink", bold=.02)
        s.text(left + 38, y + 28, what, 15, "muted")
        s.text(left + 38, y + 47, t(f"{topics} topics", f"{topics} temas"), 15, "muted")

    name, beat = "MATEO", 1.8                                    # the byte on the ground floor spells it in ASCII
    dur = beat * len(name)
    times = [q * beat for q in range(len(name))]

    def body(moving):
        for b, (x, y, z) in enumerate(i["lamps"]):
            vals = [(ord(c) >> (7 - b)) & 1 for c in name]
            for v in (0, 1):
                show = [int(q == v) for q in vals]
                if any(show):
                    on = anim("opacity", show, times, dur, True) if moving else ""
                    with s.group(on, f'opacity="{show[0]}"'):
                        if v:
                            s.use("course-lamp", extra=f'transform="translate({s.shift(x, y, z)})"')
                        with s.plane((x, .85, 0), "y"):
                            s.text(0, 0, str(v), .5, "floor.orange" if v else "floor.muted", "middle", bold=.02)
        x, y = s.at(rx, ry, i["level"][0] + .9)
        for q, c in enumerate(name):
            on = anim("opacity", [int(z == q) for z in range(len(name))], times, dur, True) if moving else ""
            with s.group(on, f'opacity="{int(q == 0)}"'):
                s.text(left + 118, y + 47, f"{ord(c):08b} = {c}", 15, "orange", bold=.012)
        if moving:                                               # the signal climbs from the bit to the outside world
            d = s.line((rx - .9, ry, .12), (rx, ry, .12), (rx, ry, top))
            for q in range(4):
                go = f'<animateMotion path="{d}" dur="6s" begin="{n(-q * 1.5)}s" repeatCount="indefinite"/>'
                s.dot(0, 0, 4.6, "#ffffff", inner=go)
                s.dot(0, 0, 2.8, "#12a08f", inner=go)

    s.both(body)
    return s.svg()


# ── three grants, one production line ─────────────────────────────────────

def vision(theme, t):
    s = Scene(theme, "vision", t("Three grants as a production line: sensors, rice grains and cotton seeds",
                                 "Tres becas como una línea de producción: sensores, granos de arroz y semillas de algodón"), "blue")
    i = s.info
    s.load("vision", "vision-front", *(f"vision-grain{q}" for q in range(4)))
    s.use("vision")
    for x, year, what in ((-8.55, "2024", t("IoT for health", "IoT en salud")), (-3.0, "2025", t("Measuring rice grains", "Medición de arroz")),
                          (5.1, "2026", t("Cotton", "Algodón"))):
        with s.plane((x, -.93, 0), "y"):
            s.text(0, 0, year, .62, "floor.orange", bold=.02)
            s.text(width(year, .62) + .22, 0, what, .5, "floor.ink")
    x0, x1, y0, y1, B = i["belt"]
    rnd = random.Random(5)
    count, dur = 15, 15
    lanes = [y0 + (y1 - y0) * ((q * .382 + .1) % 1) for q in range(count)]

    def body(moving):
        for q in range(count):
            y, phase = lanes[q], (q + rnd.random() * .5) / count
            x = x0 + (x1 - x0) * phase
            a, b = s.shift(x0, y, B), s.shift(x1, y, B)
            extra = f'transform="translate({s.shift(x, y, B)})"'
            move = anim("transform", [a, b], [0, dur], dur, transform="translate", begin=-phase * dur) if moving else ""
            with s.group(move, extra):
                s.use(f"vision-grain{q % 4}")
                f0, f1 = (i["camera"] - .62 - x0) / (x1 - x0), (i["camera"] + .62 - x0) / (x1 - x0)
                on = anim("opacity", [0, 1, 0], [0, f0 * dur, f1 * dur], dur, True, begin=-phase * dur) if moving else ""
                c = [(u, v, .1) for u, v in ((-.19, -.15), (.19, -.15), (.19, .15), (-.19, .15))]
                p = [(s.at(*w)) for w in c]
                s.path("M" + "L".join(f"{n(u)} {n(v)}" for u, v in p) + "Z", "#ff7a3c", 1.8, inner=on, extra=f'opacity="{0 if moving else int(f0 < phase < f1)}"')

        # what the camera sees
        ox, oy, oz, w, h = i["display"]
        with s.plane((ox, oy, oz + h), "z"):
            cid = "scr" if moving else "scs"
            s.define(f'<clipPath id="{cid}"><path d="M0 0H{w}V{h}H0Z"/></clipPath><clipPath id="{cid}b"><path d="M{w * .42:.2f} 0H{w}V{h}H{w * .42:.2f}Z"/></clipPath>')
            rr, span, grains = random.Random(12), 3.4, []
            while len(grains) < 13:
                x, y = rr.uniform(0, span), rr.uniform(.28, h - .28)
                if all(min(abs(x - g[0]), span - abs(x - g[0])) ** 2 + ((y - g[1]) * 1.2) ** 2 > .27 for g in grains):
                    grains.append((x, y, rr.uniform(0, 180), rr.uniform(.27, .34), rr.uniform(.09, .115)))
            slide = anim("transform", ["0 0", f"{span} 0"], [0, 12], 12, transform="translate") if moving else ""

            def strip(draw):
                for r in range(-1, math.ceil(w / span) + 1):
                    for x, y, a, l, b in grains:
                        s.add(f'<g transform="translate({n(x + r * span, 3)} {n(y, 3)}) rotate({n(a)})">')
                        draw(l, b)
                        s.add("</g>")
            with s.group("", f'clip-path="url(#{cid})"'), s.group(slide):
                strip(lambda l, b: s.add(f'<ellipse rx="{n(l, 3)}" ry="{n(b, 3)}" fill="#f3ead0"/>'))
            with s.group("", f'clip-path="url(#{cid}b)"'), s.group(slide):
                strip(lambda l, b: (s.add(f'<ellipse rx="{n(l + .06, 3)}" ry="{n(b + .06, 3)}" stroke="#ff8a4a" stroke-width=".035"/>'),
                                    s.path(f"M{n(-l, 3)} 0H{n(l, 3)}M0 {n(-b, 3)}V{n(b, 3)}", "#0f6d64", 1.5)))
            s.path(f"M{w * .42:.2f} 0V{h}", "screen.teal", 2)

        # pulse, 2024
        ox, oy, oz, w, h = i["pulse"]
        with s.plane((ox, oy, oz + h), "z"):
            cid = "pul" if moving else "pus"
            s.define(f'<clipPath id="{cid}"><path d="M.03 0H{w - .03}V{h}H.03Z"/></clipPath>')
            beat = [(0, 0), (.30, 0), (.36, -.12), (.42, 0), (.47, .10), (.52, -.85), (.57, .42), (.62, 0), (.72, -.20), (.82, 0), (1, 0)]
            one = w / 1.4
            d = "M" + "L".join(f"{n((r + a) * one, 3)} {n(h * .55 + b * h * .38, 3)}" for r in range(-1, 3) for a, b in beat)
            go = anim("transform", ["0 0", f"{n(one, 3)} 0"], [0, 1.5], 1.5, transform="translate") if moving else ""
            with s.group("", f'clip-path="url(#{cid})"'), s.group(go):
                s.path(d, "screen.orange", 2)

        s.use("vision-front")
        for q, c in enumerate(i["seeds"]):
            on = anim("opacity", [0, 1, 0], [0, 1 + q * .16, 5.8], 6.4, True) if moving else ""
            with s.plane(c, "y"):
                s.path("M-.1 -.1H.1V.1H-.1Z", "#12a08f", 1.5, inner=on)

    s.both(body)
    return s.svg()


# ── prizes: one team climbs three finals ──────────────────────────────────

def during(spans, dur):
    """Opacity values and times for something that is only there during [(from, to), ...]."""
    values, times = ([], []) if spans[0][0] == 0 else ([0], [0])
    for a, b in spans:
        values += [1] + ([0] if b < dur else [])
        times += [a] + ([b] if b < dur else [])
    return values, times


def jump(s, height, period, begin=0):
    """A small hop, over and over."""
    ups = [0, .55, .9, 1, .9, .55, 0, 0]
    return anim("transform", [s.shift(0, 0, height * v) for v in ups], [period * q / 7 for q in range(8)], period, transform="translate", begin=-begin)


def sparkle(s, x, y, on):
    s.add(f'<g transform="translate({n(x)} {n(y)})"><path d="M0 -10Q0 0 10 0Q0 0 0 10Q0 0 -10 0Q0 0 0 -10Z" fill="#fff" stroke="#2a3135" stroke-width=".8" opacity="0">{on}</path></g>')


def awards(theme, t):
    s = Scene(theme, "awards", t("A team climbs a staircase of three finals of the Huawei ICT Competition while the other teams wave their flags",
                                 "Un equipo sube una escalera de tres finales de la Huawei ICT Competition mientras los otros equipos agitan sus banderas"), "cream")
    i = s.info
    s.load("awards", "awards-press", "awards-lift", *frames("awards-gold", 6), *frames("awards-silver", 6), *(f"awards-walk{h}{q}" for h in range(3) for q in range(4)),
           *(f"awards-cheer{h}" for h in range(3)), *(f"awards-wave{h}{q}" for h in range(3) for q in range(2)))
    s.use("awards")
    rows = [((t("1st in Argentina", "1.º en Argentina"), .40),),
            ((t("1st in Latin America", "1.º en Latinoamérica"), .33), (t("and the Caribbean", "y el Caribe"), .30)),
            (("Second Prize", .52), (t("Global Final 2025", "Final global 2025"), .33), ("Shenzhen, China", .33))]
    for (x, y, h, w), lines in zip(i["steps"], rows):
        with s.plane((x + .18, y - .01, h), "z"):
            v = .06
            for q, (line, size) in enumerate(lines):
                size = min(size, (w - .4) / width(line, 1))
                v += size * 1.16 + (.06 if q else .0)
                s.text(0, v + (.06 if len(lines) == 1 else .08), line, size, "floor.orange" if q == 0 and len(lines) < 3 else "floor.ink", bold=.018 if q == 0 else 0)
    with s.plane((-6.4, -.75, 0), "y"):
        s.text(0, 0, "Huawei ICT Competition 2024–2025", .60, "floor.ink", bold=.018)

    x0, w, lane = i["steps"][0][0], i["steps"][0][3], i["lane"]
    ramps = [(x0 + q * w - .84, x0 + q * w, i["steps"][q - 1][2] if q else 0, i["steps"][q][2]) for q in range(3)]

    def height(x):
        z = 0
        for a, b, low, high in ramps:
            if x >= a:
                z = low + (high - low) * min(1, (x - a) / (b - a))
        return z

    stops = [-9.3, x0 + 2.55, x0 + w + 2.55, x0 + 2 * w + 2.55]
    walks, cheers, dur = [(0, 2.8), (4.2, 6.2), (7.6, 9.6)], [(2.8, 4.2), (6.2, 7.6), (9.6, 15.4)], 16
    fans = sorted(i["fans"], key=lambda f: -(f[0] * .5 + f[1] * .866))
    news = [(0, t("The Computing Track", "La categoría Computing"), t("servers, operating systems and databases", "servidores, sistemas operativos y bases de datos")),
            (2.8, t("1st in Argentina", "1.º en Argentina"), t("next, Latin America and the Caribbean", "ahora, Latinoamérica y el Caribe")),
            (6.2, t("1st in Latin America and the Caribbean", "1.º en Latinoamérica y el Caribe"), t("next, the Global Final in China", "ahora, la final global en China")),
            (9.6, t("Second Prize at the Global Final", "Second Prize en la final global"), t("against teams from 48 countries", "contra equipos de 48 países"))]
    colors = ("#dd6530", "#3fae9f", "#e6bd3c", "#5d8cad", "#f4f3ec")

    def bunting(a, b, sag, count, moving, late):
        """A string of pennants between two points, swaying."""
        def at(f):
            return s.at(*(p + (q - p) * f for p, q in zip(a[:2], b[:2])), a[2] + (b[2] - a[2]) * f - sag * 4 * f * (1 - f))
        s.path("M" + "L".join("{} {}".format(*map(n, at(q / 24))) for q in range(25)), "#2a3135", 1.1)
        for c in range(len(colors)):
            shapes = []
            for phase in range(5):
                d = ""
                for q in range(c, count, len(colors)):
                    (x1, y1), (x2, y2) = at((q + .12) / count), at((q + .88) / count)
                    lean = 3.4 * math.sin(phase * math.pi / 2 + q * .7)
                    d += f"M{n(x1)} {n(y1)}L{n(x2)} {n(y2)}L{n((x1 + x2) / 2 + lean)} {n((y1 + y2) / 2 + 13 - abs(lean) * .3)}Z"
                shapes.append(d)
            s.path(shapes[0], "#2a3135", .8, colors[c], anim("d", shapes, [q * .45 for q in range(5)], 1.8, begin=-late) if moving else "")

    def body(moving):
        rnd = random.Random(8)
        for x, y, z in i["racks"]:                               # the servers, busy
            with s.plane((x, y, z), "z"):
                for row in range(7):
                    for q in range(4):
                        c = ("#6fdccb", "#6fdccb", "#f2c14e", "#ff8a4a")[rnd.randrange(4)]
                        on = [1] + [rnd.randrange(2) for _ in range(5)]
                        p = rnd.uniform(.9, 2.2)
                        s.dot(.12 + q * .12, -.115 - row * .30, .038, c, anim("opacity", on, [p * v / 6 for v in range(6)], p, True) if moving else "")
                    s.path(f"M.62 {n(-.115 - row * .30, 3)}H.76", "#9aa5a8", 1.1)
        x, y, z, w1, h1 = i["screen"]
        with s.plane((x, y, z + h1), "z"):                       # a globe that turns, with a plane around it
            r = .80
            with s.group("", 'transform="translate(1.2 1.12)"'):
                s.add(f'<circle r="{r}" fill="#1f5a62"/>')
                for v in (-.42, 0, .42):
                    s.path(f"M{n(-math.sqrt(r * r - v * v), 3)} {v}H{n(math.sqrt(r * r - v * v), 3)}", "#6fdccb", .9)
                for q in range(6):
                    turn = [f"M0 {-r}C{n(1.333 * r * math.sin(a), 3)} {-r} {n(1.333 * r * math.sin(a), 3)} {r} 0 {r}" for a in (math.pi * (e / 8 - .5) for e in range(9))]
                    s.path(turn[q + 1], "#6fdccb", .9, inner=anim("d", turn, [e * .75 for e in range(9)], 6, begin=-q) if moving else "")
                s.add(f'<circle r="{r}" stroke="#6fdccb" stroke-width=".03"/>')
                orbit = "M-1.02 .30C-.7 -.55 .7 -.95 1.02 -.45C1.3 .1 -.6 1.0 -1.02 .30Z"
                s.path(orbit, "#f2c14e", .9, extra='stroke-dasharray=".07 .07"')
                fly = f'<animateMotion path="{orbit}" dur="5s" rotate="auto" repeatCount="indefinite"/>' if moving else ""
                s.add(f'<path d="M.17 0L-.03 .035L-.10 .17H-.15L-.10 .03L-.17 .025L-.20 .08H-.23L-.21 0L-.23 -.08H-.20L-.17 -.025L-.10 -.03L-.15 -.17H-.10L-.03 -.035Z" fill="#fff">{fly}</path>')
            for v, (big, small) in enumerate((("179", t("teams", "equipos")), ("48", t("countries", "países")))):
                s.text(2.42, .74 + v * .98, big, .62, "screen.yellow", bold=.02)
                s.text(2.42, 1.09 + v * .98, small, .28, "screen.ink")
        (ax, ay, az), (bx, by, bz) = i["towers"]
        bunting((ax, ay, az), (x, y, z + h1), .5, 9, moving, 0)
        bunting((x + w1, y, z + h1), (bx, by, bz), 1.15, 25, moving, .8)
        for cup, (x, y, z) in enumerate(i["cups"]):              # the trophies turn
            kind = "silver" if cup == 2 else "gold"
            hold = anim("opacity", *during([(0, cheers[2][0]), (cheers[2][1], dur)], dur), dur, True) if moving and cup == 2 else ""
            with s.group(hold, f'transform="translate({s.shift(x, y, z)})" opacity="{int(moving or cup < 2)}"'):
                for q in range(6 if moving else 1):
                    s.use(f"awards-{kind}{q}", anim("opacity", [int(e == q) for e in range(6)], [e * .22 for e in range(6)], 1.32, True) if moving else "", f'opacity="{int(q == 0)}"')
        s.define('<radialGradient id="beam" gradientUnits="userSpaceOnUse" cx="0" cy="0" r="330"><stop stop-color="#fff6d2" stop-opacity=".62"/><stop offset="1" stop-color="#fff6d2" stop-opacity="0"/></radialGradient>'
                 '<radialGradient id="pop"><stop stop-color="#fff"/><stop offset=".35" stop-color="#fffbe6" stop-opacity=".75"/><stop offset="1" stop-color="#fffbe6" stop-opacity="0"/></radialGradient>')
        for q, tower in enumerate(i["towers"]):
            a, b = s.at(*tower)
            lo, hi = ((-24, 30), (112, 172))[q]
            swing, ts = ease([lo, hi, lo], [0, 3.2 + q * .9, 6.4 + q * 1.8], 6)
            with s.group("", f'transform="translate({n(a)} {n(b)})"'):
                s.add(f'<path d="M0 0L325 -44A330 330 0 0 1 325 44Z" fill="url(#beam)" transform="rotate({(lo + hi) / 2})">' + (anim("transform", [n(v) for v in swing], ts, ts[-1], transform="rotate") if moving else "") + "</path>")

        for q, (x, y, h) in enumerate(fans):
            with s.group("", f'transform="translate({s.shift(x, y)})"'):
                if not moving:
                    s.use(f"awards-wave{h}{q % 2}")
                    continue
                v, ts = during(cheers, dur)
                for loud in (0, 1):                              # always waving, and wild when the team wins
                    beat = (1.0 + .13 * (q % 4), .42 + .04 * (q % 3))[loud]
                    with s.group(anim("opacity", v if loud else [1 - a for a in v], ts, dur, True), f'opacity="{1 - loud}"'), \
                            s.group(jump(s, (.07, .34)[loud], (1.0, .62)[loud] + .05 * (q % 4), q * .17)):
                        for e in range(2):
                            s.use(f"awards-wave{h}{e}", anim("opacity", [1 - e, e], [0, beat / 2], beat, True, begin=-q * .13), f'opacity="{1 - e}"')
        s.use("awards-press")
        for who in range(3):
            back = who * .72
            if not moving:
                x = stops[3] - back
                s.use("awards-lift" if who == 1 else f"awards-cheer{who}", extra=f'transform="translate({s.shift(x, lane, height(x))})"')
                continue
            for (a, b), xa, xb in zip(walks, stops, stops[1:]):
                xa, xb = xa - back, xb - back
                marks = [xa] + [v for r in ramps for v in r[:2] if xa < v < xb] + [xb]
                s.walk([f"awards-walk{who}{q}" for q in range(4)], [(a + (b - a) * (v - xa) / (xb - xa), (v, lane, height(v))) for v in marks], dur, .7)
            for k, ((a, b), x) in enumerate(zip(cheers, stops[1:])):
                x -= back
                with s.group(anim("opacity", *during([(a, b)], dur), dur, True), f'opacity="0" transform="translate({s.shift(x, lane, height(x))})"'), s.group(jump(s, .38, .6, who * .2)):
                    s.use("awards-lift" if (who, k) == (1, 2) else f"awards-cheer{who}")
        if moving:
            s.walk([f"awards-walk{q}0" for q in (0,)], [(15.4, (stops[3], lane, height(stops[3]))), (16, (stops[3] + .1, lane, height(stops[3])))], dur)
            for (a, b), star in zip(cheers, i["stars"]):
                x, y = s.at(*star)
                for k, (dx, dy) in enumerate(((-20, 8), (18, 20), (4, -8), (-12, 26))):
                    at = a + .1 + k * .32
                    sparkle(s, x + dx, y + dy, anim("opacity", [0, 0, 1, 0], [0, at, at + .15, at + .55], dur))
            for k, spot in enumerate(i["press"]):                # flashes, all along
                x, y = s.at(*spot)
                ts, vs, at = [0], [0], .5 + k * .37
                while at < dur - .4:
                    near = any(a <= at <= b for a, b in cheers)
                    ts += [at, at + .05, at + .22]
                    vs += [0, 1, 0]
                    at += rnd.uniform(.45, .9) if near else rnd.uniform(1.4, 2.6)
                s.dot(x, y, 46, "url(#pop)", inner=anim("opacity", vs, ts, dur), extra='opacity="0"')
            for stage, count in enumerate((16, 22, 64)):         # confetti, more each time
                x, y = s.at(x0 + (stage + .5) * w, 2.4, i["steps"][stage][2])
                for k in range(count):
                    at, fall = cheers[stage][0] + .05 + rnd.random() * (.5, .5, 3.2)[stage], 1.5 + rnd.random() * 1.0
                    wide, rise = (70, 85, 190)[stage], (120, 140, 215)[stage]
                    a, b = x + rnd.uniform(-wide, wide), y - rnd.uniform(rise * .8, rise * 1.05)
                    drift = rnd.uniform(-26, 26)
                    go = anim("transform", [f"{n(a)} {n(b)}", f"{n(a)} {n(b)}", f"{n(a + drift)} {n(b + rise * .55)}", f"{n(a)} {n(b + rise * 1.1)}"], [0, at, at + fall / 2, at + fall], dur, transform="translate")
                    with s.group(go + anim("opacity", *during([(at, at + fall)], dur), dur, True), 'opacity="0"'):
                        s.add(f'<path d="M-3.5 -2H3.5V2H-3.5Z" fill="{colors[k % 5]}" stroke="#2a3135" stroke-width=".6"><animateTransform attributeName="transform" type="rotate" from="0" to="{rnd.choice((-360, 360))}" dur="{n(.7 + rnd.random())}s" repeatCount="indefinite"/></path>')
        for q, (at, big, small) in enumerate(news if moving else news[-1:]):
            end = news[q + 1][0] if moving and q < 3 else dur
            with s.group(anim("opacity", *during([(at, end)], dur), dur, True) if moving else "", f'opacity="{int(q == 0)}"'):
                s.text(28, 46, big, 24, "orange", bold=.02)
                s.text(28, 70, small, 16, "muted")

    s.both(body)
    return s.svg()


# ── the talk ──────────────────────────────────────────────────────────────

def talk(theme, t):
    s = Scene(theme, "talk", t("A talk about measuring rice grains, and the room stands up at the end",
                               "Una charla sobre medir granos de arroz, y la sala que se para al final"), "blue")
    i = s.info
    s.load("talk", "talk-point", "talk-cheer", *(f"talk-{k}{h}" for k in ("sit", "up") for h in range(3)))
    s.use("talk")
    s.text(28, 48, t("Best presentation", "Mejor exposición"), 27, "orange", bold=.02)
    for q, row in enumerate((t("in Resistencia, at the 3rd Latin", "de Resistencia, en el 3.er Simposio"), t("American Symposium on Education,", "Latinoamericano de Educación,"),
                             t("Technology and Science", "Tecnología y Ciencia"))):
        s.text(28, 76 + q * 21, row, 16, "ink")
    x, y, z, w, h = i["screen"]
    dur, last = 14, 8.4
    shown = [(0, 3.6), (3.6, last), (last, dur)]
    rnd = random.Random(12)
    grains = []
    while len(grains) < 11:
        g = (rnd.uniform(.4, w - .4), rnd.uniform(.35, h - .35))
        if all((g[0] - a) ** 2 + ((g[1] - b) * 1.3) ** 2 > .62 for a, b, _ in grains):
            grains.append((*g, rnd.uniform(0, 180)))

    def grain(cx, cy, a, l, b, inner=""):
        s.add(f'<ellipse rx="{l}" ry="{b}" fill="#ecd9a4" stroke="#2a3135" stroke-width=".03" transform="translate({n(cx, 3)} {n(cy, 3)}) rotate({n(a)})"/>')

    def body(moving):
        A = lambda *a, **k: anim(*a, **k) if moving else ""
        with s.plane((x, y, z + h), "z"):
            with s.group(A("opacity", *during(shown[:1], dur), dur, True), f'opacity="{int(moving)}"'):
                for q, (cx, cy, a) in enumerate(grains):          # found one after another
                    grain(cx, cy, a, .34, .12)
                    s.add(f'<ellipse rx=".42" ry=".20" stroke="#dd6530" stroke-width=".045" opacity="0" transform="translate({n(cx, 3)} {n(cy, 3)}) rotate({n(a)})">'
                          + A("opacity", [0, 1], [0, .6 + q * .22], dur, True) + "</ellipse>")
            with s.group(A("opacity", *during(shown[1:2], dur), dur, True), 'opacity="0"'):
                grain(w / 2, 1.05, 0, 1.45, .46)
                l, r = w / 2 - 1.45, w / 2 + 1.45
                for side, edge, far in ((-1, l, .25), (1, r, w - .25)):  # the caliper closes on it
                    d = [f"M{n(v, 3)} .42V1.68M{n(v, 3)} 1.05h{n(side * .22, 3)}" for v in (far, far, edge, edge)]
                    s.path(d[0], "#0f6d64", 3.2, inner=A("d", d, [0, 3.8, 5.0, dur], dur))
                s.text(w / 2, 2.22, t("0.3 % error", "0,3 % de error"), .44, "floor.orange", "middle", bold=.018,
                       extra='opacity="0"', inner=A("opacity", [0, 1], [0, 5.1], dur, True))
            with s.group(A("opacity", *during(shown[2:], dur), dur, True), f'opacity="{int(not moving)}"'):
                s.text(w / 2, 1.15, t("Best presentation", "Mejor exposición"), .56, "floor.orange", "middle", bold=.018)
                for q in range(7):
                    grain(w / 2 - 1.8 + q * .6, 1.72, (q * 47) % 60 - 30, .22, .085)
        sx, sy, sz = i["speaker"]
        with s.group("", f'transform="translate({s.shift(sx, sy, sz)})"'):
            if moving:
                with s.group(anim("opacity", *during([(0, last)], dur), dur, True)):
                    s.use("talk-point", anim("transform", [s.shift(0, 0), s.shift(.22, 0), s.shift(.22, 0), s.shift(0, 0), s.shift(0, 0)], [0, .5, 1.6, 2.1, 3], 3, transform="translate"))
                with s.group(anim("opacity", *during([(last, dur)], dur), dur, True), 'opacity="0"'), s.group(jump(s, .25, .7)):
                    s.use("talk-cheer")
            else:
                s.use("talk-cheer")
        for q, (cx, cy, c) in enumerate(sorted(i["seats"], key=lambda v: -(v[0] * .5 + v[1] * .866))):
            up = last + .3 + (q * 7 % 15) * .09
            with s.group("", f'transform="translate({s.shift(cx, cy)})"'):
                s.use(f"talk-sit{c}", A("opacity", *during([(0, up)], dur), dur, True), "" if moving else 'opacity="0"')
                with s.group(A("opacity", *during([(up, dur)], dur), dur, True), 'opacity="0"' if moving else ""):
                    s.use(f"talk-up{c}", anim("transform", [s.shift(0, 0, v) for v in (0, .10, 0)], [0, .2, .4], .4, transform="translate", begin=-q * .07) if moving else "")

    s.both(body)
    return s.svg()


# ── Nodux ─────────────────────────────────────────────────────────────────

def nodux(theme, t):
    d = load("nodux.json")
    s = Scene(theme, "nodux", t("Nodux solves a steel frame, checks every bar against the code and picks new profiles for it",
                                "Nodux resuelve un pórtico de acero, verifica cada barra según la norma y le elige perfiles nuevos"), "blue")
    i = s.info
    k = i["frames"]
    s.load("nodux", *frames("nodux-", k), "nodux-check", "nodux-sized")
    s.use("nodux")
    dur, check, sized, end, sweep = 16, 5.2, 10.2, 15.2, 1.2
    low, high, left, right = s.h * .92, 40, 90, 545
    x, y, z, w, h = i["board"]
    bars, fail = len(d["bars"]), sum(u > 1 for u in d["use"])
    before_, after_ = map(round, d["kg"])
    num = lambda v: t(v, v.replace(".", ",")) + " %"
    kilos = lambda v: t(f"{v:,.0f}", f"{v:,.0f}".replace(",", ".")) + " kg"
    steps = (t("It solves the structure", "Calcula la estructura"), t("It checks every bar", "Verifica cada barra"), t("It sizes the bars", "Dimensiona las barras"))
    fitted = lambda line, size, room=w - .44: min(size, room / width(line, 1))

    def sheet(page):
        """What the board says at each step."""
        if page == 0:
            s.text(.22, .56, "Nodux", .46, "screen.orange", bold=.018)
            s.text(w - .22, .56, "SAP2000", .40, "screen.teal", "end")
            s.text(.22, .93, t("largest difference", "diferencia máxima"), .27, "screen.muted")
            for q, (a, v) in enumerate(((t("Linear", "Lineal"), "0.000"), ("P-Delta", "0.028"), (t("Direct analysis", "Análisis directo"), "0.030"))):
                v0 = 1.12 + q * .64
                s.path(f"M.22 {n(v0)}H{n(w - .22)}", "#4d8086", 1)
                s.text(.22, v0 + .43, a, min(.30, (w - .64 - width(num(v), .38)) / width(a, 1)), "screen.ink")
                s.text(w - .22, v0 + .44, num(v), .38, "screen.yellow", "end", bold=.012)
        elif page == 1:
            s.text(.22, .56, "CIRSOC 301", .46, "screen.orange", bold=.018)
            line = t(f"{fail} of {bars} bars do not pass", f"{fail} de {bars} barras no verifican")
            s.text(.22, 1.00, line, fitted(line, .34), "screen.ink", bold=.012)
            for q, (c, line) in enumerate((("#3fae9f", t("strength to spare", "le sobra resistencia")), ("#ecc03a", t("near its limit", "cerca del límite")), ("#e0483a", t("does not pass", "no verifica")))):
                v0 = 1.30 + q * .56
                s.path(f"M.36 {n(v0 + .22)}H.86", c, 8)
                s.text(1.14, v0 + .33, line, fitted(line, .32, w - 1.36), "screen.ink")
        else:
            line = t("New profiles", "Perfiles nuevos")
            s.text(.22, .56, line, fitted(line, .46), "screen.orange", bold=.018)
            line = t(f"all {bars} bars pass", f"las {bars} barras verifican")
            s.text(.22, 1.00, line, fitted(line, .34), "screen.ink", bold=.012)
            for q, (line, v) in enumerate(((t("before", "antes"), before_), (t("after", "después"), after_))):
                v0 = 1.20 + q * .54
                s.path(f"M.22 {n(v0)}H{n(w - .22)}", "#4d8086", 1)
                s.text(.22, v0 + .38, line, .30, "screen.muted")
                s.text(w - .22, v0 + .39, kilos(v), .36, "screen.ink", "end")
            line = t(f"{kilos(before_ - after_)} less steel", f"{kilos(before_ - after_)} menos de acero")
            s.path(f"M.22 2.28H{n(w - .22)}", "#4d8086", 1)
            s.text(.22, 2.74, line, fitted(line, .38), "screen.yellow", bold=.014)

    def body(moving):
        if not moving:
            s.use("nodux-check")
            with s.plane((x, y, z + h), "z"):
                sheet(1)
            s.text(28, 44, steps[1], 22, "ink", bold=.018)
            return
        move = .7                                                # push, let go, push again and stay
        turn = [math.acos(1 - 2 * (q + .5) / k) / math.pi * move for q in range(k - 1)]
        up, down = lambda at: [at + v for v in turn], lambda at: [at + v for v in turn]
        a, b, c, e = up(.3), down(2.0), up(3.4), down(end)
        clip = lambda name, shape, ts: s.define(f'<clipPath id="{name}"><path d="{shape[0]}">{anim("d", shape, ts, dur)}</path></clipPath>')
        above, below = (lambda v: f"M0 0H840V{n(v)}H0Z"), (lambda v: f"M0 {n(v)}H840V{s.h}H0Z")
        before, after = (lambda v: f"M0 0H{n(v)}V{s.h}H0Z"), (lambda v: f"M{n(v)} 0H840V{s.h}H{n(v)}Z")
        ts = [0, check, check + sweep, dur]
        clip("old", [above(s.h), above(s.h), above(high), above(high)], [0, check, check + sweep, check + sweep + .01])
        clip("new", [below(v) for v in (low, low, high, high)], ts)
        ts = [0, sized, sized + sweep, dur]
        clip("was", [after(v) for v in (0, left, right, right)], [0, sized, sized + sweep, dur])
        clip("now", [before(v) for v in (left, left, right, 840)], [0, sized, sized + sweep, sized + sweep + .01])
        for q in range(k):
            if q == k - 1:
                spans = [(a[-1], b[0]), (c[-1], check)]
            elif q == 0:
                spans = [(0, a[0]), (b[-1], c[0]), (e[-1], dur)]
            else:
                spans = [(a[q - 1], a[q]), (b[k - 2 - q], b[k - 1 - q]), (c[q - 1], c[q]), (e[k - 2 - q], e[k - 1 - q])]
            s.use(f"nodux-{q}", anim("opacity", *during(spans, dur), dur, True), f'opacity="{int(q == 0)}"')
        for name, clips, span in ((f"nodux-{k - 1}", ("old",), (check, check + sweep)), ("nodux-check", ("new", "was"), (check, sized + sweep)), ("nodux-sized", ("now",), (sized, e[0]))):
            with s.group(anim("opacity", *during([span], dur), dur, True), f'opacity="0" clip-path="url(#{clips[0]})"'), \
                    s.group("", f'clip-path="url(#{clips[-1]})"'):
                s.use(name)
        blink = [q * .45 for q in range(1, 8)]                   # the bars that fail
        with s.group(anim("opacity", [0, 0] + [(q % 2) * .85 for q in range(1, 8)] + [0], [0, check + sweep + .2] + [check + sweep + .2 + v for v in blink] + [sized], dur), 'opacity="0"'):
            for p in i["fails"]:
                s.path(s.line(*p), "#ffb3a6", 3.2)
        with s.group(anim("opacity", *during([(check, check + sweep)], dur), dur, True), 'opacity="0"'):
            s.path(f"M{left} 0H{right}", "#3fae9f", 2.2, inner=anim("transform", [f"0 {n(low)}", f"0 {n(low)}", f"0 {high}"], [0, check, check + sweep], dur, transform="translate"))
        with s.group(anim("opacity", *during([(sized, sized + sweep)], dur), dur, True), 'opacity="0"'):
            s.path(f"M0 {high}V{n(low)}", "#3fae9f", 2.2, inner=anim("transform", [f"{left} 0", f"{left} 0", f"{right} 0"], [0, sized, sized + sweep], dur, transform="translate"))
        for page, spans in enumerate(([(0, check), (e[0], dur)], [(check, sized)], [(sized, e[0])])):
            with s.group(anim("opacity", *during(spans, dur), dur, True), f'opacity="{int(page == 0)}"'), s.plane((x, y, z + h), "z"):
                sheet(page)
            with s.group(anim("opacity", *during(spans, dur), dur, True), f'opacity="{int(page == 0)}"'):
                s.text(28, 44, steps[page], 22, "ink", bold=.018)

    s.both(body)
    s.text(28, 68, t("sway drawn 10 times larger", "deformada dibujada 10 veces más grande"), 15, "muted")
    return s.svg()


# ── LockIT! ───────────────────────────────────────────────────────────────

def lockit(theme, t):
    s = Scene(theme, "lockit", t("A courier leaves a parcel in a smart locker and the buyer picks it up later",
                                 "Un repartidor deja un paquete en un locker y el comprador lo retira más tarde"), "cream")
    i = s.info
    s.load("lockit", "lockit-open", "lockit-full", *frames("lockit-courier"), *frames("lockit-free"), *frames("lockit-buyer"),
           *frames("lockit-happy"), "lockit-courier-still", "lockit-buyer-still")
    s.use("lockit")
    van, door, lane, front = i["van"], i["door"], i["lane"], i["front"]
    A, D, E, dur = (van, lane, 0), (door, lane, 0), (door, front, 0), 15
    states = [(0, t("On its way", "En camino")), (4.6, t("In the locker", "En el locker")), (10.6, t("Picked up", "Retirado"))]

    def body(moving):
        if not moving:
            s.use("lockit-full")
            s.use("lockit-courier0", extra=f'transform="translate({s.shift(-3.4, lane)})"')
            s.text(28, 48, states[1][1], 24, "orange", bold=.02)
            return
        s.use("lockit-open", anim("opacity", [0, 1, 0, 1, 0], [0, 3.6, 4.6, 10.6, 11.2], dur, True), 'opacity="0"')
        s.use("lockit-full", anim("opacity", [0, 1, 0, 1, 0], [0, 4.6, 5.5, 9.8, 10.6], dur, True), 'opacity="0"')
        s.walk(frames("lockit-courier"), [(0, A), (3.6, D)], dur)
        s.walk(["lockit-courier-still"], [(3.6, D), (3.9, E), (4.6, E)], dur)
        s.walk(frames("lockit-free"), [(4.6, E), (4.9, D), (8.0, (van + .3, lane, 0))], dur)
        far = (8.2, lane, 0)
        s.walk(["lockit-buyer-still"], [(10.6, E), (10.9, D)], dur)
        s.walk(frames("lockit-happy"), [(10.9, D), (14.6, far)], dur)
        s.walk(frames("lockit-buyer"), [(6.2, far), (9.4, D), (9.8, E), (10.6, E)], dur)
        for q, (at, label) in enumerate(states):
            end = states[q + 1][0] if q < 2 else dur
            ts = ([0] if at else []) + [at] + ([end] if end < dur else [])
            vs = ([0] if at else []) + [1] + ([0] if end < dur else [])
            with s.group(anim("opacity", vs, ts, dur, True), f'opacity="{int(q == 0)}"'):
                s.text(28, 48, label, 24, "orange", bold=.02)
        x, y, z, w, h = i["terminal"]
        with s.plane((x, y, z + h), "z"):
            on = anim("opacity", [1, 0, 1, 0, 1], [0, 3.6, 5.5, 9.8, 11.2], dur, True)
            s.path("M.16 .16h.14v.14h-.14ZM.42 .16h.14v.14h-.14ZM.16 .42h.14v.14h-.14ZM.44 .44h.05m.07 0v.12m-.12 0h.05", "screen.ink", 2, inner=on)
            off = anim("opacity", [0, 1, 0, 1, 0], [0, 3.6, 5.5, 9.8, 11.2], dur, True)
            s.path("M.18 .38l.13 .14l.24 -.30", "#7fe0a0", 3.4, inner=off, extra='opacity="0"')

    s.both(body)
    return s.svg()


# ── Pandu ─────────────────────────────────────────────────────────────────

def pandu(theme, t):
    s = Scene(theme, "pandu", t("A production line: a sentence becomes a chair, gets its materials, has its picture taken and ends as a set of plans",
                                "Una línea de producción: una frase se vuelve una silla, recibe sus materiales, le sacan una foto y termina en planos"), "cream")
    i = s.info
    s.load(*(f"pandu{q}" for q in ("", "-crew", "-machine", "-booth", "-card", "-plain", "-chair", "-plotter")))
    s.use("pandu")
    y, B = i["belt"]
    y += .55
    dur, inlet, outlet, (bx, bw) = 12, i["inlet"], i["outlet"], i["booth"]
    asks = [t("a wooden chair", "una silla de madera"), t("now in light oak", "ahora en roble claro"), t("show it at sunset", "mostrala al atardecer"), t("and the plans, please", "y haceme los planos")]
    names = [t("Chat and MCP", "Chat y MCP"), t("3D model", "Modelo 3D"), t("Materials", "Materiales"), "Render", t("CAD plans", "Planos CAD")]
    each = dur / len(asks)
    s.text(28, 44, t("80 tools for Claude, over MCP", "80 herramientas para Claude, por MCP"), 20, "ink", bold=.015)
    s.text(28, 67, t("models, materials and renders made on your own GPU", "modelos, materiales y renders hechos en tu propia placa"), 16, "muted")
    ox, oy, oz, w, h = i["sheet"]
    drawings = load("pandu.json")

    def sheet(lines, u, v, k):
        """Lines of the real drawing, in metres of kitchen, scaled on to the table."""
        thin, thick = [], []
        for q in lines:
            if len(q) == 5:
                (thick if q[0] else thin).append(f"M{u + q[1] * k:.3f} {v - q[2] * k:.3f}L{u + q[3] * k:.3f} {v - q[4] * k:.3f}")
        s.path("".join(thin), "#d5e6f5", .6)
        s.path("".join(thick), "#ffffff", 1.3)

    def body(moving):
        for q, (x, name) in enumerate(zip(i["labels"], names)):   # the station at work lights up
            with s.plane((x, -1.35, 0), "y"):
                s.text(0, 0, name, .78, "floor.ink", bold=.02)
                if moving and q:
                    on = anim("opacity", *during([((q - 1) * each, q * each)], dur), dur, True)
                    with s.group(on, 'opacity="0"'):
                        s.text(0, 0, name, .78, "floor.orange", bold=.034)
        with s.plane((ox, oy, oz), "y"):
            cid = "plot" if moving else "plots"
            sweep, ts = [0, 0, w, w, 0], [0, 6.5, 10.2, 11.2, dur]
            s.define(f'<clipPath id="{cid}"><path d="M0 {-h:.2f}H{w}V0H0Z">' + (anim("d", [f"M0 {-h:.2f}H{max(q, .01):.2f}V0H0Z" for q in sweep], ts, dur) if moving else "") + "</path></clipPath>")
            with s.group("", f'clip-path="url(#{cid})"'):
                k = (w - .5) / 8.0
                sheet(drawings["section"], .42, -.42, k)
                sheet(drawings["plan"], .42, -1.62, k * .9)
        if moving:
            at = [s.shift(ox + q, 0) for q in sweep]
            s.use("pandu-plotter", anim("transform", at, ts, dur, transform="translate"), f'transform="translate({at[0]})"')
        else:
            s.use("pandu-plotter", extra=f'transform="translate({s.shift(ox + w, 0)})"')

        def ride(name, a, b, count, late=0, hold=.08):
            """Copies of something carried from a to b along the belt."""
            for q in range(count):
                f = (q + late) / count % 1
                p = f'transform="translate({s.shift(a + (b - a) * f, y, B)})"'
                with s.group(anim("transform", [s.shift(a, y, B), s.shift(b, y, B)], [0, dur], dur, transform="translate", begin=-f * dur) if moving else "", p):
                    s.use(name, anim("opacity", [0, 1, 1, 0], [0, dur * hold, dur * .97, dur], dur, begin=-f * dur) if moving else "")

        def before(x):
            """Clip whatever goes into an opening at x."""
            cid = f"in{round(x * 10)}{'m' if moving else 's'}".replace("-", "_")
            s.define(f'<clipPath id="{cid}"><path d="M0 0H{n(s.at(x, y, 0)[0])}V{s.h}H0Z"/></clipPath>')
            return s.group("", f'clip-path="url(#{cid})"')

        ride("pandu-chair", bx + bw - 1.0, i["end"] - .5, 2, .45, 0)
        s.use("pandu-booth")
        with before(bx):
            ride("pandu-plain", outlet - .8, bx + .9, 1, .62, 0)
        s.use("pandu-machine")
        with before(inlet):
            ride("pandu-card", inlet - 2.5, inlet + .9, 2, .35)
        x0, y0, z0, w0, h0 = i["window"]
        with s.plane((x0, y0, z0 + h0), "z"):                    # the mesh being built
            pts = [(.35, .78), (.62, .30), (.98, .22), (1.22, .55), (1.05, .80), (.72, .62)]
            for q, f in enumerate([(0, 1, 5), (1, 2, 5), (2, 3, 5), (3, 4, 5), (4, 0, 5)]):
                on = anim("opacity", [0, 1, 0], [0, .4 + q * .45, 3.6], 4, True) if moving else ""
                s.path("M" + "L".join(f"{pts[v][0]} {pts[v][1]}" for v in f) + "Z", "screen.teal", 1.5, inner=on)
        x0, y0, z0 = i["face"]                                   # the assistant blinks, and passes the order on
        with s.plane((x0, y0, z0), "z"):
            for q in (-.10, .10):
                s.add(f'<ellipse cx="{q}" cy="0" rx=".045" ry=".07" fill="#6fdccb">' + (anim("ry", [.07, .07, .01, .07], [0, 2.7, 2.8, 2.9], 3) if moving else "") + "</ellipse>")
        if moving:
            d = s.line(*i["cable"])
            for q in range(3):
                s.dot(0, 0, 3.4, "#ffffff", inner=f'<animateMotion path="{d}" dur="2.4s" begin="{n(-q * .8)}s" repeatCount="indefinite"/>')
        # the photo, and the flash that takes it
        x0, y0, z0, w0, h0 = i["photo"]
        flash = 2 * each + .9
        with s.group(anim("opacity", [0, 0, 1, 1, 0], [0, flash + .2, flash + .9, dur - .5, dur], dur) if moving else "", f'opacity="{int(not moving)}"'):
            with s.plane((x0, y0, z0 + h0), "z"):
                s.define(f'<linearGradient id="dusk{int(moving)}" x2="0" y2="1"><stop stop-color="#5b4a78"/><stop offset=".55" stop-color="#e8844f"/><stop offset=".8" stop-color="#f7c873"/></linearGradient>')
                s.add(f'<path d="M0 0H{w0}V{h0}H0Z" fill="url(#dusk{int(moving)})"/><circle cx="{w0 * .72:.2f}" cy=".74" r=".20" fill="#fff0c2"/><path d="M0 {h0 * .74:.2f}H{w0}V{h0}H0Z" fill="#8a5a3c"/>')
            a, b = s.at(x0 + w0 * .36, y0, z0 + .12)
            s.use("pandu-chair", extra=f'transform="translate({n(a)} {n(b)}) scale(.78) translate({n(-s.at(0, 0, 0)[0])} {n(-s.at(0, 0, 0)[1])})"')
        x0, y0, z0, w0, h0 = i["light"]
        with s.plane((x0, y0 - .01, z0 + h0), "z"):
            s.add(f'<path d="M.05 .05H{w0 - .05:.2f}V{h0 - .05:.2f}H.05Z" fill="#fff3c4"/>')
        s.use("pandu-crew")
        if moving:
            a, b = s.at(x0 + w0 / 2, y0, z0 + h0 / 2)
            s.define('<radialGradient id="flash"><stop stop-color="#ffffff"/><stop offset=".3" stop-color="#fffbe6" stop-opacity=".8"/><stop offset="1" stop-color="#fffbe6" stop-opacity="0"/></radialGradient>')
            s.dot(a, b, 95, "url(#flash)", inner=anim("opacity", [0, 0, 1, 0, .9, 0], [0, flash, flash + .06, flash + .2, flash + .26, flash + .6], dur), extra='opacity="0"')

        x, top = s.at(*i["asks"])                                # what the operator types
        for q, words in enumerate(asks if moving else asks[:1]):
            wide = width(words, 17) + 26
            left = max(16, x - wide * .32)
            on = anim("opacity", *during([(q * each, (q + 1) * each)], dur), dur, True) if moving else ""
            with s.group(on, f'opacity="{int(q == 0)}"'):
                s.add(f'<path d="M{n(left + 10)} {n(top - 52)}h{n(wide - 20)}q10 0 10 10v14q0 10 -10 10h{n(-(wide - 20) + x - left + 4)}l-9 12l-1 -12h{n(-(x - left) + 6)}q-10 0 -10 -10v-14q0 -10 10 -10Z" fill="#fbf8ee" stroke="#2a3135" stroke-width="1.4"/>')
                s.text(left + 13, top - 29, words, 17, "floor.ink")

    s.both(body)
    return s.svg()


# ── CrowdWisdom ───────────────────────────────────────────────────────────

def crowd(theme, t):
    d = load("crowdwisdom.json")
    final, days, at = d["final"], d["days"], d["at"]
    s = Scene(theme, "crowd", t("People talk about stocks on Reddit, a language model ranks them and a wheel picks others at random. A big screen draws how much each portfolio gains",
                                "La gente habla de acciones en Reddit, un modelo de lenguaje las ordena y una ruleta elige otras al azar. Una pantalla grande dibuja cuánto gana cada cartera"), "blue")
    i = s.info
    s.load("crowd", "crowd-machine", *(f"crowd-talk{q}{e}" for q in range(6) for e in range(2)), *(f"crowd-watch{q}{e}" for q in range(4) for e in range(2)),
           *frames("crowd-spin", 2), *frames("crowd-note", 2))
    s.use("crowd")
    percent = lambda v: f"{'+' if v > 0 else ''}{round(v * 100)} %"
    dur, go, stop = 20, 1.0, 13.0
    when = lambda day: go + (stop - go) * day / (days - 1)
    for x, line in ((-9.3, t("Reddit talks", "Reddit opina")), (-4.9, t("an AI scores the posts", "una IA puntúa los mensajes")), (2.3, t("a wheel picks at random", "una ruleta elige al azar"))):
        with s.plane((x, -1.38, 0), "y"):
            s.text(0, 0, line, .50, "floor.ink", bold=.012)
    s.text(28, 44, t("Can Reddit beat chance?", "¿Reddit le gana al azar?"), 22, "ink", bold=.018)
    s.text(28, 68, t("One portfolio follows Reddit, 200 pick at random", "Una cartera sigue a Reddit y 200 eligen al azar"), 16, "muted")

    bx, by, bz, w, h = i["board"]
    x0, x1, y0, y1, lo, hi = 1.0, w - 2.40, .95, h - .55, -.25, 1.88
    X = lambda day: x0 + (x1 - x0) * day / (days - 1)
    Y = lambda v: y1 - (y1 - y0) * (v - lo) / (hi - lo)

    def curve(values):
        """Hundredths of a unit, as steps from the point before."""
        ps = [(round(X(0) * 100), round(Y(0) * 100))] + [(round(X(a) * 100), round(Y(v / 100) * 100)) for a, v in zip(at, values)]
        return f"M{ps[0][0]} {ps[0][1]}l" + "".join(f"{b[0] - a[0]}{b[1] - a[1]:+d} " for a, b in zip(ps, ps[1:])).strip()

    thin = 100 / i["x"][0]
    s.define('<g id="chance" transform="scale(.01)">' + "".join(f'<path d="{"".join(curve(v) for v in d["random"][q::10])}" stroke="#8fc7c4" stroke-width="{n(.7 * thin, 2)}" opacity=".34"/>' for q in range(10)) + "</g>")
    s.define(f'<g id="reddit" transform="scale(.01)"><path d="{curve(d["reddit"])}" stroke="#163c42" stroke-width="{n(5 * thin, 2)}"/><path d="{curve(d["reddit"])}" stroke="#ff8a4a" stroke-width="{n(2.8 * thin, 2)}"/></g>')
    names = t("Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec", "ene feb mar abr may jun jul ago sep oct nov dic").split()

    def body(moving):
        with s.plane((bx, by, bz + h), "z"):
            for v in (0, .5, 1, 1.5):
                s.path(f"M{x0} {n(Y(v), 3)}H{n(x1, 3)}", "#4d8086" if v else "#9cc4c4", .8 if v else 1.2)
                s.text(x0 - .12, Y(v) + .10, percent(v), .30, "screen.muted", "end")
            for m, day in d["months"].items():
                s.text(X(day) + .06, h - .20, names[int(m) - 1], .31, "screen.muted")
            cid = "race" if moving else "races"
            full = f"M0 0H{n(x1 + .05, 3)}V{h}H0Z"
            s.define(f'<clipPath id="{cid}"><path d="{full}">' + (anim("d", [f"M0 0H{n(v, 3)}V{h}H0Z" for v in (x0, x0, x1 + .05)], [0, go, stop], dur) if moving else "") + "</path></clipPath>")
            with s.group("", f'clip-path="url(#{cid})"'):
                s.add('<use href="#chance"/><use href="#reddit"/>')
            s.text(x0, .62, "Reddit", .46, "screen.orange", bold=.02)
            right = x0 + width("Reddit", .46) + .2
            steps = list(zip([0] + [when(a) for a in at], [0] + d["reddit"]))
            for q, (a, v) in enumerate(steps if moving else steps[-1:]):
                b = steps[q + 1][0] if moving and q + 1 < len(steps) else dur
                with s.group(anim("opacity", *during([(a, b)], dur), dur, True) if moving else "", f'opacity="{int(q == 0)}"'):
                    s.text(right, .62, percent(v / 100), .46, "screen.orange", bold=.02)
            s.text(x1, .60, t("200 at random", "200 al azar"), .32, "screen.teal", "end")
            if moving:
                ps = [f"{n(X(0), 3)} {n(Y(0), 3)}"] * 2 + [f"{n(X(a), 3)} {n(Y(v / 100), 3)}" for a, v in zip(at, d["reddit"])]
                s.dot(0, 0, .12, "#fff", inner=anim("transform", ps, [0, go] + [when(a) for a in at], dur, transform="translate"))
            with s.group(anim("opacity", *during([(stop + .3, dur)], dur), dur, True) if moving else "", f'opacity="{int(not moving)}"'):
                for v, what, c in ((final["best"], t("luckiest", "máximo"), "screen.muted"), (final["p95"], t("needed", "necesario"), "screen.teal"),
                                   (final["reddit"], "Reddit", "screen.orange"), (final["mean"], t("average", "promedio"), "screen.muted")):
                    s.path(f"M{n(x1, 3)} {n(Y(v), 3)}H{n(x1 + .16, 3)}", c, 2)
                    line = f"{percent(v)} {what}"
                    s.text(x1 + .24, Y(v) + .11, line, min(.34, (w - x1 - .34) / width(line, 1)), c, bold=.012 if "muted" not in c else 0)
                s.path(f"M{x0} {n(Y(final['p95']), 3)}H{n(x1, 3)}", "screen.teal", 1.4, extra='stroke-dasharray=".12 .10"')

        if moving:                                               # both send their picks to the screen
            for wire, c in zip(i["wires"], ("#ff8a4a", "#6fdccb")):
                path = s.line(*wire)
                for q in range(3):
                    s.dot(0, 0, 3.6, "#fff", inner=f'<animateMotion path="{path}" dur="2.1s" begin="{n(-q * .7)}s" repeatCount="indefinite"/>', extra=f'stroke="{c}" stroke-width="1.6"')

        # notes ride into the machine
        a, b, y, z = i["belt"]
        cid = "gate" if moving else "gates"
        s.define(f'<clipPath id="{cid}"><path d="M0 0H{n(s.at(b, y, 0)[0])}V{s.h}H0Z"/></clipPath>')
        with s.group("", f'clip-path="url(#{cid})"'):
            for q in range(4):
                f = q / 4
                with s.group(anim("transform", [s.shift(a + .3, y, z), s.shift(b + .5, y, z)], [0, 4.4], 4.4, transform="translate", begin=-f * 4.4) if moving else "",
                             f'transform="translate({s.shift(a + .3 + (b - a) * f, y, z)})"'):
                    s.use(f"crowd-note{q % 2}", anim("opacity", [0, 1, 1], [0, .35, 4.4], 4.4, begin=-f * 4.4) if moving else "")
        s.use("crowd-machine")
        x, y, z, w1, h1 = i["screen"]
        with s.plane((x, y, z + h1), "z"):                       # the ranking of the day, best rated first
            for q, (date, rows) in enumerate(d["ranking"] if moving else d["ranking"][-1:]):
                first = when(days * q / len(d["ranking"])) if q else 0
                last = when(days * (q + 1) / len(d["ranking"])) if q + 1 < len(d["ranking"]) else dur
                with s.group(anim("opacity", *during([(first, last)], dur), dur, True) if moving else "", f'opacity="{int(q == 0)}"'):
                    month, day = names[int(date[5:7]) - 1], int(date[8:])
                    s.text(.14, .36, t(f"{month} {day}", f"{day} {month}"), .27, "screen.muted")
                    s.text(w1 - .14, .36, t("buy 3", "compra 3"), .27, "screen.orange", "end")
                    for r, (ticker, v) in enumerate(rows[:5]):
                        c = "screen.orange" if r < 3 else "screen.muted"
                        s.text(.14, .76 + r * .33, ticker, .31, c, bold=.014 if r < 3 else 0)
                        s.path(f"M1.15 {n(.66 + r * .33, 3)}H{n(1.15 + max(.03, v) * 1.5, 3)}", c, 5.5)
            if moving:
                s.path(f"M.05 0H{n(w1 - .05, 3)}", "#6fdccb", 1.2, inner=anim("transform", ["0 .1", f"0 {n(h1 - .1, 2)}", "0 .1"], [0, 1.1, 2.2], 2.2, transform="translate"), extra='opacity=".7"')
        a, b = s.at(*i["lamp"])
        s.dot(a, b, 5, "#ff8a4a", anim("fill", ["#ff8a4a", "#7a4630"], [0, .5], 1, True) if moving else "", 'stroke="#2a3135" stroke-width="1.2"')

        x, y, z, r = i["wheel"]
        with s.plane((x, y, z), "z"):
            spin = []
            for turn_, (a, b) in enumerate(((0, 1188), (1188, 2160))):
                spin += [(2.6 * turn_ + 2.1 * f, a + (b - a) * (1 - (1 - f) ** 3)) for f in (0, .1, .2, .3, .45, .6, .8, 1)]
            with s.group(anim("transform", [n(v) for _, v in spin], [a for a, _ in spin], 5.2, transform="rotate") if moving else ""):
                for q in range(10):
                    a, b = math.tau * q / 10, math.tau * (q + 1) / 10
                    s.path(f"M0 0L{n(r * math.sin(a), 3)} {n(-r * math.cos(a), 3)}A{r} {r} 0 0 1 {n(r * math.sin(b), 3)} {n(-r * math.cos(b), 3)}Z", "#2a3135", 1,
                           ("#e6bd3c", "#3fae9f", "#f4f3ec", "#5d8cad", "#9aa5a8")[q % 5])
            s.dot(0, 0, .16, "#465158", extra='stroke="#2a3135" stroke-width=".03"')
            s.path(f"M-.17 {n(-r - .26, 3)}H.17L0 {n(-r + .12, 3)}Z", "#2a3135", 1.2, "#dd6530")

        def stands(name, x, y, spans, hop=0, late=0):
            """A figure with two poses. The second one is there during the spans."""
            with s.group("", f'transform="translate({s.shift(x, y)})"'):
                if not moving:
                    s.use(f"{name}0")
                    return
                v, ts = during(spans, dur)
                s.use(f"{name}0", anim("opacity", [1 - a for a in v], ts, dur, True), f'opacity="{1 - v[0]}"')
                with s.group(anim("opacity", v, ts, dur, True), f'opacity="{v[0]}"'), s.group(jump(s, hop, .62, late) if hop else ""):
                    s.use(f"{name}1")

        stands("crowd-spin", *i["spinner"], [(2.6 * q, 2.6 * q + .7) for q in range(7)] if moving else [])
        good = [(when(at[q]), when(at[q + 1])) for q in range(len(at) - 1) if d["reddit"][q + 1] - d["reddit"][q] >= 10 or d["reddit"][q] >= 100]
        joined = [good[0]]
        for a, b in good[1:]:
            if a - joined[-1][1] < .02:
                joined[-1] = (joined[-1][0], b)
            else:
                joined.append((a, b))
        stands("crowd-watch0", *i["reddit"], joined, .3)
        for q, (x, y, look) in enumerate(sorted(i["watch"], key=lambda v: -(v[0] * .5 + v[1] * .866))):
            stands(f"crowd-watch{look}", x, y, [(a, b) for a, b in joined if b - a > .5 or q % 2] + [(stop + .3 + q * .12, dur - 1.2 + q * .1)], .28, q * .21)

        rnd = random.Random(4)
        words = ["NVDA", "TSLA", "PLTR", "RKLB", "ASTS", "MSTR", "INTC", "LUNR", "AMD", "HOOD"]
        talkers = sorted(enumerate(i["talkers"]), key=lambda v: -(v[1][0] * .5 + v[1][1] * .866))
        spoken = []
        for q, (x, y, look) in talkers:
            beats = [(rnd.uniform(0, .5) + 1.0 * ((q * 4) % 9) / 3 + 4 * e) for e in range(5)]
            spans = [(a, min(a + 1.9, dur)) for a in beats if a < dur - .5]
            stands(f"crowd-talk{look}", x, y, spans)
            spoken += [(q, x, y, e, a, b) for e, (a, b) in enumerate(spans if moving else [(0, dur)] * (q % 3 == 0))]
        for q, x, y, e, a, b in spoken:
            word, up = words[(q * 3 + e) % 10], (q + e) % 3 != 1
            u, v = s.at(x, y, 1.86)
            wide = width(word, 14) + 30
            with s.group(anim("opacity", *during([(a, b)], dur), dur, True) if moving else "", f'opacity="{int(not moving or a == 0)}" transform="translate({n(max(u, wide / 2 + 6))} {n(v)})"'):
                with s.group(anim("transform", ["0 5", "0 5", "0 0"], [0, a, a + .18], dur, transform="translate") if moving else ""):
                    s.add(f'<path d="M{n(-wide / 2 + 7)} -31h{n(wide - 14)}q7 0 7 7v9q0 7 -7 7h{n(-wide / 2 + 13)}l-6 8l-6 -8h{n(-wide / 2 + 13)}q-7 0 -7 -7v-9q0 -7 7 -7Z" fill="#fbf8ee" stroke="#2a3135" stroke-width="1.3"/>')
                    s.text(-wide / 2 + 8, -14.6, word, 14, "floor.ink")
                    m = wide / 2 - 13
                    s.add(f'<path d="{f"M{n(m - 5)} -15.5h10l-5 -9Z" if up else f"M{n(m - 5)} -23.5h10l-5 9Z"}" fill="{"#168a7c" if up else "#c0352b"}"/>')
        with s.group(anim("opacity", *during([(stop + .3, dur)], dur), dur, True) if moving else "", f'opacity="{int(not moving)}"'):
            s.text(28, 91, t(f"It beat {round(final['share'] * 100)} % of them. It needed 95 %", f"Le ganó al {round(final['share'] * 100)} %. Necesitaba 95 %"), 16, "orange", bold=.012)

    s.both(body)
    return s.svg()


SCENES = dict(banner=banner, awards=awards, vision=vision, talk=talk, nodux=nodux, course=course, lockit=lockit,
              pandu=pandu, crowd=crowd)
