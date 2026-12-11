"""Shared helpers for the profile README SVGs: fonts as paths, wrapping, images, the lion, common CSS."""

import base64
import io
import re
from pathlib import Path

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont
from PIL import Image

ROOT = Path(__file__).resolve().parent
ASSETS = ROOT / "assets"
OUT = ROOT.parent / "assets"

GOLD = "#E6BD50"
GOLD_DARK = "#A8842A"
WHITE = "#FFFFFF"
TEXT = "#BDBDBD"
MUTED = "#8C8C8C"
CARD = "#0B0B0B"
LINE = "#262626"
EASE = "cubic-bezier(.2,.8,.2,1)"


def num(v):
    s = f"{v:.1f}"
    return s[:-2] if s.endswith(".0") else s


GLYPHS = {}  # (font, glyph) -> (id, font, glyph), collected while one SVG is built


def glyph_defs():
    out = []
    for gid, font, g in GLYPHS.values():
        pen = SVGPathPen(font.glyphs, ntos=lambda v: str(round(v)))
        font.glyphs[g].draw(pen)
        out.append(f'<path id="{gid}" d="{pen.getCommands()}"/>')
    GLYPHS.clear()
    return f"<defs>{''.join(out)}</defs>" if out else ""


class Font:
    """A font whose text is turned into SVG paths, so it looks the same everywhere (GitHub blocks web fonts)."""

    def __init__(self, file):
        self.key = file
        f = TTFont(ROOT / "fonts" / file)
        self.glyphs = f.getGlyphSet()
        self.cmap = f.getBestCmap()
        self.upm = f["head"].unitsPerEm
        self.adv = f["hmtx"].metrics
        self.cap = f["OS/2"].sCapHeight / self.upm

    def _g(self, ch):
        g = self.cmap.get(ord(ch))
        if g is None:
            raise ValueError(f"glyph missing: {ch!r}")
        return g

    def width(self, text, size, ls=0):
        if not text:
            return 0
        return sum(self.adv[self._g(c)][0] for c in text) * size / self.upm + ls * (len(text) - 1)

    def d(self, text, x, y, size, ls=0, anchor="start"):
        w = self.width(text, size, ls)
        if anchor == "middle":
            x -= w / 2
        elif anchor == "end":
            x -= w
        sc = size / self.upm
        pen = SVGPathPen(self.glyphs, ntos=num)
        cx = x
        for c in text:
            g = self._g(c)
            self.glyphs[g].draw(TransformPen(pen, (sc, 0, 0, -sc, cx, y)))
            cx += self.adv[g][0] * sc + ls
        return pen.getCommands()

    def path(self, text, x, y, size, fill, ls=0, anchor="start", attrs=""):
        """Text as <use> of glyphs defined once per SVG (much smaller than one path per letter)."""
        w = self.width(text, size, ls)
        if anchor == "middle":
            x -= w / 2
        elif anchor == "end":
            x -= w
        sc = size / self.upm
        uses = []
        cx = x
        for c in text:
            g = self._g(c)
            if c != " ":
                gid = GLYPHS.setdefault((self.key, g), (f"g{len(GLYPHS)}", self, g))[0]
                uses.append(f'<use href="#{gid}" transform="matrix({sc:.5g} 0 0 {-sc:.5g} {num(cx)} {num(y)})"/>')
            cx += self.adv[g][0] * sc + ls
        return f'<g fill="{fill}" {attrs}>{"".join(uses)}</g>'

    def wrap(self, text, size, maxw, ls=0):
        lines, cur = [], ""
        for word in text.split():
            t = f"{cur} {word}".strip()
            if self.width(t, size, ls) <= maxw or not cur:
                cur = t
            else:
                lines.append(cur)
                cur = word
        if cur:
            lines.append(cur)
        return lines


ANTON = Font("anton-latin-400-normal.woff")
INTER5 = Font("inter-latin-500-normal.woff")
INTER6 = Font("inter-latin-600-normal.woff")
INTER7 = Font("inter-latin-700-normal.woff")
MONO = Font("jetbrains-mono-latin-400-normal.woff")
MONO7 = Font("jetbrains-mono-latin-700-normal.woff")


def jpeg(path, width, height=None, quality=80):
    """Image as a data URI, resized (and center-cropped when a height is given)."""
    im = Image.open(path).convert("RGB")
    if height:
        r = max(width / im.width, height / im.height)
        im = im.resize((round(im.width * r), round(im.height * r)), Image.LANCZOS)
        l, t = (im.width - width) // 2, (im.height - height) // 2
        im = im.crop((l, t, l + width, t + height))
    else:
        im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
    buf = io.BytesIO()
    im.save(buf, "JPEG", quality=quality, optimize=True, progressive=True)
    return "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode()


# The lion: one filled outline path, bounds roughly x 296-1204, y 150-1344 in its 1500 box.
_lion_src = (ASSETS / "lion.svg").read_text()
LION_D = re.findall(r'd="([^"]{1000,})"', _lion_src)[0]
LION_VB = "290 144 920 1206"


def lion_symbol(id="lion"):
    return f'<symbol id="{id}" viewBox="{LION_VB}"><path pathLength="1" d="{LION_D}"/></symbol>'


def icon_d(name):
    s = (ASSETS / "icons" / f"{name}.svg").read_text()
    return re.findall(r'<path[^>]* d="([^"]+)"', s)[0]


def rounded_rect_path(x, y, w, h, r):
    """Rounded rectangle as a path that starts top-left, for the border beams."""
    return (f"M{x + r} {y}H{x + w - r}A{r} {r} 0 0 1 {x + w} {y + r}V{y + h - r}"
            f"A{r} {r} 0 0 1 {x + w - r} {y + h}H{x + r}A{r} {r} 0 0 1 {x} {y + h - r}"
            f"V{y + r}A{r} {r} 0 0 1 {x + r} {y}Z")


def arrow(x, y, size, color, width=2.2):
    """Right arrow, (x, y) = left end of the shaft at its vertical centre."""
    h = size * 0.38
    return (f'<path d="M{num(x)} {num(y)}H{num(x + size)}M{num(x + size - h)} {num(y - h)}L{num(x + size)} {num(y)}'
            f'L{num(x + size - h)} {num(y + h)}" stroke="{color}" stroke-width="{width}" stroke-linecap="round" '
            f'stroke-linejoin="round" fill="none"/>')


def check(x, y, size, color, width=2.2):
    """Check mark, (x, y) = top-left of its box."""
    s = size
    return (f'<path d="M{num(x + s * .1)} {num(y + s * .55)}L{num(x + s * .4)} {num(y + s * .85)}L{num(x + s * .95)} '
            f'{num(y + s * .2)}" stroke="{color}" stroke-width="{width}" stroke-linecap="round" '
            f'stroke-linejoin="round" fill="none"/>')


def star(cx, cy, r, color):
    import math
    pts = []
    for i in range(10):
        a = -math.pi / 2 + i * math.pi / 5
        rr = r if i % 2 == 0 else r * 0.45
        pts.append(f"{num(cx + rr * math.cos(a))},{num(cy + rr * math.sin(a))}")
    return f'<polygon points="{" ".join(pts)}" fill="{color}"/>'


BASE_CSS = """
.a{animation-fill-mode:both}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
"""


def svg(w, h, body, css="", title=""):
    t = f"<title>{title}</title>" if title else ""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none" '
            f'role="img">{t}<style>{BASE_CSS}{css}</style>{glyph_defs()}{body}</svg>')


def save(name, content):
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / name).write_text(content)
    print(f"{name:28} {len(content) / 1024:7.1f} KB")
