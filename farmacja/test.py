"""Pharma: description, crisis behaviour and the XLV-after-drop test (rule: farmacja/REGULA.md). python3 farmacja/test.py"""
import concurrent.futures as cf, datetime as dt, importlib.util, json, os, statistics as st
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
s = importlib.util.spec_from_file_location("m", os.path.join(ROOT, "piec_testow", "test_bcdg.py")); M = importlib.util.module_from_spec(s); s.loader.exec_module(M)
SP = {"Duże firmy": {"LLY": "Eli Lilly", "NVO": "Novo Nordisk", "JNJ": "Johnson & Johnson", "PFE": "Pfizer", "MRK": "Merck", "ABBV": "AbbVie",
                     "AZN": "AstraZeneca", "NVS": "Novartis", "ROG.SW": "Roche", "SNY": "Sanofi", "GSK": "GSK", "BMY": "Bristol-Myers",
                     "AMGN": "Amgen", "GILD": "Gilead", "REGN": "Regeneron", "VRTX": "Vertex"},
      "ETF-y": {"XLV": "ETF opieka zdrowotna (XLV)", "IBB": "ETF biotechnologia (IBB)", "XBI": "ETF małe biotechnologie (XBI)", "SPY": "S&P 500 (porównanie)"},
      "Polska": {"CLN.WA": "Celon Pharma", "MAB.WA": "Mabion", "SLV.WA": "Selvita", "RVU.WA": "Ryvu", "BIO.WA": "Bioton", "PEL.WA": "Pelion",
                 "NEU.WA": "Neuca", "SNT.WA": "Synektik"}}
KRYZYSY = {"2008": ("2007-10-09", "2009-03-09"), "2020": ("2020-02-19", "2020-03-23"), "2022": ("2022-01-03", "2022-10-12")}


def ost(c, d):
    ks = [k for k in c if k <= d]
    return c[max(ks)] if ks else None


def main():
    syms = [t for g in SP.values() for t in g] + ["^GSPC"]
    with cf.ThreadPoolExecutor(8) as ex:
        C = dict(zip(syms, ex.map(lambda t: M.get(t, 946684800), syms)))
    opis = {}
    for g, v in SP.items():
        opis[g] = {}
        for t, nm in v.items():
            c = C.get(t) or {}; ks = [k for k in sorted(c) if k >= "2015-01-01"]
            if len(ks) < 500:
                opis[g][nm] = None; continue
            lat = (dt.date.fromisoformat(ks[-1]) - dt.date.fromisoformat(ks[0])).days / 365.25
            sz = dd = 0
            for k in ks:
                sz = max(sz, c[k]); dd = min(dd, c[k] / sz - 1)
            rok = [k for k in ks if k <= str(dt.date.fromisoformat(ks[-1]) - dt.timedelta(days=365))]
            kr = {}
            for nmk, (a, b) in KRYZYSY.items():
                if min(c) <= a:
                    kr[nmk] = round(100 * (ost(c, b) / ost(c, a) - 1))
            opis[g][nm] = {"od": ks[0][:4], "rocznie": round(100 * ((c[ks[-1]] / c[ks[0]]) ** (1 / lat) - 1), 1), "maks_spadek": round(100 * dd),
                           "rok": round(100 * (c[ks[-1]] / c[rok[-1]] - 1), 1), "pod_szczytem": round(100 * (c[ks[-1]] / sz - 1)), "kryzysy": kr}
    # test
    x, sp = C["XLV"], C["^GSPC"]; ks = sorted(x)
    me = [i for i in range(252, len(ks)) if i + 1 == len(ks) or ks[i + 1][:7] != ks[i][:7]]
    sig = []; ostatni = None
    for i in me:
        mx = max(x[k] for k in ks[i - 252:i + 1])
        if x[ks[i]] <= 0.85 * mx and (ostatni is None or i - ostatni >= 126) and i + 252 < len(ks):
            a, b = ks[i], ks[i + 252]
            sig.append((a, round(100 * ((x[b] / x[a] - 1) - (ost(sp, b) / ost(sp, a) - 1) - 0.002), 1))); ostatni = i
    def ok_(v):
        return len(v) >= 2 and st.fmean(v) > 0 and sum(e > 0 for e in v) / len(v) >= 0.6
    p1 = [e for d, e in sig if d < "2013"]; p2 = [e for d, e in sig if d >= "2013"]
    ok = ok_(p1) and ok_(p2)
    res = {"opis": opis, "sygnaly": sig, "zaliczony": ok}
    json.dump(res, open(os.path.join(HERE, "wynik.json"), "w"), ensure_ascii=False, indent=1)
    for g, v in opis.items():
        print("\n##", g)
        for nm, o in sorted(v.items(), key=lambda kv: -(kv[1]["rocznie"] if kv[1] else -99)):
            print("  %-30s %s" % (nm, o))
    print("\nSygnały XLV ≥15% pod szczytem:", sig, "→", "ZALICZONY" if ok else "nie")


if __name__ == "__main__":
    main()
