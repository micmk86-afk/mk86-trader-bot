"""F: monthly basket, 12-month trend + inverse volatility + 10% volatility target (rule: godzina/REGULA.md F)."""
import json, math, os, statistics as st, urllib.request, datetime as dt
HERE = os.path.dirname(os.path.abspath(__file__))
ETF = ["SPY", "EFA", "EEM", "TLT", "IEF", "GLD", "VNQ", "DBC"]
KOSZT = 0.001


def dzienne(sym):
    u = "https://query1.finance.yahoo.com/v8/finance/chart/%s?period1=946684800&period2=1798000000&interval=1d" % sym
    r = json.loads(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=30).read())["chart"]["result"][0]
    c = r["indicators"]["adjclose"][0]["adjclose"]
    return {dt.datetime.utcfromtimestamp(t).date(): x for t, x in zip(r["timestamp"], c) if x}


def staty(r):
    eq, sz, dd = 1.0, 1.0, 0.0
    for x in r:
        eq *= 1 + x; sz = max(sz, eq); dd = min(dd, eq / sz - 1)
    return {"cagr_proc": round(100 * (eq ** (252 / len(r)) - 1), 2), "sharpe": round(st.fmean(r) / st.stdev(r) * math.sqrt(252), 2),
            "najwiekszy_spadek_proc": round(100 * dd, 1)}


def main():
    D = {s: dzienne(s) for s in ETF}
    dni = sorted(set.intersection(*(set(v) for v in D.values())))
    R = {s: [D[s][dni[i]] / D[s][dni[i - 1]] - 1 for i in range(1, len(dni))] for s in ETF}
    dni = dni[1:]
    strat, b6040, bew = [], [], []
    w = {s: 0.0 for s in ETF}; w64 = {"SPY": .6, "IEF": .4}; wew = {s: 1 / len(ETF) for s in ETF}
    for i in range(len(dni)):
        if i >= 253 and dni[i].month != dni[i - 1].month:       # first day of a new month: decide with data up to yesterday
            nowe = {}
            for s in ETF:
                r12 = math.prod(1 + x for x in R[s][i - 252:i]) - 1
                vol = st.pstdev(R[s][i - 63:i]) * math.sqrt(252)
                if r12 > 0 and vol > 0:
                    nowe[s] = 1 / vol
            tot = sum(nowe.values())
            nowe = {s: v / tot for s, v in nowe.items()} if tot else {}
            if nowe:      # portfolio volatility from the last 63 days with these weights
                pr = [sum(nowe[s] * R[s][j] for s in nowe) for j in range(i - 63, i)]
                pv = st.pstdev(pr) * math.sqrt(252)
                k = min(1.0, 0.10 / pv) if pv > 0 else 1.0
                nowe = {s: v * k for s, v in nowe.items()}
            nw = {s: nowe.get(s, 0.0) for s in ETF}
            obrot = sum(abs(nw[s] - w[s]) for s in ETF); w = nw
            strat.append(-KOSZT * obrot)
            b6040.append(-KOSZT * 0.02); bew.append(-KOSZT * 0.05)      # approximate monthly rebalancing turnover of the benchmarks
        elif i >= 253:
            strat.append(0.0); b6040.append(0.0); bew.append(0.0)
        else:
            continue
        strat[-1] += sum(w[s] * R[s][i] for s in ETF)
        b6040[-1] += sum(w64[s] * R[s][i] for s in w64)
        bew[-1] += sum(wew[s] * R[s][i] for s in ETF)
    n = len(strat); pol = n // 2
    od = dni[-n]
    wyn = {"okres": "%s – %s" % (od, dni[-1]), "polowa_od": str(dni[-n + pol])}
    for nazwa, sl in (("caly", slice(None)), ("pierwsza_polowa", slice(None, pol)), ("druga_polowa", slice(pol, None))):
        wyn[nazwa] = {"koszyk": staty(strat[sl]), "60_40": staty(b6040[sl]), "rowne_wagi": staty(bew[sl])}
    wyn["zaliczony"] = all(wyn[k]["koszyk"]["cagr_proc"] >= wyn[k]["60_40"]["cagr_proc"] and
                           wyn[k]["koszyk"]["najwiekszy_spadek_proc"] > wyn[k]["60_40"]["najwiekszy_spadek_proc"]
                           for k in ("pierwsza_polowa", "druga_polowa"))
    json.dump(wyn, open(os.path.join(HERE, "f_wynik.json"), "w"), ensure_ascii=False, indent=1)
    print(json.dumps(wyn, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
