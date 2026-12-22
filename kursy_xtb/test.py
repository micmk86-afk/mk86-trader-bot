#!/usr/bin/env python3
"""Test of the XTB course strategies per kursy_xtb/REGULA.md. Usage: python3 kursy_xtb/test.py"""
import gzip, json, os, glob, random, statistics, datetime as dt, collections, math
HERE = os.path.dirname(os.path.abspath(__file__)); DATA = os.path.join(HERE, "..", "data-daily")
COST = {"USD": 0.0005, "PLN": 0.0055}

def load(path):
    r = json.load(gzip.open(path))["chart"]["result"][0]
    q = r["indicators"]["quote"][0]; adj = r["indicators"]["adjclose"][0]["adjclose"]
    rows = []
    for ts, o, h, l, c, a in zip(r["timestamp"], q["open"], q["high"], q["low"], q["close"], adj):
        if None in (o, h, l, c, a) or c <= 0: continue
        k = a / c
        rows.append((dt.date.fromtimestamp(ts), o * k, h * k, l * k, a))
    return rows

def signals_trend(rows):
    """S1: yields position flag per bar decided at close of that bar."""
    H = [r[2] for r in rows]; L = [r[3] for r in rows]; C = [r[4] for r in rows]
    highs, lows, pos, out = [], [], 0, []
    for t in range(len(rows)):
        p = t - 2                                       # pivot at p is confirmed at t
        if p >= 2 and t + 0 < len(rows):
            win = range(p - 2, p + 3)
            if H[p] == max(H[i] for i in win): highs.append(H[p])
            if L[p] == min(L[i] for i in win): lows.append(L[p])
        if pos == 0 and len(lows) >= 2 and highs and lows[-1] > lows[-2] and C[t] > highs[-1]: pos = 1
        elif pos == 1 and lows and C[t] < lows[-1]: pos = 0
        out.append(pos)
    return out

def signals_ichimoku(rows):
    H = [r[2] for r in rows]; L = [r[3] for r in rows]; C = [r[4] for r in rows]
    mid = lambda a, b, n, t: (max(a[t - n + 1:t + 1]) + min(b[t - n + 1:t + 1])) / 2
    pos, out = 0, []
    for t in range(len(rows)):
        if t < 52 + 26: out.append(0); continue
        ten, kij = mid(H, L, 9, t), mid(H, L, 26, t)
        s = t - 26                                     # cloud plotted at t was computed 26 bars earlier
        span_a = (mid(H, L, 9, s) + mid(H, L, 26, s)) / 2; span_b = mid(H, L, 52, s)
        if pos == 0 and C[t] > max(span_a, span_b) and ten > kij and C[t] > C[t - 26]: pos = 1
        elif pos == 1 and C[t] < kij: pos = 0
        out.append(pos)
    return out

def run_position(rows, flags, cost):
    """Trades and daily open-to-open returns; a decision at close t acts at open t+1."""
    O = [r[1] for r in rows]; trades, daily, bh = [], {}, {}
    held, entry, edate = 0, None, None
    for t in range(1, len(rows) - 1):
        want = flags[t - 1]
        r_bh = O[t + 1] / O[t] - 1; bh[rows[t][0]] = r_bh
        r = 0.0
        if want and not held: held, entry, edate = 1, O[t], rows[t][0]; r -= cost
        elif not want and held:
            held = 0; trades.append((edate, O[t] / entry - 1 - 2 * cost)); r -= cost
        if held: r += r_bh
        daily[rows[t][0]] = r
    return trades, daily, bh

def run_bars(rows, cost):
    D = [r[0] for r in rows]; O = [r[1] for r in rows]; H = [r[2] for r in rows]; L = [r[3] for r in rows]; C = [r[4] for r in rows]
    trades, t, n = [], 1, len(rows)
    while t + 1 < n:
        i1, i2, i3 = t - 1, t, t + 1
        if H[i2] <= H[i1] and L[i2] >= L[i1]: m = i1
        elif H[i2] >= H[i1] and L[i2] <= L[i1]: m = i2
        else: t += 1; continue
        up, dn = H[i3] > H[m], L[i3] < L[m]
        if up == dn: t += 1; continue
        side = 1 if up else -1
        entry = max(O[i3], H[m]) if up else min(O[i3], L[m]); stop = L[m] if up else H[m]
        R = (entry - stop) * side
        if R <= 0: t += 1; continue
        target = entry + 2 * R * side; res, j = None, i3
        for j in range(i3, min(i3 + 10, n)):
            if j > i3 and (O[j] - stop) * side <= 0: res = (O[j] - entry) * side / R; break
            if j > i3 and (O[j] - target) * side >= 0: res = (O[j] - entry) * side / R; break
            hit_stop = L[j] <= stop if up else H[j] >= stop
            hit_target = H[j] >= target if up else L[j] <= target
            if hit_stop: res = -1.0; break
            if hit_target: res = 2.0; break
        if res is None: res = (C[j] - entry) * side / R
        trades.append((D[i3], res - 2 * cost * entry / R, side))
        t = j + 1
    return trades

def ci(by_day, n=3000):
    days = list(by_day); g = random.Random(7); ms = []
    for _ in range(n):
        s = [x for d in g.choices(days, k=len(days)) for x in by_day[d]]
        ms.append(statistics.fmean(s))
    ms.sort(); return ms[int(.025 * n)], ms[int(.975 * n)]

def sharpe(xs):
    sd = statistics.pstdev(xs); return statistics.fmean(xs) / sd * math.sqrt(252) if sd else 0

def maxdd(xs):
    eq, peak, dd = 1.0, 1.0, 0.0
    for x in xs: eq *= 1 + x; peak = max(peak, eq); dd = min(dd, eq / peak - 1)
    return dd

data = {os.path.basename(p)[:-8]: load(p) for p in sorted(glob.glob(os.path.join(DATA, "*.json.gz")))}
data = {k: v for k, v in data.items() if len(v) > 300}
print("instrumentów:", len(data), "\n")
half = lambda d: 1 if d.year <= 2021 else 2

for name, fn in [("S1 Trend Price Action", signals_trend), ("S3 Ichimoku", signals_ichimoku)]:
    flags = {k: fn(v) for k, v in data.items()}
    for acc in ("USD", "PLN"):
        trades, port, bhp = [], collections.defaultdict(list), collections.defaultdict(list)
        for k, v in data.items():
            tr, dl, bh = run_position(v, flags[k], COST[acc]); trades += tr
            for d, x in dl.items(): port[d].append(x)
            for d, x in bh.items(): bhp[d].append(x)
        days = sorted(port); s = [statistics.fmean(port[d]) for d in days]; b = [statistics.fmean(bhp[d]) for d in days]
        by = collections.defaultdict(list)
        for d, x in trades: by[d].append(x)
        lo, hi = ci(by); m = statistics.fmean(x for _, x in trades)
        win = sum(x > 0 for _, x in trades) / len(trades)
        h = {i: ([x for d, x in zip(days, s) if half(d) == i], [x for d, x in zip(days, b) if half(d) == i]) for i in (1, 2)}
        print("%s, konto %s: %d transakcji, trafione %.0f%%, średnio %+.2f%% [%+.2f, %+.2f]" % (name, acc, len(trades), 100 * win, 100 * m, 100 * lo, 100 * hi))
        for i in (1, 2):
            ss, bb = h[i]
            print("   %s: strategia Sharpe %.2f, rocznie %+.1f%%, max spadek %.0f%% | kup i trzymaj Sharpe %.2f, rocznie %+.1f%%, max spadek %.0f%%" % (
                "2017-21" if i == 1 else "2022-26", sharpe(ss), 100 * ((1 + statistics.fmean(ss)) ** 252 - 1), 100 * maxdd(ss),
                sharpe(bb), 100 * ((1 + statistics.fmean(bb)) ** 252 - 1), 100 * maxdd(bb)))
        ok = lo > 0 and all(sharpe(h[i][0]) > sharpe(h[i][1]) for i in (1, 2))
        print("   werdykt:", "DAJE ZYSK" if ok else "nie", "\n")

for acc in ("USD", "PLN"):
    trades = [x for v in data.values() for x in run_bars(v, COST[acc])]
    for label, sel in [("razem", lambda s: True), ("kupno", lambda s: s == 1), ("sprzedaż", lambda s: s == -1)]:
        tr = [(d, r) for d, r, s in trades if sel(s)]
        by = collections.defaultdict(list)
        for d, r in tr: by[d].append(r)
        lo, hi = ci(by, 1500)
        h1 = statistics.fmean(r for d, r in tr if half(d) == 1); h2 = statistics.fmean(r for d, r in tr if half(d) == 2)
        print("S2 Inside/Outside bar, konto %s, %-8s: %6d transakcji, średnio %+.3fR [%+.3f, %+.3f], 2017-21 %+.3fR, 2022-26 %+.3fR%s" % (
            acc, label, len(tr), statistics.fmean(r for _, r in tr), lo, hi, h1, h2,
            ("  werdykt: " + ("DAJE ZYSK" if lo > 0 and h1 > 0 and h2 > 0 else "nie")) if label == "razem" else ""))
