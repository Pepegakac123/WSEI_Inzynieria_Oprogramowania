# Diagramy Zwolnione · diagramy-redesign

[Porównanie A4](diagramy-A4.pdf) i [porównanie 1920 × 1080](diagramy-FHD.pdf) mają po 36 stron. Każda para pokazuje ten sam rysunek przed zmianą i po niej, w kolejności z tabeli. Są to cyfrowe podglądy PNG, bez próby na papierze ani na rzutniku.

**Do druku** użyj [wektorowych arkuszy A4](../diagramy-A4.pdf) w skali 100%. Nagłówek podaje numer wiersza i kolumny. Sąsiednie strony częściowo się pokrywają, więc można je złożyć. To 58 stron dla całego zestawu. Warto wybrać potrzebny zakres. Skala 9/14 pt na jednostkę SVG daje 9,6 pt dla legendy 15 i 10,3 pt dla pól 16. Pełny PNG na jednej stronie rozdziału nadal nie osiąga 9 pt dla wszystkich opisów. Przykładowo przy szerokości 180 mm i 2000 jednostkach pole 16 ma około 4,1 pt. Na ekranie długie aktywności również wymagają powiększenia.

| Strony porównania | Diagram | Problem i zmiana |
|---|---|---|
| 1–2 | ad_1_rezerwacja | Powroty i przerwania konkurowały z rezerwacją. Grubsza turkusowa linia prowadzi do potwierdzenia, a odmowy mają cieńszą linię. |
| 3–4 | ad_2_szybka_zamiana | Pętla ginęła w długim procesie. Powrót po odmowie ma spokojniejszy kolor, a slajd pokazuje sam wybór z kolejki. |
| 5–6 | c4_1_kontekst | Szarości mieszały role z systemem. Większe nazwy i jasny turkus wskazują Zwolnione. |
| 7–8 | c4_2_kontenery | Drobne typy i opisy były trudne do odczytania. Powiększono je i oddzielono kolorem kontenery wewnętrzne od integracji. |
| 9–10 | cd_0_pakiety | Drobne listy klas zlewały się z zakładkami. Nazwy i odstępy w listach są większe, na slajdzie pozostały przykładowe klasy. |
| 11–12 | cd_1_konta | Role konkurowały z operacjami pomocniczymi. Skrócono trzy listy i poszerzono prawy margines. |
| 13–14 | cd_2_salon | Salon dominował liczbą pól. Skrócono dane zgłoszenia i operacje pomocnicze, zachowując połączenia z grafikiem i usługami. |
| 15–16 | cd_3_rezerwacja | Wizyta zajmowała większość środka. Skrócono listy i odsunięto SkutekOdwolania od interfejsu. |
| 17–18 | cd_4_szybka_zamiana | Długie listy zasłaniały strukturę kolejki. Skrócono cztery klasy i rozdzielono status kuponu oraz obserwatora. Slajd wyróżnia klasę asocjacyjną. |
| 19–20 | cd_5_prowizja | Ustawienia poboczne rozpraszały uwagę. Usunięto z widoku m.in. godziny ciszy nocnej i wyrównano połączenie obserwatora. |
| 21–22 | cd_6_obecnosc | Krotności słabo odcinały się od opisów. Powiększono je i pominięto czas wystawienia oceny. |
| 23–24 | uc_0_mapa | Trudno było odróżnić tytuły od numerów. Powiększono oba poziomy i wyróżniono tytuły kolorem. |
| 25–26 | uc_1_rezerwacja | Dwa warunki rozszerzenia były blisko elips. Rozsunięto kolumny i skrócono warunki bez zmiany ich sensu. |
| 27–28 | uc_2_odwolanie | UC-14 ginął między zależnościami. Wzmocniono obrysy i podpisy, na slajdzie pominięto legendę. |
| 29–30 | uc_3_konto | Przy pojedynczej kolumnie nazwy były drobne. Powiększono elipsy i identyfikatory. |
| 31–32 | uc_4_salon | Trudno było rozróżnić aktorów zewnętrznych. Powiększono ich nazwy i oznaczenia systemów. |
| 33–34 | uc_5_uruchomienie | Sześć podobnych kroków słabo się wyróżniało. Wzmocniono numery UC i zachowano szarość importu oraz QR. |
| 35–36 | uc_6_rozliczenia | Siedem przypadków i dwie zależności utrudniały skanowanie. Powiększono nazwy i podpisy include. |

## Zakres i uwagi

Zachowano identyfikatory, klasy, krotności, relacje, warianty błędne i zakres wersji 2. Szarość nadal oznacza usprawnienie. Układy UC już mieściły się w limicie siedmiu przypadków. Nazwy plików i treść rozdziałów pozostały bez zmian. [Wykaz pominiętych składowych](skladowe.md) uzupełnia tabele relacji z rozdziału 4.

Do potwierdzenia pozostaje ścieżka w ad_2 po nieudanej płatności. Rysunek przewiduje ponowienie, gdy oferta trwa. Co dzieje się po wygaśnięciu oferty podczas płatności? Zachowano oryginalny przebieg.

## Odtwarzanie

W katalogu docs/diagramy przy zainstalowanych Noto Sans, rsvg-convert i pdfunite uruchom poniższe polecenia. Slajdy używają tych samych nazw w index.html. Pozycje numerów i chmurek są dopasowane do nowych grafik. Sprawdzono grafiki poza przeglądarką.

```sh
for plik in *_?_*.py; do uv run --with pillow python "$plik"; done
uv run --with pillow python slajdy.py
uv run --with pillow python wydruk.py
```
