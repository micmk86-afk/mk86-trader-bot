"""Country ETF month seasonality (A) and country momentum (B). Rule: kraje/REGULA.md. python3 kraje/test.py"""
import concurrent.futures as cf, json, os, random, statistics as st, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "swieta_skan"))
import test as T  # noqa: E402
KRAJE = ("EWJ EWG EWQ EWI EWP EWU EWC EWA EWZ EWW EWY EWT EWH EWS INDA FXI MCHI EPOL TUR EZA ECH EWD EWN EWL EWK EWO EWM "
         "EIS ENZL EIDO EPHE THD VNM GREK EIRL ARGT EPU NORW EDEN EFNL KSA QAT UAE EWX EZU").split()
MIES = ["sty", "lut", "mar", "kwi", "maj", "cze", "lip", "sie", "wrz", "paź", "lis", "gru"]


def mies(c):
    last = {}
    for d in sorted(c):
        last[d[:7]] = c[d]
    ms = sorted(last)
    return {b: last[b] / last[a] - 1 for a, b in zip(ms, ms[1:])}


def boot(v, seed=1):
    rnd = random.Random(seed); bs = sorted(st.fmean(rnd.choice(v) for _ in v) for _ in range(5000))
    return bs[int(0.0125 * len(bs))]   # 97.5% one side ≈ 95% two-sided after /2


def main():
    with cf.ThreadPoolExecutor(8) as ex:
        dane = dict(zip(KRAJE + ["ACWI"], ex.map(T.yahoo, KRAJE + ["ACWI"])))
    m = {s: mies(c) for s, c in dane.items() if c}
    kraje = [s for s in KRAJE if s in m]
    wszystkie = sorted({k for s in kraje for k in m[s]})
    rown = {k: st.fmean([m[s][k] for s in kraje if k in m[s]]) for k in wszystkie}
    ref = {k: m["ACWI"].get(k, rown[k]) for k in wszystkie}
    # A
    par = {}
    for s in kraje:
        for mm in range(1, 13):
            r = {int(k[:4]): m[s][k] - ref[k] for k in m[s] if int(k[5:7]) == mm and k in ref}
            par[(s, mm)] = r
    kand = []
    for key, r in par.items():
        r1 = [r[y] for y in range(2000, 2013) if y in r]
        if len(r1) >= 10 and sum(x > 0 for x in r1) >= 9:
            kand.append((st.fmean(r1), key))
    wyb = [k for _, k in sorted(kand, reverse=True)[:10]]
    lata = {}
    for y in range(2013, 2026):
        v = [par[k][y] - 0.01 for k in wyb if y in par[k]]
        if v:
            lata[y] = st.fmean(v)
    srA, loA, trA = st.fmean(lata.values()), boot(list(lata.values())), sum(x > 0 for x in lata.values()) / len(lata)
    okA = srA > 0 and loA > 0 and trA >= 0.6
    # chance control: how many 9/13 pairs if months are shuffled per country-year? -> expected by binomial
    import math
    p9 = sum(math.comb(13, k) for k in range(9, 14)) / 2 ** 13
    L = ["A. Par kraj–miesiąc: %d; „pewniaków” 2000–2012: %d (sam przypadek dałby ok. %.0f)" % (len(par), len(kand), p9 * sum(1 for r in par.values() if len([y for y in range(2000, 2013) if y in r]) >= 10))]
    for s, mm in wyb:
        r = par[(s, mm)]
        a = [r[y] for y in range(2000, 2013) if y in r]; b = [r[y] - 0.01 for y in range(2013, 2026) if y in r]
        L.append("   %-5s %-4s 2000–2012: %+5.1f%% (%d/%d)   2013–2025 po kosztach: %+5.1f%% (%d/%d)" % (
            s, MIES[mm - 1], 100 * st.fmean(a), sum(x > 0 for x in a), len(a), 100 * st.fmean(b) if b else 0, sum(x > 0 for x in b), len(b)))
    L.append("   Koszyk 10 par w 2013–2025: %+.2f%% na miesiąc, dolna granica %+.2f, bije rynek w %d%% lat → %s" % (100 * srA, 100 * loA, 100 * trA, "ZALICZONY" if okA else "nie"))
    # B momentum
    def roczny(seq):
        return (1 + st.fmean(seq)) ** 12 - 1 if seq else None
    mom, eq, ac, poprz = {}, {}, {}, set()
    for i, k in enumerate(wszystkie):
        if i < 13:
            continue
        prev = wszystkie[i - 13:i - 1]
        sc = []
        for s in kraje:
            if all(p in m[s] for p in prev) and k in m[s]:
                v = 1.0
                for p in prev:
                    v *= 1 + m[s][p]
                sc.append((v, s))
        if len(sc) < 10:
            continue
        top = {s for _, s in sorted(sc, reverse=True)[:5]}
        obrot = len(top - poprz) / 5
        mom[k] = st.fmean(m[s][k] for s in top) - 0.01 * obrot; poprz = top
        eq[k] = st.fmean(m[s][k] for _, s in sc); ac[k] = ref[k]
    wB = {}
    for nm, (od, do) in {"2000–2012": ("2000", "2012-12"), "2013–2025": ("2013", "2025-12")}.items():
        ks = [k for k in mom if od <= k <= do]
        wB[nm] = {"momentum": roczny([mom[k] for k in ks]), "rowny": roczny([eq[k] for k in ks]), "acwi": roczny([ac[k] for k in ks])}
    okB = all(v["momentum"] - v["rowny"] >= 0.02 for v in wB.values())
    for nm, v in wB.items():
        L.append("B. %s: momentum 5 krajów %+.1f%%/rok, równy koszyk %+.1f%%/rok, ACWI %+.1f%%/rok" % (nm, 100 * v["momentum"], 100 * v["rowny"], 100 * v["acwi"]))
    L.append("   → %s" % ("ZALICZONE" if okB else "nie"))
    json.dump({"A": {"wybrane": ["%s %s" % (s, MIES[mm - 1]) for s, mm in wyb], "pewniakow": len(kand), "sr": round(100 * srA, 2), "dolna": round(100 * loA, 2),
                     "trafnosc": round(100 * trA), "zaliczony": okA}, "B": {k: {a: round(100 * b, 1) for a, b in v.items()} for k, v in wB.items()} | {"zaliczone": okB},
               "krajow": len(kraje)}, open(os.path.join(HERE, "wynik.json"), "w"), ensure_ascii=False, indent=1)
    open(os.path.join(HERE, "wynik.txt"), "w").write("\n".join(L) + "\n")
    print("Krajów z danymi: %d" % len(kraje)); print("\n".join(L))


if __name__ == "__main__":
    main()
