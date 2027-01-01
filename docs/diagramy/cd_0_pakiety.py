from cdgen import Diagram

d = Diagram(2000, 970)
W, H = 470, 180

d.package("P1", 120, 40, W, H, "1. Konta i role",
          "Uzytkownik, Rola\nKlient, Pracownik\nWlasciciel, Administrator\nPowiadomienie, DostawcaPowiadomien")
d.package("P2", 1300, 40, W, H, "2. Salon",
          "Salon, Usluga, ZasadyOdwolan\nGrafik, PrzedzialPracy\nKodQRSalonu*\nImportowanyKlient*")
d.package("P3", 710, 320, W, H, "3. Rezerwacje i płatności",
          "Wizyta, ObserwatorWizyty\nPlatnosc, Zadatek\nOplataZaPrzygotowanie*\nBramkaPlatnosci, AdapterBramki")
d.package("P4", 120, 600, W, H, "4. Szybka Zamiana", 
          "ListaOczekujacych, WpisNaLiscie\nZwolnionyTermin, OfertaTerminu\nKupon, StrategiaOferty", improved=True)
d.package("P5", 710, 600, W, H, "5. Prowizja i abonament",
          "Abonament, OplataMiesieczna\nProwizja*, DowodProwizji*\nWyszukiwanie*, ZgloszeniePodwazenia*\nKonfiguracjaSystemu")
d.package("P6", 1300, 600, W, H, "6. Potwierdzona obecność",
          "LicznikNieobecnosci\nPotwierdzenieObecnosci\nSprzeciw, Ocena", improved=True)

# zależności: kto korzysta z kogo
d.dep(("P2", "l", 0.5), ("P1", "r", 0.5), "«use»", ldy=-14)
d.dep(("P3", "t", 0.25), ("P1", "b", 0.75), "«use»", via=[(710 + W * 0.25, 270), (120 + W * 0.75, 270)],
      at=1.5, ldy=-14)
d.dep(("P3", "t", 0.75), ("P2", "b", 0.25), "«use»", via=[(710 + W * 0.75, 270), (1300 + W * 0.25, 270)],
      at=1.5, ldy=-14)
d.dep(("P4", "t", 0.75), ("P3", "l", 0.6), "«use»", via=[(120 + W * 0.75, 320 + 152 * 0.6 + 28)], at=0.5,
      ldx=-36)
d.dep(("P4", "t", 0.25), ("P1", "b", 0.25), "«use»", ldx=-36)
d.dep(("P5", "t", 0.5), ("P3", "b", 0.5), "«use»", ldx=-36)
d.dep(("P6", "t", 0.25), ("P3", "r", 0.6), "«use»", via=[(1300 + W * 0.25, 320 + 152 * 0.6 + 28)],
      at=0.5, ldx=36)
d.dep(("P6", "t", 0.75), ("P2", "b", 0.75), "«use»", ldx=36)

d.note(120, 840, "* klasa wynikająca z usprawnienia w pakiecie, który poza tym należy do podstawy systemu."
       "  Pełna lista zależności jest w tabeli pod diagramem.", size=15)
d.note(120, 868, "Zależności biegną tylko od usprawnień do podstawy: pakiety 1–3 nie znają klas z pakietów 4–6."
       " Wizyta powiadamia je przez interfejs ObserwatorWizyty (wzorzec Observer).", size=15)
d.legend(120, 925, kinds=("dep",), extra=())
d.save_png("cd_0_pakiety.png")
