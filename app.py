# Podgląd decyzji T06 w Streamlit. Uruchomienie: streamlit run app.py
# Kroki są takie same jak w projekt.ipynb (czyszczenie, model, wartość telefonu).
import pandas as pd
import matplotlib.pyplot as plt
import streamlit as st
from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression

st.title("T06: Do których firm zadzwonić przed terminem płatności?")
st.write("Podgląd decyzji z projektu. Liczymy wszystko tymi samymi krokami co w projekt.ipynb.")

# Wczytujemy i czyścimy dane tak samo jak w notatniku
wczytaj = lambda nazwa: pd.read_csv(f"dane/{nazwa}", sep=";", decimal=",", encoding="utf-8")
historia = wczytaj("historia.csv").drop_duplicates()
nowe = wczytaj("nowe_faktury.csv")
kursy = {"PLN": 1.0, "EUR": 4.30}
for dane in (historia, nowe):
    dane["branza"] = dane["branza"].str.lower().replace({"budowlanka": "budownictwo", "it": "informatyka"})
    dane["kwota_pln"] = dane["kwota"] * dane["waluta"].map(kursy)

# Ten sam model co w notatniku: regresja logistyczna uczona na 80% historii
cechy_liczbowe = ["wiek_firmy_lat", "liczba_faktur_hist", "odsetek_spoznien_hist", "termin_dni", "kwota_pln"]
cechy = cechy_liczbowe + ["branza"]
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

# Wartość telefonu = p × 0,40 × 0,50 × kwota − 25 zł; wybieramy do 150 faktur z dodatnią wartością
nowe["prawdopodobienstwo"] = model.predict_proba(nowe[cechy])[:, 1]
nowe["wartosc_telefonu"] = nowe["prawdopodobienstwo"] * 0.40 * 0.50 * nowe["kwota_pln"] - 25
ranking = nowe.sort_values("wartosc_telefonu", ascending=False)
wybrane = ranking[ranking["wartosc_telefonu"] > 0].head(150)

zl = lambda x: f"{x:,.2f}".replace(",", " ").replace(".", ",") + " zł"
k1, k2, k3 = st.columns(3)
k1.metric("Liczba telefonów", len(wybrane))
k2.metric("Koszt telefonów", zl(25 * len(wybrane)))
k3.metric("Oczekiwana oszczędność netto", zl(wybrane["wartosc_telefonu"].sum()))

# Sprawdzamy, czy lista zgadza się z plikiem zapisanym w notatniku
decyzja = pd.read_csv("wyniki/decyzja.csv")
if set(decyzja["id_faktury"]) == set(wybrane["id_faktury"]):
    st.success("Lista 150 faktur zgadza się z wyniki/decyzja.csv z notatnika.")
else:
    st.warning("Lista różni się od wyniki/decyzja.csv - sprawdźmy, czy kroki są takie same jak w notatniku.")

st.subheader("Faktury, do których dzwonimy")
st.dataframe(
    wybrane[["id_faktury", "branza", "kwota_pln", "prawdopodobienstwo", "wartosc_telefonu"]].round(3),
    hide_index=True,
)

st.subheader("Łączna wartość telefonów (1–500)")
krzywa = ranking["wartosc_telefonu"].head(500).cumsum().reset_index(drop=True)
fig, ax = plt.subplots()
ax.plot(range(1, len(krzywa) + 1), krzywa)
ax.axvline(150, color="red", linestyle="--", label="Limit 150 telefonów")
ax.set_xlabel("Liczba telefonów")
ax.set_ylabel("Łączna wartość telefonów [zł]")
ax.legend()
st.pyplot(fig)
