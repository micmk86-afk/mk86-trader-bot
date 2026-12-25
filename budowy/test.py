"""Construction season across the sector (rule: budowy/REGULA.md). python3 budowy/test.py"""
import importlib.util, json, os, random, statistics as st
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
s = importlib.util.spec_from_file_location("m", os.path.join(ROOT, "piec_testow", "test_bcdg.py")); M = importlib.util.module_from_spec(s); s.loader.exec_module(M)
SP = {"ITB": ("deweloperzy USA (ETF ITB)", "US"), "XHB": ("budownictwo USA (ETF XHB)", "US"), "VMC": ("Vulcan Materials", "US"),
      "MLM": ("Martin Marietta", "US"), "CRH": ("CRH", "US"), "HEI.DE": ("Heidelberg Materials", "DE"), "HD": ("Home Depot", "US"),
      "LOW": ("Lowe's", "US"), "CAT": ("Caterpillar", "US"), "DE": ("Deere", "US"), "BDX.WA": ("Budimex", "PL"),
      "DOM.WA": ("Dom Development", "PL"), "MRB.WA": ("Mirbud", "PL")}
PL = ["PKN.WA", "PKO.WA", "PZU.WA", "KGH.WA", "PEO.WA"]
OKNA = {"A. przed wiosną (1 gru → 1 mar)": ((12, 1), (3, 1), -1), "B. wiosna (1 mar → 1 cze)": ((3, 1), (6, 1), 0), "C. 1 sty → 1 cze": ((1, 1), (6, 1), 0)}


def ost(c, d):
    ks = [k for k in c if k <= d]
    return c[max(ks)] if ks else None


def main():
    C = {t: M.get(t, 946684800) for t in list(SP) + PL + ["^GSPC", "^GDAXI"]}
    def rynek(kraj, a, b):
        if kraj == "PL":
            v = [ost(C[t], b) / ost(C[t], a) - 1 for t in PL if C[t] and ost(C[t], a) and ost(C[t], b)]
            return st.fmean(v) if v else None
        r = C["^GSPC" if kraj == "US" else "^GDAXI"]; ra, rb = ost(r, a), ost(r, b)
        return rb / ra - 1 if ra and rb else None
    res = {}; ok_any = False; L = []
    for nm, ((m1, d1), (m2, d2), yoff) in OKNA.items():
        lata = {}; spol = {}
        for y in range(2001, 2026):
            a = "%d-%02d-%02d" % (y + yoff, m1, d1); b = "%d-%02d-%02d" % (y, m2, d2)
            for t, (nazwa, kraj) in SP.items():
                c = C[t]
                if not c or min(c) > a:
                    continue
                pa, pb, rm = ost(c, a), ost(c, b), rynek(kraj, a, b)
                if None in (pa, pb, rm):
                    continue
                x = (pb / pa - 1) - rm - 0.01
                lata.setdefault(y, []).append(x); spol.setdefault(nazwa, []).append((y, x))
        sr = {y: st.fmean(v) for y, v in lata.items()}
        h1 = [x for y, x in sr.items() if y <= 2012]; h2 = [x for y, x in sr.items() if y >= 2013]
        rnd = random.Random(23); bs = sorted(st.fmean(rnd.choice(h2) for _ in h2) for _ in range(6000)); lo = bs[int(0.0083 * len(bs))]
        ok = st.fmean(h1) > 0 and st.fmean(h2) > 0 and lo > 0; ok_any |= ok
        pl2 = [x for n, v in spol.items() if SP[[k for k in SP if SP[k][0] == n][0]][1] == "PL" for y, x in v if y >= 2013]
        res[nm] = {"2000_2012": round(100 * st.fmean(h1), 2), "2013_2025": round(100 * st.fmean(h2), 2), "dolna": round(100 * lo, 2),
                   "lata_na_plus_2013_2025": round(100 * sum(x > 0 for x in h2) / len(h2)), "zaliczone": ok,
                   "polska_2013_2025": round(100 * st.fmean(pl2), 2) if pl2 else None,
                   "spolki_2013_2025": {n: round(100 * st.fmean([x for y, x in v if y >= 2013]), 1) for n, v in spol.items() if any(y >= 2013 for y, _ in v)}}
        L.append("%s: 2000–2012 %+.2f pkt, 2013–2025 %+.2f pkt (na plusie %d%% lat), dolna %+.2f, Polska 2013–2025 %s → %s" % (
            nm, res[nm]["2000_2012"], res[nm]["2013_2025"], res[nm]["lata_na_plus_2013_2025"], res[nm]["dolna"], res[nm]["polska_2013_2025"], "ZALICZONE" if ok else "nie"))
    json.dump({"okna": res, "jakiekolwiek": ok_any}, open(os.path.join(HERE, "wynik.json"), "w"), ensure_ascii=False, indent=1)
    open(os.path.join(HERE, "wynik.txt"), "w").write("\n".join(L) + "\n")
    print("\n".join(L))
    for nm, v in res.items():
        print(nm, sorted(v["spolki_2013_2025"].items(), key=lambda kv: -kv[1]))


if __name__ == "__main__":
    main()
