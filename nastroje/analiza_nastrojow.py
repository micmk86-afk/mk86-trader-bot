"""Nastroje ze StockTwits a kurs (reguły: nastroje/REGULA.md).
python3 nastroje/analiza_nastrojow.py          wysyła wynik na grupę (komenda /nastroje, piątkowe podsumowanie)
python3 nastroje/analiza_nastrojow.py --druk   tylko wypisuje"""
import datetime as dt, glob, json, os, random, statistics as st, sys, time, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
MIN_SESJI, KOSZT = 60, 0.001


def wczytaj():
    out = {}
    for p in sorted(glob.glob(os.path.join(HERE, "dane", "*.json"))):
        out.update(json.load(open(p)))
    return out


def zamkniecia(sym):
    url = "https://query1.finance.yahoo.com/v8/finance/chart/%s?range=1y&interval=1d" % sym
    for i in range(3):
        try:
            d = json.loads(urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"}),
                                                  timeout=20).read())["chart"]["result"][0]
            return {dt.datetime.fromtimestamp(t + 21600, dt.timezone.utc).date().isoformat(): c
                    for t, c in zip(d["timestamp"], d["indicators"]["adjclose"][0]["adjclose"]) if c}
        except Exception:
            time.sleep(1 + i)
    return {}


def nadwyzki(syms, ceny=None):
    """{sym: {date: return minus SPY return}} for each trading day."""
    ceny = ceny or {s: zamkniecia(s) for s in list(syms) + ["SPY"]}
    spy = ceny["SPY"]; ds = sorted(spy); r_spy = {b: spy[b] / spy[a] - 1 for a, b in zip(ds, ds[1:])}
    out = {}
    for s in syms:
        p = ceny.get(s, {}); k = sorted(p)
        out[s] = {b: p[b] / p[a] - 1 - r_spy[b] for a, b in zip(k, k[1:]) if b in r_spy}
    return out


def wiersze(dane, nad):
    """One row per stock and day: mood share, its change vs the stock's own last 20 days, posts vs own average,
    the same day's excess return and the next day's."""
    rows = []
    dni = sorted(dane)
    for s in {s for d in dane.values() for s in d}:
        hist = []
        for d in dni:
            x = dane[d].get(s, {})
            if "blad" in x or not x:
                continue
            n = x["wzrost"] + x["spadek"]
            udzial = x["wzrost"] / n if n >= 3 else None
            dni_s = sorted(k for k in nad.get(s, {}) if k > d)
            jutro = nad[s][dni_s[0]] if dni_s else None
            prev = [h for h in hist[-20:] if h[0] is not None]
            rows.append({"d": d, "s": s, "udzial": udzial, "wpisy": x["wpisy"], "dzis": nad.get(s, {}).get(d),
                         "jutro": jutro,
                         "zmiana": udzial - st.fmean(h[0] for h in prev) if udzial is not None and len(prev) >= 10 else None,
                         "tlum": x["wpisy"] / st.fmean(h[1] for h in hist[-20:]) if len(hist) >= 10 and st.fmean(h[1] for h in hist[-20:]) else None})
            hist.append((udzial, x["wpisy"]))
    return rows


def tercyle(rows, klucz, n=4000, seed=3):
    r = [x for x in rows if x[klucz] is not None and x["jutro"] is not None]
    if len(r) < 60:
        return None
    v = sorted(x[klucz] for x in r); c1, c2 = v[len(v) // 3], v[2 * len(v) // 3]
    by = {}
    for x in r:
        g = "lo" if x[klucz] < c1 else "hi" if x[klucz] >= c2 else None
        if g:
            by.setdefault(x["d"], {"lo": [], "hi": []})[g].append(x["jutro"])
    ds = [d for d in by if by[d]["lo"] or by[d]["hi"]]
    def roz(pick):
        hi = [y for d in pick for y in by[d]["hi"]]; lo = [y for d in pick for y in by[d]["lo"]]
        return st.fmean(hi) - st.fmean(lo) if hi and lo else 0.0
    rnd = random.Random(seed); bs = sorted(roz([rnd.choice(ds) for _ in ds]) for _ in range(n))
    m = roz(ds); lo, hi = bs[int(.025 * n)], bs[int(.975 * n) - 1]
    return {"roznica": m, "ci": (lo, hi), "zaliczone": (lo > 0 or hi < 0) and abs(m) > KOSZT}


def pct(x, d=1):
    return "—" if x is None else ("%+.*f%%" % (d, 100 * x)).replace(".", ",").replace("-", "−")


def raport(dane=None, nad=None):
    dane = dane if dane is not None else wczytaj()
    if not dane:
        return "🗣 Nastroje: brak zebranych danych."
    syms = {s for d in dane.values() for s in d}
    nad = nad if nad is not None else nadwyzki(syms)
    rows = wiersze(dane, nad)
    sesje = len(dane)
    up = [x["udzial"] for x in rows if x["udzial"] is not None and x["dzis"] is not None and x["dzis"] > 0]
    dn = [x["udzial"] for x in rows if x["udzial"] is not None and x["dzis"] is not None and x["dzis"] < 0]
    L = ["🗣 <b>Nastroje ze StockTwits a kurs</b> (%d sesji, %d spółek)" % (sesje, len(syms)), ""]
    if up and dn:
        L += ["🟢 W dni, gdy spółka rosła mocniej niż S&amp;P 500: <b>%d%%</b> oznaczonych wpisów na wzrost (%d przypadków)" % (
                  round(100 * st.fmean(up)), len(up)),
              "🔴 W dni, gdy rosła słabiej lub spadała: <b>%d%%</b> na wzrost, czyli %d%% na spadek (%d przypadków)" % (
                  round(100 * st.fmean(dn)), round(100 - 100 * st.fmean(dn)), len(dn)),
              "<i>Różnica pokazuje, na ile komentarze to echo ruchu kursu.</i>", ""]
    else:
        L += ["Za mało dni z kursami, żeby porównać dni wzrostów i spadków.", ""]
    if sesje < MIN_SESJI:
        L.append("⏳ Czy nastroje <b>wyprzedzają</b> kurs: ocena po %d sesjach (zebrane %d/%d, ok. %s)." % (
            MIN_SESJI, sesje, MIN_SESJI, (dt.date.today() + dt.timedelta(days=int((MIN_SESJI - sesje) * 1.45))).strftime("%m.%Y")))
    else:
        for klucz, nazwa in (("zmiana", "P2 zmiana nastroju"), ("tlum", "P3 nagły tłum wpisów")):
            t = tercyle(rows, klucz)
            if t:
                L.append("%s %s: najwyższa minus najniższa grupa, następny dzień %s [%s; %s] → <b>%s</b>" % (
                    "✅" if t["zaliczone"] else "❌", nazwa, pct(t["roznica"], 2), pct(t["ci"][0], 2), pct(t["ci"][1], 2),
                    "wzór znaleziony (kandydat)" if t["zaliczone"] else "brak wzoru"))
    L.append("<i>Reguły zapisane przed zbieraniem danych (nastroje/REGULA.md). Nie porada inwestycyjna.</i>")
    return "\n".join(L)


if __name__ == "__main__":
    t = raport()
    if "--druk" in sys.argv:
        print(t)
    else:
        import notify
        notify.send(t, html=True)
