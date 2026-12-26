"""P8: what gains while US stocks crash (rule: pol50/REGULA.md, dopisek 3)."""
import importlib.util, json, os, statistics as st
HERE = os.path.dirname(os.path.abspath(__file__))
s = importlib.util.spec_from_file_location("t", os.path.join(HERE, "test.py")); t = importlib.util.module_from_spec(s); s.loader.exec_module(t)
spy = t.yahoo("SPY"); ks = sorted(k for k in spy if k.year >= 2003); c = [spy[k] for k in ks]
# bear markets: peak -> trough with >= 20% fall
bessy, sz_i, i = [], 0, 0
dno_i = None
for i in range(len(c)):
    if c[i] > c[sz_i]:
        if dno_i is not None and c[dno_i] <= 0.8 * c[sz_i]:
            bessy.append((ks[sz_i], ks[dno_i]))
        sz_i, dno_i = i, None
    elif dno_i is None or c[i] < c[dno_i]:
        dno_i = i
if dno_i is not None and c[dno_i] <= 0.8 * c[sz_i]:
    bessy.append((ks[sz_i], ks[dno_i]))


def cena(ser, d):
    k = [x for x in ser if x <= d]; return ser[max(k)] if k else None


W = {"bessy": [(a.isoformat(), b.isoformat(), round(100 * (spy[b] / spy[a] - 1), 1)) for a, b in bessy]}
for sym in ("GLD", "TLT", "IEF", "PLN=X", "CHFPLN=X"):
    ser = t.yahoo(sym); r = []
    for a, b in bessy:
        pa, pb = cena(ser, a), cena(ser, b)
        r.append(round(100 * (pb / pa - 1), 1) if pa and pb else None)
    ok = [x for x in r if x is not None]
    yk = sorted(x for x in ser if x.year >= 2004)
    lat = (yk[-1] - yk[0]).days / 365.25
    W[sym] = {"w_bessach_proc": r, "na_plus": sum(x > 0 for x in ok), "z": len(ok), "srednio_proc": round(st.fmean(ok), 1) if ok else None,
              "rocznie_2004_2026_proc": round(100 * ((ser[yk[-1]] / ser[yk[0]]) ** (1 / lat) - 1), 2)}
    W[sym]["przystan"] = bool(ok) and W[sym]["na_plus"] >= 0.75 * len(ok) and W[sym]["srednio_proc"] > 0
yk = sorted(x for x in spy if x.year >= 2004); W["SPY_rocznie_2004_2026_proc"] = round(100 * ((spy[yk[-1]] / spy[yk[0]]) ** (1 / ((yk[-1] - yk[0]).days / 365.25)) - 1), 2)
json.dump(W, open(os.path.join(HERE, "p8_wynik.json"), "w"), indent=1)
for k, v in W.items():
    print(k, v)
