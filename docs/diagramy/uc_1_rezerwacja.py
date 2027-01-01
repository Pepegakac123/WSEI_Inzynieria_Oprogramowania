from ucgen import Diagram

d = Diagram(1580, 840, font=27)
d.boundary(170, 20, 1010, 700, "SlotIn: rezerwacja")

C1, C2 = 400, 960
d.usecase("UC02", C1, 150, "UC-02", "Wyszukaj salon")
d.usecase("UC03", C1, 340, "UC-03", "Zarezerwuj wizytę")
d.usecase("UC07", C1, 630, "UC-07", "Przyjmij ofertę terminu", improved=True)
d.usecase("UC09", C2, 140, "UC-09", "Wykorzystaj kupon", improved=True)
d.usecase("UC06", C2, 310, "UC-06", "Zapisz się na listę\noczekujących", improved=True)
d.usecase("UC15", C2, 520, "UC-15", "Wyślij powiadomienie")

d.actor("Klient", 70, 380, "Klient")
d.actor("Dostawca", 1285, 520, "Dostawca\npowiadomień", system=True)
d.actor("Bramka", 1455, 520, "Bramka\npłatności", system=True)

d.assoc("Klient", "UC02")
d.assoc("Klient", "UC03")
d.assoc("Klient", "UC07")
d.assoc("UC15", "Dostawca")
d.assoc("UC03", "Bramka", via=[(1180, 428), (1375, 428)])
d.assoc("UC07", "Bramka", via=[(1180, 655), (1550, 655), (1550, 520)])

d.dep("UC09", "UC03", "extend", "gdy klient ma kupon", label_at=0.45)
d.dep("UC06", "UC03", "extend", "gdy brak terminów", label_at=0.5)
d.dep("UC03", "UC15", "include", label_at=0.5)
d.dep("UC07", "UC15", "include", label_at=0.5)

d.legend(170, 785)
d.save_png("uc_1_rezerwacja.png")
