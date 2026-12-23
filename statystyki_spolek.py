#!/usr/bin/env python3
"""Statystyki ORB osobno dla każdej spółki i branży, z danych 5-minutowych w data/.

  python3 statystyki_spolek.py     zapisuje paper/odds.json (używany w wiadomościach KUP)

Reguła jak w bocie: zakres 15 min, stop w środku zakresu, cel 2R, zamknięcie 15:55, koszt 0,02% na stronę.
Wariant „stop 10%” i „stop 15%”: ta sama transakcja i ta sama liczba akcji (ryzyko 50 USD do stopu w środku
zakresu) i ten sam cel, ale stop-loss 10% albo 15% poniżej ceny wejścia.
Yahoo daje dane 5-minutowe tylko z ostatnich 60 dni; zbieraj_5m.py dopisuje każdą sesję do data-5m/,
więc historia rośnie z każdym dniem.
"""
import json, math, os, urllib.request, concurrent.futures as cf
import backtest as bt

HERE = os.path.dirname(os.path.abspath(__file__))
COST, RISK_USD, MIN_N = 0.0002, 50.0, 30
CFG = {"or_min": 15, "stop": "mid", "r": 2.0, "cost": COST}


def sector(sym):
    u = "https://query1.finance.yahoo.com/v1/finance/search?q=%s&quotesCount=1&newsCount=0" % sym
    try:
        q = json.loads(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=20).read())["quotes"]
        q = [x for x in q if x.get("symbol") == sym]
        return (q[0].get("sectorDisp") or q[0].get("sector") or ("ETF" if q[0].get("quoteType") == "ETF" else None)) if q else None
    except Exception:
        return None


def variants(bs, t):
    """USD wynik tej samej transakcji przy stopie: środek zakresu / 10% / 15% poniżej wejścia."""
    i = next(k for k, b in enumerate(bs) if b[0].strftime("%H:%M") == t["time"])
    entry, mid, target = t["entry"], t["stop"], t["target"]
    shares = int(RISK_USD // (entry - mid))
    out = {}
    for name, stop in (("teraz", mid), ("s10", entry * 0.90), ("s15", entry * 0.85)):
        px, _ = bt.walk(bs, i + 1, entry, stop, target, COST)
        out[name] = shares * (px * (1 - COST) - entry * (1 + COST))
    out["shares"], out["notional"] = shares, shares * entry
    return out


def daily_bars():
    """Świece z data-5m/ (zbieraj_5m.py), po symbolach, w formacie backtest.load_bars."""
    import csv, gzip, datetime as dt
    d5 = os.path.join(HERE, "data-5m")
    out = {}
    for f in sorted(os.listdir(d5)) if os.path.isdir(d5) else []:
        if not f.endswith(".csv.gz"):
            continue
        with gzip.open(os.path.join(d5, f), "rt") as fh:
            for r in csv.DictReader(fh):
                out.setdefault(r["symbol"], []).append((dt.datetime.fromtimestamp(int(r["czas_unix"]), bt.NY),
                    float(r["open"]), float(r["high"]), float(r["low"]), float(r["close"]), int(r["volume"])))
    return out


def all_sessions():
    """Sesje każdej spółki: stare pliki data/ (60 dni do 18.12.2026) i codzienne data-5m/; data-5m wygrywa."""
    d = os.path.join(HERE, "data")  # tylko lokalnie; na GitHubie wszystko jest w data-5m/
    files = {f[:-8]: f for f in os.listdir(d) if f.endswith(".json.gz")} if os.path.isdir(d) else {}
    daily = daily_bars()
    out = {}
    for sym in sorted(set(files) | set(daily)):
        ss = bt.sessions(bt.load_bars(os.path.join(HERE, "data", files[sym]))) if sym in files else {}
        ss.update(bt.sessions(daily.get(sym, [])))
        if ss:
            out[sym] = ss
    return out


def main():
    sess = all_sessions()
    syms = sorted(sess)
    with cf.ThreadPoolExecutor(8) as ex:
        sect = dict(zip(syms, ex.map(sector, syms)))
    per, days = {}, None
    for sym in syms:
        ss = sess[sym]
        trades = []
        for d in sorted(ss):
            t = bt.orb_day(ss[d], CFG)
            if t:
                t.update(variants(ss[d], t))
                trades.append(t)
        if trades:
            per[sym] = trades
            ds = [t["date"] for t in trades]
            days = (min(ds + [days[0]]) if days else min(ds), max(ds + [days[1]]) if days else max(ds))

    def agg(ts):
        n = len(ts)
        return {"n": n, "win": round(sum(t["R"] > 0 for t in ts) / n, 4),
                "avg_R": round(sum(t["R"] for t in ts) / n, 4),
                "usd": {k: round(sum(t[k] for t in ts), 2) for k in ("teraz", "s10", "s15")},
                "worst_usd": {k: round(min(t[k] for t in ts), 2) for k in ("teraz", "s10", "s15")}}

    out = {"okres": days, "koszt_na_strone": COST, "min_n": MIN_N, "spolki": {}, "branze": {},
           "wszystko": agg([t for ts in per.values() for t in ts])}
    by_sector = {}
    for sym, ts in per.items():
        out["spolki"][sym] = dict(agg(ts), branza=sect.get(sym))
        if sect.get(sym):
            by_sector.setdefault(sect[sym], []).extend(ts)
    out["branze"] = {s: agg(ts) for s, ts in by_sector.items()}
    with open(os.path.join(HERE, "paper", "odds.json"), "w") as f:
        json.dump(out, f, indent=1, ensure_ascii=False)
    a = out["wszystko"]
    print("okres", days, "transakcji", a["n"], "trafienia", a["win"], "średnio R", a["avg_R"], "USD", a["usd"], "najgorsza", a["worst_usd"])


if __name__ == "__main__":
    main()


BRANZE_PL = {"Technology": "technologia", "Consumer Cyclical": "handel i dobra luksusowe",
             "Financial Services": "finanse", "Healthcare": "ochrona zdrowia",
             "Communication Services": "media i internet", "Industrials": "przemysł", "Energy": "paliwa i energia",
             "Consumer Defensive": "dobra codzienne", "Utilities": "usługi komunalne", "Real Estate": "nieruchomości",
             "Basic Materials": "surowce"}


def load_odds():
    p = os.path.join(HERE, "paper", "odds.json")
    return json.load(open(p)) if os.path.exists(p) else None


def odds_for(sym, odds=None):
    """(odsetek zysków, liczba transakcji, skąd liczba): ta spółka, gdy ma >= MIN_N transakcji, inaczej jej branża."""
    odds = odds or load_odds()
    if not odds:
        return None
    s = odds["spolki"].get(sym)
    if s and s["n"] >= odds["min_n"]:
        return s["win"], s["n"], "tej spółki"
    b = s and s.get("branza")
    if b and b in odds["branze"]:
        return odds["branze"][b]["win"], odds["branze"][b]["n"], "spółek z branży: %s" % BRANZE_PL.get(b, b)
    a = odds["wszystko"]
    return a["win"], a["n"], "wszystkich spółek"


def paper_variants(closed, fetch):
    """Te same papierowe transakcje przy stopie 10% i 15%: wynik w USD (bez kosztów i po kosztach 0,02%)."""
    from zoneinfo import ZoneInfo
    import datetime as dt
    NY = ZoneInfo("America/New_York")
    cache, res = {}, []
    for p in closed:
        if p.get("exit") is None:
            continue
        sym = p["symbol"]
        if sym not in cache:
            r = fetch(sym)
            q = r["indicators"]["quote"][0]
            cache[sym] = [(dt.datetime.fromtimestamp(ts, NY), q["open"][i], q["high"][i], q["low"][i], q["close"][i], 0)
                          for i, ts in enumerate(r.get("timestamp") or []) if None not in (q["open"][i], q["high"][i], q["low"][i], q["close"][i])]
        day = [b for b in cache[sym] if b[0].date().isoformat() == p["date"] and b[0].time() >= bt.OPEN]
        t_in = dt.datetime.fromisoformat(p["bar_ts"]) if p.get("bar_ts") else None
        idx = next((k for k, b in enumerate(day) if b[0] == t_in), None) if t_in else p.get("bar")
        if not day or day[-1][0].time() < dt.time(15, 55) or idx is None or idx >= len(day):
            idx = None  # sesja jeszcze trwa albo brak danych: wariantu nie da się policzyć
        row = {"symbol": sym, "date": p["date"], "teraz": p["usd"]}
        for name, stop in (("s10", p["entry"] * 0.90), ("s15", p["entry"] * 0.85)):
            if idx is None:
                row[name] = None
                continue
            px, _ = bt.walk(day, idx + 1, p["entry"], stop, p["target"], 0)
            row[name] = (px - p["entry"]) * p["shares"]
        row["koszt"] = 2 * COST * p["entry"] * p["shares"]
        res.append(row)
    return res
