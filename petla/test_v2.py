"""Loop v2: robust rule-level selection, long and short rules (rule: petla/REGULA_V2.md)."""
import gzip, importlib.util, json, os, statistics as st
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
s = importlib.util.spec_from_file_location("p1", os.path.join(HERE, "test.py")); P = importlib.util.module_from_spec(s); s.loader.exec_module(P)
COST, FIN = 0.001, 0.03 / 252


def reguly_short():
    R = []
    for n in (10, 20, 50, 100, 150, 200, 250):
        R.append(("S: cena<SMA%d" % n, "stan", ("sma", n)))
    for f in (5, 10, 20):
        for s_ in (50, 100, 200):
            R.append(("S: SMA%d<SMA%d" % (f, s_), "stan", ("cross", f, s_)))
    for x in (60, 65, 70, 75, 80):
        for h in (3, 5, 10, 20):
            R.append(("S: RSI>%d,%dd" % (x, h), "zdarz", ("rsi", x, h)))
    for n in (20, 50, 100, 250):
        for h in (5, 10, 20, 60):
            R.append(("S: wybicie w dół %d,%dd" % (n, h), "zdarz", ("brk", n, h)))
    for k in (3, 5, 10):
        for d in (3, 5, 8, 10):
            for h in (5, 10, 20):
                R.append(("S: wzrost%d%%/%dd,%dd" % (d, k, h), "zdarz", ("dip", k, d, h)))
    for n in (63, 126, 252):
        R.append(("S: momentum%d<0" % n, "stan", ("mom", n)))
    return R


def poz_short(c, r, cache):
    kind, p = r[1], r[2]; n = len(c); pos = [0] * n
    def S(k):
        if ("s", k) not in cache:
            cache[("s", k)] = P.sma(c, k)
        return cache[("s", k)]
    if "rsi" not in cache:
        cache["rsi"] = P.rsi(c)
    rs = cache["rsi"]; left = 0
    for i in range(260, n - 1):
        if kind == "stan":
            if p[0] == "sma":
                v = c[i] < S(p[1])[i]
            elif p[0] == "cross":
                v = S(p[1])[i] < S(p[2])[i]
            else:
                v = c[i] < c[i - p[1]]
            pos[i + 1] = -1 if v else 0
            continue
        if p[0] == "rsi":
            trig = rs[i] is not None and rs[i] > p[1]; h = p[2]
        elif p[0] == "brk":
            trig = c[i] < min(c[i - p[1]:i]); h = p[2]
        else:
            trig = c[i] / c[i - p[1]] - 1 >= p[2] / 100; h = p[3]
        if trig and left == 0:
            left = h
        if left > 0:
            pos[i + 1] = -1; left -= 1
    return pos


def ocen(d, c, pos, od, do):
    idx = [i for i in range(1, len(c)) if od <= d[i] <= do]
    if len(idx) < 400:
        return None
    v = h = 1.0; trades = []; cur = None
    for i in idx:
        r = c[i] / c[i - 1] - 1; h *= 1 + r; p = pos[i]
        if p:
            x = p * r - (FIN if p < 0 else 0)
            v *= 1 + x
            if cur is None:
                cur = 1.0; v *= 1 - COST
            cur *= 1 + x
        if pos[i] != pos[i - 1] and not p and cur is not None:
            v *= 1 - COST; trades.append(cur - 1); cur = None
    lat = len(idx) / 252
    return {"przewaga": max(v, 1e-9) ** (1 / lat) - h ** (1 / lat), "traf": trades}


def main():
    D = json.load(gzip.open(os.path.join(ROOT, "wykresy_yt", "ohlcv.json.gz"), "rt"))
    R = [(r, "L") for r in P.reguly()] + [(r, "S") for r in reguly_short()]
    okresy = {"a": ("2005-01-01", "2009-12-31"), "b": ("2010-01-01", "2014-12-31"), "in": ("2005-01-01", "2014-12-31"), "out": ("2015-01-01", "2025-12-31")}
    wyn = {r[0][0]: {k: [] for k in okresy} | {"traf_in": [], "traf_out": []} for r in R}
    for t, rows in D.items():
        if len(rows) < 3000:
            continue
        d = [x[0] for x in rows]; c = [x[4] for x in rows]; cache = {}
        for r, strona in R:
            pos = P.pozycje(c, r, cache) if strona == "L" else poz_short(c, r, cache)
            oc = {k: ocen(d, c, pos, *v) for k, v in okresy.items()}
            if all(oc.values()):
                for k in okresy:
                    wyn[r[0]][k].append(oc[k]["przewaga"])
                wyn[r[0]]["traf_in"] += oc["in"]["traf"]; wyn[r[0]]["traf_out"] += oc["out"]["traf"]
    kand = []
    for nm, w in wyn.items():
        if len(w["in"]) < 20:
            continue
        med = {k: st.median(w[k]) for k in okresy}
        pos_in = sum(x > 0 for x in w["in"]) / len(w["in"])
        kand.append((nm, med, pos_in, w))
    przeszly = [k for k in kand if k[1]["a"] > 0 and k[1]["b"] > 0 and k[2] >= 0.6]
    top = sorted(przeszly, key=lambda k: -k[1]["in"])[:12]
    oos = [k[1]["out"] for k in top]
    hr = lambda xs: round(100 * sum(x > 0 for x in xs) / len(xs)) if xs else None
    pod = {"regul": len(kand), "przeszlo": len(przeszly), "w_tym_na_spadek": sum(k[0].startswith("S:") for k in przeszly),
           "top12_mediana_2005_2014_pkt": round(100 * st.fmean(k[1]["in"] for k in top), 2) if top else None,
           "top12_mediana_2015_2025_pkt": round(100 * st.fmean(oos), 2) if top else None, "top12_dodatnich": sum(x > 0 for x in oos),
           "zaliczona": bool(top) and st.fmean(oos) > 0 and sum(x > 0 for x in oos) >= 7}
    najl_short = sorted([k for k in kand if k[0].startswith("S:")], key=lambda k: -k[1]["in"])[:5]
    json.dump({"podsumowanie": pod, "top12": [{"regula": k[0], "mediana_2005_2014": round(100 * k[1]["in"], 2), "mediana_2015_2025": round(100 * k[1]["out"], 2),
               "instrumentow_lepszych_2005_2014_proc": round(100 * k[2]), "trafnosc_in": hr(k[3]["traf_in"]), "trafnosc_out": hr(k[3]["traf_out"])} for k in top],
               "najlepsze_na_spadek": [{"regula": k[0], "mediana_2005_2014": round(100 * k[1]["in"], 2), "mediana_2015_2025": round(100 * k[1]["out"], 2),
               "trafnosc_out": hr(k[3]["traf_out"])} for k in najl_short]}, open(os.path.join(HERE, "wynik_v2.json"), "w"), ensure_ascii=False, indent=1)
    print(pod)
    for k in top:
        print("  %-26s 2005–14 %+5.2f (lepsza na %d%% instr., traf. %s%%) | 2015–25 %+5.2f (traf. %s%%)" % (k[0], 100 * k[1]["in"], 100 * k[2], hr(k[3]["traf_in"]), 100 * k[1]["out"], hr(k[3]["traf_out"])))
    print("Najlepsze na spadek (2005–14 → 2015–25):", [(k[0], round(100 * k[1]["in"], 1), round(100 * k[1]["out"], 1), hr(k[3]["traf_out"])) for k in najl_short])


if __name__ == "__main__":
    main()
