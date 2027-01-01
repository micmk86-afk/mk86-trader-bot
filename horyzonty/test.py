"""Holding-horizon test (H1) and defensive stocks on AI selloff days (H2). Rules: REGULA.md. Not investment advice."""
import datetime as dt, json, math, os, statistics as st, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import ochrona, koszty, moc

KOSZT = koszty.RUNDA_CFD_USD   # 1.73%, the same as when the test was run
HERE = os.path.dirname(os.path.abspath(__file__))


def seria(sym, rng, interval):
    r = ochrona.yahoo(sym, rng, interval)
    q = r["indicators"]["quote"][0]["close"]
    return [(dt.datetime.utcfromtimestamp(t), c) for t, c in zip(r["timestamp"], q) if c]


def staty(wyn):
    if len(wyn) < 3:
        return None
    m = st.fmean(wyn); s = st.stdev(wyn)
    return {"n": len(wyn), "srednio_proc": round(100 * m, 2), "na_plus_proc": round(100 * sum(w > 0 for w in wyn) / len(wyn)),
            "t": round(m / (s / math.sqrt(len(wyn))), 2) if s else 0.0, "dziala": bool(m > 0 and s and m / (s / math.sqrt(len(wyn))) > 2.9),
            "werdykt": moc.werdykt(len(wyn), m, s)[1]}


def kroki(ser, k):
    return [ser[i + k][1] / ser[i][1] - 1 - KOSZT for i in range(0, len(ser) - k, k)]


def h1():
    wynik = {}
    for sym in ("SPY", "QQQ", "GLD", "BTC-USD", "EURUSD=X"):
        godz = seria(sym, "730d", "1h"); dz = seria(sym, "20y", "1d")
        dz = [x for x in dz if x[0].year >= 2005]
        krypto = sym == "BTC-USD"
        weekend = []
        for i in range(1, len(dz)):
            a, b = dz[i - 1], dz[i]
            if a[0].weekday() == 4 and b[0].weekday() == 0:
                weekend.append(b[1] / a[1] - 1 - KOSZT)
        wynik[sym] = {"1 godzina": staty(kroki(godz, 1)), "1 dzień": staty(kroki(dz, 1)),
                      "weekend": staty(weekend) if not krypto else staty([dz[i + 3][1] / dz[i][1] - 1 - KOSZT for i in range(len(dz) - 3) if dz[i][0].weekday() == 4]),
                      "1 miesiąc": staty(kroki(dz, 30 if krypto else 21)), "1 rok": staty(kroki(dz, 365 if krypto else 252))}
    return wynik


def h2():
    ser = {s: dict((d.date(), c) for d, c in seria(s, "20y", "1d") if d.year >= 2010) for s in ("QQQ", "NVDA", "KO", "NSRGY", "NKE")}
    dni = sorted(set.intersection(*(set(v) for v in ser.values())))
    zw = {s: [ser[s][dni[i]] / ser[s][dni[i - 1]] - 1 for i in range(1, len(dni))] for s in ser}
    q = zw["QQQ"]; vq = st.pvariance(q); mq = st.fmean(q)
    spadki = [i for i, r in enumerate(q) if r <= -0.02]
    wynik = {"dni_spadku_qqq": len(spadki)}
    for s in ("KO", "NSRGY", "NKE", "NVDA"):
        r = zw[s]; mr = st.fmean(r)
        beta = sum((a - mq) * (b - mr) for a, b in zip(q, r)) / len(q) / vq
        sr = st.fmean(r[i] for i in spadki)
        od23 = [d for d in dni if d >= dt.date(2023, 1, 3)]
        wynik[s] = {"w_dni_spadku_proc": round(100 * sr, 2), "beta": round(beta, 2), "chroni": bool(sr > -0.005 and beta < 0.5),
                    "od_2023_proc": round(100 * (ser[s][od23[-1]] / ser[s][od23[0]] - 1))}
    okresy = {"2020 (covid)": (dt.date(2020, 2, 19), dt.date(2020, 3, 16)), "2022 (stopy)": (dt.date(2021, 11, 19), dt.date(2022, 12, 28))}
    # largest QQQ drawdown after 2023
    po = [d for d in dni if d >= dt.date(2023, 1, 1)]
    szczyt, best, para = po[0], 0, None
    for d in po:
        if ser["QQQ"][d] > ser["QQQ"][szczyt]:
            szczyt = d
        dd = ser["QQQ"][d] / ser["QQQ"][szczyt] - 1
        if dd < best:
            best, para = dd, (szczyt, d)
    okresy["największy spadek po 2023"] = para
    wynik["okresy"] = {}
    for nazwa, (a, b) in okresy.items():
        a = min(dni, key=lambda d: abs((d - a).days)); b = min(dni, key=lambda d: abs((d - b).days))
        wynik["okresy"][nazwa] = {"od": str(a), "do": str(b), **{s: round(100 * (ser[s][b] / ser[s][a] - 1), 1) for s in ser}}
    return wynik


if __name__ == "__main__":
    w = {"h1": h1(), "h2": h2()}
    json.dump(w, open(os.path.join(HERE, "wynik.json"), "w"), ensure_ascii=False, indent=1)
    print(json.dumps(w, ensure_ascii=False, indent=1))
