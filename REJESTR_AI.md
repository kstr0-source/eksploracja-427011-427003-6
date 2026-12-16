## Wpis 1 — 2026-12-10

**Cel:** Wybór odpowiedniego środowiska Python do uruchomienia notebooka.

**Prompt:** „python 3.13.5?”

**Odpowiedź AI (skrót):** AI zasugerowało wybranie środowiska Python 3.13.5.

**Jak sprawdziłem:** Podczas próby uruchomienia notebooka pojawił się komunikat o braku pakietu ipykernel. Próba instalacji pakietu również zakończyła się błędem z powodu braku modułu pip. Zmieniliśmy środowisko na Python 3.12.6, w którym notebook uruchomił się poprawnie.

**Decyzja:** Odrzucone – wykorzystaliśmy inne, działające środowisko Python.

---

## Wpis 2 — 2026-12-10

**Cel:** Weryfikacja podejrzenia występowania duplikatów.

**Prompt:** „Wciel się w rolę konsultanta ds. eksploracji danych. Realizujemy projekt dotyczący analizy opóźnień w płatnościach faktur. Według opisu zadania zbiór historyczny powinien zawierać 6000 faktur, natomiast po wczytaniu otrzymaliśmy 6120 wierszy. Podejrzewamy występowanie duplikatów. Jak możemy zweryfikować tę hipotezę za pomocą biblioteki pandas? Wyjaśnij różnicę między sprawdzaniem całych wierszy a sprawdzaniem identyfikatorów faktur. Nie usuwaj danych bez wcześniejszego uzasadnienia.”

**Odpowiedź AI (skrót):** AI zaproponowało wykorzystanie funkcji `duplicated()`, parametru `subset` oraz `keep=False`. Wyjaśniło różnicę między powtarzającymi się całymi wierszami a powtarzającymi się identyfikatorami.

**Jak sprawdziłem:** Uruchomiliśmy zaproponowane funkcje w notebooku. Otrzymaliśmy 120 powtórzeń całych wierszy, 120 powtórzeń identyfikatorów oraz 6000 unikalnych identyfikatorów faktur.

**Decyzja:** Przyjęte.

---

## Wpis 3 — 2026-12-10

**Cel:** Usunięcie potwierdzonych duplikatów.

**Prompt:** „Jakiej komendy użyć aby usunąć duplikaty?”

**Odpowiedź AI (skrót):** AI zaproponowało zastosowanie funkcji `drop_duplicates()`, która usuwa identyczne kopie wierszy, pozostawiając ich pierwsze wystąpienie.

**Jak sprawdziłem:** Po wykonaniu operacji liczba wierszy zmniejszyła się z 6120 do 6000. Ponowne sprawdzenie funkcją `duplicated().sum()` zwróciło 0.

**Decyzja:** Przyjęte.

---

## Wpis 4 — 2026-12-10

**Cel:** Określenie dalszych metod kontroli jakości danych.

**Prompt:** „Zweryfikowaliśmy występowanie duplikatów w zbiorze historycznym i usunęliśmy potwierdzone identyczne kopie rekordów. Chcemy teraz sprawdzić, czy nasze dane są odpowiedniej jakości do przeprowadzenia dalszej analizy opóźnień w płatnościach faktur.

Jakie elementy zbioru danych powinniśmy zweryfikować przed rozpoczęciem właściwej analizy eksploracyjnej? Wskaż metody dostępne w bibliotece pandas, wyjaśnij ich zastosowanie oraz uzasadnij, dlaczego poszczególne kontrole są istotne. Nie zakładaj z góry występowania konkretnych błędów i nie modyfikuj danych bez wcześniejszej diagnostyki.”

**Odpowiedź AI (skrót):** AI zaproponowało sprawdzenie struktury danych, brakujących wartości, typów kolumn, statystyk opisowych, spójności kategorii, unikalnych wartości oraz zgodności logicznej danych.

**Jak sprawdziłem:** Przeprowadziliśmy kontrolę brakujących wartości oraz statystyk opisowych. Nie wykryliśmy braków ani wartości liczbowych wykraczających poza przyjęte logiczne zakresy. Zauważyliśmy jednak, że część proponowanych funkcji dostarczała informacji uzyskanych już podczas wczytywania danych.

**Decyzja:** Zmienione – ograniczyliśmy powtarzające się kontrole i zdecydowaliśmy się grupować powiązane operacje w jednej komórce.

---

## Wpis 5 — 2026-12-10

**Cel:** Uporządkowanie struktury notebooka.

**Prompt:** „mam dopisywac w jednym kodzie to czy w kolejnych”

**Odpowiedź AI (skrót):** AI zaproponowało grupowanie kodu według wykonywanych czynności, zamiast tworzenia osobnej komórki dla każdej linijki.

**Jak sprawdziłem:** Podczas dalszej pracy zastosowaliśmy tę zasadę, między innymi umieszczając przeliczenie walut i kontrolę poprawności wyników w jednej komórce. Kod wykonał się prawidłowo.

**Decyzja:** Przyjęte.

---

## Wpis 6 — 2026-12-10

**Cel:** Przywrócenie początkowej wersji notebooka w celu uporządkowania analizy.

**Prompt:** „jak wyzerowac notebooka? zeby byl jak na poczatu”

**Odpowiedź AI (skrót):** AI przedstawiło możliwość wyczyszczenia wyników notebooka oraz przywrócenia jego wcześniejszej wersji za pomocą Git.

**Jak sprawdziłem:** Ustaliliśmy identyfikator commita zawierającego pierwotny notebook. Po przywróceniu pliku ponownie rozpoczęliśmy analizę, zachowując pozostałe pliki projektu.

**Decyzja:** Przyjęte.

---

## Wpis 7 — 2026-12-10

**Cel:** Ustalenie właściwego sposobu ujednolicania kategorii branżowych.

**Prompt:** „handel i uslugi mamy zsumowac w jedno ?”

**Odpowiedź AI (skrót):** AI wskazało, że handel i usługi powinny pozostać oddzielnymi kategoriami. Ujednolicać należy wyłącznie różne zapisy oznaczające tę samą branżę.

**Jak sprawdziłem:** Porównaliśmy liczebności kategorii przed standaryzacją i po niej. Liczba różnych nazw branż zmniejszyła się z 11 do 6, natomiast liczba faktur pozostała bez zmian.

**Decyzja:** Przyjęte.

---

## Wpis 8 — 2026-12-10

**Cel:** Przeliczenie wartości faktur na wspólną walutę.

**Prompt:** „Ujednoliciliśmy nazwy branż w obu zbiorach danych. Liczba faktur pozostała bez zmian.
Zauważyliśmy, że w danych znajduje się kolumna `waluta`. Zgodnie z plikiem OPIS_DANYCH.md część faktur została wystawiona w euro, a kurs rozliczeniowy wynosi 4,30 zł za 1 EUR.
Uważamy, że przed dalszą analizą powinniśmy sprowadzić wszystkie kwoty do jednej waluty, aby móc je poprawnie porównywać.
Jak możemy sprawdzić występujące waluty, a następnie przeliczyć kwoty na PLN, zachowując oryginalne wartości? Zaproponuj prosty kod w pandas oraz sposób sprawdzenia poprawności przeliczeń. Unikaj niepotrzebnego rozdrabniania kodu.”

**Odpowiedź AI (skrót):** AI zaproponowało utworzenie dodatkowej kolumny `kwota_pln`, przeliczenie faktur w EUR po kursie 4,30 oraz pozostawienie oryginalnych wartości bez zmian.

**Jak sprawdziłem:** Wykryliśmy 1216 faktur w EUR w zbiorze historycznym oraz 296 w zbiorze nowych faktur. Porównaliśmy przykładowe kwoty przed przeliczeniem i po nim, np. 752,10 EUR odpowiada 3234,03 PLN. Po przeliczeniu w kolumnie `kwota_pln` nie wystąpiły brakujące wartości.

**Decyzja:** Zmienione – zastosowaliśmy alternatywne rozwiązanie wykorzystujące słownik kursów, funkcję `map()` i pętlę obsługującą oba zbiory danych. Dodaliśmy również kontrolę występowania nieobsługiwanych walut.



## Wpis 9 — 2026-12-14

**Cel:** Weryfikacja zgodności rachunku ręcznego z wynikami notebooka.

**Prompt:** [Rekonstrukcja] Jak możemy sprawdzić, czy wyniki czyszczenia danych w Pythonie są zgodne z naszym rachunkiem ręcznym wykonanym w Excelu dla ośmiu faktur?

**Odpowiedź AI (skrót):** AI zaproponowało ponowne wczytanie surowych danych historycznych oraz identyfikatorów faktur z próbki ręcznej. Przygotowało kod porównujący dane przed czyszczeniem i po nim, liczbę rekordów, sumę kwot w PLN oraz liczbę opóźnionych faktur.

**Jak sprawdziłem:** Uruchomiliśmy kod i porównaliśmy wyniki z arkuszem Excel. Przed czyszczeniem otrzymaliśmy 9 rekordów, a po czyszczeniu 8 unikalnych faktur o łącznej wartości 62 259,74 zł, w tym jedną fakturę opóźnioną ponad 60 dni.

**Decyzja:** Przyjęte — wyniki liczbowe były zgodne z rachunkiem ręcznym.

## Wpis 10 — 2026-12-14

**Cel:** Budowa i ocena modelu regresji logistycznej.

**Prompt:** [Rekonstrukcja] Jak możemy zbudować model regresji logistycznej przewidujący prawdopodobieństwo opóźnienia faktury ponad 60 dni, a następnie ocenić jego skuteczność i porównać go z modelem naiwnym?

**Odpowiedź AI (skrót):** AI zaproponowało podział danych w proporcji 80/20 ze stratyfikacją, standaryzację zmiennych liczbowych, kodowanie branż oraz zastosowanie Pipeline. Przygotowało również kod obliczający metryki klasyfikacji, macierze pomyłek i rozkład przewidywanych prawdopodobieństw.

**Jak sprawdziłem:** Wytrenowaliśmy model na 4800 fakturach i przetestowaliśmy go na 1200. Uzyskaliśmy Accuracy 0,9417, Recall 0, Precision 0 oraz ROC AUC 0,7065. Sprawdziliśmy macierze pomyłek oraz histogram prawdopodobieństw.

**Decyzja:** Przyjęte — model wykorzystaliśmy do szacowania prawdopodobieństw i tworzenia rankingu faktur, uwzględniając jego ograniczenia przy domyślnym progu klasyfikacji.

## Wpis 11 — 2026-12-14

**Cel:** Opracowanie i przetestowanie sposobu wyboru najbardziej opłacalnych telefonów oraz weryfikacja H3.

**Prompt:** [Rekonstrukcja] Jak obliczyć oczekiwaną oszczędność netto z telefonu, wybrać maksymalnie 150 najbardziej opłacalnych faktur oraz porównać wybór według ryzyka z wyborem uwzględniającym wartość faktury?

**Odpowiedź AI (skrót):** AI zaproponowało wzór uwzględniający prawdopodobieństwo opóźnienia, skuteczność telefonu, udział straty, kwotę faktury oraz koszt telefonu. Przygotowało funkcje wyboru faktur, porównania strategii i tworzenia wykresu narastającej oszczędności.

**Jak sprawdziłem:** Sprawdziliśmy wzór na przykładowej fakturze o wartości 10 000 zł i prawdopodobieństwie opóźnienia 20%, uzyskując 375 zł. Przetestowaliśmy wybór na czterech przykładowych fakturach. Następnie zastosowaliśmy rozwiązanie do 1500 nowych faktur. Strategia według ryzyka dała oczekiwaną oszczędność 104 165,91 zł, a strategia według wartości telefonu 139 613,43 zł. Przygotowaliśmy również wykres opłacalności dla zakresu od 1 do 500 telefonów.

**Decyzja:** Przyjęte — rozwiązanie poprawnie realizowało założenia biznesowe i wspierało hipotezę H3 w ramach przyjętego modelu.

## Wpis 12 — 2026-12-14

**Cel:** Zapis i kontrola końcowej decyzji biznesowej.

**Prompt:** mamy wkyres co teraz

**Odpowiedź AI (skrót):** AI zaproponowało zapisanie wybranych faktur do pliku `wyniki/decyzja.csv`, a następnie ponowne wczytanie pliku i sprawdzenie liczby rekordów, duplikatów, nazw kolumn oraz poprawności identyfikatorów.

**Jak sprawdziłem:** Zapisaliśmy plik zawierający 150 faktur. Koszt telefonów wyniósł 3750 zł, a oczekiwana oszczędność netto 139 613,43 zł. Kontrola wykazała brak duplikatów, poprawną nazwę kolumny `id_faktury` oraz zgodność wszystkich identyfikatorów ze zbiorem nowych faktur.

**Decyzja:** Przyjęte — plik wynikowy przeszedł wszystkie przeprowadzone kontrole.

## Wpis 13 — 2026-12-15

**Cel:** Weryfikacja hipotez H1 i H2.

**Prompt:** Jak sprawdzić zależność między historią wcześniejszych spóźnień a opóźnieniami ponad 60 dni oraz porównać odsetek opóźnionych faktur w poszczególnych branżach?

**Odpowiedź AI (skrót):** W notebooku zastosowano podział faktur na kwartyle według historii spóźnień oraz grupowanie faktur według branży. Wyniki przedstawiono w tabelach i na wykresach słupkowych.

**Jak sprawdziłem:** W kolejnych kwartylach otrzymaliśmy odsetki opóźnień wynoszące 2,81%, 3,84%, 5,46% i 11,27%. W budownictwie odnotowaliśmy 12,64% opóźnionych faktur, podczas gdy w pozostałych branżach odsetek wynosił od 3,62% do 5,47%.

**Decyzja:** Uzyskane wyniki były zgodne z hipotezami H1 i H2, jednak nie stanowią dowodu związku przyczynowego.

## Wpis 14 — 2026-12-15

**Cel:** Krytyczna ocena modelu i ograniczeń przeprowadzonej analizy.

**Prompt:**  Jakie ograniczenia powinniśmy uwzględnić w naszej analizie, biorąc pod uwagę wyniki regresji logistycznej, nierównowagę klas i przyjęte założenia biznesowe?

**Odpowiedź AI (skrót):** W notebooku uwzględniono ograniczenia związane z jakością modelu, brakiem weryfikacji kalibracji prawdopodobieństw, losowym podziałem danych oraz wpływem największych faktur na oczekiwaną oszczędność.

**Jak sprawdziłem:** Odnieśliśmy opis ograniczeń do rzeczywistych wyników modelu. Uwzględniliśmy ROC AUC na poziomie około 0,71, zerową czułość przy domyślnym progu oraz fakt, że dwie największe pozycje w rankingu odpowiadały za około 31% oczekiwanej oszczędności.

**Decyzja:**  Ograniczenia zostały uwzględnione w sekcji 5 notebooka.

## Wpis 15 — 2026-12-16

**Cel:** Ocena stopnia ukończenia projektu i ustalenie pozostałych prac.

**Prompt:**

https://github.com/kstr0-source/eksploracja-427011-427003-6

Oceń ile zostało do zrobienia

**Odpowiedź AI (skrót):** AI oszacowało stopień ukończenia projektu na około 85%. Zaproponowało pobranie aktualnych zmian z repozytorium i uruchomienie skryptu kontrolnego.

**Jak sprawdziłem:** Wykonaliśmy polecenia `git pull --ff-only`, `git status` oraz `python sprawdz_repo.py`. Skrypt potwierdził spełnienie wszystkich warunków dopuszczenia do obrony. Repozytorium zawierało 22 commity wykonane w ciągu 7 różnych dni oraz 6 wpisów w dzienniku.

**Decyzja:** Zmienione — początkowa ocena AI nie uwzględniała najnowszych zmian drugiego członka zespołu. Po sprawdzeniu aktualnego stanu repozytorium ustaliliśmy, że wszystkie wymagania formalne zostały spełnione.

## Wpis 16 — 2026-12-16

**Cel:** Ustalenie zakresu końcowych poprawek notebooka.

**Prompt:** Powiedz mi krok po kroku co jest do poprawki.

**Odpowiedź AI (skrót):** AI zaproponowało uzupełnienie opisu danych, kontrolę brakujących wartości i duplikatów, uzasadnienie czyszczenia danych, ujednolicenie rachunku ręcznego oraz uporządkowanie notebooka.

**Jak sprawdziłem:** Porównaliśmy propozycje AI z aktualną zawartością notebooka. Uzupełniliśmy opis pytania biznesowego i znaczenie kolumn, dodaliśmy kontrolę duplikatów nowych faktur oraz uzasadnienie ujednolicenia nazw branż. Poprawiliśmy także nazwę branży informatycznej w rachunku ręcznym.

**Decyzja:** Zmienione — wykorzystaliśmy część zaproponowanych poprawek, ale pominęliśmy dodatkową komórkę kontroli braków i zakresów wartości.