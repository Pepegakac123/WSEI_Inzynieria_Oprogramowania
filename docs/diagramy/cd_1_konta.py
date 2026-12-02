from cdgen import Diagram

d = Diagram(2000, 960)

uw, uh = d.cls("Uzytkownik", 60, 70, "Uzytkownik", attrs=[
    "- id: UUID",
    "- imie: string",
    "- telefon: string",
    "- utworzono: DateTime",
], methods=[
    "+ dodajRole(rola: Rola): void",
    "+ odbierzRole(rola: Rola): void",
    "+ role(): Rola[]",
])
rw, rh = d.cls("Rola", 800, 100, "Rola", abstract=True, attrs=[
    "# aktywnaOd: DateTime",
    "# aktywna: boolean",
], methods=[
    "+ dezaktywuj(): void",
])

d.cls("Klient", 60, 440, "Klient", methods=[
    "+ zarezerwuj(termin: Termin, kupon: Kupon [0..1]): Wizyta",
    "+ zapiszNaListe(usluga: Usluga, okno: OknoCzasowe): WpisNaLiscie",
    "+ mojeWizyty(): Wizyta[]",
    "+ aktywneKupony(salon: Salon): Kupon[]",
])
d.cls("Pracownik", 680, 440, "Pracownik", attrs=[
    "- wyswietlanaNazwa: string",
], methods=[
    "+ mojeWizyty(dzien: Date): Wizyta[]",
])
d.cls("Wlasciciel", 1040, 440, "Wlasciciel", methods=[
    "+ zarejestrujSalon(dane: DaneSalonu): Salon",
    "+ zalozKontoPracownika(salon: Salon, telefon: string): Pracownik",
    "+ zaimportujKlientow(salon: Salon, telefony: string[]): int",
    "+ podwazProwizje(p: Prowizja, wczesniejsza: Wizyta): ZgloszeniePodwazenia",
])
d.cls("Administrator", 1660, 300, "Administrator", methods=[
    "+ nadajRole(u: Uzytkownik, r: Rola): void",
    "+ odbierzRole(u: Uzytkownik, r: Rola): void",
])

d.cls("Salon", 900, 720, "Salon", ref="diagram 2")

pw, ph = d.cls("Powiadomienie", 1240, 60, "Powiadomienie", attrs=[
    "- tresc: string",
    "- kanal: Kanal",
    "- wyslano: DateTime",
], methods=[
    "+ wyslij(dostawca: DostawcaPowiadomien): void",
])
d.cls("Dostawca", 1660, 60, "DostawcaPowiadomien", stereotype="interface", methods=[
    "+ wyslij(telefon: string, tresc: string,",
    "      kanal: Kanal): void",
])
d.cls("Kanal", 60, 680, "Kanal", stereotype="enumeration", attrs=["SMS", "PUSH"])
d.cls("Termin", 280, 680, "Termin", stereotype="datatype", attrs=[
    "- pracownik: Pracownik",
    "- usluga: Usluga",
    "- poczatek: DateTime",
])

# Uzytkownik pełni role
d.comp(("Uzytkownik", "r", 0.25), ("Rola", "l", 0.4), "pełni", mw="1", mp="1..*")
# dziedziczenie: wspólna szyna pod klasą Rola
bus = 370
rb = ("Rola", "b", 0.5)
rbx = 800 + rw / 2
for key, x in (("Klient", None), ("Pracownik", None), ("Wlasciciel", None)):
    kx, ky, kw, kh = d.nodes[key]
    cx = kx + kw / 2
    d.inherit((key, "t", 0.5), rb, via=[(cx, bus), (rbx, bus)])
ax, ay, aw, ah = d.nodes["Administrator"]
d.inherit(("Administrator", "l", 0.5), rb, via=[(1560, ay + ah / 2), (1560, bus), (rbx, bus)])

# relacje z salonem
px, py, pw_, ph_ = d.nodes["Pracownik"]
wx, wy, ww, wh = d.nodes["Wlasciciel"]
sx, sy, sw, sh = d.nodes["Salon"]
d.assoc(("Pracownik", "b", 0.5), ("Salon", "l", 0.5), "pracuje w", ma="0..*", mb="1",
        via=[(px + pw_ / 2, sy + sh / 2)], at=0.5, ldx=-50, sa=-1, sb=1)
d.assoc(("Wlasciciel", "b", 0.2), ("Salon", "t", 0.5), "prowadzi", ma="1", mb="1..*",
        via=[(wx + ww * 0.2, 660), (sx + sw / 2, 660)], at=1.5, ldy=-14, sa=-1)

# powiadomienia
d.assoc(("Uzytkownik", "r", 0.08), ("Powiadomienie", "l", (70 + uh * 0.08 - 60) / ph), "otrzymuje",
        ma="1", mb="0..*", arrow="r", ldy=-14)
d.dep(("Powiadomienie", "r", 0.5), ("Dostawca", "l", 0.5), "«use»", ldy=-14)

d.legend(60, 920, kinds=("assoc", "inherit", "comp", "dep"), improved=False,
         extra=("«datatype» = typ wartościowy, bez własnej tożsamości",))
d.save_png("cd_1_konta.png")
