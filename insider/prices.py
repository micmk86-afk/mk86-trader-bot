#!/usr/bin/env python3
"""Download daily Yahoo prices for every ticker in events.json. Usage: prices.py events.json OUTDIR"""
import json, os, sys, time, gzip, urllib.request
ev = json.load(open(sys.argv[1])); out = sys.argv[2]; os.makedirs(out, exist_ok=True)
tks = sorted({e["ticker"] for e in ev} | {"SPY"})
for i, t in enumerate(tks):
    p = os.path.join(out, t.replace("/", "_") + ".json.gz")
    if os.path.exists(p): continue
    url = "https://query1.finance.yahoo.com/v8/finance/chart/%s?range=10y&interval=1d" % t.replace(".", "-")
    for k in range(3):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            data = urllib.request.urlopen(req, timeout=30).read(); break
        except urllib.error.HTTPError as e:
            data = None
            if e.code == 404: break
            time.sleep(5 * (k + 1))
        except Exception:
            data = None; time.sleep(5)
    with gzip.open(p, "wb") as f: f.write(data or b"{}")
    if i % 200 == 0: print(i, len(tks), t, flush=True)
    time.sleep(0.15)
print("gotowe", len(tks))
