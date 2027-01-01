"""Szybka Zamiana na jedną stronę A4: najważniejsze pola i metody.

Komplet pól, enumy i strategie wysyłki są na cd_4_szybka_zamiana.
"""
from cdgen import Diagram

L, R, W = 30, 660, 430   # lewa i prawa kolumna, wspólna szerokość treści
d = Diagram(R + W + 90, 1400)


def cls(key, x, y, name, example, attrs, methods, improved=True):
    return d.cls(key, x, y, name, attrs, methods, improved=improved, example=example, min_w=W)


cls("Kupon", L, 30, "Kupon", "np. 30 zł dla Kamila", [
    "- wartosc: Kwota", "- wazneDo: Date", "- status: StatusKuponu",
], ["_+ zZadatku(z: Zadatek): Kupon", "+ aktywuj(zajete: int, minuty: int, dzis: Date): void",
    "+ czyWazny(salon: Salon, dzis: Date): boolean"])
d.cls("Platnosc", R, 30, "Platnosc", ["# kwota: Kwota", "# status: StatusPlatnosci"],
      abstract=True, min_w=W)
d.cls("Zadatek", R, 205, "Zadatek", methods=["+ rozliczPoOdwolaniu(naKupon: Kwota): void"],
      example="np. 30 zł wpłacone przez Kamila", min_w=W)
cls("Klient", L, 440, "Klient", "np. Kamil, Kasia, Marek", [],
    ["+ zarezerwuj(termin: Termin): Wizyta", "+ mojeWizyty(): Wizyta[]"], improved=False)
cls("Wizyta", R, 395, "Wizyta", "np. Kamil, piątek 17:00", [
    "- poczatek: DateTime", "- status: StatusWizyty", "- darmoweOdwolanieDo: DateTime",
], ["+ potwierdz(): void", "+ odwolajPrzezKlienta(chwila: DateTime): void"], improved=False)
cls("Wpis", L, 720, "WpisNaLiscie", "np. Marek czeka na strzyżenie", [
    "- usluga: Usluga", "- okno: OknoCzasowe", "- zapisano: DateTime",
], ["+ pasujeDo(termin: ZwolnionyTermin): boolean"])
cls("Termin", R, 720, "ZwolnionyTermin", "np. piątek 17:00 po Kamilu", [
    "- poczatek: DateTime", "- koniec: DateTime", "- stan: StanTerminu",
], ["+ zaproponujKolejnej(teraz: DateTime): void", "+ zajeteMinuty(): int",
    "+ rozliczNaStart(teraz: DateTime): void"])
cls("Lista", L, 1060, "ListaOczekujacych", "jedna na salon", [], [
    "+ zapisz(klient, usluga, okno): WpisNaLiscie",
    "+ kolejnyPasujacy(t: ZwolnionyTermin):", "      WpisNaLiscie [0..1]",
])
cls("Oferta", R, 1060, "OfertaTerminu", "np. dla Marka, ważna 15 minut", [
    "- wyslano: DateTime", "- wygasa: DateTime", "- status: StatusOferty",
], ["+ przyjmij(): Wizyta", "+ odrzuc(): void", "+ wygas(): void"])


def poziom(a, b, y):
    """Końce poziomej linii na wysokości y między klasą z lewej i z prawej."""
    ya, ha = d.nodes[a][1], d.nodes[a][3]
    yb, hb = d.nodes[b][1], d.nodes[b][3]
    return (a, "r", (y - ya) / ha), (b, "l", (y - yb) / hb)


# Kolumny: w lewej klient i to, co jego, w prawej wizyta i to, co z niej wynika
d.inherit(("Zadatek", "t", 0.5), ("Platnosc", "b", 0.5))
d.assoc(*poziom("Kupon", "Zadatek", 226), "powstał z", ma="0..1", mb="1", arrow="r", ldy=-16, nav=True)
d.assoc(("Kupon", "b", 0.5), ("Klient", "t", 0.5), "należy do", ma="0..*", mb="1", arrow="d",
        ldx=-62, nav=True)
d.assoc(*poziom("Klient", "Wizyta", 500), "rezerwuje", ma="1", mb="0..*", arrow="r", ldy=-16)
x = R + W + 24
d.assoc(("Wizyta", "r", 0.3), ("Platnosc", "r", 0.5), ma="0..1", mb="0..*",
        via=[(x + 20, d.nodes["Wizyta"][1] + d.nodes["Wizyta"][3] * 0.3),
             (x + 20, 30 + d.nodes["Platnosc"][3] / 2)], sa=-1, sb=1)
d.assoc(("Wpis", "t", 0.5), ("Klient", "b", 0.5), "dotyczy\n{najwyżej 3 aktywne}", ma="0..*", mb="1",
        ldx=100, sa=-1, sb=1, nav=True)
d.assoc(("Termin", "t", 0.22), ("Wizyta", "b", 0.22), "powstał z", ma="0..*", mb="1", arrow="u",
        ldx=56, sa=-1, sb=1, nav=True)
d.assoc(("Termin", "t", 0.68), ("Wizyta", "b", 0.68), "zajęty przez", ma="0..*", mb="0..*", arrow="u",
        ldx=68, sa=-1, sb=1, nav=True)
d.comp(("Lista", "t", 0.5), ("Wpis", "b", 0.5), "zawiera", mw="1", mp="0..*", ldx=50)
y = 830
pts = d.assoc(*poziom("Wpis", "Termin", y), "dostaje ofertę", ma="0..*", mb="0..*", ldy=-16)
mx = (pts[0][0] + pts[1][0]) / 2
ox, oy, ow, oh = d.nodes["Oferta"]
d._line([(mx, y), (mx, oy + oh / 2), (ox, oy + oh / 2)], dashed=True, width=1.6)

d.note(mx + 12, 1010, "oferta opisuje parę: wpis i termin\n(klasa asocjacyjna)", size=15)
d.legend(L, 1355, kinds=("assoc", "nav", "inherit", "comp"))
d.save_png("cd_4_skrot.png")
