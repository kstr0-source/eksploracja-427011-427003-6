# Rejestr użycia AI

Każde użycie narzędzia AI (czat, asystent w edytorze) zapisz jako osobny wpis. Wpis bez kolumny „Jak sprawdziłem”
się nie liczy. Wymagane: co najmniej 8 kompletnych wpisów, w tym co najmniej 2 z decyzją „zmienione” albo „odrzucone”.
Prompty kopiuj dosłownie. Na obronie możesz zostać poproszony o pokazanie rozmowy.

## Wpis 1 — 2026-11-21 (przykład formatu; zastąp własnym)
**Cel:** chciałem sprawdzić, jak wczytać CSV z przecinkiem dziesiętnym w pandas.
**Prompt:** „Jak w pandas wczytać plik CSV, w którym separatorem jest średnik, a liczby mają przecinek dziesiętny?”
**Odpowiedź AI (skrót):** pd.read_csv(plik, sep=";", decimal=",").
**Jak sprawdziłem:** po wczytaniu df.dtypes pokazało float64 w kolumnach kwot; suma kolumny zgadza się z sumą w arkuszu (sprawdziłem 10 wierszy).
**Decyzja:** przyjęte.
