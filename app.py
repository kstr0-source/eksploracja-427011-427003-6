# Dashboard projektu T06 w Streamlit. Uruchomienie: streamlit run app.py
# Liczymy wszystko tymi samymi krokami co w projekt.ipynb, a wnioski czytamy prosto z notatnika.
import json

import matplotlib.pyplot as plt
import pandas as pd
import streamlit as st
from sklearn.compose import ColumnTransformer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, confusion_matrix, precision_score, recall_score, roc_auc_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

st.set_page_config(page_title="T06 - telefony przypominające", layout="wide")
st.title("T06: Do których firm zadzwonić przed terminem płatności?")
st.write("Dashboard projektu z Eksploracji danych (indeksy 427011, 427003). "
         "Liczymy wszystko tymi samymi krokami co w projekt.ipynb, a opisy pochodzą z notatnika.")

cechy_liczbowe = ["wiek_firmy_lat", "liczba_faktur_hist", "odsetek_spoznien_hist", "termin_dni", "kwota_pln"]
cechy = cechy_liczbowe + ["branza"]
kursy = {"PLN": 1.0, "EUR": 4.30}
mapowanie_branz = {"budowlanka": "budownictwo", "it": "informatyka"}


@st.cache_resource
def przygotuj():
    # Wczytujemy surowe dane, czyścimy je jak w notatniku i uczymy ten sam model (raz, potem z pamięci)
    wczytaj = lambda nazwa: pd.read_csv(f"dane/{nazwa}", sep=";", decimal=",", encoding="utf-8")
    surowa = wczytaj("historia.csv")
    nowe_surowe = wczytaj("nowe_faktury.csv")
    historia = surowa.drop_duplicates().copy()
    nowe = nowe_surowe.copy()
    for dane in (historia, nowe):
        dane["branza"] = dane["branza"].str.lower().replace(mapowanie_branz)
        dane["kwota_pln"] = dane["kwota"] * dane["waluta"].map(kursy)
    X_train, X_test, y_train, y_test = train_test_split(
        historia[cechy], historia["opozniona_60"], test_size=0.2, random_state=42, stratify=historia["opozniona_60"]
    )
    model = Pipeline([
        ("przetwarzanie", ColumnTransformer([
            ("liczbowe", StandardScaler(), cechy_liczbowe),
            ("kategoryczne", OneHotEncoder(handle_unknown="ignore"), ["branza"]),
        ])),
        ("regresja", LogisticRegression(max_iter=1000)),
    ])
    model.fit(X_train, y_train)
    nowe["prawdopodobienstwo"] = model.predict_proba(nowe[cechy])[:, 1]
    probka = wczytaj("probka_reczna.csv")
    notatnik = json.load(open("projekt.ipynb", encoding="utf-8"))
    opisy = ["".join(c["source"]) for c in notatnik["cells"] if c["cell_type"] == "markdown"]
    return surowa, nowe_surowe, historia, nowe, model, X_test, y_test, probka, opisy


surowa, nowe_surowe, historia, nowe, model, X_test, y_test, probka, opisy = przygotuj()
nowe = nowe.copy()
zl = lambda x: f"{x:,.2f}".replace(",", " ").replace(".", ",") + " zł"
proc = lambda x: f"{x:.2f}".replace(".", ",") + "%"


def opis(poczatek):
    # Pokazujemy komórkę Markdown z notatnika, która zaczyna się od podanego nagłówka (bez samego nagłówka)
    for tekst in opisy:
        if tekst.startswith(poczatek):
            st.markdown(tekst.split("\n", 1)[1] if "\n" in tekst else "")
            return
    st.caption(f"Brak w notatniku komórki „{poczatek}”.")


# Suwaki: domyślnie wartości z opisu zadania
st.sidebar.header("Parametry decyzji")
st.sidebar.caption("Domyślnie wartości z OPIS_DANYCH.md. Zmiana to tylko symulacja.")
limit = st.sidebar.slider("Maksymalna liczba telefonów", 10, 500, 150, step=10)
skutecznosc = st.sidebar.slider("Skuteczność telefonu [%]", 0, 100, 40, step=5) / 100
strata = st.sidebar.slider("Strata przy opóźnieniu [% kwoty]", 0, 100, 50, step=5) / 100
koszt = st.sidebar.slider("Koszt telefonu [zł]", 0, 100, 25, step=5)
domyslne = (limit, skutecznosc, strata, koszt) == (150, 0.40, 0.50, 25)

# Wartość telefonu = p × skuteczność × strata × kwota − koszt; wybieramy do limitu faktur z dodatnią wartością
nowe["wartosc_telefonu"] = nowe["prawdopodobienstwo"] * skutecznosc * strata * nowe["kwota_pln"] - koszt
ranking = nowe.sort_values("wartosc_telefonu", ascending=False)
wybrane = ranking[ranking["wartosc_telefonu"] > 0].head(limit)
srednia = historia["opozniona_60"].mean() * 100

zakladki = st.tabs(["Projekt", "Jakość danych", "Rachunek ręczny", "EDA", "Hipotezy H1 i H2",
                    "Model", "Decyzja", "Strategie (H3)", "Ograniczenia"])

with zakladki[0]:
    k1, k2, k3, k4 = st.columns(4)
    k1.metric("Faktury w historii (po czyszczeniu)", len(historia))
    k2.metric("Opóźnione ponad 60 dni", proc(srednia))
    k3.metric("Nowe faktury", len(nowe))
    k4.metric("Oczekiwana oszczędność (150 telefonów)", zl(wybrane["wartosc_telefonu"].sum()) if domyslne else "zmienione parametry")
    st.subheader("Wzór na wartość telefonu")
    st.latex(r"\text{wartość} = p \times 0{,}40 \times 0{,}50 \times \text{kwota [zł]} - 25\ \text{zł}")
    st.write("p to prawdopodobieństwo zapłaty ponad 60 dni po terminie, oszacowane regresją logistyczną. "
             "Dzwonimy do maksymalnie 150 faktur z najwyższą dodatnią wartością.")
    st.subheader("Punkty kontrolne")
    zapisane = json.load(open("wyniki/punkty_kontrolne.json", encoding="utf-8"))
    kontrola = pd.DataFrame({
        "Punkt kontrolny": ["liczba_faktur_historia_po_czyszczeniu", "odsetek_opoznionych_proc", "suma_kwot_historia_pln"],
        "Plik wyniki/punkty_kontrolne.json": [zapisane["liczba_faktur_historia_po_czyszczeniu"],
                                              zapisane["odsetek_opoznionych_proc"], zapisane["suma_kwot_historia_pln"]],
        "Policzone w aplikacji": [len(historia), srednia, round(historia["kwota_pln"].sum(), 2)],
    })
    st.dataframe(kontrola, hide_index=True)
    with st.expander("Pytanie i dane (z notatnika)"):
        opis("## 1. Pytanie i dane")

with zakladki[1]:
    k1, k2, k3 = st.columns(3)
    k1.metric("Wiersze w historii przed czyszczeniem", len(surowa))
    k2.metric("Identyczne kopie usunięte", int(surowa.duplicated().sum()))
    k3.metric("Faktury w EUR (historia / nowe)", f"{int((historia['waluta'] == 'EUR').sum())} / {int((nowe['waluta'] == 'EUR').sum())}")
    st.subheader("Nazwy branż przed i po ujednoliceniu")
    k1, k2 = st.columns(2)
    k1.write("**Przed** (historia bez duplikatów)")
    k1.dataframe(surowa.drop_duplicates()["branza"].value_counts().rename("liczba_faktur"))
    k2.write("**Po** (małe litery, budowlanka → budownictwo, it → informatyka)")
    k2.dataframe(historia["branza"].value_counts().rename("liczba_faktur"))
    opis("### Podsumowanie jakości danych")

with zakladki[2]:
    st.write("8 faktur z dane/probka_reczna.csv, policzonych też ręcznie w wyniki/rachunek_reczny.xlsx.")
    ids = probka["id_faktury"]
    st.write("**Przed czyszczeniem** (surowe wiersze z historia.csv)")
    st.dataframe(surowa[surowa["id_faktury"].isin(ids)], hide_index=True)
    po = historia[historia["id_faktury"].isin(ids)]
    st.write("**Po czyszczeniu**")
    st.dataframe(po[["id_faktury", "branza", "waluta", "kwota", "kwota_pln", "opozniona_60"]], hide_index=True)
    k1, k2, k3 = st.columns(3)
    k1.metric("Wiersze przed / po", f"{int(surowa['id_faktury'].isin(ids).sum())} / {len(po)}")
    k2.metric("Suma kwot po czyszczeniu", zl(po["kwota_pln"].sum()))
    k3.metric("Faktury opóźnione", int(po["opozniona_60"].sum()))
    opis("### Wnioski z rachunku ręcznego")

with zakladki[3]:
    k1, k2 = st.columns(2)
    klasy = historia["opozniona_60"].value_counts().rename("liczba_faktur").to_frame()
    klasy["procent"] = (klasy["liczba_faktur"] / len(historia) * 100).round(2)
    k1.write("**Zmienna celu: opozniona_60**")
    k1.dataframe(klasy)
    k2.write("**Kwoty w PLN wg klasy (0 = nie, 1 = opóźniona)**")
    k2.dataframe(historia.groupby("opozniona_60")["kwota_pln"].describe().round(2))
    fig, ax = plt.subplots(figsize=(8, 3.5))
    ax.hist(historia["kwota_pln"], bins=50)
    ax.set_title("Rozkład kwot faktur w historii (PLN)")
    ax.set_xlabel("Kwota w PLN")
    ax.set_ylabel("Liczba faktur")
    st.pyplot(fig)
    opis("### EDA: zmienna celu i kwoty faktur")

with zakladki[4]:
    grupy_spoznien = pd.qcut(historia["odsetek_spoznien_hist"], q=4)
    h1 = historia.groupby(grupy_spoznien, observed=True)["opozniona_60"].agg(
        liczba_faktur="count", liczba_opoznionych="sum", odsetek_opoznionych="mean")
    h2 = historia.groupby("branza")["opozniona_60"].agg(
        liczba_faktur="count", liczba_opoznionych="sum", odsetek_opoznionych="mean").sort_values("odsetek_opoznionych", ascending=False)
    k1, k2 = st.columns(2)
    for kolumna, tabela, tytul in [(k1, h1, "H1: wg historii spóźnień (kwartyle)"), (k2, h2, "H2: wg branży")]:
        tabela = tabela.copy()
        tabela.index = tabela.index.astype(str)
        tabela["odsetek_opoznionych"] = (tabela["odsetek_opoznionych"] * 100).round(2)
        kolumna.write(f"**{tytul}**")
        kolumna.dataframe(tabela)
        fig, ax = plt.subplots(figsize=(6, 4))
        ax.bar(tabela.index, tabela["odsetek_opoznionych"])
        ax.axhline(srednia, color="red", linestyle="--", label="Wszystkie faktury")
        ax.set_ylabel("Faktury opóźnione ponad 60 dni [%]")
        ax.tick_params(axis="x", rotation=30)
        ax.legend()
        kolumna.pyplot(fig)
    opis("### Weryfikacja hipotez H1 i H2")

with zakladki[5]:
    st.write(f"Regresja logistyczna, podział 80/20 ze stratyfikacją (random_state=42). "
             f"Ocena na zbiorze testowym: {len(y_test)} faktur, w tym {int(y_test.sum())} opóźnionych.")
    st.write("Cechy: " + ", ".join(cechy) + ".")
    y_pred = model.predict(X_test)
    y_proba = model.predict_proba(X_test)[:, 1]
    y_naiwny = [0] * len(y_test)
    miary = pd.DataFrame({
        "Miara": ["Accuracy", "Recall", "Precision", "ROC AUC"],
        "Model naiwny (zawsze zapłaci)": [accuracy_score(y_test, y_naiwny), recall_score(y_test, y_naiwny),
                                          precision_score(y_test, y_naiwny, zero_division=0), 0.5],
        "Regresja logistyczna": [accuracy_score(y_test, y_pred), recall_score(y_test, y_pred),
                                 precision_score(y_test, y_pred, zero_division=0), roc_auc_score(y_test, y_proba)],
    }).round(4)
    st.dataframe(miary, hide_index=True)
    k1, k2 = st.columns(2)
    for kolumna, nazwa, przewidziane in [(k1, "Model naiwny", y_naiwny), (k2, "Regresja logistyczna (próg 0,5)", y_pred)]:
        macierz = pd.DataFrame(confusion_matrix(y_test, przewidziane, labels=[0, 1]),
                               index=["naprawdę 0", "naprawdę 1"], columns=["przewidziano 0", "przewidziano 1"])
        kolumna.write(f"**Macierz pomyłek: {nazwa}**")
        kolumna.dataframe(macierz)
    fig, ax = plt.subplots(figsize=(8, 3.5))
    ax.hist(y_proba, bins=40)
    ax.axvline(0.5, color="red", linestyle="--", label="Domyślny próg 0,5")
    ax.set_title("Przewidywane prawdopodobieństwa opóźnienia (zbiór testowy)")
    ax.set_xlabel("Prawdopodobieństwo opóźnienia")
    ax.set_ylabel("Liczba faktur")
    ax.legend()
    st.pyplot(fig)
    st.caption(f"Najwyższe prawdopodobieństwo w zbiorze testowym: {y_proba.max():.3f}. Żadna faktura nie przekracza "
               "progu 0,5, dlatego miary przy progu są takie jak u modelu naiwnego. Do decyzji używamy prawdopodobieństw; "
               "ROC AUC pokazuje, jak dobrze model ustawia faktury według ryzyka (0,5 to zgadywanie).")

with zakladki[6]:
    k1, k2, k3 = st.columns(3)
    k1.metric("Liczba telefonów", len(wybrane))
    k2.metric("Koszt telefonów", zl(koszt * len(wybrane)))
    k3.metric("Oczekiwana oszczędność netto", zl(wybrane["wartosc_telefonu"].sum()))
    if domyslne:
        decyzja = pd.read_csv("wyniki/decyzja.csv")
        if set(decyzja["id_faktury"]) == set(wybrane["id_faktury"]):
            st.success("Lista 150 faktur zgadza się z wyniki/decyzja.csv z notatnika.")
        else:
            st.warning("Lista różni się od wyniki/decyzja.csv - sprawdźmy, czy kroki są takie same jak w notatniku.")
    else:
        st.info("Parametry różnią się od założeń zadania. To symulacja: plik wyniki/decyzja.csv się nie zmienia.")
    if len(wybrane) < limit:
        st.write(f"Tylko {len(wybrane)} faktur ma dodatnią wartość telefonu, więc nie wykorzystujemy całego limitu.")
    if len(wybrane) > 0:
        st.write(f"Najmniejsza wartość telefonu na liście: {zl(wybrane['wartosc_telefonu'].min())}.")
    st.dataframe(
        wybrane[["id_faktury", "branza", "kwota_pln", "prawdopodobienstwo", "wartosc_telefonu"]].round(3),
        hide_index=True,
    )
    st.download_button("Pobierz listę (id_faktury) jako CSV", wybrane[["id_faktury"]].to_csv(index=False),
                       file_name="decyzja.csv", mime="text/csv")
    krzywa = ranking["wartosc_telefonu"].head(500).cumsum().reset_index(drop=True)
    fig, ax = plt.subplots(figsize=(8, 4))
    ax.plot(range(1, len(krzywa) + 1), krzywa)
    ax.axvline(limit, color="red", linestyle="--", label=f"Limit {limit} telefonów")
    ax.set_title("Łączna wartość telefonów (1-500)")
    ax.set_xlabel("Liczba telefonów")
    ax.set_ylabel("Łączna wartość [zł]")
    ax.legend()
    st.pyplot(fig)
    opis("### Rekomendacja biznesowa")

with zakladki[7]:
    st.write("Porównujemy dwie listy o tej samej długości: według samego ryzyka p oraz według wartości telefonu (p i kwota).")
    po_ryzyku = nowe.sort_values("prawdopodobienstwo", ascending=False)
    s_ryzyko = po_ryzyku["wartosc_telefonu"].head(limit).sum()
    s_wartosc = ranking["wartosc_telefonu"].head(limit).sum()
    k1, k2, k3 = st.columns(3)
    k1.metric(f"Według ryzyka ({limit} telefonów)", zl(s_ryzyko))
    k2.metric(f"Według wartości ({limit} telefonów)", zl(s_wartosc))
    k3.metric("Różnica", zl(s_wartosc - s_ryzyko))
    wspolne = len(set(po_ryzyku["id_faktury"].head(limit)) & set(ranking["id_faktury"].head(limit)))
    st.write(f"Obie listy mają {wspolne} wspólnych faktur na {limit}.")
    fig, ax = plt.subplots(figsize=(8, 4))
    ax.plot(range(1, 501), po_ryzyku["wartosc_telefonu"].head(500).cumsum().values, label="Według ryzyka p")
    ax.plot(range(1, 501), ranking["wartosc_telefonu"].head(500).cumsum().values, label="Według wartości telefonu")
    ax.axvline(limit, color="red", linestyle="--")
    ax.set_xlabel("Liczba telefonów")
    ax.set_ylabel("Łączna wartość [zł]")
    ax.legend()
    st.pyplot(fig)
    st.caption("Sortowanie po wartości z definicji daje największą sumę wartości przy danym limicie. "
               "To oczekiwana wartość według modelu, a nie zmierzony efekt telefonów.")
    opis("### Weryfikacja hipotezy H3")

with zakladki[8]:
    opis("## 5. Ograniczenia")
