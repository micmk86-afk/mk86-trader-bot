"""Daily news headlines + simple lexicon mood (rule: wiadomosci/REGULA.md, part B). Run after the session in dane-5m."""
import datetime as dt, json, os, re, sys, urllib.request, xml.etree.ElementTree as ET
HERE = os.path.dirname(os.path.abspath(__file__))
SYMBOLE = "SPY,VT,QQQ,VWCE.DE"
POZ = set("gain gains rise rises rising rally rallies surge surges soar soars record high highs beat beats strong growth jump jumps rebound upgrade bullish boom optimism recovery".split())
NEG = set("fall falls fell drop drops plunge plunges slump crash crashes loss losses selloff sell-off fear fears recession weak warning cut cuts downgrade bearish slide slides tumble tumbles crisis panic risk worries".split())


def pobierz(url="https://feeds.finance.yahoo.com/rss/2.0/headline?s=%s&region=US&lang=en-US" % SYMBOLE):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    return urllib.request.urlopen(req, timeout=20).read()


def ocen(tekst):
    slowa = re.findall(r"[a-z\-]+", tekst.lower())
    p = sum(w in POZ for w in slowa); n = sum(w in NEG for w in slowa)
    return p, n


def przetworz(xml):
    items = []
    for it in ET.fromstring(xml).iter("item"):
        t = (it.findtext("title") or "").strip(); d = (it.findtext("description") or "").strip()
        p, n = ocen(t + " " + d)
        items.append({"tytul": t[:200], "data": it.findtext("pubDate"), "poz": p, "neg": n})
    p = sum(i["poz"] for i in items); n = sum(i["neg"] for i in items)
    return {"artykulow": len(items), "poz": p, "neg": n, "nastroj": round((p - n) / (p + n), 3) if p + n else 0.0, "naglowki": items}


def main(dzis=None):
    dzis = dzis or dt.date.today()
    wynik = przetworz(pobierz()); wynik["dzien"] = str(dzis)
    plik = os.path.join(HERE, "dane", dzis.strftime("%Y-%m") + ".json")
    os.makedirs(os.path.dirname(plik), exist_ok=True)
    dane = json.load(open(plik)) if os.path.exists(plik) else {}
    dane[str(dzis)] = wynik
    json.dump(dane, open(plik, "w"), ensure_ascii=False, indent=0)
    print("wiadomości: %d nagłówków, nastrój %+.2f" % (wynik["artykulow"], wynik["nastroj"]))


if __name__ == "__main__":
    main()
