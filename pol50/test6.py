"""P6: crash-risk indicators (1-month volatility, price vs SMA200) on 8 non-US markets (rule: pol50/REGULA.md, dopisek 2)."""
import importlib.util, json, math, os, statistics as st
HERE = os.path.dirname(os.path.abspath(__file__))
s = importlib.util.spec_from_file_location("t", os.path.join(HERE, "test.py")); t = importlib.util.module_from_spec(s); s.loader.exec_module(t)


def rynek(sym, rok):
    d = t.yahoo(sym); ks = sorted(k for k in d if k.year >= 1990); c = [d[k] for k in ks]
    rows = []
    for i in range(260, len(c) - rok):
        if ks[i].month == ks[i + 1].month:
            continue
        krach, sz = False, c[i]
        for j in range(i, i + rok):
            sz = max(sz, c[j])
            if c[j] <= 0.8 * sz:
                krach = True; break
        r = [math.log(c[m] / c[m - 1]) for m in range(i - 20, i + 1)]
        rows.append((st.pstdev(r), c[i] / (sum(c[i - 199:i + 1]) / 200) - 1, krach))
    rs = sorted(rows, key=lambda x: x[0]); n = len(rs)
    sz = lambda g: round(100 * sum(x[2] for x in g) / len(g), 0) if g else None
    z = {"miesiecy": n, "zmienn_spokojnie": sz(rs[:n // 5]), "zmienn_nerwowo": sz(rs[-n // 5:]),
         "sma_powyzej5": sz([x for x in rows if x[1] >= 0.05]), "sma_ponizej": sz([x for x in rows if x[1] < 0])}
    z["zmienn_ok"] = z["zmienn_nerwowo"] >= 2 * max(z["zmienn_spokojnie"], 1)
    z["sma_ok"] = z["sma_ponizej"] >= 2 * max(z["sma_powyzej5"], 1)
    return z


W = {x: rynek(x, 252) for x in "^GDAXI ^FTSE ^N225 ^HSI ^BVSP ^KS11 ^BSESN".split()}
W["BTC-USD"] = rynek("BTC-USD", 365)
W["zmiennosc_potwierdzona"] = sum(v["zmienn_ok"] for v in W.values()) >= 6
W["sma200_potwierdzona"] = sum(v["sma_ok"] for k, v in W.items() if isinstance(v, dict)) >= 6
json.dump(W, open(os.path.join(HERE, "p6_wynik.json"), "w"), indent=1)
for k, v in W.items():
    print(k, v)
