"""Lettering, embedded renders and SMIL helpers shared by every scene.

GitHub shows SVGs as images: no scripts, no web fonts, no external files. The renders
are embedded, the lettering is drawn as outlines, and the motion is SMIL so that
everything in a scene stays in step.
"""
import base64
import json
from contextlib import contextmanager
from pathlib import Path

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.ttLib import TTFont

ROOT = Path(__file__).resolve().parent.parent
_font = TTFont(ROOT / "fonts" / "routed-gothic.ttf")
_glyphs, _cmap = _font.getGlyphSet(), _font.getBestCmap()
_upm = _font["head"].unitsPerEm

# Lettering on the page changes with the theme. Lettering on the floor ("floor.") and on
# the dark screens ("screen.") does not, because the renders are the same in both.
THEME = {
    "light": dict(ink="#20292d", muted="#56646a", orange="#b3420f", teal="#12756b", yellow="#8a6400"),
    "dark": dict(ink="#f4efdf", muted="#a3b7b7", orange="#ff9361", teal="#6fdccb", yellow="#f0c94a"),
}
FIXED = {"floor.": dict(ink="#20292d", muted="#5a686e", orange="#b3420f", teal="#0f6d64", yellow="#8a6400"),
         "screen.": dict(ink="#f4efdf", muted="#9dc0be", orange="#ff9361", teal="#6fdccb", yellow="#f6cf57")}
PAGE = {"cream": ("#f3edd9", "#e4dbba"), "blue": ("#d5dee1", "#b9c7cc"), "dark": ("#15393e", "#0a2226")}
THEMES = tuple(THEME)
W = 840


def width(text, size):
    return sum(_glyphs[_cmap[ord(c)]].width for c in text) * size / _upm


def n(v, d=2):
    v = round(v, d)
    return str(int(v)) if v == int(v) else f"{v:.{d}f}".rstrip("0")


class Scene:
    def __init__(self, theme, name, title, page="cream"):
        self.theme, self.title = theme, title
        self.info = json.loads((ROOT / "render" / f"{name}.json").read_text(encoding="utf-8"))
        self.h = self.info["h"]
        self.out, self.defs, self.used, self.flat = [], [], {}, 1
        a, b = PAGE["dark" if theme == "dark" else page]
        i = self.info
        self.define(f'<radialGradient id="page" cx=".5" cy=".46" r=".72"><stop stop-color="{a}"/><stop offset="1" stop-color="{b}"/></radialGradient>')
        # a sheet ruled along the same axes as the model
        m = " ".join(n(v, 4) for v in (*i["x"], *i["y"], *i["o"]))
        self.define(f'<pattern id="rule" width="2" height="2" patternUnits="userSpaceOnUse" patternTransform="matrix({m})">'
                    f'<path d="M0 0H2M0 0V2" stroke="{"#5fb7ab" if theme == "dark" else "#5a686e"}" stroke-width=".03"/></pattern>')
        self.add(f'<path d="M0 0H{W}V{self.h}H0Z" fill="url(#page)"/>'
                 f'<path d="M0 0H{W}V{self.h}H0Z" fill="url(#rule)" opacity="{".22" if theme == "dark" else ".13"}"/>')

    def at(self, x, y, z=0):
        """A point of the model, in metres, on the sheet."""
        i = self.info
        return tuple(i["o"][q] + x * i["x"][q] + y * i["y"][q] + z * i["z"][q] for q in (0, 1))

    def shift(self, x, y, z=0):
        a, b = self.at(x, y, z), self.at(0, 0, 0)
        return f"{n(a[0] - b[0])} {n(a[1] - b[1])}"

    def line(self, *points):
        return "M" + "L".join("{} {}".format(*map(n, self.at(*p))) for p in points)

    def color(self, c):
        for prefix, colors in FIXED.items():
            if c.startswith(prefix):
                return colors[c[len(prefix):]]
        return THEME[self.theme].get(c, c)

    def add(self, markup):
        self.out.append(markup)

    def define(self, markup):
        self.defs.append(markup)

    def load(self, *names):
        """Embed renders once each, already in their place."""
        for name in names:
            x, y, w, h = self.info["images"][name]
            data = base64.b64encode((ROOT / "render" / f"{name}.webp").read_bytes()).decode()
            self.define(f'<image id="{name}" x="{n(x)}" y="{n(y)}" width="{n(w)}" height="{n(h)}" preserveAspectRatio="none" '
                        f'href="data:image/webp;base64,{data}"/>')

    def use(self, name, inner="", extra=""):
        self.add(f'<use href="#{name}" {extra}>{inner}</use>')

    @contextmanager
    def group(self, inner="", extra=""):
        self.add(f"<g {extra}>{inner}")
        yield
        self.add("</g>")

    @contextmanager
    def plane(self, origin, up="z"):
        """Draw in metres on the floor (up="y") or on a wall (up="z"), y pointing down."""
        o, a, b = self.at(*origin), self.info["x"], self.info[up]
        self.add(f'<g transform="matrix({n(a[0], 4)} {n(a[1], 4)} {n(-b[0], 4)} {n(-b[1], 4)} {n(o[0])} {n(o[1])})">')
        self.flat = 1 / a[0]
        yield
        self.flat = 1
        self.add("</g>")

    def text(self, x, y, s, size=16, color="ink", anchor="start", inner="", extra="", bold=0):
        w = width(s, size)
        x -= {"start": 0, "middle": w / 2, "end": w}[anchor]
        k, adv, uses = size / _upm, 0, []
        for ch in s:
            name = _cmap[ord(ch)]
            if name not in self.used:
                pen = SVGPathPen(_glyphs, ntos=lambda v: str(round(v)))
                _glyphs[name].draw(pen)
                self.used[name] = (f"t{len(self.used)}", pen.getCommands())
            gid, path = self.used[name]
            if path:
                uses.append(f'<use href="#{gid}" x="{round(adv)}"/>')
            adv += _glyphs[name].width
        c = self.color(color)
        heavy = f'stroke="{c}" stroke-width="{round(bold * _upm)}" ' if bold else ""
        self.add(f'<g transform="translate({n(x, 3)} {n(y, 3)}) scale({k:.7f} {-k:.7f})" '
                 f'fill="{c}" {heavy}{extra}>{"".join(uses)}{inner}</g>')

    def path(self, d, color="ink", w=1.5, fill="none", inner="", extra=""):
        self.add(f'<path d="{d}" fill="{self.color(fill)}" stroke="{self.color(color)}" '
                 f'stroke-width="{n(w * self.flat, 4)}" {extra}>{inner}</path>')

    def pipe(self, d, color, w, inner="", extra=""):
        """A line with an ink outline, like everything in the model."""
        self.path(d, "#2a3135", w + 2, inner=inner, extra=extra)
        self.path(d, color, w, inner=inner, extra=extra)

    def dot(self, x, y, r, color="ink", inner="", extra=""):
        self.add(f'<circle cx="{n(x, 3)}" cy="{n(y, 3)}" r="{n(r, 3)}" fill="{self.color(color)}" {extra}>{inner}</circle>')

    def walk(self, frames, path, dur, step=.9):
        """Frames of a figure that follows [(second, (x, y, z)), ...] and is only there between the first and the last."""
        ts, ps = [t for t, _ in path], [self.shift(*p) for _, p in path]
        inside = [0] + ([] if ts[0] == 0 else [ts[0]]) + ([ts[-1]] if ts[-1] < dur else [])
        shown = [int(ts[0] <= t < ts[-1]) for t in inside]
        move = anim("transform", [ps[0], *ps, ps[-1]], [0, *[max(t, .001) for t in ts], dur], dur, transform="translate")
        with self.group(anim("opacity", shown, inside, dur, True), f'opacity="{shown[0]}"'):
            with self.group(move, f'transform="translate({ps[0]})"'):
                k = len(frames)
                for q, f in enumerate(frames):
                    self.use(f, "" if k == 1 else anim("opacity", [int(z == q) for z in range(k)], [z * step / k for z in range(k)], step, True),
                             "" if q == 0 else 'opacity="0"')

    def both(self, draw):
        """Draw once moving and once still, for readers who ask for less motion."""
        self.add('<g class="moving">')
        draw(True)
        self.add('</g><g class="still">')
        draw(False)
        self.add("</g>")

    def svg(self):
        glyphs = "".join(f'<path id="{i}" d="{p}"/>' for i, p in self.used.values() if p)
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {self.h}" '
                f'width="{W}" height="{self.h}" role="img" fill="none" stroke-linejoin="round" stroke-linecap="round">'
                f"<title>{self.title}</title><style>.still{{display:none}}@media(prefers-reduced-motion:reduce)"
                f"{{.moving{{display:none}}.still{{display:inline}}}}</style><defs>"
                f'<clipPath id="frame"><rect width="{W}" height="{self.h}" rx="14"/></clipPath>{"".join(self.defs)}{glyphs}</defs>'
                f'<g clip-path="url(#frame)">{"".join(self.out)}</g></svg>\n')


def anim(attr, values, times, dur, discrete=False, transform=None, begin=0):
    """One looping SMIL track. `times` are seconds from the start of the loop."""
    vals, ts = list(values), [t / dur for t in times]
    if ts[-1] < 1:
        ts.append(1)
        vals.append(vals[-1])
    tag = "animateTransform" if transform else "animate"
    kind = f' type="{transform}"' if transform else ""
    start = f' begin="{n(begin)}s"' if begin else ""
    keys = ";".join(f"{t:.4f}".rstrip("0").rstrip(".") for t in ts)
    return (f'<{tag} attributeName="{attr}"{kind} dur="{n(dur)}s"{start} repeatCount="indefinite" '
            f'calcMode="{"discrete" if discrete else "linear"}" keyTimes="{keys}" values="{";".join(map(str, vals))}"/>')
