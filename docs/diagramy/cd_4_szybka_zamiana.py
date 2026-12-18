from cdgen import Diagram

d = Diagram(2000, 1230)

cw, ch = d.cls("Klient", 60, 140, "Klient", ref="diagram 1")
kw, kh = d.cls("Kupon", 520, 60, "Kupon", improved=True, attrs=[
    "- wartosc: Kwota",
    "- pozostalo: Kwota",
    "- wazneDo: Date",
    "- status: StatusKuponu",
], methods=[
    "_+ zZadatku(z: Zadatek, wazneDo: Date): Kupon",
    "_+ aktywneDla(k: Klient, s: Salon): Kupon[]",
    "+ czyWazny(salon: Salon, dzis: Date): boolean",
    "+ wykorzystaj(wizyta: Wizyta): void",
    "+ przywroc(): void",
])
d.cls("Salon", 1500, 140, "Salon", ref="diagram 2")
zw, zh = d.measure("Zadatek", ref="diagram 3")
d.cls("Zadatek", 520 + kw / 2 - zw / 2, 410, "Zadatek", ref="diagram 3")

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
    "+ oznaczGotowy(): void",
    "+ zanotujZignorowanie(): void",
    "+ wylacz(): void",
])
lw, lh = d.cls("Lista", 1300, 420, "ListaOczekujacych", improved=True, methods=[
    "+ zapisz(klient: Klient, usluga: Usluga,",
    "      okno: OknoCzasowe): WpisNaLiscie",
    "+ aktywneWpisy(klient: Klient): int",
    "+ kolejnyPasujacy(termin: ZwolnionyTermin):",
    "      WpisNaLiscie [0..1]",
    "+ wszyscyPasujacy(termin: ZwolnionyTermin):",
    "      WpisNaLiscie[]",
    "+ poZmianie(w: Wizyta, z: ZdarzenieWizyty): void",
])
d.cls("Obserwator", 1040, 330, "ObserwatorWizyty", ref="diagram 3", stereotype="interface")

tw, th = d.cls("Zwolniony", 60, 800, "ZwolnionyTermin", improved=True, attrs=[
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
    "+ czyPrzejetyWPolowie(): boolean",
])
ow, oh = d.cls("Oferta", 600, 610, "OfertaTerminu", improved=True, attrs=[
    "- wyslano: DateTime",
    "- wygasa: DateTime",
    "- wylaczna: boolean",
    "- status: StatusOferty",
], methods=[
    "+ przyjmij(): Wizyta",
    "+ odrzuc(): void",
    "+ wygas(): void",
])
vw, vh = d.cls("Wizyta", 1300, 870, "Wizyta", ref="diagram 3", min_w=160)

d.cls("StatusKuponu", 915, 225, "StatusKuponu", stereotype="enumeration", attrs=[
    "OCZEKUJACY", "AKTYWNY", "WYKORZYSTANY", "WYGASLY",
])
d.cls("StatusOferty", 1300, 650, "StatusOferty", stereotype="enumeration", attrs=[
    "WYSLANA", "PRZYJETA", "ODRZUCONA", "WYGASLA",
])
d.cls("StanTerminu", 1580, 650, "StanTerminu", stereotype="enumeration", attrs=[
    "W_KOLEJCE", "PRZEJETY", "W_PULI",
])

y_k = 140 + ch / 2
d.assoc(("Kupon", "l", (y_k - 60) / kh), ("Klient", "r", 0.5), "należy do", ma="0..*", mb="1",
        arrow="l", ldy=-14, nav=True)
d.assoc(("Kupon", "r", (y_k - 60) / kh), ("Salon", "l", 0.5), "ważny tylko w", ma="0..*", mb="1",
        arrow="r", ldy=-14, nav=True)
d.assoc(("Kupon", "b", 0.5), ("Zadatek", "t", 0.5), "powstał z", ma="0..1", mb="1",
        arrow="d", ldx=-70, sa=1, sb=1, nav=True)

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
d.assoc_class("Oferta", pts, end=("Oferta", "l", (mid_y - 610) / oh))

y_z = 870 + vh * 0.5
d.assoc(("Zwolniony", "r", (y_z - 800) / th), ("Wizyta", "l", 0.5), "powstał z odwołanej lub przełożonej",
        ma="0..1", mb="1", arrow="r", ldy=-14, nav=True)
x_v = 1300 + vw / 2
d.assoc(("Zwolniony", "b", 0.5), ("Wizyta", "b", 0.5), "wypełniony przez nowe wizyty", ma="0..1",
        mb="0..*", via=[(60 + tw / 2, 1135), (x_v, 1135)], at=1.5, ldy=-14, arrow="r", sa=-1, sb=1, nav=True)

d.legend(60, 1190, kinds=("assoc", "nav", "comp", "realize"), extra=("- - - klasa asocjacyjna",))
d.save_png("cd_4_szybka_zamiana.png")
