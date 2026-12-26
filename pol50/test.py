"""P1/P2: buy after -50% from peak, sell after +50% from trough (rule: pol50/REGULA.md)."""
import datetime as dt, json, os, statistics as st, time, urllib.request
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
CACHE = os.path.join("/tmp", "pol50_cache"); os.makedirs(CACHE, exist_ok=True)


def yahoo(sym):
    f = os.path.join(CACHE, sym.replace("^", "_") + ".json")
    if os.path.exists(f):
        return {dt.date.fromisoformat(k): v for k, v in json.load(open(f)).items()}
    u = "https://query1.finance.yahoo.com/v8/finance/chart/%s?period1=-1325635200&period2=1798000000&interval=1d" % sym.replace("^", "%5E")
    r = json.loads(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=30).read())["chart"]["result"][0]
    c = r["indicators"].get("adjclose", [{}])[0].get("adjclose") or r["indicators"]["quote"][0]["close"]
    d = {dt.datetime.utcfromtimestamp(t).date(): x for t, x in zip(r["timestamp"], c) if x}
    json.dump({k.isoformat(): v for k, v in d.items()}, open(f, "w")); time.sleep(0.3)
    return d


GRUPY = {
    "indeksy": "^GSPC ^IXIC ^GDAXI ^FTSE ^N225 ^HSI ^BVSP ^KS11 ^BSESN",
    "krypto": "BTC-USD ETH-USD",
    "spolki USA": "AAPL MSFT AMZN NVDA GOOGL META TSLA NFLX INTC CSCO GE C AIG F BA PYPL BABA NOK WBA CCL T PFE XOM JPM BAC DIS IBM ORCL AMD MU",
    "spolki GPW": "PKO.WA PKN.WA PZU.WA KGH.WA CDR.WA ALE.WA LPP.WA DNP.WA PEO.WA SPL.WA JSW.WA CCC.WA OPL.WA TPE.WA PGE.WA",
}


def seria(sym):
    if sym == "WIG":
        w = json.load(open(os.path.join(ROOT, "gpw", "wig_miesieczny.json")))["miesiace"]
        return [w[k] for k in sorted(w)], 12
    d = yahoo(sym); return [d[k] for k in sorted(d)], 252


def p1(c, rok):
    out, sz, aktywny = [], c[0], False
    for i, x in enumerate(c):
        if x >= sz:
            sz, aktywny = x, False
        elif not aktywny and x <= 0.5 * sz:
            aktywny = True
            dno = min(c[i:]) if True else None
            j = next((m for m in range(i, len(c)) if c[m] >= sz), None)
            dno = min(c[i:j]) if j else min(c[i:])
            e = {"i": i, "dalszy_spadek_proc": round(100 * (dno / x - 1), 1), "wrocil": j is not None}
            for lat in (1, 3, 5):
                h = lat * rok
                if i + h < len(c):
                    los = [c[m + h] / c[m] - 1 for m in range(0, len(c) - h, max(1, rok // 12))]
                    e["%d" % lat] = (c[i + h] / x - 1, st.fmean(los))
            out.append(e)
    return out


def p2(c, rok):
    out, dol, mx, spadl = [], c[0], c[0], False
    for i, x in enumerate(c):
        mx = max(mx, x)
        if x < dol:
            dol = x
        if x <= 0.7 * mx:
            spadl = True
        if spadl and x >= 1.5 * dol and i + rok < len(c):
            los = [c[m + rok] / c[m] - 1 for m in range(0, len(c) - rok, max(1, rok // 12))]
            out.append((c[i + rok] / x - 1, st.fmean(los)))
            spadl, dol, mx = False, x, x
    return out


def main():
    W = {}
    for g, syms in GRUPY.items():
        lista = syms.split() + (["WIG"] if g == "indeksy" else [])
        ev, ev2, przyk = [], [], []
        for s in lista:
            try:
                c, rok = seria(s)
            except Exception as e:
                print("brak", s, type(e).__name__); continue
            e1 = p1(c, rok); ev += e1; ev2 += p2(c, rok)
            przyk += [(s, x["dalszy_spadek_proc"], x["wrocil"], round(100 * x["3"][0], 0) if "3" in x else None) for x in e1]
        r = {"zakupow_po_minus50": len(ev), "nie_wrocilo_do_szczytu": sum(not x["wrocil"] for x in ev),
             "dalszy_spadek_mediana_proc": st.median(x["dalszy_spadek_proc"] for x in ev) if ev else None}
        for lat in ("1", "3", "5"):
            xs = [x[lat] for x in ev if lat in x]
            if xs:
                r[lat + "_lata"] = {"n": len(xs), "po_minus50_srednio_proc": round(100 * st.fmean(a for a, _ in xs), 1),
                                    "dowolny_dzien_proc": round(100 * st.fmean(b for _, b in xs), 1),
                                    "przewaga_mediana_pkt": round(100 * st.median(a - b for a, b in xs), 1),
                                    "na_plus_proc": round(100 * sum(a > 0 for a, _ in xs) / len(xs), 0)}
        t3 = r.get("3_lata")
        r["P1_zaliczony"] = bool(t3) and t3["po_minus50_srednio_proc"] > t3["dowolny_dzien_proc"] and t3["przewaga_mediana_pkt"] > 0 and t3["na_plus_proc"] >= 60
        r["P2"] = {"sygnalow_plus50": len(ev2), "rok_po_srednio_proc": round(100 * st.fmean(a for a, _ in ev2), 1) if ev2 else None,
                   "dowolny_rok_proc": round(100 * st.fmean(b for _, b in ev2), 1) if ev2 else None,
                   "na_plus_proc": round(100 * sum(a > 0 for a, _ in ev2) / len(ev2), 0) if ev2 else None}
        r["P2_zaliczony"] = bool(ev2) and r["P2"]["rok_po_srednio_proc"] < 0
        r["przyklady"] = przyk
        W[g] = r
        print(g, json.dumps({k: v for k, v in r.items() if k != "przyklady"}, ensure_ascii=False))
    json.dump(W, open(os.path.join(HERE, "wynik.json"), "w"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
