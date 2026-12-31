"""Trading laboratory (paper only, separate from the bot): many ideas on crypto, stocks, ETFs, CFDs and options.

Rule: lab/REGULA.md. It never sends messages and never places orders.
  python3 lab.py historia   the same ideas on the last ~2 years of data (which ideas help or hurt, and where)
  python3 lab.py live       the paper run from the start date; rewrites lab/stan.json and lab/STATYSTYKI.md;
                            from 29.01.2027 21:00 UTC also lab/PODSUMOWANIE.md (long positions closed there)
Money stays in its own currency (USD, EUR, PLN), nothing is converted; every trade is 1000 units of its currency.
"""
import bisect
import datetime as dt
import json
import math
import os
import random
import statistics as st
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
KAT = os.path.join(HERE, "lab")
UTC = dt.timezone.utc
START = {"krypto": dt.datetime(2026, 12, 26, tzinfo=UTC)}
START_INNE = dt.datetime(2026, 12, 28, tzinfo=UTC)
KONIEC = dt.datetime(2027, 1, 29, 21, 0, tzinfo=UTC)

RYNKI = {
    "krypto": ("USD", "BTC-USD ETH-USD SOL-USD XRP-USD BNB-USD DOGE-USD"),
    "akcje USA": ("USD", "AAPL MSFT NVDA AMZN TSLA META JPM XOM"),
    "ETF USA": ("USD", "SPY QQQ IWM GLD TLT EEM"),
    "ETF Europa": ("EUR", "VWCE.DE EUNL.DE SXR8.DE"),
    "GPW": ("PLN", "PKO.WA PKN.WA PZU.WA KGH.WA CDR.WA ALE.WA LPP.WA DNP.WA ETFBW20TR.WA"),
}
# cost per side (spread + commission) for buying outright, for a CFD, and CFD financing per day
KOSZTY = {"krypto": (0.001, 0.0015), "akcje USA": (0.0005, 0.0005), "ETF USA": (0.0005, 0.0003),
          "ETF Europa": (0.001, 0.0005), "GPW": (0.002, 0.001)}
FIN_DZIEN = 0.00025
KOSZT_WALUTY = 0.005        # XTB currency conversion per side, buying USD/EUR instruments from a PLN account (since 26.12.2026)
KOSZT_OPCJI = 0.04          # round trip, share of the premium
NOMINAL = 1000.0


# ---------- data ----------
def pobierz(sym, rng, interval):
    u = "https://query1.finance.yahoo.com/v8/finance/chart/%s?range=%s&interval=%s" % (sym, rng, interval)
    with urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=30) as f:
        r = json.loads(f.read())["chart"]["result"][0]
    q = r["indicators"]["quote"][0]
    teraz = dt.datetime.now(UTC).timestamp()
    krok = 3600 if interval == "60m" else 86400
    out = []
    for i, ts in enumerate(r.get("timestamp") or []):
        v = [q[k][i] for k in ("open", "high", "low", "close")]
        if None in v or (krok == 3600 and ts + krok > teraz):   # skip gaps and the hour still forming
            continue
        out.append((ts, *map(float, v)))
    return out


# ---------- indicators ----------
def ema(xs, n):
    k, out, e = 2 / (n + 1), [], None
    for x in xs:
        e = x if e is None else e + k * (x - e)
        out.append(e)
    return out


def sma(xs, n):
    out, s = [], 0.0
    for i, x in enumerate(xs):
        s += x - (xs[i - n] if i >= n else 0)
        out.append(s / n if i >= n - 1 else None)
    return out


def rsi(c, n=14):
    out = [None] * len(c); g = l = 0.0
    for i in range(1, len(c)):
        d = c[i] - c[i - 1]
        up, dn = max(d, 0), max(-d, 0)
        if i <= n:
            g += up / n; l += dn / n
        else:
            g = (g * (n - 1) + up) / n; l = (l * (n - 1) + dn) / n
        if i >= n:
            out[i] = 100 - 100 / (1 + g / l) if l > 0 else 100
    return out


def atr(b, n=14):
    tr = [b[0][2] - b[0][3]] + [max(b[i][2] - b[i][3], abs(b[i][2] - b[i - 1][4]), abs(b[i][3] - b[i - 1][4])) for i in range(1, len(b))]
    return ema(tr, n)


# ---------- ideas: each returns entries (i, direction, idea-specific exit test, max bars) ----------
def pomysly_godzinowe(b, rynek):
    c = [x[4] for x in b]
    e9, e21, r14, m20 = ema(c, 9), ema(c, 21), rsi(c), sma(c, 20)
    sd = [st.pstdev(c[i - 19:i + 1]) if i >= 19 else None for i in range(len(c))]
    wej = []
    for i in range(30, len(b)):
        if e9[i - 1] <= e21[i - 1] < e9[i]:
            wej.append(("H1 przecięcie średnich", i, 1, lambda j: e9[j] < e21[j], 24))
        if e9[i - 1] >= e21[i - 1] > e9[i]:
            wej.append(("H1 przecięcie średnich", i, -1, lambda j: e9[j] > e21[j], 24))
        if r14[i] is not None and r14[i - 1] is not None:
            if r14[i - 1] >= 30 > r14[i]:
                wej.append(("H2 RSI odbicie", i, 1, lambda j: r14[j] is not None and r14[j] > 50, 12))
            if r14[i - 1] <= 70 < r14[i]:
                wej.append(("H2 RSI odbicie", i, -1, lambda j: r14[j] is not None and r14[j] < 50, 12))
        hi, lo = max(c[i - 20:i]), min(c[i - 20:i])
        if c[i] > hi and c[i - 1] <= hi:
            wej.append(("H3 wybicie 20 świec", i, 1, None, 6))
        if c[i] < lo and c[i - 1] >= lo:
            wej.append(("H3 wybicie 20 świec", i, -1, None, 6))
        if sd[i]:
            z, z0 = (c[i] - m20[i]) / sd[i], (c[i - 1] - m20[i - 1]) / sd[i - 1] if sd[i - 1] else 0
            if z < -2 <= z0:
                wej.append(("H5 powrót do średniej", i, 1, lambda j: c[j] >= m20[j], 12))
            if z > 2 >= z0:
                wej.append(("H5 powrót do średniej", i, -1, lambda j: c[j] <= m20[j], 12))
        t = dt.datetime.fromtimestamp(b[i][0], UTC)
        nowy_dzien = dt.datetime.fromtimestamp(b[i - 1][0], UTC).date() != t.date()
        if (rynek == "krypto" and t.hour in (0, 6, 12, 18)) or (rynek != "krypto" and nowy_dzien):
            wej.append(("H4 kup i sprzedaj naraz", i, 1, None, 12))
            wej.append(("H4 kup i sprzedaj naraz", i, -1, None, 12))
    return wej


def pomysly_dzienne(b):
    c = [x[4] for x in b]
    s20, s50, r2 = sma(c, 20), sma(c, 50), rsi(c, 2)
    wej = []
    for i in range(55, len(b)):
        if c[i] < c[i - 1] < c[i - 2] < c[i - 3]:
            wej.append(("D1 trzy dni w jedną stronę", i, 1, None, 5))
        if c[i] > c[i - 1] > c[i - 2] > c[i - 3]:
            wej.append(("D1 trzy dni w jedną stronę", i, -1, None, 5))
        if s20[i - 1] <= s50[i - 1] < s20[i]:
            wej.append(("D2 trend SMA20/50", i, 1, lambda j: s20[j] < s50[j], 40))
        if s20[i - 1] >= s50[i - 1] > s20[i]:
            wej.append(("D2 trend SMA20/50", i, -1, lambda j: s20[j] > s50[j], 40))
        if r2[i] is not None and r2[i] < 10:
            wej.append(("D3 RSI(2) skrajny", i, 1, lambda j: r2[j] is not None and r2[j] > 50, 5))
        if r2[i] is not None and r2[i] > 90:
            wej.append(("D3 RSI(2) skrajny", i, -1, lambda j: r2[j] is not None and r2[j] < 50, 5))
    return wej


def przebieg(b, wejscia, mnoznik_atr, od_ts, do_ts, a=None):
    """Plays each entry forward bar by bar: ATR stop first, then ATR target, the idea's own exit, the bar limit.
    One open position per idea and direction. Returns trades with the worst point on the way (mae)."""
    a = a or atr(b)
    zajete = {}
    out = []
    for nazwa, i, k, wyjscie, maks in sorted(wejscia, key=lambda x: x[1]):
        if not (od_ts <= b[i][0] < do_ts) or zajete.get((nazwa, k), -1) >= i:
            continue
        e = b[i][4]
        stop, cel = e - k * mnoznik_atr * a[i], e + k * 2 * mnoznik_atr * a[i]
        mae, j, cena, powod = 0.0, i, e, None
        while j + 1 < len(b) and b[j + 1][0] < do_ts:
            j += 1
            h, l, cc = b[j][2], b[j][3], b[j][4]
            mae = min(mae, k * ((l if k == 1 else h) / e - 1))
            if (k == 1 and l <= stop) or (k == -1 and h >= stop):
                cena, powod = stop, "stop"; break
            if (k == 1 and h >= cel) or (k == -1 and l <= cel):
                cena, powod = cel, "cel"; break
            if (wyjscie and wyjscie(j)) or j - i >= maks:
                cena, powod = cc, "sygnał" if wyjscie and wyjscie(j) else "czas"; break
        if powod is None:       # still open at the end of the data: marked at the last price, not counted as closed
            continue
        zajete[(nazwa, k)] = j
        out.append({"pomysl": nazwa, "k": k, "od": b[i][0], "do": b[j][0], "wejscie": e, "wyjscie": cena,
                    "ruch": k * (cena / e - 1), "mae": mae, "powod": powod, "maks": maks})
    return out


def zmiennosc(dzienne, ts, rynek):
    c = [x[4] for x in dzienne if x[0] <= ts][-31:]
    if len(c) < 10:
        return 0.5
    r = [math.log(c[i] / c[i - 1]) for i in range(1, len(c))]
    return max(st.pstdev(r) * math.sqrt(365 if rynek == "krypto" else 252), 0.05)


def bs(s, k, t, sigma, call):
    if t <= 0:
        return max(s - k, 0) if call else max(k - s, 0)
    d1 = (math.log(s / k) + 0.5 * sigma * sigma * t) / (sigma * math.sqrt(t)); d2 = d1 - sigma * math.sqrt(t)
    n = lambda x: 0.5 * (1 + math.erf(x / math.sqrt(2)))
    return s * n(d1) - k * n(d2) if call else k * n(-d2) - s * n(-d1)


def instrumenty(t, rynek, dzienne, horyzont):
    """One price move -> outcomes for buying outright (long only), a CFD and an option (theoretical, Black-Scholes)."""
    kup, cfd = KOSZTY[rynek]
    dni = (t["do"] - t["od"]) / 86400
    wyn = {}
    if t["k"] == 1:   # PLN account at XTB: 0.5% currency conversion each way on foreign instruments
        wyn["kupno"] = t["ruch"] - 2 * kup - (2 * KOSZT_WALUTY if RYNKI[rynek][0] != "PLN" else 0)
    wyn["CFD"] = t["ruch"] - 2 * cfd - FIN_DZIEN * dni
    sigma = zmiennosc(dzienne, t["od"], rynek)
    T = (30 if horyzont != "godzinowe" else 7) / 365
    p0 = bs(t["wejscie"], t["wejscie"], T, sigma, t["k"] == 1)
    p1 = bs(t["wyjscie"], t["wejscie"], max(T - dni / 365, 0), sigma, t["k"] == 1)
    wyn["opcja"] = (p1 / p0 - 1) - KOSZT_OPCJI if p0 > 0 else None
    return wyn


def stany_rynku(d):
    """(timestamps, states) for the daily bars: panic (20-day volatility > 1.5x its 1-year median), else trend up / down / sideways."""
    c = [x[4] for x in d]
    s20, s50 = sma(c, 20), sma(c, 50)
    zm = [None] * len(c)
    for i in range(21, len(c)):
        r = [math.log(c[j] / c[j - 1]) for j in range(i - 19, i + 1)]
        zm[i] = st.pstdev(r)
    out = []
    for i in range(len(c)):
        hist = [z for z in zm[max(0, i - 250):i] if z]
        if zm[i] and len(hist) > 60 and zm[i] > 1.5 * st.median(hist):
            stan = "panika"
        elif s50[i] is None or s20[i] is None:
            stan = "brak danych"
        elif c[i] > s50[i] and s20[i] > s50[i]:
            stan = "trend wzrostowy"
        elif c[i] < s50[i] and s20[i] < s50[i]:
            stan = "trend spadkowy"
        else:
            stan = "boczny"
        out.append(stan)
    return [x[0] for x in d], out


def stan_w(stany, ts):
    if not stany:
        return "brak danych"
    i = bisect.bisect_right(stany[0], ts) - 1
    return stany[1][i - 1] if i >= 1 else "brak danych"      # the previous day's close: known at entry


WYNIKI_SEC = {}


def daty_wynikow(sym):
    """Earnings release days from SEC 8-K filings with item 2.02 (generic User-Agent)."""
    if sym in WYNIKI_SEC:
        return WYNIKI_SEC[sym]
    plik = os.path.join(KAT, "sec_wyniki.json")      # cached for a day: the dates change a few times a year
    try:
        zapis = json.load(open(plik))
    except Exception:
        zapis = {}
    dzis = dt.datetime.now(UTC).date().isoformat()
    if zapis.get("dzien") == dzis and sym in zapis.get("daty", {}):
        WYNIKI_SEC[sym] = zapis["daty"][sym]
        return WYNIKI_SEC[sym]
    out = []
    try:
        if not WYNIKI_SEC.get("_cik"):
            req = urllib.request.Request("https://www.sec.gov/files/company_tickers.json", headers={"User-Agent": "research-bot contact@example.com"})
            WYNIKI_SEC["_cik"] = {v["ticker"]: v["cik_str"] for v in json.loads(urllib.request.urlopen(req, timeout=30).read()).values()}
        cik = WYNIKI_SEC["_cik"].get(sym)
        if cik:
            req = urllib.request.Request("https://data.sec.gov/submissions/CIK%010d.json" % cik, headers={"User-Agent": "research-bot contact@example.com"})
            r = json.loads(urllib.request.urlopen(req, timeout=30).read())["filings"]["recent"]
            out = sorted(dt.datetime.fromisoformat(d).replace(tzinfo=UTC).timestamp() for f, d, it in zip(r["form"], r["filingDate"], r["items"])
                         if f == "8-K" and "2.02" in (it or ""))
    except Exception as e:
        print("SEC", sym, type(e).__name__)
    WYNIKI_SEC[sym] = out
    if out:
        zapis = zapis if zapis.get("dzien") == dzis else {"dzien": dzis, "daty": {}}
        zapis["daty"][sym] = out
        os.makedirs(KAT, exist_ok=True)
        json.dump(zapis, open(plik, "w"))
    return out


def tydzien_wynikow(daty, ts):
    return any(-3 * 86400 <= ts - d <= 4 * 86400 for d in daty)


def symuluj(dane, od, do):
    """dane: {sym: (rynek, godzinowe, dzienne)} -> list of trade records."""
    rek = []
    for sym, (rynek, g, d) in dane.items():
        od_ts = (START.get(rynek, START_INNE) if od == "start" else od).timestamp()
        do_ts = do.timestamp()
        stany = stany_rynku(d) if d else []
        wyn_daty = daty_wynikow(sym) if rynek == "akcje USA" else []
        for horyzont, b, wej, m in (("godzinowe", g, pomysly_godzinowe(g, rynek) if g else [], 1.5),
                                    ("dniowe", d, pomysly_dzienne(d) if d else [], 2.0)):
            if not b:
                continue
            a = atr(b)
            okno = [i for i in range(len(b)) if od_ts <= b[i][0] < do_ts and a[i]]
            for t in przebieg(b, wej, m, od_ts, do_ts, a):
                los = random.Random("%s|%s|%s|%s" % (sym, horyzont, t["pomysl"], t["od"]))
                blizniak = przebieg(b, [("losowy", los.choice(okno), t["k"], None, t["maks"])], m, od_ts, do_ts, a) if okno else []
                twin = instrumenty(blizniak[0], rynek, d, horyzont) if blizniak else {}
                for typ, r in instrumenty(t, rynek, d, horyzont).items():
                    if r is None:
                        continue
                    rek.append({"pomysl": t["pomysl"], "horyzont": horyzont, "sym": sym, "rynek": rynek, "waluta": RYNKI[rynek][0],
                                "typ": typ, "kierunek": "wzrost" if t["k"] == 1 else "spadek",
                                "od": dt.datetime.fromtimestamp(t["od"], UTC).strftime("%Y-%m-%d %H:%M"),
                                "do": dt.datetime.fromtimestamp(t["do"], UTC).strftime("%Y-%m-%d %H:%M"),
                                "wynik_proc": round(100 * r, 3), "wynik": round(NOMINAL * r, 2), "mae_proc": round(100 * t["mae"], 3),
                                "strata_w_zysk": t["mae"] < 0 and r > 0, "powod": t["powod"],
                                "stan_rynku": stan_w(stany, t["od"]),
                                "losowy_proc": round(100 * twin[typ], 3) if twin.get(typ) is not None else None,
                                "przyczyna_straty": None if r > 0 else ("koszty" if t["ruch"] > 0 else t["powod"]),
                                "tydzien_wynikow": tydzien_wynikow(wyn_daty, t["od"]) if rynek == "akcje USA" else None})
    return rek


def dlugie(dane, teraz):
    """Long positions: opened at the start on every instrument (bought, CFD up, CFD down), valued now or closed at the end."""
    out = []
    for sym, (rynek, g, d) in dane.items():
        start = START.get(rynek, START_INNE).timestamp()
        b = [x for x in (g or d) if x[0] >= start]
        if not b:
            continue
        e, cena = b[0][1], b[-1][4]
        dni = (b[-1][0] - b[0][0]) / 86400
        kup, cfd = KOSZTY[rynek]
        for typ, k, r in (("kupno", 1, cena / e - 1 - 2 * kup), ("CFD", 1, cena / e - 1 - 2 * cfd - FIN_DZIEN * dni),
                          ("CFD", -1, 1 - cena / e - 2 * cfd - FIN_DZIEN * dni)):
            out.append({"sym": sym, "rynek": rynek, "waluta": RYNKI[rynek][0], "typ": typ, "kierunek": "wzrost" if k == 1 else "spadek",
                        "otwarcie": round(e, 4), "teraz": round(cena, 4), "wynik_proc": round(100 * r, 2), "wynik": round(NOMINAL * r, 2),
                        "zamknieta": teraz >= KONIEC})
    return out


# ---------- statistics ----------
def grupuj(rek, klucz):
    g = {}
    for r in rek:
        g.setdefault(klucz(r), []).append(r)
    out = {}
    for k, xs in sorted(g.items()):
        w = [x["wynik_proc"] for x in xs]
        out[k] = {"transakcji": len(xs), "zysk": sum(x > 0 for x in w), "strata": sum(x <= 0 for x in w),
                  "srednio_proc": round(st.fmean(w), 3),
                  "przedzial": [round(st.fmean(w) - 1.96 * st.stdev(w) / math.sqrt(len(w)), 3), round(st.fmean(w) + 1.96 * st.stdev(w) / math.sqrt(len(w)), 3)] if len(w) > 2 else None,
                  "t": round(st.fmean(w) / (st.stdev(w) / math.sqrt(len(w))), 2) if len(w) > 2 and st.stdev(w) > 0 else None,
                  "strata_w_zysk": sum(x["strata_w_zysk"] for x in xs),
                  "suma": {wal: round(sum(x["wynik"] for x in xs if x["waluta"] == wal), 2) for wal in ("USD", "EUR", "PLN")
                           if any(x["waluta"] == wal for x in xs)}}
    return out


def wylaczenia(rek, n=30, prog=-2.0):
    """Retirement rule (lab/REGULA.md): after the first n trades of an idea x instrument pair, a mean below 0 with t < prog
    retires the pair; its later trades are marked po_wylaczeniu. Returns (active trades, {pair: date of retirement})."""
    pary = {}
    for r in sorted(rek, key=lambda r: r["od"]):
        pary.setdefault((r["pomysl"], r["typ"]), []).append(r)
    wyl, aktywne = {}, []
    for k, xs in pary.items():
        pierwsze = [x["wynik_proc"] for x in xs[:n]]
        if len(pierwsze) == n and st.stdev(pierwsze) > 0:
            t = st.fmean(pierwsze) / (st.stdev(pierwsze) / math.sqrt(n))
            if st.fmean(pierwsze) < 0 and t < prog:
                wyl["%s | %s" % k] = xs[n - 1]["od"]
                for x in xs[n:]:
                    x["po_wylaczeniu"] = True
        aktywne += [x for x in xs if not x.get("po_wylaczeniu")]
    return aktywne, wyl


def ocena_pomyslow(rek):
    """Helped / hurt: an idea helped where its average after costs is above zero with t > 2; hurt where below with t < -2."""
    po = grupuj(rek, lambda r: (r["pomysl"], r["typ"]))
    werdykt = {}
    for (p, typ), v in po.items():
        t = v["t"] or 0
        werdykt["%s | %s" % (p, typ)] = "pomógł" if v["srednio_proc"] > 0 and t > 2 else "zaszkodził" if v["srednio_proc"] < 0 and t < -2 else "bez znaczenia"
    gdzie = grupuj(rek, lambda r: (r["pomysl"], r["typ"], r["rynek"]))
    return werdykt, gdzie


def losowanie(rek):
    """Idea vs its random twin: mean difference and its t, per idea and instrument type."""
    g = {}
    for r in rek:
        if r.get("losowy_proc") is not None:
            g.setdefault("%s | %s" % (r["pomysl"], r["typ"]), []).append(r["wynik_proc"] - r["losowy_proc"])
    out = {}
    for k, d in sorted(g.items()):
        t = st.fmean(d) / (st.stdev(d) / math.sqrt(len(d))) if len(d) > 2 and st.stdev(d) > 0 else 0
        out[k] = {"par": len(d), "roznica_proc": round(st.fmean(d), 3), "t": round(t, 2), "bije_losowanie": st.fmean(d) > 0 and t > 2}
    return out


def pewnosc(t):
    """Rough chance that the true average after costs is above zero, from the t statistic (normal approximation);
    one idea at a time, so with many ideas a few will look sure by chance."""
    return None if t is None else 0.5 * (1 + math.erf(t / math.sqrt(2)))


def tabela(tytul, g, nazwa_klucza):
    lin = ["### " + tytul, "| %s | transakcji | zysk / strata | średnio | przedział 95%% | t | pewność zysku | strata→zysk | suma |" % nazwa_klucza,
           "|---|---|---|---|---|---|---|---|---|"]
    for k, v in g.items():
        k = " · ".join(k) if isinstance(k, tuple) else k
        p = pewnosc(v["t"])
        pr = v.get("przedzial")
        lin.append("| %s | %d | %d / %d | %+.3f%% | %s | %s | %s | %d | %s |" % (k, v["transakcji"], v["zysk"], v["strata"], v["srednio_proc"],
                   ("%+.2f…%+.2f%%" % tuple(pr)).replace(".", ",") if pr else "–",
                   v["t"] if v["t"] is not None else "–", ("–" if p is None else ">99%" if p > 0.99 else "<1%" if p < 0.01 else "%.0f%%" % (100 * p)), v["strata_w_zysk"],
                   ", ".join("%+.0f %s" % (s, w) for w, s in v["suma"].items())))
    return "\n".join(lin)


def raport(rek, dl, tytul):
    wszystkie = rek
    rek, wyl = wylaczenia(rek) if rek else ([], {})
    po = [r for r in wszystkie if r.get("po_wylaczeniu")]
    werdykt, _ = ocena_pomyslow(rek) if rek else ({}, {})
    zysk = sum(r["wynik"] > 0 for r in rek)
    lin = ["# " + tytul, "",
           "Tylko papier, bez prawdziwych pieniędzy. Każda transakcja = 1000 jednostek swojej waluty (USD, EUR albo PLN); od 26.12.2026 „kupno” w USD/EUR płaci przewalutowanie XTB 0,5% na stronę. Przedział 95% = gdzie z dużą szansą leży prawdziwa średnia.",
           "Opcje wyceniane teoretycznie (Black-Scholes z historycznej zmienności), bo prawdziwe kursy opcji nie są dostępne bez logowania.",
           "„Pewność zysku” = przybliżona szansa, że pomysł naprawdę zarabia po kosztach (z t). Przy wielu pomysłach kilka wygląda pewnie przypadkiem.", "",
           "**Transakcji zamkniętych: %d, na zysk: %d, na stratę: %d; pozycji, które były na minusie i zamknęły się na plusie: %d.**"
           % (len(rek), zysk, len(rek) - zysk, sum(r["strata_w_zysk"] for r in rek)), ""]
    if wyl:
        lin += ["**Wyłączone pomysły** (zasada: po 30 transakcjach średnio < 0 i t < −2; ich dalsze transakcje poniżej osobno, poza głównymi tabelami): "
                + ", ".join("%s (od %s)" % (k, v[:10]) for k, v in sorted(wyl.items())), ""]
        if po:
            lin += [tabela("Wyłączone – co by było dalej", grupuj(po, lambda r: "%s | %s" % (r["pomysl"], r["typ"])), "pomysł | typ"), ""]
    if rek:
        lin += [tabela("Pomysły", grupuj(rek, lambda r: r["pomysl"]), "pomysł"), "",
                tabela("Rodzaj instrumentu", grupuj(rek, lambda r: r["typ"]), "typ"), "",
                tabela("Kupno w USD/EUR bez przewalutowania (gdyby był rachunek walutowy w XTB; tylko transakcje od 26.12.2026)",
                       grupuj([dict(r, wynik_proc=r["wynik_proc"] + 200 * KOSZT_WALUTY, wynik=r["wynik"] + NOMINAL * 2 * KOSZT_WALUTY)
                               for r in rek if r["typ"] == "kupno" and r.get("waluta") != "PLN" and (r.get("od") or "") >= "2026-12-26"],
                              lambda r: r["rynek"]), "rynek"), "",
                tabela("Rynek", grupuj(rek, lambda r: r["rynek"]), "rynek"), "",
                tabela("Kierunek", grupuj(rek, lambda r: (r["typ"], r["kierunek"])), "typ · kierunek"), "",
                tabela("Pomysł na każdym rynku (czy gdzie indziej pomógł)", grupuj(rek, lambda r: (r["pomysl"], r["rynek"])), "pomysł · rynek"), "",
                tabela("Stan rynku przy wejściu", grupuj(rek, lambda r: r.get("stan_rynku") or "brak danych"), "stan rynku"), "",
                tabela("Pomysł w każdym stanie rynku", grupuj(rek, lambda r: (r["pomysl"], r.get("stan_rynku") or "brak danych")), "pomysł · stan"), "",
                tabela("Przyczyna straty (tylko straty)", grupuj([r for r in rek if r.get("przyczyna_straty")], lambda r: r["przyczyna_straty"]), "przyczyna"), ""]
        akc = [r for r in rek if r.get("tydzien_wynikow") is not None]
        if akc:
            lin += [tabela("Akcje USA: tydzień wyników spółki a reszta", grupuj(akc, lambda r: "tydzień wyników" if r["tydzien_wynikow"] else "poza wynikami"), "okres"), ""]
        lw = losowanie(rek)
        lin += ["### Pomysł a losowy bliźniak (ta sama transakcja, losowe wejście)", "| pomysł · typ | par | różnica | t | bije losowanie |", "|---|---|---|---|---|"]
        lin += ["| %s | %d | %+.3f pkt %% | %s | %s |" % (k, v["par"], v["roznica_proc"], v["t"], "tak" if v["bije_losowanie"] else "nie") for k, v in lw.items()]
        lin += ["", "### Werdykt: pomógł / zaszkodził / bez znaczenia (średnio po kosztach, t > 2 lub t < −2); przydatny tylko, gdy też bije losowanie"]
        lin += ["- %s: **%s**%s" % (k, v, "" if v != "pomógł" else (" (bije losowanie)" if lw.get(k, {}).get("bije_losowanie") else " (ale nie bije losowania)")) for k, v in werdykt.items()]
    if dl:
        lin += ["", "### Pozycje długie (otwarte na starcie, zamykane 29.01.2027)",
                "| instrument | typ | kierunek | otwarcie | teraz | wynik |", "|---|---|---|---|---|---|"]
        lin += ["| %s | %s | %s | %s | %s | %+.2f%% (%+.0f %s) |" % (x["sym"], x["typ"], x["kierunek"], x["otwarcie"], x["teraz"],
                x["wynik_proc"], x["wynik"], x["waluta"]) for x in dl]
        for wal in ("USD", "EUR", "PLN"):
            s = [x["wynik"] for x in dl if x["waluta"] == wal]
            if s:
                lin.append("- Suma długich w %s: %+.0f" % (wal, sum(s)))
    lin.append("\nTo nie jest porada inwestycyjna.")
    return "\n".join(lin)


def wczytaj(rng_g, rng_d):
    dane = {}
    for rynek, (_, syms) in RYNKI.items():
        for s in syms.split():
            try:
                dane[s] = (rynek, pobierz(s, rng_g, "60m"), pobierz(s, rng_d, "1d"))
            except Exception as e:
                print("brak danych", s, type(e).__name__)
    return dane


def historia():
    dane = wczytaj("730d", "5y")
    do = dt.datetime.now(UTC).replace(hour=0, minute=0, second=0, microsecond=0)
    od = do - dt.timedelta(days=700)
    rek = symuluj(dane, od, do)
    werdykt, gdzie = ocena_pomyslow(rek)
    os.makedirs(KAT, exist_ok=True)
    json.dump({"od": od.date().isoformat(), "do": do.date().isoformat(), "transakcji": len(rek), "werdykt": werdykt,
               "losowanie": losowanie(rek),
               "stan_rynku": {k: v for k, v in grupuj(rek, lambda r: r.get("stan_rynku") or "brak danych").items()},
               "pomysl_typ_rynek": {" | ".join(k): v for k, v in gdzie.items()}},
              open(os.path.join(KAT, "historia.json"), "w"), ensure_ascii=False, indent=1)
    open(os.path.join(KAT, "HISTORIA.md"), "w").write(raport(rek, [], "Laboratorium: te same pomysły na danych z ok. 2 lat (%s – %s)" % (od.date(), do.date())))
    print(len(rek), "transakcji;", sum(v == "pomógł" for v in werdykt.values()), "pomogło,", sum(v == "zaszkodził" for v in werdykt.values()), "zaszkodziło")


IKE_START = dt.date(2027, 1, 11)
IKE_PODZIAL = {"VWCE.DE": 0.25, "ETFBTBSP.WA": 0.35, "ETFBCASH.WA": 0.40}


def ike_papier(teraz):
    """The IKE plan on paper: 500 zł on the first session from the 11th of each month, at the close; EUR funds converted at EUR/PLN + 0.5%."""
    if teraz.date() < IKE_START:
        return "# IKE na papierze\n\nStart 11.01.2027 (pierwsza wpłata). Do tego dnia nic się nie liczy.\n"
    try:
        dane = {s: {dt.datetime.fromtimestamp(x[0], UTC).date(): x[4] for x in pobierz(s, "2y", "1d")} for s in list(IKE_PODZIAL) + ["EURPLN=X"]}
    except Exception as e:
        return "# IKE na papierze\n\nBrak danych (%s).\n" % type(e).__name__
    dni = sorted(d for d in dane["ETFBTBSP.WA"] if d >= IKE_START)
    eur = lambda d: dane["EURPLN=X"][max(x for x in dane["EURPLN=X"] if x <= d)]
    cena = lambda s, d: dane[s][max(x for x in dane[s] if x <= d)] * (eur(d) if s.endswith(".DE") else 1.0)
    jedn, wplaty, koszt, kupione, szczyt, spadek = {s: 0.0 for s in IKE_PODZIAL}, 0.0, 0.0, set(), 0.0, 0.0
    wart = 0.0
    for d in dni:
        if d.day >= 11 and (d.year, d.month) not in kupione:
            kupione.add((d.year, d.month)); wplaty += 500
            for s, w in IKE_PODZIAL.items():
                kw = 500 * w
                if s.endswith(".DE"):
                    koszt += kw * 0.005; kw *= 0.995
                jedn[s] += kw / cena(s, d)
        wart = sum(jedn[s] * cena(s, d) for s in IKE_PODZIAL)
        szczyt = max(szczyt, wart / wplaty if wplaty else 0)
        if wplaty and szczyt:
            spadek = min(spadek, (wart / wplaty) / szczyt - 1)
    lin = ["# IKE na papierze (plan 25% VWCE / 35% ETFBTBSP / 40% ETFBCASH, 500 zł co miesiąc od 11.01.2027)", "",
           "Stan na %s: wpłacone %.0f zł, wartość %.0f zł (%+.2f%%), koszt przewalutowania %.2f zł, największy spadek (na jednostkę planu) %.1f%%."
           % (teraz.strftime("%Y-%m-%d"), wplaty, wart, 100 * (wart / wplaty - 1) if wplaty else 0, koszt, 100 * spadek), "",
           "Wpłat: %d. Porównanie z kontem w bocie robi się na prywatnym stanie, nie w tym pliku." % len(kupione),
           "\nTo nie jest porada inwestycyjna."]
    return "\n".join(lin)


def nastroje():
    """ORB paper trades (paper/ledger.json): positive mood vs the rest, in R; judged only from 100 trades per group."""
    try:
        c = json.load(open(os.path.join(HERE, "paper", "ledger.json")))["orb"]["closed"]
    except Exception:
        c = []
    a = [x["R"] for x in c if x.get("mood") == "pozytywny"]
    b = [x["R"] for x in c if x.get("mood") != "pozytywny"]
    lin = ["# Nastroje a wynik transakcji ORB (papier)", "", "| grupa | transakcji | średnio R | na plus |", "|---|---|---|---|"]
    for n, xs in (("nastrój pozytywny", a), ("pozostałe", b)):
        lin.append("| %s | %d | %s | %d |" % (n, len(xs), ("%+.3f" % st.fmean(xs)) if xs else "–", sum(x > 0 for x in xs)))
    if len(a) >= 100 and len(b) >= 100:
        d = st.fmean(a) - st.fmean(b)
        t = d / math.sqrt(st.variance(a) / len(a) + st.variance(b) / len(b))
        lin += ["", "Różnica %+.3f R, t %.2f: nastrój %s." % (d, t, "pomaga" if d > 0 and t > 2 else "nie pomaga (na razie)")]
    else:
        lin += ["", "Za mało transakcji na ocenę (potrzeba co najmniej 100 w każdej grupie)."]
    return "\n".join(lin + ["", "To nie jest porada inwestycyjna."])


def live():
    teraz = dt.datetime.now(UTC)
    dane = wczytaj("3mo", "1y")
    do = min(teraz, KONIEC)
    rek = symuluj(dane, "start", do)
    dl = dlugie(dane, teraz)
    os.makedirs(KAT, exist_ok=True)
    json.dump({"aktualizacja": teraz.strftime("%Y-%m-%d %H:%M UTC"), "transakcje": rek, "dlugie": dl},
              open(os.path.join(KAT, "stan.json"), "w"), ensure_ascii=False, indent=0)
    open(os.path.join(KAT, "STATYSTYKI.md"), "w").write(raport(rek, dl, "Laboratorium na papierze: stan na %s" % teraz.strftime("%Y-%m-%d %H:%M UTC")))
    open(os.path.join(KAT, "IKE_PAPIER.md"), "w").write(ike_papier(teraz))
    open(os.path.join(KAT, "NASTROJE.md"), "w").write(nastroje())
    try:   # chart reading with logged forecasts, once a day (scored after a year)
        import odczyt_wykresow as wykresy
        wykresy.dzienny(KAT, teraz)
    except Exception as e:
        print("wykresy:", type(e).__name__)
    try:   # live walk-forward forecasts, once a day, scored automatically (prognozy/)
        sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "prognozy"))
        import na_zywo
        na_zywo.dzienny(KAT, teraz)
    except Exception as e:
        print("prognozy:", type(e).__name__)
    if teraz >= KONIEC and not os.path.exists(os.path.join(KAT, "PODSUMOWANIE.md")):
        open(os.path.join(KAT, "PODSUMOWANIE.md"), "w").write(raport(rek, dl, "Laboratorium: podsumowanie 26.12.2026 – 29.01.2027"))


if __name__ == "__main__":
    {"historia": historia, "live": live}[sys.argv[1] if len(sys.argv) > 1 else "live"]()
