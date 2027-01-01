"""Portfel na niby: wirtualne 10 000 zł, kupno i sprzedaż po prawdziwych cenach z kosztami jak w XTB, porównanie z S&P 500.

/kup NVDA 1000   kup za 1000 zł (cena z Yahoo, przewalutowanie 0,5% + spread 0,1%)
/sprzedaj NVDA   sprzedaj całą pozycję (te same koszty)
/portfolio       stan, zysk/strata po kosztach i co dałoby to samo w S&P 500 (SPY)

Bez prawdziwych pieniędzy i bez zleceń. Stan w status/portfel_niby.json.
"""
import datetime as dt, json, os

HERE = os.path.dirname(os.path.abspath(__file__))
PLIK = os.path.join(HERE, "status", "portfel_niby.json")
START = 10000.0
KOSZT = __import__("koszty").STRONA_AKCJE_USD   # jedna strona: przewalutowanie XTB 0,5% + spread ok. 0,1% (koszty.py)


def cena(sym):
    """(cena, waluta) z Yahoo; kurs waluty do PLN."""
    import ochrona
    m = ochrona.yahoo(sym, "5d", "1d")["meta"]
    return m["regularMarketPrice"], (m.get("currency") or "USD").upper()


def kurs(waluta, pobierz=cena):
    return 1.0 if waluta == "PLN" else pobierz("%sPLN=X" % waluta)[0]


def wczytaj():
    if os.path.exists(PLIK):
        return json.load(open(PLIK))
    return {"gotowka": START, "pozycje": {}, "historia": [], "wplacone_spy": 0.0, "spy_szt": 0.0}


def zapisz(s):
    os.makedirs(os.path.dirname(PLIK), exist_ok=True)
    s["historia"] = s["historia"][-300:]
    json.dump(s, open(PLIK, "w"), ensure_ascii=False, indent=1)


def _zl(x):
    return ("%.2f" % x).replace(".", ",") + " zł"


def historia(sym):
    """Daily closes for the warnings (ostrzezenia.py); [] when unavailable."""
    import ochrona
    try:
        r = ochrona.yahoo(sym, "2y", "1d")
        return [x for x in r["indicators"]["quote"][0]["close"] if x], r["meta"].get("currency", "USD")
    except Exception:
        return [], "USD"


def kup(args, pobierz=cena, dzis=None, hist=None):
    if len(args) < 2:
        return "Napisz np.: /kup NVDA 1000 (kwota w zł, pieniądze na niby)."
    sym = args[0].upper()
    # 1.01.2027: warnings from the IPO studies; a flagged buy needs "!" at the end (deliberate second step)
    if hist is None and pobierz is cena:
        hist = historia
    if hist and not (len(args) > 2 and args[2] == "!"):
        import ostrzezenia
        ceny, wal = hist(sym)
        fl = ostrzezenia.flagi(ceny, wal)
        if fl:
            return ("🛑 <b>Zanim kupisz %s (na niby)</b>\n%s\n\nJeśli mimo to chcesz, napisz: /kup %s %s !"
                    % (sym, "\n".join(fl), sym, args[1]))
    try:
        kwota = float(args[1].replace(",", "."))
    except ValueError:
        return "Kwota to liczba, np.: /kup NVDA 1000"
    s = wczytaj()
    if kwota <= 0 or kwota > s["gotowka"] + 1e-9:
        return "Masz na niby %s gotówki. Podaj kwotę od 1 do tej sumy." % _zl(s["gotowka"])
    try:
        c, w = pobierz(sym)
        k = kurs(w, pobierz)
        cs, ws = pobierz("SPY")
        ks = kurs(ws, pobierz)
    except Exception:
        return "Nie znalazłem ceny %s. Sprawdź symbol jak w Yahoo (np. NVDA, PKN.WA, VWCE.DE)." % sym
    netto = kwota * (1 - KOSZT)
    szt = netto / (c * k)
    p = s["pozycje"].setdefault(sym, {"szt": 0.0, "koszt": 0.0, "waluta": w})
    p["szt"] += szt; p["koszt"] += kwota
    s["gotowka"] -= kwota
    s["spy_szt"] += kwota * (1 - KOSZT) / (cs * ks); s["wplacone_spy"] += kwota
    s["historia"].append({"data": (dzis or dt.date.today()).isoformat(), "co": "kup", "sym": sym, "zl": round(kwota, 2),
                          "cena": c, "waluta": w})
    zapisz(s)
    return ("🧪 <b>Kupione na niby: %s</b> za %s\nCena %.2f %s, %.4f szt. Koszt XTB (przewalutowanie i spread) ≈ %s.\n"
            "Gotówka na niby: %s. Stan: /portfolio" % (sym, _zl(kwota), c, w, szt, _zl(kwota * KOSZT), _zl(s["gotowka"])))


def sprzedaj(args, pobierz=cena, dzis=None):
    if not args:
        return "Napisz np.: /sprzedaj NVDA (sprzedaję całą pozycję na niby)."
    sym = args[0].upper()
    s = wczytaj()
    p = s["pozycje"].get(sym)
    if not p:
        return "Nie masz %s w portfelu na niby. Zobacz /portfolio" % sym
    try:
        c, w = pobierz(sym)
        k = kurs(w, pobierz)
    except Exception:
        return "Nie mam teraz ceny %s, spróbuj później." % sym
    brutto = p["szt"] * c * k
    netto = brutto * (1 - KOSZT)
    wynik = netto - p["koszt"]
    s["gotowka"] += netto
    del s["pozycje"][sym]
    s["historia"].append({"data": (dzis or dt.date.today()).isoformat(), "co": "sprzedaj", "sym": sym,
                          "zl": round(netto, 2), "wynik": round(wynik, 2)})
    zapisz(s)
    return ("🧪 <b>Sprzedane na niby: %s</b> za %s (po kosztach)\nWynik: %s%s (%+.1f%%).\nGotówka na niby: %s." %
            (sym, _zl(netto), "+" if wynik >= 0 else "", _zl(wynik), 100 * wynik / p["koszt"], _zl(s["gotowka"])))


def portfolio(pobierz=cena):
    s = wczytaj()
    L = ["🧪 <b>Portfel na niby</b> (start %s, bez prawdziwych pieniędzy)" % _zl(START)]
    wartosc = s["gotowka"]
    for sym, p in sorted(s["pozycje"].items()):
        try:
            c, w = pobierz(sym)
            v = p["szt"] * c * kurs(w, pobierz) * (1 - KOSZT)   # wartość po kosztach sprzedaży
        except Exception:
            L.append("• %s: brak ceny" % sym); wartosc += p["koszt"]; continue
        wartosc += v
        L.append("• %s: %s (%+.1f%%)" % (sym, _zl(v), 100 * (v - p["koszt"]) / p["koszt"]))
    if not s["pozycje"]:
        L.append("Brak pozycji. Spróbuj: /kup NVDA 1000")
    L.append("Gotówka: %s" % _zl(s["gotowka"]))
    zrealizowane = sum(h.get("wynik", 0) for h in s["historia"])
    L.append("<b>Razem: %s (%+.1f%%)</b>, zrealizowane %s" % (_zl(wartosc), 100 * (wartosc - START) / START, _zl(zrealizowane)))
    if s["wplacone_spy"] > 0:
        try:
            cs, ws = pobierz("SPY")
            spy = s["spy_szt"] * cs * kurs(ws, pobierz) * (1 - KOSZT)
            L.append("Gdyby każdą kwotę kupna włożyć w S&P 500 i trzymać: %s z %s (%+.1f%%)." %
                     (_zl(spy), _zl(s["wplacone_spy"]), 100 * (spy - s["wplacone_spy"]) / s["wplacone_spy"]))
        except Exception:
            pass
    L.append("Koszty jak w XTB: 0,5% przewalutowania i ok. 0,1% spreadu przy kupnie i sprzedaży.")
    return "\n".join(L)
