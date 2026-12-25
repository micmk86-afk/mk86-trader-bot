"""6 plan and risk tests (rule: plan6/REGULA.md). The IKE split is not changed: this only measures."""
import gzip
import importlib.util
import json
import math
import os
import statistics as st
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
_s = importlib.util.spec_from_file_location("s2", os.path.join(ROOT, "ike_historia", "symulacja2.py"))
s2 = importlib.util.module_from_spec(_s); _s.loader.exec_module(s2)
W = {"VWCE": .25, "TBSP": .35, "XEON": .40}
OKNO, MIES, WPLATA = 1260, 21, 500.0
T_PROG = 2.64


def tstat(xs):
    return st.fmean(xs) / (st.stdev(xs) / math.sqrt(len(xs))) if len(xs) > 2 and st.stdev(xs) > 0 else 0.0


def sygnal_12m(rows):
    """For each day: is VWCE's 12-month (252-day) return below zero, checked at month steps (from the window's start)."""
    ceny = [1.0]
    for r in rows:
        ceny.append(ceny[-1] * (1 + r["VWCE"]))
    return [i >= 252 and ceny[i] / ceny[i - 252] - 1 < 0 for i in range(len(rows))]


def okno(rows, start, tryb="miesiac", filtr=None, lump=False):
    """One 5-year window from day `start`. tryb: rebalancing ('nigdy', 'miesiac', 'rok', 'pasmo').
    Returns (end value, max drawdown of the unit value)."""
    if lump:
        wart = {k: 30000.0 * w for k, w in W.items()}
        gotowka = 0.0
    else:
        wart = {k: 0.0 for k in W}
        gotowka = 0.0
    jedn, szczyt, dd = 1.0, 1.0, 0.0
    poza = False
    for d in range(OKNO):
        i = start + d
        r = rows[i]
        if d % MIES == 0:
            if filtr is not None:
                poza = filtr[i]
            if not lump:
                for k, w in W.items():
                    wart[k] += WPLATA * w
            cel = dict(W)
            if poza:
                cel = {"VWCE": 0.0, "TBSP": W["TBSP"], "XEON": W["XEON"] + W["VWCE"]}
            suma = sum(wart.values())
            if tryb == "miesiac" or (tryb == "rok" and d % 252 == 0) or filtr is not None:
                wart = {k: suma * cel[k] for k in W}
            elif tryb == "pasmo" and suma > 0 and any(abs(wart[k] / suma - cel[k]) > 0.05 for k in W):
                wart = {k: suma * cel[k] for k in W}
        przed = sum(wart.values()) + gotowka
        for k in W:
            wart[k] *= 1 + r[k]
        po = sum(wart.values()) + gotowka
        if przed > 0:
            jedn *= po / przed
            szczyt = max(szczyt, jedn); dd = min(dd, jedn / szczyt - 1)
    return sum(wart.values()) + gotowka, dd


def opis_okien(rows, **kw):
    starty = range(0, len(rows) - OKNO, MIES)
    w = [okno(rows, s, **kw) for s in starty]
    konce = [x[0] for x in w]
    return {"okien": len(w), "mediana_zl": round(st.median(konce)), "najgorszy_zl": round(min(konce)),
            "okien_ze_spadkiem_ponad_10proc": round(100 * sum(x[1] < -0.10 for x in w) / len(w), 1),
            "najwiekszy_spadek_proc": round(100 * min(x[1] for x in w), 1)}, konce


def t1(rows):
    bez, kb = opis_okien(rows)
    z, kz = opis_okien(rows, filtr=sygnal_12m(rows))
    w = {"bez_filtra": bez, "z_filtrem": z,
         "mediana_z_filtrem_do_bez_proc": round(100 * z["mediana_zl"] / bez["mediana_zl"], 1)}
    w["zaliczony"] = z["okien_ze_spadkiem_ponad_10proc"] < bez["okien_ze_spadkiem_ponad_10proc"] and z["mediana_zl"] >= 0.99 * bez["mediana_zl"]
    return w


def t2(rows):
    return {tryb: opis_okien(rows, tryb=tryb)[0] for tryb in ("nigdy", "miesiac", "rok", "pasmo")}


def t3(rows):
    starty = list(range(0, len(rows) - OKNO, MIES))
    # monthly: 500 zł a month into the split; the money not yet paid in is held in XEON (it exists as a lump in the comparison)
    roznice, wygrane, l_konce, m_konce = [], 0, [], []
    for s in starty:
        l, _ = okno(rows, s, lump=True)
        m, _ = okno(rows, s)
        czek = 0.0
        for d in range(OKNO):            # the cash that waits: 30 000 minus what was paid in so far, earning XEON
            if d % MIES == 0:
                czek = max(30000.0 - WPLATA * (d // MIES + 1), 0)
            czek_po = czek * (1 + rows[s + d]["XEON"])
            m += czek_po - czek if czek > 0 else 0
        roznice.append(l - m); wygrane += l > m; l_konce.append(l); m_konce.append(m)
    return {"okien": len(starty), "calosc_od_razu_wygrywa_proc": round(100 * wygrane / len(starty), 1),
            "mediana_roznicy_zl": round(st.median(roznice)), "najgorszy_calosc_zl": round(min(l_konce)), "najgorszy_co_miesiac_zl": round(min(m_konce)),
            "uwaga": "wpłaty co miesiąc tylko przez 60 miesięcy; całość od razu zakłada, że 30 000 zł jest dostępne na starcie"}


def staty_dzienne(r, roczne=252):
    eq, sz, dd = 1.0, 1.0, 0.0
    for x in r:
        eq *= 1 + x; sz = max(sz, eq); dd = min(dd, eq / sz - 1)
    lat = len(r) / roczne
    return {"cagr_proc": round(100 * (eq ** (1 / lat) - 1), 2), "sharpe": round(st.fmean(r) / st.stdev(r) * math.sqrt(roczne), 2),
            "najwiekszy_spadek_proc": round(100 * dd, 1)}


def t4():
    D = json.load(gzip.open(os.path.join(ROOT, "wykresy_yt", "ohlcv.json.gz"), "rt"))
    out = {}
    for sym in ("SPY", "QQQ", "IWM"):
        rows = D[sym]
        c = [x[4] for x in rows]; d = [x[0] for x in rows]
        r = [c[i] / c[i - 1] - 1 for i in range(1, len(c))]
        strat, hold, dni, w_prev = [], [], [], 1.0
        for i in range(21, len(r)):
            vol = st.pstdev(r[i - 20:i]) * math.sqrt(252)
            w = min(1.0, 0.15 / vol) if vol > 0 else 1.0
            strat.append(w * r[i] - 0.0002 * abs(w - w_prev)); w_prev = w
            hold.append(r[i]); dni.append(d[i + 1])
        pol = next(k for k, x in enumerate(dni) if x >= "2015")
        out[sym] = {nazwa: {"zmiennosc_15proc": staty_dzienne(strat[sl]), "trzymanie": staty_dzienne(hold[sl])}
                    for nazwa, sl in (("caly", slice(None)), ("2005_2014", slice(None, pol)), ("2015_2025", slice(pol, None)))}
    s = out["SPY"]
    out["zaliczony"] = all(s[k]["zmiennosc_15proc"]["sharpe"] > s[k]["trzymanie"]["sharpe"] and
                           s[k]["zmiennosc_15proc"]["najwiekszy_spadek_proc"] > s[k]["trzymanie"]["najwiekszy_spadek_proc"]
                           for k in ("2005_2014", "2015_2025"))
    return out


def miesieczne(sym):
    u = "https://query1.finance.yahoo.com/v8/finance/chart/%s?period1=820454400&period2=1767225600&interval=1mo" % sym
    with urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=30) as f:
        r = json.loads(f.read())["chart"]["result"][0]
    import datetime as dt
    return {dt.datetime.utcfromtimestamp(ts).strftime("%Y-%m"): p for ts, p in zip(r["timestamp"], r["indicators"]["adjclose"][0]["adjclose"]) if p}


def t5():
    kraje = "EWJ EWG EWU EWQ EWI EWP EWC EWA EWH EWS EWD EWL EWN EWK EWO EWZ EWW EWT EWY".split()
    P = {}
    for k in kraje:
        try:
            P[k] = miesieczne(k)
        except Exception:
            pass
    lata, przewagi, log = range(2007, 2026), [], []
    for y in lata:
        koniec_prev, koniec = "%d-12" % (y - 1), "%d-12" % y
        tanie = []
        for k, p in P.items():
            hist = [p[m] for m in p if "%d-01" % (y - 10) <= m <= koniec_prev]
            if len(hist) >= 110 and koniec_prev in p and koniec in p:
                tanie.append((p[koniec_prev] / st.fmean(hist), k))
        if len(tanie) < 8:
            continue
        tanie.sort()
        zw = {k: P[k][koniec] / P[k][koniec_prev] - 1 for _, k in tanie}
        top = st.fmean(zw[k] for _, k in tanie[:3]); wsz = st.fmean(zw.values())
        przewagi.append(top - wsz)
        log.append({"rok": y, "kupione": [k for _, k in tanie[:3]], "top3_proc": round(100 * top, 1), "wszystkie_proc": round(100 * wsz, 1)})
    w = {"lat": len(przewagi), "srednia_przewaga_pkt": round(100 * st.fmean(przewagi), 2), "t": round(tstat(przewagi), 2),
         "lat_lepszych": sum(x > 0 for x in przewagi), "lata": log}
    w["zaliczony"] = w["srednia_przewaga_pkt"] > 0 and w["t"] > T_PROG and w["lat_lepszych"] > len(przewagi) / 2
    return w


def t6():
    m = json.load(open(os.path.join(ROOT, "gpw", "wig_miesieczny.json")))["miesiace"]
    mies = sorted(m)
    out = {}
    for nazwa, od, do in (("1992_2004", "1992-01", "2004-12"), ("2005_2025", "2005-01", "2025-12")):
        rs, rf = [], []
        for i in range(12, len(mies) - 1):
            if not (od <= mies[i + 1] <= do):
                continue
            r = m[mies[i + 1]] / m[mies[i]] - 1
            rs.append(r); rf.append(r if m[mies[i]] / m[mies[i - 12]] - 1 > 0 else 0.0)
        out[nazwa] = {"trzymanie": staty_dzienne(rs, 12), "filtr_12m": staty_dzienne(rf, 12)}
    out["zaliczony"] = all(out[k]["filtr_12m"]["najwiekszy_spadek_proc"] > out[k]["trzymanie"]["najwiekszy_spadek_proc"] for k in ("1992_2004", "2005_2025"))
    return out


def main():
    rows = s2.dane()
    wyn = {"T1": t1(rows), "T2": t2(rows), "T3": t3(rows), "T4": t4(), "T5": t5(), "T6": t6()}
    json.dump(wyn, open(os.path.join(HERE, "wynik.json"), "w"), ensure_ascii=False, indent=1)
    for k, v in wyn.items():
        print(k, json.dumps(v, ensure_ascii=False)[:1200])


if __name__ == "__main__":
    main()
