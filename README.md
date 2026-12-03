# Projekt zaliczeniowy: Eksploracja danych

1. Na stronie szablonu kliknij **Use this template → Create a new repository**, nazwa `eksploracja-<numer>_<temat>`, widoczność **Private**. (Jeśli dostałeś szablon jako zip: utwórz puste prywatne repozytorium i wgraj do niego zawartość zipa.)
2. Wgraj do repozytorium swój zestaw danych: folder `dane/` i plik `OPIS_DANYCH.md` z paczki `<indeks>_<temat>.zip`.
3. Dodaj prowadzącego jako współpracownika (Settings → Collaborators).
4. Code → Codespaces → Create codespace. Biblioteki z `requirements.txt` instalują się same przy pierwszym uruchomieniu (jeśli nie: `pip install -r requirements.txt`).
5. Pracuj w `projekt.ipynb`. Zapisuj zmiany często: `git add -A && git commit -m "co zrobiłem" && git push`.
6. Przed każdym kamieniem milowym: `python sprawdz_repo.py`.

Pliki do uzupełnienia:

| plik | co zawiera | kiedy |
|---|---|---|
| `PLAN.md` | pytanie, hipotezy, plan analizy | przed analizą (kamień 1) |
| `DZIENNIK.md` | krótkie wpisy po każdej sesji pracy | na bieżąco |
| `REJESTR_AI.md` | każde użycie AI: cel, prompt, odpowiedź, sprawdzenie, decyzja | na bieżąco |
| `projekt.ipynb` | cała analiza, wykonana od początku | kamienie 1–3 |
| `wyniki/punkty_kontrolne.json` | liczby kontrolne z Twoich danych (wzór: `dane/punkty_kontrolne_wzor.json`) | kamień 1 |
| `wyniki/rachunek_reczny.xlsx` | 8 wierszy z `dane/probka_reczna.csv` policzonych ręcznie (wzór: `dane/rachunek_reczny_wzor.xlsx`) | kamień 2 |
| `wyniki/decyzja.csv` | decyzja w formacie z `dane/decyzja_wzor.csv` | kamień 3 |
