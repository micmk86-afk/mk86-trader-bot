"""Rynki świata (R3) i tło rynku zapisywane przy każdej transakcji (R4).

python3 rynki.py           wysyła panel rynków na grupę (rano przed otwarciem w USA i na komendę /rynki)
python3 rynki.py --druk    tylko wypisuje
Tło rynku (kontekst()) trafia do każdej papierowej transakcji, żeby później sprawdzić, przy jakim rynku bot
zarabia, a przy jakim traci (ulepszenie_orb/cechy.py). Dane: Yahoo, dzienne zamknięcia.
"""
import datetime as dt, json, os, statistics, sys, time, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.join(HERE, "status", "kontekst.json")
INDEKSY = [("^GSPC", "S&P 500"), ("^IXIC", "Nasdaq"), ("^RUT", "Russell 2000 (małe spółki USA)"),
           ("^STOXX50E", "Euro Stoxx 50"), ("^GDAXI", "DAX"), ("^FTSE", "FTSE 100"), ("^N225", "Nikkei"),
           ("000001.SS", "Szanghaj"), ("ETFBW20TR.WA", "WIG20 (ETF Beta WIG20TR)")]   # Yahoo has no WIG20 history
INNE = [("^VIX", "😨 VIX (strach)"), ("^TNX", "🏦 Obligacje USA 10 lat (%)"), ("DX-Y.NYB", "💵 Dolar (indeks)"),
        ("PLN=X", "💱 USD/PLN"), ("GC=F", "🥇 Złoto"), ("CL=F", "🛢 Ropa"), ("BTC-USD", "🪙 Bitcoin")]
SEKTORY = {"XLK": "technologia", "XLF": "finanse", "XLE": "energia", "XLV": "zdrowie", "XLY": "dobra luksusowe",
           "XLP": "dobra codzienne", "XLI": "przemysł", "XLU": "usługi komunalne", "XLB": "surowce",
           "XLRE": "nieruchomości", "XLC": "media i internet"}


def closes(sym, rng="1y"):
    url = "https://query1.finance.yahoo.com/v8/finance/chart/%s?range=%s&interval=1d" % (sym, rng)
    for i in range(3):
        try:
            r = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            d = json.loads(urllib.request.urlopen(r, timeout=20).read())["chart"]["result"][0]
            return [c for c in d["indicators"]["quote"][0]["close"] if c is not None]
        except Exception:
            time.sleep(1 + i)
    return []


def zmiana(c, n=1):
    return c[-1] / c[-1 - n] - 1 if len(c) > n else None


def nad_srednia(c, n):
    return c[-1] > statistics.fmean(c[-n:]) if len(c) >= n else None


def kontekst(dzis=None, cache=None):
    """Market background once per day (cached): VIX, S&P 500 vs its 20/50/200-day averages, share of the 11 sectors
    above their 20-day average, the 10-year yield. Recorded with each paper trade."""
    dzis = str(dzis or dt.date.today())
    cache = cache or CACHE
    if os.path.exists(cache):
        try:
            c = json.load(open(cache))
            if c.get("dzien") == dzis:
                return c
        except Exception:
            pass
    spx, vix, tnx = closes("^GSPC"), closes("^VIX", "3mo"), closes("^TNX", "3mo")
    sek = {s: closes(s, "3mo") for s in SEKTORY}
    ok = [nad_srednia(c, 20) for c in sek.values() if c]
    out = {"dzien": dzis,
           "vix": round(vix[-1], 2) if vix else None,
           "spx_nad_20": nad_srednia(spx, 20), "spx_nad_50": nad_srednia(spx, 50), "spx_nad_200": nad_srednia(spx, 200),
           "spx_1d": round(zmiana(spx) * 100, 2) if spx else None,
           "szerokosc_20": round(sum(bool(x) for x in ok) / len(ok), 2) if ok else None,
           "rentownosc_10l": round(tnx[-1], 2) if tnx else None}
    try:
        os.makedirs(os.path.dirname(cache), exist_ok=True)
        json.dump(out, open(cache, "w"))
    except Exception:
        pass
    return out


def pct(x):
    return ("%+.1f%%" % (100 * x)).replace(".", ",").replace("-", "−") if x is not None else "—"


MIES_PL = ["styczeń", "luty", "marzec", "kwiecień", "maj", "czerwiec", "lipiec", "sierpień", "wrzesień",
           "październik", "listopad", "grudzień"]


def polska(sprzedaz=None, inflacja=None):
    """Latest Polish consumer inflation (Eurostat HICP) and retail sales volume (Eurostat, sklepy/sprzedaz_pl.json),
    both year on year, with the month they describe."""
    out = []
    try:
        import ike
        inf = inflacja if inflacja is not None else ike.inflacja_rr()
        if inf:
            out.append("🧺 inflacja %s (%s)" % (pct(inf[1]).lstrip("+"), MIES_PL[int(inf[0][5:]) - 1] + " " + inf[0][:4]))
    except Exception:
        pass
    try:
        if sprzedaz is None:
            p = os.path.join(HERE, "sklepy", "sprzedaz_pl.json")
            sprzedaz = json.load(open(p))["serie"].get("G47|VOL_SLS|NSA|I21", {}) if os.path.exists(p) else {}
        s = {k: v for k, v in sprzedaz.items() if v is not None}
        if s:
            m = max(s); y, mm = m.split("-"); prev = "%d-%s" % (int(y) - 1, mm)
            if prev in s:
                out.append("🛒 sprzedaż w sklepach %s rok do roku (%s)" % (
                    pct(s[m] / s[prev] - 1), MIES_PL[int(mm) - 1] + " " + y))
    except Exception:
        pass
    return out


def srodowisko(k):
    """Traffic light for the market environment from the S&P 500 trend, sector breadth and VIX (description only:
    the bot's rules do not depend on it; R4 logs it with every trade to test it later)."""
    n20, n50, n200, sz, vix = (k.get(x) for x in ("spx_nad_20", "spx_nad_50", "spx_nad_200", "szerokosc_20", "vix"))
    plus = minus = 0; powody = []
    if n50 and n200:
        plus += 1; powody.append("trend wzrostowy")
    elif n50 is False and n200 is False:
        minus += 1; powody.append("trend spadkowy")
    if sz is not None:
        if sz >= 0.6:
            plus += 1; powody.append("większość sektorów rośnie")
        elif sz < 0.4:
            minus += 1; powody.append("większość sektorów słabnie")
    if vix:
        if vix < 20:
            plus += 1; powody.append("spokojny VIX")
        elif vix >= 30:
            minus += 2; powody.append("VIX bardzo wysoki")
        elif vix >= 25:
            minus += 1; powody.append("nerwowy VIX")
    swiatlo = "🟢 sprzyjające" if plus >= 2 and minus == 0 else "🔴 trudne" if minus >= 2 else "🟡 mieszane"
    return "🚦 <b>Środowisko rynku: %s</b>%s" % (swiatlo, (" (" + ", ".join(powody) + ")") if powody else "")


def panel():
    L = ["🌍 <b>Rynki świata</b> (%s, ostatnie zamknięcie; dzień / miesiąc)" % dt.date.today().strftime("%d.%m.%Y"), ""]
    try:
        L += [srodowisko(kontekst()), ""]
    except Exception:
        pass
    up = 0
    for sym, name in INDEKSY:
        c = closes(sym)
        if not c:
            continue
        d, m = zmiana(c), zmiana(c, 21)
        up += (d or 0) > 0
        L.append("%s %s: %s / %s" % ("⚪" if d is None else "🟢" if d > 0 else "🔴", name, pct(d), pct(m)))
    L.append("")
    for sym, name in INNE:
        c = closes(sym, "3mo")
        if c:
            L.append("%s: %s (%s dzień)" % (name, ("%.2f" % c[-1]).replace(".", ","), pct(zmiana(c))))
    pl = polska()
    if pl:
        L += ["", "🇵🇱 <b>Polska</b>: " + "; ".join(pl)]
    k = kontekst()
    sek = {s: closes(s, "3mo") for s in SEKTORY}
    ranked = sorted(((zmiana(c, 5), s) for s, c in sek.items() if len(c) > 5), reverse=True)
    if ranked:
        L += ["", "🏭 <b>Sektory USA, tydzień</b>: najlepsze %s; najsłabsze %s" % (
            ", ".join("%s %s" % (SEKTORY[s], pct(x)) for x, s in ranked[:2]),
            ", ".join("%s %s" % (SEKTORY[s], pct(x)) for x, s in ranked[-2:]))]
    n20, n50, n200 = k.get("spx_nad_20"), k.get("spx_nad_50"), k.get("spx_nad_200")
    if n20 and n50 and n200:
        trend = "wzrostowy (nad średnimi 20, 50 i 200 dni)"
    elif not n20 and not n50 and not n200:
        trend = "spadkowy (pod średnimi 20, 50 i 200 dni)"
    elif n20 and not n50:
        trend = "odbicie (nad średnią 20 dni, ale pod 50%s)" % (" i 200" if not n200 else "")
    else:
        trend = "korekta (pod średnią 20 dni%s)" % (", nad 200" if n200 else "")
    vix = k.get("vix")
    L += ["🧭 <b>Tło rynku</b>: trend S&amp;P 500 %s; %s sektorów nad średnią 20 dni; VIX %s (%s)" % (
              trend, "%d%%" % round(100 * k["szerokosc_20"]) if k.get("szerokosc_20") is not None else "—",
              ("%.1f" % vix).replace(".", ",") if vix else "—",
              "spokój" if vix and vix < 15 else "normalnie" if vix and vix < 25 else "nerwowo" if vix else "brak danych"),
          ]
    if vix and vix >= 25:   # a nervous market: bigger daily swings (VIX measures expected volatility)
        L.append("⚠️ <b>VIX %s – rynek nerwowy.</b> Ruchy są większe niż zwykle; sygnały bota traktuj ostrożniej." %
                 ("%.1f" % vix).replace(".", ","))
    try:
        sys.path.insert(0, os.path.join(HERE, "katalizatory"))
        import katalizatory
        L += [""] + katalizatory.tydzien()
    except Exception as e:
        print("katalizatory:", e)
    L += ["<i>Tło rynku jest zapisywane przy każdej transakcji bota; po zebraniu danych sprawdzimy, czy coś z tego "
          "naprawdę pomaga. Wykresy same nie przewidują cen.</i>"]
    return "\n".join(L)


if __name__ == "__main__":
    t = panel()
    if "--druk" in sys.argv:
        print(t)
    else:
        import notify
        notify.send(t, html=True)
