# ADR-004: Kwoty w groszach jako liczba całkowita

Status: przyjęta · 2026-12-02

## Kontekst

System liczy zadatki, kupony, prowizje (10%, najmniej 5 zł, najwyżej 30 zł) i abonamenty. NF-06 wymaga 100% zgodności kuponów z płatnościami bramki. Liczby zmiennoprzecinkowe gubią grosze: suma na fakturze różni się wtedy o grosz od płatności. Zmiana typu kolumny po wdrożeniu jest trudno odwracalna, bo przeliczone wartości nie wracają do pierwotnych.

## Decyzja

Wszystkie kwoty mają typ wartościowy `Kwota`, przechowywany jako liczba całkowita groszy (`INT`/`BIGINT` w bazie). Zaokrąglenie następuje raz, w metodzie, która liczy kwotę, np. `Prowizja.oblicz()`.

## Konsekwencje

- Sumy i porównania z bramką płatności są dokładne.
- Waluta jest jedna (PLN), zgodnie z punktem 1.6: nie modelujemy wielu walut.
- Wyświetlanie wymaga dzielenia przez 100, co robi warstwa prezentacji.
