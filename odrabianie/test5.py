"""R5: 25/75 quarterly-rebalanced scheme outside the USA (rule: odrabianie/REGULA.md, R5)."""
import importlib.util, json, os
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
s = importlib.util.spec_from_file_location("t", os.path.join(ROOT, "pol50", "test.py")); t = importlib.util.module_from_spec(s); s.loader.exec_module(t)
nbp = json.load(open(os.path.join(ROOT, "dane", "stopy_nbp.json")))["ref"]


def mies(sym):
    if sym == "WIG":
        w = json.load(open(os.path.join(ROOT, "gpw", "wig_miesieczny.json")))["miesiace"]
        return [(k, w[k]) for k in sorted(w)]
    d = t.yahoo(sym); last = {}
    for k in sorted(d):
        if k.year >= 1990:
            last["%d-%02d" % (k.year, k.month)] = d[k]
    return sorted(last.items())


def stopa(rynek, mies_):
    if rynek == "^N225":
        return 0.01
    if rynek == "^GDAXI":
        return 0.03
    kk = [k for k in nbp if k[:7] <= mies_]
    return (nbp[max(kk)] / 100 + 0.01) if kk else 0.15


def nav(seria, rynek, wa):
    v, a, b, out = 1.0, wa, 1 - wa, [1.0]
    for i in range(1, len(seria)):
        r = seria[i][1] / seria[i - 1][1] - 1; a *= 1 + r; b *= 1 + stopa(rynek, seria[i][0]) / 12
        v = a + b
        if wa < 1 and i % 3 == 0:
            a, b = wa * v * (1 - 0.001 * abs(a / v - wa)), (1 - wa) * v
            v = a + b
        out.append(v)
    return out


def dd_odrob(eq):
    pk = eq[0]; mdd = 0; start = 0; najdl = 0
    for i, x in enumerate(eq):
        if x >= pk:
            najdl = max(najdl, i - start); pk = x; start = i
        mdd = max(mdd, 1 - x / pk)
    najdl = max(najdl, len(eq) - 1 - start)  # unrecovered at the end counts
    return mdd, najdl


W = {}
for r in ("^N225", "^GDAXI", "WIG"):
    se = mies(r); m25, o25 = dd_odrob(nav(se, r, 0.25)); m100, o100 = dd_odrob(nav(se, r, 1.0))
    W[r] = {"od": se[0][0], "spadek_25_75_proc": round(100 * m25, 1), "spadek_100_proc": round(100 * m100, 1),
            "najdluzsze_odrabianie_mies_25_75": o25, "najdluzsze_odrabianie_mies_100": o100, "ok": bool(m25 <= m100 / 2 and o25 < o100)}
    print(r, W[r])
W["zaliczony"] = bool(all(W[r]["ok"] for r in ("^N225", "^GDAXI", "WIG")))
print("zaliczony:", W["zaliczony"]); json.dump(W, open(os.path.join(HERE, "wynik5.json"), "w"), indent=1)
# post-hoc: what the smaller drawdown costs in annual return
for r in ("^N225", "^GDAXI", "WIG"):
    se = mies(r)
    for wa in (0.25, 1.0):
        e = nav(se, r, wa); y = (len(e) - 1) / 12
        W[r]["zysk_roczny_proc_%d" % int(wa * 100)] = round(100 * (e[-1] ** (1 / y) - 1), 1)
    print(r, W[r]["zysk_roczny_proc_25"], W[r]["zysk_roczny_proc_100"])
json.dump(W, open(os.path.join(HERE, "wynik5.json"), "w"), indent=1)
