"""Owner's idea: short while the market falls, flip long on the rebound (rule: odwrot/REGULA.md)."""
import importlib.util, json, os
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
s = importlib.util.spec_from_file_location("k", os.path.join(ROOT, "krach", "test.py")); k = importlib.util.module_from_spec(s); s.loader.exec_module(k)


def sma(c, n, i):
    return sum(c[i - n + 1:i + 1]) / n


def graj(c, sygnal, start, rok, fin=0.03, koszt=0.002):
    """sygnal(i) -> +1/-1 decided at close i, applied to the move i -> i+1."""
    eq, bh, poz, zm, krotkie = [1.0], [1.0], None, 0, 1.0
    for i in range(start, len(c) - 1):
        s = sygnal(i)
        if s is None:
            s = poz or 1
        e = eq[-1]
        if poz is not None and s != poz:
            e *= 1 - koszt; zm += 1
        poz = s
        r = c[i + 1] / c[i] - 1
        if s == 1:
            e *= 1 + r
        else:
            g = 1 - r - fin / rok; e *= g; krotkie *= g
        eq.append(e); bh.append(bh[-1] * (1 + r))
    return eq, bh, zm, krotkie


def stat(eq, rok):
    lat = (len(eq) - 1) / rok; sz, m = eq[0], 0
    for x in eq:
        sz = max(sz, x); m = min(m, x / sz - 1)
    return round(100 * ((eq[-1] / eq[0]) ** (1 / lat) - 1), 2), round(100 * m, 1)


def ocena(c, sygnal, start, rok):
    eq, bh, zm, kr = graj(c, sygnal, start, rok)
    pol = len(eq) // 2
    w = {"pomysl_rocznie": stat(eq, rok)[0], "trzymanie_rocznie": stat(bh, rok)[0], "pomysl_spadek": stat(eq, rok)[1], "trzymanie_spadek": stat(bh, rok)[1],
         "zmian_kierunku": zm, "okresy_na_spadek_razem_proc": round(100 * (kr - 1), 1),
         "1_polowa": [stat(eq[:pol + 1], rok)[0], stat(bh[:pol + 1], rok)[0]], "2_polowa": [stat(eq[pol:], rok)[0], stat(bh[pol:], rok)[0]]}
    w["zaliczony"] = w["1_polowa"][0] > w["1_polowa"][1] and w["2_polowa"][0] > w["2_polowa"][1] and w["pomysl_spadek"] > w["trzymanie_spadek"]
    return w


spy = k.yahoo("SPY"); c = [spy[x] for x in sorted(spy)]
btc = k.yahoo("BTC-USD"); b = [btc[x] for x in sorted(btc)]
wig = json.load(open(os.path.join(ROOT, "gpw", "wig_miesieczny.json")))["miesiace"]; w_ = [wig[x] for x in sorted(wig)]
def donch(i):
    if c[i] >= max(c[i - 50:i]): return 1
    if c[i] <= min(c[i - 50:i]): return -1
    return None
W = {"V1_SPY_SMA200": ocena(c, lambda i: 1 if c[i] > sma(c, 200, i) else -1, 200, 252),
     "V2_SPY_SMA50_200": ocena(c, lambda i: 1 if sma(c, 50, i) > sma(c, 200, i) else -1, 200, 252),
     "V3_SPY_wybicie50": ocena(c, donch, 200, 252),
     "V4_WIG_SMA10m": ocena(w_, lambda i: 1 if w_[i] > sma(w_, 10, i) else -1, 10, 12),
     "V5_BTC_SMA200": ocena(b, lambda i: 1 if b[i] > sma(b, 200, i) else -1, 200, 365)}
json.dump(W, open(os.path.join(HERE, "wynik.json"), "w"), indent=1)
for n, v in W.items():
    print(n, json.dumps(v))

# Post-hoc: is it only the costs? Same V1/V2 with zero costs and zero financing.
for n, f in (("V1_bez_kosztow", lambda i: 1 if c[i] > sma(c, 200, i) else -1), ("V2_bez_kosztow", lambda i: 1 if sma(c, 50, i) > sma(c, 200, i) else -1)):
    eq, bh, zm, kr = graj(c, f, 200, 252, fin=0, koszt=0)
    W[n] = {"rocznie": stat(eq, 252)[0], "trzymanie": stat(bh, 252)[0], "okresy_na_spadek_proc": round(100 * (kr - 1), 1)}
    print(n, W[n])
json.dump(W, open(os.path.join(HERE, "wynik.json"), "w"), indent=1)
