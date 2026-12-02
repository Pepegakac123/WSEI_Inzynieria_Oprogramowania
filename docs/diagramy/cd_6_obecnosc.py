from cdgen import Diagram

d = Diagram(2000, 960)

cw, ch = d.cls("Klient", 60, 120, "Klient", ref="diagram 1")
lw, lh = d.cls("Licznik", 400, 60, "LicznikNieobecnosci", improved=True, attrs=[
    "- wymogZadatkuDo: Date [0..1]",
    "- ostatniSprzeciw: Date [0..1]",
], methods=[
    "+ zarejestruj(wizyta: Wizyta): void",
    "+ nieobecnosciZ6Miesiecy(dzis: Date): int",
    "+ wymaganyZadatek(cena: Kwota, zadatekSalonu: Kwota): Kwota",
    "+ mozeZglosicSprzeciw(dzis: Date): boolean",
])
vw, vh = d.cls("Wizyta", 640, 430, "Wizyta", ref="diagram 3, metody obecności", methods=[
    "+ zeskanujKod(token: string, wZasiegu: boolean): WynikSkanu",
    "+ zglosSprzeciw(chwila: DateTime): Sprzeciw",
    "+ ocen(gwiazdki: int, komentarz: string): Ocena",
    "+ oznaczNieobecnosc(): void",
])
qw, qh = d.cls("KodQR", 1560, 120, "KodQRSalonu", ref="diagram 2")
pw, ph = d.cls("Potw", 1460, 400, "PotwierdzenieObecnosci", improved=True, attrs=[
    "- zeskanowano: DateTime",
    "- wCzasie: boolean",
    "- wZasiegu200m: boolean",
])
sw, sh = d.cls("Sprzeciw", 560, 760, "Sprzeciw", improved=True, attrs=[
    "- zgloszono: DateTime",
])
ow, oh = d.cls("Ocena", 1100, 760, "Ocena", attrs=[
    "- gwiazdki: int",
    "- komentarz: string",
    "- wystawiono: DateTime",
])
d.cls("Wynik", 60, 560, "WynikSkanu", stereotype="enumeration", attrs=[
    "POTWIERDZONO", "KOD_INNEGO_SALONU", "POZA_CZASEM", "POZA_ZASIEGIEM",
    "BRAK_ZGODY_NA_LOKALIZACJE",
])

y_c = 120 + ch / 2
d.comp(("Klient", "r", 0.5), ("Licznik", "l", (y_c - 60) / lh), mw="1", mp="1")
x_l = 400 + lw * 0.25
vx = 640
d.assoc(("Licznik", "b", 0.25), ("Wizyta", "l", 0.3), "liczy nieobecności", ma="1", mb="0..*",
        via=[(x_l, 430 + vh * 0.3)], at=0.5, ldx=-85, sa=-1)
y_p = 400 + ph / 2
d.comp(("Wizyta", "r", (y_p - 430) / vh), ("Potw", "l", 0.5), "obecność\npotwierdzona", mw="1",
       mp="0..1", ldy=-24)
x_q = 1560 + qw / 2
d.assoc(("Potw", "t", (x_q - 1460) / pw), ("KodQR", "b", 0.5), "zeskanowany kod", ma="0..*", mb="1",
        arrow="u", ldx=-80, sa=-1, sb=1)
x_s = 560 + sw / 2
d.comp(("Wizyta", "b", (x_s - vx) / vw if x_s > vx else 0.1), ("Sprzeciw", "t", 0.5), "sprzeciw\n„Byłem”",
       mw="1", mp="0..1", via=[(vx + vw * 0.1, 700), (x_s, 700)] if x_s <= vx else (), at=1.5,
       ldy=-24, sa=-1)
x_o = 1100 + ow / 2
d.comp(("Wizyta", "b", 0.8), ("Ocena", "t", 0.5), "ocena", mw="1", mp="0..1",
       via=[(vx + vw * 0.8, 700), (x_o, 700)], at=1.5, ldy=-14, sa=-1)

d.legend(60, 920, kinds=("assoc", "comp"))
d.save_png("cd_6_obecnosc.png")
