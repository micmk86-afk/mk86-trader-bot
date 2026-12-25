"""Tablica obserwacji na papierze (tropy z testów, bez prawdziwych pieniędzy) do piątkowego raportu.
Każda obserwacja: instrumenty, okno kupna i sprzedaży, porównanie. Wynik liczony z cen Yahoo."""
import datetime as dt, json, urllib.request

PL_KOSZYK = ["PKN.WA", "PKO.WA", "PZU.WA", "KGH.WA", "PEO.WA"]
OBS = [
    {"nazwa": "Małe spółki GPW (ETF sWIG80TR) styczeń–maj", "sym": ["ETFBS80TR.WA"], "od": "2027-01-04", "do": "2027-06-01",
     "wzgl": None, "plik": "gpw/WYNIKI.md"},
    {"nazwa": "Polscy budowlańcy (Budimex, Dom Development, Mirbud)", "sym": ["BDX.WA", "DOM.WA", "MRB.WA"], "od": "2027-01-04",
     "do": "2027-06-01", "wzgl": PL_KOSZYK, "plik": "budowy/WYNIKI.md"},
    {"nazwa": "Złoto lipiec → luty", "sym": ["GLD"], "od": "2027-07-01", "do": "2028-02-01", "wzgl": None, "plik": "zloto/WYNIKI.md"},
    {"nazwa": "LPP przed świętami", "sym": ["LPP.WA"], "od": "2027-10-25", "do": "2027-12-24", "wzgl": PL_KOSZYK, "plik": "swieta_skan/WYNIKI.md"},
]


def yahoo(sym, od, do):
    p1 = int(dt.datetime.fromisoformat(od).timestamp()) - 6 * 86400
    p2 = int(dt.datetime.fromisoformat(do).timestamp()) + 86400
    u = "https://query1.finance.yahoo.com/v8/finance/chart/%s?period1=%d&period2=%d&interval=1d" % (sym, p1, p2)
    r = json.loads(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=20).read())["chart"]["result"][0]
    c = r["indicators"]["quote"][0]["close"]
    return {dt.datetime.utcfromtimestamp(t).strftime("%Y-%m-%d"): x for t, x in zip(r["timestamp"], c) if x}


def zwrot(syms, od, do, get):
    v = []
    for s in syms:
        c = get(s, od, do); ks = sorted(c)
        przed = [k for k in ks if k <= od]; po = [k for k in ks if k <= do]
        if (przed or ks) and po:
            k0 = przed[-1] if przed else ks[0]
            v.append(c[po[-1]] / c[k0] - 1)
    return sum(v) / len(v) if v else None


def stan(o, dzis, get=yahoo):
    if dzis < o["od"]:
        return "startuje %s (za %d dni)" % (o["od"], (dt.date.fromisoformat(o["od"]) - dt.date.fromisoformat(dzis)).days)
    koniec = min(dzis, o["do"])
    try:
        r = zwrot(o["sym"], o["od"], koniec, get)
        w = zwrot(o["wzgl"], o["od"], koniec, get) if o["wzgl"] else None
    except Exception:
        return "brak danych"
    if r is None:
        return "brak danych"
    pl = lambda x: ("%+.1f%%" % (100 * x)).replace(".", ",").replace("-", "−")
    t = pl(r) + ("" if w is None else " (rynek PL %s, różnica %s pkt)" % (pl(w), pl(r - w).rstrip("%")))
    return ("zakończona: " if dzis >= o["do"] else "w trakcie: ") + t


def tekst(dzis=None, get=yahoo):
    dzis = dzis or str(dt.date.today())
    L = ["<b>Obserwacje na papierze</b> (tropy z testów, bez prawdziwych pieniędzy):"]
    L += ["• %s: %s" % (o["nazwa"], stan(o, dzis, get)) for o in OBS]
    return "\n".join(L)


if __name__ == "__main__":
    print(tekst())
