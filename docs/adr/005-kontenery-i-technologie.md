# ADR-005: Kontenery i technologie

Status: przyjęta · 2026-12-02

## Kontekst

Diagram kontenerów C4 wymaga nazwania technologii. Wymagania niefunkcjonalne dają ograniczenia: oferta z kolejki w mniej niż 60 s (NF-02), wygaśnięcie oferty najpóźniej 30 s po czasie (NF-04), 0 podwójnych rezerwacji (NF-03), 0 zapisanych numerów kart (NF-08). Część pracy dzieje się bez udziału użytkownika: przypomnienia 24 h i 2 h przed wizytą, wygaśnięcie oferty, cisza nocna 22:00–7:00 (RB-18), abonament co miesiąc.

## Decyzja

- Jeden język w całym systemie: TypeScript. Aplikacja mobilna w React Native, aplikacja web (panel salonu i administratora) w React, API i worker w Node.js.
- Baza PostgreSQL. Ograniczenie `EXCLUDE` na pracownika i przedział czasu nie pozwala zapisać dwóch nakładających się wizyt, a unikalny indeks pilnuje jednej przyjętej oferty. Dzięki temu równoczesne próby dają jedną wizytę (NF-03).
- Zadania z terminem trafiają do kolejki Redis z biblioteką BullMQ. Worker pobiera je i wysyła oferty, przypomnienia i opłaty.
- Płatności obsługuje zewnętrzna bramka. System trzyma tylko identyfikator transakcji (NF-08).

## Konsekwencje

- Typy z diagramu klas (np. `StatusWizyty`) są wspólne dla API, aplikacji i workera.
- Worker to osobny kontener do uruchomienia i monitorowania.
- Wybór konkretnego operatora bramki i dostawcy SMS zostawiamy na później. Model klas zależy tylko od interfejsów `BramkaPlatnosci` i `DostawcaPowiadomien`.
