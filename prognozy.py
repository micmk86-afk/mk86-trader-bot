"""Dziennik moich prognoz: każda z datą, prawdopodobieństwem i datą sprawdzenia. Po terminie rozliczana z cen Yahoo.
Miara trafności: wynik Briera (0 = idealnie, 0,25 = jak rzut monetą przy 50%). python3 prognozy.py → stan."""
import datetime as dt, json, os
import obserwacje

PLIK = os.path.join(os.path.dirname(os.path.abspath(__file__)), "prognozy.json")


def wczytaj():
    return json.load(open(PLIK))


def rozlicz(p, dzis, get=obserwacje.yahoo):
    """True/False when the check date has passed and data exist, else None."""
    if dzis <= p["do"] or p.get("typ") not in ("wzrost", "lepszy"):
        return p.get("wynik")
    try:
        a = obserwacje.zwrot(p["sym"], p["od"], p["do"], get)
        if a is None:
            return None
        if p["typ"] == "wzrost":
            return a > 0
        b = obserwacje.zwrot(p["wzgl"], p["od"], p["do"], get)
        return None if b is None else a > b
    except Exception:
        return None


def tekst(dzis=None, get=obserwacje.yahoo, dane=None):
    dzis = dzis or str(dt.date.today())
    P = dane if dane is not None else wczytaj()
    roz = [(p, rozlicz(p, dzis, get)) for p in P]
    gotowe = [(p, w) for p, w in roz if w is not None]
    L = ["<b>Moje prognozy</b>: %d zapisanych, %d rozliczonych." % (len(P), len(gotowe))]
    if gotowe:
        brier = sum((p["szansa"] - (1 if w else 0)) ** 2 for p, w in gotowe) / len(gotowe)
        traf = sum((p["szansa"] >= 0.5) == w for p, w in gotowe)
        L.append("Trafione %d z %d; wynik Briera %.2f (0 = idealnie, 0,25 = rzut monetą)." % (traf, len(gotowe), brier))
    nast = sorted((p for p, w in roz if w is None), key=lambda p: p["do"])[:1]
    if nast:
        L.append("Najbliższe rozliczenie: %s – %s (szansa %d%%)." % (nast[0]["do"], nast[0]["co"], round(100 * nast[0]["szansa"])))
    return "\n".join(L)


if __name__ == "__main__":
    print(tekst())
