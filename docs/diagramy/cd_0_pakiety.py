from cdgen import Diagram

d = Diagram(1190, 770)
W, H = 358, 155
X1, X2, X3 = 20, 416, 812
Y1, Y2, Y3 = 20, 255, 490
Z = (Y1 + H + Y2) / 2 + 4          # poziom między pierwszym i drugim rzędem
P3M = Y2 + 28 + (H - 28) * 0.6     # wysokość strzałek wchodzących w pakiet 3 z boku

d.package("P1", X1, Y1, W, H, "1. Konta i role",
          "Uzytkownik, Rola\nKlient, Pracownik\nWlasciciel, Administrator\nPowiadomienie, DostawcaPowiadomien")
d.package("P2", X3, Y1, W, H, "2. Salon",
          "Salon, Usluga, ZasadyOdwolan\nGrafik, PrzedzialPracy\nKodQRSalonu*\nImportowanyKlient*")
d.package("P3", X2, Y2, W, H, "3. Rezerwacje i płatności",
          "Wizyta, ObserwatorWizyty\nPlatnosc, Zadatek\nOplataZaPrzygotowanie*\nBramkaPlatnosci, AdapterBramki")
d.package("P4", X1, Y3, W, H, "4. Szybka Zamiana", 
          "ListaOczekujacych, WpisNaLiscie\nZwolnionyTermin, OfertaTerminu\nKupon, StrategiaOferty", improved=True)
d.package("P5", X2, Y3, W, H, "5. Prowizja i abonament",
          "Abonament, OplataMiesieczna\nProwizja*, DowodProwizji*\nWyszukiwanie*, ZgloszeniePodwazenia*\nKonfiguracjaSystemu")
d.package("P6", X3, Y3, W, H, "6. Potwierdzona obecność",
          "LicznikNieobecnosci\nPotwierdzenieObecnosci\nSprzeciw, Ocena", improved=True)

# zależności: kto korzysta z kogo
d.dep(("P2", "l", 0.5), ("P1", "r", 0.5), "«use»", ldy=-14)
d.dep(("P3", "t", 0.25), ("P1", "b", 0.75), "«use»", via=[(X2 + W * 0.25, Z), (X1 + W * 0.75, Z)],
      at=1.5, ldy=-14)
d.dep(("P3", "t", 0.75), ("P2", "b", 0.25), "«use»", via=[(X2 + W * 0.75, Z), (X3 + W * 0.25, Z)],
      at=1.5, ldy=-14)
d.dep(("P4", "t", 0.75), ("P3", "l", 0.6), "«use»", via=[(X1 + W * 0.75, P3M)], at=0.5,
      ldx=-36)
d.dep(("P4", "t", 0.25), ("P1", "b", 0.25), "«use»", ldx=-36)
d.dep(("P5", "t", 0.5), ("P3", "b", 0.5), "«use»", ldx=-36)
d.dep(("P6", "t", 0.25), ("P3", "r", 0.6), "«use»", via=[(X3 + W * 0.25, P3M)],
      at=0.5, ldx=36)
d.dep(("P6", "t", 0.75), ("P2", "b", 0.75), "«use»", ldx=36)

d.note(X1, 678, "* klasa z usprawnienia w pakiecie, który poza tym należy do podstawy systemu", size=17)
d.legend(X1, 730, kinds=("dep",))
d.save_png("cd_0_pakiety.png")
