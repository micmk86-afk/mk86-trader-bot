#!/usr/bin/env python3
"""Insider-purchase test per insider/REGULA.md. Usage: test.py events.json PRICEDIR [tickers.txt]"""
import json, gzip, os, sys, bisect, random, statistics, datetime as dt, collections
ev = json.load(open(sys.argv[1])); PX = sys.argv[2]
large = set(open(sys.argv[3]).read().split()) if len(sys.argv) > 3 else set()
cache = {}
def series(t):
    if t in cache: return cache[t]
    s = None
    try:
        doc = json.load(gzip.open(os.path.join(PX, t.replace("/", "_") + ".json.gz")))
        r = doc["chart"]["result"][0]; q = r["indicators"]["quote"][0]
        adj = r["indicators"].get("adjclose", [{}])[0].get("adjclose")
        ds, o, c = [], [], []
        for i, ts in enumerate(r["timestamp"]):
            if q["open"][i] is None or q["close"][i] is None: continue
            f = (adj[i] / q["close"][i]) if adj and adj[i] else 1.0   # dividends and splits
            ds.append(dt.date.fromtimestamp(ts)); o.append(q["open"][i] * f); c.append(q["close"][i] * f)
        s = (ds, o, c) if ds else None
    except Exception: pass
    cache[t] = s; return s
spy = series("SPY")
def ret(s, start, hold):
    ds, o, c = s; i = bisect.bisect_right(ds, start)          # first session after the filing day
    if i >= len(ds) or (ds[i] - start).days > 5 or i + hold >= len(ds): return None
    return ds[i], ds[i + hold], c[i + hold] / o[i] - 1
def run(hold, cost, sel):
    out, missing, busy = [], 0, {}
    for e in ev:
        if not sel(e): continue
        f = dt.date.fromisoformat(e["filed"])
        if busy.get(e["ticker"]) and f <= busy[e["ticker"]]: continue
        s = series(e["ticker"])
        if not s: missing += 1; continue
        r = ret(s, f, hold); b = ret(spy, f, hold)
        if r is None or b is None: continue
        busy[e["ticker"]] = r[1]
        out.append((r[0], r[2] - cost - b[2], r[2] - cost))
    return out, missing
def ci(xs):
    by = collections.defaultdict(list)
    for d, x, _ in xs: by[(d.year, d.month)].append(x)
    ms = list(by); g = random.Random(3); m = []
    for _ in range(2000):
        s = [x for _ in ms for x in by[g.choice(ms)]]; m.append(sum(s) / len(s))
    m.sort(); return m[50], m[1950]
def line(name, xs, missing=None):
    if len(xs) < 30: print(f"{name:44s} za mało ({len(xs)})"); return
    lo, hi = ci(xs); ex = [x for _, x, _ in xs]
    print(f"{name:44s} n={len(xs):5d} nad SPY {100*statistics.fmean(ex):+6.2f}% (mediana {100*statistics.median(ex):+6.2f}%) "
          f"CI [{100*lo:+.2f}, {100*hi:+.2f}]  trafione {100*sum(x>0 for x in ex)/len(ex):.0f}%" + (f"  bez notowań: {missing}" if missing is not None else ""))
allv = lambda e: True; grp = lambda e: e["insiders30"] >= 2
for hold in (63, 126):
    print(f"\n=== trzymanie {hold} sesji ===")
    for nm, sel in (("wszystkie", allv), ("grupowe (>=2 insiderów)", grp)):
        for cn, cost in (("USD 0,1%", .001), ("XTB PLN 1,1%", .011)):
            xs, miss = run(hold, cost, sel); line(f"{nm}, {cn}", xs, miss)
        xs, _ = run(hold, .001, sel)
        line(f"  {nm}: 2021-2023", [x for x in xs if x[0].year <= 2023])
        line(f"  {nm}: 2024-2026", [x for x in xs if x[0].year >= 2024])
        if large: line(f"  {nm}: duże spółki (tickers.txt)", run(hold, .001, lambda e, s=sel: s(e) and e["ticker"] in large)[0])
