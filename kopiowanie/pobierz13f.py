#!/usr/bin/env python3
"""Download every 13F-HR since 2014 for the investors in kopiowanie/REGULA.md. Usage: pobierz13f.py OUT.json"""
import json, sys, time, re, urllib.request, xml.etree.ElementTree as ET
UA = {"User-Agent": "research-script contact@example.com"}
def get(u):
    for k in range(4):
        try:
            time.sleep(0.15); return urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=40).read()
        except Exception:
            time.sleep(3 * (k + 1))
    raise RuntimeError("nie pobrano " + u)
F = {"Buffett": 1067983, "Gates": 1166559, "Ackman": 1336528, "Burry": 1649339, "Druckenmiller": 1536411,
     "Tepper": 1656456, "LiLu": 1709323, "Klarman": 1061768, "Soros": 1029160, "Dalio": 1350694}
out = {}
for who, cik in F.items():
    sub = json.loads(get("https://data.sec.gov/submissions/CIK%010d.json" % cik))
    blocks = [sub["filings"]["recent"]] + [json.loads(get("https://data.sec.gov/submissions/" + f["name"])) for f in sub["filings"].get("files", [])]
    fil = []
    for b in blocks:
        for f, acc, fd, rd in zip(b["form"], b["accessionNumber"], b["filingDate"], b["reportDate"]):
            if f == "13F-HR" and fd >= "2014-01-01": fil.append((fd, rd, acc))
    out[who] = []
    for fd, rd, acc in sorted(fil):
        base = "https://www.sec.gov/Archives/edgar/data/%d/%s/" % (cik, acc.replace("-", ""))
        try:
            items = json.loads(get(base + "index.json"))["directory"]["item"]
            xs = [x["name"] for x in items if x["name"].lower().endswith(".xml") and "primary" not in x["name"].lower()]
            root = ET.fromstring(get(base + xs[0]))
        except Exception as e:
            print(who, fd, "błąd", e, file=sys.stderr); continue
        ns = re.match(r"\{.*\}", root.tag).group(0) if root.tag.startswith("{") else ""
        pos = {}
        for it in root.iter(ns + "infoTable"):
            if it.findtext(ns + "putCall"): continue
            cusip = (it.findtext(ns + "cusip") or "").upper(); nm = it.findtext(ns + "nameOfIssuer") or ""
            v = float(it.findtext(ns + "value") or 0)
            p = pos.setdefault(cusip, [nm, 0.0]); p[1] += v
        out[who].append({"filed": fd, "period": rd, "pos": pos})
    print(who, len(out[who]), "raportów", file=sys.stderr, flush=True)
json.dump(out, open(sys.argv[1], "w"))
