"""Morning brief at 8:30 Polish time (idea 6.2), five lines: events, currencies and fear, results this week, IKE, the
rule of the day. Also the weekly estimate of company results dates (3.1) used by the buy signals.

python3 poranek.py            send the brief
python3 poranek.py --wyniki   refresh status/wyniki.json (Mondays, from SEC 8-K item 2.02 filings)
"""
import datetime as dt, json, os, sys, time, urllib.request

import notify

HERE = os.path.dirname(os.path.abspath(__file__))
WYNIKI = os.path.join(HERE, "status", "wyniki.json")
UA = {"User-Agent": "research-script contact@example.com"}


def _get(u):
    for k in range(3):
        try:
            time.sleep(0.12)
            return json.loads(urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=30).read())
        except Exception:
            time.sleep(2 * (k + 1))
    return None


def odswiez_wyniki(tickers=None, dzis=None):
    """Next results date ≈ the last results announcement (8-K item 2.02) + 91 days. An estimate, labelled as one."""
    dzis = dzis or dt.date.today()
    if tickers is None:
        tickers = [l.strip() for l in open(os.path.join(HERE, "tickers.txt")) if l.strip() and not l.startswith("#")]
    mapa = _get("https://www.sec.gov/files/company_tickers.json") or {}
    cik = {v["ticker"]: v["cik_str"] for v in mapa.values()}
    out = {}
    for t in tickers:
        if t not in cik:
            continue
        sub = _get("https://data.sec.gov/submissions/CIK%010d.json" % cik[t])
        if not sub:
            continue
        r = sub["filings"]["recent"]
        daty = [d for f, d, it in zip(r["form"], r["filingDate"], r.get("items", [""] * len(r["form"])))
                if f == "8-K" and "2.02" in (it or "")]
        if daty:
            ost = dt.date.fromisoformat(max(daty))
            nast = ost + dt.timedelta(days=91)
            while nast < dzis - dt.timedelta(days=10):
                nast += dt.timedelta(days=91)
            out[t] = {"ostatnie": ost.isoformat(), "szacunek": nast.isoformat()}
    os.makedirs(os.path.dirname(WYNIKI), exist_ok=True)
    json.dump({"z_dnia": dzis.isoformat(), "spolki": out}, open(WYNIKI, "w"), indent=1)
    return out


def wyniki_blisko(ticker, dzien=None, okno=4):
    """For the buy signal: a warning line when the company's results are estimated within ±okno days."""
    dzien = dzien or dt.date.today()
    try:
        x = json.load(open(WYNIKI))["spolki"].get(ticker)
    except Exception:
        return None
    if not x:
        return None
    d = dt.date.fromisoformat(x["szacunek"])
    if abs((d - dzien).days) <= okno:
        return "📣 Wyniki spółki możliwe ok. %s (szacunek z poprzednich raportów): większe ryzyko luki" % d.strftime("%d.%m")
    return None


def wyniki_tygodnia(dzien=None):
    dzien = dzien or dt.date.today()
    try:
        sp = json.load(open(WYNIKI))["spolki"]
    except Exception:
        return []
    return sorted(t for t, x in sp.items() if 0 <= (dt.date.fromisoformat(x["szacunek"]) - dzien).days <= 6)


def kurs(sym):
    try:
        u = "https://query1.finance.yahoo.com/v8/finance/chart/%s?range=5d&interval=1d" % sym
        d = json.loads(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}),
                                              timeout=20).read())["chart"]["result"][0]
        c = [x for x in d["indicators"]["quote"][0]["close"] if x]
        return c[-1], c[-1] / c[-2] - 1
    except Exception:
        return None


def tekst(dzien=None):
    dzien = dzien or dt.date.today()
    L = ["☀️ <b>Poranek %s</b>" % dzien.strftime("%d.%m")]
    try:
        import importlib.util
        spec = importlib.util.spec_from_file_location("kat", os.path.join(HERE, "katalizatory", "katalizatory.py"))
        kat = importlib.util.module_from_spec(spec); spec.loader.exec_module(kat)
        bliskie = [(d, k) for d, k in kat.wydarzenia() if 0 <= (d - dzien).days <= 1]
        L.append("📅 " + ("; ".join("%s %s" % ("dziś" if d == dzien else "jutro", kat.RODZAJE[k][1].split(":")[0])
                                    for d, k in bliskie) if bliskie else "Dziś i jutro bez decyzji banków centralnych"))
    except Exception:
        pass
    czesci = []
    for sym, nazwa in (("^VIX", "VIX"), ("PLN=X", "USD/PLN"), ("EURPLN=X", "EUR/PLN")):
        k = kurs(sym)
        if k:
            czesci.append("%s %s (%s)" % (nazwa, ("%.2f" % k[0]).replace(".", ","), ("%+.1f%%" % (100 * k[1])).replace(".", ",")))
    if czesci:
        L.append("💱 " + " · ".join(czesci))
    w = wyniki_tygodnia(dzien)
    if w:
        L.append("📣 Możliwe wyniki w tym tygodniu (szacunek): " + ", ".join(w[:12]) + ("…" if len(w) > 12 else ""))
    try:
        import ike
        L.append(ike.krotko(dzien).split("\n")[0])
    except Exception:
        pass
    try:
        import dyscyplina
        L.append(dyscyplina.zasada_dnia(dzien))
    except Exception:
        pass
    try:
        import szkola
        L.append(szkola.krotko(dzien))
    except Exception:
        pass
    return "\n".join(L)


if __name__ == "__main__":
    if "--wyniki" in sys.argv:
        print("spółek z szacunkiem: %d" % len(odswiez_wyniki()))
    else:
        import paper
        if paper.urlop():
            print("poranek: %s" % paper.urlop()); sys.exit(0)
        if paper.spokojnie() and dt.date.today().weekday() != 0:
            print("poranek: tryb spokojny, tylko w poniedziałki"); sys.exit(0)
        t = tekst()
        try:
            print("poranek: wysłano (%s)" % notify.send(t, html=True))   # never the text: public log
        except RuntimeError as e:
            print("poranek: nie wysłano (%s)" % e)
