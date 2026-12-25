"""FX calendar-month seasonality (rule: waluty_miesiace/REGULA.md). NBP table A mid rates."""
import datetime as dt, json, math, os, statistics as st, time, urllib.request
HERE = os.path.dirname(os.path.abspath(__file__))
KOSZT = 0.005


def kursy(kod):
    out, d = {}, dt.date(2002, 1, 2)
    while d < dt.date(2026, 12, 25):
        k = min(d + dt.timedelta(days=360), dt.date(2026, 12, 24))
        u = "https://api.nbp.pl/api/exchangerates/rates/a/%s/%s/%s/?format=json" % (kod, d, k)
        for x in json.loads(urllib.request.urlopen(urllib.request.Request(u, headers={"Accept": "application/json"}), timeout=30).read())["rates"]:
            out[x["effectiveDate"]] = x["mid"]
        d = k + dt.timedelta(days=1); time.sleep(0.2)
    return out


def koniec_miesiaca(k):
    m = {}
    for d in sorted(k):
        m[d[:7]] = k[d]
    return m


def t(xs):
    return st.fmean(xs) / (st.stdev(xs) / math.sqrt(len(xs))) if len(xs) > 2 and st.stdev(xs) > 0 else 0


def main():
    wyn = {}
    for kod in ("eur", "usd"):
        m = koniec_miesiaca(kursy(kod)); ks = sorted(m)
        zm = [(ks[i], m[ks[i]] / m[ks[i - 1]] - 1) for i in range(1, len(ks))]
        tab = {}
        for mies in range(1, 13):
            xs = [r for d, r in zm if int(d[5:]) == mies]
            a = [r for d, r in zm if int(d[5:]) == mies and d < "2014"]; b = [r for d, r in zm if int(d[5:]) == mies and d >= "2014"]
            tab[mies] = {"lat": len(xs), "srednio_proc": round(100 * st.fmean(xs), 2), "t": round(t(xs), 2),
                         "rosl_lat": sum(x > 0 for x in xs), "2002_2013_proc": round(100 * st.fmean(a), 2), "2014_2026_proc": round(100 * st.fmean(b), 2),
                         "istotny_po_Bonferronim": abs(t(xs)) > 3.1, "ten_sam_znak": (st.fmean(a) > 0) == (st.fmean(b) > 0)}
        # trading: before each month, hold the currency if that month's average change in earlier years > 0 (from 5 years of history)
        tr = []
        for i, (d, r) in enumerate(zm):
            wcz = [x for dd, x in zm[:i] if dd[5:] == d[5:]]
            if len(wcz) >= 5 and st.fmean(wcz) > 0:
                tr.append(r - 2 * KOSZT)
        brutto = [x + 2 * KOSZT for x in tr]
        wyn[kod.upper() + "/PLN"] = {"miesiace": tab, "handel": {"transakcji": len(tr), "srednio_po_kosztach_proc": round(100 * st.fmean(tr), 2),
                                    "srednio_przed_kosztami_proc": round(100 * st.fmean(brutto), 2), "t_po_kosztach": round(t(tr), 2),
                                    "trafien_po_kosztach": sum(x > 0 for x in tr), "zaliczony": st.fmean(tr) > 0 and t(tr) > 2}}
    json.dump(wyn, open(os.path.join(HERE, "wynik.json"), "w"), ensure_ascii=False, indent=1)
    for p, v in wyn.items():
        print(p, v["handel"])
        for m_, x in v["miesiace"].items():
            print("  ", m_, x)


if __name__ == "__main__":
    main()
