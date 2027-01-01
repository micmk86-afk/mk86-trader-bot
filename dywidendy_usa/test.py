"""Dividends USA: D1 dividend ETFs, D2 dividend capture, D3 monthly income. Rule: dywidendy_usa/REGULA.md.
python3 dywidendy_usa/test.py [--oficjalnie]   Information, not investment advice."""
import datetime as dt, json, math, os, statistics as st, sys, urllib.request
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
import sejf

ETF = ["SPY", "SCHD", "VYM", "HDV", "SDY", "DVY", "VIG", "SPYD", "NOBL"]
SPOLKI = ["KO", "PEP", "JNJ", "PG", "XOM", "CVX", "VZ", "T", "MO", "PM", "ABBV", "PFE", "MMM", "IBM", "MRK", "KMB", "GIS", "SO", "DUK",
          "ED", "O", "MAIN", "OKE", "WPC", "EPD", "ENB", "BTI", "UL", "LYB", "HD"]
KOSZSZT, PODATEK_ZRODLO, BELKA, SEJF = 0.006, 0.15, 0.19, dt.date(2024, 1, 1)


def dane(sym):
    u = "https://query1.finance.yahoo.com/v8/finance/chart/%s?range=25y&interval=1d&events=div" % sym
    r = json.loads(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=60).read())["chart"]["result"][0]
    d = [dt.datetime.fromtimestamp(t, dt.timezone.utc).date() for t in r["timestamp"]]
    q = r["indicators"]["quote"][0]["close"]; a = r["indicators"]["adjclose"][0]["adjclose"]
    ser = [(x, c, ad) for x, c, ad in zip(d, q, a) if c and ad]
    div = sorted((dt.datetime.fromtimestamp(v["date"], dt.timezone.utc).date(), v["amount"]) for v in (r.get("events", {}).get("dividends") or {}).values())
    return ser, div


def tstat(a):
    return st.fmean(a) / (st.stdev(a) / math.sqrt(len(a))) if len(a) > 2 and st.stdev(a) > 0 else 0.0


def roczny(ser, od, do):
    s = [(d, ad) for d, _, ad in ser if od <= d < do]
    if len(s) < 200:
        return None
    lata = (s[-1][0] - s[0][0]).days / 365.25
    return (s[-1][1] / s[0][1]) ** (1 / lata) - 1


def spadek(ser, od, do):
    pk, dd = 0, 0
    for d, _, ad in ser:
        if od <= d < do:
            pk = max(pk, ad); dd = min(dd, ad / pk - 1)
    return dd


def stopa(ser, div, rok):
    c = [c for d, c, _ in ser if d.year == rok]
    return sum(a for d, a in div if d.year == rok) / st.fmean(c) if c else None


def main(oficjalnie=False):
    D = {}
    for s in sorted(set(ETF + SPOLKI)):
        try:
            D[s] = dane(s)
        except Exception as e:
            print("brak", s, e)
    # D1
    d1 = {}
    for s in ETF:
        if s not in D:
            continue
        ser, div = D[s]
        y = st.fmean([x for x in (stopa(ser, div, r) for r in (2024, 2025, 2026)) if x] or [0])
        h, v = roczny(ser, dt.date(2006, 1, 1), SEJF), roczny(ser, SEJF, dt.date(2027, 1, 1))
        d1[s] = {"od": str(ser[0][0]), "historia_rocznie_proc": round(100 * h, 1) if h else None, "sejf_rocznie_proc": round(100 * v, 1) if v else None,
                 "sejf_po_podatku_proc": round(100 * (v - BELKA * y), 1) if v else None, "stopa_dywidendy_proc": round(100 * y, 2),
                 "max_spadek_historia_proc": round(100 * spadek(ser, dt.date(2006, 1, 1), SEJF)), "max_spadek_sejf_proc": round(100 * spadek(ser, SEJF, dt.date(2027, 1, 1)))}
    # D2
    wyn = {"A": {"historia": [], "sejf": []}, "B": {"historia": [], "sejf": []}}
    for s in SPOLKI:
        if s not in D:
            continue
        ser, div = D[s]
        idx = {d: i for i, (d, _, _) in enumerate(ser)}
        for d, a in div:
            if d not in idx or idx[d] < 1 or idx[d] + 5 >= len(ser) or d < dt.date(2006, 1, 1):
                continue
            i = idx[d]; c0 = ser[i - 1][1]
            gdzie = "sejf" if d >= SEJF else "historia"
            for war, j in (("A", i), ("B", i + 5)):
                r = (1 - KOSZSZT) ** 2 * (ser[j][1] + a * (1 - PODATEK_ZRODLO)) / c0 - 1
                wyn[war][gdzie].append(r)
    d2 = {w: {g: {"transakcji": len(x), "srednio_proc": round(100 * st.fmean(x), 3), "na_plusie_proc": round(100 * sum(v > 0 for v in x) / len(x)),
                  "t": round(tstat(x), 2)} for g, x in v.items() if x} for w, v in wyn.items()}
    # D3: which months each pays (2026) and basket of 12 covering all months
    miesiace = {s: sorted({d.month for d, _ in D[s][1] if d.year == 2026}) for s in SPOLKI + ETF if s in D}
    wybor, pokryte = [], set()
    kand = sorted((s for s in miesiace if miesiace[s]), key=lambda s: -len(miesiace[s]))
    for s in kand:
        if len(wybor) >= 12:
            break
        if set(miesiace[s]) - pokryte or len(wybor) < 12 and len(pokryte) == 12:
            wybor.append(s); pokryte |= set(miesiace[s])
    kwota = 10000 / len(wybor)
    wplywy = [0.0] * 12
    for s in wybor:
        ser, div = D[s]
        c = [c for d, c, _ in ser if d.year == 2026]
        cena = st.fmean(c)
        for d, a in div:
            if d.year == 2026:
                wplywy[d.month - 1] += kwota / cena * a * (1 - PODATEK_ZRODLO)
    zw = [roczny(D[s][0], SEJF, dt.date(2027, 1, 1)) for s in wybor]
    d3 = {"koszyk": wybor, "miesiace_wyplat": {s: miesiace[s] for s in wybor}, "wplywy_zl_na_10000_2026": [round(x) for x in wplywy],
          "rocznie_zl": round(sum(wplywy)), "koszyk_sejf_rocznie_proc": round(100 * st.fmean([z for z in zw if z is not None]), 1),
          "spy_sejf_rocznie_proc": d1.get("SPY", {}).get("sejf_rocznie_proc")}
    out = {"D1": d1, "D2": d2, "D3": d3}
    json.dump(out, open(os.path.join(HERE, "wynik.json"), "w"), ensure_ascii=False, indent=1)
    print(json.dumps(out, ensure_ascii=False, indent=1))
    if oficjalnie:
        sejf.otworz("dywidendy_usa: ETF-y dywidendowe, łapanie dywidendy, pensja co miesiąc", "dywidendy_usa/REGULA.md", [dt.date(2006, 1, 1)], [0])


if __name__ == "__main__":
    main("--oficjalnie" in sys.argv)
