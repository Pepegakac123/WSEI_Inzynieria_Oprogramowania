from cdgen import Diagram

d = Diagram(2000, 1150)

sw, sh = d.cls("Salon", 60, 120, "Salon", ref="diagram 2")
aw, ah = d.cls("Abonament", 420, 60, "Abonament", attrs=[
    "- od: Date",
    "- oplaconyDo: Date",
    "- liczbaPracownikow: int",
    "- rezygnacja: boolean",
], methods=[
    "+ wlacz(): void",
    "+ naliczMiesiac(stawki: KonfiguracjaSystemu): OplataMiesieczna",
    "+ zrezygnuj(): void",
    "+ czyAktywny(dzis: Date): boolean",
    "+ poZmianie(w: Wizyta, z: ZdarzenieWizyty): void",
])
d.cls("Obserwator", 60, 245, "ObserwatorWizyty", ref="diagram 3", stereotype="interface")
kw, kh = d.cls("Konfig", 1150, 60, "KonfiguracjaSystemu", attrs=[
    "- abonamentNetto: Kwota",
    "- zaPracownikaNetto: Kwota",
    "- prowizjaProcent: int",
    "- prowizjaMin: Kwota",
    "- prowizjaMax: Kwota",
    "- ciszaNocnaOd: Time",
    "- ciszaNocnaDo: Time",
], methods=[
    "+ zmien(zmiany: ZmianaKonfiguracji): void",
])

mw_, mh = d.cls("Oplata", 420, 470, "OplataMiesieczna", attrs=[
    "- okres: Miesiac",
    "- kwotaAbonamentu: Kwota",
    "- sumaProwizji: Kwota",
    "- liczbaProb: int",
], methods=[
    "+ ponowProbe(): void",
])
d.cls("Platnosc", 60, 520, "Platnosc", ref="diagram 3", min_w=130)
pw, ph = d.cls("Prowizja", 980, 430, "Prowizja", improved=True, attrs=[
    "- kwota: Kwota",
    "- naliczono: DateTime",
    "- status: StatusProwizji",
], methods=[
    "_+ oblicz(cena: Kwota, k: KonfiguracjaSystemu): Kwota",
    "_+ naliczJesliNalezy(w: Wizyta): Prowizja [0..1]",
    "+ czyMoznaPodwazyc(dzis: Date): boolean",
    "+ podwaz(przez: Wlasciciel, uzasadnienie: string,",
    "      dowod: Plik [0..1], wczesniejsza: Wizyta [0..1]):",
    "      ZgloszeniePodwazenia",
    "+ cofnij(): void",
])
vw, vh = d.cls("Wizyta", 1700, 520, "Wizyta", ref="diagram 3", min_w=140)
dw, dh = d.cls("Dowod", 980, 850, "DowodProwizji", improved=True, attrs=[
    "- dataRezerwacji: DateTime",
    "- minutyOdWyszukania: int",
    "- klientNowyWSalonie: boolean",
])
yw, yh = d.cls("Wyszukiwanie", 420, 850, "Wyszukiwanie", improved=True, attrs=[
    "- klient: Klient",
    "- fraza: string",
    "- lokalizacja: string",
    "- wykonano: DateTime",
], methods=[
    "+ minutyDo(chwila: DateTime): int",
])
gw, gh = d.cls("Zgloszenie", 1610, 820, "ZgloszeniePodwazenia", improved=True, attrs=[
    "- zlozono: DateTime",
    "- uzasadnienie: string",
    "- dowodZewnetrzny: Plik [0..1]",
    "- status: StatusZgloszenia",
    "- powodDecyzji: string [0..1]",
], methods=[
    "+ uznaj(): void",
    "+ odrzuc(powod: string): void",
])
d.cls("StatusProwizji", 60, 700, "StatusProwizji", stereotype="enumeration", attrs=[
    "NALICZONA", "ROZLICZONA", "COFNIETA",
])
d.cls("StatusZgloszenia", 60, 900, "StatusZgloszenia", stereotype="enumeration", attrs=[
    "OCZEKUJE", "UZNANE", "ODRZUCONE",
])

y_s = 120 + sh / 2
d.assoc(("Abonament", "l", (y_s - 60) / ah), ("Salon", "r", 0.5), ma="0..1", mb="1", nav=True)
ox_, oy_, ow2, oh2 = d.nodes["Obserwator"]
d.realize(("Abonament", "l", (oy_ + oh2 / 2 - 60) / ah), ("Obserwator", "r", 0.5))
d.dep(("Abonament", "r", (y_s - 60) / ah), ("Konfig", "l", (y_s - 60) / kh), "«use» stawki", ldy=-14)
x_a = 420 + 120
d.assoc(("Abonament", "b", 120 / aw), ("Oplata", "t", 120 / mw_), "rozliczany przez", ma="1",
        mb="0..*", arrow="d", ldx=95, sa=-1, sb=-1)
y_o = 520 + d.nodes["Platnosc"][3] / 2
d.inherit(("Oplata", "l", (y_o - 470) / mh), ("Platnosc", "r", 0.5))
y_p = 470 + mh * 0.35
d.aggr(("Oplata", "r", 0.35), ("Prowizja", "l", (y_p - 430) / ph), "obejmuje", mw="0..1", mp="0..*",
       ldy=-14)
x_k = 980 + pw * 0.85
d.dep(("Prowizja", "t", 0.85), ("Konfig", "b", (x_k - 1150) / kw), "«use» stawki", ldx=-60)
y_v = 520 + vh / 2
d.assoc(("Prowizja", "r", (y_v - 430) / ph), ("Wizyta", "l", 0.5), "za pierwszą wizytę", ma="0..1",
        mb="1", arrow="r", ldy=-14, nav=True)
x_d = 980 + dw * 0.4
d.comp(("Prowizja", "b", (x_d - 980) / pw), ("Dowod", "t", 0.4), mw="1", mp="1", sa=-1, sb=-1)
y_d = 850 + dh * 0.5
d.assoc(("Dowod", "l", 0.5), ("Wyszukiwanie", "r", (y_d - 850) / yh), "wskazuje", ma="0..*", mb="1",
        arrow="l", ldy=-14)
d.comp(("Prowizja", "b", 0.72), ("Zgloszenie", "l", 0.3), "podważona przez", mw="1", mp="0..1",
       via=[(980 + pw * 0.72, 820 + gh * 0.3)], at=1.5, ldy=-14, sa=-1)
x_v = 1700 + vw / 2
d.assoc(("Zgloszenie", "t", (x_v - 1610) / gw), ("Wizyta", "b", 0.5), "wskazuje wcześniejszą\n(np. z innego konta)",
        ma="0..*", mb="0..1", arrow="u", ldx=-120, sa=-1, sb=1, nav=True)

d.legend(60, 1110, kinds=("assoc", "nav", "inherit", "realize", "comp", "aggr", "dep"),
         extra=("podkreślenie = metoda statyczna",))
d.save_png("cd_5_prowizja.png")
