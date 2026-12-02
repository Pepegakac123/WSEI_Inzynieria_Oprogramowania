# Wymagania projektu

Źródła: slajd „Projekt - praca własna” z wykładu 2 oraz PDF z zadaniem projektowym. Pełna treść PDF-a: [IO_projekt_2026_v1.md](IO_projekt_2026_v1.md).

## Treść ze slajdu

- Ustalenie zespołów.
- PDF z zadaniem projektowym ma wszystko, co potrzebujecie wiedzieć.
- Minimum 2 mocne strony Booksy.
- Minimum 2 luki lub bolączki, po stronie klienta i po stronie salonu.
- Minimum jedno usprawnienie, które wprowadza wasz produkt, wraz z uzasadnieniem.
- Opis, co zostało pominięte w modelowaniu i dlaczego.
- Nazwa produktu.
- Przykładowe kierunki usprawnień: specjalizacja w wybranej branży, brak prowizji od wizyty, ograniczenie nieodwołanych nieobecności, usługi z dojazdem do klienta, rezerwacje last minute na wolne okienka, wizyty łączone obsługiwane przez dwóch pracowników.
- Usprawnienie powinno wpływać na działanie systemu i być widoczne w kolejnych rozdziałach dokumentu.

## Zgodność rozdziału 1

| Wymaganie | Gdzie to mamy | Stan |
|---|---|---|
| minimum 2 mocne strony Booksy | punkt 1.2: 3 mocne strony | spełnione |
| minimum 2 luki po stronie klienta i salonu | punkt 1.3: klient: zadatek i blokada opinii; salon: prowizja i późne odwołania | spełnione |
| minimum jedno usprawnienie z uzasadnieniem | punkty 1.4 i 1.5: Szybka Zamiana, Prowizja z limitem i dowodem, Potwierdzona obecność | spełnione |
| co pominięto i dlaczego | punkt 1.6 | spełnione |
| nazwa produktu | punkt 1.7: Zwolnione | spełnione |
| usprawnienie wpływa na system | punkty 1.4 i 1.5 oraz rozdział 2 | spełnione |
| minimum jeden dodatkowy obszar systemu | lista oczekujących, rozliczenia zadatku i prowizji, potwierdzanie obecności | spełnione |
| usprawnienie widoczne w kolejnych rozdziałach | tabela w punkcie 1.4 | do pilnowania w rozdziałach 3–6 |

Slajd można czytać jako 2 luki łącznie albo po 2 na każdą stronę. Rozdział 1 spełnia obie wersje.

## Zgodność rozdziału 2

| Wymaganie z PDF-a | Gdzie to mamy | Stan |
|---|---|---|
| funkcje, interakcje i reakcje systemu | punkt 2.1: WF-01 do WF-30 | spełnione |
| scenariusze dla najważniejszych wymagań | punkt 2.1 | spełnione |
| wymagania obejmujące usprawnienia | punkt 2.3 | spełnione |
| ID, aktor i opis przy każdym wymaganiu | punkt 2.1 | spełnione |
| wszyscy aktorzy z tabeli | punkt „Aktorzy”, w tym Administrator: WF-16, WF-20, WF-23 | spełnione |
| obszary wymagań niefunkcjonalnych z liczbami | punkt 2.2: NF-01 do NF-14 | spełnione |

## Zgodność rozdziału 3

| Wymaganie z PDF-a | Gdzie to mamy | Stan |
|---|---|---|
| opis aktorów i głównych scenariuszy | punkty „Aktorzy” i „Główne scenariusze” | spełnione |
| tabela aktorów z zakresem odpowiedzialności | punkt „Aktorzy” | spełnione |
| aktorzy klienta, usługodawcy, moderacji i systemy zewnętrzne | Klient; Pracownik i Właściciel; Administrator; Bramka płatności i Dostawca powiadomień | spełnione |
| relacje include i extend | diagramy 1, 2, 4 i 6 oraz lista relacji | spełnione |
| diagram czytelny po wydruku | 6 diagramów tematycznych i mapa, najwyżej 7 przypadków na diagram, bez przecięć linii | spełnione |
| diagram aktywności, zalecana rezerwacja | diagram 3.2a | spełnione |
| węzeł początkowy i końcowy | 3.2a i 3.2b | spełnione |
| decyzje z opisanymi warunkami | 3.2a i 3.2b, tabele decyzji pod diagramami | spełnione |
| tory dla uczestników | 3.2a: 3 tory, 3.2b: 4 tory | spełnione |
| przebiegi bez powodzenia | rezygnacja, zajęty termin, nieudana płatność, pusta kolejka | spełnione |
| usprawnienie widoczne w rozdziale | szare przypadki i kroki, diagram 3.2b z kolejką | spełnione |

Zadanie mówi o „diagramie” przypadków użycia w liczbie pojedynczej. Warto zapytać prowadzącego, czy podział na mapę i sześć diagramów mu odpowiada.

## Zgodność rozdziału 4

| Wymaganie z PDF-a i slajdu | Gdzie to mamy | Stan |
|---|---|---|
| klasy z atrybutami i metodami | diagramy 1–6, 37 klas i interfejsów, 12 enumów | spełnione |
| asocjacja, dziedziczenie, kompozycja, agregacja | wszystkie cztery, np. `Klient — Wizyta`, `Zadatek → Platnosc`, `Prowizja ◆ DowodProwizji`, `Pracownik ◇ Usluga` | spełnione |
| krotności przy każdej relacji | wszystkie relacje; tabela „Krotności i reguły biznesowe” | spełnione |
| klasy wynikające z usprawnienia | szare tło; diagramy 4 i 6 w całości, część klas na 2, 3 i 5 | spełnione |
| metody odpowiadające działaniom systemu | tabela „Spójność z rozdziałami 2 i 3”: WF → UC → metoda | spełnione |
| opis klas i uzasadnienie relacji | tabela relacji pod każdym diagramem | spełnione |
| zgodność z diagramami z rozdziału 3 | każdy UC-01 do UC-30 ma metodę | spełnione |
| dodatki z zajęć 4 | przegląd pakietów, C4 poziom 1 i 2, ADR-001 do ADR-005, model w bazie i w kodzie | ponad wymagania |

Jak w rozdziale 3, model jest podzielony na kilka diagramów. Warto zapytać prowadzącego, czy podział mu odpowiada.

## Terminy

| # | Rozdział | Zajęcia |
|---|---|---|
| 1 | Analiza Booksy i usprawnienia | 03.10.2026 |
| 2 | Wymagania systemowe | 17.10.2026 |
| 3 | Przypadki użycia, diagram aktywności | 07.11.2026 |
| 4 | Diagram klas | 21.11.2026 |
| 5 | Harmonogram i ryzyka | 05.12.2026 |
| 6 | Wzorce i strategia testowania | 19.12.2026 |
| 7 | Prezentacja i oddanie dokumentu | 16.01.2027 |
