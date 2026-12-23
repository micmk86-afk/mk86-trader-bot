"""A1 + A2: czy podział IKE 25/35/40 wytrzymałby dłuższą historię z kryzysami (od 2008)?

REGUŁA (zapisana przed liczeniem, 23.12.2026):
- Akcje świata (VWCE): przed jego startem zastępczo ACWI (USD) przeliczony na złote.
- Euro-gotówka (XEON): prawdziwy XEON od 2008, przeliczony na złote.
- Polskie obligacje (ETFBTBSP): prawdziwy od 2022; wcześniej NIE MA danych w Yahoo, więc dwa zastępstwa:
  (a) obligacje strefy euro EUNH przeliczone na złote (z ryzykiem walutowym, raczej gorzej niż TBSP),
  (b) EUNH w euro bez przeliczania (jakby bez ryzyka walutowego). Prawda jest gdzieś pomiędzy.
  (c) obligacje USA 7-10 lat (IEF) w złotych: jedyne zastępstwo sięgające kryzysu 2008 (EUNH startuje w 2009).
- Ceny dzienne z dywidendami, portfel jak fundusz (wpłaty nie zmieniają wyniku procentowego).
- A1 przechodzi, jeśli najgorszy spadek od szczytu < 10% w obu zastępstwach.
- A2: porównanie przywracania podziału co miesiąc (jak wpłaty) i raz w roku (styczeń).
"""
import datetime as dt, json, os, sys, urllib.request

def hist(sym):
    # range=max silently returns monthly bars; an explicit period gives real daily prices
    r = urllib.request.Request("https://query1.finance.yahoo.com/v8/finance/chart/%s?period1=946684800&period2=%d&interval=1d"
                               % (sym, __import__("time").time() + 86400),
                               headers={"User-Agent": "Mozilla/5.0"})
    d = json.loads(urllib.request.urlopen(r, timeout=30).read())["chart"]["result"][0]
    adj = d["indicators"].get("adjclose", [{}])[0].get("adjclose") or d["indicators"]["quote"][0]["close"]
    return {dt.date.fromtimestamp(t): p for t, p in zip(d["timestamp"], adj) if p}

def ffill(series, days):
    out, last = {}, None
    keys = sorted(series)
    i = 0
    for d in days:
        while i < len(keys) and keys[i] <= d:
            last = series[keys[i]]; i += 1
        out[d] = last
    return out

def run(weights, legs, days, rebalance):
    """legs: name -> {date: price in the portfolio currency}. Returns NAV list."""
    nav, units, out, prev = 1.0, None, [], None
    for d in days:
        px = {k: legs[k][d] for k in weights}
        if units is None:
            units = {k: weights[k] * nav / px[k] for k in weights}
        nav = sum(units[k] * px[k] for k in weights)
        new_period = prev is not None and ((rebalance == "m" and d.month != prev.month) or
                                           (rebalance == "y" and d.year != prev.year))
        if new_period:
            units = {k: weights[k] * nav / px[k] for k in weights}
        out.append((d, nav)); prev = d
    return out

def stats(navs):
    peak, mdd, when = 0, 0, None
    for d, v in navs:
        peak = max(peak, v)
        if v / peak - 1 < mdd:
            mdd, when = v / peak - 1, d
    years = (navs[-1][0] - navs[0][0]).days / 365.25
    return (navs[-1][1] / navs[0][1]) ** (1 / years) - 1, mdd, when

def yearly_worst(navs):
    by = {}
    for d, v in navs:
        by.setdefault(d.year, []).append(v)
    return {y: v[-1] / v[0] - 1 for y, v in by.items()}

if __name__ == "__main__":
    acwi, xeon, eunh, tbsp, ief = hist("ACWI"), hist("XEON.DE"), hist("EUNH.DE"), hist("ETFBTBSP.WA"), hist("IEF")
    usd, eur = hist("PLN=X"), hist("EURPLN=X")
    start = max(min(acwi), min(xeon), min(usd), min(eur))
    days = sorted(d for d in set(acwi) | set(xeon) | set(eur) if d >= start and d.weekday() < 5)
    A, X, E, T, U, R, I = (ffill(s, days) for s in (acwi, xeon, eunh, tbsp, usd, eur, ief))
    t0 = min(tbsp)
    def bond(d, fx):  # chain EUNH before TBSP starts, then the real TBSP
        return None
    eq = {d: A[d] * U[d] for d in days}
    cash = {d: X[d] * R[d] for d in days}
    res = {}
    for label, fx in (("a: obligacje euro w zł", True), ("b: obligacje euro bez waluty", False),
                      ("c: obligacje USA w zł, od 2008", "ief")):
        if fx != "ief":   # EUNH starts in 2009: those variants begin there
            dd = [d for d in days if E[d]]
        else:
            dd = days
        b, v = {}, 1.0
        prev = None
        for d in dd:   # build a chained bond index: proxy returns until TBSP exists, real TBSP after
            if prev is not None:
                if d > t0 and T.get(prev):
                    v *= T[d] / T[prev]
                elif fx == "ief":
                    v *= (I[d] * U[d]) / (I[prev] * U[prev])
                else:
                    p1 = E[d] * (R[d] if fx else 1); p0 = E[prev] * (R[prev] if fx else 1)
                    v *= p1 / p0
            b[d] = v; prev = d
        legs = {"VWCE": eq, "TBSP": b, "XEON": cash}
        for name, w in (("25/35/40", {"VWCE": .25, "TBSP": .35, "XEON": .40}),
                        ("25/75 TBSP", {"VWCE": .25, "TBSP": .75, "XEON": 0.0001}),
                        ("25/75 XEON", {"VWCE": .25, "TBSP": 0.0001, "XEON": .75}),
                        ("100 VWCE", {"VWCE": 1.0, "TBSP": 0.0, "XEON": 0.0})):
            for reb in ("m", "y"):
                nav = run({k: x for k, x in w.items() if x}, legs, dd, reb)
                cagr, mdd, when = stats(nav)
                worst = min(yearly_worst(nav).items(), key=lambda x: x[1])
                res[(label, name, reb)] = (cagr, mdd, when, worst)
    print("Okres: %s – %s (warianty a i b od 2009-04-30)" % (days[0], days[-1]))
    for (label, name, reb), (cagr, mdd, when, worst) in res.items():
        print("%-30s %-11s %s  rocznie %+5.1f%%  najgorszy spadek %6.1f%% (%s)  najgorszy rok %d %+.1f%%" % (
            label, name, "co miesiąc" if reb == "m" else "raz w roku", 100 * cagr, 100 * mdd, when, worst[0], 100 * worst[1]))
    # d) USA bonds in złoty for the whole period; e) nothing converted to złoty (no help from a weak złoty)
    ief_pln = {d: I[d] * U[d] for d in days}
    for label, legs in (("d: obligacje USA w zł cały okres", {"VWCE": eq, "TBSP": ief_pln, "XEON": cash}),
                        ("e: bez pomocy złotego (waluty)", {"VWCE": A, "TBSP": I, "XEON": X})):
        nav = run({"VWCE": .25, "TBSP": .35, "XEON": .40}, legs, days, "m")
        cagr, mdd, when = stats(nav)
        print("%-30s 25/35/40    co miesiąc  rocznie %+5.1f%%  najgorszy spadek %6.1f%% (%s)" % (label, 100 * cagr, 100 * mdd, when))
    # A3: retail bonds EDO instead of bond ETFs; EDO assumed to grow 5% a year and never fall below the deposit
    edo = {d: 1.05 ** ((d - days[0]).days / 365.25) for d in days}
    for akcje, nazwa in ((eq, "w zł"), (A, "bez pomocy złotego")):
        for w in (.20, .25, .30):
            nav = run({"VWCE": w, "EDO": 1 - w}, {"VWCE": akcje, "EDO": edo}, days, "m")
            cagr, mdd, when = stats(nav)
            print("A3 %2d VWCE / %2d EDO  %-20s rocznie %+5.1f%%  najgorszy spadek %6.1f%% (%s)" % (
                100 * w, 100 - 100 * w, nazwa, 100 * cagr, 100 * mdd, when))
