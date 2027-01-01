# Rozdział 5. Harmonogram i ryzyka

> Stan na 01.01.2027. Rozdział wycenia pierwszą wersję aplikacji SlotIn: ile to pracy, ile czasu, ilu ludzi potrzeba i co może pójść nie tak.

<!-- repo -->

## Spis treści

- [5.1. Zakres pierwszej wersji (MVP)](#51-zakres-pierwszej-wersji-mvp)
- [5.2. Metodyka pracy](#52-metodyka-pracy)
- [5.3. Rozmiar systemu](#53-rozmiar-systemu)
- [5.4. Szacowanie COCOMO II](#54-szacowanie-cocomo-ii)
- [5.5. Etapy projektu](#55-etapy-projektu)
- [5.6. Harmonogram](#56-harmonogram)
- [5.7. Ryzyka](#57-ryzyka)

<!-- /repo -->

---

## 5.1. Zakres pierwszej wersji (MVP)

Rozdziały 1–4 opisują cały produkt. Pierwsza wersja (MVP) ma pokazać, że zwolniony termin da się zapełnić z kolejki, a klient może odzyskać zadatek jako kupon. Wchodzą do niej podstawa systemu i Szybka Zamiana.

| W MVP | Przypadki użycia | Pakiety klas |
|---|---|---|
| konta, salon, usługi, grafik, wyszukiwanie | UC-01, UC-02, UC-13, UC-16, UC-19–UC-22, UC-27, UC-29, UC-30 | 1, 2 |
| rezerwacja, odwołanie, przełożenie, przebieg wizyty, powiadomienia | UC-03, UC-04, UC-05, UC-15, UC-17, UC-18 | 3 |
| **Szybka Zamiana:** lista oczekujących, oferty, „Będę”, kupon | UC-06, UC-07, UC-08, UC-09, UC-14 | 4 |

| Poza MVP (wersja 2) | Dlaczego później |
|---|---|
| Prowizja z limitem i dowodem, abonament, import bazy, podważenie prowizji (UC-23, UC-25, UC-26, UC-28) | na starcie salony korzystają za darmo w pilotażu, więc nie ma czego rozliczać |
| Potwierdzona obecność: kod QR, sprzeciw, licznik, ocena (UC-10, UC-11, UC-12, UC-24) | ma sens dopiero razem z prowizją, którą uszczelnia |
| wariant Zaliczka za projekt | dotyczy jednej branży (tatuaż), a pilotaż robimy z fryzjerami i barberami |

<!-- repo -->

Z pakietu 5 do MVP wchodzi tylko `KonfiguracjaSystemu` (UC-30), bo trzyma godziny ciszy nocnej. Salon w pilotażu jest widoczny od razu po zatwierdzeniu, bez abonamentu. Pytanie 2 h przed wizytą (WF-24) i oznaczenie przygotowania (WF-31) należą do wersji 2, choć są częścią UC-08 i UC-18.

Architektura to umożliwia: pakiety 5 i 6 podpinają się do wizyty jako obserwatorzy (ADR-006), więc wersja 2 nie zmienia podstawy.

<!-- /repo -->

---

## 5.2. Metodyka pracy

Pracujemy w Scrumie, w sprintach po 2 tygodnie. Każdy etap daje od razu ekran, logikę i dane jednej funkcji, więc po każdym coś działa i można to pokazać salonom z pilotażu.

---

## 5.3. Rozmiar systemu

Rozmiar liczymy w liniach kodu, który zespół napisze i będzie utrzymywał: aplikacja mobilna, panel web, API, worker i migracje bazy. Nie liczymy bibliotek, kodu wygenerowanego ani komentarzy. Każdy obszar szacujemy w trzech wariantach.

| Obszar | Optymistycznie | Realistycznie | Pesymistycznie |
|---|---|---|---|
| Konta, role i logowanie | 500 | 800 | 1400 |
| Salon, usługi, rejestracja i zatwierdzenie | 700 | 1200 | 2000 |
| Grafik i wyliczanie wolnych terminów | 500 | 900 | 1500 |
| Wyszukiwanie salonów | 300 | 500 | 900 |
| Rezerwacja i lista wizyt | 800 | 1300 | 2200 |
| Odwołanie i przełożenie (klient i salon), przebieg wizyty | 500 | 800 | 1400 |
| Integracja z bramką płatności: zadatek i zwrot | 400 | 700 | 1200 |
| Powiadomienia SMS i push, worker | 400 | 600 | 1000 |
| **Szybka Zamiana** | **1400** | **2400** | **4000** |
| Panel administratora i konfiguracja | 300 | 500 | 900 |
| Szkielet: API, migracje, wspólne typy | 200 | 300 | 500 |
| **Razem [linie kodu]** | **6000** | **10 000** | **17 000** |

Szybka Zamiana to prawie jedna czwarta systemu. Ma najwięcej scenariuszy alternatywnych (wygaśnięcie, odrzucenie, dwie akceptacje naraz, pusta kolejka) i działa w tle, bez udziału użytkownika.

<!-- repo -->

**Przykład rozbicia: Szybka Zamiana (UC-06, 07, 08, 09, 14)**

| Element | Optymistycznie | Realistycznie | Pesymistycznie |
|---|---|---|---|
| Ekrany: zapis na listę, oferta, „Będę”, skutki odwołania, kupon | 300 | 500 | 800 |
| Logika: wybór osoby, czas na decyzję, cisza nocna, kupon | 500 | 900 | 1500 |
| Dane: lista, wpisy, oferty, zwolnione terminy, kupony | 150 | 250 | 400 |
| Integracje: zadania z terminem w workerze, powiadomienia | 200 | 350 | 600 |
| Scenariusze alternatywne: wygaśnięcie, odrzucenie, dwie akceptacje naraz, pusta kolejka | 250 | 400 | 700 |
| **Razem** | **1400** | **2400** | **4000** |

<!-- /repo -->

---

## 5.4. Szacowanie COCOMO II

### Przyjęte parametry

Mnożniki kosztu, których nie ma w tabeli, mają ocenę Nominal (1,00, bez wpływu na koszt).

| Parametr | Ocena | Uzasadnienie |
|---|---|---|
| PREC doświadczenie w podobnych projektach | Low | To pierwszy system rezerwacji zespołu, a kolejki z wyłącznością czasową i kuponu nie budowaliśmy nigdy wcześniej. |
| FLEX swoboda realizacji | High | Zadanie określa tylko obszary systemu, a technologię i proces wybraliśmy sami (ADR-005). |
| RESL rozpoznanie ryzyk | Low | Nie wybraliśmy jeszcze operatora bramki płatności ani dostawcy SMS, a kolejki nie sprawdziliśmy prototypem. |
| TEAM współpraca zespołu | High | Zespół pracuje razem od października 2026 nad rozdziałami 1–4 we wspólnym repozytorium. |
| PMAT dojrzałość procesu | Nominal | Proces jest ustalony (Scrum, code review, testy w CI), ale nie sprawdziliśmy go jeszcze na tym projekcie (wartość 4,68). |
| RELY wymagana niezawodność | High | Błąd w zadatkach lub kuponach to realna strata pieniędzy klienta albo salonu (NF-03, NF-06). |
| CPLX złożoność produktu | High | System sam wykonuje zadania z terminem (wygaszanie ofert, cisza nocna) i musi wykluczyć podwójną rezerwację przy równoczesnych próbach (NF-03, NF-04). |
| APEX doświadczenie w domenie | Low | Zespół nie ma doświadczenia w systemach rezerwacji ani płatnościach online. |
| TOOL narzędzia | High | Jeden język (TypeScript), CI/CD z testami automatycznymi i gotowe biblioteki: BullMQ i SDK bramki płatności. |

AI pasowałoby do parametru TOOL, ale COCOMO II powstało wcześniej i nie ma dla niego wartości. Nie wliczamy go więc do wyniku, a jego wpływ opisujemy osobno w „Wariancie z AI”.

<!-- repo -->

### W kalkulatorze

Kalkulator: [softwarecost.org/tools/COCOMO](https://softwarecost.org/tools/COCOMO).

| Pole | Wpisujemy |
|---|---|
| Size: New, SLOC | 10000 (potem 6000 i 17000) |
| Precedentedness | Low |
| Development Flexibility | High |
| Architecture / Risk Resolution | Low |
| Team Cohesion | High |
| Required Software Reliability | High |
| Product Complexity | High |
| Application Experience | Low |
| Use of Software Tools | High |
| wszystkie pozostałe pola | Nominal |

<!-- /repo -->

### Obliczenie

**Nakład = 2,94 × 10<sup>1,105</sup> × 1,274 ≈ 47,7 osobomiesiąca**

- 2,94 to stała modelu, a 10 to rozmiar w tysiącach linii.
- Wykładnik 1,105 = 0,91 + 0,01 × suma czynników skali (4,96 + 2,03 + 5,65 + 2,19 + 4,68 = 19,51).
- 1,274 to iloczyn mnożników kosztu: 1,10 (RELY) × 1,17 (CPLX) × 1,10 (APEX) × 0,90 (TOOL).

### Wynik

| | Optymistycznie | Realistycznie | Pesymistycznie |
|---|---|---|---|
| Rozmiar [KSLOC] | 6 | **10** | 17 |
| Nakład [osobomiesiące] | 27,1 | **47,7** | 85,8 |
| Nakład [osobotygodnie] = osobomiesiące × 152 h / 40 h | 103,1 | **181,3** | 325,9 |
| Czas trwania [miesiące] | 10,5 | **12,6** | 15,2 |
| Zespół [osoby] = nakład / czas | 2,6 | **3,8** | 5,6 |

Te same parametry wpisane do kalkulatora [softwarecost.org/tools/COCOMO](https://softwarecost.org/tools/COCOMO) dały identyczny nakład i czas we wszystkich trzech wariantach (sprawdzone 01.01.2027).

Osobomiesiąc w COCOMO to 152 godziny pracy, czyli 3,8 tygodnia po 40 godzin. Stąd 47,7 osobomiesiąca to 181,3 osobotygodnia.

Plan opieramy na wariancie realistycznym: 4 osoby i 55 tygodni (12,6 miesiąca). My jesteśmy we dwóch, więc ta sama praca zajęłaby nam ok. 24 miesięcy, dlatego do wyceny przyjmujemy zespół z modelu. Podwojenie zespołu nie skróciłoby projektu o połowę: nowe osoby trzeba wdrożyć, a część etapów i tak musi na siebie czekać.

**Ograniczenie.** Wynik COCOMO obejmuje projektowanie i budowę. Rozpoczęcie projektu i wdrożenie kalkulator podaje osobno: 2,9 i 5,7 osobomiesiąca. Razem wychodzi 56,3 osobomiesiąca, czyli ok. 214 osobotygodni. Cztery osoby przez 55 tygodni dają 220, ale tylko bez urlopów i świąt. Po ich odliczeniu (152 godziny na miesiąc) zostaje ok. 50 osobomiesięcy, czyli brakuje ok. 6. Dlatego 55 tygodni to plan bez rezerwy, a realnie całość z rozpoczęciem i pilotażem może zająć ok. 6 tygodni dłużej. Przy opóźnieniu najpierw odkładamy panel administratora (etap 6), a nie testy.

### Wariant z AI

Uważamy, że z pomocą AI mały, doświadczony zespół mógłby oddać dopracowaną pierwszą wersję w ok. pół roku. To nasza ocena, a nie wynik modelu. Nawet najwyższa ocena narzędzi w COCOMO II (Very High, 0,78 zamiast 0,90) skraca projekt tylko z 12,6 do ok. 12 miesięcy.

Cztery osoby przez pół roku to 104 osobotygodnie. AI musiałoby więc zmniejszyć nakład mniej więcej o połowę, a weryfikacja u operatora płatności i pilotaż w salonach szybsze nie będą. Sprawdzimy to po etapie 3: jeśli skończymy go w 5 tygodni zamiast 10, skracamy resztę planu. Do tego czasu trzymamy się 55 tygodni.

---

## 5.5. Etapy projektu

Zaczynamy od modelu danych, bo trudno go później zmienić, oraz od prototypu kolejki i integracji, których jeszcze nie znamy. Potem budujemy kolejne funkcje, a na końcu testujemy i wdrażamy.

| Etap | Tygodnie | Produkty etapu |
|---|---|---|
| 1. Analiza i projekt | 6 | makiety ekranów, model danych z rozdziału 4, **prototyp kolejki ofert**, wybór bramki płatności i dostawcy SMS |
| 2. Fundament | 5 | repozytorium, CI/CD, baza, konta i role, szkielet API, aplikacji i workera |
| 3. Salon, usługi i grafik | 10 | rejestracja i zatwierdzenie salonu, usługi, grafik, wolne terminy, wyszukiwarka |
| 4. Płatności i powiadomienia | 8 | pobranie i zwrot zadatku przez bramkę, SMS i push, zadania z terminem w workerze |
| 5. Rezerwacja i odwołania | 11 | rezerwacja z zadatkiem, blokada kolizji, odwołanie, przełożenie, odwołanie przez salon, lista wizyt |
| 6. Panel administratora | 8 | uprawnienia, konfiguracja systemu |
| **7. Szybka Zamiana** | **12** | **lista oczekujących, oferty po kolei z czasem na decyzję, cisza nocna, „Będę”, kupon za przejęty termin** |
| 8. Testy i wdrożenie | 11 | testy obciążeniowe (NF-01, NF-02, NF-11), test współbieżności (NF-03), przegląd bezpieczeństwa i RODO (NF-08, NF-10, NF-16), testy akceptacyjne, pilotaż w 3 salonach, wdrożenie |

Etapy trwają łącznie 71 tygodni, ale 4 i 6 biegną równolegle z innymi, więc cały projekt mieści się w 55 tygodniach, tak jak wyszło z COCOMO II.

---

## 5.6. Harmonogram

![Wykres Gantta: pierwsza wersja SlotIn, 55 tygodni](diagramy/gantt.png)

**Ścieżka krytyczna** (ciemnozielone paski): etapy 1 → 2 → 3 → 5 → 7 → 8. Każde opóźnienie na niej przesuwa wdrożenie. Etap 4 ma 2 tygodnie zapasu: jeśli spóźni się o tydzień, nic się nie stanie, a jeśli o trzy, wdrożenie przesunie się o tydzień. Etap 6 ma 15 tygodni zapasu. Szybka Zamiana leży na ścieżce krytycznej, bo zależy od rezerwacji i odwołań. Dlatego jej najtrudniejszą część, kolejkę ofert, sprawdzamy prototypem już w etapie 1.

---

## 5.7. Ryzyka

Poziom = prawdopodobieństwo × wpływ. Każde ryzyko zapisujemy jako przyczyna → zdarzenie → skutek.

<!-- repo -->

| Prawdopodobieństwo \ Wpływ | niski | średni | wysoki |
|---|---|---|---|
| **wysokie** | | | R-01 |
| **średnie** | | R-03, R-04 | R-02, R-06, R-07 |
| **niskie** | | | R-05 |

<!-- /repo -->

| ID | Ryzyko: przyczyna → zdarzenie → skutek | Poziom | Jak je zmniejszamy |
|---|---|---|---|
| **R-01** | **Usprawnienie:** kolejki z wyłącznością czasową nikt w zespole nie budował → błędy przy wygaszaniu ofert i dwóch akceptacjach naraz wychodzą dopiero w etapie 7 → wdrożenie się przesuwa, bo etap leży na ścieżce krytycznej | **wysoki** (prawdop. wysokie, wpływ wysoki) | prototyp kolejki w etapie 1, test współbieżności (NF-03) w CI od pierwszego sprintu etapu 7 |
| **R-02** | **Usprawnienie:** salon traci podwójny zarobek z późnego odwołania → salony wyłączają zadatki, nie chcą kuponów albo wpisują klientów poza systemem, żeby kuponu nie oddać → Szybka Zamiana nie działa i tracimy przewagę nad Booksy | **wysoki** (prawdop. średnie, wpływ wysoki) | pilotaż w 3 salonach w etapie 8, mierzymy % terminów zapełnionych z kolejki i % klientów, którzy wrócili z kuponem, a w wersji 2 prowizja z limitem jako korzyść dla salonu |
| **R-07** | **Usprawnienie:** nowa aplikacja ma mało klientów → lista oczekujących jest pusta i nikt nie dostaje oferty → termin przepada jak dziś, a salon nie widzi korzyści | **wysoki** (prawdop. średnie, wpływ wysoki) | pilotaż z fryzjerami i barberami z jednej okolicy, którzy zapraszają na listę swoich stałych klientów; mierzymy liczbę osób na liście na salon |
| **R-06** | **AI:** kod pisany z pomocą AI trafia do repozytorium bez dokładnego przeglądu (kod generowany przez AI częściej zawiera luki bezpieczeństwa) → podatność w płatnościach lub danych klientów → wyciek danych i kara z RODO | **wysoki** (prawdop. średnie, wpływ wysoki) | obowiązkowe code review, skaner bezpieczeństwa w CI, przegląd bezpieczeństwa w etapie 8; podstawowy harmonogram nie zakłada przyspieszenia przez AI |
| R-03 | Operator bramki płatności weryfikuje firmę 3–4 tygodnie → zadatki nie działają, gdy zaczyna się etap 5 → rezerwacja z zadatkiem się opóźnia | średni (prawdop. średnie, wpływ średni) | wniosek u operatora w 1. tygodniu projektu; przeniesienie: dane kart obsługuje operator (NF-08) |
| R-04 | Dostawca SMS opóźnia wiadomości w godzinach szczytu → oferta dociera po czasie na decyzję (15 min) → termin przechodzi dalej, a klienci tracą zaufanie do kolejki | średni (prawdop. średnie, wpływ średni) | push jako główny kanał, SMS jako zapasowy, test czasu dostarczenia w etapie 4 (NF-02) |
| R-05 | Worker i kolejkę zna dokładnie tylko jedna osoba → jej choroba lub odejście wstrzymuje etap 7 → opóźnienie wdrożenia | średni (prawdop. niskie, wpływ wysoki) | code review każdej zmiany przez drugą osobę, opis działania kolejki w repozytorium |

<!-- repo -->

Źródła ryzyk: usprawnienie z rozdziału 1 (R-01, R-02, R-07), systemy zewnętrzne z rozdziału 3 (R-03, R-04), wymagania niefunkcjonalne z rozdziału 2 (R-01, R-04, R-06) i parametry COCOMO: PREC, RESL i mały zespół (R-01, R-05).

<!-- /repo -->
