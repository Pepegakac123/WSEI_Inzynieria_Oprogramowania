from cdgen import Diagram

d = Diagram(2000, 1180)

d.cls("Klient", 60, 200, "Klient", ref="diagram 1")
d.cls("Pracownik", 60, 440, "Pracownik", ref="diagram 1")
d.cls("Usluga", 1200, 142, "Usluga", ref="diagram 2")
d.cls("Zasady", 1200, 222, "ZasadyOdwolan", ref="diagram 2")

vw, vh = d.cls("Wizyta", 520, 120, "Wizyta", attrs=[
    "- id: UUID",
    "- poczatek: DateTime",
    "- koniec: DateTime",
    "- status: StatusWizyty",
    "- cenaPrzyRezerwacji: Kwota",
    "- wymaganyZadatek: Kwota",
    "- oplataZaPrzygotowanie: Kwota",
    "- darmoweOdwolanieDo: DateTime",
], methods=[
    "+ potwierdz(): void",
    "+ czyWDarmowymCzasie(chwila: DateTime): boolean",
    "+ odwolajPrzezKlienta(chwila: DateTime): SkutekOdwolania",
    "+ odwolajPrzezSalon(powod: string): void",
    "+ przeloz(nowyPoczatek: DateTime): void",
    "+ oznaczOdbyta(): void",
    "+ oznaczNieobecnosc(): void",
    "+ kolidujeZ(inna: Wizyta): boolean",
    "+ zeskanujKod(token: string, wZasiegu: boolean): WynikSkanu",
    "+ zglosSprzeciw(chwila: DateTime): Sprzeciw",
    "+ ocen(gwiazdki: int, komentarz: string): Ocena",
])

d.cls("Platnosc", 1200, 500, "Platnosc", abstract=True, attrs=[
    "# kwota: Kwota",
    "# status: StatusPlatnosci",
    "# idTransakcji: string",
], methods=[
    "+ pobierz(bramka: BramkaPlatnosci): void",
    "+ zwroc(bramka: BramkaPlatnosci): void",
])
d.cls("Zadatek", 1010, 880, "Zadatek", improved=False, methods=[
    "+ rozliczPoOdwolaniu(przejety: boolean): void",
    "+ zamienNaKupon(): Kupon",
], attrs=["- zKuponu: Kwota"])
d.cls("Oplata", 1470, 880, "OplataZaPrzygotowanie", improved=True, attrs=[
    "- pracaWykonana: boolean",
], methods=[
    "+ oznaczPraceWykonana(): void",
    "+ czyZostajeUSalonu(): boolean",
])

d.cls("Bramka", 1680, 500, "BramkaPlatnosci", stereotype="interface", methods=[
    "+ pobierz(kwota: Kwota): string",
    "+ zwroc(idTransakcji: string,",
    "      kwota: Kwota): void",
])
d.cls("Adapter", 1680, 200, "AdapterBramki", methods=[
    "+ pobierz(kwota: Kwota): string",
    "+ zwroc(idTransakcji: string,",
    "      kwota: Kwota): void",
])

d.cls("StatusWizyty", 60, 800, "StatusWizyty", stereotype="enumeration", attrs=[
    "ZAREZERWOWANA", "POTWIERDZONA", "NIEPOTWIERDZONA", "ODBYTA", "NIEOBECNOSC",
    "ODWOLANA_PRZEZ_KLIENTA", "ODWOLANA_PRZEZ_SALON",
])
d.cls("Skutek", 390, 800, "SkutekOdwolania", stereotype="enumeration", attrs=[
    "ZWROT_ZADATKU", "KUPON_GDY_TERMIN_PRZEJETY", "ZADATEK_DLA_SALONU",
])
d.cls("StatusPlatnosci", 700, 900, "StatusPlatnosci", stereotype="enumeration", attrs=[
    "OCZEKUJE", "POBRANA", "NIEUDANA", "ZWROCONA", "ZAMIENIONA_NA_KUPON",
])

d.assoc(("Klient", "r", 0.5), ("Wizyta", "l", (226 - 120) / vh), "rezerwuje", ma="1", mb="0..*", arrow="r")
d.assoc(("Pracownik", "r", 0.5), ("Wizyta", "l", (466 - 120) / vh), "wykonuje", ma="1", mb="0..*", arrow="r")
d.assoc(("Wizyta", "r", (168 - 120) / vh), ("Usluga", "l", 0.5), "dotyczy", ma="0..*", mb="1", arrow="r")
d.dep(("Wizyta", "r", (248 - 120) / vh), ("Zasady", "l", 0.5), "«kopiuje przy rezerwacji»")
d.assoc(("Wizyta", "r", (420 - 120) / vh), ("Platnosc", "l", 0.3), "rozliczana przez", ma="1", mb="0..*",
        arrow="d", via=[(1080, 420), (1080, 551)], at=1.5, ldx=0)
d.inherit(("Zadatek", "t", 0.5), ("Platnosc", "b", 0.3), via=[(1181, 830), (1295, 830)])
d.inherit(("Oplata", "t", 0.5), ("Platnosc", "b", 0.7), via=[(1592, 830), (1421, 830)])
bw, bh = d.size("Bramka")
d.dep(("Platnosc", "r", 0.3), ("Bramka", "l", 51 / bh), "«use»", ldy=-16)
d.realize(("Adapter", "b", 0.5), ("Bramka", "t", 0.5))

d.legend(60, 1130, kinds=("assoc", "inherit", "realize", "dep"))
d.save_png("cd_3_rezerwacja.png")
