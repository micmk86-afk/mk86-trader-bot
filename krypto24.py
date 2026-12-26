"""Paper crypto trader around the clock on 5-minute bars (rule: krypto24/REGULA.md). Paper only: no real orders.

  python3 krypto24.py test    backtest on the last ~60 days of Yahoo 5-minute bars, writes krypto24/wynik.json
  python3 krypto24.py live    today's UTC day and yesterday's, writes paper/krypto24.json; one Telegram summary of yesterday
"""
import datetime as dt
import json
import math
import os
import statistics as st
import sys
import time
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
LEDGER = os.path.join(HERE, "paper", "krypto24.json")
UTC = dt.timezone.utc
MONETY = "BTC ETH SOL XRP BNB ADA DOGE".split()
STOP, CEL, KOSZT, NA_TRANS, MAX_WEJSC, ROZGRZEWKA = 0.008, 0.016, 0.001, 1000.0, 20, 30


def _ema(xs, n):
    k, out, e = 2 / (n + 1), [], None
    for x in xs:
        e = x if e is None else e + k * (x - e)
        out.append(e)
    return out


def doba(bary, dzien):
    """bary: {coin: [(ts, o, h, l, c, v), ...]} sorted, may span several days. Simulates one UTC day (date `dzien`)."""
    start = int(dt.datetime.combine(dzien, dt.time(), UTC).timestamp())
    koniec = start + 86400
    sygn, idx = {}, {}
    for s, b in bary.items():
        przed = [x for x in b if x[0] < start][-ROZGRZEWKA:]
        dzis = [x for x in b if start <= x[0] < koniec]
        if len(przed) < 22 or not dzis:
            continue
        b2 = przed + dzis
        c = [x[4] for x in b2]
        e9, e21 = _ema(c, 9), _ema(c, 21)
        pv = vv = 0.0
        for i, x in enumerate(b2):
            if x[0] < start:
                continue
            tp = (x[2] + x[3] + x[4]) / 3
            pv += tp * x[5]; vv += x[5]
            vwap = pv / vv if vv else x[4]
            up = e9[i - 1] <= e21[i - 1] and e9[i] > e21[i]
            dn = e9[i - 1] >= e21[i - 1] and e9[i] < e21[i]
            sygn[(s, x[0])] = (up, dn, x[4] > vwap, x[4] < vwap)
        idx[s] = {x[0]: x for x in dzis}
    czasy = sorted({t for d in idx.values() for t in d})
    otwarte, trans, wejsc = {}, [], 0
    for ts in czasy:
        t = dt.datetime.fromtimestamp(ts, UTC)
        hm = t.hour * 60 + t.minute + 5          # minute of the day when this bar closes
        for s in list(otwarte):
            x = idx[s].get(ts)
            if not x:
                continue
            p, kier, wyj = otwarte[s], otwarte[s]["kier"], None
            if kier == 1:
                if x[3] <= p["wejscie"] * (1 - STOP): wyj = (p["wejscie"] * (1 - STOP), "stop")
                elif x[2] >= p["wejscie"] * (1 + CEL): wyj = (p["wejscie"] * (1 + CEL), "cel")
            else:
                if x[2] >= p["wejscie"] * (1 + STOP): wyj = (p["wejscie"] * (1 + STOP), "stop")
                elif x[3] <= p["wejscie"] * (1 - CEL): wyj = (p["wejscie"] * (1 - CEL), "cel")
            g = sygn.get((s, ts))
            if not wyj and g and ((kier == 1 and g[1]) or (kier == -1 and g[0])):
                wyj = (x[4], "przeciecie")
            if not wyj and hm >= 23 * 60 + 55:
                wyj = (x[4], "koniec doby")
            if wyj:
                r = kier * (wyj[0] / p["wejscie"] - 1) - 2 * KOSZT
                trans.append({"moneta": s, "kierunek": "kup" if kier == 1 else "short", "wejscie_czas": p["czas"],
                              "wyjscie_czas": (t + dt.timedelta(minutes=5)).strftime("%H:%M"), "wejscie": p["wejscie"],
                              "wyjscie": round(wyj[0], 6), "powod": wyj[1], "wynik_proc": round(100 * r, 3), "wynik_usd": round(NA_TRANS * r, 2)})
                del otwarte[s]
        if not (30 <= hm <= 23 * 60):
            continue
        for s in MONETY:
            g = sygn.get((s, ts))
            if not g or s in otwarte or wejsc >= MAX_WEJSC:
                continue
            kier = 1 if (g[0] and g[2]) else -1 if (g[1] and g[3]) else 0
            if kier:
                otwarte[s] = {"kier": kier, "wejscie": idx[s][ts][4], "czas": (t + dt.timedelta(minutes=5)).strftime("%H:%M")}
                wejsc += 1
    return trans, otwarte


def pobierz(sym, rng):
    u = "https://query1.finance.yahoo.com/v8/finance/chart/%s-USD?range=%s&interval=5m" % (sym, rng)
    with urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=30) as f:
        r = json.loads(f.read())["chart"]["result"][0]
    q = r["indicators"]["quote"][0]
    teraz, out = time.time(), []
    for i, ts in enumerate(r.get("timestamp") or []):
        v = [q[k][i] for k in ("open", "high", "low", "close", "volume")]
        if None in v or ts + 300 > teraz or ts % 300:      # gaps, the bar still forming, off-grid stamps
            continue
        out.append((ts, *map(float, v)))
    return out


def test():
    bary = {s: pobierz(s, "60d") for s in MONETY}
    pierwszy = max(min(x[0] for x in b) for b in bary.values())
    d0 = dt.datetime.fromtimestamp(pierwszy, UTC).date() + dt.timedelta(days=1)
    d1 = dt.datetime.now(UTC).date() - dt.timedelta(days=1)
    dni, po_dniu = [], {}
    d = d0
    while d <= d1:
        po_dniu[d.isoformat()], _ = doba(bary, d)
        dni.append(d.isoformat()); d += dt.timedelta(days=1)
    wsz = [x["wynik_proc"] for k in dni for x in po_dniu[k]]
    pol = len(dni) // 2
    a = [x["wynik_proc"] for k in dni[:pol] for x in po_dniu[k]]
    b = [x["wynik_proc"] for k in dni[pol:] for x in po_dniu[k]]
    sr = st.fmean(wsz); t = sr / (st.stdev(wsz) / math.sqrt(len(wsz)))
    dz = [sum(x["wynik_usd"] for x in po_dniu[k]) for k in dni]
    kier = lambda kk: [x["wynik_proc"] for k in dni for x in po_dniu[k] if x["kierunek"] == kk]
    pod = {"dni": len(dni), "od": dni[0], "do": dni[-1], "transakcji": len(wsz), "sredni_wynik_proc": round(sr, 4), "t_stat": round(t, 2),
           "trafnosc_proc": round(100 * sum(x > 0 for x in wsz) / len(wsz)), "srednia_1_polowa": round(st.fmean(a), 4),
           "srednia_2_polowa": round(st.fmean(b), 4), "suma_usd": round(sum(dz), 2), "dni_na_plusie": sum(x > 0 for x in dz),
           "najgorsza_doba_usd": round(min(dz), 2), "najlepsza_doba_usd": round(max(dz), 2),
           "long_sredni_proc": round(st.fmean(kier("kup")), 4), "short_sredni_proc": round(st.fmean(kier("short")), 4),
           "brutto_bez_kosztow_proc": round(sr + 200 * KOSZT, 4)}
    pod["zaliczona"] = sr > 0 and t > 2 and pod["srednia_1_polowa"] > 0 and pod["srednia_2_polowa"] > 0
    json.dump({"podsumowanie": pod, "doby_usd": dict(zip(dni, [round(x, 2) for x in dz]))},
              open(os.path.join(HERE, "krypto24", "wynik.json"), "w"), ensure_ascii=False, indent=1)
    print(pod)
    return pod


def tekst(d, tr, razem, n):
    if not tr:
        return "🪙 <b>Krypto 24h (papier) %s</b>: doba bez transakcji." % d
    usd = sum(x["wynik_usd"] for x in tr)
    lin = ["🪙 <b>Krypto 24h (papier) %s</b>: %d transakcji, %d na plus, wynik %+.2f USD (1000 USD każda, po kosztach)"
           % (d, len(tr), sum(x["wynik_usd"] > 0 for x in tr), usd)]
    lin += ["%s %s %s→%s %+.2f%% (%s)" % (x["moneta"], x["kierunek"], x["wejscie_czas"], x["wyjscie_czas"], x["wynik_proc"], x["powod"]) for x in tr[:20]]
    lin.append("Razem od startu: %+.2f USD z %d transakcji." % (razem, n))
    return "\n".join(lin)


START, KONIEC_TESTU = dt.date(2026, 12, 26), dt.date(2027, 3, 25)   # 90-day live check (krypto24/REGULA.md, dopisek)


def stan_testu(led, dzien):
    """Monthly checkpoint (26th) and the final live verdict after 90 days; '' on other days."""
    d = dt.date.fromisoformat(dzien)
    if d.day != 25 and d != KONIEC_TESTU:        # the summary of the 25th goes out on the morning of the 26th
        return ""
    doby = sorted(k for k in led["doby"] if START.isoformat() <= k <= min(dzien, KONIEC_TESTU.isoformat()))
    w = [x["wynik_proc"] for k in doby for x in led["doby"][k]["transakcje"]]
    if len(w) < 2:
        return ""
    sr = sum(w) / len(w); sd = (sum((x - sr) ** 2 for x in w) / (len(w) - 1)) ** 0.5; t = sr / (sd / len(w) ** 0.5) if sd else 0
    h = len(doby) // 2
    pol = [[x["wynik_proc"] for k in part for x in led["doby"][k]["transakcje"]] for part in (doby[:h], doby[h:])]
    pol_ok = all(p_ and sum(p_) / len(p_) > 0 for p_ in pol)
    ok = sr > 0 and t > 2 and pol_ok
    if d < KONIEC_TESTU:
        return ("\n📅 <b>Sprawdzian 90 dób – stan po %d dobach</b>: średnio %+.3f%% na transakcję, t = %.1f (%d transakcji). "
                "Werdykt 26.03.2027." % (len(doby), sr, t, len(w)))
    return ("\n🏁 <b>Werdykt krypto24 po 90 dobach na żywo: %s</b>\nŚrednio %+.3f%% na transakcję po kosztach, t = %.1f, %d transakcji, obie połowy na plus: %s.%s"
            % ("ZALICZONY" if ok else "NIEZALICZONY", sr, t, len(w), "tak" if pol_ok else "nie",
               "" if ok else " Trader przestaje wysyłać podsumowania; dane zostają w paper/krypto24.json."))


def live():
    bary = {}
    for s in MONETY:
        try:
            bary[s] = pobierz(s, "5d")
        except Exception:
            continue
    if not bary:
        return
    teraz = dt.datetime.now(UTC)
    led = json.load(open(LEDGER)) if os.path.exists(LEDGER) else {"doby": {}, "wyslane": []}
    for d in (teraz.date() - dt.timedelta(days=1), teraz.date()):
        if d.isoformat() < "2026-12-26":      # start of the paper run
            continue
        tr, otw = doba(bary, d)
        led["doby"][d.isoformat()] = {"transakcje": tr, "wynik_usd": round(sum(x["wynik_usd"] for x in tr), 2),
                                      "otwarte": {s: {"kierunek": "kup" if p["kier"] == 1 else "short", "wejscie": p["wejscie"], "czas": p["czas"]}
                                                  for s, p in otw.items()}}
    led["razem_usd"] = round(sum(v["wynik_usd"] for v in led["doby"].values()), 2)
    led["transakcji_razem"] = sum(len(v["transakcje"]) for v in led["doby"].values())
    wczoraj = (teraz.date() - dt.timedelta(days=1)).isoformat()
    if teraz.hour >= 7 and wczoraj in led["doby"] and wczoraj not in led["wyslane"]:   # 8:00 in Poland (winter)
        import notify
        if not led.get("wylaczony"):
            notify.send(tekst(wczoraj, led["doby"][wczoraj]["transakcje"], led["razem_usd"], led["transakcji_razem"]) + stan_testu(led, wczoraj), html=True)
        if wczoraj == KONIEC_TESTU.isoformat() and "NIEZALICZONY" in stan_testu(led, wczoraj):
            led["wylaczony"] = True
        led["wyslane"].append(wczoraj)
    os.makedirs(os.path.dirname(LEDGER), exist_ok=True)
    json.dump(led, open(LEDGER, "w"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    {"test": test, "live": live}[sys.argv[1] if len(sys.argv) > 1 else "live"]()
