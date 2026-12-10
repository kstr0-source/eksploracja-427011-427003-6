# Rejestr użycia AI

Każde użycie narzędzia AI (czat, asystent w edytorze) zapisz jako osobny wpis. Wpis bez kolumny „Jak sprawdziłem”
się nie liczy. Wymagane: co najmniej 8 kompletnych wpisów, w tym co najmniej 2 z decyzją „zmienione” albo „odrzucone”.
Prompty kopiuj dosłownie. Na obronie możesz zostać poproszony o pokazanie rozmowy.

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

**Decyzja:** Zmienione – ograniczyliśmy powtarzające się kontrole i zdecydow
