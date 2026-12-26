"""K5 (buy when VIX > 30) and K6 (SMA200 exit) - rule: krach/REGULA.md, dopisek."""
import importlib.util, json, os, statistics as st
HERE = os.path.dirname(os.path.abspath(__file__))
s = importlib.util.spec_from_file_location("k", os.path.join(HERE, "test.py")); k = importlib.util.module_from_spec(s); s.loader.exec_module(k)


def k5(spy, vix):
    d = sorted(set(spy) & set(vix)); c = [spy[x] for x in d]; v = [vix[x] for x in d]
    kup, i = [], 0
    while i < len(d) - 252:
        if v[i] > 30:
            kup.append((d[i].isoformat(), c[i + 252] / c[i] - 1)); i += 60
        else:
            i += 1
    los = [c[i + 252] / c[i] - 1 for i in range(len(c) - 252)]
    r = [x[1] for x in kup]
    return {"kupien": len(r), "srednio_proc": round(100 * st.fmean(r), 1), "losowo_proc": round(100 * st.fmean(los), 1),
            "na_plus_proc": round(100 * sum(x > 0 for x in r) / len(r), 0), "najgorsze_proc": round(100 * min(r), 1),
            "daty": [x[0] for x in kup], "zaliczony": st.fmean(r) > st.fmean(los) and sum(x > 0 for x in r) / len(r) >= 0.7}


def k6(spy, od, do):
    d = [x for x in sorted(spy) if od <= x.isoformat() < do]; c = [spy[x] for x in d]
    def stat(eq):
        lat = len(eq) / 252; sz, m = eq[0], 0
        for e in eq:
            sz = max(sz, e); m = min(m, e / sz - 1)
        return round(100 * ((eq[-1] / eq[0]) ** (1 / lat) - 1), 2), round(100 * m, 1)
    trz = [x / c[200] for x in c[200:]]
    eq, w, zm = [1.0], c[199] > sum(c[0:200]) / 200, 0
    for i in range(200, len(c) - 1):
        if w:
            eq.append(eq[-1] * c[i + 1] / c[i])
        else:
            eq.append(eq[-1])
        nowe = c[i + 1] > sum(c[i - 199:i + 1]) / 200
        if nowe != w:
            eq[-1] *= 0.999; w = nowe; zm += 1
    a, b = stat(trz), stat(eq)
    return {"trzymanie_rocznie": a[0], "trzymanie_spadek": a[1], "sma200_rocznie": b[0], "sma200_spadek": b[1], "zmian": zm,
            "zaliczony": b[1] > a[1] and b[0] >= a[0] - 1}


spy = k.yahoo("SPY"); vix = k.yahoo("%5EVIX")
w = {"K5": k5(spy, vix), "K6_1994_2010": k6(spy, "1993", "2010"), "K6_2010_2026": k6(spy, "2010", "2027")}
json.dump(w, open(os.path.join(HERE, "k56_wynik.json"), "w"), indent=1)
print(json.dumps(w))
