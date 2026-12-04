from cdgen import Diagram

d = Diagram(2000, 1140)

d.cls("Wlasciciel", 60, 110, "Wlasciciel", ref="diagram 1")
sw, sh = d.cls("Salon", 520, 60, "Salon", attrs=[
    "- id: UUID",
    "- nazwa: string",
    "- adres: Adres",
    "- nip: string",
    "- polozenie: Wspolrzedne",
    "- status: StatusSalonu",
    "- powodOdrzucenia: string [0..1]",
    "- oplaconyDo: Date [0..1]",
], methods=[
    "+ zatwierdz(): void",
    "+ odrzuc(powod: string): void",
    "+ poprawZgloszenie(dane: DaneSalonu): void",
    "+ czyWidoczny(dzis: Date): boolean",
    "+ ustawOplaconyDo(data: Date): void",
    "+ dodajUsluge(nazwa: string, cena: Kwota, minuty: int): Usluga",
    "+ wolneTerminy(usluga: Usluga, od: Date, dni: int): Termin[]",
    "+ czyKlientZnany(telefon: string, przed: DateTime): boolean",
])

d.cls("Zasady", 1300, 60, "ZasadyOdwolan", attrs=[
    "- godzinyDarmowegoOdwolania: int",
    "- zadatek: Kwota",
    "- oplataZaPrzygotowanie: Kwota",
], methods=[
    "+ zmien(godziny: int, zadatek: Kwota, oplata: Kwota): void",
    "+ zastosujDo(wizyta: Wizyta): void",
])
d.cls("KodQR", 1300, 255, "KodQRSalonu", improved=True, attrs=[
    "- token: string",
    "- utworzono: DateTime",
], methods=[
    "+ generujNowy(): void",
    "+ pasuje(token: string): boolean",
    "+ plikDoDruku(): Plik",
])
d.cls("Import", 1300, 580, "ImportowanyKlient", improved=True, attrs=[
    "- telefon: string",
    "- zaimportowano: DateTime",
])

uw, uh = d.cls("Usluga", 1300, 800, "Usluga", attrs=[
    "- nazwa: string",
    "- cena: Kwota",
    "- czasTrwania: int",
    "- wymagaPrzygotowania: boolean",
    "- aktywna: boolean",
], methods=[
    "+ zmienCene(cena: Kwota): void",
    "+ zmienCzasTrwania(minuty: int): void",
])
pw, ph = d.cls("Pracownik", 680, 840, "Pracownik", ref="diagram 1", min_w=150)
gw, gh = d.cls("Grafik", 60, 590, "Grafik", methods=[
    "+ ustawGodziny(dzien: Date, od: Time, do: Time): void",
    "+ dodajNieobecnosc(od: DateTime, do: DateTime): void",
    "+ czyPracuje(od: DateTime, do: DateTime): boolean",
    "+ kolizje(przedzial: PrzedzialPracy): Wizyta[]",
])
d.cls("Przedzial", 60, 860, "PrzedzialPracy", attrs=[
    "- poczatek: DateTime",
    "- koniec: DateTime",
    "- rodzaj: RodzajPrzedzialu",
])
d.cls("StatusSalonu", 60, 300, "StatusSalonu", stereotype="enumeration", attrs=[
    "OCZEKUJE_NA_SPRAWDZENIE", "ZATWIERDZONY", "ODRZUCONY",
])
d.cls("Rodzaj", 60, 450, "RodzajPrzedzialu", stereotype="enumeration", attrs=[
    "PRACA", "NIEOBECNOSC",
])

sx, sy = 520, 60
# właściciel prowadzi salon
d.assoc(("Wlasciciel", "r", 0.5), ("Salon", "l", (136 - sy) / sh), "prowadzi", ma="1", mb="1..*",
        arrow="r", ldy=-14)
# kompozycje z salonu (prawa krawędź)
zx, zy, zw, zh = d.nodes["Zasady"]
kx, ky, kw, kh = d.nodes["KodQR"]
ix, iy, iw, ih = d.nodes["Import"]
d.comp(("Salon", "r", (zy + zh / 2 - sy) / sh), ("Zasady", "l", 0.5), mw="1", mp="1")
d.comp(("Salon", "r", (ky + kh / 2 - sy) / sh), ("KodQR", "l", 0.5), mw="1", mp="1")
d.comp(("Salon", "b", 0.95), ("Import", "l", 0.5), "baza klientów\nsalonu",
       mw="1", mp="0..*", via=[(sx + sw * 0.95, iy + ih / 2)], at=1.5, ldy=-26)
# salon ◆ usługi
d.comp(("Salon", "b", 0.85), ("Usluga", "t", 0.3), "oferuje", mw="1", mp="0..*",
       via=[(sx + sw * 0.85, 750), (1300 + d.nodes["Usluga"][2] * 0.3, 750)], at=1.5, ldy=-14,
       sa=-1)
# salon zatrudnia pracowników
px, py = 680, 840
d.assoc(("Salon", "b", 0.45), ("Pracownik", "t", 0.5), "zatrudnia", ma="1", mb="0..*",
        via=[(sx + sw * 0.45, 760), (px + pw / 2, 760)], at=0.5, ldx=0, ldy=-14, sa=-1)
# pracownik ◇ usługi, które wykonuje
d.aggr(("Pracownik", "r", 0.5), ("Usluga", "l", (py + ph / 2 - 800) / uh), "wykonuje", mw="0..*",
       mp="1..*", ldy=-14)
# pracownik ◆ grafik ◆ przedziały
d.comp(("Pracownik", "l", 0.5), ("Grafik", "b", 0.75), mw="1", mp="1",
       via=[(60 + gw * 0.75, py + ph / 2)], sa=-1)
d.comp(("Grafik", "b", 0.3), ("Przedzial", "t", 0.3 * gw / d.nodes["Przedzial"][2]),
       mw="1", mp="0..*")

d.legend(60, 1100, kinds=("assoc", "comp", "aggr"))
d.save_png("cd_2_salon.png")
