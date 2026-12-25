"""B: volatility targeting on new markets (rule: godzina/REGULA.md). Yahoo daily adjusted closes."""
import importlib.util, json, math, os, statistics as st, urllib.request
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
s = importlib.util.spec_from_file_location("p6", os.path.join(ROOT, "plan6", "test.py")); p6 = importlib.util.module_from_spec(s); s.loader.exec_module(p6)
RYNKI = ["EFA", "EEM", "GLD", "TLT", "VNQ", "EWJ", "EWG"]


def dzienne(sym):
    u = "https://query1.finance.yahoo.com/v8/finance/chart/%s?period1=946684800&period2=1798000000&interval=1d" % sym
    r = json.loads(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=30).read())["chart"]["result"][0]
    c = r["indicators"].get("adjclose", [{}])[0].get("adjclose") or r["indicators"]["quote"][0]["close"]
    return [x for x in c if x]


def main():
    out, ok = {}, 0
    for sym in RYNKI:
        c = dzienne(sym)
        r = [c[i] / c[i - 1] - 1 for i in range(1, len(c))]
        vols = [st.pstdev(r[i - 20:i]) * math.sqrt(252) for i in range(21, len(r))]
        cel = st.median(vols)
        strat, hold, w_prev = [], [], 1.0
        for i, vol in zip(range(21, len(r)), vols):
            w = min(1.0, cel / vol) if vol > 0 else 1.0
            strat.append(w * r[i] - 0.0002 * abs(w - w_prev)); w_prev = w; hold.append(r[i])
        a, b = p6.staty_dzienne(strat), p6.staty_dzienne(hold)
        zal = a["najwiekszy_spadek_proc"] > b["najwiekszy_spadek_proc"] and a["sharpe"] >= b["sharpe"] - 0.05
        ok += zal
        out[sym] = {"lat": round(len(r) / 252, 1), "cel_zmiennosci_proc": round(100 * cel, 1), "cel_zmiennosci": a, "trzymanie": b, "zaliczony": zal}
        print(sym, out[sym])
    out["zaliczonych"] = ok; out["zaliczony"] = ok >= 5
    print("zaliczonych", ok, "z", len(RYNKI))
    json.dump(out, open(os.path.join(HERE, "b_wynik.json"), "w"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
