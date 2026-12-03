"""Sprawdzenie repozytorium projektu zaliczeniowego (Eksploracja danych).

Uruchom w katalogu repozytorium:  python sprawdz_repo.py
Skrypt NIE ocenia wyników: sprawdza, czy repozytorium spełnia warunki dopuszczenia do obrony
(kompletność plików, historia pracy, rejestr AI, dziennik, wykonanie notatnika).
"""
import json, os, re, subprocess, sys, csv
from collections import Counter

WYMAGANE = ["projekt.ipynb", "PLAN.md", "DZIENNIK.md", "REJESTR_AI.md", "OPIS_DANYCH.md",
            "wyniki/punkty_kontrolne.json", "wyniki/decyzja.csv", "wyniki/rachunek_reczny.xlsx"]
SEKCJE_NB = ["1. Pytanie i dane", "2. Jakość danych", "3. Analiza", "4. Decyzja", "5. Ograniczenia"]
POLA_AI = ["Cel", "Prompt", "Odpowiedź AI", "Jak sprawdziłem", "Decyzja"]
MIN = dict(commity=12, dni=4, wpisy_ai=8, ai_odrzucone=2, dziennik=6, hipotezy=3)


def git(*a):
    r = subprocess.run(["git", *a], capture_output=True, text=True)
    return r.stdout.strip() if r.returncode == 0 else ""


def historia():
    log = git("log", "--reverse", "--format=%H|%ad|%s", "--date=short")
    c = [l.split("|", 2) for l in log.splitlines() if l]
    out = {"commity": len(c), "dni": len({d for _, d, _ in c}), "lista": c}
    pierwszy = lambda path: next((i for i, (h, _, _) in enumerate(c) if path in git("show", "--name-only", "--format=", h).splitlines()), None)
    out["plan_nr"], out["decyzja_nr"] = pierwszy("PLAN.md"), pierwszy("wyniki/decyzja.csv")
    ns = git("log", "--format=@%H", "--numstat", "--", "projekt.ipynb")
    dod, h = Counter(), None
    for l in ns.splitlines():
        if l.startswith("@"):
            h = l[1:]
        elif l.strip():
            p = l.split("\t")
            if p[0].isdigit():
                dod[h] += int(p[0])
    tot = sum(dod.values())
    out["max_udzial_commita_nb"] = round(max(dod.values()) / tot, 2) if tot else None
    out["commity_nb"] = len(dod)
    return out


def rejestr_ai(path="REJESTR_AI.md"):
    if not os.path.exists(path):
        return []
    t = open(path, encoding="utf-8").read()
    wpisy = re.split(r"^##\s+Wpis", t, flags=re.M)[1:]
    res = []
    for w in wpisy:
        pola = {}
        for p in POLA_AI:
            m = re.search(r"\*\*" + re.escape(p) + r"[^*]*\*\*:?\s*(.*?)(?=\n\*\*|\Z)", w, flags=re.S)
            pola[p] = (m.group(1).strip() if m else "")
        dec = pola["Decyzja"].lower()
        res.append({"kompletny": all(len(pola[p]) >= 10 for p in POLA_AI[:4]) and any(x in dec for x in ("przyję", "zmien", "odrzuc")),
                    "odrzucony_lub_zmieniony": any(x in dec for x in ("zmien", "odrzuc")), "prompt": pola["Prompt"][:200]})
    return res


def notatnik(path="projekt.ipynb"):
    if not os.path.exists(path):
        return {"istnieje": False}
    nb = json.load(open(path, encoding="utf-8"))
    kod = [c for c in nb["cells"] if c["cell_type"] == "code" and "".join(c["source"]).strip()]
    ec = [c.get("execution_count") for c in kod]
    md = "\n".join("".join(c["source"]) for c in nb["cells"] if c["cell_type"] == "markdown")
    bledy = sum(1 for c in kod for o in c.get("outputs", []) if o.get("output_type") == "error")
    po_kolei = all(e is not None for e in ec) and ec == list(range(1, len(ec) + 1))
    return {"istnieje": True, "komorek_kodu": len(kod), "wykonany_po_kolei": po_kolei, "bledy": bledy,
            "brak_sekcji": [s for s in SEKCJE_NB if s.lower() not in md.lower()], "sekcja_rachunek": "rachunek ręczny" in md.lower()}


def main():
    W = []                                   # (status, opis)
    ok = lambda b, s: W.append(("OK   " if b else "BRAK ", s)) or b
    warn = lambda s: W.append(("UWAGA", s))
    dop = True
    for f in WYMAGANE:
        dop &= ok(os.path.exists(f), f"plik {f}")
    if os.path.exists("PLAN.md"):
        t = open("PLAN.md", encoding="utf-8").read()
        h = re.search(r"##\s*Hipotezy(.*?)(\n##|\Z)", t, flags=re.S)
        n = len(re.findall(r"^\s*[-*\d]+[.)]?\s+\S", h.group(1), flags=re.M)) if h else 0
        dop &= ok(n >= MIN["hipotezy"], f"PLAN.md: hipotezy przed analizą ({n}, wymagane ≥ {MIN['hipotezy']})")
    if os.path.exists("DZIENNIK.md"):
        d = set(re.findall(r"^##\s*(\d{4}-\d{2}-\d{2})", open("DZIENNIK.md", encoding="utf-8").read(), flags=re.M))
        dop &= ok(len(d) >= MIN["dziennik"], f"DZIENNIK.md: wpisy z różnych dni ({len(d)}, wymagane ≥ {MIN['dziennik']})")
    r = rejestr_ai()
    kompl = [x for x in r if x["kompletny"]]
    dop &= ok(len(kompl) >= MIN["wpisy_ai"], f"REJESTR_AI.md: kompletne wpisy ({len(kompl)} z {len(r)}, wymagane ≥ {MIN['wpisy_ai']})")
    dop &= ok(sum(x["odrzucony_lub_zmieniony"] for x in kompl) >= MIN["ai_odrzucone"], f"REJESTR_AI.md: wpisy z decyzją zmienione/odrzucone (wymagane ≥ {MIN['ai_odrzucone']})")
    if len({x["prompt"] for x in r}) < len(r):
        warn("REJESTR_AI.md: powtarzają się identyczne prompty")
    nb = notatnik()
    if nb["istnieje"]:
        dop &= ok(nb["wykonany_po_kolei"], "projekt.ipynb wykonany od początku (Restart & Run All)")
        dop &= ok(nb["bledy"] == 0, f"projekt.ipynb bez błędów ({nb['bledy']} komórek z błędem)")
        dop &= ok(not nb["brak_sekcji"], "projekt.ipynb: sekcje " + (", ".join(nb["brak_sekcji"]) if nb["brak_sekcji"] else "komplet"))
    if os.path.exists("wyniki/punkty_kontrolne.json"):
        pk = json.load(open("wyniki/punkty_kontrolne.json", encoding="utf-8"))
        puste = [k for k, v in pk.items() if v is None]
        dop &= ok(not puste, "punkty_kontrolne.json uzupełnione" + (f" (puste: {', '.join(puste)})" if puste else ""))
    if os.path.exists("wyniki/decyzja.csv") and os.path.exists("dane/decyzja_wzor.csv"):
        h1 = open("dane/decyzja_wzor.csv", encoding="utf-8").readline().strip().split(";")
        h2 = open("wyniki/decyzja.csv", encoding="utf-8").readline().strip().split(";")
        dop &= ok(h1 == h2, f"decyzja.csv: kolumny jak we wzorze ({';'.join(h1)})")
    g = historia()
    if g["commity"] == 0:
        dop &= ok(False, "repozytorium git z historią commitów")
    else:
        dop &= ok(g["commity"] >= MIN["commity"], f"commity: {g['commity']} (wymagane ≥ {MIN['commity']})")
        dop &= ok(g["dni"] >= MIN["dni"], f"dni z commitami: {g['dni']} (wymagane ≥ {MIN['dni']})")
        if g["plan_nr"] is not None and g["decyzja_nr"] is not None:
            dop &= ok(g["plan_nr"] < g["decyzja_nr"], "PLAN.md zapisany w historii przed pierwszą decyzją")
        if g["max_udzial_commita_nb"] and g["max_udzial_commita_nb"] > 0.6:
            warn(f"jeden commit wnosi {int(100 * g['max_udzial_commita_nb'])}% treści notatnika: na obronie trzeba będzie omówić, jak powstał")
    print("\n".join(f"[{s}] {o}" for s, o in W))
    print("\nWARUNKI DOPUSZCZENIA DO OBRONY:", "SPEŁNIONE" if dop else "NIESPEŁNIONE")
    return dop


if __name__ == "__main__":
    sys.exit(0 if main() else 1)
