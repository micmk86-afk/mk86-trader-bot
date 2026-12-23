#!/usr/bin/env python3
"""Codzienne zbieranie świec 5-minutowych, żeby historia każdej spółki rosła (Yahoo trzyma tylko ~60 dni).

  python3 zbieraj_5m.py          dopisuje brakujące sesje z ostatnich 5 dni
  python3 zbieraj_5m.py 60d      to samo z ostatnich 60 dni (pierwsze uzupełnienie)

Jeden plik na sesję: data-5m/RRRR-MM-DD.csv.gz z kolumnami symbol,czas_unix,open,high,low,close,volume.
Zapisuje tylko zakończone sesje (do 15:55 w Nowym Jorku), plik raz zapisany się nie zmienia.
"""
import concurrent.futures as cf
import csv, datetime as dt, gzip, io, json, os, sys, time, urllib.request
from zoneinfo import ZoneInfo

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "data-5m")
NY = ZoneInfo("America/New_York")


def symbols():
    import paper
    s = open(os.path.join(HERE, "tickers.txt")).read().replace(",", " ").split()
    return sorted(set(s) | set(paper.WATCHLIST) | set(paper.RISK_ETFS))


def fetch(sym, rng):
    u = ("https://query1.finance.yahoo.com/v8/finance/chart/%s?range=%s&interval=5m&includePrePost=false"
         % (sym.replace(".", "-"), rng))
    for a in range(3):
        try:
            r = json.loads(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}),
                                                  timeout=30).read())["chart"]["result"][0]
            q = r["indicators"]["quote"][0]
            return [(ts, q["open"][i], q["high"][i], q["low"][i], q["close"][i], q["volume"][i] or 0)
                    for i, ts in enumerate(r.get("timestamp") or [])
                    if None not in (q["open"][i], q["high"][i], q["low"][i], q["close"][i])]
        except Exception:
            time.sleep(3)
    print("nie pobrano", sym)
    return []


def main():
    rng = sys.argv[1] if len(sys.argv) > 1 else "5d"
    os.makedirs(OUT, exist_ok=True)
    syms = symbols()
    with cf.ThreadPoolExecutor(8) as ex:
        data = dict(zip(syms, ex.map(lambda s: fetch(s, rng), syms)))
    days = {}
    for sym, bars in data.items():
        for b in bars:
            t = dt.datetime.fromtimestamp(b[0], NY)
            if dt.time(9, 30) <= t.time() < dt.time(16, 0):
                days.setdefault(t.date(), {}).setdefault(sym, []).append(b)
    today = dt.datetime.now(NY)
    new = 0
    for d, per in sorted(days.items()):
        path = os.path.join(OUT, d.isoformat() + ".csv.gz")
        last = max(dt.datetime.fromtimestamp(b[0], NY) for bs in per.values() for b in bs)
        done = d < today.date() or today.time() >= dt.time(16, 20)
        if os.path.exists(path) or not done or last.time() < dt.time(12, 55):
            continue
        buf = io.StringIO()
        w = csv.writer(buf)
        w.writerow(["symbol", "czas_unix", "open", "high", "low", "close", "volume"])
        for sym in sorted(per):
            for b in sorted(per[sym]):
                w.writerow([sym, b[0]] + ["%.4f" % x for x in b[1:5]] + [int(b[5])])
        with gzip.open(path, "wt", compresslevel=9) as f:
            f.write(buf.getvalue())
        new += 1
        print("zapisano", d, "spółek:", len(per))
    print("nowe sesje:", new, "razem w data-5m:", len([f for f in os.listdir(OUT) if f.endswith(".csv.gz")]))


if __name__ == "__main__":
    main()
