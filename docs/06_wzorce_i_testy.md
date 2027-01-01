# Rozdział 6. Wzorce projektowe i strategia testowania

> Stan na 01.01.2027. Rozdział dotyczy pierwszej wersji, czyli podstawy systemu i Szybkiej Zamiany. Wymagania NF-09, NF-13 i NF-14 dotyczą wersji 2.

<!-- repo -->

## Spis treści

- [6.1. Wzorce projektowe](#61-wzorce-projektowe)
- [6.2. Strategia testowania](#62-strategia-testowania)

<!-- /repo -->

---

## 6.1. Wzorce projektowe

Oba wzorce wynikają z Szybkiej Zamiany.

| Wzorzec | Funkcja systemu, z której wynika | Gdzie w modelu |
|---|---|---|
| **Observer** | po każdej zmianie wizyty kolejka musi się o tym dowiedzieć (WF-01 6a, WF-02, WF-04, WF-07) | `Wizyta`, `ObserwatorWizyty`, `ListaOczekujacych` |
| **Strategy** | sposób wysyłki oferty zależy od czasu do wizyty (RB-06) | `StrategiaOferty`, `JednaOsobaPoKolei`, `WszyscyNaraz`, używane w `ZwolnionyTermin.zaproponujKolejnej()` |

### Observer: wizyta powiadamia kolejkę

**Po co.** Gdy Kamil odwołuje wizytę, trzeba zacząć szukać zastępcy. Gdy ktoś zajmie ten termin zwykłą rezerwacją, trzeba to policzyć do kuponu. `Wizyta` nie robi żadnej z tych rzeczy. Ogłasza tylko, że zmienił się jej stan, a `ListaOczekujacych` słucha i sama wie, co zrobić.

![Ten sam system bez wzorca i z wzorcem Observer](diagramy/wzorzec_observer.png)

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
        jeśli zdarzenie w {ODWOLANA_PRZEZ_KLIENTA, PRZELOZONA, BRAK_POTWIERDZENIA}:
            termin = zwolnijTermin(wizyta)          // po przełożeniu: stary termin
            termin.zaproponujKolejnej(teraz())     // WF-04
        jeśli zdarzenie w {UTWORZONA, PRZELOZONA}:
            dla każdego termin w zwolnioneTerminyPokrywajace(wizyta):
                termin.zarejestrujWizyte(wizyta)   // RB-08: bez odwołanych i własnych wizyt klienta
```

**Bez wzorca.** `Wizyta` musiałaby znać listę oczekujących, prowizję i licznik nieobecności i wywoływać je po kolei. Gdybyśmy chcieli, żeby po odwołaniu fryzjer dostał SMS, trzeba by zmieniać i testować od nowa kod wizyty. Z wzorcem dopisujemy nową klasę, np. `PowiadomieniePracownika`, która słucha tych samych zdarzeń, a `Wizyta` zostaje bez zmian. Kosztem jest trudniejsze śledzenie, co po kolei się dzieje, bo nie widać tego w jednym miejscu.

### Strategy: sposób wysyłki oferty

**Po co.** Cel jest zawsze ten sam: zapełnić termin. Sposób zależy od tego, ile czasu zostało (RB-06).

| Zwolniony termin: piątek 17:00 | Strategia | Co się dzieje | Gdy ktoś odmówi |
|---|---|---|---|
| odwołanie w czwartek o 19:00 | `JednaOsobaPoKolei` | oferta tylko dla Kasi, ważna 15 minut | dostaje ją Marek |
| odwołanie w piątek o 15:30 | `WszyscyNaraz` | oferta dla wszystkich pasujących osób | nic, pozostali nadal mogą przyjąć |

```
interface StrategiaOferty:
    wyslij(termin, lista, teraz)

class JednaOsobaPoKolei implements StrategiaOferty:
    wyslij(termin, lista, teraz):
        wpis = lista.kolejnyPasujacy(termin)       // pomija osoby, które już dostały ofertę
        jeśli wpis == null: termin.wrocDoPuli(); zwróć
        oferta = nowaOferta(wpis, termin, wygasa = teraz + 15 min, wylaczna = true)
        powiadom(wpis.klient, oferta)

class WszyscyNaraz implements StrategiaOferty:
    wyslij(termin, lista, teraz):
        wpisy = lista.wszyscyPasujacy(termin)      // bez osób, które już odmówiły
        jeśli wpisy puste: termin.wrocDoPuli(); zwróć
        dla każdego wpis w wpisy:                  // wygrywa pierwszy
            oferta = nowaOferta(wpis, termin, wygasa = termin.poczatek, wylaczna = false)
            powiadom(wpis.klient, oferta)

ZwolnionyTermin.zaproponujKolejnej(teraz):
    strategia = (poczatek - teraz >= 2 h) ? JednaOsobaPoKolei : WszyscyNaraz
    strategia.wyslij(this, listaSalonu, teraz)

OfertaTerminu.odrzuc(teraz):
    status = ODRZUCONA
    jeśli wylaczna: termin.zaproponujKolejnej(teraz)
```

Pseudokod pomija dwa przypadki. W ciszy nocnej oferty czekają do 7:00 (RB-18). Gdy zabrakło tylko kliknięcia „Będę”, a nikt nie przyjął oferty, termin nie wraca do puli, bo klient nadal ma wizytę (RB-07).

**Bez wzorca.** Obie zasady byłyby w jednej metodzie z długim `if`. Każda następna, np. „najpierw stali klienci”, wydłużałaby go i mogłaby zepsuć dwie poprzednie. Z wzorcem nowa zasada to nowa klasa z własnym testem i jedna zmiana w miejscu wyboru strategii. Kosztem jest dodatkowy interfejs, choć na razie mamy tylko dwie zasady.

<!-- repo -->

### Dlaczego nie State

Oferta i kupon mają stany, więc rozważaliśmy też wzorzec State. Przejść jest mało i mieszczą się w jednej tabeli, dlatego wystarcza pole `status` z enumem i warunek w metodzie (rozdział 4.4). Osobna klasa na każdy stan tylko powiększyłaby kod.

| Obiekt | Dozwolone przejścia |
|---|---|
| `OfertaTerminu` | WYSLANA → PRZYJETA, ODRZUCONA, WYGASLA albo WYCOFANA; z pozostałych stanów nigdzie |
| `Kupon` | OCZEKUJACY → AKTYWNY (ktoś zajął termin) albo ANULOWANY (nikt); AKTYWNY → WYKORZYSTANY albo WYGASLY; WYKORZYSTANY → AKTYWNY, gdy wizyta opłacona kuponem zostanie odwołana (WF-08, 3b–3d) |

### Wpływ na strukturę systemu

| Wzorzec | Zyskujemy | Płacimy |
|---|---|---|
| Observer | pakiety 1–3 nie znają usprawnień, brak cyklu zależności | kolejność obserwatorów nie może mieć znaczenia (ADR-006); trudniej śledzić przepływ w debugerze |
| Strategy | nowa zasada oferty bez ruszania starych | dodatkowy interfejs dla dwóch dziś istniejących zasad |

<!-- /repo -->

---

## 6.2. Strategia testowania

### Piramida testów

![Piramida testów SlotIn](diagramy/piramida_testow.png)

Najwięcej testów jest na dole, bo reguły (RB-06, RB-08, RB-10, RB-12) da się sprawdzić szybko i bez bazy. Testy e2e są wolne i łatwo się psują, więc sprawdzają tylko najważniejsze ścieżki.

| Poziom | Udział | Zakres | Narzędzie | Kryterium akceptacji |
|---|---|---|---|---|
| Jednostkowe | ok. 70% | klasy domenowe: `ZwolnionyTermin`, `OfertaTerminu`, `Kupon`, `Wizyta`, `ZasadyOdwolan`; bez bazy, z zegarem testowym | Vitest | wszystkie zielone; pokrycie rezerwacji i rozliczeń co najmniej 80% (NF-12) |
| Integracyjne | ok. 20% | API + PostgreSQL + Redis (BullMQ) w kontenerach; współbieżność, kolejka, bramka płatności jako atrapa | Vitest + Supertest + Testcontainers; k6 do obciążenia | NF-03: 0 podwójnych rezerwacji w 100 równoczesnych próbach; NF-04: wygaszenie do 30 s; NF-01, NF-02, NF-11 z raportów k6 |
| e2e | ok. 10% | pełna ścieżka przez ekrany: rezerwacja, odwołanie, oferta, kupon | Playwright (web salon i admin); aplikacja mobilna klienta: Maestro | scenariusze Kamila i salonu przechodzą na środowisku testowym przed każdym wydaniem |

### Co pokrywają testy integracyjne i e2e

| Element systemu | Integracyjne | e2e |
|---|---|---|
| Blokada terminu przy równoczesnych próbach (RB-01, RB-10, NF-03) | tak, 100 równoległych żądań na prawdziwej bazie | nie, za wolne |
| Blokada na czas płatności i zwrot spóźnionej wpłaty (RB-34) | tak, z atrapą bramki i zegarem testowym | nie |
| Wygaszanie ofert i cisza nocna w kolejce (RB-06, RB-18, NF-04) | tak, Redis z zegarem testowym | nie |
| Zadatek i zwrot przez bramkę (WF-01, WF-02) | tak, z atrapą bramki | jedna ścieżka z sandboxem operatora |
| Wyszukiwanie wolnych terminów (NF-01) | tak, test obciążeniowy | nie |
| Odwołanie → oferta → przyjęcie → kupon (WF-02, WF-05, WF-07) | tak, bez ekranów | tak, scenariusz Kamila |
| Rejestracja salonu i zatwierdzenie przez administratora (WF-21, WF-20) | tak | tak, jedna ścieżka |

### Przykłady testów jednostkowych

```ts
// 1. Reguła RB-06: gdy do wizyty są co najmniej 2 h, osoba ma 15 minut na decyzję
test("3 h do wizyty: 15 minut na decyzję", () => {
  const termin = zwolnionyTermin({ poczatek: "2027-03-05T17:00" });
  const wynik = termin.czasNaDecyzje(new Date("2027-03-05T14:00"));
  expect(wynik).toBe(15);
});

// 2. RB-08: kupon to taka część zadatku, jaka część terminu jest zajęta (kwoty w groszach)
test.each([[0, 0], [30, 1500], [60, 3000]])(
  "zajęte %i z 60 minut, zadatek 30 zł: kupon %i gr", (minuty, wartosc) => {
    const termin = zwolnionyTermin({ minuty: 60 });
    if (minuty > 0) termin.zarejestrujWizyte(wizytaNa(minuty));
    const kupon = Kupon.zZadatku(zadatek(3000));
    kupon.aktywuj(termin.zajeteMinuty(), 60, dzis);
    expect(kupon.wartosc).toBe(wartosc);
  });

// 3. Test sytuacji błędnej, WF-05 1a: spóźniona oferta nie tworzy wizyty
test("oferta po czasie na decyzję zgłasza błąd i nie zajmuje terminu", () => {
  const oferta = ofertaWyslana({ wygasa: "2027-03-04T20:15" });
  zegar.ustaw("2027-03-04T20:16");
  expect(() => oferta.przyjmij()).toThrow("Oferta wygasła");
  expect(oferta.termin.stan).toBe("W_KOLEJCE");
});
```

Przykład integracyjny dla NF-03: 100 osób przyjmuje w tej samej chwili ofertę tego samego terminu, a żądania `przyjmij()` trafiają do prawdziwej bazy. Oczekiwany wynik: dokładnie 1 wizyta i 99 odpowiedzi „termin zajęty”. Jeśli wizyt jest więcej niż jedna, blokada w bazie nie działa i wydanie jest wstrzymane. Drugi test wysyła równocześnie dwie zwykłe rezerwacje na nakładające się godziny (17:00–18:00 i 17:30–18:30) i też oczekuje jednej wizyty.

<!-- repo -->

Kupon po zastępstwie, które zostało odwołane (RB-08), sprawdzamy osobnym testem integracyjnym: odwołanie wizyty zastępczej przez klienta przed początkiem terminu musi zakończyć się anulowaniem kuponu, a odwołanie jej przez salon nie.

<!-- /repo -->

### Pozostałe wymagania niefunkcjonalne z MVP

Nie każde wymaganie sprawdza test automatyczny przy budowaniu.

| Wymaganie | Jak i kiedy sprawdzamy |
|---|---|
| NF-05 dostępność 99,9% | monitoring zewnętrzny po wdrożeniu, raport miesięczny |
| NF-06 zgodność kuponów z zadatkami | test integracyjny porównania, potem codzienne zadanie |
| NF-07 najwyżej 4 kroki rezerwacji | test użyteczności na 5 osobach przed pilotażem |
| NF-08 brak numerów kart i kodów BLIK | przegląd bazy i logów przed wydaniem |
| NF-10 usunięcie danych do 30 dni | test integracyjny anonimizacji, raport miesięczny |
| NF-15 dostępność WCAG 2.2 AA | test automatyczny i ręczne przejście z czytnikiem ekranu przed wydaniem |
| NF-16 dane klientów tylko w ich salonie | automatyczny test uprawnień przy każdym wydaniu |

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

Zielone testy potwierdzają tylko to, co sprawdzają, a błędy mogą być gdzie indziej. Dlatego przed pełnym startem robimy pilotaż w trzech salonach (rozdział 5, etap 8).
