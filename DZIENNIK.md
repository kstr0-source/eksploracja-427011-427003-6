# Dziennik pracy

Po każdej sesji pracy dopisz wpis (3–6 zdań): co zrobiłeś, co odkryłeś, jaki problem napotkałeś, co dalej.
Nagłówek wpisu to data w formacie RRRR-MM-DD.

## 2026-12-10

- Zrobiliśmy: Przygotowaliśmy środowisko pracy w GitHub Codespaces, wczytaliśmy oba zbiory danych i przeprowadziliśmy kontrolę ich jakości.
- Odkryliśmy: W danych historycznych występowało 120 identycznych duplikatów oraz niejednolite nazwy branż. Część faktur była wystawiona w euro, dlatego przeliczyliśmy ich wartości na PLN zgodnie z kursem podanym w opisie zadania.
- Problem / pytanie: Napotkaliśmy problem z uruchomieniem notebooka w Pythonie 3.13.5, który rozwiązaliśmy poprzez zmianę środowiska na Python 3.12.6.
- Następny krok: Obliczenie punktów kontrolnych, zapis wyników do pliku JSON oraz sprawdzenie poprawności dotychczas wykonanej analizy.

## 2026-12-11

- Zrobiliśmy: Zakończyliśmy etap czyszczenia danych, obliczyliśmy punkty kontrolne i zapisaliśmy je w pliku `wyniki/punkty_kontrolne.json`. Przygotowaliśmy również rachunek ręczny dla ośmiu wskazanych faktur w Excelu.
- Odkryliśmy: Po oczyszczeniu danych historycznych pozostało 6000 faktur, z czego 5,83% było opóźnionych ponad 60 dni, a ich łączna wartość wyniosła 53 042 518,39 zł.
- Problem / pytanie: Zauważyliśmy różnicę wynikającą z zaokrąglania kwot po przeliczeniu walut. Zdecydowaliśmy się zachować pełną precyzję obliczeń i zaokrąglać dopiero wynik końcowy.
- Następny krok: Sprawdzenie rachunku ręcznego i umieszczenie go w repozytorium.

## 2026-12-12

- Zrobiliśmy: Umieściliśmy rachunek ręczny w repozytorium, uporządkowaliśmy rejestr konsultacji AI i ponownie uruchomiliśmy skrypt sprawdzający projekt.
- Odkryliśmy: Spełniliśmy wymagania dotyczące liczby commitów, dni z commitami oraz liczby udokumentowanych konsultacji AI.
- Problem / pytanie: Napotkaliśmy konflikt podczas scalania zmian z GitHuba i Codespaces. Rozwiązaliśmy go, zachowując kompletną wersję rejestru AI oraz poprawiając format nagłówków.
- Następny krok: Przeprowadzenie analizy eksploracyjnej danych, weryfikacja hipotez oraz przygotowanie modelu predykcyjnego.