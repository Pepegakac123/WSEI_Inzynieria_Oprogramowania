# ADR-003: Usługi należą do salonu, bez wspólnego katalogu

Status: przyjęta · 2026-12-02

## Kontekst

Sklepy typu Amazon czy Allegro mają wspólny katalog produktów, a sprzedawcy dodają do niego oferty. Pozwala to porównać ceny tego samego produktu. W salonach usługa o tej samej nazwie, np. „strzyżenie damskie”, różni się czasem trwania, zakresem i ceną. Klient wybiera salon i osobę, a nie najtańszą ofertę tej samej usługi.

## Decyzja

`Usluga` jest częścią `Salon` (kompozycja). Każdy salon ma własną listę usług z ceną i czasem trwania. Nie tworzymy klasy katalogu ani klasy oferty.

## Konsekwencje

- Prosty model i pełna swoboda salonu w nazwach i cenach.
- Wyszukiwarka (WF-12) dopasowuje usługi po tekście, a nie po identyfikatorze z katalogu.
- Porównanie cen tej samej usługi w kilku salonach jest trudniejsze. Jeśli kiedyś będzie potrzebne, można dodać słownik kategorii obok usług, bez zmiany istniejących danych.
