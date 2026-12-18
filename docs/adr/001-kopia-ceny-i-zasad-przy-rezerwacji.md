# ADR-001: Cena i zasady odwołania kopiowane do wizyty przy rezerwacji

Status: przyjęta · 2026-12-02

## Kontekst

Salon może zmienić cennik (WF-09) i zasady odwołań (WF-17) w każdej chwili. Reguły RB-04 i RB-05 mówią, że wizyta zachowuje cenę i zasady z chwili rezerwacji. Gdyby `Wizyta` tylko wskazywała na `Usluga` i `ZasadyOdwolan`, zmiana cennika zmieniłaby cenę wizyt już zarezerwowanych, a klient przy odwołaniu zobaczyłby inne skutki niż przy rezerwacji.

## Decyzja

`Wizyta` przechowuje kopię: `cenaPrzyRezerwacji`, `wymaganyZadatek`, `oplataZaPrzygotowanie` i `darmoweOdwolanieDo`. Kopię wykonuje `ZasadyOdwolan.zastosujDo(wizyta)` w chwili rezerwacji. Powiązanie z `Usluga` zostaje, ale służy tylko do nazwy i czasu trwania.

## Konsekwencje

- Historia wizyt i rozliczeń nie zmienia się po zmianie cennika. Prowizja (RB-21) liczy się od ceny z chwili rezerwacji.
- Dane są zduplikowane, i to świadomie: dzięki temu historia jest stabilna.
- Ten sam wzorzec stosujemy dla kwoty zadatku podniesionej przez licznik nieobecności (RB-30): wysokość trafia do wizyty w chwili rezerwacji.
