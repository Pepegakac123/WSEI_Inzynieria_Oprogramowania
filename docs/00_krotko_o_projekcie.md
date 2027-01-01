# Krótko o projekcie

Budujemy aplikację do rezerwowania wizyt u fryzjerów, barberów, kosmetyczek, fizjoterapeutów, groomerów i tatuażystów, podobną do Booksy. Nazywamy ją **SlotIn**, ze sloganem „Żaden termin nie przepada”.

Pełna analiza jest w [rozdziale 1](01_analiza_i_usprawnienia.md), a dokładne zasady w [rozdziale 2](02_wymagania.md) (reguły RB-01 do RB-35).

## Wiadomość w windzie (ok. 1 minuty)

> Masz wizytę u fryzjera i wpłacasz 50 zł zadatku. Dzień wcześniej coś ci wypada. Odwołujesz i 50 zł przepada, choć godzinę później ktoś inny bierze ten termin. Salon też nie ma lekko: klienci nie przychodzą, a za nowego klienta z Booksy oddaje nawet 45% ceny pierwszej wizyty.
>
> U nas dzień przed wizytą klikasz „Będę”. Gdy odwołasz, proponujemy termin po kolei osobom z listy oczekujących. Jeśli ktoś go weźmie, dostajesz kupon o wartości zadatku na następną wizytę. Salon płaci niższy abonament, za nowego klienta z naszej wyszukiwarki oddaje najwyżej 30 zł i widzi dowód, skąd ten klient przyszedł. A gdy przyjdziesz, skanujesz kod w salonie, więc nikt nie oznaczy cię jako nieobecnego.

**Wspólna myśl:** dziś o pieniądzach w sporze decyduje jedno kliknięcie jednej strony. U nas decyduje to, co zapisał system: przejęty termin (kupon), droga klienta z wyszukiwarki (prowizja) i skan kodu w salonie (obecność).

## Jaki problem rozwiązujemy

| Kto | Problem | Dowód z naszej próby | Usprawnienie |
|---|---|---|---|
| Klient | traci zadatek, choć termin od razu zajmie ktoś inny | największa kategoria skarg klientów (35 opinii, głównie spoza Polski) | Szybka Zamiana |
| Klient | salon oznacza go jako nieobecnego i blokuje opinię | 22 opinie, 12 z Polski | Potwierdzona obecność |
| Salon | wysoka prowizja za nowych klientów bez dowodu, skąd przyszli | największa skarga salonów (77 opinii, 48 z Polski) | Prowizja z limitem i dowodem |
| Salon | późne odwołania i nieobecności zostawiają pustą godzinę | lista w Booksy nie trzyma terminu dla nikogo | Szybka Zamiana, Potwierdzona obecność |

## Usprawnienia w trzech zdaniach

1. **Szybka Zamiana:** „Będę” dzień przed wizytą, zwolniony termin dostaje po kolei jedna osoba z listy (15 minut na decyzję), a odwołujący po czasie dostaje kupon, jeśli ktoś przejmie termin. Wariant dla tatuażystów: osobna opłata za przygotowanie projektu.
2. **Prowizja z limitem i dowodem:** abonament 119 zł + 25 zł za każdego kolejnego pracownika, za nowego klienta z wyszukiwarki 10% pierwszej wizyty (5–30 zł), zawsze z dowodem drogi klienta.
3. **Potwierdzona obecność:** pytanie 2 h przed wizytą, skan kodu QR w salonie wygrywa z „nieobecny”, sprzeciw „Byłem”, a po 2 nieobecnościach w 6 miesięcy zadatek 20%.

**Pierwsza wersja (MVP):** podstawa systemu i Szybka Zamiana. Prowizja z dowodem i Potwierdzona obecność wchodzą w drugiej wersji (rozdział 5).

## Pytania i przypadki brzegowe

| Pytanie | Odpowiedź |
|---|---|
| Czym jest kupon? | Kwotą w aplikacji, którą klient odlicza od kolejnej wizyty w tym samym salonie. To nie gotówka. Ważny 3 miesiące, potem pieniądze zostają u salonu. |
| Dlaczego kupon, a nie zwrot? | Przy zwrocie salon tylko traci i nie miałby powodu tego włączać. Kupon zatrzymuje pieniądze w salonie i daje klientowi powód, żeby wrócić. |
| Co jeśli termin weźmie ktoś spoza listy? | Też liczy się jako przejęty. Gdy nowa wizyta zajmie tylko część terminu, kupon jest odpowiednio mniejszy: połowa terminu to połowa zadatku. |
| Co jeśli dwie osoby klikną naraz? | Termin dostaje pierwsza, druga widzi, że jest zajęty (NF-03). Na czas płatności termin jest zablokowany na 5 minut. |
| Do kiedy odwołanie jest darmowe? | Ustala salon: od 6 do 48 h przed wizytą, domyślnie 24 h. O „Będę” pytamy 3 h przed tą granicą, więc klient zdąży odwołać bez straty. |
| Co jeśli to salon odwoła zastępcę? | Kupon zostaje, bo odwołujący nie odpowiada za decyzję salonu. |
| Co jeśli ktoś ignoruje oferty? | Oferta przechodzi dalej. Po 3 zignorowanych z rzędu wpis jest wyłączany, a ponownie zapisać się można po 7 dniach. |
| Ile wpisów na listach może mieć klient? | Najwyżej 3 aktywne. |
| Co jeśli nikt nie przyjmie oferty? | Termin wraca do puli wolnych, a zadatek zostaje u salonu. |
| Co jeśli klient nie kliknie „Będę”? | Wizyta z zadatkiem zostaje. Bez zadatku termin trafia do kolejki, gdy minie czas darmowego odwołania, ale klient traci go dopiero, gdy ktoś inny go weźmie. |
| Co jeśli wizytę odwołuje salon? | Klient dostaje pełny zwrot albo przenosi płatność na nowy termin. |
| Czy salon musi brać zadatki? | Nie. Bez zadatku działają „Będę” i kolejka, tylko bez kuponu. |
| Z czego żyje aplikacja? | Z abonamentu i prowizji za nowych klientów. Nie sprzedajemy promocji w wyszukiwarce. |
| Ile salon zapłaci w porównaniu z Booksy? | 3 pracowników, 10 nowych klientów po 150 zł: 319 zł zamiast 740–890 zł netto w Booksy z włączonym Boost. Bez Boost Booksy kosztuje 215 zł, ale nie promuje salonu. U nas sam abonament to 169 zł. |
| Co jeśli klient obejrzał salon u nas, a zarezerwował z Instagrama? | Prowizji nie ma. Liczy się tylko przejście z wyników prosto do rezerwacji, do 60 minut. |
| Co jeśli salon uważa prowizję za niesłuszną? | Ma 30 dni na zgłoszenie z dowodem, rozstrzyga administrator. |
| Czy salon może oznaczyć nieobecność, żeby nie płacić prowizji? | Nie, jeśli klient zeskanował kod. Bez skanu tak, ale przy 30 zł mało się to opłaca. |
| Czy zapisujemy lokalizację klienta? | Nie. Sprawdzamy ją tylko przy skanie i zapisujemy wynik: tak albo nie (NF-13). |
| Co jeśli pracownik nie oznaczy wizyty? | Po 24 h system zamyka ją jako odbytą. |

## Czego nie obiecujemy

- Ograniczamy nieobecności, ale ich nie usuwamy.
- Kolejka nie jest naszym wynalazkiem. Nowe jest połączenie jej z „Będę” i kuponem.
- Niska prowizja też nie jest nowa. Wyróżnia nas połączenie limitu i dowodu.
- Korzyści dla salonu i nasze stawki to założenia do sprawdzenia na prawdziwych salonach.
- Research zrobiło AI: liczby skarg pochodzą z próby 509 opinii i ok. 6 wątków na Reddicie i są orientacyjne.
