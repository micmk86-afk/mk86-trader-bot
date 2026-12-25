#!/usr/bin/env python3
"""Pobiera darmowe dzienne notowania (tylko biblioteka standardowa) do plikow btc.csv i silver.csv.
Zrodla: Binance (publiczne API, BTCUSDT) i Stooq (XAGUSD). Nie wymaga kluczy ani logowania.
Uzycie (Windows): python pobierz_dane.py D:\\XTB_Analityk\\dane
"""
import sys, os, csv, io, json, urllib.request, datetime as dt

OUT = sys.argv[1] if len(sys.argv) > 1 else "."
os.makedirs(OUT, exist_ok=True)

def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    return urllib.request.urlopen(req, timeout=30).read().decode("utf-8", "replace")

def btc():
    rows = []
    for host in ("api.binance.com", "data-api.binance.vision"):
        try:
            raw = get(f"https://{host}/api/v3/klines?symbol=BTCUSDT&interval=1d&limit=730")
            for k in json.loads(raw):
                d = dt.datetime.fromtimestamp(k[0] / 1000, dt.timezone.utc).strftime("%Y-%m-%d")
                rows.append((d, float(k[4])))
            return rows, host
        except Exception as e:
            print("BTC", host, "blad:", e)
    return [], None

def silver():
    for url in ("https://stooq.com/q/d/l/?s=xagusd&i=d", "https://stooq.pl/q/d/l/?s=xagusd&i=d"):
        try:
            txt = get(url)
            rd = csv.DictReader(io.StringIO(txt))
            rows = [(r["Date"], float(r["Close"])) for r in rd if r.get("Close")]
            if rows:
                return rows[-730:], url
        except Exception as e:
            print("SREBRO", url, "blad:", e)
    return [], None

for name, fn in (("btc", btc), ("silver", silver)):
    rows, src = fn()
    if not rows:
        print(name, ": brak danych (zrodlo niedostepne)")
        continue
    with open(os.path.join(OUT, f"{name}.csv"), "w", newline="") as f:
        w = csv.writer(f); w.writerow(["date", "close"]); w.writerows(rows)
    print(name, ":", len(rows), "dni, ostatnie notowanie", rows[-1], "zrodlo:", src)
