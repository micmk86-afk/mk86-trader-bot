"""Weekly briefing on the Friday summary (idea after Finplify's "AI analyst", built on our own free data):
weekly change of the IKE funds and the 10 largest VWCE companies, their SEC filings this week (8-K, 10-Q, 10-K)
and the average news mood from wiadomosci/dane. Information only: our tests show none of it predicts prices."""
import datetime as dt, glob, json, os, statistics as st, time, urllib.request
HERE = os.path.dirname(os.path.abspath(__file__))
FUNDUSZE = {"VWCE.DE": "VWCE (akcje świata)", "ETFBTBSP.WA": "Obligacje PL", "ETFBCASH.WA": "ETFBCASH (gotówka w zł)", "XEON.DE": "XEON (euro-gotówka)"}
SPOLKI = ["AAPL", "NVDA", "MSFT", "AMZN", "META", "GOOGL", "AVGO", "TSM", "TSLA", "BRK-B"]
WAZNE = {"8-K": "ważne zdarzenie", "10-Q": "raport kwartalny", "10-K": "raport roczny"}
UA_SEC = {"User-Agent": "research-script contact@example.com"}


def _json(url, headers=None):
    return json.loads(urllib.request.urlopen(urllib.request.Request(url, headers=headers or {"User-Agent": "Mozilla/5.0"}), timeout=30).read())


def zmiana(sym, dni=7, get=None):
    """Percent change over the last `dni` calendar days, or None."""
    try:
        if get:
            c = get(sym)
        else:
            d = _json("https://query1.finance.yahoo.com/v8/finance/chart/%s?range=1mo&interval=1d" % sym)["chart"]["result"][0]
            c = {str(dt.date.fromtimestamp(t)): v for t, v in zip(d["timestamp"], d["indicators"]["quote"][0]["close"]) if v}
        ks = sorted(c); koniec = dt.date.fromisoformat(ks[-1]); start = str(koniec - dt.timedelta(days=dni))
        pocz = [k for k in ks if k <= start]
        return 100 * (c[ks[-1]] / c[pocz[-1]] - 1) if pocz else None
    except Exception:
        return None


def raporty_sec(tickers, dni=7, get=None):
    """{ticker: [form, ...]} filed in the last `dni` days."""
    out = {}
    try:
        get = get or (lambda u: _json(u, UA_SEC))
        mapa = {v["ticker"].replace(".", "-"): v["cik_str"] for v in get("https://www.sec.gov/files/company_tickers.json").values()}
        od = str(dt.date.today() - dt.timedelta(days=dni))
        for t in tickers:
            if t not in mapa:
                continue
            f = get("https://data.sec.gov/submissions/CIK%010d.json" % mapa[t])["filings"]["recent"]
            formy = sorted({fm for fm, d in zip(f["form"], f["filingDate"]) if d >= od and fm in WAZNE})
            if formy:
                out[t] = formy
            time.sleep(0.15)
    except Exception as e:
        print("sec: %s" % e)
    return out


def nastroj(dni=7, katalog=None):
    katalog = katalog or os.path.join(HERE, "wiadomosci", "dane"); od = str(dt.date.today() - dt.timedelta(days=dni)); v = []
    for p in glob.glob(os.path.join(katalog, "*.json")):
        for d, w in json.load(open(p)).items():
            if d >= od:
                v.append(w.get("nastroj", 0))
    return (st.fmean(v), len(v)) if v else (None, 0)


def tekst(zm=None, sec=None, nas=None, yt=None, obs=None, prog=None):
    zm = zm if zm is not None else {s: zmiana(s) for s in list(FUNDUSZE) + SPOLKI}
    sec = sec if sec is not None else raporty_sec(SPOLKI)
    nas = nas if nas is not None else nastroj()
    pl = lambda x: "brak danych" if x is None else ("%+.1f%%" % x).replace(".", ",")
    L = ["🗞 <b>Raport tygodnia</b> (tylko informacja, nie sygnał)", "", "<b>Twoje fundusze IKE:</b>"]
    L += ["• %s: %s" % (nm, pl(zm.get(s))) for s, nm in FUNDUSZE.items()]
    sp = [(s, zm.get(s)) for s in SPOLKI if zm.get(s) is not None]
    if sp:
        sp.sort(key=lambda x: -x[1])
        L += ["", "<b>10 największych spółek w VWCE:</b> " + ", ".join("%s %s" % (s, pl(x)) for s, x in sp)]
    if sec:
        L += ["", "<b>Raporty w SEC w tym tygodniu:</b> " + "; ".join("%s – %s" % (t, ", ".join(WAZNE[f] for f in fs)) for t, fs in sec.items())]
    m, n = nas
    if m is not None:
        opis = "raczej dobry" if m > 0.2 else "raczej zły" if m < -0.2 else "mieszany"
        L += ["", "<b>Nastrój wiadomości</b> (dni z danymi: %d): %s (%+.2f). Ocena, czy to coś przewiduje: marzec 2027." % (n, opis, m)]
    for nazwa, war in (("obserwacje", obs), ("prognozy", prog)):
        if war is None:
            try:
                war = __import__(nazwa).tekst()
            except Exception:
                war = ""
        if war:
            L += ["", war]
    if yt is None:
        try:
            import yt_kanaly
            yt = yt_kanaly.tekst(yt_kanaly.nowe())
        except Exception:
            yt = ""
    if yt:
        L += ["", yt]
    L += ["", "Plan bez zmian: 500 zł co miesiąc, 25/35/40. Żaden z ponad 200 testów w projekcie nie dał pewnej przewagi nad spokojnym trzymaniem."]
    return "\n".join(L)


if __name__ == "__main__":
    print(tekst())
