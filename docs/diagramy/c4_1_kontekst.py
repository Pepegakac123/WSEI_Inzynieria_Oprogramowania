from cdgen import Diagram

CONTAINER = "#dcf3f1"

d = Diagram(1900, 900)
PERSON = "#ffffff"
d.box("Klient", 120, 90, 380, 130, "Klient", "osoba", "rezerwuje i odwołuje wizyty,\nczeka na zwolnione terminy",
      fill=PERSON, person=True, rx=18)
d.box("Salon", 760, 90, 380, 130, "Personel salonu", "osoba", "właściciel i pracownicy:\ngrafik, usługi, wizyty",
      fill=PERSON, person=True, rx=18)
d.box("Admin", 1400, 90, 380, 130, "Administrator", "osoba", "zatwierdza salony,\nrozpatruje zgłoszenia prowizji",
      fill=PERSON, person=True, rx=18)
d.box("Sys", 700, 390, 500, 170, "Zwolnione", "system", "rezerwacje, Szybka Zamiana,\nprowizja z dowodem, potwierdzona obecność",
      fill=CONTAINER)
d.box("Bramka", 120, 660, 400, 140, "Bramka płatności", "system zewnętrzny",
      "pobiera i zwraca zadatki,\npobiera abonament", dashed=True)
d.box("Dostawca", 760, 660, 380, 140, "Dostawca powiadomień", "system zewnętrzny", "SMS i push", dashed=True)
d.box("Rejestr", 1400, 660, 380, 140, "CEIDG i KRS", "rejestry publiczne", "dane firmy i właściciela",
      dashed=True)

d.flow(("Klient", "b", 0.5), ("Sys", "l", 0.3), "rezerwuje, odwołuje,\nskanuje kod QR\n[aplikacja mobilna]",
       via=[(310, 441)], at=0.5, ldx=0)
d.flow(("Salon", "b", 0.5), ("Sys", "t", 0.5), "prowadzi grafik,\noznacza wizyty [przeglądarka]", ldx=0)
d.flow(("Admin", "b", 0.5), ("Sys", "r", 0.3), "zatwierdza salony\n[przeglądarka]", via=[(1590, 441)],
       at=0.5)
d.flow(("Sys", "l", 0.75), ("Bramka", "t", 0.5), "zleca pobranie i zwrot\n[HTTPS]", via=[(320, 517)], at=0.5,
       ldy=0)
d.flow(("Sys", "b", 0.5), ("Dostawca", "t", 0.5), "wysyła oferty\ni przypomnienia [HTTPS]")
d.flow(("Admin", "r", 0.8), ("Rejestr", "r", 0.4), "sprawdza NIP\ni właściciela\n[przeglądarka]",
       via=[(1840, 194), (1840, 716)], at=1.5, dashed=True)
d.note(60, 870, "Szare tło: system, który projektujemy. Linia przerywana: system poza naszą kontrolą."
       " Administrator sprawdza rejestry sam, więc Zwolnione nie łączy się z CEIDG i KRS (WF-20).", size=15)
d.save_png("c4_1_kontekst.png")
