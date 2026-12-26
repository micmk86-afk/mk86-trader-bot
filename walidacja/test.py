"""Out-of-sample check of volatility targeting (rule: walidacja/REGULA.md)."""
import datetime as dt, importlib.util, json, math, os, random, statistics as st
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
s = importlib.util.spec_from_file_location("t", os.path.join(ROOT, "pol50", "test.py")); t = importlib.util.module_from_spec(s); s.loader.exec_module(t)
IDX = "^GSPC ^IXIC ^GDAXI ^FTSE ^N225 ^HSI ^BVSP ^KS11 ^BSESN".split()


def zwroty(sym):
    d = t.yahoo(sym); ks = sorted(k for k in d if k.year >= 1990); c = [d[k] for k in ks]
    return ks, [c[i + 1] / c[i] - 1 for i in range(len(c) - 1)]


def strategia(r, cel, start=21):
    w, out = 1.0, []
    for i in range(len(r)):
        if i >= start and i % 5 == 0:
            v = st.pstdev([math.log(1 + x) for x in r[i - 20:i]]) * math.sqrt(252)
            nw = min(1.0, cel / (v or 1e-9)); out_cost = 0.001 * abs(nw - w); w = nw
        else:
            out_cost = 0.0
        out.append(w * r[i] - out_cost)
    return out


def ocena(r):
    if len(r) < 50:
        return 0.0, 0.0
    eq, sz, m = 1.0, 1.0, 0.0
    for x in r:
        eq *= 1 + x; sz = max(sz, eq); m = min(m, eq / sz - 1)
    cagr = eq ** (252 / len(r)) - 1
    return cagr / (st.pstdev(r) * math.sqrt(252) or 1e-9), m


dane = {x: zwroty(x) for x in IDX}
podzial = dt.date(2010, 1, 1)
CELE = [0.10, 0.12, 0.15, 0.18, 0.20, 0.25]
trening = {}
for cel in CELE:
    sc = []
    for x, (ks, r) in dane.items():
        n = sum(1 for k in ks[:-1] if k < podzial); sc.append(ocena(strategia(r[:n], cel))[0])
    trening[cel] = st.fmean(sc)
najlepszy = max(trening, key=trening.get)
test = {}
for x, (ks, r) in dane.items():
    n = sum(1 for k in ks[:-1] if k < podzial)
    rs = strategia(r, najlepszy)[n:]; rb = r[n:]
    a, b = ocena(rs), ocena(rb)
    test[x] = {"strategia_zysk_na_ryzyko": round(a[0], 3), "trzymanie": round(b[0], 3), "strategia_spadek": round(100 * a[1], 1), "trzymanie_spadek": round(100 * b[1], 1)}
lepszy = sum(v["strategia_zysk_na_ryzyko"] > v["trzymanie"] for v in test.values()); mniejszy = sum(v["strategia_spadek"] > v["trzymanie_spadek"] for v in test.values())
# bootstrap CI of the mean difference in return/risk on 2010-2026
rnd = random.Random(7); roz = []
for _ in range(1000):
    d = []
    for x, (ks, r) in dane.items():
        n = sum(1 for k in ks[:-1] if k < podzial); rb = r[n:]; idx = []
        while len(idx) < len(rb):
            p = rnd.randrange(len(rb) - 63); idx += range(p, p + 63)
        rr = [rb[i] for i in idx[:len(rb)]]
        d.append(ocena(strategia(rr, najlepszy))[0] - ocena(rr)[0])
    roz.append(st.fmean(d))
roz.sort()
W = {"trening_1990_2009": {str(k): round(v, 3) for k, v in trening.items()}, "wybrany_cel": najlepszy, "test_2010_2026": test,
     "lepszy_zysk_na_ryzyko": lepszy, "mniejszy_spadek": mniejszy,
     "roznica_zysk_na_ryzyko_przedzial_95": [round(roz[25], 3), round(roz[500], 3), round(roz[975], 3)],
     "zaliczony": lepszy >= 6 and mniejszy >= 7}
json.dump(W, open(os.path.join(HERE, "wynik.json"), "w"), indent=1); print(json.dumps(W))
