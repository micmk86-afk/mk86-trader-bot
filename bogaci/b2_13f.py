"""B2: latest 13F holdings (top 10) of a few large investors, from SEC EDGAR (generic User-Agent)."""
import json, os, re, time, urllib.request
HERE = os.path.dirname(os.path.abspath(__file__))
UA = {"User-Agent": "research-bot contact@example.com"}
FUNDUSZE = {"Berkshire Hathaway (Buffett)": 1067983, "Bridgewater Associates (Dalio)": 1350694, "Pershing Square (Ackman)": 1336528}


def get(u):
    time.sleep(0.3)
    return urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=30).read()


def ostatni_13f(cik):
    r = json.loads(get("https://data.sec.gov/submissions/CIK%010d.json" % cik))["filings"]["recent"]
    i = next(k for k, f in enumerate(r["form"]) if f == "13F-HR")
    acc = r["accessionNumber"][i].replace("-", "")
    idx = json.loads(get("https://www.sec.gov/Archives/edgar/data/%d/%s/index.json" % (cik, acc)))
    xmls = [x["name"] for x in idx["directory"]["item"] if x["name"].lower().endswith(".xml") and "primary" not in x["name"].lower()]
    xml = get("https://www.sec.gov/Archives/edgar/data/%d/%s/%s" % (cik, acc, xmls[0])).decode("utf-8", "ignore")
    poz = {}
    for blok in re.findall(r"<(?:\w+:)?infoTable>(.*?)</(?:\w+:)?infoTable>", xml, re.S):
        n = re.search(r"<(?:\w+:)?nameOfIssuer>(.*?)<", blok).group(1).strip()
        v = float(re.search(r"<(?:\w+:)?value>(.*?)<", blok).group(1))
        poz[n] = poz.get(n, 0) + v
    tot = sum(poz.values())
    top = sorted(poz.items(), key=lambda x: -x[1])[:10]
    return {"data_zgloszenia": r["filingDate"][i], "stan_na": r["reportDate"][i], "pozycji": len(poz),
            "top10": [{"spolka": n, "udzial_proc": round(100 * v / tot, 1)} for n, v in top], "top10_razem_proc": round(100 * sum(v for _, v in top) / tot, 1)}


def main():
    wyn = {}
    for n, cik in FUNDUSZE.items():
        try:
            wyn[n] = ostatni_13f(cik)
        except Exception as e:
            wyn[n] = {"blad": type(e).__name__}
        print(n, json.dumps(wyn[n], ensure_ascii=False))
    json.dump(wyn, open(os.path.join(HERE, "b2_wynik.json"), "w"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
