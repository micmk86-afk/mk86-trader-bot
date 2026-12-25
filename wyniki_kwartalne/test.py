"""Post-earnings drift (rule: wyniki_kwartalne/REGULA.md). python3 wyniki_kwartalne/test.py COMPANY_TICKERS_JSON"""
import bisect, datetime as dt, gzip, json, os, random, statistics as st, sys, time, urllib.request
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
UA = {"User-Agent": "research-script contact@example.com"}
CACHE = os.path.join(HERE, "eps_cache.json.gz")
KON = {1: "03-31", 2: "06-30", 3: "09-30"}


def eps():
    have = json.load(gzip.open(CACHE, "rt")) if os.path.exists(CACHE) else {}
    for y in range(2009, 2026):
        for q in (1, 2, 3):
            k = "%dQ%d" % (y, q)
            if k in have:
                continue
            u = "https://data.sec.gov/api/xbrl/frames/us-gaap/EarningsPerShareDiluted/USD-per-shares/CY%s.json" % k
            for _ in range(3):
                try:
                    time.sleep(0.2)
                    d = json.loads(urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=60).read())
                    have[k] = {str(x["cik"]): x["val"] for x in d["data"]}; break
                except Exception:
                    time.sleep(3)
    json.dump(have, gzip.open(CACHE, "wt")); return have


def boot(v, seed=7):
    r = random.Random(seed); b = sorted(st.fmean(r.choice(v) for _ in v) for _ in range(6000)); return b[int(0.025 * len(b))]


def main(ct):
    E = eps()
    cik2t = {}
    for v in json.load(open(ct)).values():
        cik2t.setdefault(str(v["cik_str"]), v["ticker"].replace(".", "-"))
    ceny = json.load(gzip.open(os.path.join(ROOT, "swieta_skan", "cache.json.gz"), "rt"))
    K = {t: sorted(c) for t, c in ceny.items() if not t.endswith(".WA") and len(c) > 300}
    def ret(t, d0):
        ks = K[t]; i = bisect.bisect_left(ks, d0)
        if i >= len(ks) or i + 63 >= len(ks) or ks[i] > str(dt.date.fromisoformat(d0) + dt.timedelta(days=7)):
            return None, None
        p0, p1 = ceny[t][ks[i]], ceny[t][ks[i + 63]]
        return (p0, p1 / p0 - 1) if p0 > 1 and abs(p1 / p0 - 1) < 3 else (None, None)
    wyn = []
    for y in range(2010, 2026):
        for q in (1, 2, 3):
            cur, prev = E.get("%dQ%d" % (y, q), {}), E.get("%dQ%d" % (y - 1, q), {})
            d0 = str(dt.date.fromisoformat("%d-%s" % (y, KON[q])) + dt.timedelta(days=50))
            rows = []
            for cik, e in cur.items():
                t = cik2t.get(cik)
                if t not in K or cik not in prev:
                    continue
                p0, r = ret(t, d0)
                if r is not None:
                    rows.append(((e - prev[cik]) / p0, r))
            if len(rows) < 200:
                continue
            rows.sort(key=lambda x: x[0]); n = len(rows) // 10
            sr = st.fmean(r for _, r in rows)
            top, bot = st.fmean(r for _, r in rows[-n:]), st.fmean(r for _, r in rows[:n])
            wyn.append({"kw": "%dQ%d" % (y, q), "data": d0, "spolek": len(rows), "top": top - sr - 0.005, "dol": bot - sr, "roznica": top - bot})
    x = [w["top"] for w in wyn]; a = [w["top"] for w in wyn if w["kw"] < "2018"]; b = [w["top"] for w in wyn if w["kw"] >= "2018"]
    lo = boot(x)
    ok = st.fmean(x) > 0 and lo > 0 and sum(v > 0 for v in x) / len(x) >= 0.6 and st.fmean(a) > 0 and st.fmean(b) > 0
    pod = {"kwartalow": len(x), "srednio_pkt": round(100 * st.fmean(x), 2), "dolna": round(100 * lo, 2), "na_plus": round(100 * sum(v > 0 for v in x) / len(x)),
           "2010_2017": round(100 * st.fmean(a), 2), "2018_2025": round(100 * st.fmean(b), 2),
           "najgorsze10_pkt": round(100 * st.fmean(w["dol"] for w in wyn), 2), "roznica_pkt": round(100 * st.fmean(w["roznica"] for w in wyn), 2),
           "srednio_spolek": round(st.fmean(w["spolek"] for w in wyn)), "zaliczony": ok}
    json.dump({"podsumowanie": pod, "kwartaly": wyn}, open(os.path.join(HERE, "wynik.json"), "w"), indent=1)
    print(pod); print([(w["kw"], round(100 * w["top"], 1)) for w in wyn])


if __name__ == "__main__":
    main(sys.argv[1])
