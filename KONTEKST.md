# Kontekst projektu w pigułce

> Stan na 01.01.2027. Plik roboczy: skrót projektu, ustalenia i plan.

## Projekt

- Przedmiot: Inżynieria Oprogramowania, WSEI 2026/27. **Zespół: 2 osoby.** **Prezentacja 16.01.2027, 5 minut** (wymagania niżej). **Oddanie projektu 21.01.2027.**
- Produkt: **SlotIn**, slogan „Żaden termin nie przepada”. Marketplace rezerwacji wizyt (fryzjer, barber, kosmetyczka, fizjo, groomer, tatuaż), wzorzec: Booksy. Tylko Polska.
- **Wspólna myśl:** o pieniądzach w sporze decyduje to, co zapisał system (przejęty termin → kupon, droga z wyszukiwarki → prowizja, skan QR → obecność), a nie jedno kliknięcie jednej strony.

## Trzy usprawnienia

| Usprawnienie | Jak działa w jednym zdaniu | Kluczowe liczby |
|---|---|---|
| **Szybka Zamiana** (główne) | „Będę” przed końcem darmowego odwołania; zwolniony termin dostaje po kolei jedna osoba z listy oczekujących; jeśli ktoś przejmie termin po późnym odwołaniu, odwołujący dostaje kupon za zajętą część terminu (cały termin = cały zadatek) | wyłączność 15 min (>2 h do wizyty), <2 h: wszyscy naraz; cisza nocna 22–7; „Będę” 3 h przed końcem darmowego odwołania (salon ustala 6–48 h, domyślnie 24 h); kupon proporcjonalny do zajętej części terminu, ważny 3 mies.; blokada na płatność 5 min; max 3 wpisy na klienta |
| wariant: Zaliczka za projekt | płatność z góry = opłata za przygotowanie (zostaje u salonu) + zadatek za termin (może stać się kuponem) | tylko usługi z pracą przed wizytą, np. tatuaż |
| **Prowizja z limitem i dowodem** | prowizja tylko za nowego klienta z naszej wyszukiwarki, z zapisanym dowodem drogi; salon może ją podważyć | 10% ceny, min 5 zł, max 30 zł; abonament 119 zł + 25 zł/pracownik; podważenie do 30 dni |
| **Potwierdzona obecność** | pytanie 2 h przed, skan QR w salonie wygrywa z „nieobecny”, sprzeciw „Byłem”, licznik nieobecności | skan od −30 do +15 min, do 200 m; 2 nieobecności/6 mies. → zadatek 20% przez 3 mies. |

## Co pomijamy (rozdz. 1.6)

Szczegóły płatności (bramka zewnętrzna: tylko „pobierz/zwróć”), faktury, POS/magazyn/raporty, marketing i lojalność, social media, moderacja opinii, wiele krajów, szczegóły prawne.

## Rozmiar systemu (ważne do COCOMO)

| Element | Liczba | Gdzie |
|---|---|---|
| Aktorzy | 6: Klient, Pracownik, Właściciel, Administrator, Bramka płatności, Dostawca powiadomień | rozdz. 2 i 3 |
| Wymagania funkcjonalne | WF-01 … WF-31 | rozdz. 2.1 |
| Reguły biznesowe | RB-01 … RB-35 | rozdz. 2.1 |
| Wymagania niefunkcjonalne | NF-01 … NF-16 | rozdz. 2.2 |
| Przypadki użycia | UC-01 … UC-30, 6 diagramów + mapa | rozdz. 3 |
| Diagramy aktywności | 3.2a rezerwacja, 3.2b odwołanie + Szybka Zamiana | rozdz. 3 |
| Klasy | 41 klas i interfejsów, 13 enumów, 6 pakietów | rozdz. 4 |
| Decyzje architektoniczne | ADR-001 … ADR-006 | `docs/adr` |

**Pakiety (= naturalne moduły i etapy):**
1. Konta i role · 2. Salon · 3. Rezerwacje i płatności. To podstawa, która nie zna usprawnień.
4. Szybka Zamiana · 5. Prowizja i abonament · 6. Potwierdzona obecność. To usprawnienia, które podpinają się przez Observer (`ObserwatorWizyty`, ADR-006).

**UC wg obszarów:**
- konto i wyszukiwanie: UC-01, 02, 13
- rezerwacja: UC-03, 09
- odwołanie i przełożenie: UC-04, 05, 17
- Szybka Zamiana: UC-06, 07, 08, 14
- powiadomienia: UC-15
- grafik i praca salonu: UC-16, 18
- uruchomienie salonu: UC-19–24
- obecność i ocena: UC-10, 11, 12
- rozliczenia i admin: UC-25–30

## Technologia (ADR-005)

TypeScript wszędzie. Aplikacja mobilna w React Native (klient), web w React (salon i admin), API i worker w Node.js, baza PostgreSQL (blokada wiersza daje NF-03), kolejka Redis + BullMQ (oferty, wygaszanie, przypomnienia, cisza nocna, abonament). Bramka płatności i SMS/push są zewnętrzne, za interfejsami.

## WNF, które generują pracę w harmonogramie

- **Wydajność i obciążenie:** NF-01 (wolne terminy <500 ms p95), NF-02 (oferta <60 s), NF-11 (1000 użytkowników), NF-14 (skan QR <2 s). Potrzebny test obciążeniowy.
- **Współbieżność:** NF-03 (0 podwójnych rezerwacji przy 100 równoczesnych próbach), NF-04 (wygaśnięcie oferty ≤30 s). Potrzebny test współbieżności.
- **Dane i RODO:** NF-08 (0 zapisanych kart), NF-10 (usunięcie danych ≤30 dni), NF-13 (0 zapisanych lokalizacji). Potrzebny przegląd bezpieczeństwa.
- **Pieniądze:** NF-06 (kupony 100% zgodne z bramką), NF-09 (100% prowizji z dowodem).
- **Jakość:** NF-12 (80% pokrycia testami dla rezerwacji i rozliczeń).

## Konwencje pisania

- Po polsku, prostym językiem, z przykładami. Rozdziały 5 i 6 piszemy zwięźle: tabele zamiast opisów, bez szczegółów na poziomie rozdziału 2.
- Usprawnienie musi być widoczne w każdym rozdziale (w rozdz. 5: osobny etap + ryzyko).
- Po rozdziale: status w `README.md`, tabela zgodności w `docs/wymagania_projektu.md`, slajdy 16–17 prezentacji.
- Commity: polskie opisy, bez wzmianki o Claude, push na `main`.

## Gdzie jesteśmy (stan na 18.12.2026)

| Rozdział | Status |
|---|---|
| 1–5 | ✅ gotowe, po przeglądach (Opus, Gemini, Codex; raporty lokalnie w `research/`) |
| 6. Wzorce i testy | ✅ napisany 18.12 (Observer i Strategy; State odrzucony z uzasadnieniem; piramida 70/20/10) |
| 7. Prezentacja | roboczy szkic: 12 slajdów + 15 zapasowych (PDF), **do przebudowy razem z użytkownikiem** (plan niżej) |

**Zmiany reguł (01.01.2027, po pięciu niezależnych recenzjach, zaakceptowane przez użytkownika):** kupon proporcjonalny zamiast progu 50% (RB-08), „Będę” liczone od darmowego odwołania (WF-06, RB-35), blokada 5 min na płatność i zwrot spóźnionej wpłaty (RB-34), zastępca odwołany przez salon nadal się liczy, składowe klas przywrócone na diagramach, wzorzec State usunięty, ryzyko R-07 (pusta lista na starcie), wymagania oznaczone MVP/v2. Ma pierwszeństwo przed opisem z 18.12 poniżej.

**Zmiany reguł po przeglądach (18.12):** jeden czas na decyzję (15 min, poniżej 2 h do wszystkich), cisza nocna 22–7 bez wyjątku z początkiem kolejki o 21:00, kupon jest oczekujący i aktywuje się w chwili rozpoczęcia terminu, jeśli wizyty zastępcze nadal pokrywają co najmniej połowę (RB-08, WF-07). Reszta pozostaje jako „wersja 2” bez przenumerowywania ID.

## Wymagania prezentacji (od prowadzącego, 19.12)

- **16 stycznia: każdy zespół prezentuje projekt w 5 minut.**
- Tematem jest **nasze usprawnienie**: jaki problem użytkownika rozwiązuje i jak działa.
- Druga część: **wyzwania, które przy nim widzimy**: techniczne, biznesowe i ryzyka (z rozdziału 5).
- **Termin oddania projektu: 21 stycznia.**

**Decyzja (19.12): rozdzielamy prezentację od projektu.** Szczegółowa, pełna wersja (trzy usprawnienia, wszystkie diagramy, wzorce, COCOMO, harmonogram) idzie do projektu. Prezentacja jest krótka i skupia się wyłącznie na jednym usprawnieniu (SlotIn) i na tym, żeby je dobrze pokazać (problem → jak działa → wyzwania i ryzyka). Reszta zostaje w slajdach zapasowych/projekcie. Wcześniejszy cel 10–12 min jest nieaktualny.

## Plan na dalej: wspólna przebudowa i nauka (ustalone 18.12)

Rozdziały 1–6 i szkic prezentacji są skończone. Zostaje przejść przez całość razem z użytkownikiem, tak żeby on wszystko rozumiał, bo uczy się trudniejszych slajdów, a kolega (mało zaangażowany) ma krótki, prosty początek.

1. **Po kolei, od rozdziału 1 i od wymagań.** Zaczynamy od tego, co najważniejsze. Przy każdym rozdziale lekko poprawiamy projekt, jeśli coś jest niejasne lub za ciężkie.
2. **Slajdy powstają razem ze skryptem i tłumaczeniem.** Dla każdego slajdu: (a) treść na slajdzie, (b) tekst do mówienia, prosty i krótki, (c) wyjaśnienie dla użytkownika „dlaczego tak i co to znaczy” oraz możliwe pytania prowadzącego.
3. **Przebudowujemy całą prezentację i mocno ją przycinamy do 5 minut** (patrz „Wymagania prezentacji”). Obecne 12 slajdów to materiał wyjściowy. Zasada: jedna rzecz na slajdzie, kolega mówi krótki początek i dwa zdania na końcu.
4. Po każdym rozdziale: aktualizacja `plan_i_skrypt.md`, `index.html` i PDF (Playwright z `preferCSSPageSize`, 1920×1080).

**Ustalenia z 01.01.2027:** idziemy etapami, powoli, od rozdziału 1 do 6. W każdym etapie: (1) proste wytłumaczenie użytkownikowi, (2) slajd i scenariusz do prezentacji, jeśli rozdział coś do niej wnosi, (3) szkic tej części finalnego dokumentu. Prezentacja dostaje nowy wygląd i szablon. Kolega potrzebuje bardzo prostych slajdów, scenariusza łatwego do czytania na głos i krótkiego wprowadzenia w projekt. Obecne 12 slajdów, `plan_i_skrypt.md` i `Zwolnione.pdf` są **nieaktualne** (stare reguły i czas), nie poprawiamy ich, tylko zastępujemy.

**Jak tłumaczyć rozdziały (prośba użytkownika, 01.01.2027):** tak, jakby słyszał o projekcie pierwszy raz. Przy każdym rozdziale: pojęcia od zera, konkretny przykład z godzinami i kwotami, uzasadnienie decyzji, które wymagania prowadzącego to spełnia i co z tego warto powiedzieć na prezentacji.

**Nowa prezentacja, w toku (01.01.2027):** wybrany wygląd „Grafik” (biel, zieleń, bloki kalendarza, oś czasu). Robocze 7 slajdów: `docs/prezentacja/slajdy.html`, PDF: `SlotIn.pdf`, tekst: `scenariusz.md`, skrót dla drugiej osoby: `wprowadzenie.md`. Podgląd: `python3 -m http.server 4321 --bind 127.0.0.1 -d docs/prezentacja`. Slajdy dopracowujemy po kolei. Prowizja i potwierdzona obecność **muszą** być wspomniane, krócej niż Szybka Zamiana (zmienia decyzję z 19.12). Teksty: naturalnie, bez „dzień dobry”, formułek, oczywistości, słowniczków i sekcji pytań z sali.

**Rytm pracy nad rozdziałami (uzgodniony 01.01.2027, nie wyprzedzać kroków):**
1. Tłumaczenie rozdziału od zera na przykładach.
2. Kilka pytań do użytkownika, żeby sprawdzić, czy rozumie. Czekamy na odpowiedzi.
3. Wspólna decyzja, czy coś z rozdziału trafia do prezentacji. Domyślnie nie: zostaje 7 slajdów, na końcu tylko szlif.
4. Ta część PDF-a do oddania: studencka praca z punktami po kolei, ładnie sformatowana i przyjemna do czytania.

Może później: interaktywna wersja HTML dla prowadzącego, decyzja po złożeniu PDF-a. Rozdział 1: kroki 1–4 zrobione 01.01.2027, wygląd PDF-a zaakceptowany, rozdział skrócony do 6 stron + tytułowa i po humanizerze. Rozdział 2: kroki 1–4 zrobione 01.01.2027 (bez zmian w slajdach), przebudowane po uwagach: najpierw szeroko funkcje z usprawnień, podstawa w tabeli, doszło NF-15 (dostępność). Rozdział 3: gotowy w PDF-ie (s. 18–25), zaakceptowany. Rozdział 4: w PDF-ie (mapa pakietów, `cd_4_skrot`, `cd_5_skrot`; pełne diagramy i szczegółowe opisy tylko w repo i folderze). Rozdział 4 zaakceptowany. Rozdział 5: w PDF-ie (s. 31–35), zaakceptowany. „Z AI pierwsza wersja w pół roku” to osobny wariant w 5.4, podstawą zostaje COCOMO (55 tygodni). Zdanie o czasie jest w scenariuszu slajdu 7. Rozdział 6: w PDF-ie, czeka na przejrzenie. Wszystkie rozdziały są w PDF-ie. Następnie: spis treści, numery albumów, dopracowanie slajdów i próba. Kacper myli jeszcze Observer i Strategy, wrócić do nich przy powtórce. Uwaga: za szeroki element w HTML-u pomniejsza cały PDF.

**Wygląd diagramów (od 01.01.2027):** paleta z PDF-a w `styl.py`, zielone pole = usprawnienie, mały pełny romb = połączenie dróg, `phases` = pasek faz po lewej. Przerobiony wzór: `ad_2_szybka_zamiana`. Wygląd zaakceptowany, rozdział 3 przerobiony. **W PDF-ie tylko mapa i diagramy z usprawnieniami**, reszta w folderze `diagramy/rozdzial-N` w paczce `docs/oddanie/SlotIn-projekt.zip` (składa ją `zloz.py`, nie jest w gicie); tak samo robimy w rozdziale 4. `diagramy-A4.pdf` ma jeszcze stare kolory.

**Zasada objętości PDF-a (prośba użytkownika, 01.01.2027):** to, co wynika z naszych usprawnień, opisujemy szeroko i na początku, resztę krótko, tyle, żeby spełnić wymagania zadania. Dotyczy też diagramów w rozdziałach 3 i 4. Źródła ze wszystkich rozdziałów są wspólne, na końcu dokumentu.

**Pomysł na później:** wersja interaktywna HTML z wymaganiami w zwijanych kartach, zakładkami i filtrem „tylko nowości”.

**Ustalenia z rozdziału 1:** za klienta z Instagrama nadal nie ma prowizji (system opłaca abonament). Nie dokładamy slajdu, doszło jedno zdanie w scenariuszu przy slajdzie 3.

**PDF do oddania:** `docs/oddanie/SlotIn-projekt.pdf`, składany z plików `.md` przez `docs/oddanie/zloz.py` (komenda w pliku). Kolejny rozdział dopisuje się do listy `ROZDZIALY`. Rysunki wstawia znacznik `<!-- rysunek: nazwa -->`, a fragment między `<!-- repo -->` i `<!-- /repo -->` nie trafia do PDF-a. Autorzy: Kacper Adamczyk i Jakub Minorczyk. Na stronie tytułowej brakuje tylko numerów albumu (użytkownik poda później); prowadzącego nie wpisujemy.

**Zasady dla PDF-a:** rozdziały zwięzłe, tekst przez humanizer, wprost piszemy, co zrobiło AI i co faktycznie sprawdzono. Booksy oficjalnie nie nalicza Boost za Instagram i link salonu (sprawdzone 01.01.2027), więc przewagą SlotIn jest dowód, a nie sam brak tej prowizji. Spis treści jest (numery stron liczy `zloz.py`).

**Recenzja agy (01.01.2027):** przejrzało prezentację, zgodność z wymaganiami i rozdziały 2, 4–6 (ta ostatnia część urwana pod koniec). Przegląd spójności rozdziałów 1–3 trzy razy przekroczył limit czasu, więc go nie ma. Poprawione: przypomnienie o wizycie (WF-06 1a), COCOMO bez rezerwy (brakuje ok. 6 osobomiesięcy, ok. 6 tygodni), PMAT, granica 2 h, pseudokod. Za zgodą użytkownika wprowadzone też: poprawki slajdów 1–7 i scenariusza (ok. 4:25, Jakub ma krótszą część jako osoba 1), NF-16 (dane klientów tylko w ich salonie), logowanie kodem SMS i usunięcie konta w WF-30. Zostało: numery albumów na stronie tytułowej, próba na głos.

**Forma oddania:** zadanie mówi tylko „oddanie dokumentu”, bez formatu i kanału. Zakładamy jeden PDF ze stroną tytułową i rozdziałami 1–6; potwierdzić u prowadzącego.

**Otwarte zadania:**
0. ✅ Nazwa wybrana 01.01.2027: **SlotIn** (wcześniej „Zwolnione”), slogan bez zmian. Podmieniona w dokumentach i diagramach; stara została tylko w nieaktualnej prezentacji, którą zastępujemy.
1. (zrobione 01.01.2027) Kalkulator COCOMO potwierdził wyniki z punktu 5.4 dla 6, 10 i 17 KSLOC.
2. Sprawdzić na GitHubie, czy wykres Gantta (Mermaid, 5.6) się renderuje.
3. Zapytać prowadzącego o szacowanie samego MVP i podział diagramów z rozdz. 3 i 4.
4. Próba prezentacji ze stoperem (cel 4:30–5:00 min); osoba 1 uczy się swojego początku i końcówki.
5. Po zmianach tekstów przepuścić je ponownie przez humanizer (pierwszy przebieg 18.12 zrobiony, zmian było mało).
6. Prezentacja 16.01.2027, oddanie projektu 21.01.2027.
