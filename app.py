# Podgląd decyzji T06 w Streamlit. Uruchomienie: streamlit run app.py
# Kroki są takie same jak w projekt.ipynb (czyszczenie, model, wartość telefonu, H1, H2, H3).
import pandas as pd
import matplotlib.pyplot as plt
import streamlit as st
from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, recall_score, precision_score, roc_auc_score, confusion_matrix

st.set_page_config(page_title="T06 - telefony przypominające", layout="wide")
st.title("T06: Do których firm zadzwonić przed terminem płatności?")
st.write("Podgląd wyników projektu. Liczymy wszystko tymi samymi krokami co w projekt.ipynb.")

cechy_liczbowe = ["wiek_firmy_lat", "liczba_faktur_hist", "odsetek_spoznien_hist", "termin_dni", "kwota_pln"]
cechy = cechy_liczbowe + ["branza"]


@st.cache_resource
def przygotuj():
    # Wczytujemy i czyścimy dane tak samo jak w notatniku, potem uczymy ten sam model (raz, potem z pamięci)
    wczytaj = lambda nazwa: pd.read_csv(f"dane/{nazwa}", sep=";", decimal=",", encoding="utf-8")
    historia = wczytaj("historia.csv").drop_duplicates()
    nowe = wczytaj("nowe_faktury.csv")
    kursy = {"PLN": 1.0, "EUR": 4.30}
    for dane in (historia, nowe):
        dane["branza"] = dane["branza"].str.lower().replace({"budowlanka": "budownictwo", "it": "informatyka"})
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
    return historia, nowe, model, X_test, y_test


historia, nowe, model, X_test, y_test = przygotuj()
nowe = nowe.copy()
zl = lambda x: f"{x:,.2f}".replace(",", " ").replace(".", ",") + " zł"

# Suwaki: domyślnie wartości z opisu zadania
st.sidebar.header("Parametry")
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

decyzja_tab, h3_tab, model_tab, hip_tab = st.tabs(["Decyzja", "Strategie (H3)", "Jakość modelu", "Hipotezy H1 i H2"])

with decyzja_tab:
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
    st.dataframe(
        wybrane[["id_faktury", "branza", "kwota_pln", "prawdopodobienstwo", "wartosc_telefonu"]].round(3),
        hide_index=True,
    )
    krzywa = ranking["wartosc_telefonu"].head(500).cumsum().reset_index(drop=True)
    fig, ax = plt.subplots(figsize=(8, 4))
    ax.plot(range(1, len(krzywa) + 1), krzywa)
    ax.axvline(limit, color="red", linestyle="--", label=f"Limit {limit} telefonów")
    ax.set_title("Łączna wartość telefonów (1-500)")
    ax.set_xlabel("Liczba telefonów")
    ax.set_ylabel("Łączna wartość [zł]")
    ax.legend()
    st.pyplot(fig)

with h3_tab:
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
    st.caption("Sortowanie po wartości z definicji daje największą sumę wartości przy danym limicie. To oczekiwana wartość według modelu, a nie zmierzony efekt telefonów.")

with model_tab:
    st.write(f"Ocena na zbiorze testowym: {len(y_test)} faktur, w tym {int(y_test.sum())} opóźnionych.")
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
    st.caption("Przy progu 0,5 model nie wskazuje opóźnień, ale do decyzji używamy prawdopodobieństw. ROC AUC pokazuje, jak dobrze model ustawia faktury według ryzyka (0,5 to zgadywanie).")

with hip_tab:
    srednia = historia["opozniona_60"].mean() * 100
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
    st.caption("Pokazujemy zależności w danych, a nie związki przyczynowe.")
