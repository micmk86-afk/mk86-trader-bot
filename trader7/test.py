"""7 trader tests (rule: trader7/REGULA.md)."""
import datetime as dt
import gzip
import json
import math
import os
import random
import statistics as st
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, ROOT)
import lab

T_PROG = 2.45


def tstat(xs):
    return st.fmean(xs) / (st.stdev(xs) / math.sqrt(len(xs))) if len(xs) > 2 and st.stdev(xs) > 0 else 0.0


def trend(rows, stop_x=2.0, cel_x=4.0, maks=40, wlasne_wyjscie=True, filtr=None):
    """SMA20/50 trend, long only. Returns trades: dict(od, do, r, stop_odl, vol)."""
    b = [(i, r[1], r[2], r[3], r[4]) for i, r in enumerate(rows)]
    c = [x[4] for x in b]
    s20, s50, s200 = lab.sma(c, 20), lab.sma(c, 50), lab.sma(c, 200)
    a = lab.atr(b)
    gpw = False
    out, i = [], 51
    while i < len(b) - 1:
        if s20[i - 1] <= s50[i - 1] < s20[i] and (filtr is None or (s200[i] and c[i] > s200[i])):
            e = c[i]
            stop = e - stop_x * a[i] if stop_x else None
            cel = e + cel_x * a[i] if cel_x else None
            j, cena = i, None
            while j + 1 < len(b):
                j += 1
                if stop is not None and b[j][3] <= stop:
                    cena = stop; break
                if cel is not None and b[j][2] >= cel:
                    cena = cel; break
                if (wlasne_wyjscie and s20[j] < s50[j]) or j - i >= maks:
                    cena = c[j]; break
            if cena is None:
                break
            vol = st.pstdev([c[k] / c[k - 1] - 1 for k in range(max(1, i - 20), i + 1)]) or 0.01
            out.append({"od": rows[i][0], "do": rows[j][0], "ruch": cena / e - 1, "stop_odl": (stop_x * a[i] / e) if stop_x else 0.05, "vol": vol})
            i = j
        i += 1
    del gpw
    return out


def netto(trs, sym):
    k = 0.002 if sym.endswith(".WA") else 0.0005
    for t in trs:
        t["r"] = t["ruch"] - 2 * k
    return trs


def wszystkie(D, **kw):
    out = []
    for s, rows in D.items():
        for t in netto(trend(rows, **kw), s):
            t["sym"] = s
            out.append(t)
    return out


def opis(trs):
    r = [t["r"] for t in trs]
    return {"transakcji": len(r), "srednio_proc": round(100 * st.fmean(r), 3) if r else None, "t": round(tstat(r), 2),
            "trafnosc": round(100 * sum(x > 0 for x in r) / len(r)) if r else None,
            "najgorsza_proc": round(100 * min(r), 2) if r else None}


def krzywa(trs, wagi):
    eq, szczyt, dd = 1.0, 1.0, 0.0
    for t, w in zip(trs, wagi):
        eq *= 1 + w * t["r"]
        szczyt = max(szczyt, eq); dd = min(dd, eq / szczyt - 1)
    return eq, dd


def t1(D):
    trs = wszystkie(D)
    a = [t for t in trs if t["od"] < "2015"]; b = [t for t in trs if t["od"] >= "2015"]
    usa = [t for t in trs if not t["sym"].endswith(".WA")]; gpw = [t for t in trs if t["sym"].endswith(".WA")]
    # time in the market vs holding: per instrument, compounded strategy vs buy and hold over the same 21 years
    przewagi = []
    for s, rows in D.items():
        ts = [t for t in trs if t["sym"] == s]
        strat = math.prod(1 + t["r"] for t in ts) ** (1 / 21) - 1
        hold = (rows[-1][4] / rows[0][4]) ** (1 / 21) - 1
        przewagi.append(strat - hold)
    w = {"wszystkie": opis(trs), "2005_2014": opis(a), "2015_2025": opis(b), "USA": opis(usa), "GPW": opis(gpw),
         "rok_2008": opis([t for t in trs if t["od"].startswith("2008")]), "rok_2022": opis([t for t in trs if t["od"].startswith("2022")]),
         "mediana_przewagi_nad_trzymaniem_pkt_rocznie": round(100 * st.median(przewagi), 2),
         "instrumentow_lepszych_od_trzymania": sum(x > 0 for x in przewagi)}
    w["zaliczony"] = w["wszystkie"]["srednio_proc"] > 0 and w["wszystkie"]["t"] > T_PROG and w["2005_2014"]["srednio_proc"] > 0 and w["2015_2025"]["srednio_proc"] > 0
    return w, trs


def miesieczne(sym):
    u = "https://query1.finance.yahoo.com/v8/finance/chart/%s?period1=1104537600&period2=1767225600&interval=1mo" % sym
    with urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=30) as f:
        r = json.loads(f.read())["chart"]["result"][0]
    out = {}
    for ts, p in zip(r["timestamp"], r["indicators"]["adjclose"][0]["adjclose"]):
        if p:
            out[dt.datetime.utcfromtimestamp(ts).strftime("%Y-%m")] = p
    return out


def staty(rs):
    eq, szczyt, dd = 1.0, 1.0, 0.0
    for x in rs:
        eq *= 1 + x; szczyt = max(szczyt, eq); dd = min(dd, eq / szczyt - 1)
    lat = len(rs) / 12
    return {"cagr_proc": round(100 * (eq ** (1 / lat) - 1), 2), "sharpe": round(st.fmean(rs) / st.stdev(rs) * math.sqrt(12), 2),
            "najwiekszy_spadek_proc": round(100 * dd, 1)}


def t2():
    syms = "SPY EFA EEM TLT IEF GLD VNQ".split()
    P = {s: miesieczne(s) for s in syms + ["SHY"]}
    mies = sorted(set.intersection(*[set(v) for v in P.values()]))
    strat, hold, daty = [], [], []
    for i in range(12, len(mies) - 1):
        m0, m1, m12 = mies[i], mies[i + 1], mies[i - 12]
        rr = {s: P[s][m1] / P[s][m0] - 1 for s in syms + ["SHY"]}
        strat.append(st.fmean(rr[s] if P[s][m0] / P[s][m12] - 1 > 0 else rr["SHY"] for s in syms))
        hold.append(st.fmean(rr[s] for s in syms)); daty.append(m1)
    pol = daty.index(next(d for d in daty if d >= "2015-01"))
    w = {"okres": "%s – %s" % (daty[0], daty[-1])}
    for nazwa, sl in (("caly", slice(None)), ("do_2014", slice(None, pol)), ("od_2015", slice(pol, None))):
        w[nazwa] = {"trend_12m": staty(strat[sl]), "trzymanie_po_rowno": staty(hold[sl])}
    rok = {d[:4]: 0 for d in daty}
    for nazwa in ("2008", "2022"):
        i = [k for k, d in enumerate(daty) if d.startswith(nazwa)]
        w["rok_" + nazwa] = {"trend_12m_proc": round(100 * (math.prod(1 + strat[k] for k in i) - 1), 1),
                             "trzymanie_proc": round(100 * (math.prod(1 + hold[k] for k in i) - 1), 1)}
    del rok
    w["zaliczony"] = all(w[k]["trend_12m"]["sharpe"] > w[k]["trzymanie_po_rowno"]["sharpe"] and
                         w[k]["trend_12m"]["najwiekszy_spadek_proc"] > w[k]["trzymanie_po_rowno"]["najwiekszy_spadek_proc"]
                         for k in ("caly", "do_2014", "od_2015"))
    return w


def t3(trs):
    trs = sorted(trs, key=lambda t: t["do"])
    out = {}
    for nazwa, wagi in (("stala_10proc", [0.10] * len(trs)),
                        ("ryzyko_1proc", [min(0.01 / t["stop_odl"], 1.0) for t in trs]),
                        ("odwrotnie_do_zmiennosci", [min(0.01 / t["vol"], 1.0) for t in trs])):
        eq, dd = krzywa(trs, wagi)
        out[nazwa] = {"wynik_koncowy_proc": round(100 * (eq - 1), 1), "najwiekszy_spadek_proc": round(100 * dd, 1),
                      "srednia_waga_proc": round(100 * st.fmean(wagi), 1), "wynik_do_spadku": round((eq - 1) / -dd, 2) if dd < 0 else None}
    return out


def t4(D):
    return {"stop_2ATR_baza": opis(wszystkie(D)), "bez_stopu": opis(wszystkie(D, stop_x=None)),
            "ciasny_stop_1ATR": opis(wszystkie(D, stop_x=1.0)), "tylko_czas_20_dni": opis(wszystkie(D, stop_x=None, cel_x=None, maks=20, wlasne_wyjscie=False))}


def t5(trs, n=10000):
    random.seed(7)
    r = [t["r"] for t in trs]
    serie, dds = [], []
    for _ in range(n):
        random.shuffle(r)
        s = m = 0
        for x in r:
            s = s + 1 if x <= 0 else 0; m = max(m, s)
        serie.append(m)
        eq, sz, dd = 1.0, 1.0, 0.0
        for x in r:
            eq *= 1 + 0.1 * x; sz = max(sz, eq); dd = min(dd, eq / sz - 1)
        dds.append(dd)
    serie.sort(); dds.sort()
    return {"najdluzsza_seria_strat_mediana": serie[n // 2], "najdluzsza_seria_strat_95proc": serie[int(n * 0.95)],
            "najwiekszy_spadek_mediana_proc": round(100 * dds[n // 2], 1), "najwiekszy_spadek_5proc_najgorszych": round(100 * dds[int(n * 0.05)], 1)}


def t6(D, trs):
    f = wszystkie(D, filtr=True)
    rf, ra = [t["r"] for t in f], [t["r"] for t in trs]
    roznica = st.fmean(rf) - st.fmean(ra)
    se = math.sqrt(st.variance(rf) / len(rf) + st.variance(ra) / len(ra))
    w = {"wszystkie": opis(trs), "nad_SMA200": opis(f), "roznica_proc": round(100 * roznica, 3), "t_roznicy": round(roznica / se, 2)}
    w["zaliczony"] = roznica > 0 and roznica / se > T_PROG
    return w


def t7(trs):
    def n(xs):
        m = st.fmean(xs)
        return round((2 * st.stdev(xs) / abs(m)) ** 2) if m else None
    out = {"trend_SMA20_50": n([t["r"] for t in trs])}
    p = os.path.join(ROOT, "lab", "historia.json")
    if os.path.exists(p):
        h = json.load(open(p))
        for k, v in h["pomysl_typ_rynek"].items():
            if v["transakcji"] > 30 and v["t"] and k.split(" | ")[1] == "kupno":
                m = v["srednio_proc"]; sd = abs(m) * math.sqrt(v["transakcji"]) / abs(v["t"])
                out[k] = round((2 * sd / abs(m)) ** 2) if m else None
    return out


def main():
    D = {s: r for s, r in json.load(gzip.open(os.path.join(ROOT, "wykresy_yt", "ohlcv.json.gz"), "rt")).items() if len(r) > 300}
    w1, trs = t1(D)
    wyn = {"T1": w1, "T2": t2(), "T3": t3(trs), "T4": t4(D), "T5": t5(trs), "T6": t6(D, trs), "T7": t7(trs)}
    json.dump(wyn, open(os.path.join(HERE, "wynik.json"), "w"), ensure_ascii=False, indent=1)
    for k, v in wyn.items():
        print(k, json.dumps(v, ensure_ascii=False)[:1500])


if __name__ == "__main__":
    main()
