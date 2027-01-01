"""Generator diagramów klas (oraz pakietów i C4) z ręcznym układem.

Ten sam pomysł co w ucgen.py: pozycję każdego elementu podajemy sami,
a generator liczy rozmiary z tekstu, przycina linie do krawędzi,
rysuje groty, romby, krotności i legendę. Wynik: PNG przez rsvg-convert.

Końce relacji podajemy jako klucz klasy albo krotkę (klucz, bok, ułamek),
np. ("Wizyta", "t", 0.3) = punkt na górnej krawędzi, 30% od lewej.
Boki: t (góra), b (dół), l (lewo), r (prawo).
"""
import math
from xml.sax.saxutils import escape

from PIL import ImageFont

FONTS = {
    (False, False): "/usr/share/fonts/noto/NotoSans-Regular.ttf",
    (True, False): "/usr/share/fonts/noto/NotoSans-Bold.ttf",
    (False, True): "/usr/share/fonts/noto/NotoSans-Italic.ttf",
    (True, True): "/usr/share/fonts/noto/NotoSans-BoldItalic.ttf",
}
FAMILY = "Noto Sans"
from styl import render, INK, MUTED, ACCENT, IMPROVED_FILL
REF_FILL = "#fff"

NAME_SIZE = 20
MEMBER_SIZE = 16
LINE_H = 21
PAD_X = 12

_fonts = {}


def text_width(text, size, bold=False, italic=False):
    key = (size, bold, italic)
    if key not in _fonts:
        _fonts[key] = ImageFont.truetype(FONTS[(bold, italic)], size)
    return _fonts[key].getlength(text)


def _t(x, y, text, size, anchor="middle", bold=False, italic=False, color=INK):
    stripped = text.lstrip(" ")
    text = "\u00a0" * (len(text) - len(stripped)) + stripped  # SVG zjada spacje wiodące
    style = (' font-weight="bold"' if bold else "") + (' font-style="italic"' if italic else "")
    return (f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" font-size="{size}"'
            f'{style} fill="{color}">{escape(text)}</text>')


class Diagram:
    def __init__(self, width, height):
        self.w, self.h = width, height
        self.back = []    # linie relacji (pod klasami)
        self.parts = []   # klasy i etykiety
        self.front = []   # krotności i podpisy (nad wszystkim)
        self.nodes = {}

    # ------------------------------------------------------------------ klasy
    def cls(self, key, x, y, name, attrs=(), methods=(), stereotype=None,
            abstract=False, improved=False, ref=None, min_w=0, example=None):
        """Klasa z trzema przegródkami. (x, y) = lewy górny róg.

        stereotype: np. "interface", "enumeration" (rysowane jako «…»).
        abstract: nazwa kursywą.
        improved: zielone tło, klasa wynikająca z usprawnienia.
        ref: klasa z innego diagramu, rysowana tylko z nazwą i dopiskiem.
        """
        attrs, methods = list(attrs), list(methods)
        head = []
        if stereotype:
            head.append((f"«{stereotype}»", MEMBER_SIZE, False, False, MUTED))
        head.append((name, NAME_SIZE, True, abstract, ACCENT))
        if ref:
            head.append((ref, 15, False, True, MUTED))
        if example:  # konkretny obiekt, żeby klasę dało się zrozumieć bez opisu
            head.append((example, MEMBER_SIZE, False, True, MUTED))
        widths = [text_width(t, s, b, i) for t, s, b, i, _ in head]
        widths += [text_width(m, MEMBER_SIZE) for m in attrs + methods]
        w = max(widths + [min_w]) + 2 * PAD_X
        head_h = 12 + sum(s * 1.3 for _, s, *_ in head)
        if ref:
            sections = [methods] if methods else []
        elif stereotype in ("enumeration", "datatype"):
            sections = [attrs]
        elif stereotype == "interface" and not attrs:
            sections = [methods]
        elif attrs and not methods:
            sections = [attrs]
        else:
            sections = [attrs, methods]
        body_h = sum(max(len(sec), 0) * LINE_H + (14 if sec else 10) for sec in sections)
        h = head_h + body_h
        fill = IMPROVED_FILL if improved else (REF_FILL if ref else "#fff")
        dash = ' stroke-dasharray="7 5"' if ref else ""
        out = [f'<rect x="{x}" y="{y}" width="{w:.1f}" height="{h:.1f}" fill="{fill}" '
               f'stroke="{INK}" stroke-width="2"{dash}/>']
        cy = y + 6
        for t, s, b, i, c in head:
            cy += s * 1.3
            out.append(_t(x + w / 2, cy - s * 0.3, t, s, bold=b, italic=i, color=c))
        cy = y + head_h
        for sec in sections:
            out.append(f'<line x1="{x}" y1="{cy:.1f}" x2="{x + w:.1f}" y2="{cy:.1f}" '
                       f'stroke="{INK}" stroke-width="1.5"/>')
            cy += 5 if sec else 5
            for m in sec:
                cy += LINE_H
                underline = m.startswith("_")
                text = m[1:] if underline else m
                out.append(_t(x + PAD_X, cy - 5, text, MEMBER_SIZE, anchor="start"))
                if underline:  # składowa statyczna
                    tw = text_width(text, MEMBER_SIZE)
                    out.append(f'<line x1="{x + PAD_X}" y1="{cy - 2:.1f}" x2="{x + PAD_X + tw:.1f}" '
                               f'y2="{cy - 2:.1f}" stroke="{INK}" stroke-width="1"/>')
            cy += 9 if sec else 5
        self.parts.append("".join(out))
        self.nodes[key] = (x, y, w, h)
        return w, h

    def box(self, key, x, y, w, h, title, kind=None, desc=None, fill="#fff",
            dashed=False, rx=8, person=False):
        """Pudełko C4: nazwa, [typ], opis. (x, y) = lewy górny róg."""
        dash = ' stroke-dasharray="9 6"' if dashed else ""
        out = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" '
               f'stroke="{INK}" stroke-width="2"{dash}/>']
        lines = [(title, 22, True, ACCENT)]
        if kind:
            lines.append((f"[{kind}]", 16, False, MUTED))
        if desc:
            lines += [(l, 17, False, INK) for l in desc.split("\n")]
        total = sum(s * 1.35 for _, s, *_ in lines)
        cy = y + h / 2 - total / 2
        if person:
            cx = x + w / 2
            out.insert(0, f'<circle cx="{cx}" cy="{y}" r="28" fill="{fill}" '
                          f'stroke="{INK}" stroke-width="2"/>')
        for t, s, b, c in lines:
            cy += s * 1.35
            out.append(_t(x + w / 2, cy - s * 0.3, t, s, bold=b, color=c))
        self.parts.append("".join(out))
        self.nodes[key] = (x, y, w, h)

    def package(self, key, x, y, w, h, name, items, improved=False):
        """Pakiet UML (zakładka w lewym górnym rogu) z listą klas."""
        fill = IMPROVED_FILL if improved else "#fff"
        tab_w = max(text_width(name, 20, True) + 28, 120)
        out = [f'<path d="M{x},{y} h{tab_w} v28 h{w - tab_w} v{h - 28} h{-w} Z" fill="{fill}" '
               f'stroke="{INK}" stroke-width="2"/>',
               f'<line x1="{x}" y1="{y + 28}" x2="{x + tab_w}" y2="{y + 28}" stroke="{INK}" '
               f'stroke-width="2"/>',
               _t(x + 14, y + 21, name, 20, anchor="start", bold=True, color=ACCENT)]
        for i, l in enumerate(items.split("\n")):
            out.append(_t(x + 16, y + 58 + i * 25, l, 18, anchor="start", color=INK))
        self.parts.append("".join(out))
        self.nodes[key] = (x, y + 28, w, h - 28)

    def frame(self, x, y, w, h, title, dashed=True):
        dash = ' stroke-dasharray="10 7"' if dashed else ""
        self.back.insert(0, f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="none" '
                            f'stroke="{MUTED}" stroke-width="1.6"{dash}/>'
                            + _t(x + 16, y + h - 14, title, 16, anchor="start", bold=True,
                                 color=MUTED))

    def note(self, x, y, text, size=14, anchor="start", italic=True, color=MUTED):
        for i, l in enumerate(text.split("\n")):
            self.front.append(_t(x, y + i * size * 1.35, l, size, anchor=anchor,
                                 italic=italic, color=color))

    def measure(self, name, attrs=(), methods=(), stereotype=None, ref=None, min_w=0):
        """Rozmiar klasy bez rysowania, do liczenia układu."""
        probe = Diagram(0, 0)
        return probe.cls("_", 0, 0, name, attrs, methods, stereotype, ref=ref, min_w=min_w)

    def size(self, key):
        return self.nodes[key][2], self.nodes[key][3]

    # -------------------------------------------------------------- geometria
    def _center(self, key):
        x, y, w, h = self.nodes[key]
        return x + w / 2, y + h / 2

    def _anchor(self, end):
        """Punkt na krawędzi: end = klucz albo (klucz, bok, ułamek)."""
        if isinstance(end, str):
            return None
        key, side, frac = end
        x, y, w, h = self.nodes[key]
        return {"t": (x + w * frac, y), "b": (x + w * frac, y + h),
                "l": (x, y + h * frac), "r": (x + w, y + h * frac)}[side]

    def _clip(self, key, toward):
        x, y, w, h = self.nodes[key]
        cx, cy = x + w / 2, y + h / 2
        dx, dy = toward[0] - cx, toward[1] - cy
        if dx == 0 and dy == 0:
            return cx, cy
        t = min(w / 2 / abs(dx) if dx else 1e9, h / 2 / abs(dy) if dy else 1e9)
        return cx + dx * t, cy + dy * t

    def _path(self, a, b, via):
        pa, pb = self._anchor(a), self._anchor(b)
        ka = a if isinstance(a, str) else a[0]
        kb = b if isinstance(b, str) else b[0]
        pts = [pa or self._center(ka)] + list(via) + [pb or self._center(kb)]
        if pa is None:
            pts[0] = self._clip(ka, pts[1])
        if pb is None:
            pts[-1] = self._clip(kb, pts[-2])
        return pts

    @staticmethod
    def _d(pts, radius=14):
        d = f"M{pts[0][0]:.1f},{pts[0][1]:.1f}"
        for i in range(1, len(pts) - 1):
            p0, p1, p2 = pts[i - 1], pts[i], pts[i + 1]
            l1, l2 = math.dist(p0, p1), math.dist(p1, p2)
            r = min(radius, l1 / 2, l2 / 2)
            a = (p1[0] + (p0[0] - p1[0]) * r / l1, p1[1] + (p0[1] - p1[1]) * r / l1)
            c = (p1[0] + (p2[0] - p1[0]) * r / l2, p1[1] + (p2[1] - p1[1]) * r / l2)
            d += f" L{a[0]:.1f},{a[1]:.1f} Q{p1[0]:.1f},{p1[1]:.1f} {c[0]:.1f},{c[1]:.1f}"
        return d + f" L{pts[-1][0]:.1f},{pts[-1][1]:.1f}"

    @staticmethod
    def _unit(p_from, p_to):
        dx, dy = p_to[0] - p_from[0], p_to[1] - p_from[1]
        L = math.hypot(dx, dy) or 1
        return dx / L, dy / L

    def _mult(self, pts, at_end, text, side):
        """Krotność przy końcu linii, odsunięta w bok."""
        if not text:
            return
        p, q = (pts[-1], pts[-2]) if at_end else (pts[0], pts[1])
        ux, uy = self._unit(p, q)
        nx, ny = -uy * side, ux * side
        w = text_width(text, 17, True) + 6
        off = 19 * abs(ny) + (w / 2 + 10) * abs(nx)  # tło napisu nie zachodzi na linię ani romb
        x = p[0] + ux * 24 + nx * off
        y = p[1] + uy * 24 + ny * off + 5
        self.front.append(f'<rect x="{x - w / 2:.1f}" y="{y - 15:.1f}" width="{w:.1f}" height="19" '
                          f'fill="#fff" fill-opacity="0.9"/>'
                          + _t(x, y, text, 17, bold=True, color=ACCENT))

    def _label(self, pts, text, at, dx=0, dy=0, arrow=None, size=16, italic=False):
        """Podpis relacji na odcinku: at = numer odcinka + ułamek (np. 1.5)."""
        if not text:
            return
        seg = min(int(at), len(pts) - 2)
        frac = (at - int(at)) or 0.5
        (ax, ay), (bx, by) = pts[seg], pts[seg + 1]
        x, y = ax + (bx - ax) * frac + dx, ay + (by - ay) * frac + dy
        lines = text.split("\n")
        tri = {"r": "▸", "l": "◂", "u": "▴", "d": "▾"}.get(arrow, "")
        lines[0] = f"{lines[0]} {tri}" if arrow in ("r", "d", "u") else (
            f"{tri} {lines[0]}" if arrow == "l" else lines[0])
        w = max(text_width(l, size, italic=italic) for l in lines) + 10
        h = len(lines) * (size + 5) + 4
        out = [f'<rect x="{x - w / 2:.1f}" y="{y - h / 2:.1f}" width="{w:.1f}" height="{h}" '
               f'rx="4" fill="#fff" fill-opacity="0.94"/>']
        for i, l in enumerate(lines):
            out.append(_t(x, y - h / 2 + size + 1 + i * (size + 5), l, size, italic=italic))
        self.front.append("".join(out))

    def _head(self, pts, kind, at_end=True):
        """Grot/romb na końcu ścieżki."""
        p, q = (pts[-1], pts[-2]) if at_end else (pts[0], pts[1])
        ux, uy = self._unit(p, q)        # od końca w stronę linii
        nx, ny = -uy, ux
        if kind in ("triangle", "triangle_dashed"):
            L, W = 20, 11
            b = (p[0] + ux * L, p[1] + uy * L)
            pts_s = f"{p[0]:.1f},{p[1]:.1f} {b[0] + nx * W:.1f},{b[1] + ny * W:.1f} {b[0] - nx * W:.1f},{b[1] - ny * W:.1f}"
            return f'<polygon points="{pts_s}" fill="#fff" stroke="{INK}" stroke-width="2"/>'
        if kind in ("diamond", "diamond_open"):
            L, W = 26, 9
            m = (p[0] + ux * L / 2, p[1] + uy * L / 2)
            e = (p[0] + ux * L, p[1] + uy * L)
            pts_s = (f"{p[0]:.1f},{p[1]:.1f} {m[0] + nx * W:.1f},{m[1] + ny * W:.1f} "
                     f"{e[0]:.1f},{e[1]:.1f} {m[0] - nx * W:.1f},{m[1] - ny * W:.1f}")
            fill = INK if kind == "diamond" else "#fff"
            return f'<polygon points="{pts_s}" fill="{fill}" stroke="{INK}" stroke-width="2"/>'
        if kind == "open":
            L, s = 15, 0.45
            out = []
            ang = math.atan2(-uy, -ux)
            for sign in (-1, 1):
                out.append(f'<line x1="{p[0]:.1f}" y1="{p[1]:.1f}" '
                           f'x2="{p[0] - L * math.cos(ang + sign * s):.1f}" '
                           f'y2="{p[1] - L * math.sin(ang + sign * s):.1f}" stroke="{INK}" '
                           f'stroke-width="2" stroke-linecap="round"/>')
            return "".join(out)
        return ""

    def _line(self, pts, dashed=False, width=2):
        dash = ' stroke-dasharray="9 6"' if dashed else ""
        self.back.append(f'<path d="{self._d(pts)}" fill="none" stroke="{INK}" '
                         f'stroke-width="{width}"{dash}/>')

    # ---------------------------------------------------------------- relacje
    def assoc(self, a, b, label=None, ma=None, mb=None, via=(), arrow=None, at=0.5,
              ldx=0, ldy=0, sa=1, sb=-1, nav=False):
        """Asocjacja: zwykła linia, krotności ma (przy a) i mb (przy b).

        arrow: kierunek czytania podpisu (r, l, u, d). sa/sb: strona krotności (+1/-1).
        nav=True: asocjacja skierowana, otwarty grot przy b (a zna b, b nie zna a).
        Zwraca ścieżkę, żeby dało się podpiąć klasę asocjacyjną.
        """
        pts = self._path(a, b, via)
        self._line(pts)
        if nav:
            self.back.append(self._head(pts, "open"))
        self._mult(pts, False, ma, sa)
        self._mult(pts, True, mb, sb)
        self._label(pts, label, at, ldx, ldy, arrow)
        return pts

    def comp(self, whole, part, label=None, mw="1", mp=None, via=(), at=0.5, ldx=0, ldy=0,
             sa=1, sb=-1, open_=False):
        """Kompozycja (pełny romb przy całości). open_=True daje agregację."""
        pts = self._path(whole, part, via)
        self._line(pts)
        self.back.append(self._head(pts, "diamond_open" if open_ else "diamond", at_end=False))
        self._mult(pts, False, mw, sa)
        self._mult(pts, True, mp, sb)
        self._label(pts, label, at, ldx, ldy)
        return pts

    def aggr(self, whole, part, label=None, **kw):
        return self.comp(whole, part, label, open_=True, **kw)

    def inherit(self, child, parent, via=()):
        """Dziedziczenie: pusty trójkąt przy klasie bazowej."""
        pts = self._path(child, parent, via)
        self._line(pts)
        self.back.append(self._head(pts, "triangle"))
        return pts

    def realize(self, impl, iface, via=()):
        """Realizacja interfejsu: przerywana linia i pusty trójkąt."""
        pts = self._path(impl, iface, via)
        self._line(pts, dashed=True)
        self.back.append(self._head(pts, "triangle"))
        return pts

    def dep(self, src, dst, label=None, via=(), at=0.5, ldx=0, ldy=0, italic=True):
        """Zależność: przerywana linia z otwartym grotem, np. «use»."""
        pts = self._path(src, dst, via)
        self._line(pts, dashed=True, width=1.8)
        self.back.append(self._head(pts, "open"))
        self._label(pts, label, at, ldx, ldy, italic=italic)
        return pts

    def flow(self, src, dst, label=None, via=(), at=0.5, ldx=0, ldy=0, dashed=False):
        """Strzałka C4: ciągła linia z otwartym grotem i podpisem."""
        pts = self._path(src, dst, via)
        self._line(pts, dashed=dashed)
        self.back.append(self._head(pts, "open"))
        self._label(pts, label, at, ldx, ldy, size=16)
        return pts

    def assoc_class(self, key, pts, at=0.5, end=None):
        """Przerywana linia od środka asocjacji (pts) do klasy asocjacyjnej."""
        seg = min(int(at), len(pts) - 2)
        frac = (at - int(at)) or 0.5
        (ax, ay), (bx, by) = pts[seg], pts[seg + 1]
        mid = (ax + (bx - ax) * frac, ay + (by - ay) * frac)
        target = self._anchor(end) if end else self._clip(key, mid)
        self._line([mid, target], dashed=True, width=1.6)

    # ---------------------------------------------------------------- legenda
    def legend(self, x, y, kinds=("assoc", "inherit", "comp", "aggr"), improved=True,
               extra=()):
        """Legenda „Jak czytać” w jednym wierszu."""
        items = [_t(x + 18, y + 6, "Jak czytać:", 15, anchor="start", bold=True, color=ACCENT)]
        cx = x + 18 + text_width("Jak czytać:", 15, True) + 22

        def label(t, at):
            items.append(_t(at, y + 6, t, 15, anchor="start"))
            return at + text_width(t, 15) + 30

        def seg(dashed=False):
            dash = ' stroke-dasharray="8 5"' if dashed else ""
            items.append(f'<line x1="{cx}" y1="{y}" x2="{cx + 46}" y2="{y}" stroke="{INK}" '
                         f'stroke-width="2"{dash}/>')

        names = {
            "assoc": ("asocjacja", None, False),
            "nav": ("asocjacja skierowana", "open", False),
            "inherit": ("dziedziczenie", "triangle", False),
            "comp": ("kompozycja", "diamond", False),
            "aggr": ("agregacja", "diamond_open", False),
            "realize": ("realizacja interfejsu", "triangle", True),
            "dep": ("zależność", "open", True),
        }
        for k in kinds:
            text, head, dashed = names[k]
            seg(dashed)
            if head:
                at_end = head not in ("diamond", "diamond_open")
                pts = [(cx, y), (cx + 46, y)]
                items.append(self._head(pts, head, at_end=at_end))
            cx = label(text, cx + 56)
        if improved:
            items.append(f'<rect x="{cx}" y="{y - 11}" width="40" height="22" fill="{IMPROVED_FILL}" '
                         f'stroke="{INK}" stroke-width="1.5"/>')
            cx = label("usprawnienie SlotIn", cx + 50)
        for t in extra:
            cx = label(t, cx)
        w = cx - x - 10
        self.front.append(f'<rect x="{x}" y="{y - 22}" width="{w:.1f}" height="44" rx="6" '
                          f'fill="#fafafa" stroke="#c8c8cc" stroke-width="1.2"/>' + "".join(items))
        return w

    # ------------------------------------------------------------------- zapis
    def save_png(self, path, scale=2):
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.w}" height="{self.h}" '
               f'viewBox="0 0 {self.w} {self.h}" font-family="{FAMILY}" xml:space="preserve">'
               f'<rect width="100%" height="100%" fill="#fff"/>'
               + "".join(self.back) + "".join(self.parts) + "".join(self.front) + "</svg>")
        render(path, svg, scale)
