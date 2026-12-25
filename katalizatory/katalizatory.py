"""Katalizatory: kalendarz wydarzeń, które ruszają rynkiem, i pomiar, jak rynek na nie zareagował.

python3 katalizatory/katalizatory.py --tydzien   najbliższe 7 dni (w porannym panelu /rynki i na komendę /katalizatory)
python3 katalizatory/katalizatory.py --reakcje   po sesji: zapisuje reakcję rynku na wczorajsze/dzisiejsze wydarzenia
Daty decyzji (drugi dzień posiedzenia) z oficjalnych harmonogramów, sprawdzone 24.12.2026:
Fed: federalreserve.gov (poprawiony harmonogram 2027 z 12.11.2026), EBC: ecb.europa.eu, RPP: nbp.pl (aktualizacja 20.11.2026).
"""
import datetime as dt, json, os, statistics as st, sys, time, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
FED = ["2027-01-27", "2027-03-17", "2027-04-28", "2027-06-09", "2027-07-28", "2027-09-15", "2027-10-27", "2027-11-17"]
EBC = ["2027-02-04", "2027-03-18", "2027-04-29", "2027-06-10", "2027-07-22", "2027-09-09", "2027-10-28", "2027-12-16"]
RPP = ["2027-01-13", "2027-02-03", "2027-03-03", "2027-04-07", "2027-05-06", "2027-06-02", "2027-07-07", "2027-09-08",
       "2027-10-06", "2027-11-04", "2027-12-08"]
RODZAJE = {
    "fed": ("🇺🇸", "Fed: decyzja o stopach w USA ({godz} w Polsce)", "akcje USA, dolar, obligacje, złoto, a przez dolar też złoty"),
    "ebc": ("🇪🇺", "EBC: decyzja o stopach w strefie euro (14:15 w Polsce)", "euro, EUR/PLN, banki europejskie, VWCE (w euro) w Twoim IKE"),
    "rpp": ("🇵🇱", "RPP: decyzja o stopach w Polsce (zwykle po południu)", "złoty, banki z GPW, ETFBTBSP w Twoim IKE"),
}
# what we measure on each event day: (Yahoo symbol, name)
RYNKI = [("SPY", "S&P 500"), ("^VIX", "VIX"), ("PLN=X", "USD/PLN"), ("EURPLN=X", "EUR/PLN"), ("ETFBW20TR.WA", "WIG20")]
PLIK = os.path.join(HERE, "reakcje.json")


def wydarzenia():
    out = [(d, "fed") for d in FED] + [(d, "ebc") for d in EBC] + [(d, "rpp") for d in RPP]
    return sorted((dt.date.fromisoformat(d), k) for d, k in out)


def tydzien(dzis=None, dni=7):
    dzis = dzis or dt.date.today()
    nadchodzi = [(d, k) for d, k in wydarzenia() if dzis <= d <= dzis + dt.timedelta(days=dni)]
    if not nadchodzi:
        nast = next(((d, k) for d, k in wydarzenia() if d > dzis), None)
        return ["📅 Katalizatory: w najbliższych %d dniach brak decyzji banków centralnych%s" % (
            dni, ("; następna: %s %s" % (RODZAJE[nast[1]][1].split(":")[0], nast[0].strftime("%d.%m.%Y"))) if nast else "")]
    dzien = ["pon", "wt", "śr", "czw", "pt", "sob", "nd"]
    L = ["📅 <b>Katalizatory w najbliższych %d dniach</b>" % dni]
    for d, k in nadchodzi:
        flaga, nazwa, rusza = RODZAJE[k]
        if k == "fed":   # 14:00 in New York; 19:00 or 20:00 in Poland depending on daylight saving
            from zoneinfo import ZoneInfo
            g = dt.datetime.combine(d, dt.time(14, 0), ZoneInfo("America/New_York")).astimezone(ZoneInfo("Europe/Warsaw"))
            nazwa = nazwa.format(godz=g.strftime("%H:%M"))
        L.append("%s %s %s – %s; zwykle rusza: %s" % (flaga, dzien[d.weekday()], d.strftime("%d.%m"), nazwa, rusza))
    hist = podsumowanie()
    if hist:
        L.append("<i>Dotąd po takich dniach: " + hist + "</i>")
    return L


def dzienne(sym, dni=60):
    url = ("https://query1.finance.yahoo.com/v8/finance/chart/%s?period1=%d&period2=%d&interval=1d"
           % (sym, time.time() - dni * 86400 * 1.6, time.time() + 86400))
    for i in range(3):
        try:
            d = json.loads(urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"}),
                                                  timeout=20).read())["chart"]["result"][0]
            return {dt.datetime.fromtimestamp(t + 21600, dt.timezone.utc).date(): c
                    for t, c in zip(d["timestamp"], d["indicators"]["quote"][0]["close"]) if c}
        except Exception:
            time.sleep(1 + i)
    return {}


def reakcja(c, dzien):
    """Move on the event day as a multiple of the usual absolute daily move over the 20 sessions before."""
    ks = sorted(c)
    if dzien not in c or ks.index(dzien) < 21:
        return None
    i = ks.index(dzien)
    ruchy = [abs(c[ks[j]] / c[ks[j - 1]] - 1) for j in range(i - 20, i)]
    r = c[dzien] / c[ks[i - 1]] - 1
    zw = st.fmean(ruchy) or 1e-9
    return {"zmiana": round(r, 5), "razy": round(abs(r) / zw, 2)}


def zapisz_reakcje(dzis=None, ceny=None):
    dzis = dzis or dt.date.today()
    log = json.load(open(PLIK)) if os.path.exists(PLIK) else {}
    ceny = ceny or {s: dzienne(s) for s, _ in RYNKI}
    for d, k in wydarzenia():
        if d > dzis or (dzis - d).days > 5 or d.isoformat() + "|" + k in log:
            continue
        # Fed decides at 20:00 Polish time, after European close: European markets react the next session
        wpis = {}
        for s, nazwa in RYNKI:
            dd = d
            if k == "fed" and s in ("PLN=X", "EURPLN=X", "ETFBW20TR.WA"):
                nast = sorted(x for x in ceny.get(s, {}) if x > d)
                dd = nast[0] if nast else None
            r = reakcja(ceny.get(s, {}), dd) if dd else None
            if r:
                wpis[nazwa] = r
        if len(wpis) >= 3:
            log[d.isoformat() + "|" + k] = wpis
    json.dump(log, open(PLIK, "w"), indent=0, sort_keys=True)
    return log


def podsumowanie(log=None):
    log = log if log is not None else (json.load(open(PLIK)) if os.path.exists(PLIK) else {})
    if not log:
        return ""
    by = {}
    for key, w in log.items():
        k = key.split("|")[1]
        for nazwa, r in w.items():
            by.setdefault((k, nazwa), []).append(r["razy"])
    parts = []
    for k in ("fed", "ebc", "rpp"):
        xs = {n: st.fmean(v) for (kk, n), v in by.items() if kk == k}
        if xs:
            n, m = max(xs.items(), key=lambda x: x[1])
            ile = len({key for key in log if key.endswith("|" + k)})
            parts.append("%s najmocniej %s (%sx zwykłego ruchu, %d razy)" % (
                RODZAJE[k][1].split(":")[0], n, ("%.1f" % m).replace(".", ","), ile))
    return "; ".join(parts)


if __name__ == "__main__":
    if "--reakcje" in sys.argv:
        log = zapisz_reakcje(); print("reakcji zapisanych:", len(log))
    else:
        t = "\n".join(tydzien())
        if "--druk" in sys.argv or "--tydzien" not in sys.argv:
            print(t)
        else:
            import notify; notify.send(t, html=True)
