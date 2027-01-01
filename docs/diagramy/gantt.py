"""Wykres Gantta z rozdziału 5. Daty wynikają z zależności między etapami."""
from datetime import date, timedelta

from styl import render, INK, MUTED, ACCENT, IMPROVED_FILL

START = date(2027, 2, 1)
# nazwa, tygodnie, poprzednicy
ETAPY = [
    ("1. Analiza i projekt", 6, []),
    ("2. Fundament", 5, [1]),
    ("3. Salon, usługi i grafik", 10, [2]),
    ("4. Płatności i powiadomienia", 8, [2]),
    ("5. Rezerwacja i odwołania", 11, [3, 4]),
    ("6. Panel administratora", 8, [3]),
    ("7. Szybka Zamiana", 12, [5]),
    ("8. Testy i wdrożenie", 11, [7, 6]),
]
pocz, kon = [], []
for _, tyg, po in ETAPY:
    pocz.append(max([kon[p - 1] for p in po], default=0))
    kon.append(pocz[-1] + tyg)
RAZEM = max(kon)
assert RAZEM == 55, "harmonogram ma się zgadzać z COCOMO II (12,6 miesiąca)"
# zapas = o ile etap może się spóźnić, zanim ruszy najbliższy następny
zapas = [min([pocz[j] for j, e in enumerate(ETAPY) if i + 1 in e[2]], default=RAZEM) - kon[i]
         for i in range(len(ETAPY))]

X0, PX, Y0, ROW = 320, 14.6, 74, 52
W, H = 1190, Y0 + ROW * len(ETAPY) + 96
MIES = "sty lut mar kwi maj cze lip sie wrz paź lis gru".split()
o = []


def t(x, y, s, size=18, anchor="start", fill=INK, bold=False):
    b = ' font-weight="bold"' if bold else ""
    o.append(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" text-anchor="{anchor}" fill="{fill}"{b}>{s}</text>')


dol = Y0 + ROW * len(ETAPY)
o.append(f'<rect x="10" y="{Y0 + 6 * ROW}" width="{W - 20}" height="{ROW}" rx="6" fill="{IMPROVED_FILL}" fill-opacity=".55"/>')
for m in range(0, 13, 2):
    d = date(START.year + (START.month - 1 + m) // 12, (START.month - 1 + m) % 12 + 1, 1)
    x = X0 + (d - START).days / 7 * PX
    o.append(f'<line x1="{x:.1f}" y1="{Y0 - 8}" x2="{x:.1f}" y2="{dol}" stroke="#d5dfda" stroke-width="1.2"/>')
    t(x, Y0 - 18, MIES[d.month - 1] + (f" {d.year}" if m == 0 or d.month <= 2 else ""), 16, "start", MUTED)
for i, (nazwa, tyg, _) in enumerate(ETAPY):
    y = Y0 + i * ROW
    x, w = X0 + pocz[i] * PX, tyg * PX
    t(20, y + 33, nazwa, 19, bold=i == 6)
    if zapas[i]:
        o.append(f'<rect x="{x + w:.1f}" y="{y + 10}" width="{zapas[i] * PX:.1f}" height="32" rx="5" '
                 f'fill="none" stroke="{MUTED}" stroke-width="1.4" stroke-dasharray="5 4"/>')
    o.append(f'<rect x="{x:.1f}" y="{y + 10}" width="{w:.1f}" height="32" rx="5" '
             f'fill="{"#fff" if zapas[i] else ACCENT}" stroke="{ACCENT}" stroke-width="2"/>')
    t(x + w / 2, y + 32, f"{tyg} tyg.", 17, "middle", ACCENT if zapas[i] else "#fff", True)
    if zapas[i] > 5:
        t(x + w + zapas[i] * PX / 2, y + 32, f"{zapas[i]} tyg. zapasu", 16, "middle", MUTED)
    elif zapas[i]:
        t(x + w + zapas[i] * PX + 8, y + 32, f"{zapas[i]} tyg. zapasu", 16, "start", MUTED)


def romb(x, y):
    o.append(f'<path d="M{x:.1f},{y - 10} l10,10 l-10,10 l-10,-10 z" fill="{INK}"/>')


x = X0 + kon[0] * PX
romb(x + 20, Y0 + 26)
t(x + 38, Y0 + 32, "projekt zatwierdzony", 16)
koniec = START + timedelta(weeks=RAZEM)
romb(X0 + RAZEM * PX + 20, Y0 + 7 * ROW + 26)
t(X0 + pocz[7] * PX - 12, Y0 + 7 * ROW + 32, f"wdrożenie {koniec:%d.%m.%Y}", 16, "end")
y = dol + 50
o.append(f'<rect x="20" y="{y - 14}" width="40" height="22" rx="4" fill="{ACCENT}"/>')
t(70, y + 3, "ścieżka krytyczna: opóźnienie przesuwa cały projekt", 16)
o.append(f'<rect x="490" y="{y - 14}" width="40" height="22" rx="4" fill="#fff" stroke="{ACCENT}" stroke-width="2"/>')
t(540, y + 3, "etap z zapasem czasu", 16)
romb(744, y - 3)
t(762, y + 3, "kamień milowy", 16)
o.append(f'<rect x="910" y="{y - 14}" width="40" height="22" rx="4" fill="{IMPROVED_FILL}"/>')
t(960, y + 3, "usprawnienie SlotIn", 16)

render("gantt.png", f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" '
       f'font-family="Noto Sans"><rect width="100%" height="100%" fill="#fff"/>{"".join(o)}</svg>', 2)
