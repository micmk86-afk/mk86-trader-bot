#!/usr/bin/env python3
"""Map the CUSIPs needed by the test to Yahoo tickers (search by CUSIP, then by name) and download prices.
Usage: symbole.py hist.json OUTDIR"""
import json, os, sys, time, gzip, urllib.request, urllib.parse
hist = json.load(open(sys.argv[1])); out = sys.argv[2]; os.makedirs(out, exist_ok=True)
def top(pos):
    it = sorted(pos.items(), key=lambda x: -x[1][1]); tot = sum(v for _, (_, v) in it) or 1; acc, sel = 0, []
    for c, (n, v) in it:
        if acc >= 0.9 * tot or len(sel) >= 40: break
        sel.append((c, n)); acc += v
    return sel
need = {}
for who, fs in hist.items():
    for f in fs:
        for c, n in top(f["pos"]): need.setdefault(c, n)
mp_file = os.path.join(out, "cusip_ticker.json")
mp = json.load(open(mp_file)) if os.path.exists(mp_file) else {}
def get(u):
    for k in range(3):
        try:
            time.sleep(0.25); return urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=30).read()
        except urllib.error.HTTPError as e:
            if e.code == 404: return None
            time.sleep(5 * (k + 1))
        except Exception: time.sleep(5)
def search(q):
    d = get("https://query1.finance.yahoo.com/v1/finance/search?" + urllib.parse.urlencode({"q": q, "quotesCount": 5, "newsCount": 0}))
    if not d: return None
    for x in json.loads(d).get("quotes", []):
        s = x.get("symbol", "")
        if x.get("quoteType") in ("EQUITY", "ETF") and "." not in s and "=" not in s: return s
print("CUSIP do zmapowania:", len(need), file=sys.stderr)
for i, (c, n) in enumerate(need.items()):
    if c in mp: continue
    mp[c] = search(c) or search(n)
    if i % 100 == 0:
        json.dump(mp, open(mp_file, "w")); print(i, len(need), file=sys.stderr, flush=True)
json.dump(mp, open(mp_file, "w"))
tks = sorted({t for t in mp.values() if t} | {"SPY"})
print("tickerów:", len(tks), "bez symbolu:", sum(1 for t in mp.values() if not t), file=sys.stderr)
for t in tks:
    p = os.path.join(out, t + ".json.gz")
    if os.path.exists(p): continue
    d = get("https://query1.finance.yahoo.com/v8/finance/chart/%s?period1=1388534400&period2=1798000000&interval=1d" % t)
    with gzip.open(p, "wb") as f: f.write(d or b"{}")
print("gotowe", file=sys.stderr)
