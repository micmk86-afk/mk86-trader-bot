"""Download SEC insider transaction data sets 2016-2025 and keep only open-market purchases (code P).
Writes piec_testow/insider_P.csv (ticker, filing_date, owner_cik, value_usd). Usage: python3 piec_testow/sec_pobierz.py TMPDIR"""
import csv, io, os, sys, time, urllib.request, zipfile
HERE = os.path.dirname(os.path.abspath(__file__))
UA = {"User-Agent": "research-script contact@example.com"}
csv.field_size_limit(10 ** 8)


def tsv(z, name):
    n = [x for x in z.namelist() if x.upper().endswith(name)][0]
    return csv.DictReader(io.TextIOWrapper(z.open(n), encoding="utf-8", errors="replace"), delimiter="\t")


def main(tmp):
    out = open(os.path.join(HERE, "insider_P.csv"), "w", newline=""); w = csv.writer(out)
    w.writerow(["ticker", "filing_date", "owner_cik", "value_usd"])
    for y in range(2016, 2026):
        for q in range(1, 5):
            url = "https://www.sec.gov/files/structureddata/data/insider-transactions-data-sets/%dq%d_form345.zip" % (y, q)
            path = os.path.join(tmp, "q.zip")
            for t in range(3):
                try:
                    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=120) as r, open(path, "wb") as f:
                        f.write(r.read())
                    break
                except Exception as e:
                    print("retry", y, q, e, flush=True); time.sleep(10)
            z = zipfile.ZipFile(path)
            sub = {r["ACCESSION_NUMBER"]: (r["ISSUERTRADINGSYMBOL"].strip().upper(), r["FILING_DATE"]) for r in tsv(z, "SUBMISSION.TSV")}
            own = {}
            for r in tsv(z, "REPORTINGOWNER.TSV"):
                own.setdefault(r["ACCESSION_NUMBER"], r["RPTOWNERCIK"])
            val = {}
            for r in tsv(z, "NONDERIV_TRANS.TSV"):
                if r.get("TRANS_CODE") == "P" and r.get("TRANS_ACQUIRED_DISP_CD") == "A":
                    try:
                        v = float(r["TRANS_SHARES"] or 0) * float(r["TRANS_PRICEPERSHARE"] or 0)
                    except ValueError:
                        continue
                    val[r["ACCESSION_NUMBER"]] = val.get(r["ACCESSION_NUMBER"], 0) + v
            n = 0
            for acc, v in val.items():
                if acc in sub and sub[acc][0] and v > 0:
                    w.writerow([sub[acc][0], sub[acc][1], own.get(acc, ""), round(v)]); n += 1
            out.flush(); z.close(); os.remove(path)
            print(y, q, n, flush=True); time.sleep(1)


if __name__ == "__main__":
    main(sys.argv[1])
