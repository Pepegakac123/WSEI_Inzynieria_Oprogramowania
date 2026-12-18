# Product

<!-- impeccable:product-schema 1 -->

## Platform

web

## Stack

Delegated: statyczny HTML/CSS (slajdy 16:9), eksport do PDF przez Playwright/Chromium. Pokaz z PDF na komputerze w sali, więc bez animacji i bez zależności od sieci.

## Users

Prowadzący zajęcia z Inżynierii Oprogramowania (WSEI, 2026/27) i grupa studentów, którzy oglądają prezentację projektu semestralnego na rzutniku 16.01.2027. Prowadzący ocenia, czy dokument spełnia wymagania zadania projektowego (rozdziały 1–6) i czy usprawnienie jest widoczne we wszystkich rozdziałach.

## Product Purpose

Zwolnione to projekt (nie wdrożony produkt) marketplace'u rezerwacji wizyt u fryzjerów, barberów, kosmetyczek, fizjoterapeutów, groomerów i tatuażystów, z Booksy jako punktem odniesienia. Prezentacja ma w 10–12 minut pokazać problem, trzy usprawnienia i to, że przechodzą spójnie przez wymagania, UML, model klas, harmonogram i testy. Sukces: prowadzący widzi spełnione wymagania bez czytania całego dokumentu, a słuchacz po wyjściu potrafi opowiedzieć historię Kamila i odwołanej wizyty.

## Positioning

„Żaden termin nie przepada.” Zwolniony termin trafia po kolei do jednej osoby z listy oczekujących, a odwołujący po czasie dostaje kupon o wartości zadatku, jeśli ktoś przejmie termin. Do tego prowizja za nowego klienta najwyżej 30 zł z widocznym dowodem źródła i potwierdzona obecność przez skan kodu QR. Teza spinająca: każde usprawnienie zastępuje jednostronną decyzję o pieniądzach dowodem zapisanym w systemie (przejęty termin, droga z wyszukiwarki, skan kodu). Zaliczka za projekt to wariant płatności w Szybkiej Zamianie, nie czwarte usprawnienie. Zespół nie twierdzi, że wymyślił kolejkę: nowe jest połączenie kolejki, potwierdzenia „Będę” i kuponu.

## Operating Context

Projekt powstaje rozdziałami według harmonogramu zajęć: 1. Analiza i usprawnienia, 2. Wymagania, 3. Przypadki użycia i diagram aktywności, 4. Diagram klas (+ C4, ADR), 5. Harmonogram i ryzyka (COCOMO II, Gantt), 6. Wzorce i testowanie. Wszystkie sześć rozdziałów jest napisanych. Prezentują 2 osoby. Treść slajdów i skrypt: `docs/prezentacja/plan_i_skrypt.md`.

## Capabilities and Constraints

- Prezentacja oglądana na rzutniku w sali: duże fonty, wysoki kontrast, czytelność z końca sali.
- Slajd nie przytłacza: jedna rzecz do zapamiętania na slajd, szczegóły w mowie i na slajdach zapasowych.
- Diagramy UML pochodzą z własnych generatorów (`docs/diagramy/*.py`), są czarno-białe z szarym tłem dla elementów usprawnienia. Na slajd idą wycinki albo wersje z większą czcionką.
- Język: polski.

## Brand Commitments

Nazwa robocza **Zwolnione**, slogan „Żaden termin nie przepada”. Konwencja z diagramów: szare tło oznacza element wynikający z usprawnienia.

## Evidence on Hand

- Analiza 509 opinii (App Store, Google Play, Trustpilot) i ok. 6 wątków z Reddita: `research/`, rozdział 1.
- 31 WF, 33 reguły biznesowe, 14 NF z liczbami: `docs/02_wymagania.md`.
- 30 przypadków użycia, mapa + 6 diagramów, 2 diagramy aktywności: `docs/diagramy/uc_*.png`, `ad_*.png`.
- 38 klas i interfejsów, 13 enumów, 6 diagramów klas bez cyklu zależności pakietów (Observer), C4 poziom 1–2, 6 ADR: `docs/diagramy/cd_*.png`, `c4_*.png`, `docs/adr/`.
- Przykłady liczbowe: Kamil (30 zł zadatku → kupon), Ania (prowizja 30 zł zamiast 105–135 zł), Ola (tatuaż 200 + 100 zł).
- Brak: prawdziwych użytkowników, wdrożenia, ekranów aplikacji. Stawki abonamentu i prowizji to założenia zespołu. Nie wolno pokazywać wymyślonych ekranów jako istniejącej aplikacji ani wymyślonych wyników badań.

## Product Principles

1. Uczciwość: mówimy, czego nie rozwiązujemy i co jest założeniem.
2. Jedna historia zamiast spisu rozdziałów: przypadek Kamila prowadzi przez cały projekt.
3. Spójność jest dowodem: usprawnienie widać od problemu po test.
4. Obie strony zyskują: żadne usprawnienie nie zabiera pieniędzy jednej stronie, żeby dać drugiej.
