from ucgen import Diagram

d = Diagram(1620, 900, font=27)
d.boundary(170, 20, 1070, 740, "SlotIn: odwołanie i potwierdzanie")

C1 = 400
d.usecase("UC08", C1, 160, "UC-08", "Odpowiedz,\nczy przyjdziesz", improved=True)
d.usecase("UC04", C1, 420, "UC-04", "Odwołaj wizytę")
d.usecase("UC05", C1, 680, "UC-05", "Przełóż wizytę", improved=True)
d.usecase("UC14", 860, 600, "UC-14", "Zaproponuj termin\nkolejce", improved=True)
d.usecase("UC15", 1020, 370, "UC-15", "Wyślij powiadomienie")

d.actor("Klient", 70, 420, "Klient")
d.actor("Bramka", 1440, 150, "Bramka\npłatności", system=True)
d.actor("Dostawca", 1440, 400, "Dostawca\npowiadomień", system=True)

d.assoc("Klient", "UC08")
d.assoc("Klient", "UC04")
d.assoc("Klient", "UC05")
d.assoc("UC04", "Bramka")
d.assoc("UC05", "Bramka", via=[(C1, 790), (1575, 790), (1575, 150)])
d.assoc("UC15", "Dostawca")

d.dep("UC04", "UC08", "extend", "gdy klient wybierze\n„Nie przyjdę”", label_at=0.5)
d.dep("UC04", "UC14", "include", label_at=0.5)
d.dep("UC05", "UC14", "include", label_at=0.5)
d.dep("UC14", "UC15", "include", label_at=0.5)
d.dep("UC04", "UC15", "include", label_at=0.5)

d.legend(170, 850)
d.save_png("uc_2_odwolanie.png")
