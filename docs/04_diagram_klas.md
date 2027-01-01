# Rozdział 4. Diagram klas

> Stan na 01.01.2027. Rozdział opisuje strukturę aplikacji SlotIn: jakie dane system przechowuje, jak są ze sobą powiązane i która klasa wykonuje które działanie. Klasy wynikają z wymagań WF-01 do WF-31 (rozdział 2), a metody z przypadków użycia UC-01 do UC-30 (rozdział 3).

<!-- repo -->

## Spis treści

- [4.1. Diagram klas](#41-diagram-klas)
  - [Jak czytać diagramy](#jak-czytać-diagramy)
  - [Skąd wzięły się klasy](#skąd-wzięły-się-klasy)
  - [Przegląd pakietów](#przegląd-pakietów)
  - [Diagram 1. Konta i role](#diagram-1-konta-i-role)
  - [Diagram 2. Salon](#diagram-2-salon)
  - [Diagram 3. Rezerwacje i płatności](#diagram-3-rezerwacje-i-płatności)
  - [Diagram 4. Szybka Zamiana](#diagram-4-szybka-zamiana)
  - [Diagram 5. Prowizja i abonament](#diagram-5-prowizja-i-abonament)
  - [Diagram 6. Potwierdzona obecność](#diagram-6-potwierdzona-obecność)
  - [Typy wartościowe](#typy-wartościowe)
  - [Krotności i reguły biznesowe](#krotności-i-reguły-biznesowe)
  - [Decyzje projektowe](#decyzje-projektowe)
  - [Spójność z rozdziałami 2 i 3](#spójność-z-rozdziałami-2-i-3)
  - [Czego nie ma w modelu](#czego-nie-ma-w-modelu)
- [4.2. Od modelu do bazy danych](#42-od-modelu-do-bazy-danych)
- [4.3. Model C4: kontekst i kontenery](#43-model-c4-kontekst-i-kontenery)
- [4.4. Model w kodzie](#44-model-w-kodzie)
- [4.5. Jak sprawdziliśmy model](#45-jak-sprawdziliśmy-model)
- [Jak usprawnienia widać w tym rozdziale](#jak-usprawnienia-widać-w-tym-rozdziale)

<!-- /repo -->

## 4.1. Diagram klas

### Jak czytać diagramy

Model ma 41 klas i interfejsów oraz 13 typów wyliczeniowych, więc dzielimy go na sześć pakietów. Tutaj są mapa pakietów oraz Szybka Zamiana i prowizja, obie z najważniejszymi polami i metodami. Pod nazwą klasy stoi przykładowy obiekt. Pełne diagramy wszystkich sześciu pakietów są w dołączonym folderze `diagramy/rozdzial-4`.

| Linia | Znaczenie | Przykład |
|---|---|---|
| ciągła (asocjacja) | obiekty są ze sobą powiązane; grot oznacza, że tylko jedna strona zna drugą | klient i jego wizyty |
| pusty trójkąt (dziedziczenie) | klasa jest rodzajem innej klasy | zadatek jest rodzajem płatności |
| pełny romb (kompozycja) | część nie istnieje bez całości | wpis na liście oczekujących |
| pusty romb (agregacja) | całość tylko grupuje części | prowizje w miesięcznym rachunku |

Liczby na końcach linii mówią, ile obiektów może być po danej stronie: `1` to dokładnie jeden, `0..1` najwyżej jeden, `0..*` dowolnie wiele. Znak `+` oznacza metodę publiczną, `-` pole prywatne, `#` pole dostępne także w klasach pochodnych, a kursywa w nazwie klasę abstrakcyjną. Zielone tło mają klasy z usprawnień. Nazwy piszemy bez polskich znaków, bo w tej postaci trafią do kodu.

<!-- repo -->

Na pełnych diagramach każda klasa ma opis tylko raz. Gdzie indziej pojawia się jako puste pudełko z przerywaną ramką i dopiskiem, gdzie jest opisana.

| Element | Znaczenie |
|---|---|
| `+` / `-` / `#` | metoda lub pole publiczne / prywatne / chronione (dostępne w klasach pochodnych) |
| nazwa kursywą | klasa abstrakcyjna, nie tworzymy jej obiektów |
| «interface» | sam zestaw metod, implementację daje inna klasa |
| «enumeration» | zamknięty zbiór wartości, zwykle typ pola `status` |
| «datatype» | typ wartościowy bez własnej tożsamości, np. `Termin` |
| podkreślona metoda | metoda statyczna, wywoływana na klasie, a nie na obiekcie |
| linia ciągła | asocjacja: obiekty znają się nawzajem; trójkąt ▸ przy podpisie wskazuje kierunek czytania |
| linia ciągła z otwartym grotem | asocjacja skierowana: klasa przy początku linii zna klasę przy grocie, ale nie odwrotnie |
| pełny romb ◆ | kompozycja: część należy do jednej całości i nie istnieje bez niej |
| pusty romb ◇ | agregacja: całość tylko grupuje części, które żyją samodzielnie |
| pusty trójkąt | dziedziczenie: klasa pochodna jest rodzajem klasy bazowej |
| przerywana linia z trójkątem | realizacja interfejsu |
| przerywana strzałka | zależność, np. «use» albo «kopiuje przy rezerwacji» |
| zielone tło | klasa wynikająca z usprawnienia SlotIn |

<!-- /repo -->

### Skąd wzięły się klasy

Klasy wyprowadziliśmy z tekstu wymagań, tak jak na zajęciach 4:

| W wymaganiu | Staje się | Przykład |
|---|---|---|
| rzeczownik, o którym system coś pamięta | klasa | „klient zapisuje się na **listę oczekujących**” → `ListaOczekujacych`, `WpisNaLiscie` |
| czasownik | metoda w klasie, której dane się zmieniają | „klient **przyjmuje ofertę**” → `OfertaTerminu.przyjmij()` |
| zwrot „dopóki”, „po”, „tylko gdy” | wartość enuma albo warunek w metodzie | „po skanie nie można oznaczyć nieobecności” → `Wizyta.oznaczNieobecnosc()` sprawdza pole `obecnoscPotwierdzona` |
| liczba z reguły biznesowej | krotność albo pole | RB-09 „najwyżej 3 aktywne wpisy” → `Klient 1 — 0..* WpisNaLiscie {najwyżej 3 aktywne}` |

### Przegląd pakietów

![Przegląd pakietów](diagramy/cd_0_pakiety.png)

Pakiety 1–3 to podstawa, którą miałby każdy serwis rezerwacji. Pakiety 4 i 6 w całości wynikają z usprawnień, a pakiet 5 łączy zwykły abonament z prowizją z dowodem.

Strzałki biegną tylko od usprawnień do podstawy. Gdy Kamil odwołuje wizytę, `Wizyta` tylko ogłasza, że coś się zmieniło, a lista oczekujących sama na to reaguje. Dzięki temu Szybką Zamianę można rozwijać albo wyłączyć bez przerabiania rezerwacji. To wzorzec Observer, opisany w rozdziale 6.

### Szybka Zamiana

Historia Kamila z rozdziału 1 zapisana w klasach: Kamil (`Klient`) ma `Wizyta` na piątek 17:00 i wpłacił `Zadatek`. Gdy odwołuje za późno, powstaje `ZwolnionyTermin`. `ListaOczekujacych` ma wpisy Kasi i Marka, a każde z nich dostaje swoją `OfertaTerminu`, ważną 15 minut. Marek przyjmuje, więc powstaje nowa `Wizyta`. W piątek o 17:00 `zajeteMinuty()` liczy, jaka część terminu jest zajęta, i na tej podstawie aktywuje się `Kupon`.

| Relacja | Dlaczego taka |
|---|---|
| `ListaOczekujacych 1 ◆ 0..* WpisNaLiscie` | kompozycja: wpis nie ma sensu poza listą; kolejność zapisu decyduje o kolejności ofert (RB-11) |
| `WpisNaLiscie` i `ZwolnionyTermin` + `OfertaTerminu` | jeden termin proponujemy wielu osobom, a jedna osoba dostaje oferty wielu terminów; dane oferty, np. godzina wygaśnięcia, należą do tej pary (klasa asocjacyjna) |
| `ZwolnionyTermin 0..* → 1 Wizyta` (powstał z) | termin zwalnia zawsze jedna konkretna wizyta, np. Kamila |
| `ZwolnionyTermin 0..* → 0..* Wizyta` (zajęty przez) | termin może zostać pusty, zająć go może jedna osoba albo kilka: Marek od 17:00 do 17:30 i Ola od 17:30 do 18:00 (RB-08) |
| `Kupon 0..1 → 1 Zadatek` | kupon powstaje zawsze z jednego zadatku, ale nie każdy zadatek kończy się kuponem |
| `Zadatek` → `Platnosc` | dziedziczenie: zadatek ma kwotę i status jak każda płatność, a dodatkowo własną zasadę rozliczenia |

![Diagram klas: Szybka Zamiana, najważniejsze pola i metody](diagramy/cd_4_skrot.png)

### Prowizja z dowodem

![Diagram klas: prowizja z dowodem, najważniejsze pola i metody](diagramy/cd_5_skrot.png)

Ania wyszukała „koloryzacja Kraków” i zarezerwowała farbowanie za 300 zł. Po wizycie `naliczJesliNalezy()` sprawdza warunki z RB-22 i tworzy `Prowizja` na 30 zł razem z `DowodProwizji`. Gdy warunki nie są spełnione, np. Ania przyszła z Instagrama salonu, prowizja w ogóle nie powstaje. Jeśli Ania była już klientką salonu, właściciel składa `ZgloszeniePodwazenia`.

| Relacja | Dlaczego taka |
|---|---|
| `Prowizja 1 ◆ 1 DowodProwizji` | kompozycja: bez dowodu nie ma prowizji, a dowód bez prowizji nie jest potrzebny (RB-23) |
| `Prowizja 1 ◆ 0..1 ZgloszeniePodwazenia` | prowizję można podważyć najwyżej raz (RB-24) |
| `OplataMiesieczna 0..1 ◇ 0..* Prowizja` | agregacja: rachunek tylko zbiera prowizje z miesiąca; prowizja istnieje już przed jego wystawieniem i zostaje w historii |
| `Prowizja 0..1 → 1 Wizyta` | prowizję płaci się tylko za pierwszą wizytę nowego klienta (RB-22) |
| `OplataMiesieczna` → `Platnosc` | dziedziczenie: rachunek jest kolejnym rodzajem płatności |

### Pozostałe pakiety

| Pakiet | Najważniejsze klasy | Co warto wiedzieć |
|---|---|---|
| 1. Konta i role | `Uzytkownik`, `Rola`, `Klient`, `Pracownik`, `Wlasciciel`, `Administrator` | jedno konto może mieć kilka ról, więc właścicielka może też sama strzyc |
| 2. Salon | `Salon`, `Usluga`, `Grafik`, `ZasadyOdwolan` | pracownik grupuje usługi, które wykonuje (agregacja); gdy odejdzie, usługa zostaje w cenniku, a wolnych terminów nie ma, dopóki ktoś inny jej nie przejmie |
| 3. Rezerwacje i płatności | `Wizyta`, `Platnosc`, `Zadatek`, `BramkaPlatnosci` | wizyta przechowuje kopię ceny i zasad z chwili rezerwacji, więc zmiana cennika jej nie dotyczy |
| 6. Potwierdzona obecność | `PotwierdzenieObecnosci`, `Sprzeciw`, `LicznikNieobecnosci`, `Ocena` | skan kodu QR cofa oznaczenie „nieobecny”, a ocenić można tylko odbytą wizytę |

### Decyzje projektowe

- **Kopia zamiast odwołania.** Wizyta kopiuje cenę i zasady odwołania z chwili rezerwacji. Gdy salon podniesie ceny, Kamil zapłaci tyle, na ile się umówił (RB-04, RB-05).
- **Role zamiast osobnych kont.** Klient może po roku otworzyć salon na tym samym koncie, dlatego konto składa się z ról.
- **Usługi należą do salonu.** Nie ma wspólnego katalogu, bo „koloryzacja” w każdym salonie znaczy co innego.
- **Zdarzenia zamiast wywołań.** Lista oczekujących reaguje na zmiany wizyty, więc kupon działa także wtedy, gdy termin zajmie zwykła rezerwacja.

### Zgodność z przypadkami użycia

Każdy przypadek użycia z rozdziału 3 ma w modelu metodę, która go wykonuje.

| Obszar | Przypadek użycia i metoda |
|---|---|
| 1. Rezerwacja | UC-02 `Salon.czyWidoczny()` i `Salon.wolneTerminy()`, UC-03 `Klient.zarezerwuj()`, UC-06 `ListaOczekujacych.zapisz()`, UC-07 `OfertaTerminu.przyjmij()`, UC-09 `Kupon.wykorzystaj()` |
| 2. Odwołanie i potwierdzanie | UC-04 `Wizyta.odwolajPrzezKlienta()`, UC-05 `Wizyta.przeloz()`, UC-08 `Wizyta.potwierdz()`, UC-14 `ZwolnionyTermin.zaproponujKolejnej()` |
| 3. Konto, obecność i ocena | UC-01 `Uzytkownik.dodajRole()`, UC-10 `PotwierdzenieObecnosci.zeskanuj()`, UC-11 `Sprzeciw.zglos()`, UC-12 `Ocena.wystaw()`, UC-13 `Klient.mojeWizyty()` i `Pracownik.mojeWizyty()` |
| 4. Praca salonu | UC-16 `Grafik.ustawGodziny()`, UC-17 `Wizyta.odwolajPrzezSalon()`, UC-18 `Wizyta.oznaczOdbyta()` |
| 5. Uruchomienie salonu | UC-19 `Wlasciciel.zarejestrujSalon()`, UC-20 `Salon.dodajUsluge()`, UC-21 `ZasadyOdwolan.zmien()`, UC-22 `Wlasciciel.zalozKontoPracownika()`, UC-23 `Wlasciciel.zaimportujKlientow()`, UC-24 `KodQRSalonu.plikDoDruku()` |
| 6. Rozliczenia i administracja | UC-25 `Abonament.wlacz()`, UC-26 `Prowizja.podwaz()`, UC-27 `Salon.zatwierdz()`, UC-28 `ZgloszeniePodwazenia.uznaj()`, UC-29 `Administrator.nadajRole()`, UC-30 `KonfiguracjaSystemu.zmien()` |
| Wspólny | UC-15 `Powiadomienie.wyslij()` |

<!-- repo -->

### Zależności pakietów

Pakiety odpowiadają sześciu diagramom. Pakiety 1–3 to podstawa systemu, którą miałby każdy serwis rezerwacji. Pakiety 4 i 6 w całości wynikają z usprawnień, a pakiet 5 łączy zwykły abonament z prowizją z dowodem. Strzałki pokazują, kto z kogo korzysta: pakiety z dołu zależą od rezerwacji i salonu, ale pakiety 1–3 nie znają żadnej klasy z pakietów 4–6. Same pakiety 1–3 korzystają z siebie nawzajem (np. `Klient.zarezerwuj()` zwraca `Wizyta`), więc traktujemy je jako jeden rdzeń, a strzałki między nimi pokazują tylko główny kierunek. Dzięki temu Szybką Zamianę, prowizję i potwierdzoną obecność można rozwijać bez zmian w podstawie.

Żeby to było prawdą, `Wizyta` nie wywołuje usprawnień wprost. Po każdej zmianie stanu powiadamia obiekty, które realizują interfejs `ObserwatorWizyty` z pakietu 3 (wzorzec Observer, [ADR-006](adr/006-zdarzenia-wizyty.md)). Klasy usprawnień wskazują na podstawę asocjacjami skierowanymi, a podstawa przechowuje tylko wynik, którego potrzebuje do własnych reguł, np. `Wizyta.obecnoscPotwierdzona`.

| Pakiet | Korzysta z | Bo |
|---|---|---|
| 2. Salon | 1 | `Wlasciciel` prowadzi salon, `Pracownik` w nim pracuje |
| 3. Rezerwacje | 1, 2 | `Klient` rezerwuje, `Pracownik` wykonuje, `Usluga` i `ZasadyOdwolan` dają cenę i zasady |
| 4. Szybka Zamiana | 1, 2, 3 | wpis i kupon wskazują `Klient` i `Salon`; lista realizuje `ObserwatorWizyty`, a zwolniony termin wskazuje `Wizyta`; kupon powstaje z `Zadatek` |
| 5. Prowizja i abonament | 1, 2, 3 | abonament wskazuje `Salon` i realizuje `ObserwatorWizyty`, prowizja wskazuje `Wizyta`, podważenie składa `Wlasciciel`, `Platnosc` jest klasą bazową opłaty |
| 6. Potwierdzona obecność | 1, 2, 3 | licznik wskazuje `Klient` i realizuje `ObserwatorWizyty`, skan sprawdza `KodQRSalonu`, skan, sprzeciw i ocena wskazują `Wizyta` |

### Diagram 1. Konta i role

![Diagram klas: konta i role](diagramy/cd_1_konta.png)

`Uzytkownik` to konto: imię i numer telefonu (WF-30). Konto pełni co najmniej jedną rolę. Role to `Klient`, `Pracownik`, `Wlasciciel` i `Administrator`, wszystkie dziedziczą po abstrakcyjnej klasie `Rola`. Dzięki temu właścicielka salonu może jednocześnie pracować w grafiku, a klient może po roku otworzyć salon na tym samym koncie (ADR-002). Klasy ról mają metody, które dana osoba wywołuje: klient rezerwuje, a właściciel rejestruje salon, zakłada konta pracowników i importuje bazę klientów. Zapis na listę, kupony i podważenie prowizji są w klasach usprawnień, bo pakiet kont ich nie zna. Klient ma pole `zadatekObowiazkowyDo`, które ustawia licznik nieobecności (RB-30). `minimalnyZadatek()` zwraca z niego 20% ceny wizyty albo zero. `Powiadomienie` zapisuje, co i jakim kanałem system wysłał, a samą wysyłkę wykonuje zewnętrzny `DostawcaPowiadomien` (UC-15).

| Relacja | Rodzaj | Uzasadnienie |
|---|---|---|
| `Uzytkownik 1 ◆ 1..* Rola` | kompozycja | rola nie istnieje bez konta; usunięcie konta (NF-10) usuwa role |
| `Klient`, `Pracownik`, `Wlasciciel`, `Administrator` → `Rola` | dziedziczenie | każda z nich jest rodzajem roli i dzieli pola `aktywnaOd`, `aktywna` |
| `Pracownik 0..* — 1 Salon` | asocjacja | rola pracownika dotyczy jednego salonu; osoba w dwóch salonach ma dwie role |
| `Wlasciciel 1 — 1..* Salon` | asocjacja | właściciel może prowadzić kilka salonów, salon ma jednego właściciela (RB-25) |
| `Uzytkownik 1 — 0..* Powiadomienie` | asocjacja | historia wysłanych powiadomień danej osoby |
| `Powiadomienie ⇢ DostawcaPowiadomien` | zależność «use» | wysyłka przez interfejs, bez wiązania się z konkretnym operatorem SMS |

### Diagram 2. Salon

![Diagram klas: salon](diagramy/cd_2_salon.png)

`Salon` ma dane zgłoszenia (RB-25) i status sprawdzenia przez administratora (WF-20). Jest widoczny w wyszukiwarce tylko po zatwierdzeniu (`czyWidoczny()`, RB-26). W wersji 2 dochodzi drugi warunek: data `oplaconyDo` nie może minąć (WF-13). W pilotażu to pole jest puste i niczego nie blokuje. Datę ustawia abonament, więc salon nie zna klasy `Abonament`. `Salon.wolneTerminy()` wylicza wolne terminy z grafików pracowników, czasu trwania usług i istniejących wizyt (WF-01, krok 3). Salon składa się z usług, zasad odwołań, kodu QR i bazy zaimportowanych klientów. `czyKlientZnany()` sprawdza, czy numer zaimportowano przed rezerwacją (RB-22). Usługa ma flagę `wymagaPrzygotowania`: tylko przy niej salon może ustawić opłatę za przygotowanie (RB-19), a kolejka bierze tylko gotowe wpisy (RB-11). `Grafik` pracownika składa się z przedziałów pracy i nieobecności (WF-10).

| Relacja | Rodzaj | Uzasadnienie |
|---|---|---|
| `Salon 1 ◆ 0..* Usluga` | kompozycja | usługa jest częścią oferty jednego salonu (ADR-003) |
| `Salon 1 ◆ 1 ZasadyOdwolan` | kompozycja | każdy salon ma dokładnie jeden zestaw zasad (WF-17) |
| `Salon 1 ◆ 1 KodQRSalonu` | kompozycja | jeden kod na salon, drukowany i wywieszany (WF-28) |
| `Salon 1 ◆ 0..* ImportowanyKlient` | kompozycja | numery z bazy salonu (WF-19) nie mają sensu poza tym salonem |
| `Salon 1 — 0..* Pracownik` | asocjacja | pracownik jest rolą konta, więc żyje w koncie, a salon go tylko zna |
| `Pracownik 0..* ◇ 0..* Usluga` | agregacja | pracownik grupuje usługi, które wykonuje (zaraz po założeniu konta nie ma żadnej, przypisuje je `przypiszUsluge()`); usługa zostaje, gdy pracownik odejdzie, i może należeć do wielu pracowników |
| `Pracownik 1 ◆ 1 Grafik` | kompozycja | grafik należy do jednego pracownika i znika razem z jego rolą |
| `Grafik 1 ◆ 0..* PrzedzialPracy` | kompozycja | przedziały nie istnieją bez grafiku |

### Diagram 3. Rezerwacje i płatności

![Diagram klas: rezerwacje i płatności](diagramy/cd_3_rezerwacja.png)

`Wizyta` to centralna klasa systemu. Przechowuje kopię ceny i zasad odwołania z chwili rezerwacji (RB-04, RB-05, ADR-001), więc późniejsza zmiana cennika jej nie dotyczy. Metody wizyty odpowiadają działaniom z rozdziału 3: potwierdzenie „Będę” (UC-08), odwołanie przez klienta (UC-04) i przez salon (UC-17), przełożenie (UC-05) i oznaczenie przebiegu (UC-18). `skutekOdwolania()` niczego nie zmienia, tylko zwraca to, co klient zobaczy przed potwierdzeniem (WF-02, krok 3; WF-15, krok 2). Dopiero `odwolajPrzezKlienta()` i `przeloz()` zmieniają wizytę. Gdy trzeba wpłacić zadatek, wizyta powstaje ze statusem `OCZEKUJE_NA_PLATNOSC` i polem `blokadaDo` na 5 minut (RB-34). Zajmuje wtedy termin w kalendarzu, ale zdarzenie `UTWORZONA` wysyła dopiero po udanej płatności. Nieopłacona wizyta dostaje status `WYGASLA_BLOKADA` i przestaje zajmować termin. `przeloz()` pilnuje też limitu 2 przełożeń (`liczbaPrzelozen`, RB-20). `kolidujeZ()` pilnuje RB-01. `zamknijJesliNieoznaczona()` wywołuje worker 24 h po planowanym końcu wizyty (RB-33).

Skan, sprzeciw i ocena nie są metodami wizyty, tylko klas z diagramu 6. Wizyta dostaje od skanu jedną informację: `potwierdzObecnosc()` ustawia `obecnoscPotwierdzona` i cofa oznaczoną nieobecność (RB-28). Po każdej zmianie stanu wizyta wywołuje prywatną metodę `powiadom()`, a ta `poZmianie()` u wszystkich obserwatorów z rodzajem zdarzenia (`ZdarzenieWizyty`). Kto słucha, widać na diagramach 4–6.

Płatności mają wspólną klasę abstrakcyjną `Platnosc` z kwotą, statusem i identyfikatorem transakcji w bramce. Nie przechowujemy numerów kart ani kodów BLIK (NF-08). Pobranie i zwrot idą przez interfejs `BramkaPlatnosci`. `AdapterBramki` go realizuje, a wybór konkretnego operatora nie zmienia reszty modelu (ADR-005).

| Relacja | Rodzaj | Uzasadnienie |
|---|---|---|
| `Klient 1 — 0..* Wizyta` | asocjacja | klient ma wiele wizyt, wizyta ma jednego klienta |
| `Pracownik 1 — 0..* Wizyta` | asocjacja | wizytę wykonuje jedna osoba; RB-01 i RB-10 sprawdzamy w obrębie pracownika |
| `Wizyta 0..* — 1 Usluga` | asocjacja | wizyta dotyczy jednej usługi, z której bierze czas trwania (RB-03) |
| `Wizyta ⇢ ZasadyOdwolan` | zależność «kopiuje przy rezerwacji» | wizyta nie trzyma odwołania do zasad, tylko ich kopię |
| `Wizyta 0..1 — 0..* Platnosc` | asocjacja | zadatek i opłata za przygotowanie dotyczą wizyty, a `OplataMiesieczna` z diagramu 5 żadnej, stąd 0..1; płatności zostają po wizycie dla rozliczeń (NF-06), więc to nie kompozycja |
| `Zadatek`, `OplataZaPrzygotowanie` → `Platnosc` | dziedziczenie | obie są rodzajem płatności, różnią się tylko zasadą rozliczenia (RB-08, RB-19) |
| `AdapterBramki ⇢ BramkaPlatnosci` | realizacja | adapter daje implementację metod `pobierz()` i `zwroc()` |
| `Wizyta 0..* → 0..* ObserwatorWizyty` | asocjacja skierowana | jeden obserwator, np. lista salonu, słucha wielu wizyt; wizyta zna tylko interfejs, a nie klasy usprawnień ([ADR-006](adr/006-zdarzenia-wizyty.md)) |

### Diagram 4. Szybka Zamiana

![Diagram klas: Szybka Zamiana](diagramy/cd_4_szybka_zamiana.png)

Cały diagram wynika z usprawnienia. Każdy salon ma jedną `ListaOczekujacych`, a na niej wpisy klientów z oknem czasowym, usługą i opcjonalnie pracownikiem (WF-03). Przy usłudze wymagającej przygotowania wpis dostaje oferty dopiero po `oznaczGotowy()` (RB-11). Lista realizuje `ObserwatorWizyty`: gdy dostanie zdarzenie `ODWOLANA_PRZEZ_KLIENTA`, `PRZELOZONA` albo `BRAK_POTWIERDZENIA`, tworzy `ZwolnionyTermin`. Termin wysyła oferty kolejnym pasującym wpisom (WF-04, RB-11) i liczy czas na decyzję (RB-06). Sposób wysyłki wybiera `StrategiaOferty`: `JednaOsobaPoKolei` powyżej 2 h do wizyty albo `WszyscyNaraz` poniżej (wzorzec Strategy, rozdział 6). Każda wysłana oferta to obiekt klasy asocjacyjnej `OfertaTerminu`. Klasa ta należy do pary „wpis i termin” i ma własne dane: kiedy wysłano ofertę, kiedy wygasa i czy jest wyłączna. Przyjęcie oferty tworzy nową wizytę (WF-05). Gdy klient mimo wszystko kliknie „Będę”, `wycofaj()` zamyka trwającą ofertę (WF-06, 2f). Gdy lista dostanie zdarzenie `UTWORZONA` albo `PRZELOZONA`, sprawdza, czy nowa wizyta pokrywa aktywny zwolniony termin, także oddany do puli, i dolicza ją przez `zarejestrujWizyte()`. Dzięki temu kupon działa też po zwykłej rezerwacji (WF-01, 6a). `Kupon.zZadatku()` tworzy wtedy kupon oczekujący. W chwili rozpoczęcia terminu worker wywołuje `rozliczNaStart()`: `zajeteMinuty()` liczy minuty zajęte przez wizyty innych osób, a `Kupon.aktywuj()` ustala wartość jako taką samą część zadatku (RB-08). Przy zerze minut kupon jest anulowany. Kupon jest ważny 3 miesiące od aktywacji, tylko w tym salonie (RB-12), i nie da się go przekazać (RB-13). Pole `pozostalo` trzyma kwotę, która została po częściowym użyciu.

| Relacja | Rodzaj | Uzasadnienie |
|---|---|---|
| `ListaOczekujacych 1 → 1 Salon` | asocjacja skierowana | lista należy do jednego salonu; salon jej nie zna, a bazę usuwa ją kaskadowo razem z salonem |
| `ListaOczekujacych ⇢ ObserwatorWizyty` | realizacja | lista reaguje na zdarzenia wizyty: zwalnia termin i dolicza nowe wizyty |
| `ListaOczekujacych 1 ◆ 0..* WpisNaLiscie` | kompozycja | wpis nie istnieje poza listą; kolejność zapisu decyduje o ofertach (RB-11) |
| `WpisNaLiscie 0..* → 1 Klient {najwyżej 3 aktywne}` | asocjacja skierowana z ograniczeniem | RB-09; nieaktywne wpisy zostają w historii i liczą się do karencji 7 dni (RB-17) |
| `WpisNaLiscie 0..* — 0..* ZwolnionyTermin` + `OfertaTerminu` | klasa asocjacyjna | wpis dostaje oferty wielu terminów, termin trafia do wielu wpisów po kolei albo naraz poniżej 2 h (WF-04, 3a) |
| `ZwolnionyTermin 0..* → 1 Wizyta` (powstał z) | asocjacja skierowana | termin powstaje z odwołanej, przełożonej albo niepotwierdzonej wizyty; wizytę można przełożyć 2 razy, więc może zwolnić kilka terminów |
| `ZwolnionyTermin 0..* → 0..* Wizyta` (zajęty przez) | asocjacja skierowana | RB-08: termin mogą zająć dwie krótsze wizyty, a jedna wizyta może zająć dwa zwolnione terminy, np. gdy Marek przejmie termin Kamila, odwoła go i weźmie go Ola |
| `ZwolnionyTermin ⇢ StrategiaOferty` | zależność «use» | termin wybiera zasadę wysyłki przy każdej ofercie, bo czas do wizyty maleje |
| `JednaOsobaPoKolei`, `WszyscyNaraz` ⇢ `StrategiaOferty` | realizacja | dwie zasady z RB-06 |
| `Kupon 0..* → 1 Klient` | asocjacja skierowana | kupon ma jednego właściciela i nie ma metody przekazania (RB-13) |
| `Kupon 0..* → 1 Salon` | asocjacja skierowana | RB-12: kupon działa tylko w salonie, którego dotyczy |
| `Kupon 0..1 → 1 Zadatek` | asocjacja skierowana | kupon powstaje z jednego zadatku (WF-07); zadatek nie wie o kuponie |

### Diagram 5. Prowizja i abonament

![Diagram klas: prowizja i abonament](diagramy/cd_5_prowizja.png)

Salon płaci miesięczny `Abonament` (RB-15). Co miesiąc `Abonament.naliczMiesiac()` tworzy `OplataMiesieczna` z kwotą abonamentu i sumą prowizji z poprzedniego okresu (WF-13), a po opłacie ustawia salonowi `oplaconyDo`. Abonament realizuje `ObserwatorWizyty`: po zdarzeniu `ODBYTA` wywołuje `Prowizja.naliczJesliNalezy()`. Ta statyczna metoda sprawdza trzy warunki z RB-22 i zwraca prowizję albo nic. Kwotę liczy `oblicz()`: 10% ceny z cennika z chwili rezerwacji, najmniej 5 zł i najwyżej 30 zł netto (RB-21). Każda prowizja ma `DowodProwizji` z datą rezerwacji i czasem od wyszukiwania (RB-23, NF-09). Dowód wskazuje `Wyszukiwanie`, które system zapisał, gdy klient przeszedł z wyników do rezerwacji (WF-12, krok 4). Właściciel może przez 30 dni złożyć `ZgloszeniePodwazenia` przez `Prowizja.podwaz()` (RB-24), a administrator je uznaje albo odrzuca (UC-28). Wcześniejsza wizyta klienta zwykle nie istnieje w systemie, bo wtedy prowizja by nie powstała, dlatego zgłoszenie ma pole `dowodZewnetrzny` na plik spoza systemu, a wskazanie wizyty jest opcjonalne, np. gdy klient był w salonie na innym koncie. Stawki abonamentu i prowizji oraz ciszę nocną trzyma `KonfiguracjaSystemu`, którą zmienia administrator (WF-23). Godziny ciszy nocnej czyta z niej worker i to on wstrzymuje oferty, więc pakiet 4 nie zna pakietu 5.

| Relacja | Rodzaj | Uzasadnienie |
|---|---|---|
| `Abonament 0..1 → 1 Salon` | asocjacja skierowana | abonament dotyczy jednego salonu; salon przed włączeniem abonamentu go nie ma i nie zna tej klasy |
| `Abonament ⇢ ObserwatorWizyty` | realizacja | po odbytej wizycie abonament nalicza prowizję |
| `Abonament 1 — 0..* OplataMiesieczna` | asocjacja | jedna opłata na każdy miesiąc |
| `OplataMiesieczna` → `Platnosc` | dziedziczenie | opłata jest rodzajem płatności pobieranej przez bramkę |
| `OplataMiesieczna 0..1 ◇ 0..* Prowizja` | agregacja | opłata grupuje prowizje z miesiąca, ale prowizja istnieje przed rozliczeniem i po cofnięciu |
| `Prowizja 0..1 → 1 Wizyta` | asocjacja skierowana | prowizja tylko za pierwszą wizytę nowego klienta (RB-22) |
| `Prowizja 1 ◆ 1 DowodProwizji` | kompozycja | bez dowodu nie ma prowizji (RB-23); dowód nie istnieje bez prowizji |
| `DowodProwizji 0..* — 1 Wyszukiwanie` | asocjacja | dowód wskazuje wyszukiwanie, z którego klient przyszedł |
| `Prowizja 1 ◆ 0..1 ZgloszeniePodwazenia` | kompozycja | zgłoszenie dotyczy jednej prowizji i nie ma sensu bez niej |
| `ZgloszeniePodwazenia 0..* → 0..1 Wizyta` | asocjacja skierowana | właściciel może wskazać wcześniejszą wizytę w systemie, ale zwykle dołącza dowód spoza systemu (WF-16, krok 2) |
| `Abonament`, `Prowizja` ⇢ `KonfiguracjaSystemu` | zależność «use» | stawki nie są wpisane w kod, tylko czytane z konfiguracji |

### Diagram 6. Potwierdzona obecność

![Diagram klas: potwierdzona obecność](diagramy/cd_6_obecnosc.png)

Skan kodu QR (`PotwierdzenieObecnosci.zeskanuj()`) sprawdza kod salonu, czas od 30 minut przed do 15 minut po planowanym początku i odległość, a potem tworzy `PotwierdzenieObecnosci` i wywołuje `Wizyta.potwierdzObecnosc()`. Zapisuje tylko wynik sprawdzenia, nie współrzędne (RB-27, NF-13). Wynik skanu, także nieudanego, opisuje enum `WynikSkanu` (WF-25, 3a–3c). Klient oznaczony jako nieobecny może zgłosić `Sprzeciw` „Byłem” przez `Sprzeciw.zglos()` (RB-29). `LicznikNieobecnosci` dotyczy jednego klienta i realizuje `ObserwatorWizyty`: po zdarzeniu `NIEOBECNOSC` liczy nieobecności z 6 miesięcy bez skutecznego sprzeciwu i po drugiej ustawia klientowi wymóg zadatku 20% na 3 miesiące (`Klient.wymagajZadatku()`, RB-30). Salon nie widzi licznika, więc nie ma do niego relacji. `Ocena.wystaw()` działa tylko po wizycie, która się odbyła (RB-32). Wszystkie klasy tego diagramu wskazują na podstawę, a podstawa ich nie zna.

| Relacja | Rodzaj | Uzasadnienie |
|---|---|---|
| `LicznikNieobecnosci 1 → 1 Klient` | asocjacja skierowana | licznik dotyczy jednej osoby; w bazie usuwany kaskadowo z kontem |
| `LicznikNieobecnosci ⇢ ObserwatorWizyty` | realizacja | licznik reaguje na oznaczoną nieobecność |
| `LicznikNieobecnosci 1 → 0..* Wizyta` | asocjacja skierowana | licznik zna wizyty z nieobecnością, z których liczy okno 6 miesięcy |
| `PotwierdzenieObecnosci 0..1 → 1 Wizyta` | asocjacja skierowana | najwyżej jeden skan potwierdza wizytę (RB-28) |
| `PotwierdzenieObecnosci 0..* → 1 KodQRSalonu` | asocjacja skierowana | skan musi pasować do kodu tego salonu (WF-25, 3a) |
| `Sprzeciw 0..1 → 1 Wizyta` | asocjacja skierowana | sprzeciw dotyczy jednej nieobecności |
| `Ocena 0..1 → 1 Wizyta` | asocjacja skierowana | jedna ocena po odbytej wizycie |

### Typy wartościowe

Typy wartościowe nie mają własnej tożsamości: dwie kwoty 50 zł są tym samym. Nie rysujemy ich jako osobnych klas, wyjątkiem jest `Termin` na diagramie 1.

| Typ | Pola | Gdzie |
|---|---|---|
| `Kwota` | liczba groszy (`int`) | wszystkie ceny, zadatki, prowizje (ADR-004) |
| `Termin` | pracownik, usługa, początek | wynik `Salon.wolneTerminy()`, parametr `Klient.zarezerwuj()` |
| `OknoCzasowe` | dni tygodnia, godzina od, godzina do, data końca | `WpisNaLiscie`, np. „pn–śr po 16:00” (WF-03) |
| `Adres`, `Wspolrzedne` | ulica, kod, miasto; szerokość i długość | `Salon`; odległość 200 m liczy się od współrzędnych salonu, nie klienta |
| `DaneSalonu` | nazwa, adres, NIP, dane właściciela | rejestracja i poprawka zgłoszenia (RB-25) |
| `Miesiac` | rok i miesiąc | okres `OplataMiesieczna` |

### Krotności i reguły biznesowe

Każda nietrywialna krotność wynika z reguły. Krotności „1 — 0..*” wynikające wprost z opisu wymagania pomijamy.

| Krotność | Reguła |
|---|---|
| `Uzytkownik 1 ◆ 1..* Rola` | konto bez roli nie daje dostępu do żadnej funkcji, więc powstaje razem z pierwszą rolą: klienta (WF-30), właściciela (WF-21) albo pracownika (WF-18) |
| `WpisNaLiscie 0..* → 1 Klient {najwyżej 3 aktywne}` | RB-09 |
| `ZwolnionyTermin 0..* → 0..* Wizyta` (zajęty przez) | RB-08: liczy się łączna zajęta część terminu; RB-10 dotyczy przyjęcia oferty |
| `WpisNaLiscie 0..* — 0..* ZwolnionyTermin` | RB-11 i WF-04, 3a: oferta kolejno albo do wszystkich |
| `Kupon 0..* → 1 Salon` | RB-12 |
| `Kupon 0..* → 1 Klient`, brak metody przekazania | RB-13 |
| `Prowizja 0..1 → 1 Wizyta` | RB-22: prowizja tylko za pierwszą wizytę, która się odbyła |
| `ZgloszeniePodwazenia 0..* → 0..1 Wizyta` | RB-24: dowód spoza systemu albo wizyta w systemie |
| `Prowizja 1 ◆ 1 DowodProwizji` | RB-23 |
| `Prowizja 1 ◆ 0..1 ZgloszeniePodwazenia` | RB-24: jedno podważenie w ciągu 30 dni |
| `Wlasciciel 1 — 1..* Salon` | RB-25: zgłoszenie salonu zawiera dane jednego właściciela |
| `PotwierdzenieObecnosci 0..1 → 1 Wizyta` | RB-28 |
| `Sprzeciw 0..1 → 1 Wizyta` | RB-29 |
| `Ocena 0..1 → 1 Wizyta` | RB-32 |
| `Pracownik 0..* ◇ 0..* Usluga` | WF-01, krok 2: klient wybiera pracownika do usługi; pracownik bez przypisanych usług nie pojawia się w wyborze |

### Decyzje projektowe

Trzy dylematy z zajęć 4 dotyczą też naszego systemu, a czwarty wyszedł przy sprawdzaniu zależności pakietów. Każda decyzja ma krótki zapis w katalogu [`adr/`](adr/README.md).

| Dylemat | Wybór | Dlaczego | ADR |
|---|---|---|---|
| Kopia czy referencja | **kopia** ceny i zasad w `Wizyta` | RB-04 i RB-05 wprost wymagają cen i zasad z chwili rezerwacji | [ADR-001](adr/001-kopia-ceny-i-zasad-przy-rezerwacji.md) |
| Dziedziczenie czy profile ról | **profile ról** (`Uzytkownik ◆ Rola`), a dziedziczenie tylko między rolami | jedna osoba bywa właścicielem i pracownikiem, a klient może otworzyć salon | [ADR-002](adr/002-role-jako-profile.md) |
| Własne produkty czy wspólny katalog | **usługi własne salonu** | usługa o tej samej nazwie różni się w każdym salonie, a klient nie porównuje cen jak w sklepie | [ADR-003](adr/003-uslugi-wlasne-salonu.md) |
| Wywołanie czy zdarzenie | **zdarzenia wizyty** (`ObserwatorWizyty`) | podstawa nie zna usprawnień, a kupon działa także po zwykłej rezerwacji | [ADR-006](adr/006-zdarzenia-wizyty.md) |

Dodatkowo: kwoty w groszach ([ADR-004](adr/004-kwoty-w-groszach.md)) oraz kontenery i technologie ([ADR-005](adr/005-kontenery-i-technologie.md)).

### Spójność z rozdziałami 2 i 3

Każde wymaganie ma przypadek użycia i metodę, która je realizuje. WF-07 i WF-27 to kroki systemu bez osobnego przypadku użycia (rozdział 3, „Decyzje modelowe”). Uruchamia je zdarzenie wizyty, a nie bezpośrednie wywołanie.

| Wymaganie | Przypadek użycia | Klasa i metoda |
|---|---|---|
| WF-01 Rezerwacja wizyty | UC-03 | `Salon.wolneTerminy()`, `Klient.zarezerwuj()`, `Klient.minimalnyZadatek()`, `Wizyta.kolidujeZ()`, `ZasadyOdwolan.zastosujDo()`, `Platnosc.pobierz()`; 6a: `ListaOczekujacych.poZmianie(UTWORZONA)`, `ZwolnionyTermin.zarejestrujWizyte()` |
| WF-02 Odwołanie wizyty | UC-04 | `Wizyta.czyWDarmowymCzasie()`, `Wizyta.skutekOdwolania()`, `Wizyta.odwolajPrzezKlienta()`, `Platnosc.zwroc()` |
| WF-03 Zapis na listę | UC-06 | `ListaOczekujacych.zapisz()`, `ListaOczekujacych.aktywneWpisy()`, `WpisNaLiscie.oznaczGotowy()` |
| WF-04 Wysłanie oferty | UC-14 | `ZwolnionyTermin.zaproponujKolejnej()`, `ListaOczekujacych.kolejnyPasujacy()`, `ZwolnionyTermin.czasNaDecyzje()`, `StrategiaOferty.wyslij()`, `OfertaTerminu.wygas()` |
| WF-05 Przyjęcie oferty | UC-07 | `OfertaTerminu.przyjmij()`, `ZwolnionyTermin.przejmij()`, `OfertaTerminu.odrzuc()` |
| WF-06 Potwierdzenie „Będę” | UC-08 | `Wizyta.potwierdz()`, `OfertaTerminu.wycofaj()` |
| WF-07 Kupon za przejęty termin | krok systemu w UC-04 | `Kupon.zZadatku()`, `ZwolnionyTermin.zajeteMinuty()`, `ZwolnionyTermin.rozliczNaStart()`, `Kupon.aktywuj()`, `Zadatek.rozliczPoOdwolaniu()` |
| WF-08 Wykorzystanie kuponu | UC-09 | `Kupon.aktywneDla()`, `Kupon.czyWazny()`, `Kupon.wykorzystaj()`, `Kupon.przywroc()` |
| WF-09 Usługi i cennik | UC-20 | `Salon.dodajUsluge()`, `Usluga.zmienCene()`, `Usluga.zmienCzasTrwania()` |
| WF-10 Grafik pracownika | UC-16 | `Grafik.ustawGodziny()`, `Grafik.dodajNieobecnosc()`, `Grafik.kolizje()` |
| WF-11 Zakończenie wizyty | UC-18 | `Wizyta.oznaczOdbyta()`, `Wizyta.oznaczNieobecnosc()`, `Wizyta.zamknijJesliNieoznaczona()`, `Abonament.poZmianie(ODBYTA)`, `Prowizja.naliczJesliNalezy()` |
| WF-12 Wyszukiwanie salonów | UC-02 | `Salon.czyWidoczny()`, zapis `Wyszukiwanie`, `Wyszukiwanie.minutyDo()` |
| WF-13 Abonament i prowizje | UC-25 | `Abonament.wlacz()`, `Abonament.naliczMiesiac()`, `OplataMiesieczna.ponowProbe()`, `Abonament.zrezygnuj()` |
| WF-14 Odwołanie przez salon | UC-17 | `Wizyta.odwolajPrzezSalon()` |
| WF-15 Przełożenie wizyty | UC-05 | `Wizyta.skutekOdwolania()`, `Wizyta.przeloz()`, `Platnosc.pobierz()`, `ListaOczekujacych.poZmianie(PRZELOZONA)` |
| WF-16 Podważenie prowizji | UC-26, UC-28 | `Prowizja.podwaz()`, `Prowizja.czyMoznaPodwazyc()`, `ZgloszeniePodwazenia.uznaj()` / `odrzuc()`, `Prowizja.cofnij()` |
| WF-17 Zasady odwołań | UC-21 | `ZasadyOdwolan.zmien()` |
| WF-18 Konta pracowników | UC-22 | `Wlasciciel.zalozKontoPracownika()`, `Pracownik.przypiszUsluge()` |
| WF-19 Import bazy klientów | UC-23 | `Wlasciciel.zaimportujKlientow()`, `Salon.czyKlientZnany()` |
| WF-20 Zatwierdzenie salonu | UC-27 | `Salon.zatwierdz()`, `Salon.odrzuc()`, `Salon.poprawZgloszenie()` |
| WF-21 Rejestracja salonu | UC-19 | `Wlasciciel.zarejestrujSalon()` |
| WF-22 Przeglądanie wizyt | UC-13 | `Klient.mojeWizyty()`, `Pracownik.mojeWizyty()` |
| WF-23 Uprawnienia i konfiguracja | UC-29, UC-30 | `Administrator.nadajRole()`, `Administrator.odbierzRole()`, `KonfiguracjaSystemu.zmien()` |
| WF-24 Pytanie przed wizytą | UC-08 | `Wizyta.potwierdz()`; „Nie dam rady” prowadzi do `Wizyta.odwolajPrzezKlienta()` |
| WF-25 Kod QR | UC-10 | `PotwierdzenieObecnosci.zeskanuj()`, `KodQRSalonu.pasuje()`, `Wizyta.potwierdzObecnosc()` |
| WF-26 Sprzeciw „Byłem” | UC-11 | `Sprzeciw.zglos()`, `LicznikNieobecnosci.mozeZglosicSprzeciw()` |
| WF-27 Licznik nieobecności | krok systemu w UC-18 | `LicznikNieobecnosci.poZmianie(NIEOBECNOSC)`, `zarejestruj()`, `nieobecnosciZ6Miesiecy()`, `Klient.wymagajZadatku()` |
| WF-28 Kod QR salonu | UC-24 | `KodQRSalonu.plikDoDruku()`, `KodQRSalonu.generujNowy()` |
| WF-29 Ocena wizyty | UC-12 | `Ocena.wystaw()` |
| WF-30 Konto klienta | UC-01 | utworzenie `Uzytkownik` i `Uzytkownik.dodajRole(Klient)` |
| WF-31 Oznaczenie przygotowania | UC-18 | `OplataZaPrzygotowanie.oznaczPraceWykonana()`, `WpisNaLiscie.oznaczGotowy()` |
| wiele | UC-15 | `Powiadomienie.wyslij()` przez `DostawcaPowiadomien` |

### Czego nie ma w modelu

| Pominięte | Dlaczego |
|---|---|
| logowanie, hasła, sesje | jak w rozdziale 3; konto identyfikuje numer telefonu |
| szczegóły bramki płatności, karty, BLIK | punkt 1.6; mamy tylko interfejs `BramkaPlatnosci` |
| faktury i księgowość | punkt 1.6; `OplataMiesieczna` daje kwotę do pobrania |
| klasy widoku i kontrolery | diagram pokazuje model dziedziny, a nie warstwy aplikacji |
| moderacja opinii | punkt 1.6; `Ocena` ma tylko gwiazdki i komentarz |
| sprawdzanie CEIDG i KRS | administrator sprawdza ręcznie (WF-20), więc nie ma klasy integracji |
| historia zmian cennika | niepotrzebna dzięki kopii ceny w wizycie (ADR-001) |

---

## 4.2. Od modelu do bazy danych

Model danych to decyzja trudno odwracalna. Rollback kodu trwa minuty, ale migracja zmienia dane, które zostają po rollbacku. Dlatego ustalamy od razu, jak relacje z diagramu przechodzą na tabele PostgreSQL.

| Na diagramie | W bazie | Przykład |
|---|---|---|
| asocjacja 1 — 0..* | klucz obcy po stronie „wielu” | `wizyty.klient_id → klienci` |
| kompozycja | klucz obcy `NOT NULL` z `ON DELETE CASCADE` | `wpisy_na_liscie.lista_id`, `dowody_prowizji.prowizja_id` |
| agregacja * — * | tabela łącząca, usunięcie całości nie usuwa części | `pracownik_uslugi (pracownik_id, usluga_id)` |
| klasa asocjacyjna | tabela z dwoma kluczami obcymi i własnymi kolumnami | `oferty_terminu (wpis_id, termin_id, wygasa, wylaczna, status)` |
| dziedziczenie `Platnosc` | jedna tabela `platnosci` z kolumną `typ` | zadatek, opłata za przygotowanie i opłata miesięczna mają prawie te same pola |
| dziedziczenie `Rola` | jedna tabela `role` z kolumną `typ` i `salon_id` dla pracownika | unikalność `(uzytkownik_id, typ, salon_id)` |
| enum | typ `ENUM` albo `CHECK` | `status_wizyty` |
| `Kwota` | `INT` w groszach | ADR-004 |

Wizyt i płatności nie usuwamy fizycznie, bo są potrzebne do rozliczeń (NF-06). Zmieniamy im status, a przy usunięciu konta anonimizujemy dane osobowe (NF-10). Dlatego `wizyty.klient_id` nie ma `ON DELETE CASCADE`.

Przykład: oferta terminu jako klasa asocjacyjna oraz reguły RB-10, RB-08 i RB-01 w bazie.

```sql
CREATE TABLE oferty_terminu (
  id         UUID PRIMARY KEY,
  wpis_id    UUID NOT NULL REFERENCES wpisy_na_liscie(id),
  termin_id  UUID NOT NULL REFERENCES zwolnione_terminy(id) ON DELETE CASCADE,
  wyslano    TIMESTAMPTZ NOT NULL,
  wygasa     TIMESTAMPTZ NOT NULL,
  wylaczna   BOOLEAN NOT NULL,
  status     status_oferty NOT NULL DEFAULT 'WYSLANA'
);

-- RB-10: ofertę danego terminu może przyjąć najwyżej jedna osoba
CREATE UNIQUE INDEX jedna_przyjeta_oferta
  ON oferty_terminu (termin_id) WHERE status = 'PRZYJETA';

-- RB-08: które wizyty zajmują zwolniony termin (relacja wiele do wielu)
CREATE TABLE zajecia_terminu (
  termin_id  UUID REFERENCES zwolnione_terminy(id) ON DELETE CASCADE,
  wizyta_id  UUID REFERENCES wizyty(id),
  PRIMARY KEY (termin_id, wizyta_id)
);

-- RB-01, RB-34: wizyty jednego pracownika nie mogą się nakładać,
-- także te, które czekają na płatność (wymaga rozszerzenia btree_gist)
ALTER TABLE wizyty ADD CONSTRAINT bez_kolizji
  EXCLUDE USING gist (pracownik_id WITH =, tstzrange(poczatek, koniec) WITH &&)
  WHERE (status NOT IN ('ODWOLANA_PRZEZ_KLIENTA', 'ODWOLANA_PRZEZ_SALON', 'WYGASLA_BLOKADA'));
```

**Przyszła zmiana bez przestoju.** Załóżmy, że sieć salonów chce, żeby kupon działał we wszystkich jej salonach. Dziś `kupony.salon_id` wskazuje jeden salon (RB-12). Zmianę robimy metodą expand → migrate → contract:

1. **Expand:** nowa tabela `kupon_salony (kupon_id, salon_id)` obok starej kolumny.
2. **Migrate:** kod zapisuje do obu miejsc, skrypt przepisuje istniejące kupony, a odczyt przełączamy na nową tabelę.
3. **Contract:** osobne wdrożenie usuwa `kupony.salon_id`, gdy nic jej już nie czyta.

Każdy krok to osobna migracja w repozytorium, która przechodzi code review jak kod i trafia kolejno na środowisko lokalne, testowe i produkcję.

---

## 4.3. Model C4: kontekst i kontenery

Diagram klas to czwarty, najbardziej szczegółowy poziom modelu C4. Dwa pierwsze poziomy pokazują, gdzie ten model działa.

### Poziom 1. Kontekst

![C4: diagram kontekstu](diagramy/c4_1_kontekst.png)

Z systemu korzystają trzy grupy osób: klient (aplikacja mobilna), personel salonu i administrator (przeglądarka). System korzysta z dwóch systemów zewnętrznych: bramki płatności i dostawcy SMS i push. To ci sami aktorzy co w rozdziale 3. Rejestry CEIDG i KRS sprawdza administrator, a nie system (WF-20).

### Poziom 2. Kontenery

![C4: diagram kontenerów](diagramy/c4_2_kontenery.png)

Kontener to coś, co trzeba uruchomić, żeby system działał. API zawiera model klas z tego rozdziału i wszystkie reguły biznesowe. Worker wykonuje zadania z terminem: wygaszanie ofert po 15 minutach (RB-06), prośby „Będę” i pytania przed wizytą (WF-06, WF-24), rozliczenie kuponu w chwili rozpoczęcia terminu (WF-07), wstrzymanie ofert w ciszy nocnej (RB-18), zamknięcie nieoznaczonych wizyt po 24 h (RB-33) i miesięczne pobranie abonamentu (WF-13). Kolejka zadań pozwala spełnić NF-02 (oferta w mniej niż 60 s) i NF-04 (wygaśnięcie najpóźniej 30 s po czasie). Wybór technologii opisuje [ADR-005](adr/005-kontenery-i-technologie.md).

---

## 4.4. Model w kodzie

Diagram przekłada się bezpośrednio na kod w TypeScript. Enum z diagramu staje się typem, więc literówka w statusie to błąd kompilacji. Reguła z wymagań staje się warunkiem w metodzie.

```ts
type StatusOferty = "WYSLANA" | "PRZYJETA" | "ODRZUCONA" | "WYGASLA" | "WYCOFANA";

class Prowizja {
  // RB-21: 10% ceny z cennika, najmniej 5 zł, najwyżej 30 zł netto; kwoty w groszach (ADR-004)
  static oblicz(cena: Kwota, k: KonfiguracjaSystemu): Kwota {
    const procent = Math.round((cena * k.prowizjaProcent) / 100);
    return Math.min(k.prowizjaMax, Math.max(k.prowizjaMin, procent));
  }
}

class OfertaTerminu {
  private status: StatusOferty = "WYSLANA";

  constructor(private wpis: WpisNaLiscie, private termin: ZwolnionyTermin,
              private wygasa: Date) {}

  przyjmij(): Wizyta {
    if (this.status !== "WYSLANA" || new Date() > this.wygasa) {
      throw new Error("Oferta wygasła");                 // WF-05, 1a
    }
    const wizyta = this.termin.przejmij(this.wpis);      // RB-10: rzuca błąd, gdy termin zajęty
    this.status = "PRZYJETA";
    this.wpis.wylacz();                                  // WF-05, krok 3
    return wizyta;
  }
}
```

---

## 4.5. Jak sprawdziliśmy model

Pierwszy szkic klas przygotowaliśmy z pomocą AI na podstawie wymagań z rozdziału 2. Odpowiedzialność za model zostaje jednak po stronie zespołu, więc każdy element sprawdziliśmy według listy z zajęć:

| Pytanie | Jak sprawdziliśmy |
|---|---|
| Czy klasy wynikają z wymagań? | każda klasa ma w opisie numer WF albo RB; klasy bez źródła usunęliśmy |
| Czy metody są w klasach, których dane zmieniają? | np. zatwierdzenie zmienia status salonu, więc to `Salon.zatwierdz()`, a nie metoda administratora |
| Czy krotności zgadzają się z regułami? | tabela „Krotności i reguły biznesowe” |
| Czy model wytrzyma przewidywane zmiany? | zmiana roli bez migracji (ADR-002), zmiana cennika bez wpływu na wizyty (ADR-001), kupon dla sieci salonów (punkt 4.2), nowe usprawnienie jako kolejny obserwator wizyty (ADR-006) |
| Czy pakiety nie tworzą cyklu? | przegląd relacji każdej klasy podstawy: żadna nie wskazuje klasy z pakietów 4–6 (ADR-006) |
| Czy model zgadza się z rozdziałem 3? | tabela „Spójność z rozdziałami 2 i 3”: każdy UC ma metodę |

---

## Jak usprawnienia widać w tym rozdziale

| Usprawnienie | Klasy | Najważniejsze metody |
|---|---|---|
| Szybka Zamiana: kolejka | `ListaOczekujacych`, `WpisNaLiscie`, `ZwolnionyTermin`, `OfertaTerminu` | `poZmianie()`, `zaproponujKolejnej()`, `czasNaDecyzje()`, `przyjmij()` |
| Szybka Zamiana: kupon | `Kupon` | `zarejestrujWizyte()`, `Kupon.zZadatku()`, `Kupon.wykorzystaj()`, `Kupon.przywroc()` |
| Szybka Zamiana: Zaliczka za projekt | `OplataZaPrzygotowanie` | `oznaczPraceWykonana()`, `czyZostajeUSalonu()` |
| Prowizja z limitem i dowodem | `Prowizja`, `DowodProwizji`, `Wyszukiwanie`, `ZgloszeniePodwazenia`, `ImportowanyKlient` | `naliczJesliNalezy()`, `oblicz()`, `podwaz()` |
| Potwierdzona obecność | `KodQRSalonu`, `PotwierdzenieObecnosci`, `Sprzeciw`, `LicznikNieobecnosci` | `zeskanuj()`, `Sprzeciw.zglos()`, `Klient.wymagajZadatku()` |
| wszystkie | `ObserwatorWizyty`, `ZdarzenieWizyty` | `Wizyta.powiadom()`, `poZmianie()` |

<!-- /repo -->
