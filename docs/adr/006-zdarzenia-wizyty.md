# ADR-006: Wizyta powiadamia usprawnienia zdarzeniami (Observer)

Status: przyjęta · 2026-12-04

## Kontekst

Pierwsza wersja modelu dawała klasie `Wizyta` metody skanu kodu QR, sprzeciwu i oceny, a `Zadatek` sam tworzył `Kupon`. `Wizyta` składała się też z `PotwierdzenieObecnosci`, `Sprzeciw` i `Ocena`. Pakiet 3 (rezerwacje) zależał więc od pakietów 4–6 (usprawnienia), a one od niego, czyli zależności tworzyły cykl. Zdanie z rozdziału 4, że usprawnienia można rozwijać bez zmian w podstawie, było nieprawdziwe. Do tego zwykła rezerwacja (WF-01), która zajmuje termin oddany do puli, nie miała jak uruchomić kuponu (RB-08), bo `Klient.zarezerwuj()` nie znał `ZwolnionyTermin`.

## Decyzja

1. Pakiet 3 definiuje interfejs `ObserwatorWizyty` z metodą `poZmianie(w, z)` i typ `ZdarzenieWizyty` (`UTWORZONA`, `BRAK_POTWIERDZENIA`, `ODWOLANA_PRZEZ_KLIENTA`, `PRZELOZONA`, `ODBYTA`, `NIEOBECNOSC`). `Wizyta` po każdej zmianie stanu powiadamia zarejestrowanych obserwatorów.
2. Interfejs realizują: `ListaOczekujacych` (zwalnia termin, uruchamia kolejkę, dolicza nowe wizyty do zwolnionego terminu i wystawia kupon), `Abonament` (nalicza prowizję po odbytej wizycie) i `LicznikNieobecnosci` (liczy nieobecności).
3. Klasy usprawnień znają podstawę, a nie odwrotnie: `PotwierdzenieObecnosci.zeskanuj()`, `Sprzeciw.zglos()`, `Ocena.wystaw()` i `Kupon.zZadatku()` są w swoich pakietach, a relacje do `Wizyta`, `Klient` i `Salon` są asocjacjami skierowanymi.
4. Tam, gdzie podstawa potrzebuje wyniku usprawnienia, dostaje go jako własne pole: `Wizyta.obecnoscPotwierdzona` (RB-28), `Klient.zadatekObowiazkowyDo` (RB-30), `Salon.oplaconyDo` (RB-26).

## Konsekwencje

- Pakiety 1–3 nie znają klas z pakietów 4–6. Nowe usprawnienie dodaje się jako kolejnego obserwatora, bez zmian w `Wizyta`.
- Kupon za termin przejęty spoza kolejki działa bez osobnej ścieżki w WF-01: lista oczekujących dostaje zdarzenie `UTWORZONA` albo `PRZELOZONA` i sprawdza, czy nowa wizyta pokrywa zwolniony termin.
- Kolejność obsługi zdarzenia przez kilku obserwatorów nie może mieć znaczenia. Gdyby miała, trzeba będzie ją jawnie ustalić.
- To ten sam wzorzec Observer, który rozdział 6 opisuje dla kolejki.
