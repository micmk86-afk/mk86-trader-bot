"""Rekomendacje „Top Picks 2027” kontra WIG, na papierze (reguły: REGULA.md, spółki: listy.json).

python3 top_picks/sledz.py          wysyła miesięczny wynik na Telegram
python3 top_picks/sledz.py --druk   tylko wypisuje (bez wysyłania)
python3 top_picks/sledz.py --wig    zapisuje dzisiejsze zamknięcie WIG (Yahoo nie podaje historii indeksu)
"""
import datetime as dt, json, os, sys, time, urllib.request
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))

CFG = json.load(open(os.path.join(HERE, "listy.json")))
WIG_FILE = os.path.join(HERE, "wig.json")
ETF = "ETFBM40TR.WA"   # Beta ETF mWIG40TR: always has history; the benchmark if the WIG start close is missing


def zapisz_wig():
    """Store the latest WIG close under its session date (Warsaw). Run after the session; a holiday rewrites the
    previous session with the same value."""
    r = urllib.request.Request("https://query1.finance.yahoo.com/v8/finance/chart/%s?range=5d&interval=1d" % CFG["rynek"],
                               headers={"User-Agent": "Mozilla/5.0"})
    m = json.loads(urllib.request.urlopen(r, timeout=20).read())["chart"]["result"][0]["meta"]
    day = (dt.datetime.fromtimestamp(m["regularMarketTime"], dt.timezone.utc) + dt.timedelta(hours=1)).date()
    data = json.load(open(WIG_FILE)) if os.path.exists(WIG_FILE) else {}
    data[str(day)] = round(m["regularMarketPrice"], 2)
    json.dump(dict(sorted(data.items())), open(WIG_FILE, "w"), indent=0)
    return day, data[str(day)]


def wig_history():
    data = json.load(open(WIG_FILE)) if os.path.exists(WIG_FILE) else {}
    return [(dt.date.fromisoformat(d), v) for d, v in sorted(data.items())]


def history(sym):
    """[(date, adjclose)] for one Yahoo symbol, daily, from 2026-11-01 to today."""
    t0 = int(dt.datetime(2026, 11, 1).timestamp())
    url = ("https://query1.finance.yahoo.com/v8/finance/chart/%s?period1=%d&period2=%d&interval=1d&events=div"
           % (sym, t0, int(time.time()) + 86400))
    for i in range(3):
        try:
            r = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            d = json.loads(urllib.request.urlopen(r, timeout=20).read())["chart"]["result"][0]
            adj = d["indicators"].get("adjclose", [{}])[0].get("adjclose") or d["indicators"]["quote"][0]["close"]
            return [(dt.date.fromtimestamp(ts), p) for ts, p in zip(d["timestamp"], adj) if p]
        except Exception:
            time.sleep(2 * (i + 1))
    return []


def ret(hist, start, end):
    """Return from the last close on or before `start` to the last close on or before `end` (None if no start price).
    A stock whose data stops early keeps its last price (treated as cash, REGULA.md)."""
    before = [p for d, p in hist if d <= start]
    upto = [p for d, p in hist if d <= end]
    if not before or not upto:
        return None
    return upto[-1] / before[-1] - 1


def wyniki(today=None):
    today = today or dt.date.today()
    start = dt.date.fromisoformat(CFG["start"])
    end = min(today, dt.date.fromisoformat(CFG["koniec"]))
    cost = CFG["koszt_strona"]
    syms = sorted({s for l in CFG["listy"].values() for s in l["spolki"]})
    picks = sorted({s for l in CFG["listy"].values() if l.get("biuro", True) for s in l["spolki"]})
    r = {s: ret(history(s + ".WA"), start, end) for s in syms}
    wig = ret(wig_history(), start, end)
    etf_hist = history(ETF)
    etf = ret(etf_hist, start, end)
    bench_name = "WIG" if wig is not None else "ETF mWIG40TR (brak zapisu WIG z dnia startu)"
    bench = wig if wig is not None else etf
    out = {"od": str(start), "do": str(end), "wig": wig, "etf": etf, "bench": bench, "bench_name": bench_name, "listy": {},
           "sesje_po_starcie": sum(start < d <= end for d, _ in etf_hist)}
    lists = dict(CFG["listy"])
    lists["biura razem"] = {"spolki": picks, "pelna": False}
    for name, l in lists.items():
        got = [(s, r[s]) for s in l["spolki"] if r.get(s) is not None]
        if not got:
            continue
        gross = sum(x for _, x in got) / len(got)
        net = (1 + gross) * (1 - cost) ** 2 - 1
        out["listy"][name] = {"wynik": net, "spolek": len(got), "brak": [s for s in l["spolki"] if r.get(s) is None],
                              "lepsze_od_wig": sum(x > bench for _, x in got) if bench is not None else None,
                              "najlepsza": max(got, key=lambda x: x[1]), "najgorsza": min(got, key=lambda x: x[1]),
                              "pelna": l.get("pelna", False)}
    return out


def pct(x):
    return ("%+.1f%%" % (100 * x)).replace(".", ",").replace("-", "−")


def tekst(w, today=None):
    today = today or dt.date.today()
    if today <= dt.date.fromisoformat(CFG["start"]) or w["bench"] is None or not w.get("sesje_po_starcie"):
        return None  # nothing to report before the first 2027 session
    final = today > dt.date.fromisoformat(CFG["koniec"])
    lines = ["<b>%s „Top Picks 2027” kontra WIG</b>" % ("🏁 WERDYKT:" if final else "📋"),
             "Okres: od zamknięcia %s do %s (z dywidendami, po kosztach 0,2%% + 0,2%%)" % (w["od"], w["do"]),
             "WIG: %s" % (pct(w["wig"]) if w["wig"] is not None else "brak zapisu z dnia startu"),
             "ETF mWIG40TR: %s" % (pct(w["etf"]) if w["etf"] is not None else "brak"),
             "Porównanie z: " + w["bench_name"], ""]
    for name, l in w["listy"].items():
        mark = "✅" if l["wynik"] > w["bench"] else "❌"
        lines.append("%s <b>%s</b>: %s (%d spółek, %d lepszych od WIG)%s" % (
            mark, name, pct(l["wynik"]), l["spolek"], l["lepsze_od_wig"], "" if l["pelna"] else " *"))
        lines.append("   najlepsza %s %s, najgorsza %s %s" % (
            l["najlepsza"][0], pct(l["najlepsza"][1]), l["najgorsza"][0], pct(l["najgorsza"][1])))
        if l["brak"]:
            lines.append("   bez ceny: " + ", ".join(l["brak"]))
    lines += ["", "* lista z darmowej części artykułu, może nie być pełna",
              "Jeden rok to mało: wygrana może być przypadkiem. Plan IKE/IKZE bez zmian (reguły: top_picks/REGULA.md)."]
    return "\n".join(lines)


if __name__ == "__main__":
    if "--wig" in sys.argv:
        print("WIG zapisany: %s %s" % zapisz_wig())
        sys.exit(0)
    w = wyniki()
    t = tekst(w)
    if "--druk" in sys.argv or t is None:
        print(t or "Test zaczyna się po ostatniej sesji 2026 roku; na razie brak wyniku.")
        print(json.dumps(w, indent=1, default=str)[:3000])
    else:
        import notify
        notify.send(t, html=True)
