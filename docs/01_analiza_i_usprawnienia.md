# Rozdział 1. Analiza Booksy i usprawnienia

> Stan na 01.01.2027. Źródła: centrum pomocy Booksy, opinie z App Store, Google Play i Trustpilot, wątki na Reddicie. Linki są na końcu. <!-- repo -->Krótka wersja: [Krótko o projekcie](00_krotko_o_projekcie.md).<!-- /repo -->

---

## 1.1. Czym jest Booksy

Booksy to polska aplikacja do rezerwowania wizyt u fryzjera, barbera, kosmetyczki itp., lider w Polsce, działająca też m.in. w USA, Wielkiej Brytanii i Hiszpanii. Ma dwie aplikacje: Booksy dla klienta (wyszukiwanie i rezerwacja) i Booksy Biz dla salonu (kalendarz, baza klientów, płatności, SMS, marketing).

**Jak zarabia:**
- abonament: ok. 145 zł netto miesięcznie + 35 zł za każdego kolejnego pracownika;
- Boost, czyli płatna promocja w wyszukiwarce: za nowego klienta salon oddaje **35–45% netto ceny pierwszej wizyty**;
- prowizja od płatności online: ok. 1,89% + 0,49 zł.

Program jest oceniany dobrze (Capterra **4,4 / 5**, głównie salony), a firma słabo (Trustpilot **2,9 / 5**, 16 590 opinii). Wniosek: ludzie lubią aplikację, ale nie lubią tego, jak Booksy obchodzi się z ich pieniędzmi i jak działa support.

---

## 1.2. Mocne strony Booksy

1. Wszystko w jednym miejscu. Salon ma kalendarz, rezerwacje online i SMS-y w jednym programie, a do tego nowych klientów z wyszukiwarki. Działa efekt sieci: więcej salonów przyciąga więcej klientów i odwrotnie.
2. Rezerwacja przez całą dobę i przypomnienia. Klient nie musi dzwonić, a system sam wysyła potwierdzenie i przypomnienie SMS.
3. Wiarygodne opinie. Ocenę wystawia tylko ktoś, kto odbył wizytę zarezerwowaną przez Booksy.

> Booksy ma już listę oczekujących, karty lojalnościowe i podarunkowe, więc samo „dodajmy listę oczekujących” nie wystarczy. Musimy pokazać, co zrobimy lepiej.

---

## 1.3. Problemy

Przejrzeliśmy **509 opinii z oceną 1–3** (App Store, Google Play, Trustpilot), ok. 6 wątków na Reddicie i centrum pomocy Booksy. To próba, a nie badanie rynku, więc liczby są orientacyjne.

| Najczęstsze skargi klientów | Liczba | Najczęstsze skargi salonów | Liczba |
|---|---|---|---|
| opłaty, zadatki, kary za odwołanie | 35 | Boost i prowizje | 77 |
| błędy aplikacji | 31 | błędy i zawieszanie aplikacji | 47 |
| rezerwacja, której salon nie ma albo ją odwołuje | 22 | support | 39 |
| blokada opinii, oznaczanie jako nieobecny | 22 | cena i abonament | 36 |
| spam i powiadomienia marketingowe | 19 | trudna rezygnacja z umowy | 33 |

**Klient: „Odwołałem, straciłem zadatek, a termin i tak ktoś zajął”.** Po czasie darmowego odwołania zadatek zostaje u salonu, nawet gdy termin od razu zajmie ktoś z listy oczekujących. Booksy sam pisze salonom: *„lista oczekujących natychmiast znajdzie kogoś na to miejsce. Zarabiasz dwukrotnie!”*, a o zwrocie decyduje salon. W naszej próbie to największa skarga klientów, choć głównie spoza Polski (7 z 35 opinii z Polski).

**Salon: prowizja od nowego klienta.** Największa skarga salonów: 77 opinii, w tym 48 z Polski. Przy farbowaniu za 300 zł Boost to 135 zł netto. Salonowi trudno też udowodnić, skąd klient naprawdę przyszedł: *„booksy would claim all appointments as boost appointments, even people that found me on instagram”* (Reddit, 10.2025).

**Salon: późne odwołania i nieobecności.** Lista oczekujących w Booksy wysyła SMS do wszystkich naraz i *„nie blokuje miejsc automatycznie”*, więc termin na nikogo nie czeka. Kary nie pomagają w pełni, bo klient może zakwestionować płatność w banku.

**Klient: blokada opinii.** O nieobecności decyduje sam salon, a klienci piszą, że tak blokuje się im negatywne opinie (22 skargi, 12 z Polski): *„salon ma możliwość oznaczenia cię jako nieobecną, abyś nie wystawiła negatywnego komentarza”* (App Store, 18.05.2026).

---

## 1.4. Co byśmy zrobili

Budujemy aplikację **SlotIn** (punkt 1.7) z trzema usprawnieniami. Szybka Zamiana jest główna i trafia do pierwszej wersji systemu (MVP, rozdział 5).

| Usprawnienie | Jaki problem rozwiązuje | Kierunek z zadania |
|---|---|---|
| **Szybka Zamiana** | klient traci zadatek za przejęty termin, salon ma pustą godzinę | lista oczekujących, last minute, mniej nieobecności |
| **Prowizja z limitem i dowodem** | wysoka prowizja i brak dowodu, skąd przyszedł klient | nasza wersja „bez prowizji od wizyty” |
| **Potwierdzona obecność** | nieobecności i blokada opinii | mniej nieodwołanych nieobecności |

### Usprawnienie 1: Szybka Zamiana

> **Gdy zwalnia się termin, aplikacja sama szuka na niego osoby, a zadatek odwołującego zamienia się w kupon na kolejną wizytę.**

1. **„Będę”.** Mniej więcej dzień przed wizytą, 3 h przed końcem darmowego odwołania, klient potwierdza, że przyjdzie. Jeśli nie może, zdąży jeszcze odwołać bez straty.
2. **Jasne skutki.** Przy odwołaniu klient widzi, co stanie się z jego zadatkiem, zanim potwierdzi.
3. **Kolejka.** Wolny termin dostaje **po kolei jedna osoba** z listy oczekujących i termin czeka tylko na nią. Brak odpowiedzi oznacza, że oferta przechodzi do następnej osoby.
4. **Kupon.** Gdy ktoś przejmie termin po późnym odwołaniu, odwołujący dostaje kupon o wartości zadatku, ważny 3 miesiące w tym salonie. Gdy nowa wizyta zajmie tylko część terminu, kupon jest odpowiednio mniejszy. Kupon to kwota w aplikacji, a nie zwrot gotówki. Jeśli nikt nie przejmie terminu, zadatek zostaje u salonu.

**Przykład:** Kamil ma wizytę u barbera Tomka w piątek o 17:00 i wpłacił 30 zł. W czwartek wieczorem odwołuje po czasie. Kasia z listy ma 15 minut, ale nie odpowiada. Marek przyjmuje termin i wpłaca własne 30 zł. W piątek o 17:00 Marek nadal ma ten termin, więc Kamil dostaje kupon na 30 zł i kolejne strzyżenie za 100 zł kosztuje go 70 zł.

<!-- rysunek: os_czasu -->

**Ta sama sytuacja z innym zakończeniem:**

- Marek bierze tylko pół godziny z godzinnego terminu: Kamil dostaje kupon na 15 zł, a 15 zł zostaje w salonie.
- Marek bierze termin, ale nie przychodzi: Kamil i tak dostaje kupon, bo jego termin był zajęty. W salonie zostaje zadatek Marka.
- Marek sam odwołuje i nikt inny nie bierze terminu: Kamil nie dostaje kuponu.

<!-- rysunek: drzewko -->

| Do wizyty zostało | Czas na decyzję | Kto dostaje ofertę |
|---|---|---|
| ponad 2 h | 15 minut | jedna osoba |
| mniej niż 2 h | bez wyłączności | wszyscy, wygrywa pierwszy |

Między 22:00 a 7:00 oferty nie wychodzą. Klient zapisuje się na okno czasowe (np. „pn–śr po 16:00”) i wybranego lub dowolnego pracownika. Gdy klient bez zadatku nie kliknie „Będę”, termin trafia do kolejki, gdy minie czas darmowego odwołania, ale klient traci go dopiero wtedy, gdy ktoś inny go weźmie.

**Wariant: Zaliczka za projekt.** U tatuażysty część pracy powstaje przed wizytą, więc płatność z góry dzielimy na dwie części: **opłatę za przygotowanie** (zostaje u salonu, gdy projekt jest gotowy) i **zadatek za termin** (może stać się kuponem jak wyżej). Fryzjer czy barber ustawia tylko zadatek.

**Dlaczego to się opłaca:** dziś klient, który minął termin darmowego odwołania, traci zadatek tak samo, gdy odwoła, i gdy po prostu nie przyjdzie. Kupon daje mu powód, żeby uprzedzić. Salon oddaje za to część podwójnego zarobku jako zniżkę na kolejną wizytę, ale zapełnia więcej terminów i zyskuje powracającego klienta. Klient może odzyskać zadatek jako zniżkę, gdy ktoś przejął termin. Osoba z listy ma pewność, że termin na nią czeka.

### Usprawnienie 2: Prowizja z limitem i dowodem

> **Salon płaci niższy abonament, a za nowego klienta z naszej wyszukiwarki oddaje 10% ceny pierwszej wizyty, najwyżej 30 zł, i zawsze widzi dowód, skąd klient przyszedł.**

| | Booksy | SlotIn |
|---|---|---|
| Abonament miesięczny | 145 zł + 35 zł za pracownika | 119 zł + 25 zł za każdego kolejnego pracownika |
| Prowizja za nowego klienta | 35–45% pierwszej wizyty | 10% pierwszej wizyty |
| Najmniej / najwięcej | 25 zł / 250 zł | 5 zł / 30 zł |

Kwoty netto, nasze stawki to założenia zespołu. Prowizja powstaje tylko wtedy, gdy jednocześnie: klient przeszedł z wyników wyszukiwarki prosto do rezerwacji, nie był wcześniej klientem salonu i wizyta się odbyła. Przy każdej prowizji salon widzi dowód (data, czego klient szukał, droga do rezerwacji) i ma 30 dni na podważenie. Wyszukiwarka nie ma płatnej promocji.

**Przykład:** Ania wpisuje „koloryzacja Kraków” i z wyników rezerwuje farbowanie za 300 zł w salonie, w którym nie była. Salon oddaje nam 30 zł, a w Booksy byłoby to 105–135 zł. Za kolejne wizyty Ani i za koleżankę z Instagrama salonu nie płaci nic. Utrzymanie systemu pokrywa abonament, a prowizja należy się tylko za klienta, którego znalazła nasza wyszukiwarka.

Prowizja w Booksy dotyczy salonów, które włączyły Boost. Bez niego 3 pracowników kosztuje w Booksy 215 zł miesięcznie, a u nas 169 zł. Sama niska prowizja nie jest nowością: mają ją też inni (Fresha, Treatwell). Traktujemy ją jako uczciwszy cennik, a wyróżnia nas Szybka Zamiana.

### Usprawnienie 3: Potwierdzona obecność

> **O tym, czy klient przyszedł, nie decyduje sam salon: klient skanuje kod QR w salonie.**

Dziś jeden przycisk „nieobecny” decyduje o zadatku, prowizji i prawie do oceny. Dlatego:

1. **Pytanie przed wizytą.** 2 h przed wizytą: „Nadal będziesz?”. „Nie dam rady” działa jak odwołanie, a termin od razu trafia do kolejki.
2. **Kod QR w salonie.** Skan jest ważny od 30 min przed do 15 min po początku wizyty, do 200 m od salonu. Skan wygrywa z oznaczeniem „nieobecny”. Nie zapisujemy lokalizacji, tylko wynik.
3. **Sprzeciw „Byłem”.** Klient bez skanu ma 48 h na sprzeciw. Wtedy nieobecność nie liczy się do licznika.
4. **Licznik nieobecności.** Po 2 nieobecnościach w 6 miesięcy klient przez 3 miesiące wpłaca zadatek 20% ceny przy każdej rezerwacji.

**Przykład:** Julia przychodzi i skanuje kod. Jest niezadowolona, a salon oznacza ją jako nieobecną. Skan wygrywa, więc Julia może wystawić ocenę.

### Czym to się różni od Booksy

| | Booksy | SlotIn |
|---|---|---|
| Kto dostaje ofertę terminu | wszyscy naraz | **po kolei jedna osoba** |
| Czy termin czeka | nie | **tak, 15 minut** |
| Zadatek odwołującego | decyduje salon | **kupon za przejętą część terminu** |
| Prowizja za nowego klienta | do 45%, max 250 zł (z Boost) | **10%, max 30 zł, z dowodem** |
| Kto decyduje o nieobecności | salon | **skan QR klienta ma pierwszeństwo** |
| Płatna promocja w wyszukiwarce | Boost | **brak** |

Samą kolejkę mają też Fresha, Vagaro i Zenoti. Nowe jest połączenie kolejki z potwierdzeniem „Będę” i kuponem.

**Czego nie rozwiązujemy:** klient może kliknąć „Będę”, nie odpowiedzieć na pytanie przed wizytą i nie przyjść. Ograniczamy takie sytuacje, ale ich nie usuwamy.

**Jak zmierzymy, czy działa:** % odwołanych terminów zapełnionych z kolejki, średni czas zapełnienia, % wizyt potwierdzonych „Będę”, % klientów z kuponem, którzy wrócili.

### Usprawnienia w kolejnych rozdziałach

| Rozdział | Co dzięki nim dodajemy |
|---|---|
| 2. Wymagania | lista oczekujących, oferty, „Będę”, kupon, prowizja z dowodem, kod QR, sprzeciw, licznik |
| 3. Przypadki użycia i aktywność | „Zapisz się na listę”, „Przyjmij ofertę”, „Potwierdź wizytę”, „Zeskanuj kod QR”; diagram 3.2b z kolejką |
| 4. Diagram klas | pakiety 4–6, m.in. `ListaOczekujacych`, `OfertaTerminu`, `Kupon`, `Prowizja`, `PotwierdzenieObecnosci` |
| 5. Harmonogram i ryzyka | Szybka Zamiana jako osobny etap MVP i ryzyka z nią związane |
| 6. Wzorce i testy | Observer, Strategy; test „dwie osoby przyjmują ten sam termin” |

---

## 1.5. Dlaczego te usprawnienia

**Wspólna myśl:** w Booksy o pieniądzach w sporze decyduje jedno kliknięcie jednej strony. U nas decyduje to, co zapisał system: przejęty termin (kupon), droga klienta z wyszukiwarki (prowizja) i skan kodu w salonie (obecność).

1. Odpowiadają na największe skargi: prowizje u salonów i zadatki u klientów.
2. Pomagają obu stronom: salon oddaje część podwójnego zarobku, a w zamian klienci uprzedzają, że nie przyjdą, i termin można zapełnić.
3. Działają z BLIK-iem i Google Pay: kupon jest w aplikacji, nie wymaga zwrotu na kartę.
4. Zmieniają działanie systemu: rezerwacje, wyszukiwanie, powiadomienia i rozliczenia.

---

## 1.6. Czego NIE modelujemy

| Co pomijamy | Dlaczego |
|---|---|
| szczegóły płatności (bramka, BLIK, karty, zwroty) | robi to system zewnętrzny, my wysyłamy tylko „pobierz” albo „zwróć” |
| faktury i księgowość | wystarczy kwota do pobrania |
| kasa, magazyn, raporty, wynagrodzenia | to prowadzenie firmy, a nie rezerwacje |
| marketing, karty podarunkowe i lojalnościowe | nie wpływa na usprawnienia, a mocno powiększa system |
| integracje z Instagramem, Facebookiem, Google | prowizję daje tylko nasza wyszukiwarka |
| moderacja opinii | modelujemy tylko ocenę wizyty |
| wiele krajów, języków i walut | tylko Polska |
| szczegóły prawne (regulamin, zadatek a zaliczka, podwójny zadatek przy odwołaniu przez salon wg art. 394 KC) | w prawdziwym produkcie oceniłby to prawnik; przyjmujemy uproszczenie: salon zwraca zadatek |

---

## 1.7. Nazwa produktu

**SlotIn**, slogan *„Żaden termin nie przepada.”* Po angielsku „slot” to wolne miejsce w grafiku, a „slot in” znaczy wpasować się w nie. Nazwa mówi więc, co nas wyróżnia: gdy termin się zwolni, wskakuje w niego ktoś, kto na niego czeka.

---

## Źródła

**Centrum pomocy Booksy**
- Lista oczekujących (PL): https://support.booksy.com/hc/pl-pl/articles/16463469277714
- Przedpłata a opłata za odwołanie: https://support.booksy.com/hc/pl-pl/articles/16487431553810
- Zwrot przedpłaty opłaconej BLIKIEM: https://support.booksy.com/hc/pl-pl/articles/33226355093906
- Zwrot przy Booksy Pay: https://support.booksy.com/hc/pl-pl/articles/25167278511250
- Prowizja Boost: https://support.booksy.com/hc/pl-pl/articles/19727962368274
- Kiedy prowizja Boost nie zostanie naliczona: https://support.booksy.com/hc/pl-pl/articles/16485524178066
- Rezygnacja z Boost: https://support.booksy.com/hc/pl-pl/articles/23203437000978
- Boost i oznaczanie nieobecności (USA): https://support.booksy.com/hc/en-us/articles/16486248108946
- Spory bankowe i opłata 20 USD (USA): https://support.booksy.com/hc/en-us/articles/16464649383570

**Booksy i rynek**
- Booksy Biz, lista funkcji: https://biz.booksy.com/pl-pl/funkcje
- Booksy, jak działają opinie: https://biz.booksy.com/blog/how-booksy-reviews-work
- Booksy Boost: https://biz.booksy.com/pl-pl/blog/booksy-boost-bez-tajemnic
- Cennik Booksy (artykuł firmy konkurencyjnej, 08.2026): https://meetergo.com/pl/blog/booksy-cennik
- Przejęcie Lavito: https://www.money.pl/gospodarka/wiadomosci/artykul/booksy-przejmuje-lavito-pl-polski-globalny,133,0,2411397.html

**Inne serwisy (prowizja za nowego klienta, dane z Wielkiej Brytanii)**
- Fresha, cennik (artykuł firmy konkurencyjnej): https://pabau.com/blog/fresha-pricing/
- Treatwell, oferta dla salonów: https://www.treatwell.co.uk/partners?p=45

**Opinie**
- Trustpilot PL: https://pl.trustpilot.com/review/booksy.com
- Trustpilot, opinie 1★: https://www.trustpilot.com/review/booksy.com?stars=1
- App Store, Booksy: https://apps.apple.com/us/app/id723961236 oraz https://apps.apple.com/pl/app/id723961236
- Google Play, Booksy Biz: https://play.google.com/store/apps/details?id=net.booksy.business
- Capterra: https://capterra.com/p/142741/Booksy/reviews/
- Reddit, „Booksy is literally the WORST app for service providers” (10.2025): https://reddit.com/r/hairstylist/comments/1o0kvz2/
- Reddit, „If you're considering using Booksy's scheduling platform, read this first” (09.2026): https://reddit.com/r/hairstylist/comments/1wh89n6/
- Reddit, „Booksy - anulowana wizyta… po wizycie?” (08.2026): https://www.reddit.com/r/Polska/comments/1vy96cg/

**Zaliczka i zadatek**
- Art. 394 Kodeksu cywilnego: https://standardyprawa.pl/akt/2/art/4482
- Zadatek a zaliczka: https://poradnikprzedsiebiorcy.pl/-zadatek-a-zaliczka-jakie-sa-roznice-i-co-lepiej-zabezpiecza
- Przykład zasad zadatku studia tatuażu: https://sites.google.com/view/bewelltattoo/deposit-cancellation-policy
