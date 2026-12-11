## Wpis 1 — 2026-12-10

**Cel:** Wybór odpowiedniego środowiska Python do uruchomienia notebooka.

**Prompt:** „python 3.13.5?”

**Odpowiedź AI (skrót):** AI zasugerowało wybranie środowiska Python 3.13.5.

**Jak sprawdziliśmy:** Podczas próby uruchomienia notebooka pojawił się komunikat o braku pakietu ipykernel. Próba instalacji pakietu również zakończyła się błędem z powodu braku modułu pip. Zmieniliśmy środowisko na Python 3.12.6, w którym notebook uruchomił się poprawnie.

**Decyzja:** Odrzucone – wykorzystaliśmy inne, działające środowisko Python.

---

## Wpis 2 — 2026-12-10

**Cel:** Weryfikacja podejrzenia występowania duplikatów.

**Prompt:** „Wciel się w rolę konsultanta ds. eksploracji danych. Realizujemy projekt dotyczący analizy opóźnień w płatnościach faktur. Według opisu zadania zbiór historyczny powinien zawierać 6000 faktur, natomiast po wczytaniu otrzymaliśmy 6120 wierszy. Podejrzewamy występowanie duplikatów. Jak możemy zweryfikować tę hipotezę za pomocą biblioteki pandas? Wyjaśnij różnicę między sprawdzaniem całych wierszy a sprawdzaniem identyfikatorów faktur. Nie usuwaj danych bez wcześniejszego uzasadnienia.”

**Odpowiedź AI (skrót):** AI zaproponowało wykorzystanie funkcji `duplicated()`, parametru `subset` oraz `keep=False`. Wyjaśniło różnicę między powtarzającymi się całymi wierszami a powtarzającymi się identyfikatorami.

**Jak sprawdziliśmy:** Uruchomiliśmy zaproponowane funkcje w notebooku. Otrzymaliśmy 120 powtórzeń całych wierszy, 120 powtórzeń identyfikatorów oraz 6000 unikalnych identyfikatorów faktur.

**Decyzja:** Przyjęte.

---

## Wpis 3 — 2026-12-10

**Cel:** Usunięcie potwierdzonych duplikatów.

**Prompt:** „Jakiej komendy użyć aby usunąć duplikaty?”

**Odpowiedź AI (skrót):** AI zaproponowało zastosowanie funkcji `drop_duplicates()`, która usuwa identyczne kopie wierszy, pozostawiając ich pierwsze wystąpienie.

**Jak sprawdziliśmy:** Po wykonaniu operacji liczba wierszy zmniejszyła się z 6120 do 6000. Ponowne sprawdzenie funkcją `duplicated().sum()` zwróciło 0.

**Decyzja:** Przyjęte.

---

## Wpis 4 — 2026-12-10

**Cel:** Określenie dalszych metod kontroli jakości danych.

**Prompt:** „Zweryfikowaliśmy występowanie duplikatów w zbiorze historycznym i usunęliśmy potwierdzone identyczne kopie rekordów. Chcemy teraz sprawdzić, czy nasze dane są odpowiedniej jakości do przeprowadzenia dalszej analizy opóźnień w płatnościach faktur.

Jakie elementy zbioru danych powinniśmy zweryfikować przed rozpoczęciem właściwej analizy eksploracyjnej? Wskaż metody dostępne w bibliotece pandas, wyjaśnij ich zastosowanie oraz uzasadnij, dlaczego poszczególne kontrole są istotne. Nie zakładaj z góry występowania konkretnych błędów i nie modyfikuj danych bez wcześniejszej diagnostyki.”

**Odpowiedź AI (skrót):** AI zaproponowało sprawdzenie struktury danych, brakujących wartości, typów kolumn, statystyk opisowych, spójności kategorii, unikalnych wartości oraz zgodności logicznej danych.

**Jak sprawdziliśmy:** Przeprowadziliśmy kontrolę brakujących wartości oraz statystyk opisowych. Nie wykryliśmy braków ani wartości liczbowych wykraczających poza przyjęte logiczne zakresy. Zauważyliśmy jednak, że część proponowanych funkcji dostarczała informacji uzyskanych już podczas wczytywania danych.

**Decyzja:** Zmienione – ograniczyliśmy powtarzające się kontrole i zdecydowaliśmy się grupować powiązane operacje w jednej komórce.

---

## Wpis 5 — 2026-12-10

**Cel:** Uporządkowanie struktury notebooka.

**Prompt:** „mam dopisywac w jednym kodzie to czy w kolejnych”

**Odpowiedź AI (skrót):** AI zaproponowało grupowanie kodu według wykonywanych czynności, zamiast tworzenia osobnej komórki dla każdej linijki.

**Jak sprawdziliśmy:** Podczas dalszej pracy zastosowaliśmy tę zasadę, między innymi umieszczając przeliczenie walut i kontrolę poprawności wyników w jednej komórce. Kod wykonał się prawidłowo.

**Decyzja:** Przyjęte.

---

## Wpis 6 — 2026-12-10

**Cel:** Przywrócenie początkowej wersji notebooka w celu uporządkowania analizy.

**Prompt:** „jak wyzerowac notebooka? zeby byl jak na poczatu”

**Odpowiedź AI (skrót):** AI przedstawiło możliwość wyczyszczenia wyników notebooka oraz przywrócenia jego wcześniejszej wersji za pomocą Git.

**Jak sprawdziliśmy:** Ustaliliśmy identyfikator commita zawierającego pierwotny notebook. Po przywróceniu pliku ponownie rozpoczęliśmy analizę, zachowując pozostałe pliki projektu.

**Decyzja:** Przyjęte.

---

## Wpis 7 — 2026-12-10

**Cel:** Ustalenie właściwego sposobu ujednolicania kategorii branżowych.

**Prompt:** „handel i uslugi mamy zsumowac w jedno ?”

**Odpowiedź AI (skrót):** AI wskazało, że handel i usługi powinny pozostać oddzielnymi kategoriami. Ujednolicać należy wyłącznie różne zapisy oznaczające tę samą branżę.

**Jak sprawdziliśmy:** Porównaliśmy liczebności kategorii przed standaryzacją i po niej. Liczba różnych nazw branż zmniejszyła się z 11 do 6, natomiast liczba faktur pozostała bez zmian.

**Decyzja:** Przyjęte.

---

## Wpis 8 — 2026-12-10

**Cel:** Przeliczenie wartości faktur na wspólną walutę.

**Prompt:** „Ujednoliciliśmy nazwy branż w obu zbiorach danych. Liczba faktur pozostała bez zmian.
Zauważyliśmy, że w danych znajduje się kolumna `waluta`. Zgodnie z plikiem OPIS_DANYCH.md część faktur została wystawiona w euro, a kurs rozliczeniowy wynosi 4,30 zł za 1 EUR.
Uważamy, że przed dalszą analizą powinniśmy sprowadzić wszystkie kwoty do jednej waluty, aby móc je poprawnie porównywać.
Jak możemy sprawdzić występujące waluty, a następnie przeliczyć kwoty na PLN, zachowując oryginalne wartości? Zaproponuj prosty kod w pandas oraz sposób sprawdzenia poprawności przeliczeń. Unikaj niepotrzebnego rozdrabniania kodu.”

**Odpowiedź AI (skrót):** AI zaproponowało utworzenie dodatkowej kolumny `kwota_pln`, przeliczenie faktur w EUR po kursie 4,30 oraz pozostawienie oryginalnych wartości bez zmian.

**Jak sprawdziliśmy:** Wykryliśmy 1216 faktur w EUR w zbiorze historycznym oraz 296 w zbiorze nowych faktur. Porównaliśmy przykładowe kwoty przed przeliczeniem i po nim, np. 752,10 EUR odpowiada 3234,03 PLN. Po przeliczeniu w kolumnie `kwota_pln` nie wystąpiły brakujące wartości.

**Decyzja:** Zmienione – zastosowaliśmy alternatywne rozwiązanie wykorzystujące słownik kursów, funkcję `map()` i pętlę obsługującą oba zbiory danych. Dodaliśmy również kontrolę występowania nieobsługiwanych walut.