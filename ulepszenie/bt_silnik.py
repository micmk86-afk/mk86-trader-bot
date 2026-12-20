import sys, os, random, statistics
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import backtest as B
from orb_silnik import Swieca, backtest_dnia
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data")
rows = []  # (date, gross_r, entry, stop, exit)
for f in sorted(os.listdir(D)):
    for d, bs in B.sessions(B.load_bars(os.path.join(D, f))).items():
        t = backtest_dnia([Swieca(b[0], b[1], b[2], b[3], b[4]) for b in bs], 5)
        if t: rows.append((d, t))
def net(t, c):
    return (t.wyjscie*(1-c) - t.wejscie*(1+c)) / (t.wejscie - t.stop)
def ci(xs, ds, n=2000):
    by = {}
    for x, d in zip(xs, ds): by.setdefault(d, []).append(x)
    days = list(by); rnd = random.Random(1); ms = []
    for _ in range(n):
        s = [x for _ in days for x in by[rnd.choice(days)]]; ms.append(sum(s)/len(s))
    ms.sort(); return ms[int(.025*n)], ms[int(.975*n)]
ds = [d for d, _ in rows]
print("transakcji:", len(rows), "dni:", len(set(ds)))
from collections import Counter; print(Counter(t.powod for _, t in rows))
for name, c in (("0 bps", 0), ("2 bps (USD, IBKR)", .0002), ("50 bps (XTB, PLN)", .005)):
    xs = [net(t, c) for _, t in rows]
    lo, hi = ci(xs, ds); print(f"{name:20s} średnio {statistics.fmean(xs):+.3f}R  CI dni [{lo:+.3f}, {hi:+.3f}]")
half = sorted(set(ds))[len(set(ds))//2]
for lab, sel in (("1. połowa", lambda d: d < half), ("2. połowa", lambda d: d >= half)):
    xs = [net(t, .0002) for d, t in rows if sel(d)]; print(lab, f"{statistics.fmean(xs):+.3f}R  n={len(xs)}")
