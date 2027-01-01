from cdgen import Diagram

d = Diagram(2000, 1010)

cw, ch = d.cls("Klient", 60, 120, "Klient", ref="diagram 1")
lw, lh = d.cls("Licznik", 400, 60, "LicznikNieobecnosci", improved=True, attrs=[
    "- ostatniSprzeciw: Date [0..1]",
], methods=[
    "+ zarejestruj(wizyta: Wizyta): void",
    "+ nieobecnosciZ6Miesiecy(dzis: Date): int",
    "+ mozeZglosicSprzeciw(dzis: Date): boolean",
    "+ poZmianie(w: Wizyta, z: ZdarzenieWizyty): void",
])
d.cls("Obserwator", 1100, 60, "ObserwatorWizyty", ref="diagram 3", stereotype="interface")
vw, vh = d.cls("Wizyta", 640, 430, "Wizyta", ref="diagram 3, metody obecności", methods=[
    "+ potwierdzObecnosc(): void",
    "+ oznaczNieobecnosc(): void",
])
qw, qh = d.cls("KodQR", 1560, 120, "KodQRSalonu", ref="diagram 2")
pw, ph = d.cls("Potw", 1460, 400, "PotwierdzenieObecnosci", improved=True, attrs=[
    "- zeskanowano: DateTime",
    "- wCzasie: boolean",
    "- wZasiegu200m: boolean",
], methods=[
    "_+ zeskanuj(w: Wizyta, kod: KodQRSalonu, token: string,",
    "      wZasiegu: boolean): WynikSkanu",
])
sw, sh = d.cls("Sprzeciw", 560, 760, "Sprzeciw", improved=True, attrs=[
    "- zgloszono: DateTime",
], methods=[
    "_+ zglos(w: Wizyta, l: LicznikNieobecnosci): Sprzeciw",
])
ow, oh = d.cls("Ocena", 1100, 760, "Ocena", attrs=[
    "- gwiazdki: int",
    "- komentarz: string",
    "- wystawiono: DateTime",
], methods=[
    "_+ wystaw(w: Wizyta, gwiazdki: int, komentarz: string): Ocena",
])
d.cls("Wynik", 60, 560, "WynikSkanu", stereotype="enumeration", attrs=[
    "POTWIERDZONO", "KOD_INNEGO_SALONU", "POZA_CZASEM", "POZA_ZASIEGIEM",
    "BRAK_ZGODY_NA_LOKALIZACJE",
])

y_c = 120 + ch / 2
d.assoc(("Licznik", "l", (y_c - 60) / lh), ("Klient", "r", 0.5), "dotyczy", ma="1", mb="1", arrow="l",
        ldy=-14, nav=True)
ox_, oy_, ow2, oh2 = d.nodes["Obserwator"]
d.realize(("Licznik", "r", (oy_ + oh2 / 2 - 60) / lh), ("Obserwator", "l", 0.5))
x_l = 400 + lw * 0.25
vx = 640
d.assoc(("Licznik", "b", 0.25), ("Wizyta", "l", 0.3), "liczy nieobecności", ma="1", mb="0..*",
        via=[(x_l, 430 + vh * 0.3)], at=0.5, ldx=-85, sa=-1, nav=True)
y_p = 430 + vh * 0.5
d.assoc(("Potw", "l", (y_p - 400) / ph), ("Wizyta", "r", 0.5), "potwierdza", ma="0..1", mb="1",
        arrow="l", ldy=-14, nav=True)
x_q = 1560 + qw / 2
d.assoc(("Potw", "t", (x_q - 1460) / pw), ("KodQR", "b", 0.5), "zeskanowany kod", ma="0..*", mb="1",
        arrow="u", ldx=-80, sa=-1, sb=1, nav=True)
x_s = 560 + sw / 2
x_o = 1100 + ow / 2
d.assoc(("Sprzeciw", "t", 0.5), ("Wizyta", "b", 0.2), "sprzeciw „Byłem”\nwobec nieobecności", ma="0..1", mb="1",
        via=[(x_s, 700), (vx + vw * 0.2, 700)], at=0.5, ldx=-130, ldy=-60, sa=-1, sb=1, nav=True)
d.assoc(("Ocena", "t", 0.5), ("Wizyta", "b", 0.8), "ocenia", ma="0..1", mb="1",
        via=[(x_o, 700), (vx + vw * 0.8, 700)], at=0.5, ldx=80, ldy=10, sa=-1, sb=1, nav=True)

d.legend(60, 970, kinds=("nav", "realize"), extra=("podkreślenie = metoda statyczna",))
d.save_png("cd_6_obecnosc.png")
