"""Dziennik moich prognoz: każda z datą, prawdopodobieństwem i datą sprawdzenia. Po terminie rozliczana z cen Yahoo.
Miara trafności: wynik Briera (0 = idealnie, 0,25 = jak rzut monetą przy 50%). python3 prognozy.py → stan."""
import datetime as dt, json, os
import obserwacje

PLIK = os.path.join(os.path.dirname(os.path.abspath(__file__)), "prognozy.json")


# Point 4 (31.12.2026): a steady stream of live forecasts, so the accuracy check gets data every month, not once a year.
# Probability = share of months on the plus in history (Yahoo monthly, adjusted, to 11.2026). No model, no guessing:
# if the forecasts come out worse calibrated than these plain base rates, anything smarter would have to beat them.
MIESIECZNE = {"SPY": (0.65, "239 mies. od 2007"), "QQQ": (0.63, "239 mies. od 2007"),
              "VWCE.DE": (0.62, "88 mies. od 2019"), "ETFBTBSP.WA": (0.69, "58 mies. od 2022")}


def dodaj_miesieczne(dzis, plik=None):
    """Adds this month's four base-rate forecasts once (dzis: date). Returns how many were added."""
    import calendar
    plik = plik or PLIK
    P = json.load(open(plik)) if os.path.exists(plik) else []
    mies = dzis.strftime("%Y-%m")
    if any(p.get("miesiac") == mies for p in P):
        return 0
    od = dzis.replace(day=1)
    do = dzis.replace(day=calendar.monthrange(dzis.year, dzis.month)[1])
    for sym, (szansa, skad) in MIESIECZNE.items():
        P.append({"zapisano": str(dzis), "miesiac": mies, "co": "%s wyżej na koniec %s niż na początku" % (sym, mies),
                  "typ": "wzrost", "sym": [sym], "od": str(od), "do": str(do), "szansa": szansa,
                  "skad": "historia: miesiąc na plusie w %d%% (%s)" % (round(100 * szansa), skad)})
    json.dump(P, open(plik, "w"), ensure_ascii=False, indent=1)
    return len(MIESIECZNE)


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
