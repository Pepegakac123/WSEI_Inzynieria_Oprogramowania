# Rozdział 1. Analiza Booksy i usprawnienia

> Stan na 01.01.2027. Linki do źródeł są na końcu rozdziału. <!-- repo -->Krótka wersja: [Krótko o projekcie](00_krotko_o_projekcie.md).<!-- /repo -->

## 1.1. Czym jest Booksy

Booksy to polska aplikacja do rezerwowania wizyt u fryzjera, barbera czy kosmetyczki, lider w Polsce, działająca też m.in. w USA, Wielkiej Brytanii i Hiszpanii. Klient szuka salonu i rezerwuje w aplikacji Booksy, a salon prowadzi kalendarz, bazę klientów, płatności, SMS-y i marketing w Booksy Biz.

Firma zarabia na trzech rzeczach:

- abonament: ok. 145 zł netto miesięcznie i 35 zł za każdego kolejnego pracownika;
- Boost, czyli płatna promocja w wyszukiwarce: za nowego klienta salon oddaje 35–45% netto ceny pierwszej wizyty;
- prowizja od płatności online: ok. 1,89% + 0,49 zł.

Sam program ma dobre oceny (Capterra 4,4 / 5, głównie od salonów), a firma słabe (Trustpilot 2,9 / 5, 16 590 opinii). Ludzie lubią aplikację, ale narzekają na support i na to, jak Booksy obchodzi się z ich pieniędzmi.

## 1.2. Mocne strony Booksy

1. Salon ma kalendarz, rezerwacje online i SMS-y w jednym programie, a do tego nowych klientów z wyszukiwarki. Im więcej salonów, tym więcej klientów, i odwrotnie.
2. Klient rezerwuje przez całą dobę, bez dzwonienia, a system sam wysyła potwierdzenie i przypomnienie.
3. Opinie są wiarygodne, bo ocenę wystawia tylko ktoś, kto odbył wizytę zarezerwowaną przez Booksy.

Booksy ma już też listę oczekujących, karty lojalnościowe i podarunkowe. Sama lista oczekujących nie byłaby więc żadnym usprawnieniem.

## 1.3. Problemy

> **Jak powstała ta analiza.** Research wykonało narzędzie AI. Zebrało 509 opinii z oceną 1–3 (App Store, Google Play, Trustpilot), ok. 6 wątków z Reddita i artykuły z centrum pomocy Booksy, pogrupowało skargi i zaproponowało wnioski. Najważniejsze fakty o Booksy (abonament, prowizję Boost, działanie listy oczekujących, zasady przedpłat i opinii) zostały potem, też z pomocą AI, ponownie porównane ze źródłami i się zgadzają. Liczby skarg pochodzą z grupowania przez AI i nie były liczone drugi raz, więc traktujemy je jako orientacyjne.

| Najczęstsze skargi klientów | Liczba | Najczęstsze skargi salonów | Liczba |
|---|---|---|---|
| opłaty, zadatki, kary za odwołanie | 35 | Boost i prowizje | 77 |
| błędy aplikacji | 31 | błędy i zawieszanie aplikacji | 47 |
| rezerwacja, której salon nie ma albo ją odwołuje | 22 | support | 39 |
| blokada opinii, oznaczanie jako nieobecny | 22 | cena i abonament | 36 |
| spam i powiadomienia marketingowe | 19 | trudna rezygnacja z umowy | 33 |

**Klient traci zadatek, choć termin i tak ktoś zajął.** Po czasie darmowego odwołania zadatek zostaje w salonie, nawet gdy na to miejsce od razu wejdzie ktoś z listy oczekujących. Booksy samo pisze do salonów: *„lista oczekujących natychmiast znajdzie kogoś na to miejsce. Zarabiasz dwukrotnie!”*. O zwrocie decyduje salon. To największa skarga klientów, choć głównie spoza Polski (7 z 35 opinii jest z Polski).

**Salon płaci wysoką prowizję za nowego klienta.** To największa skarga salonów (77 opinii, 48 z Polski). Przy farbowaniu za 300 zł Boost kosztuje do 135 zł netto. Według centrum pomocy Booksy nie nalicza prowizji za rezerwację z linku salonu albo z Instagrama, ale salony skarżą się, że w praktyce bywa inaczej i trudno im to udowodnić: *„booksy would claim all appointments as boost appointments, even people that found me on instagram”* (Reddit, 10.2025).

**Salon zostaje z pustą godziną po późnym odwołaniu.** Lista oczekujących w Booksy wysyła SMS do wszystkich naraz i *„nie blokuje miejsc automatycznie”*, więc termin na nikogo nie czeka. Kary też nie zawsze działają, bo klient może zakwestionować płatność w banku.

**Klient nie może wystawić opinii.** O nieobecności decyduje sam salon i klienci piszą, że tak blokuje się negatywne oceny (22 skargi, 12 z Polski): *„salon ma możliwość oznaczenia cię jako nieobecną, abyś nie wystawiła negatywnego komentarza”* (App Store, 18.05.2026).

## 1.4. Co byśmy zrobili

Aplikacja **SlotIn** ma trzy usprawnienia. Główne to Szybka Zamiana i tylko ona wchodzi do pierwszej wersji (MVP, rozdział 5).

| Usprawnienie | Jaki problem rozwiązuje | Kierunek z zadania |
|---|---|---|
| **Szybka Zamiana** | klient traci zadatek za przejęty termin, salon ma pustą godzinę | lista oczekujących |
| **Prowizja z limitem i dowodem** | wysoka prowizja i brak dowodu, skąd przyszedł klient | własny pomysł |
| **Potwierdzona obecność** | nieobecności i blokada opinii | własny pomysł |

### Usprawnienie 1: Szybka Zamiana

> **Gdy zwalnia się termin, aplikacja sama szuka na niego osoby, a zadatek odwołującego zamienia się w kupon na kolejną wizytę.**

1. Mniej więcej dzień przed wizytą, 3 h przed końcem darmowego odwołania, klient klika „Będę”. Jeśli nie może przyjść, zdąży jeszcze odwołać bez straty.
2. Przy odwołaniu klient widzi, co stanie się z jego zadatkiem, zanim potwierdzi.
3. Wolny termin dostaje **po kolei jedna osoba** z listy oczekujących i przez 15 minut czeka on tylko na nią. Gdy nie odpowie, oferta idzie do następnej.
4. Jeśli ktoś przejmie termin po późnym odwołaniu, odwołujący dostaje kupon o wartości zadatku, ważny 3 miesiące w tym salonie. Jeśli nikt się nie zgłosi, zadatek zostaje w salonie.

**Przykład.** Kamil ma strzyżenie u barbera Tomka w piątek o 17:00 i wpłacił 30 zł. W czwartek wieczorem odwołuje po czasie. Kasia z listy nie odpowiada, więc termin bierze Marek i wpłaca własne 30 zł. W piątek o 17:00 Marek nadal ma ten termin, więc Kamil dostaje kupon i za kolejne strzyżenie za 100 zł zapłaci 70 zł.

<!-- rysunek: os_czasu -->

To, ile Kamil odzyska, zależy od tego, czy jego godzina była zajęta:

<!-- rysunek: drzewko -->

Gdy Marek weźmie termin, ale nie przyjdzie, Kamil i tak dostaje kupon, a w salonie zostaje zadatek Marka. Gdy Marek sam odwoła i nikt inny się nie zgłosi, kuponu nie ma.

Jeśli do wizyty zostało mniej niż 2 h, na kolejkę nie ma czasu: ofertę dostają wszyscy i wygrywa pierwsza osoba. Między 22:00 a 7:00 oferty nie wychodzą. Na listę można się zapisać na okno czasowe, np. „pn–śr po 16:00”, i do wybranego albo dowolnego pracownika. Jeśli klient bez zadatku nie kliknie „Będę”, po czasie darmowego odwołania jego termin trafia do kolejki, ale traci go dopiero wtedy, gdy ktoś inny go weźmie.

**Zaliczka za projekt** to wariant dla tatuażystów, bo u nich część pracy powstaje przed wizytą. Wpłata dzieli się wtedy na opłatę za przygotowanie, która zostaje w salonie, gdy projekt jest gotowy, i zadatek za termin, który może stać się kuponem.

**Dlaczego to się opłaca.** Dziś klient, który spóźnił się z odwołaniem, traci zadatek tak samo, gdy da znać i gdy po prostu nie przyjdzie. Kupon daje mu powód, żeby uprzedzić. Salon oddaje część podwójnego zarobku jako zniżkę, ale ma większą szansę zapełnić godzinę i klienta, który wraca.

### Usprawnienie 2: Prowizja z limitem i dowodem

> **Za nowego klienta z naszej wyszukiwarki salon oddaje 10% ceny pierwszej wizyty, najmniej 5 zł i najwyżej 30 zł, i zawsze widzi dowód, skąd ten klient przyszedł.**

Prowizja powstaje tylko wtedy, gdy klient przeszedł z wyników wyszukiwania prosto do rezerwacji, nie był wcześniej klientem salonu i wizyta się odbyła. Salon widzi datę, czego klient szukał i jak doszedł do rezerwacji, i ma 30 dni na podważenie prowizji. Utrzymanie systemu pokrywa abonament: 119 zł i 25 zł za każdego kolejnego pracownika. Kwoty są netto, a stawki to założenia zespołu.

**Przykład.** Ania wpisuje „koloryzacja Kraków” i z wyników rezerwuje farbowanie za 300 zł w salonie, w którym jeszcze nie była. Salon płaci nam 30 zł, a w Booksy z Boostem zapłaciłby 105–135 zł. Za kolejne wizyty Ani i za jej koleżankę, która przyszła z Instagrama salonu, nie płaci nic.

Bez Boosta 3 pracowników kosztuje w Booksy 215 zł miesięcznie, a u nas 169 zł. Niską prowizję mają też inni (Fresha, Treatwell), więc traktujemy ją jako uczciwszy cennik, a wyróżnia nas Szybka Zamiana.

### Usprawnienie 3: Potwierdzona obecność

> **O tym, czy klient przyszedł, nie decyduje sam salon: klient skanuje kod QR na miejscu.**

1. 2 h przed wizytą pytamy: „Nadal będziesz?”. „Nie dam rady” działa jak odwołanie, a termin od razu trafia do kolejki.
2. Kod QR można zeskanować od 30 min przed do 15 min po początku wizyty, do 200 m od salonu. Skan wygrywa z oznaczeniem „nieobecny”. Lokalizacji nie zapisujemy, tylko wynik.
3. Klient bez skanu ma 48 h na sprzeciw „Byłem”. Wtedy nieobecność nie trafia do licznika.
4. Po 2 nieobecnościach w 6 miesięcy klient przez 3 miesiące wpłaca zadatek 20% ceny przy każdej rezerwacji.

**Przykład.** Julia skanuje kod, ale jest niezadowolona i salon oznacza ją jako nieobecną. Skan wygrywa, więc Julia może wystawić ocenę.

### Czym to się różni od Booksy

| | Booksy | SlotIn |
|---|---|---|
| Kto dostaje ofertę terminu | wszyscy naraz | **po kolei jedna osoba** |
| Czy termin czeka | nie | **tak, 15 minut** |
| Zadatek odwołującego | decyduje salon | **kupon za przejętą część terminu** |
| Abonament miesięczny | 145 zł + 35 zł za pracownika | **119 zł + 25 zł za pracownika** |
| Prowizja za nowego klienta | 35–45%, od 25 do 250 zł (z Boost) | **10%, od 5 do 30 zł, z dowodem** |
| Kto decyduje o nieobecności | salon | **skan QR klienta ma pierwszeństwo** |
| Płatna promocja w wyszukiwarce | Boost | **brak** |

Kolejkę mają też Fresha, Vagaro i Zenoti. Nowe jest u nas połączenie jej z potwierdzeniem „Będę” i kuponem. Nie rozwiązujemy wszystkiego: klient nadal może kliknąć „Będę”, zignorować pytanie przed wizytą i nie przyjść.

Po starcie sprawdzalibyśmy, jaki procent odwołanych terminów zapełnia kolejka i jak szybko, ile wizyt jest potwierdzonych „Będę” i ilu klientów z kuponem wraca.

## 1.5. Dlaczego te usprawnienia

W Booksy o pieniądzach w sporze decyduje jedno kliknięcie salonu albo samej aplikacji. U nas decyduje zapis w systemie: kto przejął termin (kupon), jak klient doszedł do rezerwacji (prowizja) i czy zeskanował kod (obecność). Dzięki temu usprawnienia odpowiadają na największe skargi obu stron, czyli prowizje u salonów i zadatki u klientów. Kupon jest kwotą w aplikacji, więc nie wymaga zwrotu i działa tak samo przy BLIK-u, karcie i Google Pay.

Usprawnienia widać w dalszych rozdziałach: w wymaganiach (2), przypadkach użycia i diagramie aktywności z kolejką (3), pakietach 4–6 diagramu klas (4), osobnym etapie i ryzykach (5) oraz we wzorcach i teście „dwie osoby przyjmują ten sam termin” (6).

## 1.6. Czego nie modelujemy

| Co pomijamy | Dlaczego |
|---|---|
| szczegóły płatności (bramka, BLIK, karty, zwroty) | robi to system zewnętrzny, my wysyłamy tylko „pobierz” albo „zwróć” |
| faktury i księgowość | wystarczy kwota do pobrania |
| kasa, magazyn, raporty, wynagrodzenia | to prowadzenie firmy, a nie rezerwacje |
| marketing, karty podarunkowe i lojalnościowe | nie wpływa na usprawnienia, a mocno powiększa system |
| integracje z Instagramem, Facebookiem, Google | prowizję daje tylko nasza wyszukiwarka |
| moderacja opinii | modelujemy tylko ocenę wizyty |
| wiele krajów, języków i walut | tylko Polska |
| szczegóły prawne, np. podwójny zadatek przy odwołaniu przez salon (art. 394 KC) | oceniłby to prawnik; upraszczamy: salon zwraca zadatek |

## 1.7. Nazwa produktu

**SlotIn**, slogan *„Żaden termin nie przepada”*. Po angielsku „slot” to wolne miejsce w grafiku, a „slot in” znaczy wpasować się w nie. Tak działa Szybka Zamiana: w zwolniony termin wskakuje ktoś, kto na niego czekał.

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
