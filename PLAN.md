# \# Plan analizy — T06. Do których firm zadzwonić przed terminem płatności?

# 

# \## Pytanie biznesowe własnymi słowami

# 

# Hurtownia ma 1500 nowych faktur, a dział należności może wykonać do 150 telefonów przypominających. Chcemy ustalić, w sprawie których faktur warto zadzwonić w pierwszej kolejności. Skorzystamy z historii płatności, żeby oszacować ryzyko zapłaty ponad 60 dni po terminie. Na końcu przygotujemy listę faktur do kontaktu i podamy, ile hurtownia może według naszych obliczeń zaoszczędzić po odjęciu kosztów telefonów.

# 

# \## Hipotezy

# 

# \- Klienci, którzy często spóźniali się z płatnościami w przeszłości, częściej płacą ponad 60 dni po terminie. Sprawdzimy to, porównując grupy klientów o różnej historii spóźnień.

# \- W niektórych branżach opóźnienia ponad 60 dni zdarzają się częściej niż w innych. Ujednolicimy nazwy branż i sprawdzimy, jaki procent faktur był opóźniony w każdej z nich oraz ile faktur liczyła każda grupa.

# \- Przy tej samej liczbie telefonów uwzględnienie kwoty faktury obok ryzyka opóźnienia pozwoli uzyskać większą szacowaną oszczędność. Porównamy dwie listy: jedną według samego ryzyka, a drugą według wyliczonej wartości telefonu.

# 

# \## Co może być nie tak z danymi

# 

# \- Sprawdzimy, czy w danych są braki, czy kolumny mają właściwe typy i czy wartości mieszczą się w sensownych zakresach. Na przykład sprawdzimy, czy kwoty i terminy płatności są dodatnie.

# \- Zobaczymy, czy numery faktur się powtarzają i czy powtórzone wiersze mają takie same dane.

# \- Sprawdzimy, czy ta sama branża występuje pod kilkoma nazwami. Jeśli tak, ujednolicimy zapisy.

# \- Sprawdzimy, w jakich walutach wystawiono faktury. Kwoty w euro przeliczymy po kursie 4,30 zł za 1 EUR.

# \- Do przewidywania opóźnień użyjemy informacji, które hurtownia ma przed wykonaniem telefonu. Kolumna `opozniona\\\\\\\_60` posłuży nam do uczenia modelu i sprawdzenia jego wyników.

# 

# \## Plan analizy

# 

# 1\. Wczytamy `historia.csv` i `nowe\\\\\\\_faktury.csv`. W notebooku opiszemy, jakie problemy znaleźliśmy w danych i jak je rozwiązaliśmy.

# 2\. Po oczyszczeniu historii policzymy liczbę faktur, procent faktur opóźnionych ponad 60 dni i sumę kwot w złotych. Wyniki zapiszemy w `wyniki/punkty\\\\\\\_kontrolne.json`.

# 3\. Dla 8 wskazanych faktur wykonamy obliczenia w Excelu i porównamy je z wynikami z notebooka.

# 4\. Podzielimy historię na część do uczenia i część do testowania modelu. W obu częściach zachowamy podobny udział opóźnionych faktur. Zaczniemy od regresji logistycznej, żeby oszacować prawdopodobieństwo opóźnienia.

# 5\. Na danych testowych porównamy model z prostą regułą, która zakłada, że każda faktura zostanie opłacona najpóźniej 60 dni po terminie. Pokażemy macierze pomyłek i sprawdzimy, ile rzeczywistych opóźnień wykrywa model.

# 6\. Oszacujemy ryzyko opóźnienia dla nowych faktur i porównamy kolejność telefonów według ryzyka oraz według oczekiwanej oszczędności. Przygotujemy też wykres pokazujący, jak zmienia się łączna szacowana oszczędność przy liczbie telefonów od 1 do 500.

# 

# \## Jak przełożymy wynik na decyzję

# 

# Dla każdej nowej faktury policzymy, ile według naszych szacunków hurtownia może zaoszczędzić dzięki jednemu telefonowi.

# 

# Wartość telefonu w zł = prawdopodobieństwo opóźnienia ponad 60 dni × 0,40 × 0,50 × kwota faktury w zł − 25 zł

# 

# Ułożymy faktury od najwyższej do najniższej wartości telefonu i wybierzemy maksymalnie 150 faktur z wynikiem powyżej zera. Ich identyfikatory zapiszemy w kolumnie `id\\\\\\\_faktury` w pliku `wyniki/decyzja.csv`. Na końcu zsumujemy wartości telefonów dla wybranych faktur, żeby podać łączną szacowaną oszczędność.



