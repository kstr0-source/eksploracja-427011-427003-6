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

## 2026-12-13

- Zrobiliśmy: Rozpoczęliśmy sekcję 3. Analiza. Uruchomiliśmy notebook od początku (Restart & Run All) i dodaliśmy pierwszą komórkę EDA: liczebność klas zmiennej `opozniona_60`, porównanie kwot faktur opóźnionych i pozostałych oraz histogram kwot w PLN.
- Odkryliśmy: Ponad 60 dni po terminie zapłacono 350 z 6000 faktur (5,83%), więc model „zawsze zapłaci” miałby trafność ok. 94% i sama trafność nie wystarczy do oceny modelu. Faktury opóźnione mają wyższą medianę kwoty (7522 zł wobec 5234 zł), a rozkład kwot jest silnie prawoskośny.
- Problem / pytanie: Przy pierwszym uruchomieniu komórka pokazała 6120 faktur, ponieważ komórki wykonały się w złej kolejności i duplikaty nie zostały usunięte. Po Restart & Run All wynik był zgodny z punktami kontrolnymi. Zauważyliśmy też, że w kodzie branża IT ma nazwę `informatyka`, a w rachunku ręcznym `it`, i musimy zdecydować, jak to ujednolicić.
- Następny krok: Weryfikacja hipotezy 1, czyli porównanie odsetka opóźnień w grupach klientów o różnej historii spóźnień.

## 2026-12-14

- **Zrobiliśmy:** Zweryfikowaliśmy rachunek ręczny z wynikami notebooka. Zbudowaliśmy model regresji logistycznej, podzieliliśmy dane na zbiór treningowy i testowy oraz porównaliśmy wyniki z modelem naiwnym. Przy wsparciu AI przygotowaliśmy funkcje obliczające opłacalność telefonów, wybierające faktury i porównujące strategie. Zweryfikowaliśmy hipotezę H3, przygotowaliśmy wykres opłacalności oraz wygenerowaliśmy i sprawdziliśmy plik `wyniki/decyzja.csv`.
- **Odkryliśmy:** Model regresji logistycznej osiągnął ROC AUC na poziomie 0,7065. Spośród 1500 nowych faktur 1041 kwalifikuje się do opłacalnego kontaktu. Wybranie 150 faktur według oczekiwanej oszczędności daje korzyść netto wynoszącą 139 613,43 zł, czyli o 35 447,52 zł więcej niż strategia oparta wyłącznie na prawdopodobieństwie opóźnienia.
- **Problem / pytanie:** Model przy domyślnym progu klasyfikacji 0,5 nie rozpoznał żadnej opóźnionej faktury w zbiorze testowym. Po analizie rozkładu prawdopodobieństw zdecydowaliśmy się wykorzystać model do tworzenia rankingu faktur zamiast klasyfikowania ich na dwie grupy. Musimy uwzględnić to ograniczenie przy interpretacji wyników.
- **Następny krok:** Weryfikacja hipotez H1 i H2, opisanie ograniczeń analizy, uzupełnienie części opisowej notebooka. Na zakończenie sprawdzimy kompletność projektu i wykonamy Restart & Run All.

## 2026-12-15

- Zrobiliśmy: Uzupełniliśmy sekcję 5. Ograniczenia, dodaliśmy weryfikację hipotez H1 i H2 w sekcji 3 i przenieśliśmy komórkę z rozkładem prawdopodobieństw pod komórkę z metrykami. Uruchomiliśmy cały notebook od początku (Restart & Run All) bez błędów.
- Odkryliśmy: Odsetek faktur opóźnionych ponad 60 dni rośnie z historią spóźnień klienta (od 2,81% do 11,27% między skrajnymi kwartylami), a budownictwo wyraźnie odstaje od innych branż (12,64% wobec 3,62–5,47%).
- Problem / pytanie: Pobranie zmian z GitHuba zablokowały lokalne wyniki komórek; po sprawdzeniu, że kod się nie różni, odrzuciliśmy lokalne wyniki i pobraliśmy wersję zespołu. Usunęliśmy też zdublowaną komórkę sekcji 5 i poprawiliśmy kolejność komórek, która powodowałaby błąd przy uruchomieniu od początku.
- Następny krok: Uzupełnienie rejestru AI o dzisiejsze konsultacje i przygotowanie do obrony, zaczynając od rachunku ręcznego.

## 2026-12-16

- Zrobiliśmy: Przeprowadziliśmy końcowy przegląd notebooka. Uzupełniliśmy opis pytania biznesowego, wykorzystywanych danych i znaczenia kolumn. Dodaliśmy kontrolę duplikatów nowych faktur oraz uzasadnienie ujednolicenia nazw branż. Poprawiliśmy rachunek ręczny i usunęliśmy pozostałości instrukcji z szablonu notebooka.
- Odkryliśmy: Wszystkie trzy hipotezy zostały zweryfikowane, a skrypt kontrolny potwierdził spełnienie warunków dopuszczenia do obrony. Na moment kontroli repozytorium zawierało 22 commity wykonane w ciągu 7 różnych dni.
- Problem / pytanie: Wykryliśmy niespójność nazwy branży informatycznej między rachunkiem ręcznym a notebookiem oraz braki w części opisowej. Poprawiliśmy te elementy bez zmiany modelu i wyników analizy.
- Następny krok: Uzupełnienie rejestru AI, wykonanie końcowego Restart & Run All, sprawdzenie kompletności repozytorium, zapisanie zmian na GitHubie oraz przygotowanie do obrony projektu.