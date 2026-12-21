#!/usr/bin/env python3
"""Build insider-purchase events from SEC Form 3/4/5 quarterly datasets (rule: insider/REGULA.md).
Usage: python3 insider/events.py ZIPDIR OUT.json"""
import csv, io, json, sys, zipfile, datetime as dt, os, collections
csv.field_size_limit(10**8)
def d(s):
    s = (s or "").strip()
    for f in ("%d-%b-%Y", "%Y-%m-%d"):
        try: return dt.datetime.strptime(s, f).date()
        except ValueError: pass
def rows(z, name):
    with z.open(name) as f:
        yield from csv.DictReader(io.TextIOWrapper(f, "utf-8", errors="replace"), delimiter="\t", quoting=csv.QUOTE_NONE)
buys = []  # (issuer, ticker, filing, trans, owner, value)
for zf in sorted(os.listdir(sys.argv[1])):
    if not zf.endswith(".zip"): continue
    z = zipfile.ZipFile(os.path.join(sys.argv[1], zf))
    sub = {r["ACCESSION_NUMBER"]: r for r in rows(z, "SUBMISSION.tsv") if r["DOCUMENT_TYPE"] == "4"}
    own = collections.defaultdict(list)
    for r in rows(z, "REPORTINGOWNER.tsv"):
        if r["ACCESSION_NUMBER"] in sub: own[r["ACCESSION_NUMBER"]].append(r)
    for r in rows(z, "NONDERIV_TRANS.tsv"):
        a = r["ACCESSION_NUMBER"]
        if a not in sub or r["TRANS_CODE"] != "P" or r["TRANS_ACQUIRED_DISP_CD"] != "A": continue
        if "common" not in r["SECURITY_TITLE"].lower(): continue
        try: sh, px = float(r["TRANS_SHARES"]), float(r["TRANS_PRICEPERSHARE"])
        except ValueError: continue
        if px < 5: continue
        os_ = own[a]
        if not any(("Director" in o["RPTOWNER_RELATIONSHIP"] or "Officer" in o["RPTOWNER_RELATIONSHIP"]) for o in os_): continue
        s = sub[a]; fd, td = d(s["FILING_DATE"]), d(r["TRANS_DATE"])
        if not fd or not td or not (0 <= (fd - td).days <= 5): continue
        tk = (s["ISSUERTRADINGSYMBOL"] or "").strip().upper()
        if not tk or tk in ("NONE", "N/A"): continue
        buys.append((s["ISSUERCIK"], tk, fd, td, os_[0]["RPTOWNERCIK"], sh * px))
    print(zf, len(buys), file=sys.stderr)
by = collections.defaultdict(list)
for b in buys: by[b[0]].append(b)
events = []
for cik, bs in by.items():
    days = collections.defaultdict(float)
    for b in bs: days[b[2]] += b[5]
    for fd, val in sorted(days.items()):
        if val < 100_000: continue
        owners = {b[4] for b in bs if 0 <= (fd - b[3]).days <= 30}
        tk = [b[1] for b in bs if b[2] == fd][0]
        events.append({"cik": cik, "ticker": tk, "filed": fd.isoformat(), "value": round(val), "insiders30": len(owners)})
events.sort(key=lambda e: e["filed"])
json.dump(events, open(sys.argv[2], "w"))
print("zdarzeń:", len(events), "spółek:", len({e['ticker'] for e in events}), "grupowych:", sum(e["insiders30"] >= 2 for e in events), file=sys.stderr)
