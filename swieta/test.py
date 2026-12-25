"""Holiday and event seasonal trades (rule: swieta/REGULA.md). python3 swieta/test.py -> wynik.json, wynik.txt"""
import datetime as dt, json, math, os, random, statistics as st, sys, time, urllib.request
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, ROOT)
import ike

LATA = range(2000, 2026)
CFD_NOC = 0.088   # a year, long stock CFD (XTB tables 21.12.2026)


def ceny(sym):
    u = ("https://query1.finance.yahoo.com/v8/finance/chart/%s?period1=946684800&period2=%d&interval=1d"
         % (sym, time.time()))
    for i in range(3):
        try:
            d = json.loads(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}),
                                                  timeout=30).read())["chart"]["result"][0]
            break
        except Exception:
            if i == 2:
                return None, None
            time.sleep(3)
    adj = (d["indicators"].get("adjclose") or [{}])[0].get("adjclose") or d["indicators"]["quote"][0]["close"]
    out = {dt.datetime.fromtimestamp(t + 21600, dt.timezone.utc).date(): p for t, p in zip(d["timestamp"], adj) if p}
    return out, d["meta"].get("currency", "USD")


def dzien_ok(dni, d, w_przod=True):
    """First trading day on/after (w_przod) or on/before d."""
    if w_przod:
        k = [x for x in dni if x >= d]
        return k[0] if k else None
    k = [x for x in dni if x <= d]
    return k[-1] if k else None


def thanksgiving(r):
    d = dt.date(r, 11, 1)
    while d.weekday() != 3:
        d += dt.timedelta(days=1)
    return d + dt.timedelta(days=21)


def okno(nazwa, dni, r):
    """(entry, exit) trading days for event `nazwa` in year r, or None."""
    D = [x for x in dni if x.year in (r, r + 1)]
    if not D:
        return None
    i = lambda d: D.index(d)
    try:
        if nazwa == "prezenty":
            return dzien_ok(D, dt.date(r, 11, 1)), dzien_ok(D, dt.date(r, 12, 24), False)
        if nazwa == "black_friday":
            tg = thanksgiving(r); wej = dzien_ok(D, tg, False)
            wej = D[i(wej) - 10]; return wej, dzien_ok(D, tg + dt.timedelta(days=4))
        if nazwa == "mikolaj":
            gr = [x for x in D if x.year == r and x.month == 12]; st_ = [x for x in D if x.year == r + 1]
            return (gr[-6], st_[1]) if len(gr) > 6 and len(st_) > 1 else None   # buy at the close before the last 5
        if nazwa == "walentynki":
            wyj = dzien_ok(D, dt.date(r, 2, 14), False); return D[i(wyj) - 10], wyj
        if nazwa == "wielkanoc":
            wyj = dzien_ok(D, ike.wielkanoc(r) - dt.timedelta(days=3), False); return D[i(wyj) - 10], wyj
        if nazwa == "halloween":
            return dzien_ok(D, dt.date(r, 10, 1)), dzien_ok(D, dt.date(r, 10, 31), False)
        if nazwa == "singles":
            return dzien_ok(D, dt.date(r, 10, 1)), dzien_ok(D, dt.date(r, 11, 11), False)
        if nazwa == "zima":
            pazd = [x for x in D if x.year == r and x.month == 10]; kw = [x for x in D if x.year == r + 1 and x.month == 4]
            return (pazd[-1], kw[-1]) if pazd and kw else None
    except (ValueError, IndexError):
        return None


PARY = {"prezenty": "XRT AMZN WMT TGT HAS MAT UPS FDX HSY V LPP.WA CCC.WA".split(),
        "black_friday": "XRT AMZN WMT TGT BBY".split(), "mikolaj": "SPY QQQ XRT ETFW20L.WA".split(),
        "walentynki": "HSY MDLZ SIG".split(), "wielkanoc": "HSY MDLZ XRT".split(), "halloween": "HSY MDLZ".split(),
        "singles": "BABA JD".split(), "zima": "SPY VT".split()}


def przedzial(xs, poziom, boots=4000, seed=9):
    rnd = random.Random(seed)
    m = sorted(st.fmean(rnd.choices(xs, k=len(xs))) for _ in range(boots))
    a = (1 - poziom) / 2
    return m[int(a * boots)], m[int((1 - a) * boots) - 1]


def main():
    npar = sum(len(v) for v in PARY.values())
    poziom = 1 - 0.05 / npar
    wyniki, cache = [], {}
    for ev, syms in PARY.items():
        for s in syms:
            if s not in cache:
                cache[s] = ceny(s)
            c, wal = cache[s]
            if not c:
                wyniki.append({"wydarzenie": ev, "symbol": s, "brak": True}); continue
            dni = sorted(c)
            lata = []
            for r in LATA:
                w = okno(ev, dni, r)
                if not w or None in w or w[1] <= w[0]:
                    continue
                rok = [x for x in dni if x.year == r]
                if len(rok) < 200:
                    continue
                n = dni.index(w[1]) - dni.index(w[0])
                zw = c[w[1]] / c[w[0]] - 1
                roczny = c[rok[-1]] / c[rok[0]] - 1
                oczek = (1 + roczny) ** (n / 252) - 1
                koszt_akcje = 0.01 if wal != "PLN" else 0.0
                koszt_cfd = 0.001 + CFD_NOC * (w[1] - w[0]).days / 365
                lata.append({"rok": r, "dni": n, "zwrot": zw, "nadwyzka": zw - oczek,
                             "netto_akcje": zw - koszt_akcje, "netto_cfd": zw - koszt_cfd,
                             "nadwyzka_akcje": zw - oczek - koszt_akcje})
            if len(lata) < 8:
                wyniki.append({"wydarzenie": ev, "symbol": s, "brak": True, "lat": len(lata)}); continue
            nad = [x["nadwyzka_akcje"] for x in lata]
            lo, hi = przedzial(nad, poziom)
            pol1 = [x["nadwyzka_akcje"] for x in lata if x["rok"] <= 2012]
            pol2 = [x["nadwyzka_akcje"] for x in lata if x["rok"] > 2012]
            traf = sum(x > 0 for x in nad) / len(nad)
            ok = st.fmean(nad) > 0 and lo > 0 and traf >= 0.6 and pol1 and pol2 and st.fmean(pol1) > 0 and st.fmean(pol2) > 0
            wyniki.append({"wydarzenie": ev, "symbol": s, "lat": len(lata), "dni": round(st.fmean(x["dni"] for x in lata)),
                           "sr_zwrot": st.fmean(x["zwrot"] for x in lata), "sr_netto_akcje": st.fmean(x["netto_akcje"] for x in lata),
                           "sr_netto_cfd": st.fmean(x["netto_cfd"] for x in lata), "sr_nadwyzka": st.fmean(x["nadwyzka"] for x in lata),
                           "sr_nadwyzka_po_kosztach": st.fmean(nad), "od": lo, "do": hi, "trafnosc": traf,
                           "nad_2000_2012": st.fmean(pol1) if pol1 else None, "nad_2013_2025": st.fmean(pol2) if pol2 else None,
                           "najgorszy": min(x["zwrot"] for x in lata), "najlepszy": max(x["zwrot"] for x in lata),
                           "zaliczone": bool(ok), "lata_szczegol": lata})
    json.dump({"par": npar, "poziom": poziom, "wyniki": wyniki}, open(os.path.join(HERE, "wynik.json"), "w"), indent=0, default=str)
    L = ["Par: %d, przedział %.2f%% (Bonferroni)" % (npar, 100 * poziom),
         "%-13s %-10s %3s %4s %8s %8s %8s %8s  %-17s %5s  %s" % ("wydarzenie", "symbol", "lat", "dni", "zwrot", "netto", "cfd", "nadwyż", "przedział", "traf", "wynik")]
    for w in wyniki:
        if w.get("brak"):
            L.append("%-13s %-10s brak danych" % (w["wydarzenie"], w["symbol"])); continue
        L.append("%-13s %-10s %3d %4d %+7.2f%% %+7.2f%% %+7.2f%% %+7.2f%%  [%+.2f; %+.2f] %4.0f%%  %s" % (
            w["wydarzenie"], w["symbol"], w["lat"], w["dni"], 100 * w["sr_zwrot"], 100 * w["sr_netto_akcje"],
            100 * w["sr_netto_cfd"], 100 * w["sr_nadwyzka_po_kosztach"], 100 * w["od"], 100 * w["do"],
            100 * w["trafnosc"], "ZALICZONE" if w["zaliczone"] else "nie"))
    open(os.path.join(HERE, "wynik.txt"), "w").write("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
