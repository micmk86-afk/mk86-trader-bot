"""Fewer trades, lower costs: 1-hour variants of etf5m and krypto24 (rule: mniej_kosztow/REGULA.md)."""
import datetime as dt
import json
import math
import os
import statistics as st
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
import etf5m
import krypto24

NY, UTC = etf5m.NY, krypto24.UTC


def godzinowe(b, rynek):
    """5-minute bars -> 1-hour bars grouped from the session start; each bar keeps (day, minutes from start at its close)."""
    grupy = {}
    for x in b:
        t = dt.datetime.fromtimestamp(x[0], NY if rynek == "etf" else UTC)
        start = t.replace(hour=9, minute=30, second=0) if rynek == "etf" else t.replace(hour=0, minute=0, second=0)
        k = (t.date(), int((t - start).total_seconds() // 3600))
        grupy.setdefault(k, []).append(x)
    out = []
    for (d, h), xs in sorted(grupy.items()):
        if h < 0:
            continue
        t0 = dt.datetime.fromtimestamp(xs[0][0], NY if rynek == "etf" else UTC)
        start = t0.replace(hour=9, minute=30, second=0) if rynek == "etf" else t0.replace(hour=0, minute=0, second=0)
        koniec_min = int((dt.datetime.fromtimestamp(xs[-1][0], start.tzinfo) - start).total_seconds() // 60) + 5
        out.append({"dzien": d, "min": koniec_min, "o": xs[0][1], "h": max(x[2] for x in xs), "l": min(x[3] for x in xs),
                    "c": xs[-1][4], "v": sum(x[5] for x in xs)})
    return out


def symuluj(serie, rynek, wariant):
    stop, cel = (0.008, 0.016) if rynek == "etf" else (0.016, 0.032)
    koszt = etf5m.KOSZT if rynek == "etf" else krypto24.KOSZT
    maxw = 3 if wariant == "C" else 20
    ostatnie_wejscie = 360 if rynek == "etf" else 23 * 60
    sygn = {}
    for s, b in serie.items():
        c = [x["c"] for x in b]
        e9, e21, e50 = etf5m._ema(c, 9), etf5m._ema(c, 21), etf5m._ema(c, 50)
        pv = vv = 0.0
        for i, x in enumerate(b):
            if i == 0 or b[i - 1]["dzien"] != x["dzien"]:
                pv = vv = 0.0
            tp = (x["h"] + x["l"] + x["c"]) / 3
            pv += tp * x["v"]; vv += x["v"]
            vwap = pv / vv if vv else x["c"]
            if i < 60:
                continue
            ostatnia = i + 1 >= len(b) or b[i + 1]["dzien"] != x["dzien"]
            sygn.setdefault(x["dzien"], {}).setdefault(s, []).append({
                **x, "ostatnia": ostatnia,
                "up": e9[i - 1] <= e21[i - 1] and e9[i] > e21[i], "dn": e9[i - 1] >= e21[i - 1] and e9[i] < e21[i],
                "nad_vwap": x["c"] > vwap, "pod_vwap": x["c"] < vwap, "nad_e50": x["c"] > e50[i], "pod_e50": x["c"] < e50[i]})
    po_dniu = {}
    for d in sorted(sygn):
        kroki = sorted({x["min"] for v in sygn[d].values() for x in v})
        ix = {s: {x["min"]: x for x in v} for s, v in sygn[d].items()}
        otw, tr, w = {}, [], 0
        for m in kroki:
            for s in list(otw):
                x = ix[s].get(m)
                if not x:
                    continue
                p, k, wyj = otw[s], otw[s]["k"], None
                if k == 1:
                    if x["l"] <= p["e"] * (1 - stop): wyj = p["e"] * (1 - stop)
                    elif x["h"] >= p["e"] * (1 + cel): wyj = p["e"] * (1 + cel)
                else:
                    if x["h"] >= p["e"] * (1 + stop): wyj = p["e"] * (1 + stop)
                    elif x["l"] <= p["e"] * (1 - cel): wyj = p["e"] * (1 - cel)
                if wyj is None and ((k == 1 and x["dn"]) or (k == -1 and x["up"]) or x["ostatnia"]):
                    wyj = x["c"]
                if wyj is not None:
                    tr.append(k * (wyj / p["e"] - 1) - 2 * koszt)
                    del otw[s]
            for s, v in ix.items():
                x = v.get(m)
                if not x or s in otw or w >= maxw or x["ostatnia"] or not (30 <= m <= ostatnie_wejscie):
                    continue
                k = 1 if (x["up"] and x["nad_vwap"]) else -1 if (x["dn"] and x["pod_vwap"]) else 0
                if wariant in ("B", "C") and ((k == 1 and not x["nad_e50"]) or (k == -1 and not x["pod_e50"])):
                    k = 0
                if k:
                    otw[s] = {"k": k, "e": x["c"]}; w += 1
        po_dniu[d] = tr
    return po_dniu, koszt


def ocena(po_dniu, koszt):
    dni = sorted(po_dniu)
    wsz = [x for d in dni for x in po_dniu[d]]
    if len(wsz) < 10:
        return {"transakcji": len(wsz), "zaliczony": False}
    pol = len(dni) // 2
    a = [x for d in dni[:pol] for x in po_dniu[d]]; b = [x for d in dni[pol:] for x in po_dniu[d]]
    sr = st.fmean(wsz); t = sr / (st.stdev(wsz) / math.sqrt(len(wsz)))
    r = {"dni": len(dni), "transakcji": len(wsz), "na_dzien": round(len(wsz) / len(dni), 1), "netto_proc": round(100 * sr, 3),
         "brutto_proc": round(100 * (sr + 2 * koszt), 3), "t": round(t, 2), "trafnosc": round(100 * sum(x > 0 for x in wsz) / len(wsz)),
         "pol1": round(100 * st.fmean(a), 3) if a else None, "pol2": round(100 * st.fmean(b), 3) if b else None,
         "suma_usd_po_1000": round(1000 * sum(wsz), 2)}
    r["zaliczony"] = sr > 0 and t > 2.64 and bool(a) and bool(b) and st.fmean(a) > 0 and st.fmean(b) > 0
    return r


def main():
    sesje = etf5m.wczytaj_archiwum()
    etf = {}
    for d in sorted(sesje):
        for s, b in sesje[d].items():
            etf.setdefault(s, []).extend(b)
    kr = {s: krypto24.pobierz(s, "60d") for s in krypto24.MONETY}
    wyn = {}
    for rynek, dane in (("etf", etf), ("krypto", kr)):
        serie = {s: godzinowe(sorted(b), rynek) for s, b in dane.items()}
        for war in "ABC":
            wyn["%s_%s" % (rynek, war)] = ocena(*symuluj(serie, rynek, war))
            print(rynek, war, wyn["%s_%s" % (rynek, war)])
    json.dump(wyn, open(os.path.join(HERE, "wynik.json"), "w"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
