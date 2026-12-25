"""Whole GPW: description + tests from gpw/REGULA.md. python3 gpw/test.py"""
import concurrent.futures as cf, datetime as dt, gzip, importlib.util, json, os, random, statistics as st
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
s = importlib.util.spec_from_file_location("m", os.path.join(ROOT, "piec_testow", "test_bcdg.py")); M = importlib.util.module_from_spec(s); s.loader.exec_module(M)
PL = ["PKN.WA", "PKO.WA", "PZU.WA", "KGH.WA", "PEO.WA"]
BUD = [x + ".WA" for x in "ARH 1AT DVL ERB MVP TOR TRK UNI ECH MSW MSZ PXM MSP ELT PRM INK ITB".split()]
CACHE = os.path.join(HERE, "ceny.json.gz")


def ost(c, d):
    ks = [k for k in c if k <= d]
    return c[max(ks)] if ks else None


def boot(v, q=0.0125, seed=29):
    rnd = random.Random(seed); bs = sorted(st.fmean(rnd.choice(v) for _ in v) for _ in range(6000)); return bs[int(q * len(bs))]


def main():
    sp = json.load(open(os.path.join(HERE, "spolki.json")))["spolki"]
    tick = sorted({v["ticker"] for v in sp.values()} | set(PL) | set(BUD))
    if os.path.exists(CACHE):
        C = json.load(gzip.open(CACHE, "rt"))
    else:
        with cf.ThreadPoolExecutor(8) as ex:
            C = dict(zip(tick, ex.map(lambda t: M.get(t, 946684800), tick)))
        json.dump(C, gzip.open(CACHE, "wt"))
    # monthly closes
    mies = {}
    for t, c in C.items():
        last = {}
        for k in sorted(c):
            last[k[:7]] = c[k]
        ms = sorted(last); mies[t] = {b: last[b] / last[a] - 1 for a, b in zip(ms, ms[1:]) if last[a] > 0 and abs(last[b] / last[a] - 1) < 3}
    def rynek(a, b):
        v = [ost(C[t], b) / ost(C[t], a) - 1 for t in PL if C.get(t) and min(C[t]) <= a]
        return st.fmean(v) if v else None
    # Test 1
    lata, reszta = {}, []
    for y in range(2001, 2026):
        a, b, c2 = "%d-01-01" % y, "%d-06-01" % y, "%d-01-01" % (y + 1)
        rm, rm2 = rynek(a, b), rynek(b, c2) if y < 2025 else None
        v = []; w = []
        for t in BUD:
            c = C.get(t) or {}
            if not c or min(c) > a or max(c) < b:
                continue
            v.append((ost(c, b) / ost(c, a) - 1) - rm - 0.01)
            if rm2 is not None and max(c) >= c2:
                w.append((ost(c, c2) / ost(c, b) - 1) - rm2)
        if v:
            lata[y] = st.fmean(v)
        if w:
            reszta.append(st.fmean(w))
    x1 = list(lata.values()); lo1 = boot(x1)
    ok1 = st.fmean(x1) > 0 and lo1 > 0 and sum(x > 0 for x in x1) / len(x1) >= 0.6
    t1 = {"lat": len(x1), "srednio": round(100 * st.fmean(x1), 2), "dolna": round(100 * lo1, 2), "na_plus": round(100 * sum(x > 0 for x in x1) / len(x1)),
          "na_miesiac_sty_cze": round(100 * st.fmean(x1) / 5, 2), "na_miesiac_cze_sty": round(100 * st.fmean(reszta) / 7, 2) if reszta else None,
          "lata": {y: round(100 * x, 1) for y, x in lata.items()}, "zaliczony": ok1}
    # Test 2
    eq = {}
    for t, r in mies.items():
        if t in PL:
            pass
        for m, x in r.items():
            eq.setdefault(m, []).append(x)
    eqm = {m: st.fmean(v) for m, v in eq.items() if len(v) >= 10}
    roczne = {}
    for m, x in eqm.items():
        y, mm = int(m[:4]), int(m[5:7])
        roczne.setdefault(y, {"a": [], "b": []})["a" if mm <= 5 else "b"].append(x)
    d = {y: st.fmean(v["a"]) - st.fmean(v["b"]) for y, v in roczne.items() if v["a"] and v["b"] and 2001 <= y <= 2025}
    h1 = [x for y, x in d.items() if y <= 2012]; h2 = [x for y, x in d.items() if y >= 2013]
    ok2 = st.fmean(h1) > 0 and st.fmean(h2) > 0 and boot(h2) > 0
    t2 = {"2001_2012_pkt_na_mies": round(100 * st.fmean(h1), 2), "2013_2025_pkt_na_mies": round(100 * st.fmean(h2), 2), "dolna": round(100 * boot(h2), 2),
          "lata_lepsze_2013_2025": round(100 * sum(x > 0 for x in h2) / len(h2)), "zaliczony": ok2}
    # Description
    opis = []
    rev = {v["ticker"]: n for n, v in sp.items()}
    for t, c in C.items():
        ks = sorted(c)
        if t not in rev or len(ks) < 750 or ks[-1] < "2026-12-01":
            continue
        k0 = [k for k in ks if k >= "2015-01-01"]
        lat = (dt.date.fromisoformat(k0[-1]) - dt.date.fromisoformat(k0[0])).days / 365.25
        sz = dd = 0
        for k in k0:
            sz = max(sz, c[k]); dd = min(dd, c[k] / sz - 1)
        rok = [k for k in ks if k <= str(dt.date.fromisoformat(ks[-1]) - dt.timedelta(days=365))]
        if lat < 3 or not rok or c[k0[0]] <= 0:
            continue
        opis.append({"spolka": rev[t], "ticker": t, "od": k0[0][:4], "rocznie": round(100 * ((c[k0[-1]] / c[k0[0]]) ** (1 / lat) - 1), 1), "maks_spadek": round(100 * dd),
                     "rok": round(100 * (c[ks[-1]] / c[rok[-1]] - 1), 1), "pod_szczytem": round(100 * (c[ks[-1]] / sz - 1))})
    roc = [o["rocznie"] for o in opis]
    podsum = {"spolek": len(opis), "mediana_rocznie": round(st.median(roc), 1), "na_plusie_od_2015": round(100 * sum(x > 0 for x in roc) / len(roc)),
              "lepsze_od_koszyka_PL": None, "mediana_spadku": round(st.median(o["maks_spadek"] for o in opis)),
              "dzis_ponad_50proc_pod_szczytem": sum(o["pod_szczytem"] <= -50 for o in opis)}
    json.dump({"test1": t1, "test2": t2, "podsumowanie": podsum, "spolki": sorted(opis, key=lambda o: -o["rocznie"])},
              open(os.path.join(HERE, "wynik.json"), "w"), ensure_ascii=False, indent=1)
    print("Test 1 (inni budowlańcy):", {k: v for k, v in t1.items() if k != "lata"}); print("   lata:", t1["lata"])
    print("Test 2 (cała GPW sty–maj vs cze–gru):", t2); print("Podsumowanie:", podsum)
    o = sorted(opis, key=lambda o: -o["rocznie"])
    print("Top 15:", [(x["spolka"], x["rocznie"], x["maks_spadek"]) for x in o[:15]])
    print("Dół 15:", [(x["spolka"], x["rocznie"], x["maks_spadek"]) for x in o[-15:]])
    print("Ostatni rok top 10:", [(x["spolka"], x["rok"]) for x in sorted(opis, key=lambda o: -o["rok"])[:10]])


if __name__ == "__main__":
    main()
