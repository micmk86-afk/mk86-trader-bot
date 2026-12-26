"""T3: calendar effects – Sell in May, January, turn of month (rule: testy4/REGULA.md).
WIG daily data are not available here (Stooq requires a browser check, Yahoo has gaps), so for WIG only the monthly effects (a, b) are checked."""
import json, math, os, statistics as st, time, urllib.request, datetime as dt
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)


def sp500():
    u = "https://query1.finance.yahoo.com/v8/finance/chart/%5EGSPC?period1=-631152000&period2=" + str(int(time.time())) + "&interval=1d"
    r = json.loads(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=30).read())["chart"]["result"][0]
    return [(dt.datetime.utcfromtimestamp(t).date(), x) for t, x in zip(r["timestamp"], r["indicators"]["quote"][0]["close"]) if x]


def miesiace_z_dziennych(d):
    ost = {}
    for day, x in d:
        ost[(day.year, day.month)] = x
    k = sorted(ost); return [(k[i], ost[k[i]] / ost[k[i - 1]] - 1) for i in range(1, len(k))]


def roznica(a, b):
    """Difference of means with Welch t."""
    if len(a) < 3 or len(b) < 3:
        return None
    ma, mb = st.fmean(a), st.fmean(b); se = math.sqrt(st.variance(a) / len(a) + st.variance(b) / len(b))
    return {"roznica_pkt": round(100 * (ma - mb), 3), "t": round((ma - mb) / se, 2) if se else 0, "n": [len(a), len(b)]}


def efekty_miesieczne(m, od=None):
    m = [(k, r) for k, r in m if not od or k[0] >= od]
    zima = [r for (y, mo), r in m if mo in (11, 12, 1, 2, 3, 4)]; lato = [r for (y, mo), r in m if mo in (5, 6, 7, 8, 9, 10)]
    sty = [r for (y, mo), r in m if mo == 1]; reszta = [r for (y, mo), r in m if mo != 1]
    return {"sprzedaj_w_maju": roznica(zima, lato), "styczen": roznica(sty, reszta)}


def przelom(d, od=None):
    d = [(day, x) for day, x in d if not od or day.year >= od]
    tom, inne = [], []
    for i in range(1, len(d) - 3):
        r = d[i][1] / d[i - 1][1] - 1
        ostatni = d[i + 1][0].month != d[i][0].month
        pierwsze = any(d[i - k][0].month != d[i][0].month for k in (1, 2, 3) if i - k >= 0) and d[i - 1][0].month != d[i][0].month or \
            (i >= 2 and d[i - 2][0].month != d[i][0].month and d[i - 1][0].month == d[i][0].month) or \
            (i >= 3 and d[i - 3][0].month != d[i][0].month and d[i - 2][0].month == d[i][0].month)
        (tom if (ostatni or pierwsze) else inne).append(r)
    return roznica(tom, inne)


if __name__ == "__main__":
    d = sp500(); m = miesiace_z_dziennych(d)
    W = {"S&P od 1950": dict(efekty_miesieczne(m), przelom_miesiaca=przelom(d)),
         "S&P 2000-2026": dict(efekty_miesieczne(m, 2000), przelom_miesiaca=przelom(d, 2000))}
    w = json.load(open(os.path.join(ROOT, "gpw", "wig_miesieczny.json")))["miesiace"]; k = sorted(w)
    wm = [((int(k[i][:4]), int(k[i][5:7])), w[k[i]] / w[k[i - 1]] - 1) for i in range(1, len(k))]
    W["WIG (miesięcznie, %s–%s)" % (k[0][:4], k[-1][:4])] = efekty_miesieczne(wm)
    wig = W["WIG (miesięcznie, %s–%s)" % (k[0][:4], k[-1][:4])]
    W["zaliczone"] = {e: bool(W["S&P 2000-2026"][e] and W["S&P 2000-2026"][e]["t"] > 2.9 and wig.get(e) and wig[e]["roznica_pkt"] > 0)
                      for e in ("sprzedaj_w_maju", "styczen")}
    W["zaliczone"]["przelom_miesiaca"] = "nie da się zaliczyć: brak dziennych danych WIG" if W["S&P 2000-2026"]["przelom_miesiaca"]["t"] > 2.9 else False
    print(json.dumps(W, ensure_ascii=False, indent=1))
    json.dump(W, open(os.path.join(HERE, "t3.json"), "w"), ensure_ascii=False, indent=1)
