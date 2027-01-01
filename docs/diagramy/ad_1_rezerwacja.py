from adgen import Activity

K, S, B = "Klient\nnp. Marek", "System\nSlotIn", "Bramka płatności\nsystem zewnętrzny"
T = 21  # rozmiar tekstu: w druku na A4 ok. 7,5 pt
d = Activity([K, S, B], lane_w=340, left=66, height=1785, top=100, header=80, small=18,
             phases=[(104, 765, "1. Wybór terminu"), (765, 1698, "2. Potwierdzenie i zadatek")])
x0, x1, x2 = d.lx(K), d.lx(S), d.lx(B)
LOOP = x1 + 156  # pionowa linia powrotu po prawej stronie toru System

# 1. Wybór terminu
d.start("start", K, 142)
d.action("salon", K, 232, "Wybierz salon, usługę\ni pracownika", size=T)
d.merge("scal0", S, 232)
d.action("terminy", S, 322, "Pokaż wolne terminy\nna 14 dni", size=T)
d.decision("sa_wolne", S, 430, "są wolne\nterminy?")
d.decision("chce", K, 430, "zapisać na listę?", side="top")
d.end("koniec_bez", K, 430, dx=-112, label="brak wizyty")
d.action("lista", K, 535, "Zapisz się na listę\noczekujących", size=T, improved=True)
d.end("koniec_lista", K, 625, label="czeka na ofertę terminu")
d.action("wybor", K, 722, "Wybierz termin", size=T)

# 2. Potwierdzenie i zadatek
d.action("zasady", S, 830, "Pokaż zasady odwołania\ni wymagany zadatek", size=T)
d.decision("potwierdza", K, 930, "potwierdza?")
d.end("koniec_rezygnacja", K, 930, dx=-112, label="wizyta\nnie powstaje")
d.decision("nadal_wolny", S, 1040, "termin nadal wolny?", side="top")
d.decision("zadatek", S, 1145, "wymagany\nzadatek?", side="left")
d.action("blokuj", S, 1250, "Zablokuj termin\nna 5 minut", size=T)
d.action("pobierz", B, 1250, "Pobierz zadatek", size=T)
d.decision("udana", B, 1355, "płatność\nw 5 minut?")
d.action("zwolnij", B, 1465, "Zwróć spóźnioną\nwpłatę, jeśli była", size=T)
d.end("koniec_platnosc", B, 1565, label="termin znów wolny,\nmożna spróbować ponownie")
d.merge("scal", S, 1355)
d.action("utworz", S, 1440, "Utwórz wizytę\ni wyślij potwierdzenie", size=T)
d.action("bede", S, 1545, "Zaplanuj prośbę\n„Będę”", size=T, improved=True)
d.end("koniec", S, 1630, label="wizyta zarezerwowana")

tak = dict(guard="[tak]", gdx=10, gdy=24, anchor="start")
d.flow("start", "salon")
d.flow("salon", "scal0")
d.flow("scal0", "terminy")
d.flow("terminy", "sa_wolne")
d.flow("sa_wolne", "chce", guard="[nie]", gdx=-50, gdy=-12)
d.flow("chce", "koniec_bez", guard="[nie]", gdx=-36, gdy=-12)
d.flow("chce", "lista", **tak)
d.flow("lista", "koniec_lista")
d.flow("sa_wolne", "wybor", via=[(x1, 722)], **tak)
d.flow("wybor", "zasady", via=[(x0, 830)])
d.flow("zasady", "potwierdza", via=[(x1, 930)])
d.flow("potwierdza", "koniec_rezygnacja", guard="[nie]", gdx=-36, gdy=-12)
d.flow("potwierdza", "nadal_wolny", via=[(x0, 1040)], **tak)
d.flow("nadal_wolny", "scal0", via=[(LOOP, 1040), (LOOP, 232)],
       guard="[nie, zajęty]", gdx=10, gdy=26, anchor="start")
d.flow("nadal_wolny", "zadatek", **tak)
d.flow("zadatek", "blokuj", **tak)
d.flow("zadatek", "scal", via=[(x1 - 140, 1145), (x1 - 140, 1355)], guard="[nie]", gdx=-70, gdy=26)
d.flow("blokuj", "pobierz")
d.flow("pobierz", "udana")
d.flow("udana", "scal", guard="[tak]", gdx=-60, gdy=-12)
d.flow("udana", "zwolnij", guard="[nie]", gdx=10, gdy=24, anchor="start")
d.flow("zwolnij", "koniec_platnosc")
d.flow("scal", "utworz")
d.flow("utworz", "bede")
d.flow("bede", "koniec")

d.activity_legend(20, 1740, merges=True)
d.save_png("ad_1_rezerwacja.png")
