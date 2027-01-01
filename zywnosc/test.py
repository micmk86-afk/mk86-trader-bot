"""Food seasonality (grains, meat, food ETFs). Rule: zywnosc/REGULA.md.
python3 zywnosc/test.py [--oficjalnie]   Information, not investment advice.
"""
import datetime as dt, json, math, os, statistics as st, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
import ochrona, sejf

INSTR = {"ZW=F": "pszenica", "KE=F": "pszenica twarda", "ZC=F": "kukurydza", "ZS=F": "soja", "ZR=F": "ryż", "ZO=F": "owies",
         "LE=F": "bydło (krowy)", "GF=F": "młode bydło", "HE=F": "świnie", "TSN": "kurczak (Tyson, zastępczo)",
         "DBA": "ETF koszyk rolny", "WEAT": "ETF pszenica", "CORN": "ETF kukurydza", "SOYB": "ETF soja", "MOO": "ETF spółki rolne"}
ETF_STRAT = ["DBA", "WEAT", "CORN", "SOYB"]
KOSZT = 0.006
SEJF = dt.date(2024, 1, 1)
MIES = ["sty", "lut", "mar", "kwi", "maj", "cze", "lip", "sie", "wrz", "paź", "lis", "gru"]


def miesieczne(sym):
    r = ochrona.yahoo(sym, "25y", "1mo")
    q = r["indicators"].get("adjclose", [{}])[0].get("adjclose") or r["indicators"]["quote"][0]["close"]
    pts = {}
    for t, c in zip(r["timestamp"], q):
        if c:
            d = dt.datetime.fromtimestamp(t, dt.timezone.utc).date()
            pts[(d.year, d.month)] = c          # last value for the month
    k = sorted(pts)
    out = []
    for a, b in zip(k, k[1:]):
        if (b[0] * 12 + b[1]) - (a[0] * 12 + a[1]) == 1 and b < (2027, 1):
            out.append((dt.date(b[0], b[1], 1), pts[b] / pts[a] - 1))
    return [(d, x) for d, x in out if d >= dt.date(2006, 1, 1)]


def tstat(a):
    return st.fmean(a) / (st.stdev(a) / math.sqrt(len(a))) if len(a) > 2 and st.stdev(a) > 0 else 0.0


def p_z_t(t, n):
    # two-sided p from t via normal approx with small-sample correction (df = n-1)
    df = max(n - 1, 1)
    z = t * (1 - 1 / (4 * df)) / math.sqrt(1 + t * t / (2 * df))
    return math.erfc(abs(z) / math.sqrt(2))


def main(oficjalnie=False):
    dane, tab, testy = {}, {}, []
    for s in INSTR:
        try:
            dane[s] = miesieczne(s)
        except Exception as e:
            print("brak", s, e); continue
        hist = [(d, x) for d, x in dane[s] if d < SEJF]
        tab[s] = {}
        for m in range(1, 13):
            a = [x for d, x in hist if d.month == m]
            if len(a) < 5:
                continue
            t = tstat(a)
            tab[s][m] = {"n": len(a), "sr_proc": round(100 * st.fmean(a), 2), "na_plusie_proc": round(100 * sum(x > 0 for x in a) / len(a)), "t": round(t, 2)}
            testy.append((p_z_t(t, len(a)), s, m))
    # Holm
    testy.sort(); M = len(testy); istotne = []
    for i, (p, s, m) in enumerate(testy):
        if p > 0.05 / (M - i):
            break
        istotne.append({"instrument": s, "nazwa": INSTR[s], "miesiac": MIES[m - 1], "p": round(p, 5), **tab[s][m]})
    # Test 2: vault repeat
    powt = {}
    trafy = trafy_n = 0
    for s, t in tab.items():
        ranking = sorted(t, key=lambda m: -t[m]["sr_proc"])
        dobre, zle = ranking[:3], ranking[-3:]
        sj = [(d, x) for d, x in dane[s] if d >= SEJF]
        w = n = 0
        for rok in (2024, 2025, 2026):
            rm = {d.month: x for d, x in sj if d.year == rok}
            for a in dobre:
                for b in zle:
                    if a in rm and b in rm:
                        n += 1; w += rm[a] > rm[b]
        powt[s] = {"dobre": [MIES[m - 1] for m in dobre], "zle": [MIES[m - 1] for m in zle], "par": n,
                   "dobry_lepszy_proc": round(100 * w / n) if n else None}
        trafy += w; trafy_n += n
    # Test 3: simple strategy
    strat = {}
    for s in ETF_STRAT:
        if s not in tab:
            continue
        dobre = sorted(tab[s], key=lambda m: -tab[s][m]["sr_proc"])[:3]
        for nazwa, od, do in (("historia", dt.date(2006, 1, 1), SEJF), ("sejf", SEJF, dt.date(2027, 1, 1))):
            seria = [(d, x) for d, x in dane[s] if od <= d < do]
            trzym = math.prod(1 + x for _, x in seria) - 1
            w, bylo = 1.0, False
            for d, x in seria:
                jest = d.month in dobre
                if jest != bylo:
                    w *= 1 - KOSZT
                if jest:
                    w *= 1 + x
                bylo = jest
            if bylo:
                w *= 1 - KOSZT
            strat.setdefault(s, {})[nazwa] = {"trzymanie_proc": round(100 * trzym, 1), "sezonowo_proc": round(100 * (w - 1), 1),
                                             "miesiace": [MIES[m - 1] for m in dobre]}
    out = {"instrumenty": {s: INSTR[s] for s in tab}, "testow": M, "istotne_po_holmie": istotne, "tabela": tab,
           "sejf_powtarzalnosc": powt, "sejf_razem_dobry_lepszy_proc": round(100 * trafy / trafy_n) if trafy_n else None,
           "strategia": strat}
    json.dump(out, open(os.path.join(HERE, "wynik.json"), "w"), ensure_ascii=False, indent=1)
    print(json.dumps({k: out[k] for k in ("testow", "istotne_po_holmie", "sejf_powtarzalnosc", "sejf_razem_dobry_lepszy_proc", "strategia")}, ensure_ascii=False, indent=1))
    if oficjalnie:
        sejf.otworz("zywnosc: sezonowość miesięczna zbóż, mięsa i ETF-ów rolnych", "zywnosc/REGULA.md", [dt.date(2006, 1, 1)], [0])


if __name__ == "__main__":
    main("--oficjalnie" in sys.argv)
