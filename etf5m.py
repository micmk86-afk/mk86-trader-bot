"""Paper ETF trader on 5-minute bars (rule: etf5m/REGULA.md). Paper only: no real orders.

  python3 etf5m.py test    backtest on the data-5m archive, writes etf5m/wynik.json
  python3 etf5m.py live    today's session from Yahoo, writes paper/etf5m.json; after the close one Telegram summary
"""
import datetime as dt
import glob
import gzip
import json
import math
import os
import statistics as st
import sys
import time
from zoneinfo import ZoneInfo

HERE = os.path.dirname(os.path.abspath(__file__))
LEDGER = os.path.join(HERE, "paper", "etf5m.json")
NY = ZoneInfo("America/New_York")
ETFS = "SPY QQQ IWM DIA XLK XLF XLE XLV XLI XLY XLP XLU GLD SLV EEM EFA HYG".split()
STOP, CEL, KOSZT, NA_TRANS, MAX_WEJSC = 0.004, 0.008, 0.0003, 1000.0, 20


def _ema(xs, n):
    k, out, e = 2 / (n + 1), [], None
    for x in xs:
        e = x if e is None else e + k * (x - e)
        out.append(e)
    return out


def dzien(bary):
    """bary: {sym: [(ts, o, h, l, c, v), ...]} of one session, closed bars only. Returns the list of trades."""
    sygn = {}
    for s, b in bary.items():
        if len(b) < 22:
            continue
        c = [x[4] for x in b]
        e9, e21 = _ema(c, 9), _ema(c, 21)
        pv = vv = 0.0
        vwap = []
        for x in b:
            tp = (x[2] + x[3] + x[4]) / 3
            pv += tp * x[5]; vv += x[5]
            vwap.append(pv / vv if vv else x[4])
        for i in range(21, len(b)):
            up = e9[i - 1] <= e21[i - 1] and e9[i] > e21[i]
            dn = e9[i - 1] >= e21[i - 1] and e9[i] < e21[i]
            sygn[(s, b[i][0])] = (up, dn, c[i] > vwap[i], c[i] < vwap[i])
    czasy = sorted({x[0] for b in bary.values() for x in b})
    idx = {s: {x[0]: x for x in b} for s, b in bary.items()}
    otwarte, trans, wejsc = {}, [], 0
    for ts in czasy:
        t = dt.datetime.fromtimestamp(ts, NY)
        hm = t.hour * 60 + t.minute          # bar start; it closes 5 minutes later
        for s in list(otwarte):
            x = idx[s].get(ts)
            if not x:
                continue
            p = otwarte[s]
            kier = p["kier"]
            wyj = None
            if kier == 1:
                if x[3] <= p["wejscie"] * (1 - STOP): wyj = (p["wejscie"] * (1 - STOP), "stop")
                elif x[2] >= p["wejscie"] * (1 + CEL): wyj = (p["wejscie"] * (1 + CEL), "cel")
            else:
                if x[2] >= p["wejscie"] * (1 + STOP): wyj = (p["wejscie"] * (1 + STOP), "stop")
                elif x[3] <= p["wejscie"] * (1 - CEL): wyj = (p["wejscie"] * (1 - CEL), "cel")
            g = sygn.get((s, ts))
            if not wyj and g and ((kier == 1 and g[1]) or (kier == -1 and g[0])):
                wyj = (x[4], "przeciecie")
            if not wyj and hm + 5 >= 15 * 60 + 50:
                wyj = (x[4], "koniec sesji")
            if wyj:
                r = kier * (wyj[0] / p["wejscie"] - 1) - 2 * KOSZT
                trans.append({"etf": s, "kierunek": "kup" if kier == 1 else "short", "wejscie_czas": p["czas"],
                              "wyjscie_czas": t.strftime("%H:%M"), "wejscie": round(p["wejscie"], 4), "wyjscie": round(wyj[0], 4),
                              "powod": wyj[1], "wynik_proc": round(100 * r, 3), "wynik_usd": round(NA_TRANS * r, 2)})
                del otwarte[s]
        if not (10 * 60 <= hm + 5 <= 15 * 60 + 30):
            continue
        for s in ETFS:
            g = sygn.get((s, ts))
            if not g or s in otwarte or wejsc >= MAX_WEJSC:
                continue
            kier = 1 if (g[0] and g[2]) else -1 if (g[1] and g[3]) else 0
            if kier:
                otwarte[s] = {"kier": kier, "wejscie": idx[s][ts][4], "czas": (t + dt.timedelta(minutes=5)).strftime("%H:%M")}
                wejsc += 1
    return trans, otwarte


def zamknij_otwarte(bary, otwarte):
    """Short sessions (e.g. 24 Dec, closing at 13:00): positions still open after the close are closed at their last price."""
    out = []
    for s, p in otwarte.items():
        if not bary.get(s):
            continue
        x = bary[s][-1]
        r = p["kier"] * (x[4] / p["wejscie"] - 1) - 2 * KOSZT
        out.append({"etf": s, "kierunek": "kup" if p["kier"] == 1 else "short", "wejscie_czas": p["czas"],
                    "wyjscie_czas": (dt.datetime.fromtimestamp(x[0], NY) + dt.timedelta(minutes=5)).strftime("%H:%M"),
                    "wejscie": round(p["wejscie"], 4), "wyjscie": round(x[4], 4), "powod": "koniec krótszej sesji",
                    "wynik_proc": round(100 * r, 3), "wynik_usd": round(NA_TRANS * r, 2)})
    return out


def wczytaj_archiwum():
    sesje = {}
    for f in sorted(glob.glob(os.path.join(HERE, "data-5m", "*.csv.gz"))):
        b = {}
        with gzip.open(f, "rt") as fh:
            next(fh)
            for line in fh:
                p = line.rstrip().split(",")
                if p[0] in ETFS:
                    try:
                        b.setdefault(p[0], []).append((int(p[1]), *map(float, p[2:7])))
                    except ValueError:
                        continue
        sesje[os.path.basename(f)[:10]] = {s: sorted(v) for s, v in b.items()}
    return sesje


def test():
    sesje = wczytaj_archiwum()
    dni = sorted(sesje)
    wszystkie, po_dniu = [], {}
    for d in dni:
        tr, _ = dzien(sesje[d])
        po_dniu[d] = tr
        wszystkie += [x["wynik_proc"] for x in tr]
    pol = len(dni) // 2
    a = [x["wynik_proc"] for d in dni[:pol] for x in po_dniu[d]]
    b = [x["wynik_proc"] for d in dni[pol:] for x in po_dniu[d]]
    sr = st.fmean(wszystkie)
    t = sr / (st.stdev(wszystkie) / math.sqrt(len(wszystkie)))
    dzienne = [sum(x["wynik_usd"] for x in po_dniu[d]) for d in dni]
    pod = {"sesji": len(dni), "transakcji": len(wszystkie), "sredni_wynik_proc": round(sr, 4), "t_stat": round(t, 2),
           "trafnosc_proc": round(100 * sum(x > 0 for x in wszystkie) / len(wszystkie)),
           "srednia_1_polowa": round(st.fmean(a), 4), "srednia_2_polowa": round(st.fmean(b), 4),
           "suma_usd": round(sum(dzienne), 2), "dni_na_plusie": sum(x > 0 for x in dzienne),
           "najgorszy_dzien_usd": round(min(dzienne), 2), "najlepszy_dzien_usd": round(max(dzienne), 2),
           "long_sredni_proc": round(st.fmean([x["wynik_proc"] for d in dni for x in po_dniu[d] if x["kierunek"] == "kup"]), 4),
           "short_sredni_proc": round(st.fmean([x["wynik_proc"] for d in dni for x in po_dniu[d] if x["kierunek"] == "short"]), 4)}
    pod["zaliczona"] = sr > 0 and t > 2 and pod["srednia_1_polowa"] > 0 and pod["srednia_2_polowa"] > 0
    json.dump({"podsumowanie": pod, "dni": {d: round(v, 2) for d, v in zip(dni, dzienne)}},
              open(os.path.join(HERE, "etf5m", "wynik.json"), "w"), ensure_ascii=False, indent=1)
    print(pod)
    return pod


def _pobierz(sym):
    import paper
    r = paper.chart(sym, "1d", "5m")
    q = r["indicators"]["quote"][0]
    teraz = time.time()
    out = []
    for i, ts in enumerate(r.get("timestamp") or []):
        v = [q[k][i] for k in ("open", "high", "low", "close", "volume")]
        if None in v or ts + 300 > teraz:      # skip gaps and the bar still forming
            continue
        out.append((ts, *map(float, v)))
    return out


def podsumowanie_tekst(d, tr, otw):
    if not tr:
        return "📊 <b>ETF 5-min (papier) %s</b>: dziś bez transakcji." % d
    usd = sum(x["wynik_usd"] for x in tr)
    plus = sum(x["wynik_usd"] > 0 for x in tr)
    lin = ["📊 <b>ETF 5-min (papier) %s</b>: %d transakcji, %d na plus, wynik %+.2f USD (na 1000 USD każda, po kosztach)"
           % (d, len(tr), plus, usd)]
    for x in tr:
        lin.append("%s %s %s→%s %+.2f%% (%s)" % (x["etf"], x["kierunek"], x["wejscie_czas"], x["wyjscie_czas"], x["wynik_proc"], x["powod"]))
    return "\n".join(lin[:25])


def live():
    teraz = dt.datetime.now(NY)
    if teraz.weekday() >= 5 or not (9 * 60 + 35 <= teraz.hour * 60 + teraz.minute <= 17 * 60):
        return
    d = teraz.date().isoformat()
    bary = {}
    for s in ETFS:
        try:
            b = _pobierz(s)
        except Exception:
            continue
        if b and dt.datetime.fromtimestamp(b[-1][0], NY).date().isoformat() == d:
            bary[s] = b
    if not bary:
        return
    tr, otw = dzien(bary)
    if teraz.hour * 60 + teraz.minute >= 16 * 60 + 5 and otw:
        tr, otw = tr + zamknij_otwarte(bary, otw), {}
    led = json.load(open(LEDGER)) if os.path.exists(LEDGER) else {"dni": {}, "wyslane": []}
    led["dni"][d] = {"transakcje": tr, "otwarte": {s: {"kierunek": "kup" if p["kier"] == 1 else "short", "wejscie": p["wejscie"], "czas": p["czas"]}
                                                    for s, p in otw.items()},
                     "wynik_usd": round(sum(x["wynik_usd"] for x in tr), 2)}
    led["razem_usd"] = round(sum(v["wynik_usd"] for v in led["dni"].values()), 2)
    led["transakcji_razem"] = sum(len(v["transakcje"]) for v in led["dni"].values())
    if teraz.hour * 60 + teraz.minute >= 16 * 60 + 5 and d not in led["wyslane"]:
        import notify
        notify.send(podsumowanie_tekst(d, tr, otw) + "\nRazem od startu: %+.2f USD z %d transakcji." % (led["razem_usd"], led["transakcji_razem"]),
                    html=True)
        led["wyslane"].append(d)
    os.makedirs(os.path.dirname(LEDGER), exist_ok=True)
    json.dump(led, open(LEDGER, "w"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    {"test": test, "live": live}[sys.argv[1] if len(sys.argv) > 1 else "live"]()
