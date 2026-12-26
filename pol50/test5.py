"""P5: volatility-scaled exposure vs holding, 9 indices + BTC (rule: pol50/REGULA.md, dopisek)."""
import importlib.util, json, math, os, statistics as st
HERE = os.path.dirname(os.path.abspath(__file__))
s = importlib.util.spec_from_file_location("t", os.path.join(HERE, "test.py")); t = importlib.util.module_from_spec(s); s.loader.exec_module(t)


def run(sym, cel, rok):
    d = t.yahoo(sym); ks = sorted(k for k in d if k.year >= 1990); c = [d[k] for k in ks]
    eq, bh, w, rs, rb = [1.0], [1.0], 1.0, [], []
    for i in range(21, len(c) - 1):
        if i % 5 == 0:
            r = [math.log(c[m] / c[m - 1]) for m in range(i - 19, i + 1)]
            nw = min(1.0, cel / (st.pstdev(r) * math.sqrt(rok) or 1e-9))
            eq[-1] *= 1 - 0.001 * abs(nw - w); w = nw
        x = c[i + 1] / c[i] - 1
        eq.append(eq[-1] * (1 + w * x)); bh.append(bh[-1] * (1 + x)); rs.append(w * x); rb.append(x)
    def stat(e, r):
        lat = len(r) / rok; sz, m = e[0], 0
        for v in e:
            sz = max(sz, v); m = min(m, v / sz - 1)
        cagr = (e[-1] / e[0]) ** (1 / lat) - 1
        return round(100 * cagr, 2), round(100 * m, 1), round(cagr / (st.pstdev(r) * math.sqrt(rok)), 3)
    a, b = stat(eq, rs), stat(bh, rb)
    return {"od": ks[0].isoformat(), "zmienn_rocznie": a[0], "trzymanie_rocznie": b[0], "zmienn_spadek": a[1], "trzymanie_spadek": b[1],
            "zmienn_zysk_na_ryzyko": a[2], "trzymanie_zysk_na_ryzyko": b[2]}


W = {s_: run(s_, 0.15, 252) for s_ in "^GSPC ^IXIC ^GDAXI ^FTSE ^N225 ^HSI ^BVSP ^KS11 ^BSESN".split()}
W["BTC-USD"] = run("BTC-USD", 0.50, 365)
W["mniejszy_spadek"] = sum(v["zmienn_spadek"] > v["trzymanie_spadek"] for v in W.values())
W["lepszy_zysk_na_ryzyko"] = sum(v["zmienn_zysk_na_ryzyko"] > v["trzymanie_zysk_na_ryzyko"] for k, v in W.items() if isinstance(v, dict))
W["zaliczony"] = W["mniejszy_spadek"] >= 8 and W["lepszy_zysk_na_ryzyko"] >= 7
json.dump(W, open(os.path.join(HERE, "p5_wynik.json"), "w"), indent=1)
for k, v in W.items():
    print(k, v)
