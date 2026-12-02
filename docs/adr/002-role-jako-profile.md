# ADR-002: Role jako profile użytkownika zamiast podklas

Status: przyjęta · 2026-12-02

## Kontekst

Jedna osoba może pełnić kilka ról. Fryzjerka jest właścicielką salonu i jednocześnie pracuje w grafiku. Klient po roku może otworzyć własny salon na tym samym koncie. W rozdziale 3 Pracownik i Właściciel nie dziedziczą po sobie. Model „`Uzytkownik` z podklasami `Klient`, `Pracownik`, `Wlasciciel`” wymusza wybór jednej klasy na całe życie obiektu, więc zmiana roli oznacza drugie konto albo migrację danych.

## Decyzja

`Uzytkownik` składa się z ról: `Uzytkownik 1 ◆ 1..* Rola`. `Rola` jest klasą abstrakcyjną, a `Klient`, `Pracownik`, `Wlasciciel` i `Administrator` dziedziczą po niej. Rola `Pracownik` jest osobna dla każdego salonu.

## Konsekwencje

- Nową rolę dodaje `Uzytkownik.dodajRole()`, bez migracji i bez drugiego konta.
- Dziedziczenie zostaje tam, gdzie test „A jest rodzajem B” zawsze przechodzi: `Klient` jest rodzajem roli.
- Kod musi sprawdzać, czy użytkownik ma daną rolę. To więcej klas i więcej warunków niż przy podklasach.
- Zasada z branży: kompozycja zamiast dziedziczenia, gdy role zmieniają się w czasie.
