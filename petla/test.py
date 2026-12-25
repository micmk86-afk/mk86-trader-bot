"""Setup-search loop with an out-of-sample check (rule: petla/REGULA.md)."""
import gzip, json, os, statistics as st
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
COST = 0.001


def sma(c, n):
    out = [None] * len(c); s = 0.0
    for i, x in enumerate(c):
        s += x
        if i >= n:
            s -= c[i - n]
        if i >= n - 1:
            out[i] = s / n
    return out


def rsi(c, n=14):
    out = [None] * len(c); g = l = 0.0
    for i in range(1, len(c)):
        d = c[i] - c[i - 1]; up, dn = max(d, 0), max(-d, 0)
        if i <= n:
            g += up / n; l += dn / n
        else:
            g = (g * (n - 1) + up) / n; l = (l * (n - 1) + dn) / n
        if i >= n:
            out[i] = 100 - 100 / (1 + g / l) if l > 0 else 100
    return out


def reguly():
    R = []
    for n in (10, 20, 50, 100, 150, 200, 250):
        R.append(("cena>SMA%d" % n, "stan", ("sma", n)))
    for f in (5, 10, 20):
        for s in (50, 100, 200):
            R.append(("SMA%d>SMA%d" % (f, s), "stan", ("cross", f, s)))
    for x in (20, 25, 30, 35, 40):
        for h in (3, 5, 10, 20):
            R.append(("RSI<%d,%dd" % (x, h), "zdarz", ("rsi", x, h)))
    for n in (20, 50, 100, 250):
        for h in (5, 10, 20, 60):
            R.append(("wybicie%d,%dd" % (n, h), "zdarz", ("brk", n, h)))
    for k in (3, 5, 10):
        for d in (3, 5, 8, 10):
            for h in (5, 10, 20):
                R.append(("spadek%d%%/%dd,%dd" % (d, k, h), "zdarz", ("dip", k, d, h)))
    for n in (63, 126, 252):
        R.append(("momentum%d" % n, "stan", ("mom", n)))
    return R


def pozycje(c, r, cache):
    kind, p = r[1], r[2]; n = len(c); pos = [0] * n
    def S(k):
        if ("s", k) not in cache:
            cache[("s", k)] = sma(c, k)
        return cache[("s", k)]
    if "rsi" not in cache:
        cache["rsi"] = rsi(c)
    if kind == "stan":
        for i in range(260, n - 1):
            if p[0] == "sma":
                pos[i + 1] = int(c[i] > S(p[1])[i])
            elif p[0] == "cross":
                pos[i + 1] = int(S(p[1])[i] > S(p[2])[i])
            else:
                pos[i + 1] = int(c[i] > c[i - p[1]])
        return pos
    rs = cache["rsi"]; left = 0
    for i in range(260, n - 1):
        if p[0] == "rsi":
            trig = rs[i] is not None and rs[i] < p[1]; h = p[2]
        elif p[0] == "brk":
            trig = c[i] > max(c[i - p[1]:i]); h = p[2]
        else:
            trig = c[i] / c[i - p[1]] - 1 <= -p[2] / 100; h = p[3]
        if trig and left == 0:
            left = h
        if left > 0:
            pos[i + 1] = 1; left -= 1
    return pos


def ocen(d, c, pos, od, do):
    idx = [i for i in range(1, len(c)) if od <= d[i] <= do]
    if len(idx) < 500:
        return None
    v = h = 1.0; trades = []; cur = None
    for i in idx:
        r = c[i] / c[i - 1] - 1; h *= 1 + r
        if pos[i]:
            v *= 1 + r
            if cur is None:
                cur = 1.0; v *= 1 - COST
            cur *= 1 + r
        if pos[i] != pos[i - 1] and not pos[i] and cur is not None:
            v *= 1 - COST; trades.append(cur - 1); cur = None
    lat = len(idx) / 252
    cagr = v ** (1 / lat) - 1; hold = h ** (1 / lat) - 1
    return {"przewaga": cagr - hold, "trafnosc": sum(t > 0 for t in trades) / len(trades) if trades else 0, "transakcji": len(trades)}


def main():
    D = json.load(gzip.open(os.path.join(ROOT, "wykresy_yt", "ohlcv.json.gz"), "rt"))
    R = reguly(); wszystkie = []
    for t, rows in D.items():
        if len(rows) < 3000:
            continue
        d = [r[0] for r in rows]; c = [r[4] for r in rows]; cache = {}
        for r in R:
            pos = pozycje(c, r, cache)
            a = ocen(d, c, pos, "2005-01-01", "2014-12-31"); b = ocen(d, c, pos, "2015-01-01", "2025-12-31")
            if a and b:
                wszystkie.append({"setup": "%s %s" % (t, r[0]), "in": a, "out": b})
    przeszly = [s for s in wszystkie if s["in"]["transakcji"] >= 20 and s["in"]["trafnosc"] >= 0.6 and s["in"]["przewaga"] > 0]
    top = sorted(przeszly, key=lambda s: -s["in"]["przewaga"])[:12]
    oos = [s["out"]["przewaga"] for s in top]
    ok = bool(top) and st.fmean(oos) > 0 and sum(x > 0 for x in oos) >= 7
    pod = {"setupow": len(wszystkie), "przeszlo_2005_2014": len(przeszly), "proc_przeszlo": round(100 * len(przeszly) / len(wszystkie), 1),
           "top12_przewaga_2005_2014_pkt": round(100 * st.fmean(s["in"]["przewaga"] for s in top), 1),
           "top12_trafnosc_2005_2014": round(100 * st.fmean(s["in"]["trafnosc"] for s in top)),
           "top12_przewaga_2015_2025_pkt": round(100 * st.fmean(oos), 1), "top12_dodatnich_2015_2025": sum(x > 0 for x in oos),
           "top12_trafnosc_2015_2025": round(100 * st.fmean(s["out"]["trafnosc"] for s in top)),
           "wszyscy_przeszli_2015_2025_pkt": round(100 * st.fmean(s["out"]["przewaga"] for s in przeszly), 1) if przeszly else None,
           "wszyscy_przeszli_dodatnich_proc": round(100 * sum(s["out"]["przewaga"] > 0 for s in przeszly) / len(przeszly)) if przeszly else None,
           "wszystkie_setupy_dodatnich_2015_2025_proc": round(100 * sum(s["out"]["przewaga"] > 0 for s in wszystkie) / len(wszystkie)),
           "zaliczona": ok}
    json.dump({"podsumowanie": pod, "top12": [{"setup": s["setup"], "przewaga_2005_2014": round(100 * s["in"]["przewaga"], 1),
               "trafnosc_2005_2014": round(100 * s["in"]["trafnosc"]), "przewaga_2015_2025": round(100 * s["out"]["przewaga"], 1),
               "trafnosc_2015_2025": round(100 * s["out"]["trafnosc"])} for s in top]}, open(os.path.join(HERE, "wynik.json"), "w"), ensure_ascii=False, indent=1)
    print(pod)
    for s in top:
        print("  %-32s 2005–14: %+5.1f pkt, trafność %d%% | 2015–25: %+5.1f pkt, trafność %d%%" % (s["setup"], 100 * s["in"]["przewaga"], 100 * s["in"]["trafnosc"], 100 * s["out"]["przewaga"], 100 * s["out"]["trafnosc"]))


if __name__ == "__main__":
    main()
