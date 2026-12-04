# Prezentacja: plan slajdów i skrypt

Prezentacja na zajęciach 16.01.2027. Zadanie projektowe nie podaje osobnych wymagań co do samej prezentacji, więc pokazujemy to, czego wymaga dokument: każdy rozdział musi mieć swój ślad, a usprawnienie ma być widoczne od analizy po testy.

## Założenia

- **Czas:** 10–12 minut + pytania, 2 osoby. Pokaz z PDF na komputerze w sali. Główny przebieg ma 19 slajdów. Jeśli prowadzący da mniej, skracamy slajdy 4 i 12 do jednego zdania.
- **Jedna historia zamiast sześciu rozdziałów.** Nie omawiamy rozdział po rozdziale. Prowadzimy słuchacza przez jeden przypadek, odwołanie wizyty Kamila, i pokazujemy, jak przechodzi przez wymagania, diagramy, klasy, plan i testy. Rozdziały są w tle, a tabliczka na każdym slajdzie mówi, którego dotyczy.
- **Na slajdzie najwyżej jedna rzecz do zapamiętania:** jeden diagram, jedna tabela 2×2 albo jedna liczba. Resztę mówimy, a szczegóły są w dokumencie i na slajdach zapasowych.
- **Diagramy pokazujemy we fragmentach.** Pełne diagramy są czytelne na papierze, ale nie na rzutniku. Na slajd trafia wycinek z zaznaczonym miejscem, o którym mówimy, a cały diagram jest w zapasie.
- **Ten sam styl co diagramy:** czarno-biało-szary, szare tło = usprawnienie Zwolnione. Jeden kolor akcentu tylko do zaznaczeń.

## Struktura w skrócie

| Część | Slajdy | Czas | Rozdział |
|---|---|---|---|
| Problem | 1–4 | 2,5 min | 1 |
| Rozwiązanie | 5–9 | 3,5 min | 1, 2 |
| Jak to zaprojektowaliśmy | 10–15 | 3,5 min | 2, 3, 4 |
| Jak to zbudujemy i sprawdzimy | 16–17 | 1,5 min | 5, 6 |
| Spójność i zakończenie | 18–19 | 1 min | wszystkie |

Razem ok. 12 minut. Dawne slajdy „Przypadki użycia: kto i co” i „Architektura i decyzje” przeszły do zapasu (Z6, Z7), a slajd 4 mówimy w 1 minutę. Dodaliśmy slajd 5 ze wspólną myślą, bo bez niego trzy usprawnienia wyglądają jak trzy osobne funkcje.

## Slajdy i skrypt

### 1. Tytuł (10 s)

**Na slajdzie:** „Zwolnione”, pod spodem „Żaden termin nie przepada”. Nazwiska, przedmiot, data.

**Mówimy:** Nazywamy się …, przedstawiamy Zwolnione, marketplace rezerwacji wizyt, który robi jedną rzecz inaczej niż Booksy: nie pozwala, żeby zwolniony termin się zmarnował.

### 2. Historia Kamila (40 s)

**Na slajdzie:** oś czasu w trzech krokach: „czw 20:00 Kamil odwołuje” → „czw 21:00 ktoś bierze termin” → „Kamil: −30 zł”. Nic więcej.

**Mówimy:** Kamil ma w piątek o 17:00 strzyżenie i wpłacił 30 zł zadatku. W czwartek wieczorem wypada mu coś ważnego i odwołuje. Godzinę później termin bierze ktoś inny. Salon ma zapłacony termin dwa razy, a Kamil traci 30 zł. Booksy pisze salonom wprost, że w takiej sytuacji „zarabiasz dwukrotnie”. To jest punkt wyjścia całego projektu.

### 3. Booksy: co działa (40 s)

**Na slajdzie:** trzy krótkie hasła z ikonami: wyszukiwarka i program dla salonu w jednym; rezerwacja 24/7 z przypomnieniami; opinie tylko po prawdziwej wizycie. Pod spodem: Capterra 4,4 / Trustpilot 2,9.

**Mówimy:** Booksy to lider w Polsce i nie bez powodu. Te trzy rzeczy zostawiamy w naszym produkcie. Ciekawy jest kontrast ocen: salony dobrze oceniają sam program, ale firmę oceniają słabo. Ludzie lubią aplikację, nie lubią tego, jak Booksy obchodzi się z ich pieniędzmi.

### 4. Problemy klienta i salonu (1 min 20 s)

**Na slajdzie:** dwie kolumny, po dwa problemy, przy każdym jedna liczba:
- Klient: traci zadatek, choć termin zajęto (35 opinii); salon blokuje mu opinię, oznaczając nieobecność (22 opinie).
- Salon: prowizja do 45% za nowego klienta (77 opinii, 48 z Polski); późne odwołania i puste godziny.
Na dole małym drukiem: próba 509 opinii i ok. 6 wątków z Reddita.

**Mówimy:** Przeczytaliśmy ponad 500 opinii z App Store, Google Play i Trustpilot oraz wątki z Reddita. Największa skarga klientów to zadatki, a największa skarga salonów to prowizja, także w Polsce. Salony narzekają nie tylko na wysokość, ale na to, że nie mogą sprawdzić, czy klient naprawdę przyszedł z Booksy. Mówimy uczciwie: to nasza próba, a nie badanie rynku.

### 5. Wspólna myśl (30 s)

**Na slajdzie:** tabela trzech sporów: zadatek, prowizja, nieobecność. Kolumna „dziś decyduje jedna strona” i szara kolumna „u nas decyduje zapis w systemie”. Pod spodem w chmurce: „Jednostronną decyzję zastępujemy dowodem”.

**Mówimy:** Te problemy mają wspólną przyczynę. Dziś o pieniądzach w sporze decyduje jedno kliknięcie jednej strony: salon zatrzymuje zadatek, serwis nalicza prowizję, salon oznacza nieobecność. U nas decyduje to, co zapisał system: czy ktoś przejął termin, jak klient doszedł do salonu z wyszukiwarki i czy zeskanował kod w salonie. Każde z trzech usprawnień to jeden taki dowód.

### 6. Trzy usprawnienia (30 s)

**Na slajdzie:** trzy kafelki z nazwą i jednym zdaniem:
- **Szybka Zamiana:** zwolniony termin trafia po kolei do osób z listy, a odwołujący dostaje kupon.
- **Prowizja z limitem i dowodem:** najwyżej 30 zł i zawsze widać, skąd przyszedł klient.
- **Potwierdzona obecność:** skan kodu QR w salonie ma pierwszeństwo przed „nieobecny”.

**Mówimy:** Każde usprawnienie odpowiada na jeden problem z arkusza 4. Zaliczka za projekt dla tatuażystów to wariant płatności w Szybkiej Zamianie, nie czwarte usprawnienie. Pokażę je krótko, a potem jak przeszły przez cały projekt.

### 7. Szybka Zamiana (1 min 20 s)

**Na slajdzie:** cztery kroki w poziomie: „Będę” dzień przed → przy odwołaniu widać skutki → oferta po kolei, 15 min na decyzję → kupon o wartości zadatku. Pod spodem dalszy ciąg historii Kamila: Kasia nie odpowiada, Marek bierze termin, Kamil dostaje kupon 30 zł.

**Mówimy:** Dzień przed wizytą klient klika „Będę”. Gdy odwołuje, widzi, co stanie się z jego pieniędzmi, zanim potwierdzi. Termin nie idzie SMS-em do wszystkich naraz, tylko do jednej osoby z listy, która ma 15 minut na decyzję, a bliżej wizyty 5 minut. Kasia nie odpowiada, więc oferta idzie do Marka. Marek bierze termin i płaci własny zadatek. Kamil nie odzyskuje gotówki, ale dostaje kupon na 30 zł na kolejną wizytę w tym salonie. Salon nie traci, bo pieniądze zostają u niego, a klient ma powód, żeby wrócić. Nie twierdzimy, że wymyśliliśmy kolejkę: mają ją Fresha czy Vagaro. Nowe jest połączenie kolejki z potwierdzeniem i kuponem. Kupon działa też wtedy, gdy kolejka jest pusta, a termin ktoś zarezerwuje zwyczajnie.

*Jeśli padnie pytanie o tatuażystów: Zaliczka za projekt, slajd zapasowy Z1.*

### 8. Prowizja z limitem i dowodem (50 s)

**Na slajdzie:** porównanie jednej wizyty: Ania, koloryzacja za 300 zł. Booksy: 105–135 zł. Zwolnione: 30 zł. Pod spodem trzy warunki prowizji jako trzy ptaszki: przyszła z naszej wyszukiwarki, nowa w salonie, wizyta się odbyła.

**Mówimy:** Prowizja to 10% ceny pierwszej wizyty z cennika, najwyżej 30 zł netto, i tylko gdy spełnione są trzy warunki naraz. Przy każdej prowizji salon widzi dowód: datę, czego klient szukał i jak doszedł do rezerwacji. Jeśli salon pokaże, że klient był już wcześniej, także poza naszą aplikacją, np. zrzutem ze starego kalendarza, prowizja wraca. Nie sprzedajemy płatnej promocji w wyszukiwarce.

### 9. Potwierdzona obecność (50 s)

**Na slajdzie:** tabela 2×2: czy klient zeskanował kod × co oznaczył salon. Wyróżniona komórka „skan + salon oznaczył nieobecny → wizyta się odbyła”.

**Mówimy:** Dziś jeden przycisk „nieobecny” decyduje o zadatku, prowizji i prawie do opinii. U nas klient może zeskanować kod QR w salonie, ważny od 30 minut przed do 15 minut po starcie wizyty i do 200 metrów od salonu. Skan wygrywa z oznaczeniem salonu. Kto spóźni się bardziej, nie cofnie już nieobecności skanem. To też zamyka furtkę omijania prowizji przez oznaczanie nieobecności. Lokalizacji nie zapisujemy, tylko wynik: tak albo nie.

### 10. Wymagania (50 s)

**Na slajdzie:** trzy duże liczby: 31 wymagań funkcjonalnych, 33 reguły biznesowe, 14 niefunkcjonalnych. Pod spodem trzy przykłady NF z wartością: 0 podwójnych rezerwacji przy 100 równoczesnych próbach (NF-03); oferta wysłana w mniej niż 60 s (NF-02); rezerwacja w najwyżej 4 krokach (NF-07).

**Mówimy:** Każde wymaganie ma identyfikator, aktora, opis i sposób sprawdzenia. Wymagania niefunkcjonalne mają konkretne liczby, a każde z pięciu wymaganych obszarów ma co najmniej jedno. Najważniejsze dla nas jest NF-03: gdy sto osób naraz kliknie ten sam termin, powstaje dokładnie jedna wizyta. Bez tego Szybka Zamiana by nie działała.

### Z6 (zapas). Przypadki użycia: kto i co (30 s)

**Na slajdzie:** mapa 6 obszarów (`img/uc_0_mapa.png`) i tabela 6 aktorów z jednym zdaniem, co robią.

**Mówimy:** Mamy sześciu aktorów, w tym dwa systemy zewnętrzne: bramkę płatności i dostawcę powiadomień. 30 przypadków użycia podzieliliśmy na sześć obszarów, a każdy diagram ma najwyżej 7 przypadków, żeby był czytelny po wydruku. Pokażemy jeden z nich, ten, w którym działa nasze usprawnienie. W głównym przebiegu mówimy to jednym zdaniem na początku slajdu 11.

### 11. Odwołanie zawsze uruchamia kolejkę (40 s)

**Na slajdzie:** diagram 2 „Odwołanie i potwierdzanie” (`img/uc2_odwolanie.png`), chmurka na UC-14 „Zaproponuj termin kolejce”.

**Mówimy:** 30 przypadków użycia podzieliliśmy na sześć diagramów, każdy najwyżej z siedmioma przypadkami. Tu widać, jak usprawnienie wchodzi do zwykłego procesu. Odwołanie wizyty, UC-04, zawsze dołącza UC-14, czyli propozycję terminu kolejce. To relacja «include», bo dzieje się za każdym razem. Przełożenie wizyty też zwalnia termin, więc też dołącza kolejkę, a po czasie darmowego odwołania pobiera nowy zadatek przez bramkę płatności. «extend» widać przy potwierdzeniu: odwołanie rozszerza potwierdzenie tylko wtedy, gdy klient wybierze „Nie przyjdę”. Szare elipsy to nasze usprawnienia.

### 12. Diagram aktywności: rezerwacja (40 s)

**Na slajdzie:** uproszczony przebieg diagramu 3.2a narysowany na arkuszu: 5 decyzji, 3 końce bez powodzenia, szare kroki z usprawnienia (zapis na listę, prośba „Będę”).

**Mówimy:** Zadanie zalecało diagram rezerwacji. Klient wybiera salon, usługę i termin, widzi zasady odwołania i płaci zadatek. Ważne są decyzje: zanim powstanie wizyta, system jeszcze raz sprawdza, czy nikt nie zajął terminu w międzyczasie. Gdy nie ma wolnych terminów, klient zapisuje się na listę oczekujących, a po rezerwacji system planuje prośbę „Będę”. Trzy przebiegi kończą się bez wizyty: rezygnacja, zajęty termin i nieudana płatność.

### 13. Diagram aktywności: Szybka Zamiana (50 s)

**Na slajdzie:** wycinek diagramu 3.2b z pętlą kolejki w chmurce i czterema numerami: 1 Kasia dostaje ofertę, 2 brak odpowiedzi i powrót do „czy ktoś czeka?”, 3 Marek przyjmuje, 4 termin wraca do puli.

**Mówimy:** Nasze usprawnienie działa przy odwołaniu, więc dodaliśmy drugi diagram. Wracamy do Kamila. Jeden: system blokuje termin dla Kasi i daje jej 15 minut. Dwa: Kasia nie odpowiada, więc system wraca do pytania, czy ktoś jeszcze czeka. Trzy: Marek przyjmuje i płaci, powstaje jego wizyta, a Kamil dostaje kupon. Cztery: gdy kolejka się skończy, termin wraca do puli wolnych. Jeśli ktoś zarezerwuje go zwyczajnie przed startem wizyty, Kamil też dostaje kupon.

### 14. Model klas: podstawa i usprawnienia (40 s)

**Na slajdzie:** przegląd 6 pakietów (`img/cd0_pakiety.png`), chmurka na dolnym rzędzie: Szybka Zamiana, Prowizja i abonament, Potwierdzona obecność. Obok zdanie o interfejsie `ObserwatorWizyty`.

**Mówimy:** Model ma 38 klas i interfejsów oraz 13 typów wyliczeniowych w sześciu pakietach. Górne trzy pakiety to podstawa, którą ma każdy serwis rezerwacji: konta, salon, rezerwacje i płatności. Dolny rząd to nasze usprawnienia. Strzałki idą tylko w górę: usprawnienia korzystają z podstawy, ale podstawa nie wie o usprawnieniach. Żeby to było prawdą, wizyta nie wywołuje kolejki, prowizji ani licznika wprost. Po każdej zmianie powiadamia obiekty, które realizują interfejs `ObserwatorWizyty`, czyli wzorzec Observer. Dzięki temu usprawnienia można rozwijać i testować osobno.

### 15. Pakiet Szybka Zamiana (40 s)

**Na slajdzie:** wycinek diagramu klas 4 z chmurką na `OfertaTerminu` i tabela: metoda → wymaganie i przypadek użycia.

**Mówimy:** Wchodzimy w jeden pakiet. Każda metoda ma źródło w wymaganiach: `zaproponujKolejnej()` realizuje WF-04 i UC-14, `czasNaDecyzje()` regułę 15 albo 5 minut, a `przyjmij()` WF-05 i UC-07. `przejmij()` pilnuje reguły RB-10, czyli że ofertę może przyjąć tylko jedna osoba. `zarejestrujWizyte()` dolicza każdą nową wizytę w zwolnionym czasie, także zwykłą rezerwację, a `Kupon.zZadatku()` tworzy kupon, gdy razem zajmą co najmniej połowę terminu. `OfertaTerminu` jest klasą asocjacyjną: łączy wpis na liście ze zwolnionym terminem i pamięta, do kiedy oferta jest ważna.

### Z7 (zapas). Architektura i decyzje (40 s)

**Na slajdzie:** C4 poziom 2 (kontenery), wyróżniony Worker z kolejką zadań, lista ADR-001 do ADR-006.

**Mówimy:** Diagram klas to najniższy poziom modelu C4. Na poziomie kontenerów widać, gdzie on działa: aplikacja mobilna i webowa, API z regułami biznesowymi, baza danych oraz Worker z kolejką zadań. Worker wygasza oferty po 15 albo 5 minutach i wysyła prośby „Będę”, dzięki czemu spełniamy NF-02 i NF-04. Ważne decyzje zapisaliśmy jako ADR, np. kwoty trzymamy w groszach, a cenę kopiujemy do wizyty w chwili rezerwacji.

### 16. Harmonogram i ryzyka (50 s) — do uzupełnienia po rozdziale 5

**Na slajdzie:** wynik COCOMO II jedną linią (osobotygodnie, czas, zespół), uproszczony wykres Gantta z etapami i 3 ryzyka z poziomem i sposobem redukcji.

**Proponowane ryzyka do pokazania** (z listy w rozdziale 1.4): dwie osoby przyjmują ofertę w tej samej sekundzie; salony nie chcą kuponów; omijanie prowizji przez oznaczanie nieobecności.

**Mówimy:** *(dopisać po rozdziale 5: wynik szacowania, skąd parametry, które ryzyko jest najwyższe i co z nim robimy)*

### 17. Wzorce i testy (50 s) — do uzupełnienia po rozdziale 6

**Na slajdzie:** z lewej trzy wzorce i ich miejsce w systemie: Observer (zdarzenie wizyty uruchamia kolejkę, prowizję i licznik, ADR-006), State (oferta i wizyta), Strategy (zasady odwołania, czas oferty, prowizja). Z prawej piramida testów z udziałami procentowymi i jeden test błędu: „dwie osoby przyjmują ten sam termin → druga dostaje błąd”.

**Mówimy:** *(dopisać po rozdziale 6: jak wyglądałby system bez wzorca, narzędzia, kryterium akceptacji)*

### 18. Jedno usprawnienie przez cały projekt (40 s)

**Na slajdzie:** jedna pozioma ścieżka, od lewej do prawej:
problem „traci zadatek” → WF-05 Przyjęcie oferty → UC-07 → diagram 3.2b → `OfertaTerminu.przyjmij()` → ryzyko „dwa kliknięcia naraz” → wzorzec State → test „dwie osoby przyjmują termin”.

**Mówimy:** Zadanie wymagało, żeby usprawnienie było widoczne w każdym rozdziale. Tak wygląda to dla jednej funkcji, przyjęcia oferty terminu. Ta sama ścieżka istnieje dla prowizji i potwierdzonej obecności, a w dokumencie każdy rozdział kończy się tabelą, gdzie usprawnienia się pojawiają.

### 19. Czego nie robimy i podsumowanie (30 s)

**Na slajdzie:** z lewej „Pominęliśmy”: szczegóły płatności, faktury, marketing, integracje, wiele krajów. Z prawej „Nie obiecujemy”: nie usuwamy nieobecności, tylko je ograniczamy. Na dole slogan.

**Mówimy:** Żeby projekt był wykonalny, pominęliśmy wszystko, co nie dotyka rezerwacji i naszych usprawnień, np. płatności robi zewnętrzna bramka. Wiemy też, czego nie rozwiązujemy: klient może kliknąć „Będę” i nie przyjść. Ograniczamy to, ale nie usuwamy. Zwolnione: żaden termin nie przepada. Dziękujemy, chętnie odpowiemy na pytania.

## Slajdy zapasowe na pytania

Nie pokazujemy ich w głównym przebiegu. Skrót odpowiedzi na typowe pytania jest w [Krótko o projekcie](../00_krotko_o_projekcie.md), sekcja „Pytania i przypadki brzegowe”.

| Nr | Slajd | Na jakie pytanie |
|---|---|---|
| Z1 | Zaliczka za projekt: tabela 200 zł + 100 zł przy tatuażu | „A co z tatuażystami?” |
| Z2 | Czas na decyzję: 15 min / 5 min / wszyscy naraz, cisza nocna 22–7 | „A jak ktoś odwoła godzinę przed?” |
| Z3 | Koszt salonu: 319 zł zamiast 740–890 zł miesięcznie | „Z czego żyje aplikacja?” |
| Z4 | Pełna tabela NF-01 do NF-14 | „Jakie macie wymagania niefunkcjonalne?” |
| Z5 | Diagram aktywności 3.2b w całości | „Pokażcie cały diagram odwołania” |
| Z6 | Przypadki użycia: mapa 6 obszarów i tabela aktorów | „Jacy są aktorzy?”, „Ile macie przypadków użycia?” |
| Z7 | Architektura: C4 kontenery, Worker, ADR-001 do ADR-006 | „Gdzie to działa?”, „Jakie decyzje podjęliście?” |

Pozostałe diagramy (przypadki użycia 1–6, klasy 1–6, C4 poziom 1) są w dokumencie, w katalogu `docs/diagramy/`.

## Ściąga na trudne pytania

Pytania, które wskazał zewnętrzny przegląd spójności (04.12.2026). Odpowiedzi opisują stan po poprawkach.

| Pytanie | Odpowiedź | Gdzie w dokumencie |
|---|---|---|
| „Po co salon ma wydawać kupon, skoro w Booksy zarobiłby na tym terminie dwa razy?” | Na jednej wizycie salon rezygnuje z podwójnego zarobku, ale zadatek i tak zostaje u niego jako kupon na kolejną wizytę. Zakładamy, i mówimy wprost, że to hipoteza, że klient z kuponem wraca, a salon zyskuje więcej na niższej prowizji (najwyżej 30 zł) i mniejszej liczbie sporów. | rozdz. 1.5, Z3, `00_krotko` |
| „Pakiet Rezerwacje nie zależy od usprawnień, a `Wizyta` nalicza prowizję i przyjmuje skan. To nie jest cykl?” | Był i go usunęliśmy. `Wizyta` powiadamia obserwatorów przez interfejs `ObserwatorWizyty` z pakietu 3. Lista, abonament i licznik go realizują, a skan, sprzeciw i ocena wskazują wizytę asocjacją skierowaną. Pakiety 1–3 nie znają żadnej klasy z 4–6. | rozdz. 4, ADR-006 |
| „Jak podważyć prowizję za stałego klienta, który był w salonie przed aplikacją?” | Właściciel dołącza dowód spoza systemu, np. zrzut starego kalendarza. Wskazanie wizyty w systemie jest opcjonalne (`0..1`), bo taka wizyta i tak zablokowałaby prowizję (RB-22). Klient z zaimportowanej bazy liczy się jako znany tylko dla wizyt po dacie importu. | WF-16, RB-22, RB-24 |
| „Co, jeśli klient spóźni się 45 minut, zeskanuje kod i cofnie nieobecność?” | Nie może. Skan działa od 30 minut przed do 15 minut po planowanym początku (RB-27). Wizytę, której salon nie oznaczył, system zamyka po 24 h (RB-33). | RB-27, RB-33, WF-25 |
| „Terminy widać na 14 dni, a tatuaż rezerwuje się na miesiące. Jak to się spina?” | 14 dni to domyślny widok, który testujemy w NF-01. Horyzont rezerwacji ustawia salon, a dalsze terminy klient przewija. | WF-01, NF-01 |
| „Ktoś odwołał, nikt z kolejki nie wziął terminu, ale potem zarezerwował go ktoś z wyszukiwarki. Kamil dostaje kupon?” | Tak. Lista oczekujących słucha też zdarzenia nowej wizyty i dolicza ją do zwolnionego terminu. Kupon powstaje, gdy nowe wizyty zajmą łącznie co najmniej połowę czasu. | WF-01 6a, WF-07, RB-08, diagram 3.2b |
| „Czy przełożenie nie jest furtką, żeby nie płacić zadatku?” | Nie. Przełożenie po czasie darmowego odwołania pobiera nowy zadatek, a wizytę można przełożyć najwyżej 2 razy. | WF-15, RB-20 |
| „Jak utrzymacie system z abonamentu 119 zł i prowizji do 30 zł przy SMS-ach i ręcznej weryfikacji salonów?” | Stawki to założenia projektowe, nie model kosztów. Koszt powiadomień i pracy administratora policzymy w rozdziale 5. Mówimy to wprost, zamiast podawać wymyślone liczby. | rozdz. 1, rozdz. 5 |

## Podział mówienia

Prezentują 2 osoby. Osoba 1: slajdy 1–10 (problem, wspólna myśl, usprawnienia i wymagania, ok. 6,5 min). Osoba 2: slajdy 11–19 (UML, klasy, plan, testy, spójność, ok. 5,5 min). Zmiana mówiącego wypada przed przypadkami użycia. Każdy zna swoje slajdy zapasowe.

## Co trzeba przygotować

- Wycinek diagramu 3.2b z zaznaczoną pętlą i wycinek diagramu klas z zaznaczonymi klasami. Najprościej wygenerować wersje „na slajd” tymi samymi generatorami (`adgen.py`, `cdgen.py`) z większą czcionką.
- Oś czasu Kamila (slajd 2), porównanie prowizji (slajd 8) i ścieżkę spójności (slajd 18) jako proste grafiki w stylu diagramów.
- Slajdy 16 i 17 po oddaniu rozdziałów 5 i 6.
- Próba na czas: cały przebieg bez slajdów zapasowych w 12 minut.

## Wygląd: arkusze rysunku technicznego

Wybrany kierunek: każdy slajd to arkusz dokumentacji technicznej. Kontrakt kierunku jest w `.impeccable/surfaces/docs-prezentacja-index-html.md`.

### Stałe elementy arkusza

- **Arkusz:** biały papier z delikatną siatką milimetrową, czarna ramka, format 16:9.
- **Tabliczka rysunkowa** w prawym dolnym rogu: „Zwolnione”, numer arkusza (np. 6/19), rozdział dokumentu (np. „Rozdz. 1, 3”), kto mówi. Prowadzący widzi na każdym slajdzie, który rozdział jest pokazywany, bez dodatkowych napisów.
- **Czerwona chmurka zmiany** zaznacza to, co jest naszym usprawnieniem, a na diagramach miejsce, o którym mówimy. Czerwień nie występuje nigdzie indziej.
- **Linie wymiarowe** ze strzałkami zamiast ramek i dymków przy liczbach, np. `|← 15 min →|` przy czasie na decyzję.
- **Szare tło** oznacza usprawnienie, tak samo jak na diagramach UML z rozdziałów 3 i 4.
- **Pismo:** tytuły, etykiety i liczby pismem technicznym ISO 3098, tekst ciągły czytelnym krojem bezszeryfowym. Najmniejszy tekst na slajdzie ma 24 px przy 1920×1080, bo PDF idzie na rzutnik.

### Slajdy

| Nr | Jak wygląda |
|---|---|
| 1 | Szkic z wyboru: ZWOLNIONE, linia wymiarowa „1 termin = 1 wizyta”, slogan w chmurce, tabliczka. |
| 2 | Oś czasu Kamila jako linia wymiarowa czw 20:00 → czw 21:00, na końcu „−30 zł” w chmurce. |
| 3 | Trzy „detale” Booksy jako rzuty z numerami pozycji ①②③ i krótkim opisem. Oceny 4,4 / 2,9 jako dwie wartości wymiarowe. |
| 4 | Arkusz podzielony osią na „Klient” i „Salon”, przy każdym problemie liczba opinii w dużym piśmie technicznym. |
| 5 | Tabela trzech sporów: „dziś decyduje jedna strona” i szara kolumna „u nas decyduje zapis w systemie”, teza w chmurce. |
| 6 | Trzy pozycje w wykazie części (jak lista części na rysunku złożeniowym): nr, nazwa, jedno zdanie. |
| 7 | Schemat 4 kroków Szybkiej Zamiany jako przebieg z linią wymiarową czasu, imiona Kasi i Marka przy krokach, kupon 30 zł w chmurce. |
| 8 | Dwa słupki „Booksy 105–135 zł” i „Zwolnione 30 zł” z liniami wymiarowymi, pod nimi trzy warunki jako pola wyboru ☑. |
| 9 | Tabela 2×2 w stylu tabliczki, komórka „skan + nieobecny → wizyta odbyta” w chmurce. |
| 10 | Trzy duże liczby 31 / 33 / 14 jako wymiary, pod spodem NF-03, NF-02, NF-07. |
| 11 | Widok B: diagram 2 „Odwołanie i potwierdzanie”, UC-14 w chmurce. |
| 12 | Uproszczony przebieg diagramu 3.2a narysowany na arkuszu. |
| 13 | Widok C: wycinek diagramu 3.2b, pętla w chmurce, numery 1–4 dla Kasi, Marka i powrotu do puli. |
| 14 | Widok D: przegląd pakietów, dolny rząd (usprawnienia) w chmurce, obok zdanie o `ObserwatorWizyty`. |
| 15 | Widok E: wycinek diagramu klas 4 i tabela metoda → wymaganie. |
| 16 | Gantt narysowany jak harmonogram na arkuszu, ryzyka jako wykaz z poziomem. Szablon do uzupełnienia. |
| 17 | Piramida testów jako przekrój z wymiarami procentowymi, obok trzy wzorce. Szablon do uzupełnienia. |
| 18 | Ścieżka problem → WF → UC → diagram → klasa → ryzyko → wzorzec → test jako ciąg „widoków” połączonych linią odniesienia. |
| 19 | Dwie kolumny „Pominięte” i „Nie obiecujemy” jako uwagi na rysunku („Uwagi: 1. … 2. …”), slogan w chmurce. |
| Z6 | Widok A: mapa przypadków użycia i tabela aktorów. |
| Z7 | Widok F: C4 kontenery, Worker i lista ADR. |

Slajdy zapasowe mają tę samą ramkę z numerem „Z1”, „Z2” itd. w tabliczce.

### Jak powstanie

1. HTML/CSS: jeden plik `docs/prezentacja/index.html`, slajd 1920×1080 na stronę, czcionki dołączone lokalnie, bez internetu.
2. Wycinki diagramów (`img/`) przez `magick -crop` z PNG w `docs/diagramy/`: `ad2_petla` 2000x1450+730+1480, `cd4_oferta` 1500x1350+70+820 z zamalowanymi etykietami spoza wycinka, `uc2_odwolanie` 3260x1420+100+40, `cd0_pakiety` 3330x1520+230+60. Po zmianie diagramu wyciąć ponownie i sprawdzić chmurki (pozycje w % w `index.html`).
3. Eksport do `docs/prezentacja/Zwolnione.pdf` przez Chromium (Playwright), sprawdzenie każdej strony na zrzutach.
