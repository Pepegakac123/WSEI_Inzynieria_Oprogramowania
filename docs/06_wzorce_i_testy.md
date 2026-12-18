# Rozdział 6. Wzorce projektowe i strategia testowania

> Stan na 18.12.2026. Rozdział dotyczy MVP: podstawy systemu i Szybkiej Zamiany. Wzorce wynikają z konkretnych funkcji z rozdziałów 2–4, a testy sprawdzają wymagania niefunkcjonalne z liczbami (NF-01 do NF-14).

## Spis treści

- [6.1. Wzorce projektowe](#61-wzorce-projektowe)
- [6.2. Strategia testowania](#62-strategia-testowania)

---

## 6.1. Wzorce projektowe

Wybraliśmy trzy wzorce. Każdy rozwiązuje problem, który wystąpił w naszym modelu, a nie jest dodany „dla ozdoby”.

| Wzorzec | Funkcja systemu, z której wynika | Gdzie w modelu |
|---|---|---|
| **Observer** | po każdej zmianie wizyty kolejka musi się o tym dowiedzieć (WF-01 6a, WF-02, WF-04, WF-07) | `Wizyta`, `ObserwatorWizyty`, `ListaOczekujacych` ([ADR-006](adr/006-zdarzenia-wizyty.md)) |
| **State** | oferta i kupon mają cykl życia, a niedozwolone przejście oznacza błąd w pieniądzach (WF-05, WF-07, RB-08, RB-10) | `OfertaTerminu`, `Kupon` |
| **Strategy** | sposób wysyłki oferty zależy od czasu do wizyty (RB-06) | `ZwolnionyTermin.zaproponujKolejnej()` |

### Observer: wizyta powiadamia kolejkę

**Po co.** Gdy klient odwołuje wizytę (WF-02), termin ma trafić do kolejki. Gdy ktoś inny zwykłą rezerwacją zajmie termin oddany do puli (WF-01 6a), kolejka musi to policzyć do kuponu. `Wizyta` nie powinna znać kolejki, bo wtedy podstawa zależałaby od usprawnienia.

```
interface ObserwatorWizyty:
    poZmianie(wizyta, zdarzenie)

class Wizyta:
    obserwatorzy: ObserwatorWizyty[]

    zmienStatus(nowyStatus, zdarzenie):
        this.status = nowyStatus
        dla każdego o w obserwatorzy:
            o.poZmianie(this, zdarzenie)          // Wizyta nie wie, kto słucha

class ListaOczekujacych implements ObserwatorWizyty:
    poZmianie(wizyta, zdarzenie):
        jeśli zdarzenie == ODWOLANA_PRZEZ_KLIENTA:
            termin = zwolnijTermin(wizyta)
            termin.zaproponujKolejnej(teraz())     // WF-04
        jeśli zdarzenie == UTWORZONA:
            termin = zwolnionyTerminPokrywajacy(wizyta)
            jeśli termin != null: termin.zarejestrujWizyte(wizyta)   // RB-08
```

**Bez wzorca.** `Wizyta.odwolaj()` wołałaby wprost `ListaOczekujacych`, a `Klient.zarezerwuj()` znałaby `ZwolnionyTermin`. Pakiet rezerwacji zależałby od pakietu Szybkiej Zamiany, a ten od niego, czyli powstałby cykl zależności. Każde nowe usprawnienie (prowizja, licznik nieobecności) wymagałoby zmiany w `Wizyta`. Z wzorcem to usprawnienie dodaje się jako kolejnego obserwatora, a pakiety 1–3 się nie zmieniają.

### State: cykl życia oferty i kuponu

**Po co.** Oferta może być przyjęta tylko wtedy, gdy jest wysłana i nie wygasła (WF-05 1a). Dwa jednoczesne kliknięcia nie mogą dać dwóch wizyt (RB-10). Kupon nie może zostać użyty, zanim się aktywuje, ani po wygaśnięciu (RB-08, RB-12). Dopuszczalne przejścia to reguły pieniężne, więc muszą być w jednym miejscu.

| Obiekt | Stany | Dozwolone przejścia |
|---|---|---|
| `OfertaTerminu` | WYSLANA, PRZYJETA, ODRZUCONA, WYGASLA | z WYSLANA do każdego z pozostałych trzech; z pozostałych nigdzie |
| `Kupon` | OCZEKUJACY, AKTYWNY, WYKORZYSTANY, WYGASLY | OCZEKUJACY → AKTYWNY (początek terminu, pokrycie ≥ połowa) albo znika; AKTYWNY → WYKORZYSTANY albo WYGASLY |

```
interface StanOferty:
    przyjmij(oferta): Wizyta
    odrzuc(oferta)
    wygas(oferta)

class Wyslana implements StanOferty:
    przyjmij(oferta):
        jeśli teraz() > oferta.wygasa: rzuć "Oferta wygasła"            // WF-05, 1a
        wizyta = oferta.termin.przejmij(oferta.wpis)                    // RB-10: błąd, gdy zajęty
        oferta.stan = Przyjeta
        zwróć wizyta
    odrzuc(oferta): oferta.stan = Odrzucona; oferta.termin.zaproponujKolejnej()
    wygas(oferta):  oferta.stan = Wygasla;   oferta.termin.zaproponujKolejnej()

class Przyjeta implements StanOferty:        // Odrzucona i Wygasla działają tak samo
    przyjmij(oferta): rzuć "Oferta nie jest już aktualna"
    odrzuc(oferta):   rzuć "Oferta nie jest już aktualna"
    wygas(oferta):    nic                    // spóźnione zadanie z kolejki jest bezpieczne
```

**Bez wzorca.** Każda metoda `OfertaTerminu` miałaby własny łańcuch `if (status == ...)`. Dodanie czwartego stanu, np. „wstrzymana w nocy”, wymagałoby przejrzenia wszystkich metod, a pominięty warunek oznaczałby podwójne przyjęcie albo kupon za nieaktualną ofertę. Spóźnione zadanie wygaszenia z kolejki Redis nie jest wtedy bezpieczne.

W kodzie z rozdziału 4.4 stan jest jeszcze polem `status` z enumem. Wzorzec State stosujemy dopiero wtedy, gdy warunków przybywa. W MVP wystarczy enum z jedną tabelą przejść, a obiekty stanów to kierunek rozwoju.

### Strategy: sposób wysyłki oferty

**Po co.** Oferta idzie do jednej osoby z 15 minutami na decyzję, gdy do wizyty zostało ponad 2 h, a do wszystkich naraz, gdy mniej (RB-06). Obie zasady mają ten sam cel (zapełnić termin), ale inny sposób działania.

```
interface StrategiaOferty:
    wyslij(termin, lista)

class JednaOsobaPoKolei implements StrategiaOferty:
    wyslij(termin, lista):
        wpis = lista.kolejnyPasujacy(termin)
        jeśli wpis == null: termin.wrocDoPuli(); zwróć
        oferta = nowaOferta(wpis, termin, wygasa = teraz() + 15 min, wylaczna = true)
        powiadom(wpis.klient, oferta)

class WszyscyNaraz implements StrategiaOferty:
    wyslij(termin, lista):
        dla każdego wpis w lista.wszyscyPasujacy(termin):
            powiadom(wpis.klient, nowaOferta(wpis, termin, wylaczna = false))   // wygrywa pierwszy

ZwolnionyTermin.zaproponujKolejnej(teraz):
    strategia = (poczatek - teraz > 2 h) ? JednaOsobaPoKolei : WszyscyNaraz
    strategia.wyslij(this, listaSalonu)
```

**Bez wzorca.** `zaproponujKolejnej()` zawierałaby jeden długi `if` z obiema ścieżkami i mieszała wybór zasady z jej wykonaniem. Nowa zasada (np. kolejność według lojalności) oznaczałaby zmianę metody, którą testują dwie grupy testów. Z wzorcem nowa zasada to nowa klasa, a test każdej zasady jest osobny.

### Wpływ na strukturę systemu

| Wzorzec | Zyskujemy | Płacimy |
|---|---|---|
| Observer | pakiety 1–3 nie znają usprawnień, brak cyklu zależności | kolejność obserwatorów nie może mieć znaczenia (ADR-006); trudniej śledzić przepływ w debugerze |
| State | reguły przejść w jednym miejscu, bezpieczne spóźnione zadania | więcej klas przy pełnej wersji z obiektami stanów |
| Strategy | nowa zasada oferty bez ruszania starych | dodatkowy interfejs dla dwóch dziś istniejących zasad |

---

## 6.2. Strategia testowania

### Piramida testów

```
            /\
           /e2e\            ok. 10%   kilka scenariuszy, całość aplikacji
          /------\
         /integra-\         ok. 20%   moduł + prawdziwa baza i kolejka
        /  cyjne   \
       /------------\
      /  jednostkowe \      ok. 70%   reguły biznesowe bez bazy i sieci
     /----------------\
```

Najwięcej testów jest na dole, bo reguły (RB-06, RB-08, RB-10, RB-12) są w klasach domenowych, a te testuje się szybko i tanio. Testy na górze są wolne i kruche, więc jest ich mało i sprawdzają tylko najważniejsze ścieżki.

| Poziom | Udział | Zakres | Narzędzie | Kryterium akceptacji |
|---|---|---|---|---|
| Jednostkowe | ok. 70% | klasy domenowe: `ZwolnionyTermin`, `OfertaTerminu`, `Kupon`, `Wizyta`, `ZasadyOdwolan`; bez bazy, z zegarem testowym | Vitest | wszystkie zielone; pokrycie rezerwacji i rozliczeń co najmniej 80% (NF-12) |
| Integracyjne | ok. 20% | API + PostgreSQL + Redis (BullMQ) w kontenerach; współbieżność, kolejka, bramka płatności jako atrapa | Vitest + Supertest + Testcontainers; k6 do obciążenia | NF-03: 0 podwójnych rezerwacji w 100 równoczesnych próbach; NF-04: wygaszenie do 30 s; NF-01, NF-02, NF-11 z raportów k6 |
| e2e | ok. 10% | pełna ścieżka przez ekrany: rezerwacja, odwołanie, oferta, kupon | Playwright (web salon i admin); aplikacja mobilna klienta: Maestro | scenariusze Kamila i salonu przechodzą na środowisku testowym przed każdym wydaniem |

### Co pokrywają testy integracyjne i e2e

| Element systemu | Integracyjne | e2e |
|---|---|---|
| Blokada terminu przy równoczesnych próbach (RB-10, NF-03) | tak, 100 równoległych żądań na prawdziwej bazie | nie, za wolne |
| Wygaszanie ofert i cisza nocna w kolejce (RB-06, RB-18, NF-04) | tak, Redis z zegarem testowym | nie |
| Zadatek i zwrot przez bramkę (WF-01, WF-02) | tak, z atrapą bramki | jedna ścieżka z sandboxem operatora |
| Wyszukiwanie wolnych terminów (NF-01) | tak, test obciążeniowy | nie |
| Odwołanie → oferta → przyjęcie → kupon (WF-02, WF-05, WF-07) | tak, bez ekranów | tak, scenariusz Kamila |
| Rejestracja salonu i zatwierdzenie przez administratora (WF-21, WF-20) | tak | tak, jedna ścieżka |

### Przykłady testów jednostkowych

```ts
// 1. Reguła RB-06: do wizyty ponad 2 h oferta idzie do jednej osoby na 15 minut
test("3 h do wizyty: jedna osoba, 15 minut", () => {
  const termin = zwolnionyTermin({ poczatek: "2027-03-05T17:00" });
  const wynik = termin.czasNaDecyzje(new Date("2027-03-05T14:00"));
  expect(wynik).toBe(15);
});

// 2. RB-08: kupon tylko przy pokryciu co najmniej połowy zwolnionego czasu
test.each([[29, false], [30, true], [60, true]])(
  "wizyta zastępcza na %i z 60 minut: kupon = %s", (minuty, kupon) => {
    const termin = zwolnionyTermin({ minuty: 60 });
    termin.zarejestrujWizyte(wizytaNa(minuty));
    expect(termin.czyPrzejetyWPolowie()).toBe(kupon);
  });

// 3. Test sytuacji błędnej, WF-05 1a: spóźniona oferta nie tworzy wizyty
test("oferta po czasie na decyzję zgłasza błąd i nie zajmuje terminu", () => {
  const oferta = ofertaWyslana({ wygasa: "2027-03-04T20:15" });
  zegar.ustaw("2027-03-04T20:16");
  expect(() => oferta.przyjmij()).toThrow("Oferta wygasła");
  expect(oferta.termin.stan).toBe("W_KOLEJCE");
});
```

Przykład integracyjny dla NF-03: 100 żądań `przyjmij()` na tę samą ofertę wysłanych równocześnie do prawdziwej bazy. Oczekiwany wynik: dokładnie 1 wizyta i 99 odpowiedzi „termin zajęty”. Jeśli wizyt jest więcej niż jedna, blokada wiersza w PostgreSQL (ADR-005) nie działa i wydanie jest zablokowane.

Kupon po zastępstwie, które zostało odwołane (RB-08), sprawdzamy osobnym testem integracyjnym: odwołanie wizyty zastępczej przed początkiem terminu musi cofnąć kupon oczekujący.

### Narzędzia

| Narzędzie | Do czego |
|---|---|
| Vitest | testy jednostkowe i integracyjne w TypeScript, raport pokrycia (NF-12) |
| Supertest | wywołania API w testach integracyjnych |
| Testcontainers | prawdziwy PostgreSQL i Redis uruchamiane na czas testu |
| k6 | testy obciążeniowe: NF-01, NF-02, NF-11 |
| Playwright | e2e w przeglądarce: panel salonu i administratora |
| Maestro | e2e aplikacji mobilnej klienta |
| GitHub Actions | uruchomienie wszystkiego przy każdym pull requeście |

### Interpretacja wyników

| Wynik | Co znaczy | Co robimy |
|---|---|---|
| test jednostkowy czerwony | reguła biznesowa działa inaczej niż w wymaganiu | poprawka przed scaleniem, pull request zablokowany |
| pokrycie rezerwacji i rozliczeń poniżej 80% | niespełnione NF-12 | dopisujemy testy, wydanie wstrzymane |
| NF-03: więcej niż 1 wizyta w 100 próbach | podwójna rezerwacja | błąd krytyczny, wydanie wstrzymane |
| k6: p95 wolnych terminów ≥ 500 ms | niespełnione NF-01 | profilowanie zapytania, indeksy |
| oferta wysłana po ponad 60 s dla więcej niż 1% przypadków | niespełnione NF-02 | sprawdzamy kolejkę i dostawcę SMS (R-04) |
| test e2e niestabilny (raz przechodzi, raz nie) | kruchy test albo wyścig w kodzie | najpierw szukamy wyścigu, dopiero potem przepisujemy test |

Zielony wynik wszystkich poziomów nie dowodzi, że system jest bez błędów, tylko że sprawdzone wymagania są spełnione. Dlatego do wydania dołączamy pilotaż w trzech salonach (rozdział 5, etap 8).
