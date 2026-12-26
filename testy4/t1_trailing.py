"""T1: trailing stop vs fixed stop vs holding 250 sessions (rule: testy4/REGULA.md)."""
import importlib.util, json, math, os, statistics as st, datetime as dt
HERE = os.path.dirname(os.path.abspath(__file__))
s = importlib.util.spec_from_file_location("yt", os.path.join(os.path.dirname(HERE), "youtube", "test.py")); yt = importlib.util.module_from_spec(s); s.loader.exec_module(yt)
RYNKI = "AAPL MSFT NVDA AMZN GOOGL META TSLA AMD NFLX ADBE CRM ORCL INTC CSCO QCOM AVGO JPM XOM KO PFE SPY QQQ ^GDAXI ^N225 EEM GLD".split()
H, KOSZT = 250, 0.0173
WARIANTY = [("trzymaj", None, None)] + [("podążający %d%%" % p, "trail", p / 100) for p in (10, 20, 30)] + [("stały %d%%" % p, "fixed", p / 100) for p in (10, 20, 30)]


def jedno(c, i, typ, p):
    e, szczyt = c[i], c[i]
    for j in range(i + 1, i + H + 1):
        szczyt = max(szczyt, c[j - 1])
        poziom = szczyt * (1 - p) if typ == "trail" else e * (1 - p) if typ == "fixed" else None
        if poziom and c[j] <= poziom:
            return c[j] / e - 1 - KOSZT
    return c[i + H] / e - 1 - KOSZT


def tstat(x):
    sd = st.stdev(x); return st.fmean(x) / (sd / math.sqrt(len(x))) if sd else 0


if __name__ == "__main__":
    per, wszystkie = {}, {w[0]: [] for w in WARIANTY}
    for sym in RYNKI:
        rows = [r for r in yt.ohlc(sym) if r[0] >= dt.date(2010, 1, 1)]
        c = [r[4] for r in rows]
        wyn = {w[0]: [jedno(c, i, w[1], w[2]) for i in range(0, len(c) - H - 1, 5)] for w in WARIANTY}
        per[sym] = {k: st.fmean(v) for k, v in wyn.items()}
        for k, v in wyn.items():
            wszystkie[k] += v
    W = {"rynki": len(per), "warianty": {}}
    for nazwa, _, _ in WARIANTY:
        d = [per[m][nazwa] - per[m]["trzymaj"] for m in per]
        v = sorted(wszystkie[nazwa])
        W["warianty"][nazwa] = {"srednio_proc": round(100 * st.fmean(v), 1), "roznica_vs_trzymaj_pkt": round(100 * st.fmean(d), 1),
                                 "t": round(tstat(d), 2) if nazwa != "trzymaj" else None, "lepszy_rynkow": sum(x > 0 for x in d),
                                 "najgorszy_proc": round(100 * v[0], 1), "zly_5proc": round(100 * v[len(v) // 20], 1),
                                 "na_plus_proc": round(100 * sum(x > 0 for x in v) / len(v)), "zaliczony": bool(nazwa != "trzymaj" and st.fmean(d) > 0 and tstat(d) > 2.9)}
        print(nazwa, W["warianty"][nazwa])
    json.dump(W, open(os.path.join(HERE, "t1.json"), "w"), ensure_ascii=False, indent=1)
