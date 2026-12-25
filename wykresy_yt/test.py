"""Test chart rules taught in the YouTube videos (rule: wykresy_yt/REGULA.md). python3 wykresy_yt/test.py"""
import concurrent.futures as cf, datetime as dt, gzip, json, os, random, statistics as st, time, urllib.request
HERE = os.path.dirname(os.path.abspath(__file__)); CACHE = os.path.join(HERE, "ohlcv.json.gz")
US = "SPY QQQ IWM AAPL MSFT AMZN GOOGL META NVDA JPM JNJ XOM PG KO PEP WMT HD BAC CVX PFE MRK INTC CSCO ORCL DIS MCD NKE IBM CAT BA GE T VZ".split()
PL = [x + ".WA" for x in "PKN PKO PZU KGH PEO LPP DNP CDR ALE SPL MBK OPL KTY BDX CPS".split()]
COST = 0.002


def pobierz(t):
    u = "https://query1.finance.yahoo.com/v8/finance/chart/%s?period1=1104537600&period2=1767225600&interval=1d" % t
    for _ in range(3):
        try:
            r = json.loads(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=30).read())["chart"]["result"][0]
            q = r["indicators"]["quote"][0]
            return [[dt.datetime.utcfromtimestamp(ts).strftime("%Y-%m-%d"), o, h, l, c, v] for ts, o, h, l, c, v in
                    zip(r["timestamp"], q["open"], q["high"], q["low"], q["close"], q["volume"]) if None not in (o, h, l, c, v) and c > 0]
        except Exception:
            time.sleep(2)
    return []


def pivots(x, k, hi):
    return [i for i in range(k, len(x) - k) if x[i] == (max if hi else min)(x[i - k:i + k + 1])]


def sygnaly(rows):
    d = [r[0] for r in rows]; o, h, l, c, v = ([r[i] for r in rows] for i in range(1, 6))
    out = {k: [] for k in range(1, 7)}
    ph, pl_ = pivots(h, 10, True), pivots(l, 10, False)
    for i in range(130, len(rows)):
        body = abs(c[i] - o[i]); rng = h[i] - l[i]
        drop5 = c[i] / c[i - 5] - 1
        if rng > 0 and drop5 <= -0.03 and min(o[i], c[i]) - l[i] >= 2 * max(body, 1e-9) and h[i] - max(o[i], c[i]) <= body:
            out[1].append((i, 5))
        if drop5 <= -0.03 and c[i - 1] < o[i - 1] and c[i] > o[i] and c[i] >= o[i - 1] and o[i] <= c[i - 1]:
            out[2].append((i, 5))
        if c[i] > max(c[i - 50:i]) and v[i] >= 2 * st.fmean(v[i - 50:i]):
            out[4].append((i, 10))
        lev = min(l[i - 120:i - 20])
        if l[i] <= lev * 1.015 and c[i] > lev:
            tou, last = 0, -99
            for j in range(i - 120, i - 4):
                if l[j] <= lev * 1.015 and j - last >= 5:
                    tou += 1; last = j
            if tou >= 2:
                out[5].append((i, 10))
        hs = [p for p in ph if p <= i - 10][-2:]; ls = [p for p in pl_ if p <= i - 10][-2:]
        if len(hs) == 2 and len(ls) == 2 and h[hs[1]] > h[hs[0]] and l[ls[1]] > l[ls[0]] and (not out[6] or i - out[6][-1][0] >= 20):
            out[6].append((i, 20))
    # weekly doji
    tyg = {}
    for i, x in enumerate(d):
        tyg.setdefault(dt.date.fromisoformat(x).isocalendar()[:2], []).append(i)
    ws = [v_ for _, v_ in sorted(tyg.items())]
    for w in range(5, len(ws)):
        a, b = ws[w][0], ws[w][-1]
        wo, wc, wh, wl = o[a], c[b], max(h[a:b + 1]), min(l[a:b + 1])
        if wh > wl and abs(wc - wo) <= 0.1 * (wh - wl) and wc / c[ws[w - 4][-1]] - 1 <= -0.05 and b >= 130:
            out[3].append((b, 20))
    return out


def main():
    if os.path.exists(CACHE):
        D = json.load(gzip.open(CACHE, "rt"))
    else:
        with cf.ThreadPoolExecutor(6) as ex:
            D = dict(zip(US + PL, ex.map(pobierz, US + PL)))
        json.dump(D, gzip.open(CACHE, "wt"))
    zdarz = {k: [] for k in range(1, 7)}
    for t, rows in D.items():
        if len(rows) < 500:
            continue
        c = [r[4] for r in rows]
        base = {n: st.fmean(c[i + n] / c[i] - 1 for i in range(len(c) - n)) for n in (5, 10, 20)}
        for k, sig in sygnaly(rows).items():
            for i, n in sig:
                if i + n < len(c):
                    zdarz[k].append((rows[i][0], c[i + n] / c[i] - 1 - base[n] - COST))
    nazwy = {1: "młotek po spadku", 2: "objęcie wzrostowe po spadku", 3: "doji tygodniowe po spadku", 4: "wybicie z wolumenem",
             5: "odbicie od wsparcia (3. dotknięcie)", 6: "trend: rosnące szczyty i dołki"}
    wyn = {}
    for k, ev in zdarz.items():
        mies = {}
        for d_, x in ev:
            mies.setdefault(d_[:7], []).append(x)
        ks = list(mies); rnd = random.Random(k); bs = []
        for _ in range(4000):
            s = [x for m in (rnd.choice(ks) for _ in ks) for x in mies[m]]; bs.append(st.fmean(s))
        bs.sort(); lo = bs[int(0.05 / 6 * len(bs))]
        a = [x for d_, x in ev if d_ < "2015"]; b = [x for d_, x in ev if d_ >= "2015"]
        sr = st.fmean(x for _, x in ev)
        wyn[nazwy[k]] = {"sygnalow": len(ev), "srednio_pkt": round(100 * sr, 2), "dolna": round(100 * lo, 2), "trafien_proc": round(100 * sum(x > 0 for _, x in ev) / len(ev)),
                         "2005_2014": round(100 * st.fmean(a), 2) if a else None, "2015_2025": round(100 * st.fmean(b), 2) if b else None,
                         "zaliczona": sr > 0 and lo > 0 and bool(a) and bool(b) and st.fmean(a) > 0 and st.fmean(b) > 0}
        print(nazwy[k], wyn[nazwy[k]])
    json.dump(wyn, open(os.path.join(HERE, "wynik.json"), "w"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
