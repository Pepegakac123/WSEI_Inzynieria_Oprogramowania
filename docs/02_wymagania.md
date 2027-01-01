# Rozdział 2. Wymagania systemowe

> Stan na 01.01.2027. Pierwsza wersja (MVP) to podstawa systemu i Szybka Zamiana. Wymagania z dopiskiem **v2** (prowizja, Potwierdzona obecność, Zaliczka za projekt) wchodzą w drugiej wersji (rozdział 5.1).

Wymagania funkcjonalne (WF) mówią, co system robi, a niefunkcjonalne (NF), jak dobrze ma to robić. Zasady wspólne dla kilku funkcji, np. 15 minut na decyzję, są zebrane osobno jako reguły biznesowe (RB), więc każdą zmienia się w jednym miejscu. Wartości liczbowe to nasze założenia projektowe, które sprawdziłby pilotaż.

<!-- repo -->

## Spis treści

Nazwa po myślniku oznacza nową funkcję wynikającą z naszego usprawnienia. Wymagania bez nazwy to podstawa z zadania projektowego.

- [Aktorzy](#aktorzy)
- [2.1. Wymagania funkcjonalne](#21-wymagania-funkcjonalne)
  - [WF-01. Rezerwacja wizyty](#wf-01-rezerwacja-wizyty)
  - [WF-02. Odwołanie wizyty](#wf-02-odwołanie-wizyty)
  - [WF-03. Zapis na listę oczekujących](#wf-03-zapis-na-listę-oczekujących) — *Szybka Zamiana*
  - [WF-04. Wysłanie oferty terminu](#wf-04-wysłanie-oferty-terminu) — *Szybka Zamiana*
  - [WF-05. Przyjęcie oferty terminu](#wf-05-przyjęcie-oferty-terminu) — *Szybka Zamiana*
  - [WF-06. Potwierdzenie wizyty „Będę”](#wf-06-potwierdzenie-wizyty-będę) — *Szybka Zamiana*
  - [WF-07. Kupon za przejęty termin](#wf-07-kupon-za-przejęty-termin) — *Szybka Zamiana*
  - [WF-08. Wykorzystanie kuponu](#wf-08-wykorzystanie-kuponu) — *Szybka Zamiana*
  - [WF-09. Usługi i cennik](#wf-09-usługi-i-cennik)
  - [WF-10. Grafik pracownika](#wf-10-grafik-pracownika)
  - [WF-11. Zakończenie wizyty](#wf-11-zakończenie-wizyty)
  - [WF-12. Wyszukiwanie salonów](#wf-12-wyszukiwanie-salonów)
  - [WF-13. Abonament i prowizje salonu](#wf-13-abonament-i-prowizje-salonu) — *Prowizja z limitem i dowodem* (v2)
  - [WF-14. Odwołanie wizyty przez salon](#wf-14-odwołanie-wizyty-przez-salon)
  - [WF-15. Przełożenie wizyty](#wf-15-przełożenie-wizyty) — *Szybka Zamiana*
  - [WF-16. Podważenie prowizji](#wf-16-podważenie-prowizji) — *Prowizja z limitem i dowodem* (v2)
  - [WF-17. Zasady odwołań i płatności z góry](#wf-17-zasady-odwołań-i-płatności-z-góry)
  - [WF-18. Konta pracowników](#wf-18-konta-pracowników)
  - [WF-19. Import bazy klientów](#wf-19-import-bazy-klientów) — *Prowizja z limitem i dowodem* (v2)
  - [WF-20. Zatwierdzenie salonu](#wf-20-zatwierdzenie-salonu)
  - [WF-21. Rejestracja salonu](#wf-21-rejestracja-salonu)
  - [WF-22. Przeglądanie swoich wizyt](#wf-22-przeglądanie-swoich-wizyt)
  - [WF-23. Uprawnienia i konfiguracja](#wf-23-uprawnienia-i-konfiguracja)
  - [WF-24. Pytanie przed wizytą](#wf-24-pytanie-przed-wizytą) — *Potwierdzona obecność* (v2)
  - [WF-25. Potwierdzenie obecności kodem QR](#wf-25-potwierdzenie-obecności-kodem-qr) — *Potwierdzona obecność* (v2)
  - [WF-26. Sprzeciw „Byłem”](#wf-26-sprzeciw-byłem) — *Potwierdzona obecność* (v2)
  - [WF-27. Licznik nieobecności](#wf-27-licznik-nieobecności) — *Potwierdzona obecność* (v2)
  - [WF-28. Kod QR salonu](#wf-28-kod-qr-salonu) — *Potwierdzona obecność* (v2)
  - [WF-29. Ocena wizyty](#wf-29-ocena-wizyty) — *Potwierdzona obecność* (v2)
  - [WF-30. Utworzenie konta klienta](#wf-30-utworzenie-konta-klienta)
  - [WF-31. Oznaczenie przygotowania](#wf-31-oznaczenie-przygotowania) — *Zaliczka za projekt* (v2)
  - [Reguły biznesowe](#reguły-biznesowe)
- [2.2. Wymagania niefunkcjonalne](#22-wymagania-niefunkcjonalne)
- [2.3. Powiązanie wymagań z usprawnieniami](#23-powiązanie-wymagań-z-usprawnieniami)

<!-- /repo -->

## Aktorzy

| Aktor | Kim jest |
|---|---|
| **Klient** | rezerwuje wizyty, odwołuje je, zapisuje się na listę oczekujących |
| **Pracownik** | wykonuje usługi, widzi swój grafik, oznacza przebieg wizyty |
| **Właściciel** | zarządza salonem, usługami, pracownikami i zasadami odwołań |
| **Administrator** | zatwierdza salony, zarządza uprawnieniami i konfiguracją systemu, rozstrzyga zgłoszenia dotyczące prowizji |
| **Bramka płatności** | zewnętrzny system, który pobiera i zwraca pieniądze |
| **Dostawca powiadomień** | zewnętrzny system, który wysyła SMS i push |

Aktor „System” przy wymaganiu oznacza, że SlotIn zaczyna działanie sam, np. po upływie czasu.

---

## 2.1. Wymagania funkcjonalne

Najważniejsze momenty wizyty przy domyślnych 24 h darmowego odwołania:

<!-- rysunek: os_wizyty -->

### WF-01. Rezerwacja wizyty

**Aktor:** Klient

**Opis:** klient rezerwuje wolny termin na wybraną usługę.

**Scenariusz podstawowy:**
1. Klient wybiera salon i usługę.
2. Klient wybiera pracownika albo opcję „dowolny dostępny”.
3. System wyświetla wolne terminy, domyślnie na najbliższe 14 dni. Klient może przejść dalej, do horyzontu rezerwacji ustawionego przez salon.
4. Klient wybiera termin, a system pokazuje zasady odwołania i wymaganą płatność.
5. Klient potwierdza. Jeśli salon tego wymaga albo klient ma wymóg zadatku z licznika nieobecności, system blokuje termin na 5 minut, a klient wpłaca zadatek.
6. System tworzy wizytę, wysyła potwierdzenie i planuje prośbę o potwierdzenie „Będę”.

**Scenariusze alternatywne:**
- **3a. Brak wolnych terminów:** system proponuje zapis na listę oczekujących (WF-03).
- **4a. Klient rezygnuje:** wizyta nie powstaje.
- **5a. Termin zajęty w trakcie rezerwacji:** system informuje o zajęciu, odświeża listę i nie tworzy wizyty.
- **5b. Płatność się nie powiodła albo trwała dłużej niż 5 minut:** system zdejmuje blokadę, nie tworzy wizyty i pozwala spróbować ponownie. Spóźnioną wpłatę zwraca automatycznie.
- **6a. Nowa wizyta zajmuje termin odwołany po czasie, który wrócił do puli:** system dolicza ją do zwolnionego terminu, więc odwołującemu może należeć się kupon (WF-07).

**Warunki poprawności:** RB-01, RB-02, RB-03, RB-04, RB-05, RB-08, RB-30, RB-34.

### WF-02. Odwołanie wizyty

**Aktor:** Klient

**Opis:** klient odwołuje wizytę i przed potwierdzeniem widzi skutki finansowe.

**Scenariusz podstawowy:**
1. Klient wybiera wizytę i opcję „Odwołaj”.
2. System sprawdza, czy klient mieści się w czasie darmowego odwołania.
3. System pokazuje wysokość zadatku i skutek: zwrot albo „kupon, jeśli ktoś przejmie termin”.
4. Klient potwierdza odwołanie. Liczy się chwila potwierdzenia: jeśli w międzyczasie minął darmowy czas, system pokazuje nowy skutek i pyta ponownie.
5. System zwalnia termin i uruchamia kolejkę (WF-04).
6. System wysyła potwierdzenie klientowi i powiadamia pracownika.

**Scenariusze alternatywne:**
- **2a. Odwołanie w darmowym czasie:** system zleca bramce płatności zwrot zadatku.
- **4a. Klient rezygnuje:** wizyta pozostaje bez zmian.
- **5a. Lista oczekujących jest pusta:** termin wraca do puli wolnych terminów. Jeśli przed jego rozpoczęciem ktoś zarezerwuje go zwykłą rezerwacją (WF-01), odwołujący po czasie dostaje kupon (WF-07).

**Warunki poprawności:** RB-05, RB-08.

### WF-03. Zapis na listę oczekujących

**Aktor:** Klient

**Usprawnienie:** Szybka Zamiana

**Opis:** klient zapisuje się na okno czasowe, gdy nie ma pasującego terminu.

**Scenariusz podstawowy:**
1. Klient wybiera salon, usługę oraz pracownika albo opcję „dowolny”.
2. Klient podaje okno czasowe, np. „pn–śr po 16:00”.
3. System zapisuje wpis i pokazuje klientowi jego kolejność.

**Scenariusze alternatywne:**
- **1a. Usługa wymaga przygotowania, np. projektu tatuażu:** wpis powstaje, ale dostaje oferty dopiero wtedy, gdy salon oznaczy go jako gotowy do przejęcia.
- **2a. Okno czasowe jest w przeszłości:** system pokazuje błąd przy polu.
- **3a. Klient ma już aktywne 3 wpisy:** system odmawia zapisu i informuje o limicie.
- **3b. Wpis klienta na tej liście wyłączono w ciągu ostatnich 7 dni:** system odmawia zapisu i podaje datę, od której można zapisać się ponownie.

**Warunki poprawności:** RB-09, RB-11, RB-17.

### WF-04. Wysłanie oferty terminu

**Aktor:** System, Dostawca powiadomień

**Usprawnienie:** Szybka Zamiana

**Opis:** po zwolnieniu terminu system proponuje go osobom z listy oczekujących.

**Scenariusz podstawowy:**
1. Termin się zwalnia.
2. System wybiera pierwszą pasującą osobę z listy.
3. System rezerwuje termin dla tej osoby na czas oferty.
4. System wysyła ofertę przez push i SMS.

**Scenariusze alternatywne:**
- **2a. Nikt nie pasuje:** termin wraca do puli wolnych terminów, a pracownik dostaje o tym powiadomienie. Wyjątek: przy braku potwierdzenia „Będę” (WF-06, 2c) wizyta zostaje bez zmian, bo klient nadal ją ma.
- **3a. Do wizyty zostało mniej niż 2 godziny:** system wysyła ofertę do wszystkich pasujących osób bez wyłączności.
- **4a. Oferta wygasa bez odpowiedzi:** system wraca do kroku 2 i wybiera następną osobę.
- **4b. Klient odrzuca ofertę:** system od razu wraca do kroku 2. Przy ofercie dla wszystkich (3a) nic nie wysyła, bo pozostali już ją mają.

**Warunki poprawności:** RB-06, RB-10, RB-11, RB-17, RB-18.

### WF-05. Przyjęcie oferty terminu

**Aktor:** Klient

**Usprawnienie:** Szybka Zamiana

**Opis:** klient z listy oczekujących przyjmuje zaproponowany termin.

**Scenariusz podstawowy:**
1. Klient otwiera ofertę i widzi usługę, termin i wymaganą płatność.
2. Klient klika „Przyjmuję”. Jeśli salon wymaga zadatku, system blokuje termin na 5 minut na płatność, a klient wpłaca zadatek.
3. System tworzy wizytę i usuwa klienta z listy oczekujących.
4. System pokazuje poprzedniemu klientowi kupon oczekujący, jeśli odwołał po czasie (WF-07).
5. System powiadamia pracownika o zmianie klienta.

**Scenariusze alternatywne:**
- **1a. Oferta wygasła:** system informuje, że termin jest już niedostępny.
- **2a. Termin zajęty przez inną osobę (oferta dla wszystkich):** system informuje o zajęciu i nie tworzy wizyty.
- **2b. Płatność się nie powiodła, a oferta trwa:** klient może spróbować ponownie.
- **2c. Oferta wygasła w trakcie płatności:** rozpoczęta płatność może się dokończyć w swoich 5 minutach. Jeśli się nie uda, oferta wygasa i przechodzi do następnej osoby. Spóźnioną wpłatę system zwraca automatycznie.

**Warunki poprawności:** RB-01, RB-10, RB-34.

### WF-06. Potwierdzenie wizyty „Będę”

**Aktor:** Klient, System

**Usprawnienie:** Szybka Zamiana

**Opis:** klient potwierdza, że przyjdzie na wizytę, kiedy może ją jeszcze odwołać za darmo.

**Scenariusz podstawowy:**
1. Na 3 h przed końcem darmowego odwołania system wysyła prośbę o potwierdzenie. Przy domyślnych 24 h darmowego odwołania to 27 h przed wizytą.
2. Klient klika „Będę”.
3. System oznacza wizytę jako potwierdzoną i pokazuje to pracownikowi.

**Scenariusze alternatywne:**
- **1a. Wizyta powstała po chwili, w której prośba miała wyjść:** system nie prosi o potwierdzenie.
- **2a. Klient klika „Nie przyjdę”:** system przechodzi do WF-02.
- **2b. Brak reakcji do 1 h przed końcem darmowego odwołania:** system wysyła drugie przypomnienie.
- **2c. Brak potwierdzenia do końca darmowego odwołania, wizyta bez zadatku salonu:** system uruchamia kolejkę (WF-04), ale wizyta klienta zostaje do czasu przyjęcia oferty. Gdy ta chwila wypada w ciszy nocnej, kolejka rusza o 7:00 (RB-18).
- **2d. Ktoś przyjął ofertę z kroku 2c:** system odwołuje wizytę i powiadamia klienta.
- **2e. Brak potwierdzenia, wizyta z zadatkiem:** wizyta zostaje, a pracownik widzi status „niepotwierdzona”.
- **2f. Klient klika „Będę”, gdy kolejka już działa:** system wycofuje trwającą ofertę i kończy kolejkę. Jeśli osoba z listy właśnie płaci (RB-34), decyduje wynik tej płatności.

**Warunki poprawności:** RB-07, RB-18, RB-35.

### WF-07. Kupon za przejęty termin

**Aktor:** System

**Usprawnienie:** Szybka Zamiana

**Opis:** gdy termin odwołany po czasie zostanie przejęty, klient dostaje kupon: za cały przejęty termin równy całemu zadatkowi, a za część terminu odpowiednią część zadatku. Kupon to zapisana w aplikacji kwota, którą klient odlicza od ceny kolejnej wizyty w tym samym salonie.

**Scenariusz podstawowy:**
1. System pokazuje odwołującemu kupon jako oczekujący, gdy nowa wizyta innej osoby zajmie zwolniony termin lub jego część: z kolejki (WF-05) albo ze zwykłej rezerwacji (WF-01).
2. W chwili rozpoczęcia odwołanego terminu system liczy, jaką część terminu zajmują te wizyty, i aktywuje kupon na taką samą część zadatku (RB-08), ważny 3 miesiące od tej chwili.
3. System powiadamia klienta o wartości kuponu i dacie ważności.

**Scenariusze alternatywne:**
- **1a. Nikt nie przejął terminu albo osoby, które go przejęły, same odwołały:** zadatek zostaje u salonu, a kupon oczekujący jest anulowany.
- **1b. Zastępcę odwołał salon:** jego wizyta nadal się liczy, bo klient nie odpowiada za decyzję salonu.
- **2a. Płatność ma opłatę za przygotowanie za wykonaną pracę:** ta część zostaje u salonu.
- **2b. Zadatek był opłacony kuponem:** ta część nowego kuponu zachowuje datę ważności tamtego kuponu.

**Warunki poprawności:** RB-08, RB-12, RB-13, RB-19.

### WF-08. Wykorzystanie kuponu

**Aktor:** Klient

**Usprawnienie:** Szybka Zamiana

**Opis:** klient odlicza kupon od płatności przy rezerwacji w tym samym salonie.

**Scenariusz podstawowy:**
1. Podczas rezerwacji system pokazuje dostępny kupon i jego wartość.
2. Klient decyduje, czy jej użyć.
3. System odlicza wartość kuponu najpierw od zadatku, a pozostałą część od ceny wizyty. Niewykorzystana kwota zostaje na kuponie.

**Scenariusze alternatywne:**
- **1a. Wizyta zaczyna się po dacie ważności kuponu:** system nie pozwala go użyć.
- **2a. Kupon wygasł:** system go nie pokazuje.
- **3a. Klient ma wymóg zadatku z licznika nieobecności:** kupon pokrywa tylko cenę wizyty, a zadatek klient wpłaca przez bramkę (RB-30).
- **3b. Klient odwoła wizytę w darmowym czasie:** kupon wraca z pierwotną datą ważności.
- **3c. Klient odwoła wizytę po czasie:** część kuponu użyta na zadatek jest rozliczana jak zwykły zadatek, ale nie przedłuża ważności (WF-07, 2b). Część użyta na cenę wraca na kupon z pierwotną datą.
- **3d. Salon odwoła wizytę:** kupon wraca z ważnością przedłużoną o 30 dni (RB-16).

**Warunki poprawności:** RB-12, RB-13, RB-16, RB-30.

### WF-09. Usługi i cennik

**Aktor:** Właściciel

**Opis:** właściciel dodaje usługi oraz ustala ich ceny i czas trwania.

**Scenariusz podstawowy:**
1. Właściciel otwiera listę usług.
2. Właściciel dodaje usługę albo zmienia jej cenę lub czas trwania.
3. System zapisuje zmiany i stosuje je do nowych rezerwacji.

**Scenariusze alternatywne:**
- **2a. Dane są niepoprawne:** system pokazuje błąd przy polu i nie czyści formularza.

**Warunki poprawności:** RB-03, RB-04.

### WF-10. Grafik pracownika

**Aktor:** Pracownik, Właściciel

**Opis:** pracownik lub właściciel ustala godziny pracy i nieobecności, a system wylicza z nich wolne terminy.

**Scenariusz podstawowy:**
1. Użytkownik ustawia godziny pracy na wybrane dni.
2. System zapisuje grafik i przelicza wolne terminy.

**Scenariusze alternatywne:**
- **2a. Zmiana koliduje z istniejącą wizytą:** system blokuje zapis i pokazuje kolidujące wizyty.

**Warunki poprawności:** RB-01, RB-02.

### WF-11. Zakończenie wizyty

**Aktor:** Pracownik

**Opis:** pracownik oznacza, czy wizyta się odbyła.

**Scenariusz podstawowy:**
1. Pracownik wybiera wizytę i oznacza ją jako odbytą.
2. System odlicza zadatek i kupon od ceny usługi.
3. Jeśli spełnione są warunki prowizji, system ją nalicza i zapisuje dowód.

**Scenariusze alternatywne:**
- **1a. Klient nie przyszedł:** pracownik oznacza nieobecność, a zadatek zostaje u salonu. System nie nalicza prowizji.
- **1b. Klient zeskanował kod QR:** system nie pozwala oznaczyć nieobecności.
- **1c. Pracownik nie oznaczy wizyty do 24 h po jej planowanym końcu:** system zamyka ją jako odbytą.
- **3a. Warunki prowizji nie są spełnione:** system nie nalicza prowizji.

**Warunki poprawności:** RB-04, RB-21, RB-22, RB-23, RB-28, RB-33.

### WF-12. Wyszukiwanie salonów

**Aktor:** Klient

**Opis:** klient wyszukuje salony po usłudze, lokalizacji i dostępności.

**Scenariusz podstawowy:**
1. Klient wpisuje usługę i lokalizację.
2. System zwraca salony posortowane według dopasowania.
3. Klient otwiera profil salonu.
4. Gdy klient przechodzi do rezerwacji, system zapisuje wyszukiwanie i czas przejścia.

**Scenariusze alternatywne:**
- **2a. Brak wyników:** system proponuje szerszy obszar wyszukiwania.

**Warunki poprawności:** RB-14, RB-22, RB-23.

### WF-13. Abonament i prowizje salonu

**Aktor:** Właściciel, Bramka płatności

**Usprawnienie:** Prowizja z limitem i dowodem (v2)

**Opis:** salon płaci miesięczny abonament i prowizje naliczone za nowych klientów.

**Scenariusz podstawowy:**
1. Właściciel włącza abonament.
2. System co miesiąc sumuje abonament i prowizje z poprzedniego okresu.
3. System zleca bramce płatności pobranie kwoty.
4. Salon pozostaje widoczny w wyszukiwarce i przyjmuje rezerwacje.

**Scenariusze alternatywne:**
- **3a. Płatność się nie powiodła:** system informuje właściciela i ponawia próbę przez 7 dni.
- **3b. Abonament wygasł:** salon znika z wyszukiwarki, a istniejące wizyty zostają.
- **4a. Właściciel rezygnuje:** abonament kończy się na koniec opłaconego okresu.

Abonament jest częścią wersji 2. W pierwszej wersji (pilotaż) salony korzystają za darmo, więc do widoczności wystarcza zatwierdzenie (RB-26).

**Warunki poprawności:** RB-15, RB-21.

### WF-14. Odwołanie wizyty przez salon

**Aktor:** Pracownik, Właściciel

**Opis:** salon odwołuje wizytę, a klient wybiera, co stanie się z jego pieniędzmi.

**Scenariusz podstawowy:**
1. Użytkownik wybiera wizytę i opcję „Odwołaj”.
2. System prosi o potwierdzenie i powód.
3. System odwołuje wizytę i powiadamia klienta.
4. Klient wybiera zwrot płatności albo nowy termin.

**Scenariusze alternatywne:**
- **3a. Klient zeskanował już kod QR:** wizyta nie liczy się jako odbyta, a system nie nalicza prowizji.
- **4a. Klient nie wybierze przez 48 h:** system zleca pełny zwrot przez bramkę płatności, a część opłaconą kuponem przywraca jako kupon.

**Warunki poprawności:** RB-16.

### WF-15. Przełożenie wizyty

**Aktor:** Klient, Bramka płatności

**Usprawnienie:** Szybka Zamiana

**Opis:** klient zmienia termin wizyty bez utraty opłaty za przygotowanie.

**Scenariusz podstawowy:**
1. Klient wybiera wizytę i opcję „Przełóż”.
2. System pokazuje wolne terminy i skutki finansowe: w darmowym czasie płatności przechodzą na nowy termin, a po czasie zadatek za stary termin jest rozliczany jak przy odwołaniu i trzeba wpłacić nowy.
3. Klient wybiera nowy termin i potwierdza.
4. Jeśli minął czas darmowego odwołania, bramka płatności pobiera nowy zadatek.
5. System przenosi wizytę, liczy czas darmowego odwołania od nowego terminu i zwalnia stary termin (WF-04).

**Scenariusze alternatywne:**
- **1a. Wizyta była już przełożona 2 razy:** system nie pozwala przełożyć jej ponownie i proponuje odwołanie (WF-02).
- **3a. Termin zajęty w trakcie:** system odświeża listę i nie zmienia wizyty.
- **4a. Płatność się nie powiodła:** wizyta zostaje w starym terminie.

**Warunki poprawności:** RB-01, RB-02, RB-20, RB-22, RB-34.

### WF-16. Podważenie prowizji

**Aktor:** Właściciel, Administrator

**Usprawnienie:** Prowizja z limitem i dowodem (v2)

**Opis:** właściciel sprawdza dowód prowizji i może ją podważyć, gdy klient był już w salonie. Wcześniejszej wizyty zwykle nie ma w systemie, bo wtedy prowizja by nie powstała (RB-22), więc zgłoszenie przyjmuje też dowód spoza systemu.

**Scenariusz podstawowy:**
1. Właściciel otwiera listę prowizji i widzi dowód przy każdej z nich.
2. Właściciel zgłasza prowizję i dołącza dowód: opis i plik spoza systemu, np. zrzut z poprzedniego kalendarza albo paragon, albo wskazuje wcześniejszą wizytę w systemie, np. na innym koncie klienta.
3. Administrator sprawdza zgłoszenie i je uznaje.
4. System cofa prowizję i powiadamia właściciela.

**Scenariusze alternatywne:**
- **2a. Minęło 30 dni od naliczenia prowizji:** system nie przyjmuje zgłoszenia.
- **3a. Administrator odrzuca zgłoszenie:** prowizja zostaje, a właściciel widzi powód.

**Warunki poprawności:** RB-23, RB-24.

### WF-17. Zasady odwołań i płatności z góry

**Aktor:** Właściciel

**Opis:** właściciel ustala czas darmowego odwołania oraz wysokość zadatku i opłaty za przygotowanie. Opłatę za przygotowanie ustawia tylko przy usługach, które oznaczył jako wymagające przygotowania. System stosuje te zasady do nowych rezerwacji.

**Warunki poprawności:** RB-05, RB-19, RB-35.

### WF-18. Konta pracowników

**Aktor:** Właściciel

**Opis:** właściciel zakłada konta pracowników salonu.

### WF-19. Import bazy klientów

**Aktor:** Właściciel

**Usprawnienie:** Prowizja z limitem i dowodem (v2)

**Opis:** właściciel wczytuje numery telefonów swoich klientów, a system nie nalicza za nich prowizji. Numer chroni przed prowizją tylko rezerwacje zrobione po jego zaimportowaniu.

**Warunki poprawności:** RB-22.

### WF-20. Zatwierdzenie salonu

**Aktor:** Administrator

**Opis:** administrator sprawdza zgłoszony salon, a potem go zatwierdza albo odrzuca.

**Scenariusz podstawowy:**
1. Administrator otwiera zgłoszenie salonu z listy oczekujących na sprawdzenie.
2. Administrator sprawdza dane salonu i właściciela.
3. Administrator zatwierdza salon.
4. System aktywuje salon i powiadamia właściciela.

**Scenariusze alternatywne:**
- **3a. Salon nie spełnia wymagań:** administrator odrzuca zgłoszenie i podaje powód. System powiadamia właściciela, a salon pozostaje nieaktywny.
- **3b. Właściciel poprawia odrzucone zgłoszenie:** zgłoszenie wraca na listę do sprawdzenia.

**Warunki poprawności:** RB-25, RB-26.

### WF-21. Rejestracja salonu

**Aktor:** Właściciel

**Opis:** właściciel zakłada konto, podaje dane salonu i wysyła zgłoszenie do zatwierdzenia.

**Warunki poprawności:** RB-25.

### WF-22. Przeglądanie swoich wizyt

**Aktor:** Klient, Pracownik

**Opis:** klient widzi listę swoich nadchodzących i minionych wizyt wraz z ich statusem, a pracownik wizyty, które wykonuje.

### WF-23. Uprawnienia i konfiguracja

**Aktor:** Administrator

**Opis:** administrator nadaje i odbiera uprawnienia kont oraz zmienia ustawienia systemu, np. stawki abonamentu i prowizji.

### WF-24. Pytanie przed wizytą

**Aktor:** Klient, System

**Usprawnienie:** Potwierdzona obecność (v2)

**Opis:** 2 godziny przed wizytą system pyta klienta, czy nadal przyjdzie.

**Scenariusz podstawowy:**
1. System wysyła pytanie „Nadal będziesz?”.
2. Klient klika „Będę”.
3. System zapisuje odpowiedź i pokazuje ją pracownikowi.

**Scenariusze alternatywne:**
- **1a. Wizyta powstała mniej niż 2 h przed terminem:** system nie wysyła pytania.
- **2a. Klient klika „Nie dam rady”:** system przechodzi do WF-02.
- **2b. Klient nie odpowiada:** wizyta zostaje bez zmian.

**Warunki poprawności:** RB-31.

### WF-25. Potwierdzenie obecności kodem QR

**Aktor:** Klient

**Usprawnienie:** Potwierdzona obecność (v2)

**Opis:** klient skanuje kod QR w salonie, a system zapisuje, że klient był na miejscu.

**Scenariusz podstawowy:**
1. Klient otwiera wizytę i wybiera „Zeskanuj kod”.
2. Klient skanuje kod QR salonu.
3. System sprawdza kod, czas i odległość od salonu.
4. System zapisuje potwierdzenie obecności i pokazuje je pracownikowi.

**Scenariusze alternatywne:**
- **3a. Kod należy do innego salonu:** system pokazuje błąd i niczego nie zapisuje.
- **3b. Skan jest poza czasem (od 30 minut przed do 15 minut po planowanym początku) albo dalej niż 200 m od salonu:** system pokazuje powód i niczego nie zapisuje. Spóźniony klient, którego salon obsłuży, ma wizytę oznaczoną przez pracownika.
- **3c. Klient nie zgadza się na sprawdzenie lokalizacji:** system nie zapisuje skanu, a wizyta odbywa się normalnie.
- **4a. Salon oznaczył już nieobecność:** system usuwa to oznaczenie.

**Warunki poprawności:** RB-27, RB-28.

### WF-26. Sprzeciw „Byłem”

**Aktor:** Klient

**Usprawnienie:** Potwierdzona obecność (v2)

**Opis:** klient bez skanu sprzeciwia się oznaczeniu go jako nieobecnego.

**Scenariusz podstawowy:**
1. System powiadamia klienta o oznaczeniu nieobecności.
2. Klient klika „Byłem”.
3. System zapisuje sprzeciw i nie liczy tej nieobecności do licznika.

**Scenariusze alternatywne:**
- **2a. Minęło 48 h:** system nie przyjmuje sprzeciwu.
- **2b. Klient zgłosił już sprzeciw w ciągu ostatnich 6 miesięcy:** system nie przyjmuje sprzeciwu i podaje powód.

**Warunki poprawności:** RB-29.

### WF-27. Licznik nieobecności

**Aktor:** System

**Usprawnienie:** Potwierdzona obecność (v2)

**Opis:** system liczy nieobecności klienta i po przekroczeniu progu wymaga od niego zadatku.

**Scenariusz podstawowy:**
1. System zapisuje nieobecność klienta.
2. System sprawdza liczbę nieobecności z ostatnich 6 miesięcy.
3. Po drugiej nieobecności system włącza wymóg zadatku na 3 miesiące i powiadamia klienta.

**Scenariusze alternatywne:**
- **1a. Klient zgłosił skuteczny sprzeciw:** nieobecność nie jest liczona.
- **3a. Salon wymaga wyższego zadatku:** obowiązuje wyższa kwota.

**Warunki poprawności:** RB-30.

### WF-28. Kod QR salonu

**Aktor:** Właściciel

**Usprawnienie:** Potwierdzona obecność (v2)

**Opis:** właściciel pobiera kod QR swojego salonu i umieszcza go w widocznym miejscu.

### WF-29. Ocena wizyty

**Aktor:** Klient

**Usprawnienie:** Potwierdzona obecność (v2)

**Opis:** klient ocenia wizytę, która się odbyła.

**Warunki poprawności:** RB-32.

### WF-30. Utworzenie konta klienta

**Aktor:** Klient

**Opis:** klient zakłada konto, podając imię i numer telefonu. Konto jest potrzebne do rezerwacji, bo przypisane są do niego wizyty, kupony i licznik nieobecności.

### WF-31. Oznaczenie przygotowania

**Aktor:** Pracownik

**Usprawnienie:** Zaliczka za projekt (v2)

**Opis:** przed wizytą z opłatą za przygotowanie pracownik oznacza, że praca jest wykonana, np. projekt tatuażu jest gotowy. Klient widzi ten status. Pracownik może też oznaczyć wpis na liście oczekujących jako gotowy do przejęcia terminu.

**Warunki poprawności:** RB-11, RB-19.

---

### Reguły biznesowe

| ID | Reguła |
|---|---|
| RB-01 | Wizyta nie może kolidować z inną wizytą tego samego pracownika. |
| RB-02 | Wizyta musi mieścić się w czasie pracy pracownika. |
| RB-03 | Czas trwania wizyty wynika z usługi. |
| RB-04 | Cena wizyty jest ustalana w chwili rezerwacji. Późniejsza zmiana cennika nie ma na nią wpływu. |
| RB-05 | Zasady odwołania obowiązujące wizytę są ustalane w chwili rezerwacji. |
| RB-06 | Czas na decyzję wynosi 15 minut, gdy do wizyty zostało ponad 2 h. Poniżej 2 h oferta idzie do wszystkich bez wyłączności. |
| RB-07 | Klient traci wizytę z powodu braku potwierdzenia tylko wtedy, gdy nie wpłacił zadatku i ktoś inny przyjął ofertę, zanim klient kliknął „Będę”. Zadatek wymagany przez licznik nieobecności (RB-30) nie daje tej ochrony. |
| RB-08 | Przy odwołaniu po czasie zadatek zamienia się w kupon w takiej części, w jakiej zwolniony termin jest zajęty w chwili jego rozpoczęcia: cały termin to cały zadatek, połowa terminu to połowa zadatku. Reszta zostaje u salonu. Liczą się tylko minuty wspólne ze zwolnionym terminem, każda raz, zajęte przez wizyty innych osób z kolejki albo ze zwykłej rezerwacji. Wizyta zastępcza odwołana przez klienta się nie liczy, a odwołana przez salon albo taka, na którą klient nie przyszedł, liczy się nadal. Do tego momentu kupon jest oczekujący i nie można go użyć. |
| RB-09 | Klient może mieć najwyżej 3 aktywne wpisy na listach oczekujących. |
| RB-10 | Ofertę danego zwolnionego terminu może przyjąć tylko jedna osoba. Jeśli jej wizyta zajmie tylko część terminu, reszta wraca do puli. |
| RB-11 | Osoby z listy dostają ofertę według kolejności zapisu, a oferta musi pasować do okna czasowego, pracownika i długości usługi. Przy usłudze wymagającej przygotowania ofertę dostają tylko wpisy, które salon oznaczył jako gotowe do przejęcia. |
| RB-12 | Kupon można wykorzystać tylko w salonie, którego dotyczy, przez 3 miesiące od aktywacji, i tylko na wizytę, która zaczyna się przed jego wygaśnięciem. Niewykorzystana część zostaje na kuponie. Kupon powstały z zadatku opłaconego kuponem zachowuje datę ważności tamtego kuponu. |
| RB-13 | Kuponu nie można wypłacić ani przekazać innej osobie. |
| RB-14 | Kolejność wyników wyszukiwania nie może zależeć od płatności salonu. |
| RB-15 | Abonament wynosi 119 zł netto miesięcznie oraz 25 zł netto za każdego kolejnego pracownika. |
| RB-16 | Gdy wizytę odwołuje salon, klient dostaje pełny zwrot płatności z góry albo przenosi je na nowy termin. Część opłacona kuponem wraca jako kupon z ważnością przedłużoną o 30 dni. |
| RB-17 | Po 3 zignorowanych ofertach z rzędu wpis na liście oczekujących zostaje wyłączony. Ponowny zapis na tę samą listę jest możliwy po 7 dniach. |
| RB-18 | Między 22:00 a 7:00 system nie wysyła ofert, próśb ani przypomnień. Kolejka rusza o 7:00. Prośba „Będę”, która wypada w nocy, wychodzi wcześniej, o 21:00, żeby klient zdążył odwołać za darmo. Drugie przypomnienie i pytanie 2 h przed wizytą system w nocy pomija. Termin zwolniony w nocy można od razu zarezerwować zwykłą rezerwacją. |
| RB-19 | Opłatę za przygotowanie można ustawić tylko przy usługach oznaczonych jako wymagające przygotowania. Zostaje u salonu tylko wtedy, gdy salon oznaczył pracę jako wykonaną przed odwołaniem. W przeciwnym razie wraca do klienta. |
| RB-20 | Przy przełożeniu w darmowym czasie płatności przechodzą na nowy termin. Po czasie zadatek za stary termin jest rozliczany jak przy odwołaniu, klient wpłaca nowy zadatek za nowy termin, a opłata za przygotowanie przechodzi na nowy termin. Wizytę można przełożyć najwyżej 2 razy. |
| RB-21 | Prowizja wynosi 10% ceny pierwszej wizyty z cennika, czyli ceny brutto, którą widzi klient, najmniej 5 zł i najwyżej 30 zł. Kwota prowizji jest netto, a VAT dolicza faktura. Podstawą jest cena z chwili rezerwacji, przed odliczeniem kuponu. |
| RB-22 | Prowizja powstaje tylko wtedy, gdy spełnione są trzy warunki. 1) Klient przeszedł z wyników wyszukiwania prosto do rezerwacji w czasie do 60 minut. Przyjęcie oferty z listy oczekujących tego warunku nie spełnia, a przełożenie wizyty go nie zmienia. 2) Klient jest dla salonu nowy: jego numeru nie zaimportowano do bazy salonu przed rezerwacją i nie miał tam wcześniej odbytej wizyty. 3) Wizyta się odbyła: pracownik oznaczył ją jako odbytą, klient zeskanował kod QR albo system zamknął ją sam (RB-33). |
| RB-23 | Każda prowizja ma zapisany dowód: datę rezerwacji, wyszukiwanie i czas przejścia do rezerwacji. Bez dowodu system nie nalicza prowizji. |
| RB-24 | Właściciel może podważyć prowizję przez 30 dni od jej naliczenia. Gdy wykaże, że klient był już w salonie, wizytą w systemie albo dowodem spoza niego, prowizja jest cofana. |
| RB-25 | Zgłoszenie salonu musi zawierać nazwę, adres, NIP i dane właściciela. NIP i dane właściciela muszą zgadzać się z wpisem w CEIDG albo KRS. |
| RB-26 | Salon jest widoczny w wyszukiwarce i przyjmuje rezerwacje dopiero po zatwierdzeniu przez administratora. |
| RB-27 | Skan kodu QR jest ważny od 30 minut przed planowanym początkiem wizyty do 15 minut po nim i tylko w odległości do 200 m od salonu. System zapisuje wynik sprawdzenia, a nie lokalizację. |
| RB-28 | Skan potwierdza, że wizyta się odbyła. Po skanie nie można oznaczyć nieobecności, a wcześniejsze oznaczenie jest usuwane. Wyjątkiem jest wizyta odwołana przez salon. |
| RB-29 | Klient bez skanu może zgłosić sprzeciw „Byłem” przez 48 h od oznaczenia nieobecności, najwyżej raz na 6 miesięcy. Sprzeciw wyłącza tę nieobecność z licznika, ale nie zwraca zadatku, nie daje prawa do oceny i nie tworzy prowizji. |
| RB-30 | Po 2 nieobecnościach w ciągu 6 miesięcy klient przez 3 miesiące wpłaca przy każdej rezerwacji zadatek w wysokości 20% ceny wizyty albo wyższy, jeśli wymaga go salon. Tego zadatku nie można pokryć kuponem i nie chroni on wizyty przed oddaniem kolejce (RB-07). Salon nie widzi licznika. |
| RB-31 | Pytanie „Nadal będziesz?” system wysyła 2 h przed wizytą, jeśli wizyta powstała wcześniej. |
| RB-32 | Ocenę można wystawić tylko po wizycie, która się odbyła. |
| RB-33 | Wizyta, której pracownik nie oznaczył do 24 h po jej planowanym końcu, jest zamykana jako odbyta. |
| RB-34 | Rozpoczęcie płatności blokuje termin na 5 minut i w tym czasie nikt inny nie może go zająć. Płatność zakończona po tym czasie nie tworzy wizyty i jest automatycznie zwracana. Nową płatność za ofertę można zacząć tylko przed jej wygaśnięciem. |
| RB-35 | Czas darmowego odwołania ustala salon: od 6 do 48 h przed wizytą, domyślnie 24 h. |

---

## 2.2. Wymagania niefunkcjonalne

| ID | Co mierzymy | W jakich warunkach | Jaka wartość | Jak weryfikujemy |
|---|---|---|---|---|
| NF-01 | czas wyznaczenia wolnych terminów dla salonu i usługi na 14 dni | 200 równoczesnych użytkowników | poniżej 500 ms dla 95% zapytań, po stronie serwera | raport percentyli z testu obciążeniowego |
| NF-02 | czas od chwili, gdy ofertę wolno wysłać (poza ciszą nocną), do jej wysłania | 50 odwołań na minutę | poniżej 60 s dla 99% ofert | logi zdarzeń z testu obciążeniowego |
| NF-03 | liczba podwójnych rezerwacji tego samego terminu | 100 równoczesnych prób zajęcia jednego terminu, z oferty i zwykłą rezerwacją, także na nakładające się godziny | 0, powstaje dokładnie 1 wizyta | test współbieżności przy każdym wydaniu |
| NF-04 | dokładność wygaśnięcia oferty | 50 odwołań na minutę | oferta wygasa najpóźniej 30 s po upływie czasu, a gdy trwa płatność, po końcu jej blokady (RB-34) | test automatyczny na zegarze testowym |
| NF-05 | dostępność rezerwacji i odwołań | cały miesiąc, bez zaplanowanych prac | co najmniej 99,9% miesięcznie | monitoring zewnętrzny, raport miesięczny |
| NF-06 | zgodność kuponów z płatnościami | codzienne rozliczenie wszystkich transakcji | 100% kuponów ma zadatek źródłowy, a ich wartość go nie przekracza | automatyczne porównanie kuponów z zadatkami pobranymi przez bramkę |
| NF-07 | liczba kroków rezerwacji od profilu salonu do potwierdzenia: usługa, pracownik, termin, potwierdzenie z płatnością | klient z kontem (WF-30), który pierwszy raz rezerwuje w tym salonie, aplikacja mobilna | najwyżej 4 kroki | test użyteczności na 5 osobach |
| NF-08 | liczba numerów kart i kodów BLIK zapisanych przez system | baza danych i logi całej aplikacji | 0 | przegląd bazy danych i kodu przed wydaniem |
| NF-09 | udział prowizji z zapisanym dowodem | wszystkie prowizje z danego miesiąca | 100% | automatyczny raport miesięczny |
| NF-10 | czas od prośby klienta o usunięcie konta do usunięcia lub anonimizacji jego danych osobowych | każda prośba, poza danymi, które trzeba zachować z powodów prawnych, np. rozliczeń | najwyżej 30 dni | test automatyczny i raport miesięczny |
| NF-11 | liczba równoczesnych użytkowników obsługiwanych bez utraty jakości | ruch rosnący przez 30 minut | 1000 użytkowników, wolne terminy poniżej 1000 ms dla 95% zapytań, najwyżej 0,5% błędnych żądań | raport z testu obciążeniowego |
| NF-12 | pokrycie kodu rezerwacji i rozliczeń testami automatycznymi | każde wydanie | co najmniej 80% | raport pokrycia z automatycznego budowania |
| NF-13 | liczba zapisanych lokalizacji klientów | baza danych i logi po skanach kodu QR | 0 | przegląd bazy danych i logów przed wydaniem |
| NF-14 | czas od skanu kodu QR do potwierdzenia obecności | 200 równoczesnych skanów | poniżej 2 s dla 95% skanów | raport percentyli z testu obciążeniowego |

Wymagania obejmują wszystkie obszary z zadania: wydajność (NF-01, NF-02, NF-04, NF-14), skalowalność (NF-11), ergonomię interfejsu (NF-07), bezpieczeństwo i dane osobowe (NF-08, NF-10, NF-13), niezawodność (NF-03, NF-05, NF-06, NF-09) i standardy jakości (NF-12).

---

## 2.3. Powiązanie wymagań z usprawnieniami

| Usprawnienie | Wersja | Wymagania |
|---|---|---|
| Szybka Zamiana: kolejka | MVP | WF-03, WF-04, WF-05, WF-06 (2c), RB-06, RB-09, RB-10, RB-11, RB-17, RB-18, RB-34, NF-02, NF-03, NF-04 |
| Szybka Zamiana: potwierdzenie „Będę” | MVP | WF-06, RB-07, RB-35 |
| Szybka Zamiana: kupon na kolejną wizytę | MVP | WF-01 (6a), WF-02, WF-07, WF-08, WF-14, WF-15, RB-08, RB-12, RB-13, RB-16, RB-20, NF-06 |
| Szybka Zamiana: Zaliczka za projekt (wariant płatności) | v2 | WF-03 (1a), WF-07, WF-15, WF-17, WF-31, RB-11, RB-19, RB-20 |
| Prowizja z limitem i dowodem | v2 | WF-11 (krok 3), WF-12, WF-13, WF-16, WF-19, RB-14, RB-15, RB-21, RB-22, RB-23, RB-24, NF-09 |
| Potwierdzona obecność | v2 | WF-11 (1b), WF-24, WF-25, WF-26, WF-27, WF-28, WF-29, RB-22, RB-27, RB-28, RB-29, RB-30, RB-31, RB-32, RB-33, NF-13, NF-14 |
