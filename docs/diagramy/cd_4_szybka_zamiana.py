from cdgen import Diagram

d = Diagram(2000, 1150)

cw, ch = d.cls("Klient", 60, 140, "Klient", ref="diagram 1")
kw, kh = d.cls("Kupon", 520, 60, "Kupon", improved=True, attrs=[
    "- wartosc: Kwota",
    "- wazneDo: Date",
    "- status: StatusKuponu",
], methods=[
    "+ czyWazny(salon: Salon, dzis: Date): boolean",
    "+ wykorzystaj(wizyta: Wizyta): void",
    "+ przywroc(): void",
])
d.cls("Salon", 1500, 140, "Salon", ref="diagram 2")
zw, zh = d.measure("Zadatek", ref="diagram 3")
d.cls("Zadatek", 520 + kw / 2 - zw / 2, 345, "Zadatek", ref="diagram 3")

ww, wh = d.cls("Wpis", 60, 420, "WpisNaLiscie", improved=True, attrs=[
    "- usluga: Usluga",
    "- pracownik: Pracownik [0..1]",
    "- okno: OknoCzasowe",
    "- zapisano: DateTime",
    "- zignorowaneZRzedu: int",
    "- aktywny: boolean",
], methods=[
    "+ pasujeDo(termin: ZwolnionyTermin): boolean",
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
])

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

d.cls("StatusKuponu", 1000, 250, "StatusKuponu", stereotype="enumeration", attrs=[
    "AKTYWNY", "WYKORZYSTANY", "WYGASLY",
])
d.cls("StatusOferty", 1300, 650, "StatusOferty", stereotype="enumeration", attrs=[
    "WYSLANA", "PRZYJETA", "ODRZUCONA", "WYGASLA",
])
d.cls("StanTerminu", 1580, 650, "StanTerminu", stereotype="enumeration", attrs=[
    "W_KOLEJCE", "PRZEJETY", "W_PULI",
])

y_k = 140 + ch / 2
d.assoc(("Klient", "r", 0.5), ("Kupon", "l", (y_k - 60) / kh), "posiada", ma="1", mb="0..*",
        arrow="r", ldy=-14)
d.assoc(("Kupon", "r", (y_k - 60) / kh), ("Salon", "l", 0.5), "ważny tylko w", ma="0..*", mb="1",
        arrow="r", ldy=-14)
d.assoc(("Zadatek", "t", 0.5), ("Kupon", "b", 0.5), "zamieniony na", ma="1", mb="0..1",
        arrow="u", ldx=-85, sa=1, sb=1)

x_k = 60 + cw / 2
d.assoc(("Klient", "b", 0.5), ("Wpis", "t", (x_k - 60) / ww), "zapisuje się\n{najwyżej 3 aktywne}",
        ma="1", mb="0..*", ldx=110, sa=-1, sb=-1)
x_s = 1500 + d.nodes["Salon"][2] / 2
d.comp(("Salon", "b", 0.5), ("Lista", "t", (x_s - 1300) / lw), mw="1", mp="1", sa=-1, sb=-1)
y_l = 500
d.comp(("Lista", "l", (y_l - 420) / lh), ("Wpis", "r", (y_l - 420) / wh), "zawiera\nw kolejności zapisu",
       mw="1", mp="0..*", ldy=-24)

x_w = 60 + ww * 0.3
pts = d.assoc(("Wpis", "b", 0.3), ("Zwolniony", "t", (x_w - 60) / tw), "dostaje oferty", ma="0..*",
              mb="0..*", ldx=-75, sa=-1, sb=-1)
mid_y = (pts[0][1] + pts[1][1]) / 2
d.assoc_class("Oferta", pts, end=("Oferta", "l", (mid_y - 610) / oh))

y_z = 870 + vh * 0.5
d.assoc(("Zwolniony", "r", (y_z - 800) / th), ("Wizyta", "l", 0.5), "zwalnia przy odwołaniu lub przełożeniu",
        ma="0..1", mb="1", arrow="l", ldy=-14)
x_v = 1300 + vw / 2
d.assoc(("Zwolniony", "b", 0.5), ("Wizyta", "b", 0.5), "przejęty przez nową wizytę", ma="0..1",
        mb="0..1", via=[(60 + tw / 2, 1060), (x_v, 1060)], at=1.5, ldy=-14, arrow="r", sa=-1, sb=1)

d.legend(60, 1110, kinds=("assoc", "comp"), extra=("- - - klasa asocjacyjna",))
d.save_png("cd_4_szybka_zamiana.png")
