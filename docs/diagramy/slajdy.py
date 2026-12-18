"""Widoki do prezentacji. Uruchom po wygenerowaniu diagramów."""
from pathlib import Path
from shutil import copyfile

from PIL import Image
from adgen import Activity
from cdgen import Diagram

out = Path("../prezentacja/img")
for name in ("uc_0_mapa.png", "c4_2_kontenery.png"):
    copyfile(name, out / name)

# Bez legendy i dolnego marginesu, z całą drogą do bramki.
with Image.open("uc_2_odwolanie.png") as im:
    im.crop((0, 40, 3400, 1460)).save(out / "uc2_odwolanie.png")

d = Diagram(480, 420)
d.cls("w", 16, 20, "WpisNaLiscie", improved=True, min_w=186,
      attrs=["- okno: OknoCzasowe"])
d.cls("z", 16, 254, "ZwolnionyTermin", improved=True, min_w=186,
      methods=["+ czasNaDecyzje(…): int", "+ zaproponujKolejnej(…):", "  void", "+ wrocDoPuli(): void"])
d.cls("o", 253, 80, "OfertaTerminu", improved=True,
      attrs=["- wyslano: DateTime", "- wygasa: DateTime", "- wylaczna: boolean",
             "- status: StatusOferty"],
      methods=["+ przyjmij(): Wizyta", "+ odrzuc(): void", "+ wygas(): void"])
line = d.assoc(("w", "b", .3), ("z", "t", .3), ma="0..*", mb="0..*", sa=-1, sb=1)
d.assoc_class("o", line, end=("o", "l", ((line[0][1]+254)/2-80)/d.size("o")[1]))
d.save_png(out / "cd4_oferta.png", scale=4)

d = Diagram(1020, 474)
for key, x, y, title, detail in [
    (1, 10, 10, "Konta i role", "Uzytkownik, Rola"),
    (2, 700, 10, "Salon", "Salon, Usluga"),
    (3, 355, 170, "Rezerwacje i płatności", "Wizyta, ObserwatorWizyty"),
    (4, 10, 370, "Szybka Zamiana", "ListaOczekujacych, OfertaTerminu"),
    (5, 355, 370, "Prowizja i abonament", "Prowizja*, Abonament"),
    (6, 700, 370, "Potwierdzona obecność", "PotwierdzenieObecnosci, Ocena"),
]:
    d.package(key, x, y, 310, 90, f"{key}. {title}", detail, improved=key in (4, 6))
d.dep((2, "l", .5), (1, "r", .5), "«use»", ldy=-16)
for a, b, side, fraction in [(4, 1, "l", .2), (6, 2, "r", .8)]:
    d.dep((a, "t", fraction), (b, "b", fraction))
    d.dep((a, "t", .5), (3, side, .65), via=[(d.nodes[a][0]+155, 238)])
    d.dep((3, "t", fraction), (b, "b", 1-fraction),
          via=[(355 + 310*fraction, 135), (d.nodes[b][0]+310*(1-fraction), 135)])
d.dep((5, "t", .5), (3, "b", .5))
d.note(535, 325, "* usprawnienie w pakiecie podstawowym", anchor="start", size=16)
d.save_png(out / "cd0_pakiety.png", scale=3)

s, o = "System", "Osoba z listy"
d = Activity([s, o], lane_w=390, height=595, top=70)
d.decision("q", s, 133, "czy ktoś czeka?")
d.action("a", s, 255, "Zablokuj termin i wyślij\nofertę na 15 min\n(gdy do wizyty > 2 h)", improved=True, size=21)
d.decision("r", o, 255, "odpowiedź?")
d.action("p", s, 460, "Zwróć termin do puli\n(WF-01)", improved=True, size=21)
d.action("b", o, 460, "Przyjmij ofertę", improved=True, size=21)
d.flow("q", "a", guard="[tak]", gdx=40, gdy=24)
d.flow("q", "p", via=[(39, 133), (39, 460)], guard="[nie]", gdx=-65, gdy=-9)
d.flow("a", "r")
d.flow("r", "q", via=[(d.lx(o), 133)], guard="[odrzuca / minął czas]", gdx=0, gdy=-101)
d.flow("r", "b", guard="[przyjmuje]", gdx=60, gdy=65)
d.save_png(out / "ad2_petla.png", scale=3)
