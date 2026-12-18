# Składowe pominięte na rysunkach

## Uzytkownik · atrybuty

```
- utworzono: DateTime
```

## Rola · metody

```
+ dezaktywuj(): void
```

## Klient · metody

```
+ mojeWizyty(): Wizyta[]
```

## Salon · atrybuty

```
- adres: Adres
- polozenie: Wspolrzedne
- powodOdrzucenia: string [0..1]
```

## Salon · metody

```
+ poprawZgloszenie(dane: DaneSalonu): void
+ ustawOplaconyDo(data: Date): void
```

## KodQRSalonu · metody

```
+ plikDoDruku(): Plik
```

## Usluga · metody

```
+ zmienCzasTrwania(minuty: int): void
```

## Wizyta · atrybuty

```
- id: UUID
- cenaPrzyRezerwacji: Kwota
- liczbaPrzelozen: int
```

## Wizyta · metody

```
+ oznaczOdbyta(): void
+ zamknijJesliNieoznaczona(teraz: DateTime): void
+ kolidujeZ(inna: Wizyta): boolean
```

## Kupon · metody

```
_+ aktywneDla(k: Klient, s: Salon): Kupon[]
+ przywroc(): void
```

## WpisNaLiscie · metody

```
+ oznaczGotowy(): void
+ wylacz(): void
```

## ListaOczekujacych · metody

```
+ wszyscyPasujacy(termin: ZwolnionyTermin):
      WpisNaLiscie[]
```

## ZwolnionyTermin · metody

```
+ czyPrzejetyWPolowie(): boolean
```

## KonfiguracjaSystemu · atrybuty

```
- ciszaNocnaOd: Time
- ciszaNocnaDo: Time
```

## Prowizja · atrybuty

```
- naliczono: DateTime
```

## ZgloszeniePodwazenia · atrybuty

```
- powodDecyzji: string [0..1]
```

## Ocena · atrybuty

```
- wystawiono: DateTime
```
