from cdgen import Diagram, IMPROVED_FILL

d = Diagram(2000, 1160)
PERSON = "#eef0f3"
d.box("Klient", 160, 60, 330, 100, "Klient", "osoba", fill=PERSON, person=True, rx=18)
d.box("Salon", 800, 60, 330, 100, "Personel salonu", "osoba", fill=PERSON, person=True, rx=18)
d.box("Admin", 1180, 60, 330, 100, "Administrator", "osoba", fill=PERSON, person=True, rx=18)

d.frame(100, 220, 1440, 880, "Zwolnione [system]")
d.box("Mobile", 160, 270, 380, 150, "Aplikacja mobilna", "React Native, TypeScript",
      "rezerwacje, oferty z kolejki,\nskan kodu QR", fill=IMPROVED_FILL)
d.box("Web", 940, 270, 380, 150, "Aplikacja web", "React, TypeScript",
      "panel salonu\ni panel administratora", fill=IMPROVED_FILL)
d.box("API", 560, 520, 400, 150, "API", "Node.js, TypeScript, REST",
      "reguły biznesowe, model klas\nz rozdziału 4", fill=IMPROVED_FILL)
d.box("DB", 160, 790, 360, 150, "Baza danych", "PostgreSQL", "wizyty, kolejka, kupony,\nprowizje z dowodem",
      fill=IMPROVED_FILL)
d.box("Queue", 600, 790, 320, 150, "Kolejka zadań", "Redis, BullMQ", "zadania z terminem:\nwygaśnięcie oferty, przypomnienia",
      fill=IMPROVED_FILL)
d.box("Worker", 1010, 790, 380, 150, "Worker", "Node.js, TypeScript",
      "oferty, przypomnienia 24 h i 2 h,\nabonamenty, cisza nocna", fill=IMPROVED_FILL)

d.box("Bramka", 1640, 520, 320, 150, "Bramka płatności", "system zewnętrzny", dashed=True)
d.box("Dostawca", 1640, 790, 320, 150, "Dostawca powiadomień", "system zewnętrzny", dashed=True)

d.flow(("Klient", "b", 0.5), ("Mobile", "t", (325 - 160) / 380), "używa")
d.flow(("Salon", "b", 0.5), ("Web", "t", (965 - 940) / 380), "używa")
d.flow(("Admin", "b", 0.5), ("Web", "t", 0.8), "używa")
d.flow(("Mobile", "b", 0.5), ("API", "l", 0.5), "JSON [HTTPS]", via=[(350, 595)], at=1.5, ldy=-14)
d.flow(("Web", "b", 0.5), ("API", "t", 0.75), "JSON [HTTPS]", via=[(1130, 470), (860, 470)], at=1.5,
       ldy=-14)
d.flow(("API", "b", 0.2), ("DB", "t", 0.7), "czyta i zapisuje\n[SQL]", via=[(640, 730), (412, 730)],
       at=1.5, ldy=-22)
d.flow(("API", "b", 0.6), ("Queue", "t", 0.5), "planuje zadania", ldx=70)
d.flow(("Worker", "l", 0.5), ("Queue", "r", 0.5), "pobiera\nzadania", ldy=-22)
d.flow(("Worker", "b", 0.5), ("DB", "b", 0.5), "czyta i zapisuje [SQL]", via=[(1200, 1000), (340, 1000)],
       at=1.5, ldy=-14)
d.flow(("API", "r", 0.25), ("Bramka", "l", 0.25), "zlecenie pobrania i zwrotu [HTTPS]", ldy=-14)
d.flow(("Bramka", "l", 0.75), ("API", "r", 0.75), "wynik płatności\n[webhook HTTPS]", ldy=24, dashed=True)
d.flow(("Worker", "r", 0.5), ("Dostawca", "l", 0.5), "SMS i push\n[HTTPS]", ldy=-22)
d.flow(("Worker", "t", 0.8), ("Bramka", "b", 0.3), "abonament\nmiesięczny [HTTPS]",
       via=[(1314, 740), (1736, 740)], at=1.5, ldy=-22)
d.note(100, 1135, "Kontener = coś, co trzeba uruchomić, żeby system działał. Strzałka przerywana: odpowiedź"
       " bramki przychodzi później, jako osobne wywołanie.", size=15)
d.save_png("c4_2_kontenery.png")
