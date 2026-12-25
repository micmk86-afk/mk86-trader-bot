"""Power tool companies: construction-season window and description (rule: narzedzia/REGULA.md). python3 narzedzia/test.py"""
import datetime as dt, importlib.util, json, os, random, statistics as st
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
s = importlib.util.spec_from_file_location("m", os.path.join(ROOT, "piec_testow", "test_bcdg.py")); M = importlib.util.module_from_spec(s); s.loader.exec_module(M)
SP = {"SWK": ("Stanley Black & Decker (DeWalt)", "^GSPC"), "0669.HK": ("Techtronic (Milwaukee, Ryobi)", "^HSI"),
      "6586.T": ("Makita", "^N225"), "SNA": ("Snap-on", "^GSPC")}


def ost(c, d):
    ks = [k for k in c if k <= d]
    return c[max(ks)] if ks else None


def main():
    C = {t: M.get(t, 946684800) for t in list(SP) + ["^GSPC", "^HSI", "^N225"]}
    lata = {}
    for t, (nm, rk) in SP.items():
        c, r = C[t], C[rk]
        for y in range(2000, 2026):
            a, b = "%d-02-28" % y, "%d-06-30" % y
            if not c or min(c) > a:
                continue
            pa, pb, ra, rb = ost(c, a), ost(c, b), ost(r, a), ost(r, b)
            if None in (pa, pb, ra, rb):
                continue
            lata.setdefault(y, {})[t] = (pb / pa - 1) - (rb / ra - 1) - 0.01
    sr = {y: st.fmean(v.values()) for y, v in lata.items()}
    h1 = [x for y, x in sr.items() if y <= 2012]; h2 = [x for y, x in sr.items() if y >= 2013]
    rnd = random.Random(19); bs = sorted(st.fmean(rnd.choice(h2) for _ in h2) for _ in range(5000))
    ok = st.fmean(h1) > 0 and st.fmean(h2) > 0 and bs[125] > 0
    opis = {}
    for t, (nm, rk) in list(SP.items()) + [("^GSPC", ("S&P 500", None)), ("^HSI", ("Hang Seng", None)), ("^N225", ("Nikkei", None))]:
        c = C[t]; ks = [k for k in sorted(c) if k >= "2015-01-01"]
        lat = (dt.date.fromisoformat(ks[-1]) - dt.date.fromisoformat(ks[0])).days / 365.25
        sz = dd = 0
        for k in ks:
            sz = max(sz, c[k]); dd = min(dd, c[k] / sz - 1)
        opis[nm] = {"rocznie_od_2015": round(100 * ((c[ks[-1]] / c[ks[0]]) ** (1 / lat) - 1), 1), "maks_spadek": round(100 * dd), "pod_szczytem": round(100 * (c[ks[-1]] / sz - 1))}
    per = {SP[t][0]: round(100 * st.fmean([v[t] for v in lata.values() if t in v and True]), 2) for t in SP}
    res = {"sezon_2000_2012": round(100 * st.fmean(h1), 2), "sezon_2013_2025": round(100 * st.fmean(h2), 2), "dolna_2013_2025": round(100 * bs[125], 2),
           "lata_na_plus_2013_2025": round(100 * sum(x > 0 for x in h2) / len(h2)), "spolki_srednio": per, "zaliczony": ok, "opis_od_2015": opis}
    json.dump(res, open(os.path.join(HERE, "wynik.json"), "w"), ensure_ascii=False, indent=1)
    print(json.dumps(res, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
