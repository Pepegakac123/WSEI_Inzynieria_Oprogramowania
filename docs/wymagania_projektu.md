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
| funkcje, interakcje i reakcje systemu | punkt 2.1: WF-01 do WF-31, RB-01 do RB-33 | spełnione |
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
| przebiegi bez powodzenia | rezygnacja, zajęty termin, nieudana płatność, pusta kolejka i nikt nie rezerwuje terminu z puli | spełnione |
| usprawnienie widoczne w rozdziale | szare przypadki i kroki, diagram 3.2b z kolejką | spełnione |

Zadanie mówi o „diagramie” przypadków użycia w liczbie pojedynczej. Warto zapytać prowadzącego, czy podział na mapę i sześć diagramów mu odpowiada.

## Zgodność rozdziału 4

| Wymaganie z PDF-a i slajdu | Gdzie to mamy | Stan |
|---|---|---|
| klasy z atrybutami i metodami | diagramy 1–6, 38 klas i interfejsów, 13 enumów | spełnione |
| asocjacja, dziedziczenie, kompozycja, agregacja | wszystkie cztery, np. `Klient — Wizyta`, `Zadatek → Platnosc`, `Prowizja ◆ DowodProwizji`, `Pracownik ◇ Usluga`; do tego asocjacje skierowane i realizacja interfejsu `ObserwatorWizyty` | spełnione |
| krotności przy każdej relacji | wszystkie relacje; tabela „Krotności i reguły biznesowe” | spełnione |
| klasy wynikające z usprawnienia | szare tło; diagramy 4 i 6 w całości, część klas na 2, 3 i 5 | spełnione |
| metody odpowiadające działaniom systemu | tabela „Spójność z rozdziałami 2 i 3”: WF → UC → metoda | spełnione |
| opis klas i uzasadnienie relacji | tabela relacji pod każdym diagramem | spełnione |
| zgodność z diagramami z rozdziału 3 | każdy UC-01 do UC-30 ma metodę | spełnione |
| dodatki z zajęć 4 | przegląd pakietów bez cyklu zależności, C4 poziom 1 i 2, ADR-001 do ADR-006, model w bazie i w kodzie | ponad wymagania |

## Poprawki po przeglądzie spójności (04.12.2026)

Zewnętrzny przegląd usprawnień (Gemini, raport tylko lokalnie w `research/`) wskazał luki. Każdą sprawdziliśmy w tekście i poprawiliśmy we wszystkich rozdziałach:

| Luka | Poprawka |
|---|---|
| spóźniony klient cofał skanem nieobecność do końca wizyty | okno skanu do 15 min po początku (RB-27), automatyczne zamknięcie nieoznaczonej wizyty (RB-33) |
| kupon po przejęciu terminu spoza kolejki był tylko w FAQ | WF-01 6a, WF-07, RB-08, diagram 3.2b, `ListaOczekujacych` jako obserwator wizyty |
| przełożenie po czasie bez nowego zadatku i bez limitu | WF-15, RB-20, Bramka przy UC-05 |
| podważenie prowizji wymagało wizyty z systemu | dowód spoza systemu, `ZgloszeniePodwazenia → 0..1 Wizyta` (WF-16, RB-24) |
| cykl zależności pakiet 3 ↔ pakiety 4–6 | wzorzec Observer i asocjacje skierowane (ADR-006) |
| drobniejsze: lista z wyszukiwarki, brutto/netto, gotowy projekt w kolejce, karny zadatek a kupon i RB-07, ważność kuponu, cisza nocna, saldo kuponu, import bazy, karencja wpisu, NF-07, nazwy klas w 1.4, 3 czy 4 usprawnienia | RB-07, RB-11, RB-12, RB-16 do RB-22, RB-30, WF-03, WF-08, WF-31, NF-07, rozdział 1 i `00_krotko` |

Jak w rozdziale 3, model jest podzielony na kilka diagramów. Warto zapytać prowadzącego, czy podział mu odpowiada.

## Zgodność rozdziału 5

| Wymaganie z PDF-a i slajdu 59 | Gdzie to mamy | Stan |
|---|---|---|
| COCOMO II: parametry, wynik z kalkulatora, osobotygodnie, czas, zespół | punkt 5.4: 47,7 osobomiesiąca, 181,3 osobotygodnia, 12,6 miesiąca, 3,8 osoby, przedział 6–17 KSLOC | spełnione |
| jedno zdanie uzasadnienia na parametr | punkt 5.4, tabela parametrów (8 parametrów, reszta Nominal) | spełnione |
| etapy: nazwa, czas, produkty; usprawnienie jako osobny etap | punkt 5.5, etap 7 Szybka Zamiana | spełnione |
| Gantt zgodny z szacowaniem | punkt 5.6: 55 tygodni = 12,6 miesiąca, ścieżka krytyczna | spełnione |
| ryzyka: poziom, redukcja, przyczyna → zdarzenie → skutek, ryzyko usprawnienia | punkt 5.7: R-01 do R-06, w tym R-01 i R-02 dla usprawnienia, R-06 dla AI | spełnione |

Szacujemy MVP (podstawa + Szybka Zamiana), a nie pełny zakres z rozdziałów 1–4 (punkt 5.1). Warto potwierdzić u prowadzącego, że to podejście mu odpowiada.

## Zgodność rozdziału 6

| Wymaganie z PDF-a | Gdzie to mamy | Stan |
|---|---|---|
| minimum 2 wzorce adekwatne do projektu | punkt 6.1: Observer, State, Strategy | spełnione |
| powód wyboru z konkretnej funkcji | tabela na początku 6.1 i akapit „Po co” przy każdym wzorcu | spełnione |
| implementacja w pseudokodzie | pseudokod przy każdym wzorcu | spełnione |
| wpływ na strukturę, system bez wzorca | akapity „Bez wzorca” i tabela „Wpływ na strukturę systemu” | spełnione |
| piramida: udział, zakres, narzędzie, kryterium akceptacji | punkt 6.2, tabela piramidy (70 / 20 / 10%) | spełnione |
| co pokrywają testy integracyjne i e2e | tabela „Co pokrywają testy integracyjne i e2e” | spełnione |
| przykłady jednostkowe, w tym błąd | trzy testy, trzeci to oferta po czasie (WF-05 1a) | spełnione |
| opis narzędzi i interpretacja wyników | tabele „Narzędzia” i „Interpretacja wyników” | spełnione |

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

## Zgodność prezentacji

| Wymaganie | Gdzie to mamy | Stan |
|---|---|---|
| prezentacja na zajęciach, 2 osoby | `docs/prezentacja/plan_i_skrypt.md`: osoba 1 ok. 3 min (slajdy 1–3 i zakończenie), osoba 2 reszta | gotowe do próby |
| czas 10–12 min | 12 slajdów głównych, ok. 11,5 min; reszta w zapasie (Z1–Z15) | do sprawdzenia na próbie |
| usprawnienie widoczne we wszystkich rozdziałach | slajd 4 (wspólna myśl), slajdy 5–11 i ścieżka na slajdzie 12 | spełnione dla rozdziałów 1–6 |
| rozdziały 5 i 6 | slajdy 10 i 11 | spełnione: slajd 10 (harmonogram, ryzyka) i 11 (wzorce, testy) |
| pytania prowadzącego | ściąga Q&A w `plan_i_skrypt.md` | gotowe |
