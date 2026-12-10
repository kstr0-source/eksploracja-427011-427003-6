# T06. Do których firm zadzwonić przed terminem płatności?

Zestaw danych dla indeksu **6**. Dane są wyłącznie Twoje: inni studenci mają inne liczby i inne problemy w danych.

## Sytuacja
Hurtownia ma historię 6000 faktur dla klientów firmowych z informacją, czy zapłacono ponad 60 dni po terminie. Dział należności może wykonać 150 telefonów przypominających przed terminem płatności nowych faktur. Telefon zmniejsza ryzyko opóźnienia o 40%; opóźniona faktura oznacza średnio stratę 50% jej kwoty (koszty windykacji, odpisy). Telefon kosztuje 25 zł. Część faktur wystawiono w euro; kurs rozliczeniowy 4,30 zł.

## Pytanie
Do których 150 faktur zadzwonić, żeby oczekiwana oszczędność była największa?

## Parametry z opisu biznesowego
- wartość telefonu = p(opóźnienia) × 0,40 × 0,50 × kwota [zł] − 25 zł
- limit: 150 telefonów

## Pliki
### dane/historia.csv
| kolumna | znaczenie |
|---|---|
| id_faktury | identyfikator |
| branza | branża klienta |
| wiek_firmy_lat | wiek firmy |
| liczba_faktur_hist | wcześniejsze faktury |
| odsetek_spoznien_hist | odsetek wcześniejszych spóźnień |
| termin_dni | termin płatności |
| waluta | PLN / EUR |
| kwota | kwota w walucie faktury |
| opozniona_60 | 1 = zapłacona > 60 dni po terminie |
| … | w niektórych zestawach dodatkowe kolumny z księgowości |

### dane/nowe_faktury.csv
| kolumna | znaczenie |
|---|---|
| … | te same cechy dla 1500 nowych faktur, bez opozniona_60 |

Pliki CSV: separator `;`, przecinek dziesiętny, kodowanie UTF-8. Opis kolumn podaje znaczenie zamierzone; dane mogą od niego odbiegać — to część zadania.

## Wynik decyzji
`wyniki/decyzja.csv`: id_faktury — najwyżej 150 wierszy. Wzór nagłówka: `dane/decyzja_wzor.csv`.

## Wzory plików wyników
| wzór w paczce | plik do oddania |
|---|---|
| `dane/punkty_kontrolne_wzor.json` | `wyniki/punkty_kontrolne.json` (wpisz liczby w miejsce null) |
| `dane/rachunek_reczny_wzor.xlsx` | `wyniki/rachunek_reczny.xlsx` |
| `dane/decyzja_wzor.csv` | `wyniki/decyzja.csv` |

## Punkty kontrolne (`wyniki/punkty_kontrolne.json`)
- `liczba_faktur_historia_po_czyszczeniu`: historia bez powtórzeń
- `odsetek_opoznionych_proc`: odsetek opóźnionych [%]
- `suma_kwot_historia_pln`: suma kwot historii w zł

## Wymagane elementy raportu (poza wspólnymi z regulaminu)
- macierz pomyłek i porównanie z modelem „zawsze zapłaci”
- uzasadnienie kolejności telefonów (p czy p × kwota?)
- krzywa: łączna wartość telefonów w zależności od liczby telefonów (1…500)

## Próbka ręczna
`dane/probka_reczna.csv` zawiera 8 identyfikatorów. Dla każdego pokaż w `wyniki/rachunek_reczny.xlsx` (bez Pythona; wzór: `dane/rachunek_reczny_wzor.xlsx`): wartości z pliku, co z nimi zrobiłeś i dlaczego, wartość po czyszczeniu i wkład tego wiersza w wynik. Obrona zaczyna się od tych wierszy.
