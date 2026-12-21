#!/usr/bin/env python3
"""13F copy test per kopiowanie/REGULA.md. Usage: test.py hist.json PXDIR"""
import json, gzip, os, sys, bisect, random, statistics, datetime as dt, collections
hist = json.load(open(sys.argv[1])); PX = sys.argv[2]
mp = json.load(open(os.path.join(PX, "cusip_ticker.json")))
cache = {}
def series(t):
    if t in cache: return cache[t]
    s = None
    try:
        r = json.load(gzip.open(os.path.join(PX, t + ".json.gz")))["chart"]["result"][0]
        adj = r["indicators"]["adjclose"][0]["adjclose"]
        pts = [(dt.date.fromtimestamp(ts), a) for ts, a in zip(r["timestamp"], adj) if a]
        s = ([d for d, _ in pts], [a for _, a in pts])
    except Exception: pass
    cache[t] = s; return s
def px_after(s, day):                       # close of the first session after `day`
    i = bisect.bisect_right(s[0], day)
    return (s[0][i], s[1][i]) if i < len(s[0]) and (s[0][i] - day).days <= 7 else None
def px_on(s, d):
    i = bisect.bisect_right(s[0], d) - 1
    return s[1][i] if i >= 0 and (d - s[0][i]).days <= 7 else None
spy = series("SPY")
def top(pos):
    it = sorted(pos.items(), key=lambda x: -x[1][1]); tot = sum(v for _, (_, v) in it) or 1; acc, sel = 0, []
    for c, (n, v) in it:
        if acc >= 0.9 * tot or len(sel) >= 40: break
        sel.append((c, v)); acc += v
    return sel
def periods(filings, weights_fn):
    out = []
    for a, b in zip(filings, filings[1:]):
        fa, fb = dt.date.fromisoformat(a["filed"]), dt.date.fromisoformat(b["filed"])
        sa, sb = px_after(spy, fa), px_after(spy, fb)
        if not sa or not sb or sb[0] <= sa[0]: continue
        w = weights_fn(a)
        tot_w = sum(w.values()); got, ret = 0.0, 0.0
        for t, x in w.items():
            s = series(t) if t else None
            if not s: continue
            p0, p1 = px_on(s, sa[0]), px_on(s, sb[0])
            if not p0 or not p1: continue
            got += x; ret += x * (p1 / p0 - 1)
        if tot_w == 0 or got / tot_w < 0.7: continue
        out.append((sa[0], ret / got, sb[1] / sa[1] - 1, got / tot_w))
    return out
def inv_w(f):
    w = collections.defaultdict(float)
    for c, v in top(f["pos"]): w[mp.get(c)] += v
    return w
# consensus: at each quarter-end (period), names held (in top positions) by >=3 investors, equal weight,
# entered after the LATEST filing date among them for that period
byper = collections.defaultdict(list)
for who, fs in hist.items():
    for f in fs: byper[f["period"]].append((who, f))
cons = []
for per in sorted(byper):
    holders = collections.defaultdict(set)
    for who, f in byper[per]:
        for c, _ in top(f["pos"]):
            if mp.get(c): holders[mp[c]].add(who)
    names = [t for t, h in holders.items() if len(h) >= 3]
    if len(byper[per]) >= 5 and names:
        cons.append({"filed": max(f["filed"] for _, f in byper[per]), "names": names})
def cons_w(f): return {t: 1.0 for t in f["names"]}
def ci(xs, n=4000):
    g = random.Random(5); m = sorted(statistics.fmean(g.choices(xs, k=len(xs))) for _ in range(n))
    return m[int(.025 * n)], m[int(.975 * n)]
COST, XTB = 0.002, 0.01
print("%-14s %4s %8s %8s %8s %18s %8s %8s %6s %s" % ("strategia", "kw.", "rocznie", "SPY", "nadwyżka", "95% przedział/kw.", "14-19", "20-26", "pokr.", "werdykt"))
res = {}
for name, fs, wf in [(w, hist[w], inv_w) for w in hist] + [("Konsensus", cons, cons_w)]:
    ps = periods(fs, wf)
    if len(ps) < 8: print("%-14s za mało kwartałów (%d)" % (name, len(ps))); continue
    ex = [r - COST - b for _, r, b, _ in ps]
    yrs = (ps[-1][0] - ps[0][0]).days / 365.25 + 0.25
    g = 1.0; gs = 1.0
    for _, r, b, _ in ps: g *= 1 + r - COST; gs *= 1 + b
    lo, hi = ci(ex)
    h1 = [x for (d, *_), x in zip(ps, ex) if d.year <= 2019]; h2 = [x for (d, *_), x in zip(ps, ex) if d.year >= 2020]
    ok = lo > 0 and h1 and h2 and statistics.fmean(h1) > 0 and statistics.fmean(h2) > 0
    res[name] = ok
    print("%-14s %4d %+7.1f%% %+7.1f%% %+7.2f%% [%+6.2f%%, %+6.2f%%] %+7.2f%% %+7.2f%% %5.0f%% %s" % (
        name, len(ps), 100 * (g ** (1 / yrs) - 1), 100 * (gs ** (1 / yrs) - 1), 100 * statistics.fmean(ex), 100 * lo, 100 * hi,
        100 * statistics.fmean(h1) if h1 else float("nan"), 100 * statistics.fmean(h2) if h2 else float("nan"),
        100 * statistics.fmean(c for *_, c in ps), "DAJE ZYSK" if ok else "nie"))
print("\nXTB z PLN: od nadwyżki odjąć jeszcze ok. 1 pkt proc. na kwartał.")
