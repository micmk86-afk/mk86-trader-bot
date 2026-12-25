"""Copying billionaire 13F portfolios with a 46-day lag (rule: miliarderzy/REGULA.md). python3 miliarderzy/test.py CT_JSON"""
import collections, concurrent.futures as cf, datetime as dt, importlib.util, json, os, random, statistics as st, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import tickery as tk  # noqa: E402
s = importlib.util.spec_from_file_location("m", os.path.join(ROOT, "piec_testow", "test_bcdg.py")); M = importlib.util.module_from_spec(s); s.loader.exec_module(M)
NAJBOGATSI = {"Musk": "TSLA", "Bezos": "AMZN", "Ellison": "ORCL", "Zuckerberg": "META", "Page i Brin": "GOOGL", "Arnault": "MC.PA",
              "Ballmer": "MSFT", "Huang": "NVDA", "Buffett": "BRK-B"}


def main(ct):
    by = tk.mapa(ct); P = json.load(open(os.path.join(HERE, "portfele.json")))
    port = {}   # investor -> {quarter_end: [tickers]}
    for kto, qs in P.items():
        port[kto] = {}
        for q, d in qs.items():
            ts = []
            for h in d["top10"]:
                t = tk.ticker(h["cusip"], h["nazwa"], by)
                if t and t not in ts:
                    ts.append(t)
            port[kto][q] = ts
    tick = sorted({t for v in port.values() for ts in v.values() for t in ts} | set(NAJBOGATSI.values()) | {"SPY"})
    p1 = int(dt.datetime(2017, 1, 1).timestamp())
    with cf.ThreadPoolExecutor(8) as ex:
        ceny = dict(zip(tick, ex.map(lambda t: M.get(t, p1), tick)))
    spy = ceny["SPY"]; dni = sorted(spy)

    def wejscie(q):
        d = str(dt.date.fromisoformat(q) + dt.timedelta(days=46))
        c = [x for x in dni if x >= d]
        return c[0] if c else None

    def cena(t, d):
        c = ceny.get(t) or {}
        if d in c:
            return c[d]
        ks = [k for k in c if k <= d]
        return c[max(ks)] if ks else None

    def okresy(sklad):   # sklad: {quarter: [tickers]} -> list of (entry, exit, ret, spy_ret)
        qs = sorted(sklad); out = []; w_old = {}
        for i, q in enumerate(qs):
            a = wejscie(q)
            b = wejscie(qs[i + 1]) if i + 1 < len(qs) else dni[-1]
            if not a or not b or a >= b:
                continue
            ts = [t for t in sklad[q] if cena(t, a) and cena(t, b)]
            if not ts:
                r = 0.005; w = {}
            else:
                w = {t: 1 / len(ts) for t in ts}
                r = st.fmean(cena(t, b) / cena(t, a) - 1 for t in ts)
            obrot = sum(abs(w.get(t, 0) - w_old.get(t, 0)) for t in set(w) | set(w_old))
            r -= 0.005 * obrot; w_old = w
            out.append((a, b, r, spy[b] / spy[a] - 1))
        return out

    wyn = {kto: okresy(v) for kto, v in port.items()}
    # consensus
    kw = collections.defaultdict(collections.Counter)
    for kto, v in port.items():
        for q, ts in v.items():
            for t in ts:
                kw[q][t] += 1
    kons = {q: [t for t, n in c.items() if n >= 3] for q, c in kw.items()}
    wyn_k = okresy(kons)

    def podsum(lst):
        if not lst:
            return {}
        v = 1.0; s_ = 1.0
        for _, _, r, sr in lst:
            v *= 1 + r; s_ *= 1 + sr
        lat = (dt.date.fromisoformat(lst[-1][1]) - dt.date.fromisoformat(lst[0][0])).days / 365.25
        return {"od": lst[0][0], "do": lst[-1][1], "kopia_rocznie": round(100 * (v ** (1 / lat) - 1), 1), "SPY_rocznie": round(100 * (s_ ** (1 / lat) - 1), 1),
                "kwartaly_lepsze": round(100 * sum(r > sr for _, _, r, sr in lst) / len(lst))}

    def test(series):   # series: {entry_date: excess}
        out = {}
        for nm, od, do in (("2017–2021", "2017", "2021"), ("2022–2026", "2022", "2026"), ("całość", "2017", "2026")):
            x = [e for d, e in series.items() if od <= d[:4] <= do]
            rnd = random.Random(11); bs = sorted(st.fmean(rnd.choice(x) for _ in x) for _ in range(4000)) if x else [0]
            out[nm] = {"kwartalow": len(x), "przewaga_kw": round(100 * st.fmean(x), 2) if x else None, "dolna": round(100 * bs[int(0.0125 * len(bs))], 2)}
        return out

    srednia = collections.defaultdict(list)
    for kto, lst in wyn.items():
        for a, b, r, sr in lst:
            srednia[a[:7]].append(r - sr)
    s1 = {m: st.fmean(v) for m, v in srednia.items()}
    t1 = test(s1); t2 = test({a[:7]: r - sr for a, b, r, sr in wyn_k})
    ok1 = t1["2017–2021"]["przewaga_kw"] > 0 and t1["2022–2026"]["przewaga_kw"] > 0 and t1["całość"]["dolna"] > 0
    ok2 = t2["2017–2021"]["przewaga_kw"] > 0 and t2["2022–2026"]["przewaga_kw"] > 0 and t2["całość"]["dolna"] > 0
    czeste = collections.Counter()
    for kto, v in port.items():
        for t in {t for ts in v.values() for t in ts}:
            czeste[t] += 1
    teraz = {kto: v[max(v)] for kto, v in port.items() if v}
    kons_teraz = kons[max(kons)]
    bog = {}
    for kto, t in NAJBOGATSI.items():
        c = ceny.get(t) or {}
        ks = sorted(c)
        if ks:
            a, b = ks[0], ks[-1]; lat = (dt.date.fromisoformat(b) - dt.date.fromisoformat(a)).days / 365.25
            bog[kto] = {"akcja": t, "rocznie": round(100 * ((c[b] / c[a]) ** (1 / lat) - 1), 1)}
    sa, sb = sorted(spy)[0], sorted(spy)[-1]
    spy_r = round(100 * ((spy[sb] / spy[sa]) ** (365.25 / (dt.date.fromisoformat(sb) - dt.date.fromisoformat(sa)).days) - 1), 1)
    res = {"inwestorzy": {k: podsum(v) for k, v in wyn.items()}, "konsensus": podsum(wyn_k), "test1": t1, "test1_ok": ok1, "test2": t2, "test2_ok": ok2,
           "wspolne": czeste.most_common(15), "teraz_top10": teraz, "konsensus_teraz": kons_teraz, "najbogatsi_akcje": bog, "SPY_rocznie_od_2017": spy_r}
    json.dump(res, open(os.path.join(HERE, "wynik.json"), "w"), ensure_ascii=False, indent=1)
    for k, v in res["inwestorzy"].items():
        print("%-26s %s" % (k, v))
    print("KONSENSUS", res["konsensus"]); print("Test 1", t1, ok1); print("Test 2", t2, ok2)
    print("Wspólne:", res["wspolne"]); print("Konsensus dziś:", kons_teraz); print("Najbogatsi:", bog, "SPY", spy_r)
    for k, v in teraz.items():
        print(k, v)


if __name__ == "__main__":
    main(sys.argv[1])
