"""Prowizja z dowodem na pół strony A4: najważniejsze pola i metody.

Komplet, razem z abonamentem i konfiguracją, jest na cd_5_prowizja.
"""
from cdgen import Diagram

L, R, W = 30, 660, 430
d = Diagram(R + W + 54, 960)

d.cls("Platnosc", L, 30, "Platnosc", ["# kwota: Kwota", "# status: StatusPlatnosci"],
      abstract=True, min_w=W)
d.cls("Wizyta", R, 30, "Wizyta", ["- poczatek: DateTime", "- cenaPrzyRezerwacji: Kwota"],
      example="np. Ania, koloryzacja za 300 zł", min_w=W)
d.cls("Oplata", L, 265, "OplataMiesieczna", [
    "- okres: Miesiac", "- kwotaAbonamentu: Kwota", "- sumaProwizji: Kwota",
], example="np. rachunek salonu za styczeń", min_w=W)
d.cls("Prowizja", R, 245, "Prowizja", ["- kwota: Kwota", "- naliczono: DateTime", "- status: StatusProwizji"], [
    "_+ naliczJesliNalezy(w: Wizyta): Prowizja [0..1]",
    "+ podwaz(przez: Wlasciciel, …): ZgloszeniePodwazenia", "+ cofnij(): void",
], improved=True, example="np. 30 zł za Anię", min_w=W)
d.cls("Zgloszenie", L, 475, "ZgloszeniePodwazenia", ["- uzasadnienie: string", "- status: StatusZgloszenia"], [
    "+ uznaj(): void", "+ odrzuc(powod: string): void",
], improved=True, example="np. „Ania była u nas w maju”", min_w=W)
d.cls("Dowod", R, 700, "DowodProwizji", [
    "- dataRezerwacji: DateTime", "- minutyOdWyszukania: int", "- klientNowyWSalonie: boolean",
], improved=True, example="np. rezerwacja 4 minuty po wyszukaniu", min_w=W)
d.cls("Wyszukiwanie", L, 720, "Wyszukiwanie", ["- fraza: string", "- wykonano: DateTime"],
      improved=True, example="np. „koloryzacja Kraków”", min_w=W)


def bok(key, side, y):
    return key, side, (y - d.nodes[key][1]) / d.nodes[key][3]


d.inherit(("Oplata", "t", 0.5), ("Platnosc", "b", 0.5))
d.assoc(("Prowizja", "t", 0.5), ("Wizyta", "b", 0.5), "za pierwszą wizytę", ma="0..1", mb="1",
        arrow="u", ldx=90, sa=-1, sb=1, nav=True)
d.aggr(bok("Oplata", "r", 340), bok("Prowizja", "l", 340), "obejmuje", mw="0..1", mp="0..*", ldy=-16)
x = R + 60
d.comp(("Prowizja", "b", 60 / d.nodes["Prowizja"][2]), bok("Zgloszenie", "r", 570), "podważona przez",
       mw="1", mp="0..1", via=[(x, 570)], at=1.5, ldy=-16)
d.comp(("Prowizja", "b", 0.6), ("Dowod", "t", 0.6), "ma dowód", mw="1", mp="1", ldx=56)
d.assoc(bok("Dowod", "l", 790), bok("Wyszukiwanie", "r", 790), "wskazuje", ma="0..*", mb="1",
        arrow="l", ldy=-16)
d.legend(L, 915, kinds=("assoc", "nav", "inherit", "comp", "aggr"), improved=False)
d.save_png("cd_5_skrot.png")
