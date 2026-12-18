# Prezentacja: plan slajdów i skrypt

Prezentacja na zajęciach 16.01.2027. Zadanie projektowe nie podaje osobnych wymagań co do samej prezentacji, więc pokazujemy to, czego wymaga dokument: każdy rozdział ma swój ślad, a usprawnienie jest widoczne od analizy po testy.

## Założenia

- **Czas:** 10–12 minut + pytania, 2 osoby. Pokaz z PDF na komputerze w sali. 12 slajdów głównych, reszta w zapasie (Z1–Z15).
- **Jedna historia.** Prowadzimy słuchacza przez jeden przypadek, odwołanie wizyty Kamila, i pokazujemy, jak przechodzi przez wymagania, diagramy, klasy, plan i testy. Tabliczka na każdym slajdzie mówi, którego rozdziału dotyczy.
- **Na slajdzie jedna rzecz do zapamiętania:** diagram, tabela albo liczba. Resztę mówimy.
- **Zakres:** wyceniamy i planujemy podstawę oraz Szybką Zamianę. Prowizja i potwierdzona obecność są w dokumencie jako następny etap i mają jeden slajd (6).
- **Dwie osoby, nierówny podział.** Osoba 1 mówi krótko i prosto: początek (slajdy 1–3) i zakończenie. Osoba 2 prowadzi część techniczną (slajdy 4–11) i odpowiada na pytania.

## Podział czasu i mówienia

| Slajd | Temat | Rozdział | Mówi | Czas |
|---|---|---|---|---|
| 1 | Tytuł | | 1 | 0:15 |
| 2 | Historia Kamila | 1 | 1 | 1:00 |
| 3 | Problemy klienta i salonu (Booksy działa, ale) | 1 | 1 | 1:00 |
| 4 | Wspólna myśl | 1 | 2 | 1:00 |
| 5 | Szybka Zamiana (MVP) | 1, 2 | 2 | 1:15 |
| 6 | Kolejne usprawnienia: prowizja i obecność | 1, 2 | 2 | 0:45 |
| 7 | Wymagania: liczby i NF z wartością | 2 | 2 | 0:50 |
| 8 | Diagram aktywności Szybkiej Zamiany | 3 | 2 | 1:15 |
| 9 | Model klas: pakiety i Observer | 4 | 2 | 1:00 |
| 10 | Harmonogram i ryzyka | 5 | 2 | 1:15 |
| 11 | Wzorce i testy | 6 | 2 | 1:15 |
| 12 | Ścieżka przez cały projekt, zakończenie | 1–6 | 2 i 1 | 0:45 |

Razem ok. 11,5 min. Osoba 1 mówi ok. 3 minut (slajdy 1–3 i dwa zdania na końcu), osoba 2 ok. 8,5 min.

## Skrypt

**1. Tytuł (osoba 1).** „Zwolnione. Żaden termin nie przepada. Jesteśmy [imiona], to projekt z inżynierii oprogramowania.”

**2. Historia Kamila (osoba 1).** Kamil ma w piątek o 17:00 strzyżenie i wpłacił 30 zł zadatku. W czwartek wieczorem coś mu wypada i odwołuje. Godzinę później termin bierze ktoś inny. Salon dostał pieniądze dwa razy, a Kamil stracił 30 zł. Booksy pisze salonom wprost, że w takiej sytuacji „zarabiasz dwukrotnie”. Od tego zaczęliśmy.

**3. Problemy (osoba 1).** Booksy ma mocne strony: wyszukiwarkę i program dla salonu w jednym miejscu, rezerwację przez całą dobę i opinie tylko po prawdziwej wizycie. Nas interesowało, co w nim boli. Klienta boli utrata zadatku (35 opinii, głównie spoza Polski) i zablokowana opinia po „nieobecności”. Salon boli prowizja do 45% ceny i pusta godzina po późnym odwołaniu (48 z 77 opinii o prowizji jest z Polski). To próba 509 opinii, nie badanie rynku.

**4. Wspólna myśl (osoba 2).** We wszystkich trzech sporach decyduje dziś jedna strona jednym kliknięciem. U nas decyduje to, co zapisał system: przejęty termin, droga klienta z wyszukiwarki, skan kodu w salonie. Z tego wynikają trzy usprawnienia.

**5. Szybka Zamiana (osoba 2).** To nasze główne usprawnienie i dla niego budujemy pierwszą wersję. Dzień przed wizytą klient klika „Będę”. Przy odwołaniu widzi, co się stanie z jego pieniędzmi. Zwolniony termin dostaje po kolei jedna osoba z listy i ma 15 minut na decyzję. Kasia nie odpowiada, Marek przyjmuje. Kamil dostaje kupon na 30 zł. Kupon staje się aktywny, gdy w piątek termin jest naprawdę zajęty. Gdy do wizyty zostało mniej niż 2 godziny, oferta idzie do wszystkich naraz.

**6. Kolejne usprawnienia (osoba 2).** Dwa pozostałe usprawnienia są opisane w całym dokumencie, ale na start ich nie budujemy. Dojdą w następnym etapie. Pierwsze to prowizja z limitem i dowodem. Za koloryzację za 300 zł Booksy bierze 105–135 zł, a my 30 zł, i tylko za klienta z naszej wyszukiwarki. Drugie to potwierdzona obecność. Skan kodu w salonie wygrywa z oznaczeniem „nieobecny”. Zadatek za projekt (tatuaż) jest w zapasie Z1.

**7. Wymagania (osoba 2).** Mamy 31 wymagań funkcjonalnych, 33 reguły biznesowe i 14 niefunkcjonalnych, każde z liczbą. Trzy przykłady. 0 podwójnych rezerwacji przy 100 równoczesnych próbach (NF-03). Oferta wysłana w mniej niż 60 sekund (NF-02). Rezerwacja w najwyżej 4 krokach (NF-07).

**8. Diagram aktywności (osoba 2).** Pokazujemy wycinek diagramu 3.2b, czyli pętlę kolejki dla Kamila. Najpierw Kasia dostaje ofertę i 15 minut. Nie odpowiada, więc system pyta, czy ktoś jeszcze czeka. Marek przyjmuje ofertę i płaci, a Kamil ma kupon oczekujący. Gdy nikt nie czeka, termin wraca do puli. Pozostałe przypadki użycia są w zapasie Z6.

**9. Model klas (osoba 2).** Model ma 38 klas w 6 pakietach. Pakiety 1–3 to podstawa, którą miałby każdy serwis rezerwacji. Szybka Zamiana i pozostałe usprawnienia podłączają się do niej przez interfejs `ObserwatorWizyty`. Dzięki temu podstawa ich nie zna. To wzorzec Observer i decyzja ADR-006. Metody wynikają z wymagań. Na przykład `OfertaTerminu.przyjmij()` to WF-05 i UC-07.

**10. Harmonogram i ryzyka (osoba 2).** Szacunek COCOMO II dla MVP: 181,3 osobotygodnia, 55 tygodni, 4 osoby. Pokazujemy etapy i ścieżkę krytyczną. Szybka Zamiana leży na tej ścieżce. Trzy ryzyka: dwie osoby przyjmują ofertę w tej samej sekundzie (R-01), salony nie chcą kuponów (R-02) i kod z AI bez przeglądu (R-06). Każde ma sposób redukcji.

**11. Wzorce i testy (osoba 2).** Użyliśmy trzech wzorców: Observer, State i Strategy. Każdy ma powód w konkretnej funkcji. Testy układamy w piramidę: 70% jednostkowych, 20% integracyjnych, 10% e2e. Najważniejszy test: 100 osób przyjmuje ten sam termin naraz. Powstaje 1 wizyta, a reszta dostaje komunikat „termin zajęty”.

**12. Zakończenie (osoba 2, potem osoba 1).** Osoba 2: „To samo przyjęcie oferty przechodzi przez każdy rozdział: problem, wymaganie, przypadek użycia, klasa, ryzyko, test.” Osoba 1: „Pominęliśmy szczegóły płatności, faktury i marketing. Nie obiecujemy, że usuniemy nieobecności, tylko że je ograniczymy. Zwolnione, żaden termin nie przepada. Dziękujemy, pytania?”

## Slajdy zapasowe na pytania

Nie pokazujemy ich w głównym przebiegu. Skrót odpowiedzi jest też w [Krótko o projekcie](../00_krotko_o_projekcie.md), sekcja „Pytania i przypadki brzegowe”.

| Nr | Slajd | Na jakie pytanie |
|---|---|---|
| Z1 | Zaliczka za projekt: tabela 200 zł + 100 zł przy tatuażu | „A co z tatuażystami?” |
| Z2 | Czas na decyzję: 15 min albo wszyscy naraz, cisza nocna 22–7 | „A jak ktoś odwoła godzinę przed?” |
| Z3 | Koszt salonu: 319 zł zamiast 740–890 zł miesięcznie | „Z czego żyje aplikacja?” |
| Z4 | Pełna tabela NF-01 do NF-14 | „Jakie macie wymagania niefunkcjonalne?” |
| Z5 | Diagram aktywności 3.2b w całości | „Pokażcie cały diagram odwołania” |
| Z6 | Przypadki użycia: mapa 6 obszarów i tabela aktorów | „Jacy są aktorzy?”, „Ile macie przypadków użycia?” |
| Z7 | Architektura: C4 kontenery, Worker, ADR-001 do ADR-006 | „Gdzie to działa?”, „Jakie decyzje podjęliście?” |
| Z8 | Trzy mocne strony Booksy, oceny 4,4 / 2,9 | „Co w Booksy jest dobre?” |
| Z9 | Trzy usprawnienia w jednej tabeli sporów | „Jakie macie usprawnienia?” |
| Z10 | Prowizja: Ania, koloryzacja za 300 zł, trzy warunki | „Jak działa prowizja?” |
| Z11 | Potwierdzona obecność: tabela 2×2 | „Kto decyduje, czy wizyta się odbyła?” |
| Z12 | Przypadki użycia: diagram 2 „Odwołanie i potwierdzanie” | „Pokażcie diagram przypadków użycia” |
| Z13 | Diagram aktywności 3.2a (rezerwacja) | „Pokażcie proces rezerwacji” |
| Z14 | Wycinek diagramu klas 4 z `OfertaTerminu` | „Jakie metody ma klasa oferty?” |
| Z15 | Pominięte i nie obiecujemy | „Czego nie robicie?” |

Pozostałe diagramy (przypadki użycia 1–6, klasy 1–6, C4 poziom 1) są w dokumencie, w katalogu `docs/diagramy/`.

## Ściąga na trudne pytania

Pytania, które wskazał zewnętrzny przegląd spójności (04.12.2026). Odpowiedzi opisują stan po poprawkach.

| Pytanie | Odpowiedź | Gdzie w dokumencie |
|---|---|---|
| „Po co salon ma wydawać kupon, skoro w Booksy zarobiłby na tym terminie dwa razy?” | W pierwszej wersji salon oddaje podwójny zarobek, ale wartość zadatku zostaje u niego jako kupon na kolejną wizytę. Mówimy wprost, że to hipoteza: klient z kuponem wraca. Korzyść salonu (niższa prowizja, najwyżej 30 zł) przychodzi w wersji 2, a w pilotażu mierzymy, ilu klientów wraca z kuponem (R-02). | rozdz. 1.5, Z3, `00_krotko` |
| „Pakiet Rezerwacje nie zależy od usprawnień, a `Wizyta` nalicza prowizję i przyjmuje skan. To nie jest cykl?” | Był i go usunęliśmy. `Wizyta` powiadamia obserwatorów przez interfejs `ObserwatorWizyty` z pakietu 3. Lista, abonament i licznik go realizują, a skan, sprzeciw i ocena wskazują wizytę asocjacją skierowaną. Pakiety 1–3 nie znają żadnej klasy z 4–6. | rozdz. 4, ADR-006 |
| „Jak podważyć prowizję za stałego klienta, który był w salonie przed aplikacją?” | Właściciel dołącza dowód spoza systemu, np. zrzut starego kalendarza. Wskazanie wizyty w systemie jest opcjonalne (`0..1`), bo taka wizyta i tak zablokowałaby prowizję (RB-22). Klient z zaimportowanej bazy liczy się jako znany tylko dla wizyt po dacie importu. | WF-16, RB-22, RB-24 |
| „Co, jeśli klient spóźni się 45 minut, zeskanuje kod i cofnie nieobecność?” | Nie może. Skan działa od 30 minut przed do 15 minut po planowanym początku (RB-27). Wizytę, której salon nie oznaczył, system zamyka po 24 h (RB-33). | RB-27, RB-33, WF-25 |
| „Terminy widać na 14 dni, a tatuaż rezerwuje się na miesiące. Jak to się spina?” | 14 dni to domyślny widok, który testujemy w NF-01. Horyzont rezerwacji ustawia salon, a dalsze terminy klient przewija. | WF-01, NF-01 |
| „Ktoś odwołał, nikt z kolejki nie wziął terminu, ale potem zarezerwował go ktoś z wyszukiwarki. Kamil dostaje kupon?” | Tak. Lista oczekujących słucha też zdarzenia nowej wizyty i dolicza ją do zwolnionego terminu. Kupon jest najpierw oczekujący i aktywuje się w chwili rozpoczęcia terminu, jeśli nowe wizyty nadal zajmują łącznie co najmniej połowę czasu. Gdy zastępca odwoła, kupon znika (RB-08). | WF-01 6a, WF-07, RB-08, diagram 3.2b |
| „Czy przełożenie nie jest furtką, żeby nie płacić zadatku?” | Nie. Przełożenie po czasie darmowego odwołania pobiera nowy zadatek, a wizytę można przełożyć najwyżej 2 razy. | WF-15, RB-20 |
| „Skąd te 35 opinii o zadatku, skoro to nie Polska?” | Tylko 7 z 35 opinii jest z Polski i mówimy to na slajdzie. Problem salonu (pusta godzina, prowizja) jest polski: 48 z 77 opinii. Problem klienta jest szerszy, ale mniej polski. To próba 509 opinii, nie badanie rynku. | rozdz. 1.3 |
| „Salon może wpisać klienta poza systemem, żeby nie oddać kuponu?” | Tak, i to ryzyko znamy: kupon liczy tylko wizyty w systemie. Dlatego w pilotażu mierzymy odsetek terminów zapełnionych z kolejki, a w wersji 2 korzyścią salonu jest niższa prowizja. | R-02 |
| „Jak utrzymacie system z abonamentu 119 zł i prowizji do 30 zł przy SMS-ach i ręcznej weryfikacji salonów?” | Stawki to założenia projektowe, nie model kosztów. Kosztów powiadomień i pracy administratora nie szacujemy: to założenie poza zakresem. Rozdział 5 wycenia tylko pracę zespołu. Mówimy to wprost, zamiast podawać wymyślone liczby. | rozdz. 1, rozdz. 5 |

## Co trzeba przygotować

- Próba na czas z telefonem: cały przebieg bez slajdów zapasowych w 11–12 minut. Osoba 1 uczy się slajdów 1–3 i dwóch zdań na końcu.
- Wydruk diagramów z dokumentu na próbę czytelności.
- Po każdej zmianie slajdów: wyeksportować PDF na nowo i sprawdzić każdą stronę na zrzutach.

## Wygląd: arkusze rysunku technicznego

Wybrany kierunek: każdy slajd to arkusz dokumentacji technicznej. Kontrakt kierunku jest w `.impeccable/surfaces/docs-prezentacja-index-html.md`.

### Stałe elementy arkusza

- **Arkusz:** biały papier z delikatną siatką milimetrową, czarna ramka, format 16:9.
- **Tabliczka rysunkowa** w prawym dolnym rogu: „Zwolnione”, numer arkusza (np. 6/12), rozdział dokumentu (np. „Rozdz. 1, 3”), kto mówi. Prowadzący widzi na każdym slajdzie, który rozdział jest pokazywany, bez dodatkowych napisów.
- **Czerwona chmurka zmiany** zaznacza to, co jest naszym usprawnieniem, a na diagramach miejsce, o którym mówimy. Czerwień nie występuje nigdzie indziej.
- **Linie wymiarowe** ze strzałkami zamiast ramek i dymków przy liczbach, np. `|← 15 min →|` przy czasie na decyzję.
- **Szare tło** oznacza usprawnienie, tak samo jak na diagramach UML z rozdziałów 3 i 4.
- **Pismo:** tytuły, etykiety i liczby pismem technicznym ISO 3098, tekst ciągły czytelnym krojem bezszeryfowym. Najmniejszy tekst na slajdzie ma 24 px przy 1920×1080, bo PDF idzie na rzutnik.


### Jak powstanie

1. HTML/CSS: jeden plik `docs/prezentacja/index.html`, slajd 1920×1080 na stronę, czcionki dołączone lokalnie, bez internetu.
2. W katalogu `docs/diagramy/` po wygenerowaniu PNG uruchom `uv run --with pillow python slajdy.py`. Skrypt zapisuje w `../prezentacja/img/` pętlę kolejki, pakiety, klasę asocjacyjną, widok UC bez legendy oraz kopie mapy i kontenerów. Pliki mają nazwy z `index.html`. Po zmianie geometrii sprawdź pozycje `.ball` i `.rev` w procentach.
3. Eksport do `docs/prezentacja/Zwolnione.pdf` przez Chromium (Playwright), sprawdzenie każdej strony na zrzutach.
