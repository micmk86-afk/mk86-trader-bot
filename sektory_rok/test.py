"""Buy last year's best sector ETF (rule: sektory_rok/REGULA.md)."""
import json, math, os, statistics as st, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
SEK = "XLB XLE XLF XLI XLK XLP XLU XLV XLY".split()


def roczne(sym):
    # daily bars with explicit dates ("max" falls back to monthly bars from 1999); funds started 22.12.1998
    import datetime as dt, urllib.request
    u = "https://query1.finance.yahoo.com/v8/finance/chart/%s?period1=914112000&period2=%d&interval=1d&events=div" % (sym, 1798243200)
    with urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=30) as f:
        r = json.loads(f.read())["chart"]["result"][0]
    ad = r["indicators"]["adjclose"][0]["adjclose"]
    gr = {}
    for ts, p in zip(r["timestamp"], ad):
        if p is not None:
            gr[dt.datetime.utcfromtimestamp(ts).year] = p
    return {y: gr[y] / gr[y - 1] - 1 for y in gr if y - 1 in gr}


def t_p(xs):
    m = st.fmean(xs); t = m / (st.stdev(xs) / math.sqrt(len(xs)))
    return t, 0.5 * math.erfc(t / math.sqrt(2))


def main():
    R = {s: roczne(s) for s in SEK + ["SPY"]}
    lata = list(range(2000, 2026))
    w = {"A_najlepszy": [], "B_top3": [], "najgorszy": [], "wszystkie": [], "SPY": []}
    log = []
    for y in lata:
        rank = sorted(SEK, key=lambda s: -R[s][y - 1])
        w["A_najlepszy"].append(R[rank[0]][y]); w["B_top3"].append(st.fmean(R[s][y] for s in rank[:3]))
        w["najgorszy"].append(R[rank[-1]][y]); w["wszystkie"].append(st.fmean(R[s][y] for s in SEK)); w["SPY"].append(R["SPY"][y])
        log.append({"rok": y, "kupiony": rank[0], "jego_zwrot_rok_wczesniej": round(100 * R[rank[0]][y - 1], 1),
                    "jego_zwrot": round(100 * R[rank[0]][y], 1), "SPY": round(100 * R["SPY"][y], 1)})
    cagr = lambda xs: round(100 * (math.prod(1 + x for x in xs) ** (1 / len(xs)) - 1), 2)
    pod = {}
    for k, xs in w.items():
        ex = [a - b for a, b in zip(xs, w["SPY"])]
        t, p = t_p(ex) if k != "SPY" else (0, 1)
        pod[k] = {"cagr_proc": cagr(xs), "przewaga_srednio_pkt": round(100 * st.fmean(ex), 2), "lat_lepszy_od_SPY": sum(e > 0 for e in ex),
                  "t": round(t, 2), "p": round(p, 3), "najgorszy_rok_proc": round(100 * min(xs), 1)}
    for k in ("A_najlepszy", "B_top3"):
        q = pod[k]; q["zaliczony"] = q["przewaga_srednio_pkt"] > 0 and q["p"] < 0.025 and q["lat_lepszy_od_SPY"] > len(lata) / 2
    json.dump({"podsumowanie": pod, "lata": log}, open(os.path.join(HERE, "wynik.json"), "w"), ensure_ascii=False, indent=1)
    for k, v in pod.items():
        print(k, v)
    for x in log[-8:]:
        print(x)


if __name__ == "__main__":
    main()
