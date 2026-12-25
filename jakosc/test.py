"""Fundamental quality score test (rule: jakosc/REGULA.md). python3 jakosc/test.py CT_JSON"""
import gzip, importlib.util, json, os, random, statistics as st, sys, time, urllib.request
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
s = importlib.util.spec_from_file_location("m", os.path.join(ROOT, "piec_testow", "test_bcdg.py")); M = importlib.util.module_from_spec(s); s.loader.exec_module(M)
UA = {"User-Agent": "research-script contact@example.com"}
CACHE = os.path.join(HERE, "frames_cache.json.gz")
POLA = {"ni": ("us-gaap/NetIncomeLoss/USD", ""), "a": ("us-gaap/Assets/USD", "Q4I"), "l": ("us-gaap/Liabilities/USD", "Q4I"),
        "ac": ("us-gaap/AssetsCurrent/USD", "Q4I"), "lc": ("us-gaap/LiabilitiesCurrent/USD", "Q4I"),
        "ocf": ("us-gaap/NetCashProvidedByUsedInOperatingActivities/USD", ""), "sh": ("dei/EntityCommonStockSharesOutstanding/shares", "Q4I")}


def frames():
    have = json.load(gzip.open(CACHE, "rt")) if os.path.exists(CACHE) else {}
    for r in range(2010, 2025):
        for k, (path, suf) in POLA.items():
            key = "%s_%d" % (k, r)
            if key in have:
                continue
            u = "https://data.sec.gov/api/xbrl/frames/%s/CY%d%s.json" % (path, r, suf)
            for t in range(3):
                try:
                    time.sleep(0.2)
                    d = json.loads(urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=60).read())
                    have[key] = {str(x["cik"]): x["val"] for x in d["data"]}
                    break
                except Exception:
                    time.sleep(3)
    json.dump(have, gzip.open(CACHE, "wt"))
    return have


def pct(d, rev=False):
    ks = sorted(d, key=lambda k: d[k], reverse=rev); n = len(ks)
    return {k: (i + 0.5) / n for i, k in enumerate(ks)}


def main(ct):
    F = frames()
    cik2t = {}
    for v in json.load(open(ct)).values():
        cik2t.setdefault(str(v["cik_str"]), v["ticker"].replace(".", "-"))
    ceny = json.load(gzip.open(os.path.join(ROOT, "swieta_skan", "cache.json.gz"), "rt"))
    t2cik = {t: c for c, t in cik2t.items() if t in ceny}
    def px(t, d, after=True):
        c = ceny.get(t) or {}
        ks = sorted(k for k in c if (k >= d if after else k <= d))
        return (ks[0] if after else ks[-1], c[ks[0] if after else ks[-1]]) if ks else (None, None)
    wyniki = {}
    for r in range(2010, 2025):
        R = r + 1; d0 = "%d-05-01" % R; d1 = "%d-05-01" % (R + 1)
        if R == 2025:   # holding period runs into 2026: fetch fresh prices
            need = [t for t in t2cik if t2cik[t] in F.get("a_%d" % r, {})]
            p1 = int(time.mktime(time.strptime("2025-04-01", "%Y-%m-%d")))
            import concurrent.futures as cf
            with cf.ThreadPoolExecutor(8) as ex:
                for t, c in zip(need, ex.map(lambda t: M.get(t, p1), need)):
                    if c:
                        ceny[t] = c
        g = lambda k, cik: F.get("%s_%d" % (k, r), {}).get(cik)
        met = {"roa": {}, "liq": {}, "lev": {}, "cf": {}, "ey": {}}; ret = {}
        for t, cik in t2cik.items():
            a = g("a", cik)
            if not a or a <= 0:
                continue
            da, pa = px(t, d0); db, pb = px(t, d1, after=False) if R < 2026 else (None, None)
            if R == 2025:
                db, pb = px(t, "2099-01-01", after=False)
            if not pa or not pb or not da or not db or db <= da:
                continue
            ret[t] = pb / pa - 1
            if g("ni", cik) is not None:
                met["roa"][t] = g("ni", cik) / a
            if g("ac", cik) and g("lc", cik):
                met["liq"][t] = g("ac", cik) / g("lc", cik)
            if g("l", cik) is not None:
                met["lev"][t] = g("l", cik) / a
            if g("ocf", cik) is not None:
                met["cf"][t] = g("ocf", cik) / a
            if g("sh", cik) and g("ni", cik) is not None:
                met["ey"][t] = g("ni", cik) / (g("sh", cik) * pa)
        P = {k: pct(v, rev=(k == "lev")) for k, v in met.items()}   # lev: low debt -> high percentile
        sc = {}
        for t in ret:
            v = [P[k][t] for k in P if t in P[k]]
            if len(v) >= 4:
                sc[t] = st.fmean(v)
        if len(sc) < 50:
            continue
        ks = sorted(sc, key=sc.get); n = len(ks) // 5
        top, bot = ks[-n:], ks[:n]
        clip = lambda x: max(min(x, 5), -1)
        wyniki[R] = {"spolek": len(ks), "top": st.fmean(clip(ret[t]) for t in top) - 0.005, "bottom": st.fmean(clip(ret[t]) for t in bot) - 0.005,
                     "wszystkie": st.fmean(clip(ret[t]) for t in ks), "top_lista": sorted(top, key=lambda t: -sc[t])[:10]}
    nad = {R: w["top"] - w["wszystkie"] for R, w in wyniki.items()}
    def boot(v):
        rnd = random.Random(13); bs = sorted(st.fmean(rnd.choice(v) for _ in v) for _ in range(5000)); return bs[int(0.025 * len(bs))]
    h1 = [x for R, x in nad.items() if R <= 2017]; h2 = [x for R, x in nad.items() if R >= 2018]
    ok = st.fmean(h1) > 0 and st.fmean(h2) > 0 and boot(list(nad.values())) > 0
    L = ["Rok   spółek  najlepsze20%  wszystkie  najgorsze20%"]
    for R, w in sorted(wyniki.items()):
        L.append("%d  %5d   %+6.1f%%     %+6.1f%%    %+6.1f%%" % (R, w["spolek"], 100 * w["top"], 100 * w["wszystkie"], 100 * w["bottom"]))
    L.append("Nadwyżka najlepszych nad wszystkimi: 2011–2017 %+.1f pkt/rok, 2018–2025 %+.1f pkt/rok, dolna granica %+.1f, lepsze w %d z %d lat → %s"
             % (100 * st.fmean(h1), 100 * st.fmean(h2), 100 * boot(list(nad.values())), sum(x > 0 for x in nad.values()), len(nad), "ZALICZONY" if ok else "nie"))
    L.append("Najgorsze − wszystkie: %+.1f pkt/rok" % (100 * st.fmean(w["bottom"] - w["wszystkie"] for w in wyniki.values())))
    L.append("Najlepiej ocenione w 2025 (opis): " + ", ".join(wyniki[max(wyniki)]["top_lista"]))
    json.dump({"lata": wyniki, "zaliczony": ok}, open(os.path.join(HERE, "wynik.json"), "w"), ensure_ascii=False, indent=1)
    open(os.path.join(HERE, "wynik.txt"), "w").write("\n".join(L) + "\n"); print("\n".join(L))


if __name__ == "__main__":
    main(sys.argv[1])
