"""Tests F1-F6 from youtube/REGULA.md (ideas from 102 YouTube videos)."""
import datetime as dt, json, math, os, random, statistics as st, time, urllib.request
HERE = os.path.dirname(os.path.abspath(__file__)); CACHE = "/tmp/yt_cache"; os.makedirs(CACHE, exist_ok=True)
U30 = "SPY QQQ IWM DIA XLK XLF XLE XLV XLY XLP XLI XLU XLB GLD USO TLT IEF HYG EEM EFA AAPL MSFT NVDA AMZN JPM XOM JNJ BTC-USD ETH-USD ^GDAXI".split()
ALPHA = 0.05 / 6


def ohlc(sym):
    f = os.path.join(CACHE, sym.replace("^", "_") + ".json")
    if not os.path.exists(f):
        u = "https://query1.finance.yahoo.com/v8/finance/chart/%s?period1=725846400&period2=1798000000&interval=1d" % sym
        r = json.loads(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=30).read())["chart"]["result"][0]
        q = r["indicators"]["quote"][0]; a = r["indicators"]["adjclose"][0]["adjclose"]; rows = []
        for t, o, h, l, c, ac in zip(r["timestamp"], q["open"], q["high"], q["low"], q["close"], a):
            if None in (o, h, l, c, ac) or c <= 0:
                continue
            k = ac / c; rows.append([dt.datetime.utcfromtimestamp(t).date().isoformat(), o * k, h * k, l * k, ac])
        json.dump(rows, open(f, "w")); time.sleep(0.3)
    return [(dt.date.fromisoformat(d), o, h, l, c) for d, o, h, l, c in json.load(open(f))]


def koszt(sym, base=0.001):
    return 0.002 if sym.endswith("-USD") else base


def rsi(c, n):
    out = [None] * len(c); g = l = 0.0
    for i in range(1, len(c)):
        ch = c[i] - c[i - 1]; up, dn = max(ch, 0), max(-ch, 0)
        if i <= n:
            g += up / n; l += dn / n
        else:
            g = (g * (n - 1) + up) / n; l = (l * (n - 1) + dn) / n
        if i >= n:
            out[i] = 100 if l == 0 else 100 - 100 / (1 + g / l)
    return out


def symuluj(rows, wejscie, wyjscie, k, maks=None):
    """Signals on close i -> trade at open i+1. Returns trades [(i_in, i_out, ret)]."""
    tr, w = [], None
    for i in range(len(rows) - 1):
        if w is None:
            if wejscie(i):
                w = i + 1
        else:
            if wyjscie(i, w) or (maks and i + 1 - w >= maks):
                r = rows[i + 1][1] / rows[w][1] - 1 - 2 * k; tr.append((w, i + 1, r)); w = None
    return tr


def sharpe(tr, rows):
    """Daily Sharpe while in market (open-to-open daily returns of held days)."""
    d = []
    for a, b, r in tr:
        for j in range(a, b):
            d.append(rows[j + 1][1] / rows[j][1] - 1)
        if d:
            d[-1] -= 2 * koszt("x")  # cost approx per trade
    if len(d) < 20 or st.pstdev(d) == 0:
        return 0.0
    return st.fmean(d) / st.pstdev(d) * math.sqrt(252)


def zysk(tr):
    e = 1.0
    for _, _, r in tr:
        e *= 1 + r
    return e - 1


def blizniaki(tr, rows, lo, hi, k, n=200, seed=1):
    rnd = random.Random(seed); dl = [b - a for a, b, _ in tr]; wyn = []
    for _ in range(n):
        e = 1.0
        for L in dl:
            a = rnd.randrange(lo, max(lo + 1, hi - L)); e *= rows[a + L][1] / rows[a][1] - 2 * k
        wyn.append(e - 1)
    return st.median(wyn)


def okno(rows, od, do):
    lo = next(i for i, r in enumerate(rows) if r[0] >= od); hi = max(i for i, r in enumerate(rows) if r[0] <= do)
    return lo, hi


def binom_p(k, n):
    return sum(math.comb(n, j) for j in range(k, n + 1)) / 2 ** n


def f1_reguly(n, L):
    def bud(rows):
        c = [r[4] for r in rows]; R = rsi(c, n)
        return (lambda i: R[i] is not None and R[i] < L), (lambda i, w: R[i] is not None and R[i] > 50)
    return bud


def f2_reguly(N):
    def bud(rows):
        c = [r[4] for r in rows]
        return (lambda i: i > N and c[i] > max(c[i - N:i])), (lambda i, w: i > N // 2 and c[i] < min(c[i - N // 2:i]))
    return bud


def ocen(bud, D, od, do, maks=None):
    """Run on each market only inside [od, do]; returns per-market dict."""
    out = {}
    for s, rows in D.items():
        try:
            lo, hi = okno(rows, od, do)
        except (StopIteration, ValueError):
            continue
        if hi - lo < 250:
            continue
        sub = rows[lo:hi + 1]; we, wy = bud(sub); k = koszt(s)
        tr = symuluj(sub, we, wy, k, maks)
        if len(tr) < 5:
            out[s] = {"n": len(tr), "zysk": zysk(tr), "sharpe": 0.0, "bije": False, "tr": tr, "sub": sub}; continue
        med = blizniaki(tr, sub, 0, len(sub) - 1, k)
        out[s] = {"n": len(tr), "zysk": zysk(tr), "sharpe": sharpe(tr, sub), "bije": zysk(tr) > med, "tr": tr, "sub": sub}
    return out


def podsum(o):
    m = [v for v in o.values()]; b = sum(v["bije"] for v in m)
    return {"rynkow": len(m), "bije_blizniaka": b, "p": binom_p(b, len(m)), "mediana_sharpe": st.median(v["sharpe"] for v in m),
            "mediana_zysk_proc": 100 * st.median(v["zysk"] for v in m)}


def wylacznik(tr, sub, dni=504):
    """F5: take a trade only if the paper result of trades closed in the last 2 years (by index) is positive."""
    out = []
    for t in tr:
        hist = [x[2] for x in tr if x[1] <= t[0] and x[1] > t[0] - dni]
        if not hist or sum(hist) > 0:
            out.append(t)
    return out


def przerwa(tr, sub, sesje=3):
    out, seria, blok = [], 0, -1
    for t in tr:
        if t[0] <= blok:
            continue
        out.append(t); seria = seria + 1 if t[2] < 0 else 0
        if seria >= 3:
            blok = t[1] + sesje; seria = 0
    return out


def filtr_test(o, f):
    lep = n = 0
    for s, v in o.items():
        if v["n"] < 5:
            continue
        n += 1; lep += sharpe(f(v["tr"], v["sub"]), v["sub"]) > v["sharpe"]
    return {"poprawia": lep, "z": n, "p": binom_p(lep, n) if n else 1}


if __name__ == "__main__":
    D = {}
    for s in U30:
        try:
            D[s] = ohlc(s)
        except Exception as e:
            print("brak", s, type(e).__name__)
    W = {}
    IS = (dt.date(2010, 1, 1), dt.date(2017, 12, 31)); OOS = (dt.date(2018, 1, 1), dt.date(2026, 12, 31))
    for nazwa, siatka, maks in (("F1", [(n, L) for n in (2, 5, 14) for L in (10, 20, 30)], 10), ("F2", [(N,) for N in (20, 55, 100)], None)):
        best = None
        for p in siatka:
            bud = f1_reguly(*p) if nazwa == "F1" else f2_reguly(*p)
            sc = st.median(v["sharpe"] for v in ocen(bud, D, *IS, maks=maks).values())
            print(nazwa, p, "IS mediana Sharpe", round(sc, 2))
            if best is None or sc > best[0]:
                best = (sc, p)
        bud = f1_reguly(*best[1]) if nazwa == "F1" else f2_reguly(*best[1])
        o = ocen(bud, D, *OOS, maks=maks); ps = podsum(o)
        ps.update({"ustawienie": best[1], "zaliczony": bool(ps["bije_blizniaka"] >= 20 and ps["p"] < ALPHA and ps["mediana_sharpe"] > 0.5),
                   "rynki": {s: {"n": v["n"], "zysk_proc": round(100 * v["zysk"], 1), "sharpe": round(v["sharpe"], 2), "bije": v["bije"]} for s, v in o.items()},
                   "F5_wylacznik": filtr_test(o, wylacznik), "F6_przerwa": filtr_test(o, przerwa)})
        W[nazwa] = ps; print(nazwa, json.dumps({k: v for k, v in ps.items() if k != "rynki"}, default=str))
    # F3 Grok thirds
    f3 = {}
    for s in ("QQQ", "SPY"):
        rows = D[s]; c = [r[4] for r in rows]
        def sma(n, i):
            return sum(c[i - n + 1:i + 1]) / n
        eq_s, eq_b, wag = [1.0], [1.0], 0.0
        for i in range(200, len(c) - 1):
            wag = sum(1 / 3 for n in (50, 150, 200) if c[i] > sma(n, i))
            r = c[i + 1] / c[i] - 1
            eq_s.append(eq_s[-1] * (1 + wag * r)); eq_b.append(eq_b[-1] * (1 + r))
        # trading cost: approx 20 trades/yr * 1/3 * 0.1%... applied by counting weight changes
        def calmar(eq):
            yrs = len(eq) / 252; cagr = eq[-1] ** (1 / yrs) - 1; pk = mdd = 0
            for x in eq:
                pk = max(pk, x); mdd = max(mdd, 1 - x / pk)
            return cagr, mdd, cagr / mdd if mdd else 0
        h = len(eq_s) // 2; wyn = []
        for a, b in ((0, h), (h, len(eq_s))):
            ss = [x / eq_s[a] for x in eq_s[a:b]]; bb = [x / eq_b[a] for x in eq_b[a:b]]
            cs, cb = calmar(ss), calmar(bb); wyn.append({"strategia": [round(100 * cs[0], 1), round(100 * cs[1], 1), round(cs[2], 2)], "trzymanie": [round(100 * cb[0], 1), round(100 * cb[1], 1), round(cb[2], 2)], "lepszy": cs[2] > cb[2]})
        f3[s] = wyn
    W["F3"] = {"rynki": f3, "uwaga": "[zysk roczny %, najw. spadek %, Calmar]; bez kosztów (ok. 20 zmian/rok po 1/3)", "zaliczony": all(x["lepszy"] for v in f3.values() for x in v)}
    print("F3", json.dumps(W["F3"]))
    # F4 IBS
    def ibs_tr(rows, prog, lo, hi, k=0.0005):
        tr = []
        for i in range(lo, hi):
            o_, h_, l_, c_ = rows[i][1:]
            if h_ > l_ and (c_ - l_) / (h_ - l_) < prog:
                tr.append((i, i + 1, rows[i + 1][4] / c_ - 1 - 2 * k))
        return tr
    best = None
    for prog in (0.1, 0.2, 0.3):
        sc = []
        for s in ("SPY", "QQQ", "IWM", "DIA"):
            lo, hi = okno(D[s], dt.date(1993, 1, 1), dt.date(2012, 12, 31)); t = ibs_tr(D[s], prog, lo, hi)
            sc.append(st.fmean(x[2] for x in t))
        print("F4 prog", prog, [round(100 * x, 3) for x in sc])
        if best is None or st.fmean(sc) > best[0]:
            best = (st.fmean(sc), prog)
    f4 = {}; ok_t = ok_b = 0
    for s in ("SPY", "QQQ", "IWM", "DIA"):
        rows = D[s]; lo, hi = okno(rows, dt.date(2013, 1, 1), dt.date(2026, 12, 31)); t = ibs_tr(rows, best[1], lo, hi)
        r = [x[2] for x in t]; tt = st.fmean(r) / (st.pstdev(r) / math.sqrt(len(r)))
        rnd = random.Random(2); tw = []
        for _ in range(200):
            e = 1.0
            for _ in t:
                a = rnd.randrange(lo, hi); e *= rows[a + 1][4] / rows[a][4] - 0.001
            tw.append(e - 1)
        z = zysk(t); bije = z > st.median(tw); ok_t += tt > 2.64 and st.fmean(r) > 0; ok_b += bije
        f4[s] = {"transakcji": len(t), "sredni_proc": round(100 * st.fmean(r), 3), "t": round(tt, 2), "zysk_proc": round(100 * z, 1), "bije": bije,
                 "F5": sharpe(wylacznik(t, rows), rows) > sharpe(t, rows), "F6": sharpe(przerwa(t, rows), rows) > sharpe(t, rows)}
    W["F4"] = {"prog": best[1], "rynki": f4, "zaliczony": bool(ok_t >= 3 and ok_b >= 3)}
    print("F4", json.dumps(W["F4"]))
    json.dump(W, open(os.path.join(HERE, "wynik.json"), "w"), ensure_ascii=False, indent=1, default=str)
