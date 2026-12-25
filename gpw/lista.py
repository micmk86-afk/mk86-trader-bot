"""Map Bankier.pl stock names (GPW main market) to Yahoo .WA tickers via Yahoo search. Writes gpw/spolki.json.
Usage: python3 gpw/lista.py BANKIER_SYMBOLS_JSON"""
import concurrent.futures as cf, json, os, sys, time, urllib.parse, urllib.request
HERE = os.path.dirname(os.path.abspath(__file__))


def szukaj(nazwa):
    u = "https://query1.finance.yahoo.com/v1/finance/search?q=%s&quotesCount=8&newsCount=0" % urllib.parse.quote(nazwa)
    for _ in range(3):
        try:
            q = json.loads(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=20).read()).get("quotes", [])
            wa = [x for x in q if str(x.get("symbol", "")).endswith(".WA") and x.get("quoteType") == "EQUITY"]
            return (nazwa, wa[0]["symbol"], wa[0].get("longname") or wa[0].get("shortname")) if wa else (nazwa, None, None)
        except Exception:
            time.sleep(2)
    return (nazwa, None, None)


def main(path):
    nazwy = json.load(open(path))
    with cf.ThreadPoolExecutor(4) as ex:
        wyn = list(ex.map(szukaj, nazwy))
    ok = {n: {"ticker": t, "nazwa": ln} for n, t, ln in wyn if t}
    json.dump({"zrodlo": "bankier.pl/gielda/notowania/akcje (25.12.2026) + Yahoo search", "spolki": ok, "bez_tickera": [n for n, t, _ in wyn if not t]},
              open(os.path.join(HERE, "spolki.json"), "w"), ensure_ascii=False, indent=0)
    print("dopasowane %d z %d" % (len(ok), len(nazwy)))


if __name__ == "__main__":
    main(sys.argv[1])
