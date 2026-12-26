"""T2: large US IPOs, returns from the 25th session after listing (rule: testy4/REGULA.md)."""
import json, os, statistics as st, time, urllib.request, datetime as dt
HERE = os.path.dirname(os.path.abspath(__file__))
IPO = ("META BABA SNAP SPOT UBER LYFT PINS ZM CRWD SNOW ABNB DASH PLTR U COIN RBLX RIVN HOOD ARM CART RDDT ALAB "
       "BIRK KVYO ONON DUOL GTLB DDOG NET WORK BILL ASAN AFRM BMBL TOST CPNG DOCS PATH S MNDY GFS CRWV CRCL CAVA KVUE").split()
START, HOR = 25, (21, 63, 126, 250)


def dane(sym):
    u = "https://query1.finance.yahoo.com/v8/finance/chart/%s?period1=0&period2=%d&interval=1d" % (sym, int(time.time()))
    r = json.loads(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=30).read())["chart"]["result"][0]
    c = r["indicators"]["adjclose"][0]["adjclose"]
    time.sleep(0.2)
    return [(dt.datetime.utcfromtimestamp(t).date(), x) for t, x in zip(r["timestamp"], c) if x]


if __name__ == "__main__":
    spy = dict(dane("SPY")); dni_spy = sorted(spy)
    wiersze = []
    for sym in IPO:
        try:
            d = dane(sym)
        except Exception:
            print("brak", sym); continue
        if len(d) < START + 22 or d[0][0] < dt.date(2012, 1, 1):
            print("pomijam", sym, d[0][0] if d else None); continue
        c = [x for _, x in d]; w = {"spolka": sym, "debiut": d[0][0].isoformat(), "wzrost_25_sesji_proc": round(100 * (c[START] / c[0] - 1), 1)}
        for h in HOR:
            if START + h < len(c):
                a, b = d[START][0], d[START + h][0]
                sa = spy.get(a) or spy[max(x for x in dni_spy if x <= a)]; sb = spy.get(b) or spy[max(x for x in dni_spy if x <= b)]
                w["%d" % h] = round(100 * (c[START + h] / c[START] - 1), 1); w["%d_vs_spy" % h] = round(100 * (c[START + h] / c[START] - sb / sa), 1)
        wiersze.append(w)
    def opis(grupa, nazwa):
        out = {"grupa": nazwa, "spolek": len(grupa)}
        for h in HOR:
            xs = [g["%d" % h] for g in grupa if "%d" % h in g]; vs = [g["%d_vs_spy" % h] for g in grupa if "%d_vs_spy" % h in g]
            if xs:
                out["%d sesji" % h] = {"n": len(xs), "mediana_proc": round(st.median(xs), 1), "na_plus_proc": round(100 * sum(x > 0 for x in xs) / len(xs)),
                                       "mediana_vs_spy_pkt": round(st.median(vs), 1), "bije_spy_proc": round(100 * sum(x > 0 for x in vs) / len(vs)),
                                       "najgorszy_proc": min(xs), "najlepszy_proc": max(xs)}
        z = out.get("250 sesji"); out["przewaga"] = bool(z and z["mediana_vs_spy_pkt"] > 0 and z["bije_spy_proc"] >= 60)
        return out
    W = {"wszystkie": opis(wiersze, "wszystkie"), "po_wzroscie_30": opis([w for w in wiersze if w["wzrost_25_sesji_proc"] > 30], "wzrost >30% w 25 sesji"),
         "spolki": wiersze}
    print(json.dumps({k: v for k, v in W.items() if k != "spolki"}, ensure_ascii=False, indent=1))
    json.dump(W, open(os.path.join(HERE, "t2.json"), "w"), ensure_ascii=False, indent=1)
