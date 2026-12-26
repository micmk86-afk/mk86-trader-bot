"""P7: buying more in drawdowns with a 500/month plan (rule: pol50/REGULA.md, dopisek 4)."""
import importlib.util, json, os, statistics as st
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
s = importlib.util.spec_from_file_location("t", os.path.join(HERE, "test.py")); t = importlib.util.module_from_spec(s); s.loader.exec_module(t)


def miesieczne(sym):
    if sym == "WIG":
        w = json.load(open(os.path.join(ROOT, "gpw", "wig_miesieczny.json")))["miesiace"]
        return [w[k] for k in sorted(w)]
    d = t.yahoo(sym); last = {}
    for k in sorted(d):
        last[(k.year, k.month)] = d[k]
    return [last[k] for k in sorted(last)]


def plan(c, wariant, W=500.0):
    jedn = rez = 0.0; szczyt = c[0]
    for p in c:
        szczyt = max(szczyt, p); dd = 1 - p / szczyt
        if wariant == "A":
            jedn += W / p
        elif wariant == "B":
            jedn += 0.8 * W / p; rez += 0.2 * W
            if dd >= 0.2 and rez > 0:
                jedn += rez / p; rez = 0
        else:
            jedn += 0.5 * W / p; rez += 0.5 * W
            ile = 3 if dd >= 0.4 else 2 if dd >= 0.3 else 1 if dd >= 0.2 else 0
            x = min(rez, ile * W); jedn += x / p; rez -= x
    return jedn * c[-1] + rez


W = {}
for sym in ("^GSPC", "WIG", "^N225"):
    c = miesieczne(sym); okna = [c[i:i + 120] for i in range(0, len(c) - 120)]
    med = {v: st.median(plan(o, v) for o in okna) for v in "ABC"}
    lep = {v: round(100 * sum(plan(o, v) > plan(o, "A") for o in okna) / len(okna), 1) for v in "BC"}
    W[sym] = {"okien": len(okna), "mediana_konca_zl": {k: round(v) for k, v in med.items()}, "proc_okien_lepszych_od_A": lep}
    print(sym, W[sym])
W["zaliczony"] = bool(all(max(W[s]["mediana_konca_zl"]["B"], W[s]["mediana_konca_zl"]["C"]) > W[s]["mediana_konca_zl"]["A"] for s in ("^GSPC", "WIG", "^N225")))
print("zaliczony:", W["zaliczony"]); json.dump(W, open(os.path.join(HERE, "wynik7.json"), "w"), indent=1)
