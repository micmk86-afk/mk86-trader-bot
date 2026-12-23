"""Codzienne zbieranie nastrojów ze StockTwits (reguły: nastroje/REGULA.md). Zapis: nastroje/dane/RRRR-MM.json.
Uruchamiane w workflow dane-5m po sesji."""
import datetime as dt, json, os, sys, time, urllib.request
from zoneinfo import ZoneInfo

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
NY = ZoneInfo("America/New_York")
STRON = 6
PRZEWIN = 30   # pages of posts after the close we may skip (busy stocks get hundreds)


def _get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=20) as r:
        return json.loads(r.read())


def policz(sym, koniec, get=_get):
    """Bullish/bearish/all posts in the 24 hours before `koniec` (UTC datetime), paging back up to STRON pages."""
    start = koniec - dt.timedelta(hours=24)
    bull = bear = posts = 0; pelne = False; maxid = None
    liczone = pominiete = 0
    while liczone < STRON and pominiete < PRZEWIN:
        url = "https://api.stocktwits.com/api/2/streams/symbol/%s.json" % sym + ("?max=%d" % maxid if maxid else "")
        msgs = get(url).get("messages", [])
        if not msgs:
            pelne = True; break
        for m in msgs:
            t = dt.datetime.fromisoformat(m["created_at"].replace("Z", "+00:00"))
            if t >= koniec:
                continue
            if t < start:
                pelne = True; continue
            posts += 1
            s = ((m.get("entities") or {}).get("sentiment") or {}).get("basic")
            bull += s == "Bullish"; bear += s == "Bearish"
        if pelne:
            break
        if all(dt.datetime.fromisoformat(m["created_at"].replace("Z", "+00:00")) >= koniec for m in msgs):
            pominiete += 1   # a page of posts after the close: skip it without using up the counted pages
        else:
            liczone += 1
        maxid = min(m["id"] for m in msgs) - 1
        time.sleep(0.5)
    return {"wzrost": bull, "spadek": bear, "wpisy": posts, "pelne": pelne}


def main(dzien=None):
    import paper
    dzien = dzien or dt.datetime.now(NY).date()
    koniec = dt.datetime.combine(dzien, dt.time(16, 0), NY).astimezone(dt.timezone.utc)
    p = os.path.join(HERE, "dane", dzien.strftime("%Y-%m") + ".json")
    os.makedirs(os.path.dirname(p), exist_ok=True)
    dane = json.load(open(p)) if os.path.exists(p) else {}
    wynik = {}
    for sym in paper.WATCHLIST:
        try:
            wynik[sym] = policz(sym, koniec)
        except Exception as e:
            wynik[sym] = {"blad": type(e).__name__}
    dane[dzien.isoformat()] = wynik
    json.dump(dane, open(p, "w"), indent=0, sort_keys=True)
    ok = sum("blad" not in v for v in wynik.values())
    print("nastroje %s: %d/%d spółek, np. %s" % (dzien, ok, len(wynik), next(iter(wynik.items()))))


if __name__ == "__main__":
    main()
