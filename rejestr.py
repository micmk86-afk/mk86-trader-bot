"""Rejestr wszystkich testów (pomysł 3): ile prób już zrobiliśmy i ile „sukcesów” wyszłoby przypadkiem.

Przy każdej próbie jest ok. 5% szans, że czysty przypadek da wynik „istotny”. Po 100 próbach to ok. 5 fałszywych
sukcesów, dlatego każdy nowy kandydat musi przejść na nowych danych (sesjach, których nie widział) i z poprawką na
liczbę wariantów w swoim teście. python3 rejestr.py wypisuje podsumowanie; nowy test dopisujemy do rejestr.json.
"""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))


def wczytaj():
    return json.load(open(os.path.join(HERE, "rejestr.json")))


def podsumowanie(r=None):
    r = r or wczytaj()
    zak = [x for x in r if x["wynik"] != "w toku"]
    prob = sum(x["prob"] for x in zak)
    tak = [x for x in zak if x["wynik"].startswith("tak")]
    return {"testow": len(zak), "prob": prob, "przypadkiem": round(prob * 0.05), "zaliczonych": len(tak),
            "w_toku": [x["co"] for x in r if x["wynik"] == "w toku"]}


def prog(r=None):
    """2.9: with this many tries, how strict one result must be to count (Bonferroni on all tries)."""
    p = podsumowanie(r)
    return ("Przy %d próbach pojedynczy wynik musiałby mieć p < %s (zamiast 0,05), żeby nie był przypadkiem." % (
        p["prob"], ("%.5f" % (0.05 / max(1, p["prob"]))).replace(".", ",")))


def slepe(r=None, n=40):
    """2.8: the map of dead ends: what failed and the lesson, newest first."""
    r = r or wczytaj()
    L = ["🗺 <b>Ślepe uliczki</b> (żeby do nich nie wracać)"]
    for x in reversed(r):
        if x["wynik"].startswith("nie") and "cieni" not in x["wynik"]:
            L.append("• %s – %s" % (x["co"], x.get("wniosek") or x["wynik"]))
    return "\n".join(L[:n + 1])


def tekst(r=None):
    p = podsumowanie(r)
    return ("📚 <b>Rejestr testów</b>: %d testów, %d prób. Przy tylu próbach ok. %d „sukcesów” wyszłoby czystym "
            "przypadkiem; prawdziwie zaliczonych: %d. W toku: %s." % (
                p["testow"], p["prob"], p["przypadkiem"], p["zaliczonych"], "; ".join(p["w_toku"]) or "nic"))


if __name__ == "__main__":
    print(tekst().replace("<b>", "").replace("</b>", ""))
    for x in wczytaj():
        print("%-8s %-3s %-40s %s" % (x["data"], x["prob"], x["wynik"][:40], x["co"]))
