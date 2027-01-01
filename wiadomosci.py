"""News check for a US company: official SEC filings (facts) + Yahoo Finance headlines (media). Information, not advice.

Built 1.01.2027 from the IPO study (wiadomosci_debiuty/): categories of corporate events that explain why new companies
fell. Only categories that passed that test are shown as warnings (TESTOWANE); the rest are shown as information.
    python3 wiadomosci.py SNDK        /wiadomosci SNDK in the bot
"""
import datetime as dt, json, time, urllib.parse, urllib.request

UA = {"User-Agent": "research-script contact@example.com"}      # generic, as elsewhere in the repo
ROZWODNIENIE = {"S-1", "F-1", "S-3", "F-3", "424B3", "424B5", "424B7"}
OPOZNIENIE = {"NT 10-K", "NT 10-Q", "NT 20-F"}
OPIS = {"R": "nowe emisje akcji (rozwodnienie)", "O": "spóźnione raporty", "G": "ostrzeżenia giełdy (8-K 3.01)",
        "U": "upadłość (8-K 1.03)", "S": "scalenia akcji (reverse split)"}
# filled from wiadomosci_debiuty/WYNIKI.md: category -> one-line result of the test
TESTOWANE = {
    "R": "W teście 562 debiutów spółki z nową emisją w 1. roku wypadały potem średnio o 28 pkt proc. gorzej od pozostałych (t = −2,98). Test dotyczył debiutów – w dużych, starych spółkach emisje bywają rutyną.",
    "S": "W teście 514 debiutów spółki po scaleniu akcji w 1. roku wypadały potem średnio o 40 pkt proc. gorzej; 92% gorzej od indeksu (t = −3,09).",
    "G": "W teście spółki z ostrzeżeniem giełdy w 1. roku traciły potem średnio 96% wobec indeksu – o 49 pkt proc. gorzej (t = −3,63).",
}
SLOWA_ZLE = ("offering", "dilut", "reverse split", "reverse stock split", "delist", "nasdaq notice", "deficiency",
             "bankrupt", "chapter 11", "going concern", "lawsuit", "class action", "investigation", "short seller",
             "short report", "plunge", "tumble")
SLOWA_DOBRE = ("fda approv", "approval", "contract", "partnership", "beats", "record revenue", "upgrade", "raises guidance")
_TICK = {}


def _get(url, tries=3):
    for _ in range(tries):
        try:
            return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=40).read()
        except Exception:
            time.sleep(2)
    raise RuntimeError(url)


def cik(ticker):
    if not _TICK:
        for v in json.loads(_get("https://www.sec.gov/files/company_tickers.json")).values():
            _TICK.setdefault(v["ticker"].upper(), int(v["cik_str"]))
    return _TICK.get(ticker.upper())


def zgloszenia(c, od=None):
    """[(date, form, items)] newest first; older pages are read when the recent list does not reach back to `od`."""
    j = json.loads(_get("https://data.sec.gov/submissions/CIK%010d.json" % c))
    def rows(r):
        return [(dt.date.fromisoformat(d), f, i or "") for d, f, i in zip(r["filingDate"], r["form"], r.get("items", [""] * len(r["form"])))]
    out = rows(j["filings"]["recent"])
    if od and out and out[-1][0] > od:
        for f in j["filings"].get("files", []):
            try:
                out += rows(json.loads(_get("https://data.sec.gov/submissions/" + f["name"])))
            except RuntimeError:
                pass
    return out


def zdarzenia(lista, od, do):
    """Counts of categories R, O, G, U between od and do (inclusive), plus the dates."""
    z = {"R": [], "O": [], "G": [], "U": []}
    for d, f, it in lista:
        if not (od <= d <= do):
            continue
        if f in ROZWODNIENIE:
            z["R"].append(d)
        if f in OPOZNIENIE:
            z["O"].append(d)
        if f.startswith("8-K") and "3.01" in it:
            z["G"].append(d)
        if f.startswith("8-K") and "1.03" in it:
            z["U"].append(d)
    return z


def scalenia(events, od, do):
    """Reverse-split dates from a Yahoo chart 'events' dict, between od and do."""
    out = []
    for s in ((events or {}).get("splits") or {}).values():
        d = dt.datetime.fromtimestamp(s["date"], dt.timezone.utc).date()
        if s["numerator"] < s["denominator"] and od <= d <= do:
            out.append(d)
    return out


def scalenia_yahoo(ticker, od, do):
    u = "https://query1.finance.yahoo.com/v8/finance/chart/%s?range=2y&interval=1d&events=split" % urllib.parse.quote(ticker)
    try:
        r = json.loads(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=20).read())["chart"]["result"][0]
    except Exception:
        return []
    return scalenia(r.get("events"), od, do)


def naglowki(ticker, n=8):
    u = "https://query1.finance.yahoo.com/v1/finance/search?" + urllib.parse.urlencode({"q": ticker, "quotesCount": 0, "newsCount": n})
    try:
        j = json.loads(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=20).read())
    except Exception:
        return []
    out = []
    for a in j.get("news", []):
        t = a.get("title", ""); tl = t.lower()
        znak = "⚠️" if any(s in tl for s in SLOWA_ZLE) else "✅" if any(s in tl for s in SLOWA_DOBRE) else "•"
        data = dt.datetime.fromtimestamp(a.get("providerPublishTime", 0), dt.timezone.utc).date()
        out.append((data, znak, t[:120], a.get("publisher", "")))
    return out


def analiza(ticker, dzis=None, z_naglowkami=True):
    dzis = dzis or dt.date.today()
    t = ticker.upper()
    L = ["📰 <b>Wiadomości: %s</b>" % t]
    if "." in t:
        L.append("Zgłoszenia SEC tylko dla spółek z USA; dla GPW sprawdź raporty ESPI/EBI spółki.")
    else:
        c = cik(t)
        if not c:
            L.append("Brak %s w SEC (to nie spółka z USA albo już nienotowana)." % t)
        else:
            z = zdarzenia(zgloszenia(c, dzis - dt.timedelta(days=365)), dzis - dt.timedelta(days=365), dzis)
            z["S"] = scalenia_yahoo(t, dzis - dt.timedelta(days=365), dzis) if z_naglowkami else []
            for k in "RGSOU":
                if z[k]:
                    ost = max(z[k]).strftime("%d.%m.%Y")
                    if k in TESTOWANE:
                        L.append("🛑 %s: %d w 12 mies. (ostatnio %s). %s" % (OPIS[k], len(z[k]), ost, TESTOWANE[k]))
                    else:
                        L.append("ℹ️ %s: %d w 12 mies. (ostatnio %s)." % (OPIS[k], len(z[k]), ost))
            if not any(z.values()):
                L.append("Zgłoszenia SEC z 12 mies.: bez nowych emisji, opóźnień, ostrzeżeń giełdy i upadłości.")
    if z_naglowkami:
        ng = naglowki(t)
        if ng:
            L.append("<b>Nagłówki (Yahoo):</b>")
            L += ["%s %s %s (%s)" % (z, d.strftime("%d.%m"), tt, p) for d, z, tt, p in ng[:6]]
            L.append("<i>Nagłówki opisują, co się stało – w testach same w sobie nie przewidywały kursu.</i>")
    L.append("<i>Informacja, nie porada inwestycyjna.</i>")
    return "\n".join(L)


if __name__ == "__main__":
    import sys
    print(analiza(sys.argv[1] if len(sys.argv) > 1 else "SNDK"))
