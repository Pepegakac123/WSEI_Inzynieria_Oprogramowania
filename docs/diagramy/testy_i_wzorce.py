"""Rysunki rozdziału 6: piramida testów oraz kod bez wzorca i z wzorcem Observer."""
from styl import render, INK, MUTED, ACCENT, IMPROVED_FILL


def t(x, y, s, size=18, anchor="start", fill=INK, bold=False):
    b = ' font-weight="bold"' if bold else ""
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" text-anchor="{anchor}" fill="{fill}"{b}>{s}</text>')


def zapisz(plik, w, h, o):
    render(plik, f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
           f'font-family="Noto Sans"><rect width="100%" height="100%" fill="#fff"/>{"".join(o)}</svg>', 2)


# --- piramida: trójkąt o wierzchołku (CX, 20), trzy poziomy z odstępem
CX, TOP, HH, HALF = 290, 20, 420, 270
POZIOMY = [
    (0.00, 0.335, ACCENT, "#fff", "10%", "e2e", "Cała aplikacja, tak jak używa jej człowiek",
     "Kamil odwołuje, Marek przyjmuje, Kamil dostaje kupon"),
    (0.355, 0.665, "#8fc7ab", INK, "20%", "integracyjne", "Kilka części razem: serwer, baza danych, kolejka",
     "100 osób klika naraz i powstaje dokładnie jedna wizyta"),
    (0.685, 1.00, IMPROVED_FILL, INK, "70%", "jednostkowe", "Jedna reguła, bez bazy i internetu",
     "zajęte 30 z 60 minut, więc kupon na 15 zł"),
]
o = []
for a, b, tlo, kolor, proc, nazwa, opis, przyklad in POZIOMY:
    y1, y2 = TOP + a * HH, TOP + b * HH
    o.append(f'<path d="M{CX - a * HALF:.1f},{y1:.1f} L{CX + a * HALF:.1f},{y1:.1f} L{CX + b * HALF:.1f},{y2:.1f} '
             f'L{CX - b * HALF:.1f},{y2:.1f} Z" fill="{tlo}"/>')
    m = (y1 + y2) / 2
    dol = 34 if a == 0 else 0   # w czubku jest miejsce tylko przy podstawie
    o.append(t(CX, m + 2 + dol, proc, 26, "middle", kolor, True))
    o.append(t(CX, m + 26 + dol, nazwa, 18, "middle", kolor))
    o.append(f'<line x1="{CX + (a + b) / 2 * HALF + 12:.1f}" y1="{m:.1f}" x2="590" y2="{m:.1f}" stroke="{MUTED}" '
             f'stroke-width="1.4" stroke-dasharray="3 5"/>')
    o.append(t(604, m - 4, opis, 19, bold=True))
    o.append(t(604, m + 24, "np. " + przyklad, 17, fill=MUTED))
zapisz("piramida_testow.png", 1150, 460, o)


# --- Observer: bez wzorca i z wzorcem
def pole(x, y, w, h, s, pod="", zielone=False, kreska=False):
    d = ' stroke-dasharray="7 5"' if kreska else ""
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{IMPROVED_FILL if zielone else "#fff"}" '
            f'stroke="{INK}" stroke-width="2"{d}/>' + t(x + w / 2, y + h / 2 + (-3 if pod else 7), s, 19, "middle", bold=True)
            + (t(x + w / 2, y + h / 2 + 21, pod, 15, "middle", MUTED) if pod else ""))


def strzalka(x1, y1, x2, y2, kolor=INK):
    import math
    k = math.atan2(y2 - y1, x2 - x1)
    g = "".join(f'L{x2 - 14 * math.cos(k + s):.1f},{y2 - 14 * math.sin(k + s):.1f} M{x2},{y2} ' for s in (.45, -.45))
    return f'<path d="M{x1},{y1} L{x2},{y2} M{x2},{y2} {g}" fill="none" stroke="{kolor}" stroke-width="2"/>'


SLUCHACZE = [("Lista oczekujących", "szuka zastępcy"), ("Prowizja", "nalicza opłatę"),
             ("Licznik nieobecności", "zapisuje nieobecność")]
o = [t(20, 34, "Bez wzorca", 22, bold=True), t(610, 34, "Z wzorcem Observer", 22, bold=True),
     f'<line x1="575" y1="14" x2="575" y2="390" stroke="#d5dfda" stroke-width="2"/>']
o.append(pole(20, 170, 170, 70, "Wizyta", "zna wszystkich"))
o.append(pole(610, 170, 150, 70, "Wizyta", "„zmiana stanu”"))
for i, (n, pod) in enumerate(SLUCHACZE):
    y = 70 + i * 100
    o.append(strzalka(190, 205, 308, y + 35))
    o.append(pole(310, y, 240, 70, n, pod, True))
    o.append(pole(910, y, 240, 70, n, pod, True))
    o.append(f'<line x1="910" y1="{y + 35}" x2="852" y2="{y + 35}" stroke="{ACCENT}" stroke-width="2" stroke-dasharray="6 5"/>')
o.append(f'<rect x="806" y="70" width="46" height="270" rx="8" fill="{ACCENT}"/>')
o.append(f'<text transform="translate(836 205) rotate(-90)" font-size="19" font-weight="bold" fill="#fff" '
         f'text-anchor="middle">ogłoszenie</text>')
o.append(strzalka(760, 205, 804, 205, ACCENT))
o.append(t(20, 380, "Nowa funkcja = zmiana w kodzie wizyty", 17, fill=MUTED))
o.append(t(610, 380, "Nowa funkcja = kolejny słuchacz, wizyta bez zmian", 17, fill=MUTED))
zapisz("wzorzec_observer.png", 1170, 405, o)
