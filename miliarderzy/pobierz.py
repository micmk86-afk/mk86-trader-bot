"""Fetch top-10 13F holdings per quarter for the investors in REGULA.md -> miliarderzy/portfele.json"""
import json, os, re, time, urllib.request, xml.etree.ElementTree as ET
HERE = os.path.dirname(os.path.abspath(__file__))
UA = {"User-Agent": "research-script contact@example.com"}
KTO = {1067983: "Buffett (Berkshire)", 1166559: "Gates (Fundacja)", 1350694: "Dalio (Bridgewater)", 1029160: "Soros",
       921669: "Icahn", 1336528: "Ackman (Pershing)", 1649339: "Burry (Scion)", 1536411: "Druckenmiller (Duquesne)",
       1656456: "Tepper (Appaloosa)", 1061768: "Klarman (Baupost)"}


def get(url, js=True):
    for t in range(4):
        try:
            time.sleep(0.15)
            b = urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60).read()
            return json.loads(b) if js else b
        except Exception:
            time.sleep(3 * (t + 1))
    return None


def filings(cik):
    d = get("https://data.sec.gov/submissions/CIK%010d.json" % cik)
    out = []
    blocks = [d["filings"]["recent"]] + [get("https://data.sec.gov/submissions/" + f["name"]) for f in d["filings"].get("files", [])]
    for f in blocks:
        if not f:
            continue
        for form, acc, rd, fd in zip(f["form"], f["accessionNumber"], f["reportDate"], f["filingDate"]):
            if form == "13F-HR" and rd >= "2016-12-31":
                out.append((rd, fd, acc))
    best = {}
    for rd, fd, acc in sorted(out):
        best.setdefault(rd, (fd, acc))   # first original filing per quarter
    return best


def holdings(cik, acc):
    a = acc.replace("-", "")
    idx = get("https://www.sec.gov/Archives/edgar/data/%d/%s/index.json" % (cik, a))
    if not idx:
        return None
    xs = [i["name"] for i in idx["directory"]["item"] if i["name"].lower().endswith(".xml") and "primary_doc" not in i["name"].lower()]
    for x in xs:
        raw = get("https://www.sec.gov/Archives/edgar/data/%d/%s/%s" % (cik, a, x), js=False)
        if not raw or b"infoTable" not in raw:
            continue
        raw = re.sub(rb'\sxmlns(:\w+)?="[^"]+"', b"", raw)
        raw = re.sub(rb"<(/?)\w+:", rb"<\1", raw)
        raw = re.sub(rb'\s\w+:\w+="[^"]*"', b"", raw)
        try:
            root = ET.fromstring(raw)
        except ET.ParseError:
            continue
        agg = {}
        for it in root.iter("infoTable"):
            if (it.findtext("putCall") or "").strip():
                continue
            cus = (it.findtext("cusip") or "").strip().upper(); nm = (it.findtext("nameOfIssuer") or "").strip()
            v = float(it.findtext("value") or 0)
            if cus in agg:
                agg[cus][1] += v
            else:
                agg[cus] = [nm, v]
        tot = sum(v for _, v in agg.values()) or 1
        top = sorted(agg.items(), key=lambda kv: -kv[1][1])[:10]
        return [{"cusip": c, "nazwa": nm, "udzial": round(v / tot, 4)} for c, (nm, v) in top]
    return None


def main():
    out = {}
    for cik, nm in KTO.items():
        fs = filings(cik); out[nm] = {}
        for rd, (fd, acc) in fs.items():
            h = holdings(cik, acc)
            if h:
                out[nm][rd] = {"zlozono": fd, "top10": h}
        print(nm, len(out[nm]), flush=True)
    json.dump(out, open(os.path.join(HERE, "portfele.json"), "w"), ensure_ascii=False, indent=0)


if __name__ == "__main__":
    main()
