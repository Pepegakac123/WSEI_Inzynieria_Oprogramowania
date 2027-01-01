# Scenariusz na 5 minut

Szkic z 01.01.2027. Układ i podział na osoby są do akceptacji. Razem ok. 3:35 mówienia przy spokojnym tempie (120 słów na minutę), reszta to zapas na pauzy i zmianę osób.

## Slajd 1. Tytuł

**Osoba 1, 0:10**

Dzień dobry. Nasz projekt to SlotIn, aplikacja do umawiania wizyt, podobna do Booksy. Nasze hasło brzmi: żaden termin nie przepada.

## Slajd 2. Kamil traci 30 zł

**Osoba 1, 0:40**

To jest Kamil. W piątek o siedemnastej ma strzyżenie i wpłacił trzydzieści złotych zadatku.

W czwartek wieczorem coś mu wypada. Odwołuje, ale na darmowe odwołanie jest już za późno. Zadatek przepada.

Chwilę później ten sam termin bierze Marek i też wpłaca trzydzieści złotych. Salon ma więc dwa zadatki za jeden termin, a Kamil nie ma nic.

Następnym razem Kamil może po prostu nie przyjść i nikogo nie uprzedzić. Wtedy traci też salon, bo fotel stoi pusty.

## Slajd 3. Termin czeka na jedną osobę

**Osoba 2, 0:45**

Nasze rozwiązanie nazywa się Szybka Zamiana.

Dzień przed wizytą pytamy Kamila, czy przyjdzie. Ma jeszcze wtedy trzy godziny, żeby odwołać za darmo.

Jeśli odwoła później, system sam szuka kogoś na jego miejsce. Nie pisze do wszystkich naraz. Najpierw proponuje termin Kasi, która jest pierwsza na liście oczekujących. Przez piętnaście minut termin czeka tylko na nią.

Kasia nie odpowiada, więc oferta przechodzi do Marka. Marek klika „biorę” i wpłaca swój zadatek.

Jest jeden wyjątek. Gdy do wizyty zostały mniej niż dwie godziny, nie ma czasu na kolejkę. Wtedy piszemy do wszystkich i wygrywa pierwszy.

## Slajd 4. Kupon

**Osoba 2, 0:40**

Skoro Marek zajął termin, Kamil dostaje kupon na trzydzieści złotych. Może go użyć przez trzy miesiące, w tym samym salonie.

Dlaczego kupon, a nie zwrot? Bo muszą zyskać obie strony. Kamil nie traci pieniędzy i ma powód, żeby uprzedzić. Salon ma zajęty fotel i klienta, który wróci.

Jeśli nikt nie weźmie terminu, zadatek zostaje w salonie, tak jak dziś.

Sama kolejka nie jest nowa, mają ją też inne aplikacje. Nowe jest połączenie jej z pytaniem przed wizytą i z kuponem.

## Slajd 5. Dwa kliknięcia, jeden termin

**Osoba 2, 0:40**

Najtrudniejsze technicznie jest to, żeby nie sprzedać terminu dwa razy.

Wyobraźmy sobie, że dwie osoby klikają „biorę” w tej samej sekundzie. Termin może dostać tylko jedna. Dlatego baza danych na moment blokuje ten termin: pierwsza osoba przechodzi do płatności, a druga od razu widzi, że jest zajęty.

Na zapłatę są pięć minut. Jeśli ktoś nie zdąży, termin wraca do gry, a spóźniona wpłata jest automatycznie zwracana.

Mamy na to test: sto osób próbuje zarezerwować ten sam termin jednocześnie i może powstać tylko jedna wizyta.

## Slajd 6. Ryzyka

**Osoba 2, 0:30**

Widzimy dwa duże ryzyka biznesowe.

Pierwsze: salon może tego nie chcieć, bo dziś zatrzymuje oba zadatki. Dlatego zaczęlibyśmy od próby w trzech salonach i sprawdzili, ile terminów się zapełnia i ilu klientów wraca z kuponem.

Drugie: na starcie lista oczekujących będzie pusta. Dlatego zaczynamy w jednej okolicy, a salony zapraszają na listę swoich stałych klientów.

**Osoba 1, 0:10**

Nie obiecujemy, że wszyscy zawsze przyjdą. Chcemy, żeby opłacało się uprzedzić, a żaden termin nie przepadał. Dziękujemy.
