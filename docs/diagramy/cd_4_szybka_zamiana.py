from cdgen import Diagram

d = Diagram(2000, 1590)

cw, ch = d.cls("Klient", 60, 140, "Klient", ref="diagram 1")
kw, kh = d.cls("Kupon", 520, 60, "Kupon", improved=True, attrs=[
    "- wartosc: Kwota",
    "- pozostalo: Kwota",
    "- wazneDo: Date",
    "- status: StatusKuponu",
], methods=[
    "_+ zZadatku(z: Zadatek): Kupon",
    "_+ aktywneDla(k: Klient, s: Salon): Kupon[]",
    "+ aktywuj(zajete: int, minuty: int, dzis: Date): void",
    "+ czyWazny(salon: Salon, dzis: Date): boolean",
    "+ wykorzystaj(wizyta: Wizyta): void",
    "+ przywroc(): void",
])
d.cls("Salon", 1500, 140, "Salon", ref="diagram 2")
zw, zh = d.measure("Zadatek", ref="diagram 3")
d.cls("Zadatek", 520 + kw / 2 - zw / 2, 415, "Zadatek", ref="diagram 3")

ww, wh = d.cls("Wpis", 60, 420, "WpisNaLiscie", improved=True, attrs=[
    "- usluga: Usluga",
    "- pracownik: Pracownik [0..1]",
    "- okno: OknoCzasowe",
    "- zapisano: DateTime",
    "- zignorowaneZRzedu: int",
    "- aktywny: boolean",
    "- gotowyDoPrzejecia: boolean",
], methods=[
    "+ pasujeDo(termin: ZwolnionyTermin): boolean",
    "+ zanotujZignorowanie(): void",
    "+ oznaczGotowy(): void",
    "+ wylacz(): void",
])
lw, lh = d.cls("Lista", 1300, 420, "ListaOczekujacych", improved=True, methods=[
    "+ zapisz(klient: Klient, usluga: Usluga,",
    "      okno: OknoCzasowe, pracownik:",
    "      Pracownik [0..1]): WpisNaLiscie",
    "+ aktywneWpisy(klient: Klient): int",
    "+ kolejnyPasujacy(termin: ZwolnionyTermin):",
    "      WpisNaLiscie [0..1]",
    "+ wszyscyPasujacy(termin: ZwolnionyTermin):",
    "      WpisNaLiscie[]",
    "+ poZmianie(w: Wizyta, z: ZdarzenieWizyty): void",
])
d.cls("Obserwator", 1040, 375, "ObserwatorWizyty", ref="diagram 3", stereotype="interface")

tw, th = d.cls("Zwolniony", 60, 860, "ZwolnionyTermin", improved=True, attrs=[
    "- pracownik: Pracownik",
    "- poczatek: DateTime",
    "- koniec: DateTime",
    "- stan: StanTerminu",
], methods=[
    "+ czasNaDecyzje(teraz: DateTime): int",
    "+ zaproponujKolejnej(teraz: DateTime): void",
    "+ przejmij(wpis: WpisNaLiscie): Wizyta",
    "+ wrocDoPuli(): void",
    "+ zarejestrujWizyte(w: Wizyta): void",
    "+ zajeteMinuty(): int",
    "+ rozliczNaStart(teraz: DateTime): void",
])
ow, oh = d.cls("Oferta", 600, 640, "OfertaTerminu", improved=True, attrs=[
    "- wyslano: DateTime",
    "- wygasa: DateTime",
    "- wylaczna: boolean",
    "- status: StatusOferty",
], methods=[
    "+ przyjmij(): Wizyta",
    "+ odrzuc(): void",
    "+ wygas(): void",
    "+ wycofaj(): void",
])
vw, vh = d.cls("Wizyta", 1300, 950, "Wizyta", ref="diagram 3", min_w=160)

d.cls("StatusKuponu", 1060, 178, "StatusKuponu", stereotype="enumeration", attrs=[
    "OCZEKUJACY", "AKTYWNY", "ANULOWANY", "WYKORZYSTANY", "WYGASLY",
])
d.cls("StatusOferty", 1300, 730, "StatusOferty", stereotype="enumeration", attrs=[
    "WYSLANA", "PRZYJETA", "ODRZUCONA", "WYGASLA", "WYCOFANA",
])
d.cls("StanTerminu", 1580, 730, "StanTerminu", stereotype="enumeration", attrs=[
    "W_KOLEJCE", "PRZEJETY", "W_PULI",
])

y_k = 140 + ch / 2
d.assoc(("Kupon", "l", (y_k - 60) / kh), ("Klient", "r", 0.5), "należy do", ma="0..*", mb="1",
        arrow="l", ldy=-14, nav=True)
d.assoc(("Kupon", "r", (y_k - 60) / kh), ("Salon", "l", 0.5), "ważny tylko w", ma="0..*", mb="1",
        arrow="r", ldy=-14, nav=True)
d.assoc(("Kupon", "b", 0.5), ("Zadatek", "t", 0.5), "powstał z", ma="0..1", mb="1",
        arrow="d", ldx=-100, sa=1, sb=1, nav=True)

x_k = 60 + cw / 2
d.assoc(("Wpis", "t", (x_k - 60) / ww), ("Klient", "b", 0.5), "wpis klienta\n{najwyżej 3 aktywne}",
        ma="0..*", mb="1", ldx=110, sa=-1, sb=-1, nav=True)
x_s = 1500 + d.nodes["Salon"][2] / 2
d.assoc(("Lista", "t", (x_s - 1300) / lw), ("Salon", "b", 0.5), ma="1", mb="1", sa=-1, sb=-1, nav=True)
ox_, oy_, ow2, oh2 = d.nodes["Obserwator"]
d.realize(("Lista", "t", 0.06), ("Obserwator", "r", 0.5), via=[(1300 + lw * 0.06, oy_ + oh2 / 2)])
y_l = 500
d.comp(("Lista", "l", (y_l - 420) / lh), ("Wpis", "r", (y_l - 420) / wh), "zawiera\nw kolejności zapisu",
       mw="1", mp="0..*", ldy=-24)

x_w = 60 + ww * 0.3
pts = d.assoc(("Wpis", "b", 0.3), ("Zwolniony", "t", (x_w - 60) / tw), "dostaje oferty", ma="0..*",
              mb="0..*", ldx=-75, sa=-1, sb=-1)
mid_y = (pts[0][1] + pts[1][1]) / 2
d.assoc_class("Oferta", pts, end=("Oferta", "l", (mid_y - 640) / oh))

y_z = 950 + vh * 0.5
d.assoc(("Zwolniony", "r", (y_z - 860) / th), ("Wizyta", "l", 0.5), "powstał z odwołanej lub przełożonej",
        ma="0..*", mb="1", arrow="r", ldy=-14, nav=True)
x_v = 1300 + vw / 2
d.assoc(("Zwolniony", "b", 0.5), ("Wizyta", "b", 0.5), "zajęty przez nowe wizyty", ma="0..*",
        mb="0..*", via=[(60 + tw / 2, 1235), (x_v, 1235)], at=1.5, ldy=-14, arrow="r", sa=-1, sb=1, nav=True)

ew, eh = d.cls("Strategia", 60, 1310, "StrategiaOferty", improved=True, stereotype="interface", methods=[
    "+ wyslij(t: ZwolnionyTermin, l: ListaOczekujacych,",
    "      teraz: DateTime): void",
])
d.cls("Jedna", 760, 1290, "JednaOsobaPoKolei", improved=True, methods=["+ wyslij(…): void"])
d.cls("Wszyscy", 760, 1400, "WszyscyNaraz", improved=True, methods=["+ wyslij(…): void"])
d.dep(("Zwolniony", "b", 0.2), ("Strategia", "t", 0.2 * tw / ew), "«use»", ldx=40)
for k in ("Jedna", "Wszyscy"):
    kx, ky, kw2, kh2 = d.nodes[k]
    yy = ky + kh2 / 2
    d.realize((k, "l", 0.5), ("Strategia", "r", 0.5), via=[(640, yy), (640, 1310 + eh / 2)])

d.legend(60, 1545, kinds=("assoc", "nav", "comp", "realize", "dep"), extra=("- - - klasa asocjacyjna",))
d.save_png("cd_4_szybka_zamiana.png")
