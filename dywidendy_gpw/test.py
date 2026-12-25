"""High-dividend GPW portfolio (rule: dywidendy_gpw/REGULA.md)."""
import concurrent.futures as cf, datetime as dt, gzip, json, os, random, statistics as st, time, urllib.request
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
CACHE = os.path.join(HERE, "dane.json.gz")


def pobierz(t):
    u = "https://query1.finance.yahoo.com/v8/finance/chart/%s?period1=1104537600&period2=1798156800&interval=1d&events=div" % t
    for _ in range(3):
        try:
            r = json.loads(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=30).read())["chart"]["result"][0]
            q = r["indicators"]["quote"][0]["close"]
            cl = {dt.datetime.utcfromtimestamp(ts).strftime("%Y-%m-%d"): c for ts, c in zip(r.get("timestamp", []), q) if c}
            dv = {dt.datetime.utcfromtimestamp(int(k)).strftime("%Y-%m-%d"): v["amount"] for k, v in (r.get("events", {}).get("dividends") or {}).items()}
            return {"c": cl, "d": dv}
        except Exception:
            time.sleep(2)
    return {"c": {}, "d": {}}


def tr(x, a, b):
    """Total return from date a to b with dividends reinvested on ex-date (close-based)."""
    ks = [k for k in sorted(x["c"]) if a <= k <= b]
    if len(ks) < 150:
        return None
    v = 1.0
    for k0, k1 in zip(ks, ks[1:]):
        p0, p1 = x["c"][k0], x["c"][k1]
        r = (p1 + x["d"].get(k1, 0)) / p0 - 1
        if abs(r) > 0.7:   # data glitch
            return None
        v *= 1 + r
    return v - 1


def main():
    tick = sorted({v["ticker"] for v in json.load(open(os.path.join(ROOT, "gpw", "spolki.json")))["spolki"].values()})
    if os.path.exists(CACHE):
        D = json.load(gzip.open(CACHE, "rt"))
    else:
        with cf.ThreadPoolExecutor(8) as ex:
            D = dict(zip(tick, ex.map(pobierz, tick)))
        json.dump(D, gzip.open(CACHE, "wt"))
    lata = {}
    for y in range(2006, 2026):
        a, b = "%d-06-30" % y, "%d-06-30" % (y + 1)
        cand = []
        for t, x in D.items():
            ks = [k for k in sorted(x["c"]) if k <= a]
            if not ks or ks[-1] < "%d-06-20" % y:
                continue
            p = x["c"][ks[-1]]
            dy = sum(v for k, v in x["d"].items() if "%d-06-30" % (y - 1) < k <= a) / p if p > 0 else 0
            r = tr(x, ks[-1], b)
            if r is not None and dy < 0.4:
                cand.append((dy, r))
        if len(cand) < 50:
            continue
        payers = sorted([c for c in cand if c[0] > 0], key=lambda c: -c[0])
        top = payers[:max(5, len(cand) // 5)]
        wszy = st.fmean(r for _, r in cand); wys = st.fmean(r for _, r in top) - 0.005
        lata[y] = {"spolek": len(cand), "top": len(top), "dywidendowe": round(100 * wys, 1), "wszystkie": round(100 * wszy, 1), "przewaga": wys - wszy}
    x = [v["przewaga"] for v in lata.values()]; rnd = random.Random(1)
    bs = sorted(st.fmean(rnd.choice(x) for _ in x) for _ in range(6000)); lo = bs[int(0.025 * len(bs))]
    a = [v["przewaga"] for y, v in lata.items() if y <= 2015]; b = [v["przewaga"] for y, v in lata.items() if y >= 2016]
    def skum(k):
        v = 1.0
        for y in lata:
            v *= 1 + lata[y][k] / 100
        return round(100 * (v ** (1 / len(lata)) - 1), 1)
    pod = {"lat": len(x), "przewaga_srednio_pkt": round(100 * st.fmean(x), 1), "dolna": round(100 * lo, 1), "lata_lepsze": "%d z %d" % (sum(v > 0 for v in x), len(x)),
           "2006_2015": round(100 * st.fmean(a), 1), "2016_2025": round(100 * st.fmean(b), 1),
           "dywidendowe_rocznie": skum("dywidendowe"), "wszystkie_rocznie": skum("wszystkie"),
           "najgorszy_rok_dyw": min(v["dywidendowe"] for v in lata.values()), "najgorszy_rok_wsz": min(v["wszystkie"] for v in lata.values()),
           "zaliczony": st.fmean(x) > 0 and lo > 0 and sum(v > 0 for v in x) / len(x) >= 0.6 and st.fmean(a) > 0 and st.fmean(b) > 0}
    for v in lata.values():
        v["przewaga"] = round(100 * v["przewaga"], 1)
    json.dump({"podsumowanie": pod, "lata": lata}, open(os.path.join(HERE, "wynik.json"), "w"), ensure_ascii=False, indent=1)
    print(pod); print({y: (v["dywidendowe"], v["wszystkie"]) for y, v in lata.items()})


if __name__ == "__main__":
    main()
